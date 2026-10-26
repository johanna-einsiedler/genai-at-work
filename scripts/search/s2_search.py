#!/usr/bin/env python3
"""Semantic Scholar: broad engine retrieval, then EXACT Boolean refinement locally.

Same method as arxiv_search.py, with two differences that follow from how
Semantic Scholar behaves:

  * It handles a real Boolean without timing out, so the download can be
    narrower: rows 1 AND 2 of the variant (technology AND population), which
    for T1 is ~57k records against ~123k for the technology block on arXiv.
    One download serves every variant sharing those two rows.
    The engine query uses the FULL term lists — including terms dropped for
    engine precision in blocks.json `stem_unsafe`. Stemming only adds
    matches, so the full query is a guaranteed superset of the exact result;
    dropping a term here would silently lose papers.

  * It withholds ~6% of abstracts (publisher licensing) while still indexing
    them. Such a record often cannot be checked locally. Rather than drop it,
    we ask the engine for the IDs matching the FULL variant; a no-abstract
    record the engine matches is kept in a separate, flagged `unverified`
    list for screening.

    python3 -m scripts.search.s2_search --tier T1
    python3 -m scripts.search.s2_search --variant T1.primary --refine-only

Set S2_API_KEY for a free key; unkeyed access is rate-limited to roughly one
request per second and answers HTTP 429 readily. Downloads are cached per
year under data/search/raw/s2/; the current year is always re-pulled.
"""

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.parse
from datetime import date, datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .localfilter import in_window, refine, store  # noqa: E402
from .render import (_clause, frozen_window, group_terms, load_blocks,  # noqa: E402
                     variant_groups)
from .sources.base import SourceError, fetch  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import SEARCH_RAW  # noqa: E402
CACHE = SEARCH_RAW / "s2"
API = "https://api.semanticscholar.org/graph/v1/paper/search/bulk"
FIELDS = "title,abstract,year,publicationDate,venue,externalIds,authors,publicationTypes"
KEY = os.environ.get("S2_API_KEY")
DELAY = 0.2 if KEY else 1.5


def s2_query(groups):
    """Full-term Boolean in S2 bulk syntax. No stem_unsafe drop: must be a superset."""
    out = []
    for i, g in enumerate(groups):
        c = _clause(g, "semanticscholar", joiner=" | ")
        out.append(c if i == 0 else f"+{c}")
    return " ".join(out)


def _get(params, patience=10):
    """GET with extra patience for 429s.

    The unkeyed pool is shared by every anonymous client, so a 429 means
    congestion, not a quota: fetch()'s own backoff (~90 s) gave up mid-2025
    on the first run. Wait a further minute and retry, up to `patience` times.
    """
    url = f"{API}?" + urllib.parse.urlencode(params)
    for attempt in range(patience + 1):
        time.sleep(DELAY)
        try:
            return fetch(url, headers={"x-api-key": KEY} if KEY else None, timeout=180)
        except SourceError as e:
            if "429" not in str(e) or attempt == patience:
                raise
            print(f"      rate-limited; waiting 60 s ({attempt + 1}/{patience})", flush=True)
            time.sleep(60)


def _record(p):
    ext = p.get("externalIds") or {}
    return {
        "s2_id": p.get("paperId"),
        "title": " ".join((p.get("title") or "").split()),
        "abstract": " ".join((p.get("abstract") or "").split()) or None,
        "date": p.get("publicationDate") or (str(p["year"]) if p.get("year") else None),
        "year": p.get("year"),
        "venue": p.get("venue") or None,
        "doi": (ext.get("DOI") or "").lower() or None,
        "arxiv_id": ext.get("ArXiv"),
        "authors": [a.get("name") for a in (p.get("authors") or [])],
        "types": p.get("publicationTypes") or [],
        "url": f"https://www.semanticscholar.org/paper/{p.get('paperId')}",
    }


def _pull(query, year, fields, log):
    """Every record for one query and one year, following continuation tokens."""
    params = {"query": query, "year": str(year)}
    if fields:
        params["fields"] = fields
    got, total, token = {}, None, None
    while True:
        d = _get(dict(params, **({"token": token} if token else {})))
        total = d.get("total", 0) if total is None else total
        for p in d.get("data") or []:
            got[p["paperId"]] = p
        token = d.get("token")
        if not token:
            break
    return got, total


