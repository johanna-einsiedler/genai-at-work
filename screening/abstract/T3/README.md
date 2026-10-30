# Labour market effects (T3): abstract screening results

The abstract-screening data for the Labour market effects tier, in one place, and the script that
compares the screener with the human labels. The folder mirrors `../T1/` (the closed Work
experiments stage); it is filled as the T3 stage advances. Exported by
`scripts/screening/export_t3_abstract_results.py` from the working data in `screening/abstract/`;
the comparison needs nothing outside this folder.

## Files

| File | What it holds |
|---|---|
| `abstracts.csv` | Every record the screener assesses: the 8,745 records the T3 search retrieved (`in_pool = 1`) and any labelled T3 record a later pool rebuild dropped (`in_pool = 0`). Title, abstract, DOI, link, venue, year, the tier searches that retrieved it, and the predatory-list flag. |
| `llm_runs.csv` | The screener's answers, one row per record and run: Gemini 3.1 Pro, prompt `t3v1` (the criteria text as written, the batch-1 and batch-2 adjudication rules folded in, no guidance), 5 runs per abstract. Per run the four T3 criteria (true / false / unclear) and the one-sentence rationale. The labelled set until the pool is screened. |
| `llm_decisions.csv` | Written by `compare.py`: the per-record aggregate of the runs (a criterion is true or false only if all runs say so, unclear otherwise), the verdict (include / full_text / exclude), the criterion that excludes, and how many of the four criteria were answered identically in all runs. |
| `labels_coders.csv` | The 200 labelled T3 records: batch 1 (100, drawn with the first sample) and batch 2 (100, the top-up of October 2026). Each was labelled by two of three coders (`coder_a`, `coder_b`, columns `a_*` and `b_*`; coders stop at the first false, so later criteria are blank), and the reference labels (`ref_*`) are how the record was settled: batch 1 in the joint adjudication session (`adjudication_rationale`), batch 2 on the review page with the adjudicator's rule that unclear stands against false (`settled_by`, see `batch_reference.py`). Three batch-1 reference includes were corrected on 30 October 2026 (firm performance and perceptions are not labour-market outcomes). |
| `labels_reference_batch2.csv`, `t3_label_review_batch2*.csv`, `divergent*.csv` | The batch-2 working files: the reference in the shape of `labels_reference.csv`, the review page's suggestions and resolution, and the 37 records where the reference and the screener diverge (with the PDFs retrieved for their full-text resolution). |
| `fulltext_resolutions.csv` | Records whose abstract label was unclear and that were read in full, with the verdict (written by hand, in the shape of `../T1/fulltext_resolutions.csv`; this folder's export only checks it). Used for the "meets the criteria" recall. Not yet written. |
| `compare.py` | The comparison. Writes `llm_decisions.csv`, the tables below and `tables/summary.md`. |
| `tables/` | `t3_initial.tex` (both labelling rounds against the screener, per criterion and decision level), `t3_recall.tex` (recall of the stage), `t3_summary.tex` (the one table the manuscript carries), and, once the pool is screened, `t3_followup.tex` (the follow-up reading) and `appendix_t3_screening.tex` (inserted into the manuscript's appendix by `scripts/search/paper_tables.py`). |

## Decision rule and recall

A record is excluded when a criterion is false, kept for full text screening otherwise, and
included directly when every criterion is true. Recall is taken over the records that meet the
criteria when read in full: the coders' includes count as meeting, coder-unclear kept records only
when read in full and found to meet, and unclear records not yet read are left out and counted in
the captions. The elusion rows (the audit of the screener's exclusions, alone and pooled with the
labelled sample's exclusions) follow once the pool is screened and the audit is read, with the
same definition of a relevant record.

## Run

```
python3 -m scripts.screening.export_t3_abstract_results   # refresh the files from the working data
python3 compare.py
```
