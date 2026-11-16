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


PREAMBLE = """## How to run each engine

**arXiv: use the ADVANCED form, not the search box.** <https://arxiv.org/search/advanced>.
The simple box returns `INVALID-QUERY` on parentheses and ignores `abs:` prefixes.
The advanced form works because each row's term box takes a whole OR-group and
rows are ANDed. Put one block in each row and set the field to Abstract.

**Semantic Scholar: use the BULK API URL, not the website.** The relevance endpoint
behind semanticscholar.org rejects `+ | ( )` with an HTTP error; only
`/paper/search/bulk` honours it. Open the link in a browser; with
`fields=title,year,venue` the JSON is a browsable title list. `limit` goes to 1000.

## Stemming and ambiguity: what these rows avoid

Both engines stem, and quoting does **not** suppress it: `"randomized"` returns
the same count as `randomized`. Measured on arXiv abstracts, 2022+:

| term | count | collapses to | count |
|---|---:|---|---:|
| `performance` | 334,278 | `perform` | 334,278 |
| `developer` | 198,005 | `develop` | 198,005 |
| `efficiency` | 192,845 | `efficient` | 192,845 |
| `quality` | 89,583 | `qualities` | 89,583 |
| `randomized` | 63,186 | `random` | 63,186 |
| `productivity` | 63,531 | `productive` | 63,531 |
| `participant` | 20,324 | `participate` | 20,324 |

Bare `randomized` matched "**random** access" and bare `developer` matched "we
**develop** a protocol". Stemming applies per word *inside* a phrase, so
`"random assignment"` is safe where bare `randomized` is not. `blocks.json ->
stem_unsafe` lists the dropped terms per source. The list differs by source:
Semantic Scholar keeps `developer` distinct from `develop` but stems `randomized`.

Ambiguous acronyms: bare `SOC` matches 2,526 arXiv abstracts, most of them about
spin-orbit coupling or system-on-chip, so only the phrases `"SOC code"` and
`"Standard Occupational Classification"` are used. `O*NET` is rendered as `"O NET"`
(58) plus `ONET` (12); stripping the `*` alone left 12.

## Record as you iterate

| date | variant | change | arXiv | S2 | judgement from titles |
|---|---|---|---:|---:|---|
|  |  |  |  |  |  |
"""


def markdown(blocks):
    """The full worksheet as Markdown: preamble plus every variant's rows and links."""
    unsafe = _stem_unsafe(blocks)
    d_ax, d_s2 = unsafe.get("arxiv", frozenset()), unsafe.get("semanticscholar", frozenset())
    out = [
        "# Manual search worksheet\n",
        f"Generated from `scripts/search/blocks.json` v{blocks['version']}. Regenerate after "
        "any edit with `python3 -m scripts.search.worksheet --all --markdown "
        f"search/MANUAL_SEARCH.md`. Window: from {blocks['date_from']}.\n",
        PREAMBLE,
    ]
    for v, spec in blocks["variants"].items():
        g = variant_groups(v, blocks)
        out.append(f"\n---\n\n## `{v}`\n\n{spec['label']}\n")
        out.append("### arXiv advanced form: one row per block, field = Abstract, operator AND\n")
        for i, row in enumerate(arxiv_rows(g, d_ax), 1):
            out.append(f"**Row {i}**\n\n```\n{row}\n```\n")
        out.append(f"[Open prefilled in arXiv]({arxiv_url(g, 'abstract', drop=d_ax)})\n")
        out.append("### Semantic Scholar bulk query\n")
        out.append(f"```\n{s2_string(g, d_s2)}\n```\n")
        out.append(f"[Open in Semantic Scholar]({s2_url(g, drop=d_s2)})\n")
    return "\n".join(out)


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
    ap.add_argument("--markdown", metavar="PATH",
                    help="write the full worksheet (all variants) to PATH instead of printing")
    args = ap.parse_args()

    blocks = load_blocks(args.blocks)
    if args.markdown:
        Path(args.markdown).write_text(markdown(blocks))
        print(f"wrote {args.markdown}")
        return 0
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
