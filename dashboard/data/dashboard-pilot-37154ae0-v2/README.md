# dashboard pilot — release v2

Frozen on 2026-11-17 · content sha256 `4e8fc3d60ef16349247bb39fec076f4eb03ea75415978e0442e2dfa85c786e77` · AI-only · 114 papers

## How to cite

[author] (2026). dashboard pilot (version 2) [Data set]. Metalens. https://metalens.tech/dataset?id=37154ae0-3226-44f3-821e-a639488239ab

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (212 rows)
- `tables/arms.json` — one row per arm (750 rows)
- `tables/outcomes.json` — one row per outcome (1662 rows)
- `tables/results.json` — one row per result (8421 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
