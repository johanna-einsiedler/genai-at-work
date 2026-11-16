#!/usr/bin/env python3
"""Merge one tier's search results across all sources into the screening pool.

    python3 -m scripts.screening.build_pool --variant T1.primary --backfill
    python3 -m scripts.screening.build_pool --variants T1.primary,T2.primary,T3.primary --backfill

Steps:
  1. Load the latest result file per source for the variant (records the local
     exact filter verified, plus the flagged `unverified` ones).
  2. De-duplicate across sources: union-find on DOI, arXiv id (version
     stripped) and normalized title. Every source a paper came from is kept.
  3. Abstracts for records that have none, from (in order) the cached
     backfill, publisher landing pages, and screening/abstract/manual_abstracts.csv
     — the sheet a person fills for what no machine route reaches (SSRN blocks
     scripts with a 403; some records have no DOI).
     --backfill tries Crossref by DOI, then the DOI landing page's
     citation_abstract / dc.description / og:description meta tag, and caches
     every answer (including "none") in abstract_backfill.json.
  4. A record that only came in flagged, but now has an abstract, is re-run
     through the exact filter: it becomes verified or is dropped with the
     reason recorded. The filter is the same one every source used.
  6. With --drop-no-abstract, records that still have no abstract after every
     route (Crossref, landing page, Semantic Scholar, the Zotero Connector by
     hand) are set aside as not retrievable (pool_no_abstract.jsonl) instead
     of being screened from the title alone.
  5. Records published in a journal on the predatory-journal list
     (screening/abstract/predatory_journals.csv; its origin and retrieval date
     are in predatory_journals.source.json) are kept and flagged: the field
     `predatory_list` carries the journal name as listed (None otherwise), for
     the sensitivity analysis that drops them. (Until 19 October 2026 they were
     removed before screening.) A record is flagged if any of its versions
     appeared in a listed journal. Journal names are compared after
     normalization; entries the list marks as hijackers of a legitimate
     journal are skipped, because the legitimate journal carries the same name.
     The list gives names only, and some are shared with unrelated venues
     ("Healthcare" is an MDPI journal and an Elsevier one), so matches checked
     by hand and found to be a different venue are listed in
     predatory_exceptions.csv and kept.

With --variants the three tier searches are merged into ONE pool: the same
paper retrieved by two tiers is one record, carrying `retrieved_by` (the tiers
whose search found it) and `matched` per tier. Record ids are kept stable
across rebuilds by reusing the id an existing pool file already gave a paper,
because the label sheets, the manual abstract sheet and the Zotero exports all
refer to them.

Writes:
  data/abstracts/pool.jsonl                the merged pool (--variants), one line per paper
  data/abstracts/pool_dropped.jsonl        papers dropped from every tier they were in
  data/abstracts/pool_excluded.jsonl       empty since 19 Oct 2026 (listed journals are flagged, not removed)
  data/abstracts/pool_no_abstract.jsonl    papers set aside as not retrievable (--drop-no-abstract)
  screening/abstract/<tier>_pool.jsonl        per-tier view (flat schema), one line per unique paper
  screening/abstract/<tier>_pool_dropped.jsonl flagged records that failed the
                                             filter once their abstract was found
  screening/abstract/<tier>_pool_excluded.jsonl empty, as above
  screening/abstract/manual_abstracts.csv     rows still needing an abstract
"""

import argparse
import csv
import difflib
import glob
import hashlib
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..search.localfilter import refine  # noqa: E402
from ..search.render import load_blocks, variant_groups  # noqa: E402
from ..search.sources.base import USER_AGENT, with_contact  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import ABSTRACT, ABSTRACTS, SEARCH_RESULTS  # noqa: E402
RESULTS = SEARCH_RESULTS
OUT = ABSTRACTS
BACKFILL = OUT / "abstract_backfill.json"
MANUAL = OUT / "manual_abstracts.csv"
PREDATORY = OUT / "predatory_journals.csv"
PREDATORY_EXCEPTIONS = OUT / "predatory_exceptions.csv"
UA = USER_AGENT
META = [r'<meta[^>]+name="citation_abstract"[^>]+content="([^"]{150,})"',
        r'<meta[^>]+name="dc\.description"[^>]+content="([^"]{150,})"',
        r'<meta[^>]+property="og:description"[^>]+content="([^"]{150,})"']


