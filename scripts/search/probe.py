#!/usr/bin/env python3
"""Hit-count matrix for search-string variants. The string-iteration loop.

Every usable source returns a total count in its first response, so testing a
variant costs one request per source and downloads nothing. Iterate here;
harvest only once a string is frozen.

    python3 -m scripts.search.probe --variant T1.primary
    python3 -m scripts.search.probe --tier T1 --sources openalex,arxiv
    python3 -m scripts.search.probe --tier T1 --json search/queries/probe.json

Decomposed sources (no boolean support) report the summed count across their
sub-queries, marked with ~ because the sub-queries overlap and the true
deduplicated union is smaller.
"""

import argparse
import json
import sys
from datetime import date
from pathlib import Path

if __package__ in (None, ""):                                  # allow direct execution
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .render import load_blocks, render                        # noqa: E402
from .sources import MANUAL_SOURCES, SOURCES, get  # noqa: E402
from .sources.base import RateLimitError, SourceError  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCES = ["openalex", "semanticscholar", "arxiv", "nber"]


def probe_one(source_name, variant, blocks, date_from, date_to, max_subqueries):
    """Return a result dict for one (variant, source) cell."""
    src = get(source_name)
    queries, decomposed = render(variant, source_name, blocks)
    if decomposed and len(queries) > max_subqueries:
        queries = queries[:max_subqueries]

    total, per_query, errors = 0, [], []
    quota_hit = False
    for q in queries:
        try:
            n = src.count(q, date_from, date_to)
        except RateLimitError as e:
            # Distinct from an error: the source is fine, we are out of quota.
            # Must never be rendered as a hit count.
            errors.append(str(e))
            quota_hit = True
            break
        except (SourceError, RuntimeError) as e:
            errors.append(f"{type(e).__name__}: {e}")
            continue
        total += n
        per_query.append({"query": q, "count": n})

    return {
        "source": source_name,
        "variant": variant,
        "decomposed": decomposed,
        "n_queries": len(queries),
        "count": total if (per_query and not quota_hit) else None,
        "per_query": per_query,
        "errors": errors,
        "quota_exhausted": quota_hit,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--variant", help="one variant id, e.g. T1.primary")
    g.add_argument("--tier", help="all variants for a tier: T1, T2, T3, S")
    g.add_argument("--all", action="store_true", help="every variant in blocks.json")
    ap.add_argument("--sources", default=",".join(DEFAULT_SOURCES),
                    help=f"comma-separated, or 'all'. Scriptable: {','.join(sorted(SOURCES))}")
    ap.add_argument("--date-from", help="override blocks.json date_from")
    ap.add_argument("--date-to", help="override blocks.json date_to")
    ap.add_argument("--max-subqueries", type=int, default=12,
                    help="cap sub-queries for decomposed sources (default 12)")
    ap.add_argument("--blocks", help="alternative blocks.json")
    ap.add_argument("--json", metavar="PATH", help="write the full result there")
    ap.add_argument("--show-query", action="store_true", help="print the rendered strings")
    ap.add_argument("--no-selftest", action="store_true",
                    help="skip the per-source known-good-query check (not recommended)")
    args = ap.parse_args()

    blocks = load_blocks(args.blocks)
    date_from = args.date_from or blocks.get("date_from")
    date_to = args.date_to or blocks.get("date_to")

    if args.all:
        variants = list(blocks["variants"])
    elif args.tier:
        variants = [k for k, v in blocks["variants"].items() if v.get("tier") == args.tier]
        if not variants:
            print(f"no variants for tier {args.tier!r}; "
                  f"tiers present: {sorted({v.get('tier') for v in blocks['variants'].values()})}",
                  file=sys.stderr)
            return 2
    else:
        variants = [args.variant]

    srcs = sorted(SOURCES) if args.sources == "all" else [
        s.strip() for s in args.sources.split(",") if s.strip()
    ]
    for s in srcs:
        if s not in SOURCES:
            print(f"unknown source {s!r}. Scriptable: {sorted(SOURCES)}\n"
                  f"Manual-only (not probeable): {sorted(MANUAL_SOURCES)}", file=sys.stderr)
            return 2

    if not args.no_selftest:
        broken = []
        for s in srcs:
            try:
                get(s).selftest()
            except RateLimitError as e:
                broken.append(f"{s}: {e} (not a fault — wait, or use --sources "
                              "without it)")
            except (SourceError, RuntimeError) as e:
                broken.append(f"{s}: {e}")
        if broken:
            print("SELFTEST FAILED — these sources cannot be trusted:", file=sys.stderr)
            for b in broken:
                print(f"  {b}", file=sys.stderr)
            print("Fix the adapter, or re-run with --no-selftest to probe anyway.",
                  file=sys.stderr)
            return 3

    if args.show_query:
        for v in variants:
            for s in srcs:
                qs, dec = render(v, s, blocks)
                tag = f" [{len(qs)} sub-queries]" if dec else ""
                print(f"\n# {v} -> {s}{tag}\n{qs[0]}")
        print()

    results, width = [], max(len(v) for v in variants) + 2
    print(f"blocks v{blocks['version']}"
          f"{'  (FROZEN)' if blocks.get('frozen') else '  (draft — not frozen)'}"
          f"   window {date_from or 'any'} .. {date_to or 'open'}   probed {date.today()}")
    print()
    print("variant".ljust(width) + "".join(s[:13].rjust(15) for s in srcs))
    print("-" * (width + 15 * len(srcs)))

    for v in variants:
        row = [v.ljust(width)]
        for s in srcs:
            r = probe_one(s, v, blocks, date_from, date_to, args.max_subqueries)
            results.append(r)
            if r.get("quota_exhausted"):
                cell = "QUOTA"
            elif r["count"] is None:
                cell = "ERR"
            elif r["decomposed"]:
                cell = f"~{r['count']:,}"          # overlapping sub-queries; upper bound
            else:
                cell = f"{r['count']:,}"
            row.append(cell.rjust(15))
        print("".join(row))

    errs = [(r["source"], r["variant"], e) for r in results for e in r["errors"]]
    if errs:
        print("\nerrors:")
        for s, v, e in errs[:10]:
            print(f"  {s} / {v}: {e}")

    if any(r["decomposed"] for r in results):
        print("\n~ = source has no boolean support; figure is the sum over overlapping "
              "sub-queries, so the deduplicated union is smaller.")

    if args.json:
        out = Path(args.json).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({
            "probed_at": str(date.today()),
            "blocks_version": blocks["version"],
            "frozen": blocks.get("frozen", False),
            "date_from": date_from,
            "date_to": date_to,
            "results": results,
        }, indent=2) + "\n")
        print(f"\nwrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
