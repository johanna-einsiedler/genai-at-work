#!/usr/bin/env python3
"""Citation snowballing through OpenAlex: the works that cite, and the works cited by, every included paper, as one
more source of the screening pool (the living-review update; AutoAnalysis, arXiv 2610.42001, does the same from every
paper that passes full-text review, at the start of every update cycle).

    python3 -m scripts.search.snowball --resolve [--release R]        # the seeds: the release's papers resolved in OpenAlex
    python3 -m scripts.search.snowball --fetch [--since 2022-01-01]    # forward (cites:) and backward (referenced_works) per seed, cached
    python3 -m scripts.search.snowball --write [--variant T1.primary] [--term-filter]   # the result file build_pool reads
    python3 -m scripts.search.snowball --report                        # counts: fetched, in window, with abstract, new to the pool, matching the terms

Seeds are the papers of the dashboard release (dashboard/data/<R>/studies.json) resolved by DOI, else by title
(data/search/openalex/seeds.json; a seed that does not resolve is listed). The fetch keeps one file per seed under
data/search/raw/openalex_snowball/<W…>.json (forward: every work citing it, cursor-paged; backward: the works its
reference list names, fetched fifty at a time), so a quota pause resumes where it stopped. --write puts every
candidate dated in the window with an abstract into data/search/results/openalex_snowball_<variant>_<date>.json in
the shape every other source writes (localfilter.store): `records`, each with `matched` naming the seeds it cites or
is cited by, and `window`; build_pool merges and de-duplicates it with the other sources by DOI, arXiv id and title.
The exact term filter of the search is NOT applied unless --term-filter is given: a snowball finds the papers the
terms miss, and screening decides. No contact address is sent unless REVIEW_CONTACT is set (sources/base.py); an
OPENALEX_API_KEY in .env raises the request budget.
"""

import argparse
import json
import sys
import time
import urllib.parse
from datetime import date, datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from ..paths import ROOT, SEARCH, SEARCH_RESULTS  # noqa: E402
from .localfilter import refine  # noqa: E402
from .render import load_blocks, variant_groups  # noqa: E402
from .sources.base import RateLimitError, SourceError, fetch, hit, with_contact  # noqa: E402
from .sources.openalex import _abstract  # noqa: E402

API = "https://api.openalex.org/works"
OA = SEARCH / "openalex"
SEEDS = OA / "seeds.json"
RAW = SEARCH / "raw" / "openalex_snowball"
SELECT = "id,doi,ids,title,display_name,publication_year,publication_date,type,authorships,primary_location,abstract_inverted_index"
THROTTLE = 0.25


def _get(params):
    time.sleep(THROTTLE)
    return fetch(f"{API}?{urllib.parse.urlencode(with_contact(params, openalex=True))}")


def _work(w, seed, direction):
    loc = (w.get("primary_location") or {}).get("source") or {}
    ids = w.get("ids") or {}
    h = hit("openalex_snowball", w.get("id"), title=w.get("display_name") or w.get("title") or "",
            abstract=_abstract(w.get("abstract_inverted_index")),
            authors=[(a.get("author") or {}).get("display_name") for a in (w.get("authorships") or [])],
            year=w.get("publication_year"), date=w.get("publication_date"), venue=loc.get("display_name"),
            doi=w.get("doi"), arxiv_id=ids.get("arxiv"), type_=w.get("type"), url=w.get("doi") or w.get("id"),
            query_id=f"{direction}:{seed}")
    return h


# --------------------------------------------------------------------------------------------------------- resolve

def current_release():
    return json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())["release"]


