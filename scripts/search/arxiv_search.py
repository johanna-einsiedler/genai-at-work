#!/usr/bin/env python3
"""arXiv: broad retrieval from the engine, then EXACT Boolean refinement locally.

Why: arXiv stems, on the website and the API alike, and quoting does not stop
it (abs:developer == abs:develop == 189,473; abs:randomized == abs:random).
So the engine cannot enforce our terms. What it CAN do is return a superset:
stemming only ever adds matches, it never removes an exact one. Hence:

  1. SEARCH   broad retrieval on the variant's first group (the technology
              block) only: ONE ENGINE QUERY PER TERM, unioned. A single
              OR-query over the whole block makes arXiv time out (HTTP 500 at
              any page >= 500); single terms page at 2,000 in ~15 s. Terms with
              many hits are bisected by date so no slice pages too deep.
  2. PULL     every title + abstract, cached per term and date slice under
              search/raw/arxiv/terms/. Re-runs skip complete past slices, and
              all tiers share the technology block, so one harvest serves
              T1, T2 and T3.
  3. REFINE   apply the full variant locally: exact, case-insensitive,
              word-bounded matching on title + abstract. No stemmer, so
              `developer` no longer matches "we develop" and the terms
              dropped for the engine (render.stem_unsafe) are usable again.
  4. STORE    search/results/arxiv_<variant>_<date>.json, with the exact filter
              used, the harvest completeness, per-row cumulative counts, and
              for every record WHICH terms matched in each row.

Refinement is local and takes seconds, so iterate on blocks.json and re-run;
only the first run downloads.

    python3 -m scripts.search.arxiv_search --variant T1.primary
    python3 -m scripts.search.arxiv_search --variant T1.primary --date-from 2026-08-01
    python3 -m scripts.search.arxiv_search --tier T1          # every T1 variant, one harvest
    python3 -m scripts.search.arxiv_search --variant T3.primary --refine-only

Matching rules (recorded in the output JSON):
  * case-insensitive; a term must not be embedded in a longer word
  * hyphen and whitespace are interchangeable inside a phrase
    ("difference-in-differences" == "difference in differences")
  * the final word may take a plural s/es ("AI tool" matches "AI tools").
    That is the only inflection allowed, so "developer" does not match "develop".
  * '*' in a term matches '*', '-', a space or nothing (O*NET, O-NET, O NET, ONET)
"""

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .render import _sanitize, group_terms, load_blocks, variant_groups  # noqa: E402
from .sources.base import SourceError, fetch  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "search" / "raw" / "arxiv"
OUT = ROOT / "search" / "results"
API = "https://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom",
      "o": "http://a9.com/-/spec/opensearch/1.1/",
      "ax": "http://arxiv.org/schemas/atom"}
PAGE = 2000        # arXiv's documented maximum per request
DELAY = 3.2        # arXiv asks for 3 s between requests


# ---------------------------------------------------------------- 1. search

def broad_query(terms):
    """OR of the anchor block over all fields. Deliberately loose: a superset."""
    parts = []
    for t in terms:
        s = _sanitize(t, "arxiv")
        if s:
            parts.append(f'all:"{s}"' if (" " in s or "-" in s) else f"all:{s}")
    return " OR ".join(dict.fromkeys(parts))


def months(d0, d1):
    y, m = d0.year, d0.month
    while (y, m) <= (d1.year, d1.month):
        lo = date(y, m, 1)
        nxt = date(y + (m == 12), m % 12 + 1, 1)
        hi = min(date.fromordinal(nxt.toordinal() - 1), d1)
        yield max(lo, d0), hi
        y, m = nxt.year, nxt.month


def _entry(e):
    raw_id = e.findtext("a:id", "", NS)
    aid = raw_id.split("/abs/")[-1]
    aid = re.sub(r"v\d+$", "", aid)
    prim = e.find("ax:primary_category", NS)
    return {
        "arxiv_id": aid,
        "title": " ".join((e.findtext("a:title", "", NS) or "").split()),
        "abstract": " ".join((e.findtext("a:summary", "", NS) or "").split()),
        "published": (e.findtext("a:published", "", NS) or "")[:10],
        "updated": (e.findtext("a:updated", "", NS) or "")[:10],
        "authors": [a.findtext("a:name", "", NS) for a in e.findall("a:author", NS)],
        "primary_category": prim.get("term") if prim is not None else None,
        "categories": [c.get("term") for c in e.findall("a:category", NS)],
        "doi": e.findtext("ax:doi", None, NS),
        "journal_ref": e.findtext("ax:journal_ref", None, NS),
        "url": f"https://arxiv.org/abs/{aid}",
    }