def norm_title(t):
    t = unicodedata.normalize("NFKD", t or "").lower()
    return re.sub(r"[^a-z0-9]", "", t)[:90]


def keys(r):
    ks = []
    if r.get("doi"):
        ks.append("doi:" + r["doi"].lower().strip())
    if r.get("arxiv_id"):
        ks.append("arxiv:" + re.sub(r"v\d+$", "", str(r["arxiv_id"]).lower()))
    t = norm_title(r.get("title"))
    if len(t) > 20:
        ks.append("title:" + t)
    if not ks:      # no DOI, and a title too short or not in Latin script to match on
        ks.append("id:" + str(r.get("id") or r.get("url") or r.get("title")))
    return ks


def norm_journal(name):
    """Journal name reduced to what should match across sources and lists."""
    s = unicodedata.normalize("NFKD", html.unescape(name or "")).lower()
    s = re.sub(r"\([^)]*\)", " ", s)             # acronyms and notes in parentheses
    s = re.sub(r"[^a-z0-9]+", " ", s.replace("&", " and ")).strip()
    return re.sub(r"^the ", "", s)


def predatory_names():
    """{normalized name: name as listed} for the predatory-journal list, if present."""
    if not PREDATORY.exists():
        return {}
    out = {}
    for row in csv.reader(PREDATORY.open(encoding="utf-8")):
        name = row[-1].strip() if row else ""
        # A hijacker trades under a legitimate journal's name; a name match would
        # remove the legitimate journal, so those entries cannot be used.
        if name and "hijack" not in name.lower() and norm_journal(name):
            out.setdefault(norm_journal(name), name)
    return out


def predatory_exceptions():
    """Hand-checked name matches that are a different venue from the listed journal.

    Each row names the journal as normalized and either a DOI prefix (every record
    of that venue) or one record id (a record without a DOI).
    """
    if not PREDATORY_EXCEPTIONS.exists():
        return []
    return [(norm_journal(r["journal_as_listed"]), r["doi_prefix"].strip().lower(),
             r["record_id"].strip()) for r in csv.DictReader(PREDATORY_EXCEPTIONS.open())]


def sources_for(variant):
    """Every source with a result file for this variant — scripted or hand-imported."""
    names = {Path(f).name.split(f"_{variant}_")[0]
             for f in glob.glob(str(RESULTS / f"*_{variant}_*.json"))}
    return sorted(names)


def latest(source, variant):
    files = glob.glob(str(RESULTS / f"{source}_{variant}_*.json"))
    return max(files, key=os.path.getmtime) if files else None


# ----------------------------------------------------------------- backfill

