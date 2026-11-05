# dashboard pilot — release v2

Frozen on 2026-11-06 · content sha256 `c6cd8129ef67049a1080196cf3c0f5054a002e8f5d3af081a486981e206b6b1e` · AI-only · 36 papers

## How to cite

[author] (2026). dashboard pilot (version 2) [Data set]. Metalens. https://metalens.tech/dataset?id=2e633d0c-8269-43f1-87b2-3a311c196cca

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (74 rows)
- `tables/arms.json` — one row per arm (202 rows)
- `tables/outcomes.json` — one row per outcome (531 rows)
- `tables/results.json` — one row per result (2583 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
