# dashboard pilot — release v3

Frozen on 2026-11-24 · content sha256 `a57ca8bdc3c7404477406252cd9c3cd2550c343f8de3a919639f94fb0af91d84` · AI-only · 115 papers

## How to cite

[author] (2026). dashboard pilot (version 3) [Data set]. Metalens. https://metalens.tech/dataset?id=51b31f24-f34d-46c2-8558-c0418fcd6c64

## Files

- `release.json` — what this release is, and per row layout the columns it offers
- `tables/entries.json` — one row per task (211 rows)
- `tables/arms.json` — one row per arm (745 rows)
- `tables/outcomes.json` — one row per outcome (1636 rows)
- `tables/results.json` — one row per result (10032 rows)
- `evidence.json` — the quote, page and source behind every cell that has one (`cells[unit][row index][column]` → `items`)

Quotations are cut to at most 200 characters around the extracted value, the snippet length publishers' text-and-data-mining terms allow for published output; a cut end is marked with an ellipsis. The full quotations are kept with the dataset on Metalens, where its owner reviews them against the papers.

Every value was extracted from the cited paper; columns marked `derived` are computed from extracted values by the stated formula. Made with Metalens.
