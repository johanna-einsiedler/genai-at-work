# Archive: Work experiments (T1) abstract screening

Working material of the Work experiments abstract-screening stage, moved here when the stage
closed on 20 October 2026. The reported results and the data behind them are in
`results/abstract_screening_T1/`; nothing in the pipeline reads this folder. The scripts kept
here were part of the `scripts.screening` package and do not run from this location without
being moved back.

| Folder | Contents |
|---|---|
| `labelling_audit/` | The follow-up reading of 150 screener exclusions and 30 decoys: the two labelling pages (`audit_T1.html` for the desktop, `audit_T1_mobile.html` as published to claude.ai), the page export with the first 25 labels, the 180 label documents pulled from the published page's store (`exports/artifact/labels/`, with the correction notes), and the judgement page of the one exclusion the reader kept. |
| `queues/` | The audit sheets as drawn by `evaluate --pool` (`audit_excludes.csv`, the 150 random exclusions), the decoys (`audit_decoys.csv`, 30 kept records scored at 0.9 or higher at full text, drawn once with seed 20261020) and the empty title-only sheet. The labels in them are those after the consistency review. |
| `reports/` | Evaluations of prompt `t1v0` on the tuning, test and pooled splits (`eval_*`), and the elusion report. |
| `tuning/` | The prompt-improvement loop that was run and then not used: the agent's rounds, logs and the best-prompt record, plus `test_scored.jsonl`, the marker that the test split was scored once. |
| `prompts/` | The prompt variants the loop wrote (`t1v1` to `t1v12`, `v0` to `v5`). The prompt used, `t1v0`, stays in `search/screening/prompts/`. |
| `llm/` | The screener's runs on the tuning records for each prompt variant, one store per variant. The runs of `t1v0` on the whole pool stay in `search/screening/llm/`. |
| `scripts/` | `tune_prompt.py` (the loop), `audit_page.py` and `audit_mobile.py` (the audit pages and their read-back). |
