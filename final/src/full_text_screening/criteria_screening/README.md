# Full-text screening, pass 2: criteria 1, 2 and 4

The judge (`fulltext_judge.py` with FULLTEXT_PASS=2) reads the gate's survivors under the criteria of `prompt_t1v3_pass2.md`: a first call extracts quoted evidence per criterion, the quotes are verified against the PDF text, and a judge call scores each criterion five times; the score is the smallest criterion probability. The cut of 0.05, fixed on the calibration set (gold v2.2) before the pool was scored, excludes automatically; every automatic exclusion outside the calibration set is read in the audit (`excl_audit.py`). `pass2_eval.py` scores the judge against the gold. gold v1 is the earlier single-coder labelling of the same 150 papers under the previous wording.

| file | what it is | key fields |
|---|---|---|
| `prompt_t1v3_pass2.md` | the second pass's prompt (criteria 1, 2 and 4 verbatim from criteria.md); criteria.md the criteria |  |
| `results/fulltext_scores_pass2.csv` | one row per paper scored in pass 2 (the 295 gate survivors and the rest of the 150 calibration papers): per-criterion probabilities, the judge's flag | record_id, t1_ai_treatment_judge, t1_work_outcome_judge, t1_design_judge, human_review |
| `results/gate_survivor_ids.txt` | the 295 papers scored | record_id |
| `human_labels/gold_v1.csv` | gold v1: one author's cells on the 150 calibration papers, earlier wording | record_id, t1_* cells, verdict |
| `human_labels/gold_v2/calibration_gold_v2_2.csv` | gold v2.2: the calibration cells under t1v3 after rounds 1-3 (the current gold) | record_id, t1_* cells, verdict_v2 (current), verdict (v1) |
| `human_labels/gold_v2/labels_*.json, review*_key.csv` | the coders' exports per round and the pages' keys | record_id, c1, c2, c4, note |
| `human_labels/exclusion_audit/key.csv` | the audit set: 56 automatic exclusions and 10 unmarked papers the judge keeps (labels pending) | record_id, group, score |
| `human_labels/exclusion_audit/audit.html` | the blind audit page (criteria, abstract, PDF link) |  |
