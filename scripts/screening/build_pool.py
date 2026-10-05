#!/usr/bin/env python3
"""Merge one tier's search results across all sources into the screening pool.

    python3 -m scripts.screening.build_pool --variant T1.primary
    python3 -m scripts.screening.build_pool --variant T1.primary --backfill

Steps:
  1. Load the latest result file per source for the variant (records the local
     exact filter verified, plus the flagged `unverified` ones).
  2. De-duplicate across sources: union-find on DOI, arXiv id (version
     stripped) and normalized title. Every source a paper came from is kept.
  3. Abstracts for records that have none, from (in order) the cached
     backfill, publisher landing pages, and search/screening/manual_abstracts.csv
     — the sheet a person fills for what no machine route reaches (SSRN blocks
     scripts with a 403; some records have no DOI).
     --backfill tries Crossref by DOI, then the DOI landing page's
     citation_abstract / dc.description / og:description meta tag, and caches
     every answer (including "none") in abstract_backfill.json.
  4. A record that only came in flagged, but now has an abstract, is re-run
     through the exact filter: it becomes verified or is dropped with the
     reason recorded. The filter is the same one every source used.
  5. Records published in a journal on the predatory-journal list
     (search/screening/predatory_journals.csv; its origin and retrieval date
     are in predatory_journals.source.json) are removed before screening and
     written to their own file. A record is removed if any of its versions
     appeared in a listed journal. Journal names are compared after
     normalization; entries the list marks as hijackers of a legitimate
     journal are skipped, because the legitimate journal carries the same name.
     The list gives names only, and some are shared with unrelated venues
     ("Healthcare" is an MDPI journal and an Elsevier one), so matches checked
     by hand and found to be a different venue are listed in
     predatory_exceptions.csv and kept.

Writes:
  search/screening/<tier>_pool.jsonl        one line per unique paper
  search/screening/<tier>_pool_dropped.jsonl flagged records that failed the
                                             filter once their abstract was found
  search/screening/<tier>_pool_excluded.jsonl records in a listed predatory journal
  search/screening/manual_abstracts.csv     rows still needing an abstract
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
RESULTS = ROOT / "search" / "results"
OUT = ROOT / "search" / "screening"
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

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--variant", default="T1.primary")
    ap.add_argument("--backfill", action="store_true",
                    help="fetch missing abstracts (Crossref, then landing page); cached")
    a = ap.parse_args()
    tier = a.variant.split(".")[0]
    OUT.mkdir(parents=True, exist_ok=True)

    # 1. load
    rows = []
    for s in sources_for(a.variant):
        f = latest(s, a.variant)
        if not f:
            continue
        d = json.load(open(f))
        rows += [(s, True, r) for r in d["records"]]
        rows += [(s, False, r) for r in d.get("unverified", [])]
    if not rows:
        print(f"no result files for {a.variant} in {RESULTS}", file=sys.stderr)
        return 1

    # 2. de-duplicate
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i, (_, _, r) in enumerate(rows):
        for k in keys(r):
            parent[find(f"#{i}")] = find(k)
    clusters = {}
    for i, row in enumerate(rows):
        clusters.setdefault(find(f"#{i}"), []).append(row)

    # 3. abstracts
    cache = json.loads(BACKFILL.read_text()) if BACKFILL.exists() else {}
    manual = {}
    if MANUAL.exists():
        for m in csv.DictReader(MANUAL.open()):
            if (m.get("abstract") or "").strip():
                manual[m["record_id"]] = m["abstract"].strip()

    def record_id(members):
        ks = sorted({k for _, _, r in members for k in keys(r)})
        best = next((k for k in ks if k.startswith("doi:")), None) or \
            next((k for k in ks if k.startswith("arxiv:")), None) or ks[0]
        return hashlib.sha1(best.encode()).hexdigest()[:12]

    pool, need = [], []
    for members in clusters.values():
        with_abs = [r for _, _, r in members if r.get("abstract")]
        rep = dict(max(with_abs or [m[2] for m in members],
                       key=lambda r: len(r.get("abstract") or "")))
        rid = record_id(members)
        dois = sorted({(r.get("doi") or "").lower() for _, _, r in members if r.get("doi")})
        entry = {
            "record_id": rid,
            "title": rep.get("title"),
            "abstract": rep.get("abstract"),
            "abstract_source": "search" if rep.get("abstract") else None,
            "date": rep.get("date") or rep.get("published"),
            "doi": dois[0] if dois else None,
            "dois": dois,
            "arxiv_id": next((r.get("arxiv_id") for _, _, r in members if r.get("arxiv_id")), None),
            "url": rep.get("url"),
            "venue": rep.get("venue"),
            "venues": sorted({r["venue"] for _, _, r in members if r.get("venue")}),
            "authors": rep.get("authors") or [],
            "doc_types": sorted({str(r["type"]) for _, _, r in members if r.get("type")}),
            "sources": sorted({s for s, _, _ in members}),
            "verified_by_filter": any(v for _, v, _ in members),
            # which terms matched in each row, from a version the filter verified
            "matched": next((r["matched"] for _, v, r in members if v and r.get("matched")),
                            None),
        }
        if not entry["abstract"]:
            need.append(entry)
        pool.append(entry)

    if a.backfill:
        dois = [e["doi"] for e in need if e["doi"]]
        print(f"backfilling abstracts for {len(dois)} DOIs (cached where known)")
        cache = backfill(dois, cache)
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

    # 4. re-filter records that entered flagged but now have an abstract
    groups = variant_groups(a.variant, load_blocks())
    kept, dropped = [], []
    for e in pool:
        if not e["verified_by_filter"] and e["abstract"]:
            ok = refine([e], groups)[0]
            if ok:
                e["verified_by_filter"] = True
                e["matched"] = ok[0]["matched"]
            else:
                dropped.append(dict(e, drop_reason="failed the exact filter once its "
                                    f"abstract was found ({e['abstract_source']})"))
                continue
        kept.append(e)

    # 5. remove records published in a journal on the predatory-journal list
    listed, excluded = predatory_names(), []
    exceptions = predatory_exceptions()

    def other_venue(e, name):
        return any(j == name and ((pre and any(d.startswith(pre) for d in e["dois"]))
                                  or rid == e["record_id"]) for j, pre, rid in exceptions)

    if listed:
        screened = []
        for e in kept:
            hit = next((listed[n] for n in map(norm_journal, e["venues"])
                        if n in listed and not other_venue(e, n)), None)
            if hit:
                excluded.append(dict(e, exclude_reason="journal on the predatory-journal "
                                     f"list: {hit}"))
            else:
                screened.append(e)
        kept = screened
    with (OUT / f"{tier}_pool_excluded.jsonl").open("w") as f:
        for e in excluded:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")

    missing = [e for e in kept if not e["abstract"]]
    for e in kept:
        e["needs_manual_abstract"] = not e["abstract"]

    with (OUT / f"{tier}_pool.jsonl").open("w") as f:
        for e in sorted(kept, key=lambda e: e["record_id"]):
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    with (OUT / f"{tier}_pool_dropped.jsonl").open("w") as f:
        for e in dropped:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")

    # Manual sheet: keep whatever a person already typed.
    prior = {}
    if MANUAL.exists():
        prior = {m["record_id"]: m for m in csv.DictReader(MANUAL.open())}
    with MANUAL.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "tier", "title", "link", "why_missing",
                                          "abstract"])
        w.writeheader()
        for e in sorted(missing, key=lambda e: e["title"] or ""):
            link = f"https://doi.org/{e['doi']}" if e["doi"] else (e["url"] or "")
            why = "; ".join((cache.get(e["doi"]) or {}).get("status", [])) if e["doi"] \
                else "no DOI"
            w.writerow({"record_id": e["record_id"], "tier": tier, "title": e["title"],
                        "link": link, "why_missing": why,
                        "abstract": (prior.get(e["record_id"]) or {}).get("abstract", "")})

    src = {}
    for e in kept:
        src[e["abstract_source"] or "none"] = src.get(e["abstract_source"] or "none", 0) + 1
    print(f"{a.variant}: {len(rows):,} records from {len({r[0] for r in rows})} sources "
          f"-> {len(clusters):,} unique papers")
    print(f"   dropped after abstract backfill (failed exact filter): {len(dropped):,}")
    print(f"   removed, journal on the predatory-journal list: {len(excluded):,}"
          + ("" if listed else f"   (no list at {PREDATORY.relative_to(ROOT)}; step skipped)"))
    print(f"   pool: {len(kept):,}   abstracts by source: {src}")
    print(f"   still without an abstract: {len(missing):,} -> {MANUAL.relative_to(ROOT)}")
    print(f"   wrote {(OUT / f'{tier}_pool.jsonl').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
