# Labour market effects (T3): abstract screening results

The abstract-screening data for the Labour market effects tier, in one place, and the script that
compares the screener with the human labels. The folder mirrors `../T1/` (the closed Work
experiments stage) and is filled as the T3 stage advances. Exported by
`scripts/screening/export_t3_abstract_results.py` from the working data in `screening/abstract/`;
the comparison needs nothing outside this folder.

## Files

| File | What it holds |
|---|---|
| `abstracts.csv` | Every record the screener assesses: the 8,745 records the T3 search retrieved (`in_pool = 1`) and any labelled record a later pool rebuild dropped (`in_pool = 0`). Title, abstract, DOI, link, venue, year, the tier searches that retrieved it, and the predatory-list flag. |
| `labels.csv` | Every human-labelled abstract, one row each. `set = labelled`: the 200 records of the labelled sample (100 drawn with the first sample in September 2026, 100 added in the October top-up; the sample is one simple random sample of the T3 pool), each labelled by two of three coders (`coder_a`, `coder_b`, columns `a_*` and `b_*`; coders stop at the first false, so later criteria are blank). `ref_*` is the reference, the gold label, reached in the joint adjudication session for the first hundred and on a review page for the second, with the adjudicator's rule that unclear stands against false; `adjudication_category` says whether the two coders agreed, differed in reason only, or differed in verdict. Three reference includes of the first hundred were corrected on 30 October 2026 (firm performance and perceptions are not labour-market outcomes). `fulltext_meets_criteria` (yes / no) and `fulltext_criterion_failed` are the verdict of the records read in full; they are typed into this file by hand and the export keeps them. The follow-up reading of screener exclusions (`set = audit_exclusion`, `audit_decoy`) is appended once it exists. |
| `llm_labels.csv` | The screener's answers, one row per record and run: Gemini 3.1 Pro, prompt `t3v1` (the criteria text as written, the adjudication rules folded in, no guidance), 5 runs per abstract. Per run the four T3 criteria and the one-sentence rationale. The labelled set until the pool is screened. |
| `prompt_t3v1.md` | The prompt as applied, verbatim, with its request hash. |
| `compare.py` | The comparison. Writes `tables/`. |
| `tables/` | `llm_decisions.csv`, `t3_initial.tex` (the labelled sample against the screener), `t3_recall.tex`, `t3_summary.tex`, `summary.md`, and, once the pool is screened and the audit read, `t3_followup.tex` and `appendix_t3_screening.tex` (inserted into the manuscript's appendix by `scripts/search/paper_tables.py`). |
| `archive/screening/abstract/T3/` (repository root) | Everything else: the earlier separate files, the review file of the first hundred (its suggestions were never decided; the later rules settled the same questions), and `batch2/` with the second hundred's coder pages and exports, the review page's suggestions, decisions and resolution, and the labelled ids. The reference labels in the evaluation's shape sit in `screening/abstract/` (`labels_reference.csv` and `labels_reference_batch2.csv`), where `evaluate.py` reads them. |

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
