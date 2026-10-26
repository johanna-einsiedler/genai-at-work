# Work experiments (T1): abstract screening results

The final abstract-screening data for the Work experiments tier, in one place, and the script
that compares the screener with the human labels. Everything the manuscript reports about this
stage comes from these files. Exported by `scripts/screening/export_t1_abstract_results.py`
from the working data in `screening/abstract/`; the comparison needs nothing outside this folder.

## Files

| File | What it holds |
|---|---|
| `abstracts.csv` | Every record the screener assessed: the 3,508 records of the Work experiments pool (`in_pool = 1`) and the 4 labelled records a later pool rebuild dropped (`in_pool = 0`). Title, abstract, DOI, link, venue, year, the tier searches that retrieved it, and the predatory-list flag. |
| `llm_runs.csv` | The screener's answers, one row per record and run: Gemini 3.1 Pro, prompt `t1v0` (the criteria text as written, no guidance), 5 runs per abstract. Per run the four criteria (true / false / unclear), the sample size it read, and its one-sentence rationale. |
| `llm_decisions.csv` | Written by `compare.py`: the per-record aggregate of the runs (a criterion is true or false only if all runs say so, unclear otherwise), the verdict (include / full_text / exclude), the criterion that excludes, and how many of the four criteria were answered identically in all runs. |
| `labels_batch1_coders.csv` | The 200 Work experiments records of the first labelling round. Each was labelled by two of three coders (`coder_a`, `coder_b`, columns `a_*` and `b_*`), disagreements were settled in a joint session, and the agreed labels are the reference (`ref_*`) with the adjudication rationale. Coders stop at the first false, so later criteria are blank. Two records were not completed. |
| `labels_audit_reader.csv` | The 180 records one author labelled afterwards: a random 150 of the screener's exclusions (`set = screener_exclusion`) and, mixed in unmarked, 30 screener keeps whose full text the model later scored at 0.9 or higher (`set = decoy_screener_keep`, `fulltext_score`). `reader_*` are the labels after a consistency review that was blind to the screener's decisions; `original_*` are the labels before it (`corrected_after_review = 1` where they differ) and `notes` says why. `fulltext_*` carries the verdict for the one exclusion the reader kept, which was then read in full. |
| `fulltext_resolutions.csv` | Records whose abstract label was unclear and that were read in full, with the verdict: the three coder-kept records the screener excluded, the five coder-unclear records it kept, and the audit record. Used for the "meets the criteria" recall. |
| `compare.py` | The comparison. Writes `llm_decisions.csv`, the tables below and `tables/summary.md`. |
| `tables/` | `t1_initial.tex` (first round against the screener, per criterion and decision level), `t1_followup.tex` (the 180 follow-up records), `t1_recall.tex` (recall of the stage: labelled sample, audit, pooled), and `appendix_t1_screening.tex` (the three with an introduction, inserted into the manuscript's appendix by `scripts/search/paper_tables.py`). |

## Decision rule

A record is excluded when a criterion is false, kept for full text screening otherwise, and
included directly when every criterion is true. Coders and reader apply the same rule to their
own labels, stopping at the first false.

## Recall

The labelled sample gives recall directly (records the coders kept that the screener keeps).
The audit estimates the relevant records left among the exclusions: the share of the 150
random exclusions the reader keeps, applied to all exclusions, against the relevant records
expected among the kept (the share of labelled screener keeps the coders also kept, applied to
the pool). The pooled row adds the screener's exclusions in the labelled sample, which are a
random sample of exclusions as well. Intervals are 95% Wilson; the one-sided 95% bounds are
Clopper-Pearson.

## Run

```
python3 compare.py
```