def _page(q, lo, hi, start):
    sq = f"({q}) AND submittedDate:[{lo:%Y%m%d}0000 TO {hi:%Y%m%d}2359]"
    url = f"{API}?" + urllib.parse.urlencode({
        "search_query": sq, "start": start, "max_results": PAGE,
        "sortBy": "submittedDate", "sortOrder": "ascending"})
    root = ET.fromstring(fetch(url, parse="text", timeout=120))
    total = int(root.findtext("o:totalResults", "0", NS))
    return total, [_entry(e) for e in root.findall("a:entry", NS)]


# ------------------------------------------------------------------ 2. pull
#
# One query PER TERM, not one OR-query. Measured on Aug 2026: the full 30-term
# OR-query gets HTTP 500 (server-side timeout ~30 s) at any page size >= 500,
# and 100/page costs 9 s — about 10 hours for the window. A single-term query
# returns 2,000/page in ~15 s. Each per-term result is still a superset of
# that term's exact matches, so the union is a superset of the whole block.
#
# Terms with many hits are split into date slices small enough to page safely
# (the API is unreliable on deep paging); small terms are one request.

SLICE_CAP = 8000


def _count(q, lo, hi):
    time.sleep(DELAY)
    sq = f"({q}) AND submittedDate:[{lo:%Y%m%d}0000 TO {hi:%Y%m%d}2359]"
    url = f"{API}?" + urllib.parse.urlencode({"search_query": sq, "max_results": 1})
    return int(ET.fromstring(fetch(url, parse="text", timeout=120)).findtext("o:totalResults", "0", NS))


