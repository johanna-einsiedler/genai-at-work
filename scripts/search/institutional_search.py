#!/usr/bin/env python3
"""Institutional working-paper series: download whole, filter exactly, locally.

These series are small enough to take in full, so no search engine decides
what we see: every paper since date_from is downloaded and the shared exact
filter (localfilter.py) is applied. Routes, each established by probing:

  nber        OpenAlex source S2809516038 (NBER repository). 5,957 since 2022,
              ~93% with full abstracts. NBER's own API only gives 300-char
              snippets and Crossref gives none.
  imf         OpenAlex source S4210171147 (IMF Working Paper). ~99% abstracts.
  bpea        OpenAlex source S4210173904 (Brookings Papers on Econ. Activity).
  brookings   OpenAlex publisher P4310321493 (Brookings Institution Press).
  ilo         Crossref member 32269 (ILO, DOI prefix 10.54394). ~55% abstracts.
  ssrn        OpenAlex source S4210172589, ENGINE MODE: ~1.7M works is too many
              to take whole, and OpenAlex withholds SSRN abstracts, so records
              come from OpenAlex's own Boolean search on the full variant and
              cannot be verified locally.

Not scripted, by design:
  cepr        robots.txt on cepr.org disallows all crawling; not in OpenAlex or
              Crossref (no DOIs). Manual search; many CEPR DPs are co-issued as
              NBER/IMF/SSRN papers and arrive through those routes.
  brookings website reports / Hutchins working papers: in neither index. Manual.

Records without an abstract cannot be verified. Those whose TITLE matches the
technology row (row 1) are kept in the flagged `unverified` list; for SSRN the
engine's match on the full variant plays that role.

    python3 -m scripts.search.institutional_search --tier T1
    python3 -m scripts.search.institutional_search --tier T1 --sources nber,imf
    python3 -m scripts.search.institutional_search --tier T1 --refine-only

OpenAlex bills a filter-only page at ~1 credit and a search page at ~10, from a
free allowance of ~1000 per window; downloads here are filter-only except SSRN.
"""

import argparse
import json
import re
import sys
import time
import urllib.parse
from datetime import date, datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .localfilter import in_window, refine, store, term_regex  # noqa: E402
from .render import (frozen_window, load_blocks, render_openalex,  # noqa: E402
                     variant_groups)
from .sources.base import CONTACT, fetch  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "search" / "raw" / "institutional"

SOURCES = {
    "nber":      {"route": "openalex", "filter": "primary_location.source.id:S2809516038"},
    "imf":       {"route": "openalex", "filter": "primary_location.source.id:S4210171147"},
    "bpea":      {"route": "openalex", "filter": "primary_location.source.id:S4210173904"},
    "brookings": {"route": "openalex", "filter": "primary_location.source.host_organization:P4310321493"},
    "ilo":       {"route": "crossref", "member": 32269},
    "ssrn":      {"route": "openalex_engine", "filter": "primary_location.source.id:S4210172589"},
}
MANUAL = {
    "cepr": "cepr.org robots.txt disallows crawling; not in OpenAlex or Crossref. Manual.",
    "brookings_web": "Brookings website reports/working papers: not indexed. Manual.",
}
OA_FIELDS = "id,doi,display_name,publication_date,abstract_inverted_index,authorships,primary_location,type"


# ------------------------------------------------------------------ records

def _oa_abstract(inv):
    if not inv:
        return None
    pos = sorted((i, w) for w, idxs in inv.items() for i in idxs)
    return " ".join(w for _, w in pos) or None


def _oa_record(w, source):
    loc = w.get("primary_location") or {}
    return {
        "id": w["id"].split("/")[-1],
        "source_series": source,
        "title": " ".join((w.get("display_name") or "").split()),
        "abstract": _oa_abstract(w.get("abstract_inverted_index")),
        "date": w.get("publication_date"),
        "doi": (w.get("doi") or "").replace("https://doi.org/", "").lower() or None,
        "venue": (loc.get("source") or {}).get("display_name"),
        "authors": [(a.get("author") or {}).get("display_name")
                    for a in (w.get("authorships") or [])],
        "type": w.get("type"),
        "url": loc.get("landing_page_url") or w.get("doi") or w["id"],
    }


