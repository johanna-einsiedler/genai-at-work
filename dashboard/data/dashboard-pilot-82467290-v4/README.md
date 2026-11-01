# dashboard pilot — release v4

Frozen on 2026-11-01 · content sha256 `e3f666dc84cb32f98f69ad2d3366f2945ecfd56fd852c6b4eb002854440b615e` · AI-only · 36 papers

## How to cite

[author] (2026). dashboard pilot (version 4) [Data set]. Metalens. https://metalens.tech/dataset?id=82467290-5efd-4b43-80b7-8d649c4e2785

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (74 rows)
- `tables/arms.json` — one row per arm (202 rows)
- `tables/outcomes.json` — one row per outcome (531 rows)
- `tables/results.json` — one row per result (2583 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
