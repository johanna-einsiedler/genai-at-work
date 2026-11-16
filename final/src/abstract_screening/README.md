# Abstract screening (Work experiments)

Three coders labelled a stratified random sample of 200 records (two coders each, rotating pairs); their disagreements were adjudicated into reference labels. The screener is Gemini 3.1 Pro under prompt t1v0 (`prompt_t1v0.md`), five runs per record, answering every criterion as true / false / unclear; the verdict follows from the runs by one fixed rule in `common.py`: a record is excluded when every run finds a criterion false, kept when every criterion is true, and sent to full text when a cell is undecided. `evaluate.py` scores the screener against the reference labels and writes the pool decisions.

| file | what it is | key fields |
|---|---|---|
| `prompt_t1v0.md` | the system instruction as run; `prompt_versions.jsonl` its hash and approval record |  |
| `common.py` | the criteria, the three-valued answers and the decision rule, defined once for coders and model alike |  |
| `prompts.py` | the versioned prompt files: the criteria block verbatim, a guidance block, the output rules; approval by a human recorded |  |
| `llm_screen.py` | the screener: sends each record to the model `--runs` times under the prompt, stores every answer | record_id, run, t1_* cells, rationale |
| `evaluate.py` | turns the runs into decisions, scores them against the reference labels (agreement, recall, precision, by criterion), writes the pool's decisions and the audit lists, computes the elusion of the exclusions |  |
| `sample_labels.py` | draws the stratified labelling sample with its weights and the tuning / test split | record_id, stratum, weight, split |
| `assign_coders.py` | deals every sampled record to two of the three coders in rotating pairs with equal workload | record_id, coder_a, coder_b |
| `label_ui.py` | writes one self-contained labelling page per coder (title, link, abstract, one true / false / unclear toggle per criterion; coders stop at the first false) |  |
| `collect_labels.py` | collects the coders' exports into labels_long_raw.csv (as exported) and labels_long.csv (after the stop-at-first-false rule) | record_id, labeler, t1_* cells |
| `adjudicate.py` | compares the two coders' sheets, queues the disagreements, reports agreement, and produces the reference labels once every disagreement is resolved |  |
| `adjudicate_ui.py` | the adjudication page (both coders' cells side by side, finals prefilled where they agree) and the collector that turns its export into the reference |  |
| `correct_adjudication.py` | applies post-hoc corrections (adjudication_corrections.csv) to an adjudication export without modifying the original |  |
| `export_t1_abstract_results.py` | exports the final T1 abstract-screening data (abstracts, labels, the model's labels, decisions) and the appendix tables |  |
| `human_labels/labels_sample.csv` | the 200-record sample: stratum, weight, split | record_id, stratum, weight, split |
| `human_labels/labels_long_raw.csv, labels_long.csv` | every coder's labels, one row per coder and record, raw and after the stop-at-first-false rule | record_id, labeler, t1_* cells |
| `human_labels/labels_disagreements.csv, adjudication_queue.csv` | the cells the two coders disagreed on, as queued for the meeting | record_id |
| `human_labels/adjudication.csv, adjudication_themes.csv, adjudication_corrections.csv` | the adjudication: category and theme of each disagreement, the final verdicts, later corrections | record_id, final_verdicts |
| `human_labels/labels_reference.csv` | the reference labels after adjudication | record_id, t1_* cells |
| `human_labels/labelled_sample_t1.csv` | the labelled sample with both coders' cells, the reference, and the full-text follow-up of the kept records | record_id, a_t1_*, b_t1_*, ref_*, fulltext_meets_criteria |
| `results/llm_labels_per_run.csv` | the five runs' cells and rationales for every screened record | record_id, run, t1_* cells, rationale |
| `results/llm_decisions.csv` | the screener's decision per record | record_id, verdict (include / full_text / exclude), exclusion_criterion, unanimous_cells |
| `results/kept_for_full_text.csv` | the 675 records that go on to full text | record_id, abstract_verdict (include / full_text) |
| `results/tables/` | the statistics of the paper's appendix (t1_initial, t1_followup, t1_recall, t1_summary) as LaTeX, and summary.md |  |
