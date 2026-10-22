# Extraction evaluation

`compare.py` (self-contained) reads the coders' labels gathered by
`scripts/extraction/collect_labels.py` (`human_cells.csv`, `papers_labelled.csv`,
`row_alignment.csv`, `events.csv`), the extraction run (`search/extraction/extractions.jsonl`)
and the PPI estimates (`ppi_estimates.json`, from `scripts/extraction/ppi.py`), and writes
`tables/*.tex` (spliced into the manuscript's appendix by `paper_tables.py`) and `summary.md`.

`dashboard.html` is built by `scripts/extraction/dashboard.py` from the canonical dataset;
`synthesis/` holds the per-group drafts of `scripts/extraction/synthesize.py`.