def _crossref(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
    q = urllib.parse.urlencode(with_contact({}))
    url += f"?{q}" if q else ""
    m = json.loads(urllib.request.urlopen(urllib.request.Request(
        url, headers={"User-Agent": UA}), timeout=60).read())["message"]
    ab = m.get("abstract")
    return " ".join(re.sub(r"<[^>]+>", " ", ab).split()) if ab else None


def _landing(doi):
    req = urllib.request.Request("https://doi.org/" + doi, headers={
        "User-Agent": f"Mozilla/5.0 ({UA})", "Accept": "text/html"})
    h = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
    for p in META:
        m = re.search(p, h, re.I | re.S)
        if m:
            return html.unescape(" ".join(m.group(1).split()))
    return None


def _s2_title(title):
    """Abstract of the best title match on Semantic Scholar, if it is the same paper.

    A paper with no abstract under its SSRN DOI often exists as an arXiv, NBER or
    journal version that has one. The match is accepted only if the normalized
    titles are near-identical, so a different paper cannot donate its abstract.
    """
    url = ("https://api.semanticscholar.org/graph/v1/paper/search/match?"
           + urllib.parse.urlencode({"query": title, "fields": "title,abstract"}))
    for attempt in range(6):
        try:
            d = json.loads(urllib.request.urlopen(urllib.request.Request(
                url, headers={"User-Agent": UA}), timeout=60).read())
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None                      # no match at all
            if e.code != 429 or attempt == 5:
                raise
            time.sleep(30)                       # shared unkeyed pool: congestion
    hit = (d.get("data") or [None])[0]
    if not hit or not hit.get("abstract"):
        return None
    same = difflib.SequenceMatcher(None, norm_title(title), norm_title(hit["title"])).ratio()
    return " ".join(hit["abstract"].split()) if same >= 0.92 else None


def backfill_titles(entries, cache, log=print):
    """Title-match route for records still without an abstract after the DOI routes."""
    todo = [e for e in entries if not e["abstract"] and e.get("title")
            and "title:" + norm_title(e["title"]) not in cache]
    for i, e in enumerate(todo, 1):
        key = "title:" + norm_title(e["title"])
        entry = {"abstract": None, "via": None, "status": [],
                 "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        try:
            ab = _s2_title(e["title"])
            entry["status"].append(f"s2_title_match:{'hit' if ab else 'none'}")
            if ab:
                entry.update(abstract=ab, via="s2_title_match")
        except Exception as ex:  # noqa: BLE001 — record and move on
            entry["status"].append(f"s2_title_match:{getattr(ex, 'code', type(ex).__name__)}")
        cache[key] = entry
        time.sleep(1.5)
        if i % 20 == 0:
            BACKFILL.write_text(json.dumps(cache, indent=1))
            log(f"   title-matched {i}/{len(todo)}")
    BACKFILL.write_text(json.dumps(cache, indent=1))
    return cache


def backfill_s2_batch(dois, cache, log=print):
    """Semantic Scholar by DOI, 500 per request, for DOIs Crossref and the landing page
    could not fill (one request instead of one title search per record)."""
    todo = [d for d in dois if d in cache and not cache[d].get("abstract")
            and not any(s.startswith("s2_doi_batch") for s in cache[d].get("status", []))]
    url = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=title,abstract"
    for i in range(0, len(todo), 500):
        chunk = todo[i:i + 500]
        body = json.dumps({"ids": [f"DOI:{d}" for d in chunk]}).encode()
        res = None
        for attempt in range(6):
            try:
                req = urllib.request.Request(url, data=body, method="POST",
                                             headers={"User-Agent": UA, "Content-Type": "application/json"})
                res = json.loads(urllib.request.urlopen(req, timeout=120).read())
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == 5:
                    log(f"   s2 DOI batch: HTTP {e.code}; skipped {len(chunk)} DOIs")
                    break
                time.sleep(30)
            except Exception as e:  # noqa: BLE001
                log(f"   s2 DOI batch: {type(e).__name__}; skipped {len(chunk)} DOIs")
                break
        if res is None:
            continue
        hits = 0
        for d, r in zip(chunk, res):
            ab = " ".join(((r or {}).get("abstract") or "").split())
            cache[d]["status"].append(f"s2_doi_batch:{'hit' if ab else 'none'}")
            if ab:
                cache[d].update(abstract=ab, via="s2_doi_batch")
                hits += 1
        log(f"   s2 DOI batch: {hits} of {len(chunk)} filled")
        BACKFILL.write_text(json.dumps(cache, indent=1))
        time.sleep(3)
    return cache


def backfill(dois, cache, log=print):
    """Try Crossref, then the landing page, for each DOI not yet in the cache."""
    # SSRN's *website* answers scripts with a 403 (Cloudflare), so its landing page
    # is skipped — but Crossref is a separate service SSRN deposits into, and it
    # holds abstracts for many SSRN papers. Retry SSRN DOIs cached by the earlier
    # version of this function, which skipped them entirely.
    todo = [d for d in dois if d not in cache or
            cache[d].get("status") == ["ssrn:not-scriptable (HTTP 403)"]]
    for i, d in enumerate(todo, 1):
        entry = {"abstract": None, "via": None, "status": [],
                 "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        steps = (("crossref", _crossref),) if d.startswith("10.2139/ssrn") else \
            (("crossref", _crossref), ("landing_meta", _landing))
        for via, fn in steps:
            try:
                ab = fn(d)
                entry["status"].append(f"{via}:{'hit' if ab else 'none'}")
                if ab:
                    entry.update(abstract=ab, via=via)
                    break
            except Exception as e:  # noqa: BLE001 — record and move on
                entry["status"].append(f"{via}:{getattr(e, 'code', type(e).__name__)}")
            time.sleep(0.6)
        cache[d] = entry
        if i % 20 == 0:
            BACKFILL.write_text(json.dumps(cache, indent=1))
            log(f"   backfilled {i}/{len(todo)}")
    BACKFILL.write_text(json.dumps(cache, indent=1))
    for d in dois:
        if d.startswith("10.2139/ssrn") and not cache[d].get("abstract"):
            cache[d]["status"].append("ssrn_landing:not-scriptable (HTTP 403)")
    return cache


# --------------------------------------------------------------------- main

POOL_FILES = ("pool.jsonl", "pool_dropped.jsonl", "pool_excluded.jsonl",
              "T1_pool.jsonl", "T2_pool.jsonl", "T3_pool.jsonl",
              "T1_pool_dropped.jsonl", "T2_pool_dropped.jsonl", "T3_pool_dropped.jsonl",
              "T1_pool_excluded.jsonl", "T2_pool_excluded.jsonl", "T3_pool_excluded.jsonl")


def prior_ids():
    """{key: record_id} from every pool file already on disk, so ids stay stable."""
    out = {}
    for name in POOL_FILES:
        f = OUT / name
        if not f.exists():
            continue
        for line in f.open(encoding="utf-8"):
            e = json.loads(line)
            for k in keys(e):
                out.setdefault(k, e["record_id"])
            for d in e.get("dois") or []:
                out.setdefault("doi:" + d.lower(), e["record_id"])
    return out


def record_id(members, prior):
    """The id an earlier pool gave any version of this paper, else sha1 of the best key."""
    ks = sorted({k for _, _, r, _ in members for k in keys(r)})
    seen = sorted({prior[k] for k in ks if k in prior})
    if seen:
        return seen[0], seen[1:], True
    best = next((k for k in ks if k.startswith("doi:")), None) or \
        next((k for k in ks if k.startswith("arxiv:")), None) or ks[0]
    return hashlib.sha1(best.encode()).hexdigest()[:12], [], False


def load_rows(variants):
    rows, windows = [], {}
    for v in variants:
        tier = v.split(".")[0]
        for s in sources_for(v):
            f = latest(s, v)
            if not f:
                continue
            d = json.load(open(f))
            windows[f"{s}/{v}"] = tuple(d.get("window") or ())
            rows += [(s, True, r, tier) for r in d["records"]]
            rows += [(s, False, r, tier) for r in d.get("unverified", [])]
    if len(set(windows.values())) > 1:
        print("WARNING: the result files do not share one search window:", file=sys.stderr)
        for k, w in sorted(windows.items()):
            print(f"   {k:<28} {w}", file=sys.stderr)
    return rows


def cluster(rows):
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i, (_, _, r, _) in enumerate(rows):
        for k in keys(r):
            parent[find(f"#{i}")] = find(k)
    clusters = {}
    for i, row in enumerate(rows):
        clusters.setdefault(find(f"#{i}"), []).append(row)
    return clusters


def projection(e, tier):
    """The flat, single-tier view of a merged entry (what the per-tier files hold)."""
    return dict(e, sources=e["sources_by_tier"].get(tier, []),
                verified_by_filter=e["verified_by_filter"].get(tier, False),
                matched=e["matched"].get(tier))


def write_manual_sheet(missing, cache):
    """One sheet for all tiers; a row typed by hand is never dropped."""
    prior = {m["record_id"]: m for m in csv.DictReader(MANUAL.open())} if MANUAL.exists() else {}
    rows = {}
    for e in sorted(missing, key=lambda e: e["title"] or ""):
        link = f"https://doi.org/{e['doi']}" if e["doi"] else (e["url"] or "")
        why = "; ".join((cache.get(e["doi"]) or {}).get("status", [])) if e["doi"] else "no DOI"
        rows[e["record_id"]] = {"record_id": e["record_id"],
                                "tier": "|".join(e["retrieved_by"]), "title": e["title"],
                                "link": link, "why_missing": why,
                                "abstract": (prior.get(e["record_id"]) or {}).get("abstract", "")}
    for rid, m in prior.items():
        if rid not in rows and (m.get("abstract") or "").strip():
            rows[rid] = m
    with MANUAL.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "tier", "title", "link", "why_missing",
                                          "abstract"])
        w.writeheader()
        w.writerows(rows.values())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--variant", help="one tier's search, e.g. T1.primary (per-tier files only)")
    g.add_argument("--variants", help="comma-separated, e.g. T1.primary,T2.primary,T3.primary "
                                      "(merged pool plus per-tier files)")
    ap.add_argument("--backfill", action="store_true",
                    help="fetch missing abstracts (Crossref, then landing page); cached")
    ap.add_argument("--drop-no-abstract", action="store_true",
                    help="set aside records that still have no abstract as not retrievable")
    a = ap.parse_args()
    variants = [v.strip() for v in (a.variants or a.variant or "T1.primary").split(",")]
    merged = bool(a.variants)
    tiers = [v.split(".")[0] for v in variants]
    OUT.mkdir(parents=True, exist_ok=True)
    prior_abstract = {}                      # abstracts of the last build, to spot records to screen again
    if (OUT / "pool.jsonl").exists():
        for line in (OUT / "pool.jsonl").open(encoding="utf-8"):
            e = json.loads(line)
            prior_abstract[e["record_id"]] = e.get("abstract") or ""

    # 1. load, 2. de-duplicate (across tiers too)
    rows = load_rows(variants)
    if not rows:
        print(f"no result files for {variants} in {RESULTS}", file=sys.stderr)
        return 1
    clusters = cluster(rows)

    # 3. abstracts
    cache = json.loads(BACKFILL.read_text()) if BACKFILL.exists() else {}
    manual = {}
    if MANUAL.exists():
        for m in csv.DictReader(MANUAL.open()):
            if (m.get("abstract") or "").strip():
                manual[m["record_id"]] = m["abstract"].strip()
    prior = prior_ids()

    pool, need = [], []
    for members in clusters.values():
        with_abs = [r for _, _, r, _ in members if r.get("abstract")]
        rep = dict(max(with_abs or [m[2] for m in members],
                       key=lambda r: len(r.get("abstract") or "")))
        rid, other_ids, reused = record_id(members, prior)
        dois = sorted({(r.get("doi") or "").lower() for _, _, r, _ in members if r.get("doi")})
        here = sorted({t for _, _, _, t in members})
        entry = {
            "record_id": rid,
            "title": rep.get("title"),
            "abstract": rep.get("abstract"),
            "abstract_source": "search" if rep.get("abstract") else None,
            "date": rep.get("date") or rep.get("published"),
            "doi": dois[0] if dois else None,
            "dois": dois,
            "arxiv_id": next((r.get("arxiv_id") for _, _, r, _ in members if r.get("arxiv_id")),
                             None),
            "url": rep.get("url"),
            "venue": rep.get("venue"),
            "venues": sorted({r["venue"] for _, _, r, _ in members if r.get("venue")}),
            "authors": rep.get("authors") or [],
            "doc_types": sorted({str(r["type"]) for _, _, r, _ in members if r.get("type")}),
            "sources": sorted({s for s, _, _, _ in members}),
            "sources_by_tier": {t: sorted({s for s, _, _, tt in members if tt == t}) for t in here},
            "retrieved_by": here,
            "verified_by_filter": {t: any(v for _, v, _, tt in members if tt == t) for t in here},
            # which terms matched in each row, from a version the filter verified
            "matched": {t: next((r["matched"] for _, v, r, tt in members
                                 if tt == t and v and r.get("matched")), None) for t in here},
            "merged_ids": other_ids,
            "dropped_tiers": {},
        }
        entry["_reused"] = reused
        if not entry["abstract"]:
            need.append(entry)
        pool.append(entry)

    if a.backfill:
        dois = [e["doi"] for e in need if e["doi"]]
        print(f"backfilling abstracts for {len(dois)} DOIs (cached where known)")
        cache = backfill(dois, cache)
        cache = backfill_s2_batch(dois, cache)

    def apply(e):
        tkey = "title:" + norm_title(e.get("title"))
        if e["record_id"] in manual:
            e["abstract"], e["abstract_source"] = manual[e["record_id"]], "manual"
        elif e["doi"] and (cache.get(e["doi"]) or {}).get("abstract"):
            e["abstract"] = cache[e["doi"]]["abstract"]
            e["abstract_source"] = cache[e["doi"]]["via"]
        elif (cache.get(tkey) or {}).get("abstract"):
            e["abstract"] = cache[tkey]["abstract"]
            e["abstract_source"] = cache[tkey]["via"]

    for e in need:
        apply(e)
    if a.backfill:
        still = [e for e in need if not e["abstract"]]
        print(f"title-matching {len(still)} records still without an abstract")
        cache = backfill_titles(still, cache)
        for e in still:
            apply(e)

    # 4. re-filter, per tier, records that entered flagged but now have an abstract
    blocks = load_blocks()
    groups = {v.split(".")[0]: variant_groups(v, blocks) for v in variants}
    kept, dropped = [], []
    for e in pool:
        for t in list(e["retrieved_by"]):
            if not e["verified_by_filter"][t] and e["abstract"]:
                ok = refine([e], groups[t])[0]
                if ok:
                    e["verified_by_filter"][t] = True
                    e["matched"][t] = ok[0]["matched"]
                else:
                    e["dropped_tiers"][t] = ("failed the exact filter once its abstract was "
                                             f"found ({e['abstract_source']})")
                    e["retrieved_by"].remove(t)
        if e["retrieved_by"]:
            kept.append(e)
        else:
            dropped.append(dict(e, drop_reason="failed the exact filter of every tier that "
                                               f"retrieved it ({e['abstract_source']})"))

    # 5. flag records published in a journal on the predatory-journal list (kept)
    listed, excluded = predatory_names(), []
    exceptions = predatory_exceptions()

    def other_venue(e, name):
        return any(j == name and ((pre and any(d.startswith(pre) for d in e["dois"]))
                                  or rid == e["record_id"]) for j, pre, rid in exceptions)

    for e in kept:
        e["predatory_list"] = next((listed[n] for n in map(norm_journal, e["venues"])
                                    if n in listed and not other_venue(e, n)), None) if listed else None

    # 5b. paper identity (identity.py): versions of one paper under different titles or DOIs are
    # merged, records that share only a generic title stay apart, borderline pairs are kept apart
    from .identity import RESCREEN_BELOW, jaccard, link, prefer_ids, tokens, write_review
    kept, duplicates, review, _counts = link(kept, prefer_ids())
    for d in duplicates:
        d["exclude_reason"] = d["drop_reason"]
    dropped.extend(duplicates)
    write_review(review)
    # a record carried over from the last build whose abstract changed is screened again
    changed = [e["record_id"] for e in kept
               if prior_abstract.get(e["record_id"]) and e.get("abstract")
               and jaccard(tokens(prior_abstract[e["record_id"]]), tokens(e["abstract"])) < RESCREEN_BELOW]
    (ABSTRACT / "rescreen.csv").write_text("record_id\n" + "".join(r + "\n" for r in sorted(changed)))

    # 6. not retrievable: no abstract after every route; set aside, not screened from the title
    unretrievable = []
    if a.drop_no_abstract:
        unretrievable = [dict(e, exclude_reason="no abstract retrievable (Crossref, landing page, "
                              "Semantic Scholar, Zotero Connector, hand search)")
                         for e in kept if not e["abstract"]]
        kept = [e for e in kept if e["abstract"]]
    missing = [e for e in kept if not e["abstract"]]
    for e in kept:
        e["needs_manual_abstract"] = not e["abstract"]

    def dump(path, entries, key=lambda e: e["record_id"]):
        with path.open("w", encoding="utf-8") as f:
            for e in sorted(entries, key=key):
                f.write(json.dumps({k: v for k, v in e.items() if not k.startswith("_")},
                                   ensure_ascii=False) + "\n")

    if merged:
        dump(OUT / "pool.jsonl", kept)
        dump(OUT / "pool_dropped.jsonl", dropped)
        dump(OUT / "pool_excluded.jsonl", excluded)
        dump(OUT / "pool_no_abstract.jsonl", unretrievable)
    for t in tiers:
        dump(OUT / f"{t}_pool.jsonl", [projection(e, t) for e in kept if t in e["retrieved_by"]])
        dump(OUT / f"{t}_pool_dropped.jsonl",
             [dict(projection(e, t), drop_reason=e["dropped_tiers"][t])
              for e in kept + dropped + excluded if t in e["dropped_tiers"]])
        dump(OUT / f"{t}_pool_excluded.jsonl",
             [projection(e, t) for e in excluded if t in e["retrieved_by"]])
        dump(OUT / f"{t}_pool_no_abstract.jsonl",
             [projection(e, t) for e in unretrievable if t in e["retrieved_by"]])
    write_manual_sheet(missing or unretrievable, cache)

    src = {}
    for e in kept:
        src[e["abstract_source"] or "none"] = src.get(e["abstract_source"] or "none", 0) + 1
    print(f"{', '.join(variants)}: {len(rows):,} records from "
          f"{len({r[0] for r in rows})} sources -> {len(clusters):,} unique papers")
    print(f"   dropped after abstract backfill (failed the exact filter): {len(dropped):,} papers"
          + (f"; dropped from one tier only: "
             f"{sum(1 for e in kept if e['dropped_tiers']):,}" if merged else ""))
    print(f"   merged as versions of one paper (identity.py): {len(duplicates):,}; borderline pairs {len(review)} "
          f"kept apart -> identity_borderline.csv; abstracts changed since the last build, to screen again: {len(changed)} -> rescreen.csv")
    print(f"   flagged and kept, journal on the predatory-journal list: "
          f"{sum(1 for e in kept if e.get('predatory_list')):,}"
          + ("" if listed else f"   (no list at {PREDATORY.relative_to(ROOT)}; step skipped)"))
    if a.drop_no_abstract:
        print(f"   set aside as not retrievable (no abstract after every route): {len(unretrievable):,}")
    print(f"   pool: {len(kept):,}   abstracts by source: {src}")
    if merged:
        by = {t: sum(1 for e in kept if t in e["retrieved_by"]) for t in tiers}
        only = {t: sum(1 for e in kept if e["retrieved_by"] == [t]) for t in tiers}
        print(f"   by tier: {by}   only that tier: {only}")
        print(f"   record ids reused from earlier pool files: "
              f"{sum(1 for e in kept if e['_reused']):,} of {len(kept):,}")
    print(f"   still without an abstract: {len(missing):,} -> {MANUAL.relative_to(ROOT)}")
    print(f"   wrote {(OUT / 'pool.jsonl').relative_to(ROOT) if merged else ''} "
          f"{' '.join(f'{t}_pool.jsonl' for t in tiers)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
