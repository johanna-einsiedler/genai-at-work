# Generative AI and work — a living systematic review

The code and records of the review (an extension of del Rio-Chanona et al. 2025). The
manuscript lives in the Overleaf clone `overleaf/` (its own git remote, not tracked here).

## Layout

```
data/
  abstracts/      the screening pools (pool.jsonl and the T1/T2/T3 pools; regenerable), abstract backfills,
                  the predatory-journal list, Zotero exports
  pdfs/           pdf/ and txt/ (the full texts and their text layers; not tracked), status.csv, fetch_log.csv,
                  missing_pdf.csv, rejected/, initial_set/ (the first 17-paper corpus)
  search/         raw/ and results/ (the search caches; regenerable), queries/, manual/ (the hand searches)
screening/        the three screening stages, one README (screening/README.md) for all of them
  criteria.md     the inclusion criteria — the protocol every prompt quotes verbatim
  abstract/       stage 1, title and abstract; T1/ holds the prepared results the manuscript reports
  fulltext/T1/    sample_size/ (stage 2, the gate) and other_criteria/ (stage 3: the judge, calibration/, audit/)
                  each stage: the model's answers (llm/) and decisions, labels_sample.csv, coder_labels/, labels_reference.csv
labeling/         the data extraction: taxonomy/ and rules.md -> codebook.md; passages/ (pass 1), model/ (pass 2),
                  summaries/, complexity/, dataset/ (the canonical records), metalens/ (import files, exports,
                  corrections), compare.py and tables/, dashboard.html, synthesis/; archive/initial_set/ holds the
                  first extraction round
scripts/          the code: search/, screening/ (abstract and full-text stages), extraction/ (the labeling stage),
                  paths.py (every directory in one place)
```

Only the Work experiments tier (T1) is kept for now: the labour-market tier (T3), the archived working material
(`archive/`) and the early write-up (`writeup/`) were removed on 21 Nov 2026 and stay in the git history
(`git show 14e9687a:<path>`).

## Where to start

- Screening: `screening/README.md` — the flow with its counts, the files of each stage and the scripts that write them.
- Extraction (labeling): `labeling/README.md` has the batch procedure and the coder instructions.
- The manuscript's generated tables: `python3 -m scripts.search.paper_tables --tex overleaf/main.tex`.

`SCREENING_DIR` and `FULLTEXT_DIR` point the two screening stages at a scratch directory for tests.