def _cr_record(it, source):
    issued = ((it.get("issued") or {}).get("date-parts") or [[None]])[0]
    ab = it.get("abstract")
    if ab:
        ab = " ".join(re.sub(r"<[^>]+>", " ", ab).split())
    return {
        "id": it.get("DOI"),
        "source_series": source,
        "title": " ".join(((it.get("title") or [""])[0]).split()),
        "abstract": ab or None,
        "date": "-".join(str(p).zfill(2) for p in issued) if issued and issued[0] else None,
        "doi": (it.get("DOI") or "").lower() or None,
        "venue": ((it.get("container-title") or [None]) or [None])[0],
        "authors": [" ".join(x for x in (a.get("given"), a.get("family")) if x)
                    for a in (it.get("author") or [])],
        "type": it.get("type"),
        "url": it.get("URL"),
    }


# --------------------------------------------------------------- downloads

def _oa_pages(filt, search=None, log=print):
    params = {"filter": filt + (f",title_and_abstract.search:{search}" if search else ""),
              "per-page": 200, "select": OA_FIELDS, "mailto": CONTACT, "cursor": "*"}
    out, total = [], None
    while params["cursor"]:
        time.sleep(0.3)
        d = fetch("https://api.openalex.org/works?" + urllib.parse.urlencode(params), timeout=120)
        total = d["meta"]["count"] if total is None else total
        out.extend(d.get("results") or [])
        params["cursor"] = d["meta"].get("next_cursor")
        if not d.get("results"):
            break
    return out, total


def _cr_pages(member, d0, log=print):
    params = {"filter": f"member:{member},from-pub-date:{d0}", "rows": 1000,
              "cursor": "*", "mailto": CONTACT}
    out, total = [], None
    while True:
        time.sleep(0.5)
        m = fetch("https://api.crossref.org/works?" + urllib.parse.urlencode(params),
                  timeout=180)["message"]
        total = m["total-results"] if total is None else total
        items = m.get("items") or []
        out.extend(items)
        if not items or len(out) >= total:
            break
        params["cursor"] = m.get("next-cursor")
    return out, total


