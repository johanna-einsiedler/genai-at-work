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

Writes:
  search/screening/<tier>_pool.jsonl        one line per unique paper
  search/screening/<tier>_pool_dropped.jsonl flagged records that failed the
                                             filter once their abstract was found
  search/screening/manual_abstracts.csv     rows still needing an abstract
"""

import argparse
import csv
import glob
import hashlib
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..search.localfilter import refine  # noqa: E402
from ..search.render import load_blocks, variant_groups  # noqa: E402
from ..search.sources.base import CONTACT  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "search" / "results"
OUT = ROOT / "search" / "screening"
BACKFILL = OUT / "abstract_backfill.json"
MANUAL = OUT / "manual_abstracts.csv"
SOURCES = ["s2", "arxiv", "nber", "ssrn", "ilo", "imf", "bpea", "brookings"]
UA = f"49-AI-review-screening (mailto:{CONTACT})"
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
    return ks


def latest(source, variant):
    files = glob.glob(str(RESULTS / f"{source}_{variant}_*.json"))
    return max(files, key=os.path.getmtime) if files else None


# ----------------------------------------------------------------- backfill

def _crossref(doi):
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}?mailto={CONTACT}"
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
    for s in SOURCES:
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
            "arxiv_id": next((r.get("arxiv_id") for _, _, r in members if r.get("arxiv_id")), None),
            "url": rep.get("url"),
            "venue": rep.get("venue"),
            "authors": rep.get("authors") or [],
            "sources": sorted({s for s, _, _ in members}),
            "verified_by_filter": any(v for _, v, _ in members),
        }
        if not entry["abstract"]:
            need.append(entry)
        pool.append(entry)

    if a.backfill:
        dois = [e["doi"] for e in need if e["doi"]]
        print(f"backfilling abstracts for {len(dois)} DOIs (cached where known)")
        cache = backfill(dois, cache)
    for e in need:
        if e["record_id"] in manual:
            e["abstract"], e["abstract_source"] = manual[e["record_id"]], "manual"
        elif e["doi"] and (cache.get(e["doi"]) or {}).get("abstract"):
            e["abstract"] = cache[e["doi"]]["abstract"]
            e["abstract_source"] = cache[e["doi"]]["via"]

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
    print(f"   pool: {len(kept):,}   abstracts by source: {src}")
    print(f"   still without an abstract: {len(missing):,} -> {MANUAL.relative_to(ROOT)}")
    print(f"   wrote {(OUT / f'{tier}_pool.jsonl').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