def cached_pull(kind, query, years, fields, refresh, offline, log=print):
    """Year-sliced, cached download. Returns ({id: raw}, info)."""
    qdir = CACHE / kind / hashlib.sha1(query.encode()).hexdigest()[:12]
    qdir.mkdir(parents=True, exist_ok=True)
    (qdir / "query.txt").write_text(query + "\n")
    mpath = qdir / "manifest.json"
    man = json.loads(mpath.read_text()) if mpath.exists() else {}
    this_year = date.today().year
    out, short = {}, []
    for y in years:
        f = qdir / f"{y}.jsonl"
        m = man.get(str(y))
        reusable = f.exists() and m and (offline or (
            m["retrieved"] >= m["expected"] and y < this_year))
        if not reusable or (refresh and not offline):
            if offline:
                raise SystemExit(f"--refine-only: {kind} {y} not cached; run without it")
            got, total = _pull(query, y, fields, log)
            with f.open("w") as fh:
                for p in got.values():
                    fh.write(json.dumps(p) + "\n")
            man[str(y)] = {"expected": total, "retrieved": len(got),
                           "harvested_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
            mpath.write_text(json.dumps(man, indent=1, sort_keys=True))
            flag = "   <-- SHORTFALL" if len(got) < total else ""
            log(f"   {kind:<9} {y}  {len(got):>7,} / {total:,}{flag}")
        for line in f.open():
            p = json.loads(line)
            out[p["paperId"]] = p
        m = man[str(y)]
        if m["retrieved"] < m["expected"]:
            short.append(y)
    return out, {"query": query, "query_hash": qdir.name,
                 "expected": sum(man[str(y)]["expected"] for y in years),
                 "retrieved": sum(man[str(y)]["retrieved"] for y in years),
                 "shortfall_years": short}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--variant")
    g.add_argument("--tier")
    ap.add_argument("--download-rows", type=int, default=2,
                    help="how many of the variant's rows to put in the engine query "
                         "(default 2: technology AND population). More rows means a much "
                         "smaller download and is still a guaranteed superset, because the "
                         "query uses the full term lists and stemming only adds matches — "
                         "for T2, rows 1-3 give 4,199 records instead of 163,743.")
    ap.add_argument("--date-to", help="window end (default: the frozen window, else today)")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--refine-only", action="store_true",
                    help="never hit the network; refine whatever is cached")
    ap.add_argument("--exclude", default="",
                    help="comma-separated terms to leave out of the LOCAL filter only")
    ap.add_argument("--blocks")
    a = ap.parse_args()

    blocks = load_blocks(a.blocks)
    variants = ([a.variant] if a.variant else
                [k for k, v in blocks["variants"].items() if v.get("tier") == a.tier])
    if not variants:
        print(f"no variants for tier {a.tier!r}", file=sys.stderr)
        return 2
    fz = next((w for w in (frozen_window(v, blocks) for v in variants) if w), None)
    d0 = date.fromisoformat(fz[0] if fz else blocks["date_from"])
    d1 = date.fromisoformat(a.date_to or (fz[1] if fz else str(date.today())))
    years = list(range(d0.year, d1.year + 1))
    exclude = [t.strip() for t in a.exclude.split(",") if t.strip()]
    if not KEY and not a.refine_only:
        print("note: no S2_API_KEY; unkeyed access is slow and 429-prone", file=sys.stderr)

    # Group variants by the rows that go into the engine query, then merge a
    # group into a broader one whose every row is a superset of it (T1's
    # generic_only uses A1 where primary uses A1|A2, so it rides along).
    def rows_of(v):
        return tuple(blocks["variants"][v]["groups"][:a.download_rows])

    by_dl = {}
    for v in variants:
        by_dl.setdefault(rows_of(v), []).append(v)

    def covered_by(small, big):
        return len(small) == len(big) and all(
            set(s.split("|")) <= set(bg.split("|")) for s, bg in zip(small, big))

    merged = {}
    for key in sorted(by_dl, key=lambda k: -sum(len(x) for x in k)):
        host = next((h for h in merged if covered_by(key, h)), None)
        merged.setdefault(host or key, []).extend(by_dl[key])

    for key, vs in merged.items():
        dl_groups = [group_terms(g, blocks) for g in key]
        q = s2_query(dl_groups)
        print(f"download on [{' AND '.join(key)}], years {years[0]}..{years[-1]}")
        raw, info = cached_pull("download", q, years, FIELDS, a.refresh, a.refine_only)
        # The query filters by year only, so the window's end is enforced here.
        records = [r for r in (_record(p) for p in raw.values()) if in_window(r, d1)]
        no_abs = sum(1 for r in records if not r["abstract"])
        print(f"   {len(records):,} records; {no_abs:,} ({no_abs / max(len(records), 1):.1%}) "
              "without an abstract")
        if info["shortfall_years"]:
            print(f"   WARNING: shortfall in {info['shortfall_years']}; re-run to retry")

        for v in vs:
            # Engine judgement on the FULL variant, used only for records the
            # local filter cannot check because the abstract is withheld.
            vq = s2_query(variant_groups(v, blocks))
            ids, vinfo = cached_pull("engine", vq, years, None, a.refresh, a.refine_only,
                                     log=lambda s: None)
            engine_ids = set(ids)
            kept, _, _ = refine(records, variant_groups(v, blocks),
                                exclude)
            kept_ids = {r["s2_id"] for r in kept}
            unverified = [dict(r, engine_matched=True) for r in records
                          if not r["abstract"] and r["s2_id"] not in kept_ids
                          and r["s2_id"] in engine_ids]
            broad = {"download_rows": list(key), **info,
                     "engine_variant_query": vq, "engine_variant_hits": vinfo["retrieved"]}
            store("s2", v, blocks, records, broad, d0, d1, exclude,
                  sort_key="date", unverified=unverified)
    return 0


if __name__ == "__main__":
    sys.exit(main())