def download(name, d0, refresh, offline, log=print):
    """Whole series since d0, cached. Returns (records, info)."""
    spec = SOURCES[name]
    cdir = CACHE / name
    cdir.mkdir(parents=True, exist_ok=True)
    f, mpath = cdir / "all.jsonl", cdir / "manifest.json"
    man = json.loads(mpath.read_text()) if mpath.exists() else {}
    if f.exists() and man.get("date_from") == str(d0) and (offline or not refresh):
        recs = [json.loads(line) for line in f.open()]
        return recs, man
    if offline:
        raise SystemExit(f"--refine-only: {name} not cached; run without it")
    if spec["route"] == "openalex":
        raw, total = _oa_pages(f"{spec['filter']},from_publication_date:{d0}", log=log)
        recs = [_oa_record(w, name) for w in raw]
    else:
        raw, total = _cr_pages(spec["member"], d0, log=log)
        recs = [_cr_record(it, name) for it in raw]
    uniq = {r["id"]: r for r in recs}
    recs = list(uniq.values())
    with f.open("w") as fh:
        for r in recs:
            fh.write(json.dumps(r) + "\n")
    man = {"route": spec["route"], "date_from": str(d0), "expected": total,
           "retrieved": len(recs),
           "with_abstract": sum(1 for r in recs if r["abstract"]),
           "harvested_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    mpath.write_text(json.dumps(man, indent=1))
    flag = "   <-- SHORTFALL" if len(recs) < (total or 0) else ""
    log(f"   {name:<10} {len(recs):>7,} / {total:,}   "
        f"({man['with_abstract'] / max(len(recs), 1):.0%} with abstract){flag}")
    return recs, man


def engine_variant(name, variant, blocks, d0, refresh, offline, log=print):
    """SSRN: OpenAlex's own Boolean match on the full variant (full terms)."""
    spec = SOURCES[name]
    q = render_openalex(variant_groups(variant, blocks))[0]
    cdir = CACHE / name / "engine"
    cdir.mkdir(parents=True, exist_ok=True)
    import hashlib
    key = hashlib.sha1((q + str(d0)).encode()).hexdigest()[:12]
    f, mpath = cdir / f"{key}.jsonl", cdir / f"{key}.json"
    if f.exists() and (offline or not refresh):
        return [json.loads(line) for line in f.open()], json.loads(mpath.read_text())
    if offline:
        raise SystemExit(f"--refine-only: {name} {variant} not cached; run without it")
    raw, total = _oa_pages(f"{spec['filter']},from_publication_date:{d0}", search=q, log=log)
    recs = list({r["id"]: r for r in (_oa_record(w, name) for w in raw)}.values())
    with f.open("w") as fh:
        for r in recs:
            fh.write(json.dumps(r) + "\n")
    info = {"route": "openalex_engine", "engine_query": q, "expected": total,
            "retrieved": len(recs), "with_abstract": sum(1 for r in recs if r["abstract"]),
            "harvested_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    mpath.write_text(json.dumps(info, indent=1))
    log(f"   {name:<10} {variant:<16} engine {len(recs):>6,} / {total:,}")
    return recs, info


# -------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--variant")
    g.add_argument("--tier")
    ap.add_argument("--sources", default=",".join(SOURCES),
                    help=f"comma-separated; default all: {','.join(SOURCES)}")
    ap.add_argument("--date-to", help="window end (default: the frozen window, else today)")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--refine-only", action="store_true")
    ap.add_argument("--exclude", default="")
    ap.add_argument("--blocks")
    a = ap.parse_args()

    blocks = load_blocks(a.blocks)
    variants = ([a.variant] if a.variant else
                [k for k, v in blocks["variants"].items() if v.get("tier") == a.tier])
    fz = next((w for w in (frozen_window(v, blocks) for v in variants) if w), None)
    d0 = date.fromisoformat(fz[0] if fz else blocks["date_from"])
    d1 = date.fromisoformat(a.date_to or (fz[1] if fz else str(date.today())))
    exclude = [t.strip() for t in a.exclude.split(",") if t.strip()]
    names = [s.strip() for s in a.sources.split(",") if s.strip()]
    for n in names:
        if n not in SOURCES:
            print(f"unknown source {n!r}; scripted: {sorted(SOURCES)}; "
                  f"manual: {MANUAL}", file=sys.stderr)
            return 2

    for n in names:
        print(f"\n######## {n}  ({SOURCES[n]['route']})")
        engine = SOURCES[n]["route"] == "openalex_engine"
        if not engine:
            records, info = download(n, d0, a.refresh, a.refine_only)
            records = [r for r in records if in_window(r, d1)]
            print(f"   {len(records):,} records since {d0}; "
                  f"{info['with_abstract']:,} with abstract")
        for v in variants:
            groups = variant_groups(v, blocks)
            if engine:
                records, info = engine_variant(n, v, blocks, d0, a.refresh, a.refine_only)
                records = [r for r in records if in_window(r, d1)]
            kept, _, _ = refine(records, groups, exclude)
            kept_ids = {r["id"] for r in kept}
            tech = [term_regex(t) for t in groups[0]]
            unverified = [dict(r, unverified_reason=(
                              "engine-matched; abstract withheld" if engine else
                              "no abstract; title matches technology row"))
                          for r in records
                          if not r["abstract"] and r["id"] not in kept_ids
                          and (engine or any(rx.search(r["title"]) for rx in tech))]
            store(n, v, blocks, records, {"series": n, **info}, d0, d1, exclude,
                  sort_key="date", unverified=unverified)
    print("\nnot scripted (manual):")
    for k, why in MANUAL.items():
        print(f"   {k:<14} {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