def _slices(q, lo, hi, total=None):
    """Bisect [lo, hi] until each slice has <= SLICE_CAP hits. Yields (lo, hi, total)."""
    total = _count(q, lo, hi) if total is None else total
    if total <= SLICE_CAP or lo == hi:
        yield lo, hi, total
        return
    mid = date.fromordinal((lo.toordinal() + hi.toordinal()) // 2)
    yield from _slices(q, lo, mid)
    yield from _slices(q, date.fromordinal(mid.toordinal() + 1), hi)


def _pull_slice(q, lo, hi, total, log):
    got, start, fails = {}, 0, 0
    while start < total:
        time.sleep(DELAY)
        try:
            _, batch = _page(q, lo, hi, start)
        except (SourceError, ET.ParseError) as e:
            fails += 1
            log(f"      page {start} failed ({e}); retry {fails}/3")
            if fails > 3:
                break
            continue
        if not batch:              # the API sometimes answers a valid page with nothing
            fails += 1
            if fails > 3:
                log(f"      gave up at {start}/{total} after empty pages")
                break
            continue
        fails = 0
        for r in batch:
            got[r["arxiv_id"]] = r
        start += PAGE
    return got


def _runs(ordinals):
    """Contiguous runs of day ordinals -> [(date_lo, date_hi), ...]."""
    out = []
    for o in sorted(ordinals):
        if out and o == out[-1][1] + 1:
            out[-1][1] = o
        else:
            out.append([o, o])
    return [(date.fromordinal(a), date.fromordinal(b)) for a, b in out]


def _term_dir(q):
    return CACHE / "terms" / hashlib.sha1(q.encode()).hexdigest()[:12]


def harvest(terms, d0, d1, refresh=False, offline=False, log=print):
    """Pull every record matching any term (engine-side, stemmed), with caching.

    Cache: search/raw/arxiv/terms/<hash>/ holds query.txt, manifest.json and
    one JSONL per date slice. A slice is reused if complete and entirely in the
    past; the running month is always re-pulled because it is still growing.
    """
    today = date.today()
    records, per_term = {}, []
    if offline and refresh:
        raise ValueError("offline and refresh are contradictory")
    for term in terms:
        q = broad_query([term])
        if not q:
            continue
        tdir = _term_dir(q)
        tdir.mkdir(parents=True, exist_ok=True)
        (tdir / "query.txt").write_text(q + "\n")
        mpath = tdir / "manifest.json"
        man = json.loads(mpath.read_text()) if mpath.exists() else {}

        in_win = {k: v for k, v in man.items()
                  if k.split("_")[0] >= str(d0) and k.split("_")[1] <= str(d1)}
        # Offline: use whatever is on disk. Online: only complete, fully-past
        # slices count as cached; the running month is still growing.
        cached = in_win if offline else {
            k: v for k, v in in_win.items()
            if v["retrieved"] >= v["expected"] and k.split("_")[1] < str(today)}
        covered = set()
        for k in cached:
            a, b = (date.fromisoformat(x) for x in k.split("_"))
            covered |= set(range(a.toordinal(), b.toordinal() + 1))
        need = set(range(d0.toordinal(), d1.toordinal() + 1)) - covered

        if need and offline:
            raise SystemExit(f"--refine-only: {term!r} is not cached for {d0}..{d1}; "
                             "run once without --refine-only")
        # Bisect only the date ranges the cache does not already cover. Bisecting
        # the whole window would move every midpoint whenever the end date
        # moves (it defaults to today), so no cached slice key would match and
        # an 80k-record term would be downloaded again from scratch.
        gaps = [(d0, d1)] if refresh else _runs(need)
        if gaps and not offline:
            # Every in-window slice that is not reusable is about to be
            # replaced; drop it now so it cannot sit in the manifest beside its
            # replacement and double-count the completeness totals.
            for k in [k for k in in_win if refresh or k not in cached]:
                man.pop(k, None)
                (tdir / f"{k}.jsonl").unlink(missing_ok=True)
            mpath.write_text(json.dumps(man, indent=1, sort_keys=True))
        for g0, g1 in gaps:
            for lo, hi, total in _slices(q, g0, g1):
                key = f"{lo}_{hi}"
                got = _pull_slice(q, lo, hi, total, log)
                with (tdir / f"{key}.jsonl").open("w") as f:
                    for r in got.values():
                        f.write(json.dumps(r) + "\n")
                man[key] = {"expected": total, "retrieved": len(got),
                            "harvested_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
                mpath.write_text(json.dumps(man, indent=1, sort_keys=True))
                short = "   <-- SHORTFALL" if len(got) < total else ""
                log(f"   {term[:34]:<34} {key}  {len(got):>6,}/{total:,}{short}")

        exp = ret = 0
        short = []
        for key, v in man.items():
            if key.split("_")[0] >= str(d0) and key.split("_")[1] <= str(d1):
                exp += v["expected"]
                ret += v["retrieved"]
                if v["retrieved"] < v["expected"]:
                    short.append(key)
                for line in (tdir / f"{key}.jsonl").open():
                    r = json.loads(line)
                    records[r["arxiv_id"]] = r
        per_term.append({"term": term, "query": q, "expected": exp, "retrieved": ret,
                         "shortfall_slices": short})
    info = {
        "method": "one engine query per anchor term, union by arXiv id",
        "terms": per_term,
        "retrieved_total_before_union": sum(x["retrieved"] for x in per_term),
        "expected_total_before_union": sum(x["expected"] for x in per_term),
        "shortfall_terms": [x["term"] for x in per_term if x["shortfall_slices"]],
    }
    return list(records.values()), info


# ---------------------------------------------------------------- 3. refine

def term_regex(term):
    """Exact, case-insensitive, word-bounded; see module docstring for the rules."""
    words = [w for w in re.split(r"[\s\-]+", term.strip()) if w]
    parts = []
    for i, w in enumerate(words):
        p = re.escape(w).replace(r"\*", r"[\*\s\-]?")
        if i == len(words) - 1 and w[-1:].isalpha():
            p += r"(?:s|es)?"
        parts.append(p)
    return re.compile(r"(?<![A-Za-z0-9])" + r"[\s\-]+".join(parts) + r"(?![A-Za-z0-9])",
                      re.IGNORECASE)


def _norm_text(r):
    t = f"{r.get('title', '')} \n {r.get('abstract', '')}"
    return re.sub(r"[‐-―−]", "-", t)


def refine(records, groups, exclude=()):
    excl = {e.lower() for e in exclude}
    rows = [[(t, term_regex(t)) for t in g if t.lower() not in excl] for g in groups]
    kept, cumulative = [], [0] * len(rows)
    for r in records:
        text = _norm_text(r)
        matched, ok = {}, True
        for i, row in enumerate(rows):
            hits = [t for t, rx in row if rx.search(text)]
            if not hits:
                ok = False
                break
            cumulative[i] += 1
            matched[f"row{i + 1}"] = hits
        if ok:
            kept.append(dict(r, matched=matched))
    return kept, cumulative, [[t for t, _ in row] for row in rows]


# ----------------------------------------------------------------- 4. store

def run_variant(variant, blocks, records, harvest_info, q, anchor, d0, d1, exclude):
    groups = variant_groups(variant, blocks)
    kept, cumulative, used = refine(records, groups, exclude)
    kept.sort(key=lambda r: r["published"], reverse=True)

    term_hits = {}
    for i in range(len(groups)):
        c = Counter(t for r in kept for t in r["matched"].get(f"row{i + 1}", []))
        term_hits[f"row{i + 1}"] = dict(c.most_common())

    spec = blocks["variants"][variant]
    out = {
        "source": "arxiv",
        "variant": variant,
        "variant_label": spec["label"],
        "blocks_version": blocks["version"],
        "blocks_frozen": blocks.get("frozen", False),
        "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "window": [str(d0), str(d1)],
        "broad_query": {"anchor_block": anchor, "query": q, **harvest_info},
        "filter": {
            "fields": "title + abstract",
            "matching": ("exact, case-insensitive, word-bounded; hyphen and space "
                         "interchangeable; optional plural s/es on the final word; "
                         "'*' matches '*', '-', space or nothing"),
            "rows": [{"row": i + 1, "block": spec["groups"][i], "terms": used[i]}
                     for i in range(len(groups))],
            "excluded_terms": sorted(exclude),
        },
        "counts": {"broad": len(records),
                   **{f"after_row{i + 1}": n for i, n in enumerate(cumulative)},
                   "final": len(kept)},
        "term_hits_in_final": term_hits,
        "records": kept,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"arxiv_{variant}_{date.today()}.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")

    print(f"\n{variant}  ({spec['label']})")
    print(f"   broad {len(records):>8,}")
    for i, n in enumerate(cumulative):
        print(f"   + row {i + 1:<3}{n:>8,}   ({spec['groups'][i]})")
    print(f"   final {len(kept):>8,}   -> {path.relative_to(ROOT)}")
    for i in range(len(groups)):
        top = list(term_hits[f"row{i + 1}"].items())[:5]
        if top:
            print(f"   row {i + 1} carried by: " + ", ".join(f"{t} {n}" for t, n in top))
    return path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--variant")
    g.add_argument("--tier")
    ap.add_argument("--date-from", help="default: blocks.json date_from")
    ap.add_argument("--date-to", help="default: today")
    ap.add_argument("--refresh", action="store_true", help="re-download cached months")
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
    d0 = date.fromisoformat(a.date_from or blocks["date_from"])
    d1 = date.fromisoformat(a.date_to) if a.date_to else date.today()
    exclude = [t.strip() for t in a.exclude.split(",") if t.strip()]

    # Variants sharing an anchor block share one harvest.
    by_anchor = {}
    for v in variants:
        by_anchor.setdefault(blocks["variants"][v]["groups"][0], []).append(v)

    for anchor, vs in by_anchor.items():
        terms = group_terms(anchor, blocks)
        q = broad_query(terms)
        print(f"broad retrieval on [{anchor}] ({len(terms)} terms, one query each), {d0} .. {d1}")
        records, info = harvest(terms, d0, d1, refresh=a.refresh, offline=a.refine_only)
        print(f"   {len(records):,} unique records "
              f"({info['retrieved_total_before_union']:,} pulled before de-duplication)")
        if info["shortfall_terms"]:
            print(f"   WARNING: {len(info['shortfall_terms'])} term(s) retrieved fewer records "
                  f"than arXiv reported: {', '.join(info['shortfall_terms'][:6])}. Recorded "
                  "in the output; re-run to retry.")
        for v in vs:
            run_variant(v, blocks, records, info, q, anchor, d0, d1, exclude)
    return 0


if __name__ == "__main__":
    sys.exit(main())
