#!/usr/bin/env python3
"""Emit ready-to-use manual-search inputs for arXiv and Semantic Scholar.

Manual iteration is the right way to develop a string — you judge it by the
titles it returns, which is far faster in a browser. But neither engine takes
its Boolean in the obvious place, so this generates what each one actually
accepts:

  arXiv   — NOT the simple search box: parentheses there return
            "INVALID-QUERY", and field prefixes (abs:) are not parsed either.
            The ADVANCED form works, because each row's term box accepts a
            full OR-group and rows are ANDed. So one group per row.
            Verified: 3 rows of OR-groups returned 69 results where the same
            query in the simple box was rejected.

  S2      — NOT the website search: the relevance endpoint behind it rejects
            the +|() syntax with an HTTP error. The BULK endpoint honours it.
            Opened in a browser with fields=title,year,venue the JSON is
            perfectly browsable for judging a string.

    python3 -m scripts.search.worksheet --tier T1
    python3 -m scripts.search.worksheet --variant T1.primary --urls-only
"""

import argparse
import sys
import urllib.parse
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .render import _clause, _stem_unsafe, load_blocks, variant_groups  # noqa: E402

ARXIV_ADV = "https://arxiv.org/search/advanced"
S2_BULK = "https://api.semanticscholar.org/graph/v1/paper/search/bulk"


def arxiv_rows(groups, drop=frozenset()):
    """One OR-group per advanced-form row, rows ANDed.

    `drop` removes terms the arXiv stemmer collapses onto a ubiquitous stem —
    bare `randomized` matches "random access", bare `developer` matches "we
    develop". See render._stem_unsafe for the measurements.
    """
    return [_clause(g, "arxiv", quote=lambda t: f'"{t}"' if " " in t or "-" in t else t,
                    joiner=" OR ", drop=drop).strip("()") for g in groups]


def arxiv_url(groups, field="abstract", size=50, drop=frozenset()):
    p = [("advanced", ""), ("classification-include_cross_list", "include"),
         ("start", "0"), ("size", str(size)),
         ("date-filter_by", "date_range"), ("date-from_date", "2022-01-01"),
         ("date-date_type", "submitted_date")]
    for i, row in enumerate(arxiv_rows(groups, drop)):
        p += [(f"terms-{i}-operator", "AND"),
              (f"terms-{i}-term", row),
              (f"terms-{i}-field", field)]
    return f"{ARXIV_ADV}?{urllib.parse.urlencode(p)}"


def s2_string(groups, drop=frozenset()):
    out = []
    for i, g in enumerate(groups):
        c = _clause(g, "semanticscholar", joiner=" | ", drop=drop)
        out.append(c if i == 0 else f"+{c}")
    return " ".join(out)


def s2_url(groups, limit=100, date_from="2022", drop=frozenset()):
    return f"{S2_BULK}?" + urllib.parse.urlencode({
        "query": s2_string(groups, drop),
        "year": f"{date_from}-",
        "fields": "title,year,venue,externalIds",
        "limit": limit,
    })


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--variant")
    g.add_argument("--tier")
    g.add_argument("--all", action="store_true")
    ap.add_argument("--field", default="abstract",
                    choices=["abstract", "title", "all"],
                    help="arXiv field to search (default abstract; 'all' is much broader)")
    ap.add_argument("--urls-only", action="store_true")
    ap.add_argument("--blocks")
    args = ap.parse_args()

    blocks = load_blocks(args.blocks)
    if args.all:
        variants = list(blocks["variants"])
    elif args.tier:
        variants = [k for k, v in blocks["variants"].items() if v.get("tier") == args.tier]
    else:
        variants = [args.variant]

    for v in variants:
        groups = variant_groups(v, blocks)
        unsafe = _stem_unsafe(blocks)
        d_ax, d_s2 = unsafe.get("arxiv", frozenset()), unsafe.get("semanticscholar", frozenset())
        print("=" * 78)
        print(f"{v}   —   {blocks['variants'][v]['label']}")
        print("=" * 78)

        if not args.urls_only:
            print(f"\n--- arXiv advanced search: one row per block, field = {args.field},"
                  f" joined AND ---")
            print("    https://arxiv.org/search/advanced   (the simple box rejects parens)")
            for i, row in enumerate(arxiv_rows(groups, d_ax), 1):
                print(f"\n  ROW {i}:")
                print(f"    {row}")
            print("\n--- Semantic Scholar bulk (paste into the `query` box of the URL,"
                  " or use the link) ---")
            print(f"\n  {s2_string(groups, d_s2)}")

        print(f"\n  arXiv  -> {arxiv_url(groups, args.field, drop=d_ax)}")
        print(f"\n  S2     -> {s2_url(groups, drop=d_s2)}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
