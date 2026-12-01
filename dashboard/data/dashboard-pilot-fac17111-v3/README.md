# dashboard pilot — release v3

Frozen on 2026-12-01 · content sha256 `e04a895dbff6aac3fb5bb4964807830d545ca4b4a655fe690475820dd303aee1` · AI-only · 109 papers

## How to cite

[author] (2026). dashboard pilot (version 3) [Data set]. Metalens. https://metalens.tech/dataset?id=fac17111-7c6d-4b8c-84d4-64cf90f1e5de

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (261 rows)
- `tables/arms.json` — one row per arm (795 rows)
- `tables/outcomes.json` — one row per outcome (1513 rows)
- `tables/results.json` — one row per result (8937 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
