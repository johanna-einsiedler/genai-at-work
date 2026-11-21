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
screening/
  criteria.md     the inclusion criteria of the three tiers — the protocol every prompt quotes verbatim
  abstract/       the abstract stage: the labelled sample (labels_sample.csv, labels_assignment.csv, sample_design.json),
                  coder_labels/ (the three coders' exports as they made them), labels_reference.csv (the final
                  verdicts after adjudication), prompts/, llm/ (runs), queues/, decisions.jsonl
    T1/           the prepared Work experiments results (abstracts, runs, labels, compare.py, tables)
  fulltext/
    T1/           the full-text stage for Work experiments: fulltext_scores.*, the calibration sample, labels,
                  review pages and decisions, llm/, metalens/ (packages, exports), prompts/, metalens_preset/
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

- Abstract screening: `scripts/screening/` — `build_pool.py`, `llm_screen.py`, `evaluate.py`, the labelling pages
  (`label_ui.py`, `label_mobile.py`), `adjudicate.py`; the Work experiments results in `screening/abstract/T1/`.
- Full-text screening: `fulltext_judge.py`, `fulltext_metalens.py`, `calibration_*.py`, `calibration_review.py`.
- Extraction (labeling): `labeling/README.md` has the batch procedure and the coder instructions.
- The manuscript's generated tables: `python3 -m scripts.search.paper_tables --tex overleaf/main.tex`.

`SCREENING_DIR` and `FULLTEXT_DIR` point the two screening stages at a scratch directory for tests.
