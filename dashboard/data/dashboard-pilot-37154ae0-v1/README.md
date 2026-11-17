# dashboard pilot — release v1

Frozen on 2026-11-17 · content sha256 `b3858363053d44b40cfbfa383a1eef05d568477a475de0960ca6d896ba39a01e` · AI-only · 112 papers

## How to cite

[author] (2026). dashboard pilot (version 1) [Data set]. Metalens. https://metalens.tech/dataset?id=37154ae0-3226-44f3-821e-a639488239ab

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (206 rows)
- `tables/arms.json` — one row per arm (738 rows)
- `tables/outcomes.json` — one row per outcome (1605 rows)
- `tables/results.json` — one row per result (7873 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