def resolve(rel):
    """Every paper of the release in OpenAlex: by DOI, else by title search (accepted when the titles agree)."""
    import difflib
    studies = json.loads((ROOT / "dashboard" / "data" / rel / "studies.json").read_text(encoding="utf-8"))["studies"]
    out = {"release": rel, "resolved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "seeds": {}}
    prior = json.loads(SEEDS.read_text()) if SEEDS.exists() else {"seeds": {}}
    for rid, s in studies.items():
        if rid in prior["seeds"] and prior["seeds"][rid].get("openalex_id"):
            out["seeds"][rid] = prior["seeds"][rid]; continue
        rec = {"doi": (s.get("doi") or "").strip() or None, "title": s.get("title"), "year": s.get("year"), "how": None, "openalex_id": None}
        try:
            if rec["doi"]:
                time.sleep(THROTTLE)
                w = fetch(f"{API}/doi:{urllib.parse.quote(rec['doi'], safe='')}?{urllib.parse.urlencode(with_contact({'select': 'id,doi,display_name,cited_by_count,referenced_works'}, openalex=True))}")
                rec.update(how="doi", openalex_id=w["id"], cited_by_count=w.get("cited_by_count"), n_references=len(w.get("referenced_works") or []), referenced_works=w.get("referenced_works") or [])
        except SourceError:
            pass
        if not rec["openalex_id"] and s.get("title"):
            try:
                d = _get({"filter": f"title.search:{s['title'][:200]}", "per-page": 3, "select": "id,doi,display_name,cited_by_count,referenced_works"})
                for w in d.get("results") or []:
                    if difflib.SequenceMatcher(None, (s["title"] or "").lower(), (w.get("display_name") or "").lower()).ratio() >= 0.9:
                        rec.update(how="title", openalex_id=w["id"], cited_by_count=w.get("cited_by_count"), n_references=len(w.get("referenced_works") or []), referenced_works=w.get("referenced_works") or [])
                        break
            except SourceError:
                pass
        out["seeds"][rid] = rec
        print(f"  {rid} {rec['how'] or 'NOT FOUND':9} {(s.get('title') or '')[:70]}", flush=True)
    OA.mkdir(parents=True, exist_ok=True)
    SEEDS.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    n = sum(1 for r in out["seeds"].values() if r.get("openalex_id"))
    print(f"{n} of {len(out['seeds'])} seeds resolved -> {SEEDS.relative_to(ROOT)}")


# ----------------------------------------------------------------------------------------------------------- fetch

def fetch_seed(seed, since):
    """Forward and backward citations of one seed, cached as one file; returns the record."""
    wid = seed["openalex_id"].rsplit("/", 1)[-1]
    path = RAW / f"{wid}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    out = {"seed": wid, "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "forward": [], "backward": [], "since": since}
    cursor = "*"
    while cursor:
        d = _get({"filter": f"cites:{wid},from_publication_date:{since}", "per-page": 200, "cursor": cursor, "select": SELECT})
        out["forward"] += [_work(w, wid, "cites") for w in d.get("results") or []]
        cursor = (d.get("meta") or {}).get("next_cursor")
    refs = [r.rsplit("/", 1)[-1] for r in seed.get("referenced_works") or []]
    for i in range(0, len(refs), 50):
        chunk = refs[i:i + 50]
        try:
            d = _get({"filter": f"ids.openalex:{'|'.join(chunk)}", "per-page": 50, "select": SELECT})
            got = d.get("results") or []
        except SourceError:                                      # the batch form refused: one by one
            got = []
            for r in chunk:
                try:
                    time.sleep(THROTTLE)
                    got.append(fetch(f"{API}/{r}?{urllib.parse.urlencode(with_contact({'select': SELECT}, openalex=True))}"))
                except SourceError:
                    pass
        out["backward"] += [_work(w, wid, "cited_by") for w in got if (w.get("publication_date") or "") >= since]
    RAW.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    return out


def fetch_all(since):
    seeds = json.loads(SEEDS.read_text(encoding="utf-8"))["seeds"]
    todo = [(rid, s) for rid, s in seeds.items() if s.get("openalex_id")]
    done = 0
    for k, (rid, s) in enumerate(todo, 1):
        try:
            o = fetch_seed(s, since)
        except RateLimitError as e:
            print(f"\n{e}\n{done} seeds fetched; run --fetch again after the reset to continue.", file=sys.stderr)
            return 1
        done += 1
        print(f"  [{k}/{len(todo)}] {o['seed']} forward {len(o['forward']):5} backward {len(o['backward']):4}  {(s.get('title') or '')[:60]}", flush=True)
    return 0


# ----------------------------------------------------------------------------------------------------- write, report

def candidates(since):
    """Every fetched work once, with the seeds and directions it came from."""
    seeds = json.loads(SEEDS.read_text(encoding="utf-8"))["seeds"]
    rid_of = {s["openalex_id"].rsplit("/", 1)[-1]: rid for rid, s in seeds.items() if s.get("openalex_id")}
    by = {}
    for f in sorted(RAW.glob("W*.json")):
        o = json.loads(f.read_text(encoding="utf-8"))
        for direction in ("forward", "backward"):
            for w in o[direction]:
                key = w["source_id"]
                if key not in by:
                    by[key] = dict(w, matched={"row1": []})
                by[key]["matched"]["row1"].append(f"{'cites' if direction == 'forward' else 'cited_by'}:{rid_of.get(o['seed'], o['seed'])}")
    for w in by.values():
        w["query_id"] = ";".join(sorted(set(w["matched"]["row1"])))[:500]
    return [w for w in by.values() if (w.get("date") or f"{w.get('year') or ''}") >= since[:4]]


