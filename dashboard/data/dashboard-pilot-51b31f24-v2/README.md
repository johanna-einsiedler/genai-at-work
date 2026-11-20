# dashboard pilot — release v2

Frozen on 2026-11-20 · content sha256 `b81058ff6d28f449742c483c9eaeb5f47bbc6ff877c38e904970352795a3c3af` · AI-only · 115 papers

## How to cite

[author] (2026). dashboard pilot (version 2) [Data set]. Metalens. https://metalens.tech/dataset?id=51b31f24-f34d-46c2-8558-c0418fcd6c64

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (211 rows)
- `tables/arms.json` — one row per arm (745 rows)
- `tables/outcomes.json` — one row per outcome (1636 rows)
- `tables/results.json` — one row per result (10032 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
