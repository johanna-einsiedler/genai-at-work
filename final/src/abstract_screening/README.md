# Abstract screening (Work experiments)

The screener is Gemini 3.1 Pro under prompt t1v0 (`prompt_t1v0.md`, five runs per record; `llm_screen.py`). A record is excluded when every run finds a criterion false, kept when every criterion is true, and sent to full text when a cell is undecided. The human labels are the three coders' abstract labels on the random sample, the adjudicated reference labels, and the labelled sample followed up at full text. `evaluate.py` scores the screener against them.

| file | what it is | key fields |
|---|---|---|
| `prompt_t1v0.md` | the system instruction as run; prompt_versions.jsonl its hash and approval |  |
| `human_labels/labels_sample.csv` | the random sample drawn for labelling (strata, weights, batch) | record_id, stratum, weight, split, batch |
| `human_labels/labels_long.csv` | every coder's labels, one row per coder and record | record_id, labeler, t1_* cells |
| `human_labels/labels_reference*.csv` | the adjudicated reference labels (batch 1, batch 2) | record_id, t1_* cells |
| `human_labels/adjudication*.csv` | the adjudication of disagreements: category, theme, final verdicts | record_id, final_verdicts |
| `human_labels/labelled_sample_t1.csv` | the labelled sample with both coders' cells and the full-text follow-up | record_id, a_t1_*, b_t1_*, fulltext_meets_criteria |
| `results/llm_decisions.csv` | the screener's decision per record | record_id, verdict (include / full_text / exclude), exclusion_criterion, unanimous_cells |
| `results/llm_labels_per_run.csv` | the five runs' cells and rationales | record_id, run, t1_* cells, rationale |
| `results/kept_for_full_text.csv` | the records that go on to full text | record_id, abstract_verdict (include / full_text) |
| `results/tables/` | the statistics tables of the paper's appendix |  |
