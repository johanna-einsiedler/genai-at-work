# Labour market effects (T3): abstract screening results

The abstract-screening data for the Labour market effects tier, in one place, and the script that
compares the screener with the human labels. The folder mirrors `../T1/` (the closed Work
experiments stage) and is filled as the T3 stage advances. Exported by
`scripts/screening/export_t3_abstract_results.py` from the working data in `screening/abstract/`;
the comparison needs nothing outside this folder.

## Files

| File | What it holds |
|---|---|
| `labels.csv` | Every human-labelled abstract, one row each: `set = batch1` (100 records drawn with the first sample) and `batch2` (the 100 of the October 2026 top-up). Each was labelled by two of three coders (`coder_a`, `coder_b`, columns `a_*` and `b_*`; coders stop at the first false, so later criteria are blank). `ref_*` is the reference, the gold label: batch 1 was settled in the joint adjudication session (`adjudication_rationale`), batch 2 on a review page with the adjudicator's rule that unclear stands against false (`settled_by`). Three batch-1 reference includes were corrected on 30 October 2026 (firm performance and perceptions are not labour-market outcomes). The `fulltext_*` columns carry the verdict of the records read in full (the hand-written source is `screening/fulltext/T3/fulltext_resolutions.csv`, not yet written). The follow-up reading of screener exclusions (`set = audit_exclusion`, `audit_decoy`) is appended once it exists. |
| `llm_labels.csv` | The screener's answers, one row per record and run: Gemini 3.1 Pro, prompt `t3v1` (the criteria text as written, the batch-1 and batch-2 adjudication rules folded in, no guidance), 5 runs per abstract. Per run the four T3 criteria and the one-sentence rationale. The labelled set until the pool is screened; `in_pool = 1` marks the 8,745 records the T3 search retrieved. |
| `prompt_t3v1.md` | The prompt as applied, verbatim, with its request hash. |
| `compare.py` | The comparison. Writes `tables/`. |
| `tables/` | `llm_decisions.csv`, `t3_initial.tex` (both rounds against the screener), `t3_recall.tex`, `t3_summary.tex`, `summary.md`, and, once the pool is screened and the audit read, `t3_followup.tex` and `appendix_t3_screening.tex` (inserted into the manuscript's appendix by `scripts/search/paper_tables.py`). |
| `archive/` | Everything else: the abstracts of the T3 pool, the earlier separate files, the batch-1 review file (its suggestions were never decided; the batch-2 rules settled the same questions), and `batch2/` with the coders' pages and exports, the review page's suggestions, decisions and resolution, and the labelled ids. The batch-2 reference itself sits beside the batch-1 one in `screening/abstract/labels_reference_batch2.csv`, where the evaluation reads it. |

## Decision rule and recall

A record is excluded when a criterion is false, kept for full text screening otherwise, and
included directly when every criterion is true. A relevant record is one that meets the criteria
when read in full: the coders' includes count as meeting, coder-unclear kept records only when
read in full and found to meet, and unclear records not yet read are left out and counted in the
captions. The elusion rows (the audit of the screener's exclusions, alone and pooled with the
labelled sample's exclusions) follow once the pool is screened and the audit is read, with the
same definition.

## Run

```
python3 -m scripts.screening.export_t3_abstract_results   # refresh the files from the working data
python3 compare.py
```
