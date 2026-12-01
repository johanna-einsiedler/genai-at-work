#!/usr/bin/env python3
"""Write the hand-search kit: one ready-to-paste string per database, plus instructions.

    python3 -m scripts.search.manual_kit --variant T1.primary      # also T2.primary, T3.primary

Generates data/search/manual/README_<tier>.md from the frozen term blocks, so the strings a
person pastes into Scopus or Web of Science are the same terms the scripted
sources used. Also creates the export folders, a log sheet, and a CSV template
for sources with no export function.

All of these engines stem their queries, so — as with the scripted sources —
what they return is a superset, and import_manual.py applies the exact filter
to the exported titles and abstracts afterwards.
"""

import argparse
import sys
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .render import frozen_entry, load_blocks, manual_key, variant_groups  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import SEARCH_MANUAL as MANUAL  # noqa: E402
SOURCES = ["scopus", "wos"]
# Dropped 2026-10-06: EBSCO/ProQuest, Google Scholar, the Brookings website (effort);
# the ACM Digital Library (Scopus indexes its proceedings; it added 1 of 56 T1 records).

# Google Scholar truncates queries at ~256 characters and does not parse nested
# parentheses reliably, so it gets short queries aimed at different angles
# instead of the full string. It is a supplementary source: first 200 results each.
SCHOLAR = {
    "T1": [
        '"generative AI" OR ChatGPT OR "large language model" productivity experiment workers',
        '"generative AI" OR LLM "field experiment" OR "randomized controlled trial" workers productivity',
        '"GitHub Copilot" OR "AI coding assistant" developers productivity "randomized" OR "experiment"',
        'ChatGPT OR "generative AI" professionals OR freelancers "task performance" experiment',
        '"generative AI" OR ChatGPT "difference-in-differences" OR "natural experiment" workers productivity',
    ],
    "T2": [
        '"AI exposure" OR "exposure to AI" occupations tasks index',
        '"generative AI" OR "large language models" occupational exposure measure',
        '"artificial intelligence" "automation risk" OR automatability occupations tasks',
        '"AI exposure" occupations "O*NET" OR ONET OR ISCO wages',
        '"large language models" "labor market" OR "labour market" exposure tasks skills',
    ],
    "T3": [
        '"generative AI" OR ChatGPT employment "job postings" OR vacancies',
        '"artificial intelligence" "labor demand" OR "labour demand" occupations evidence',
        '"generative AI" OR "large language models" freelancers earnings "online labor market"',
        '"AI adoption" firms employment wages "difference-in-differences" OR "event study"',
        '"generative AI" "entry-level" OR junior hiring employment',
    ],
}
BROOKINGS = {
    "T1": ["generative AI productivity experiment", "generative AI workers randomized",
           "ChatGPT productivity workers evidence", "AI assistant field experiment"],
    "T2": ["AI exposure occupations", "generative AI occupational exposure", "automation risk jobs AI"],
    "T3": ["AI labor market employment", "generative AI jobs wages", "AI job postings hiring"],
}


def _term(t):
    t = " ".join(t.replace("*", " ").split())            # O*NET -> "O NET"
    return f'"{t}"' if (" " in t or "-" in t) else t


def boolean(groups):
    return " AND ".join("(" + " OR ".join(dict.fromkeys(_term(t) for t in g)) + ")"
                        for g in groups)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--variant", default="T1.primary")
    a = ap.parse_args()
    blocks = load_blocks()
    tier = manual_key(a.variant)                              # T1 for T1.primary, T1_wide for T1.wide: its own kit and export folders
    groups = variant_groups(a.variant, blocks)
    fz = frozen_entry(a.variant, blocks)
    d0, d1 = (fz["window"] if fz else (blocks["date_from"], str(date.today())))
    core = boolean(groups)

    for s in SOURCES:
        (MANUAL / "exports" / tier / s).mkdir(parents=True, exist_ok=True)
        (MANUAL / "exports" / tier / s / ".gitkeep").touch()
    log = MANUAL / "log.csv"
    if not log.exists() or log.read_text().strip().count("\n") == 0:
        log.write_text("date,tier,source,query_or_string,limits_applied,hits_shown,"
                       "records_exported,export_file,notes\n")
    (MANUAL / "hand_template.csv").write_text("title,authors,year,url,doi,abstract\n")

    frozen = (f"frozen on {fz['frozen_on']}, fingerprint `{fz['terms_fingerprint']}`"
              if fz else "NOT FROZEN — draft terms")
    md = f"""# Hand-search kit — {a.variant}

One kit per tier (README_T1.md, README_T2.md, README_T3.md) and one per further string of a tier
(README_T1_wide.md). Each database is searched once per kit, and each kit's exports go in their own folder.

Generated by `python3 -m scripts.search.manual_kit --variant {a.variant}` from
`scripts/search/blocks.json` ({frozen}). **Window: {d0} to {d1}.**

## How this works

1. Run the search in each database below and export **all** results, with abstracts.
2. Save each export, under any file name, in `data/search/manual/exports/{tier}/<source>/`.
3. Add one line per search to `data/search/manual/log.csv` (date, tier, string used, hits shown,
   records exported). PRISMA needs these numbers.
4. Run `python3 -m scripts.search.import_manual --variant {a.variant}`.

You do not need to check results by eye. These engines stem their queries, so they
return more than we want; the importer applies the same exact filter the scripted
sources went through, and reports how many papers each database found that nothing
else did. If a database rejects the string as too long, split it at an `AND` into two
searches and export both — the importer de-duplicates.

## Scopus

Advanced search. Paste, then export as **RIS** (or CSV) with *Citation information* and
*Abstract & keywords* ticked. Up to 20,000 records per export.

```
TITLE-ABS-KEY ( {core} ) AND PUBYEAR > {int(str(d0)[:4]) - 1}
```

## Web of Science

Advanced search, Core Collection. Set the date range to {d0} – {d1}. Export as
**RIS** ("Other reference software"), record content **Full Record**, 1,000 at a time.

```
TS=( {core} )
```

## Not searched by hand

EBSCO/ProQuest, Google Scholar and the Brookings website were dropped on 2026-10-06
(effort), and the ACM Digital Library too: Scopus indexes its proceedings, and the ACM
export added 1 record in 56 for T1 and none for T2.
Google Scholar can still serve for e-mail alerts of new papers (no export needed).

## Not needed by hand

CEPR discussion papers are downloaded whole from EconPapers by
`institutional_search.py --sources cepr` and filtered like every other scripted source.
"""
    (MANUAL / f"README_{tier}.md").write_text(md)
    print(f"wrote {(MANUAL / f'README_{tier}.md').relative_to(ROOT)}  "
          f"(string length {len(core):,} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
