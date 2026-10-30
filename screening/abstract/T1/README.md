# Work experiments (T1): abstract screening results

The final abstract-screening data for the Work experiments tier, in one place, and the script
that compares the screener with the human labels. Everything the manuscript reports about this
stage comes from these files. Exported by `scripts/screening/export_t1_abstract_results.py`
from the working data in `screening/abstract/`; the comparison needs nothing outside this folder.

## Files

| File | What it holds |
|---|---|
| `labels.csv` | Every human-labelled abstract, one row each. `set = batch1`: the 200 Work experiments records of the first labelling round, each labelled by two of three coders (`coder_a`, `coder_b`, columns `a_*` and `b_*`); disagreements were settled in a joint session, and the agreed labels are the reference `ref_*`, the gold label, with the adjudication rationale. Coders stop at the first false, so later criteria are blank; two records were not completed. `set = audit_exclusion` and `audit_decoy`: the 180 records one author labelled afterwards, a random 150 of the screener's exclusions and, mixed in unmarked, 30 screener keeps whose full text the model later scored at 0.9 or higher (`fulltext_score`); `ref_*` (and `a_*`, `coder_a = reader`) are the labels after a consistency review that was blind to the screener's decisions, `original_*` the labels before it (`corrected_after_review = 1` where they differ). The `fulltext_*` columns carry the verdict of the records read in full: the three coder-kept records the screener excluded, the five coder-unclear records it kept, and the one audit record (the hand-written source is `screening/fulltext/T1/fulltext_resolutions.csv`). |
| `llm_labels.csv` | The screener's answers, one row per record and run: Gemini 3.1 Pro, prompt `t1v0` (the criteria text as written, no guidance), 5 runs per abstract. Per run the four criteria (true / false / unclear), the sample size it read, and its one-sentence rationale. `in_pool = 1` marks the 3,508 records of the Work experiments pool; the 4 labelled records a later pool rebuild dropped carry 0. |
| `prompt_t1v0.md` | The prompt as applied, verbatim, with its request hash. |
| `compare.py` | The comparison. Writes `tables/`. |
| `tables/` | `llm_decisions.csv` (the per-record aggregate of the runs and the verdict), `t1_initial.tex` (first round against the screener, per criterion and decision level), `t1_followup.tex` (the 180 follow-up records), `t1_recall.tex` (recall of the stage: labelled sample, audit, pooled), `t1_summary.tex` and `appendix_t1_screening.tex` (the one table the manuscript carries, inserted into its appendix by `scripts/search/paper_tables.py`), and `summary.md`. |
| `archive/` | Everything else: the abstracts of every record screened, the earlier separate label and run files, the audit sheets and pages, the tuning loop's prompts and reports. |

## Decision rule

A record is excluded when a criterion is false, kept for full text screening otherwise, and
included directly when every criterion is true. Coders and reader apply the same rule to their
own labels, stopping at the first false.

## Recall

A relevant record is one that meets the criteria when read in full: the coders' includes count
as meeting, coder-unclear kept records only when read in full and found to meet, and unclear
records not yet read are left out and counted in the captions. The labelled sample gives recall
directly. The audit estimates the relevant records left among the exclusions: the share of the
150 random exclusions the reader keeps, after a full-text read, applied to all exclusions,
against the relevant records expected among the kept (the share of labelled screener keeps the
coders also kept, applied to the pool). The pooled row adds the screener's exclusions in the
labelled sample, which are a random sample of exclusions as well, with the same definition of a
relevant record. Intervals are 95% Wilson; the one-sided 95% bounds are Clopper-Pearson.

## Run

```
python3 -m scripts.screening.export_t1_abstract_results   # refresh the files from the working data
python3 compare.py
```
