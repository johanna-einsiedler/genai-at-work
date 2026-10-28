# dashboard pilot — release v2

Frozen on 2026-10-28 · content sha256 `9e89ffa6025b4b95e635b4b0682717312bed530d0cd3d3ed3e6fcbdb6ec7659e` · AI-only · 7 papers

## How to cite

[author] (2026). dashboard pilot (version 2) [Data set]. Metalens. https://metalens.tech/dataset?id=82467290-5efd-4b43-80b7-8d649c4e2785

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (22 rows)
- `tables/arms.json` — one row per arm (62 rows)
- `tables/outcomes.json` — one row per outcome (175 rows)
- `tables/results.json` — one row per result (595 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