def pool_keys():
    from ..screening.build_pool import norm_title
    dois, titles = set(), set()
    p = ROOT / "data" / "abstracts" / "pool.jsonl"
    if p.exists():
        for line in p.open(encoding="utf-8"):
            d = json.loads(line)
            for x in [d.get("doi")] + list(d.get("dois") or []):
                if x:
                    dois.add(str(x).lower())
            if d.get("title"):
                titles.add(norm_title(d["title"]))
    return dois, titles, norm_title


def report(since, variant):
    cands = candidates(since)
    dois, titles, norm_title = pool_keys()
    new = [w for w in cands if not ((w.get("doi") and w["doi"].lower() in dois) or (w.get("title") and norm_title(w["title"]) in titles))]
    with_ab = [w for w in new if w.get("abstract")]
    blocks = load_blocks()
    kept, _, _ = refine(with_ab, variant_groups(variant, blocks))
    fwd = sum(1 for w in cands if any(m.startswith("cites:") for m in w["matched"]["row1"]))
    print(f"seeds fetched: {len(list(RAW.glob('W*.json')))}; candidate works since {since}: {len(cands)} ({fwd} citing a seed, {len(cands) - fwd} cited by one only)")
    print(f"new to the pool (DOI or title): {len(new)}; of those with an abstract: {len(with_ab)}; matching the {variant} terms: {len(kept)}")
    types = {}
    for w in with_ab:
        types[w.get("type")] = types.get(w.get("type"), 0) + 1
    print("types of the new candidates with an abstract:", dict(sorted(types.items(), key=lambda kv: -kv[1])))
    multi = sum(1 for w in with_ab if len(set(w["matched"]["row1"])) >= 2)
    print(f"linked to two or more seeds: {multi}")
    return cands, new, with_ab, kept


def write(since, variant, term_filter):
    cands, new, with_ab, kept = report(since, variant)
    recs = kept if term_filter else with_ab
    blocks = load_blocks()
    spec = blocks["variants"][variant]
    out = {"source": "openalex_snowball", "variant": variant, "variant_label": spec["label"], "blocks_version": blocks["version"],
           "blocks_frozen": blocks.get("frozen", False), "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "window": [since, str(date.today())],
           "broad_query": {"method": "forward and backward citations of the included papers (OpenAlex cites: and referenced_works)", "seeds": str(SEEDS.relative_to(ROOT))},
           "filter": {"fields": "citation link", "matching": "the work cites, or is cited by, an included paper; matched names the seeds (record ids)"
                      + ("; then the exact term filter of the variant" if term_filter else "; the term filter is not applied"),
                      "rows": [{"row": 1, "block": "citation", "terms": ["cites:<rid>", "cited_by:<rid>"]}], "excluded_terms": []},
           "counts": {"broad": len(cands), "new_to_pool": len(new), "with_abstract": len(with_ab), "after_terms": len(kept), "final": len(recs)},
           "records": sorted(recs, key=lambda r: r.get("date") or "", reverse=True), "unverified": []}
    # the term-filtered file is its own source (openalex_snowball_terms), so that build_pool can take the candidates the
    # search terms would have found as an update batch while the full candidate list waits for its screening budget
    path = SEARCH_RESULTS / f"openalex_snowball{'_terms' if term_filter else ''}_{variant}_{date.today()}.json"
    out["source"] = "openalex_snowball_terms" if term_filter else "openalex_snowball"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(recs)} records -> {path.relative_to(ROOT)}; then: python3 -m scripts.screening.build_pool --variants T1.primary,… --backfill")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--resolve", action="store_true")
    ap.add_argument("--release", help="the dashboard release whose papers are the seeds (default: data/config.json)")
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--since", default="2022-01-01")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--term-filter", action="store_true", help="with --write: keep only the candidates that match the variant's terms")
    ap.add_argument("--variant", default="T1.primary")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if a.resolve:
        resolve(a.release or current_release())
    if a.fetch:
        if fetch_all(a.since):
            return 1
    if a.report and not a.write:
        report(a.since, a.variant)
    if a.write:
        write(a.since, a.variant, a.term_filter)
    if not (a.resolve or a.fetch or a.report or a.write):
        ap.error("--resolve, --fetch, --report or --write")
    return 0


if __name__ == "__main__":
    sys.exit(main())
