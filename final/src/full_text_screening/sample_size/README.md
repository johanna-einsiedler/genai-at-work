# Full-text screening, pass 1: the sample-size gate

Two runs of one prompt per paper (`prompt.md`, `n_first.py`) list every study with an AI-versus-no-AI comparison and its analysed people; a paper is excluded when both runs find no study of more than 200 people, passed when both find one, and routed to a reader otherwise. The input is every record the abstract stage kept (`input_kept_records.csv`); the reader's blind pages (`human_labels/*.html`, sentences with numbers only) and labels validate the gate: the pilot, the second set (automatic exclusions with unmarked passes) and the third set (the routed papers under the stricter rules A-D).

| file | what it is | key fields |
|---|---|---|
| `prompt.md` | the gate's system instruction and answer schema, with its hash |  |
| `input_kept_records.csv` | the records the abstract stage kept, with the PDF and text status | record_id, abstract_verdict, pdf_file, has_text, marked_missing |
| `results/n_first.csv` | one row per paper and run | record_id, run, n_studies, n_max, over, certainty, units, basis, quote, page |
| `results/n_first_routing.csv` | one row per paper: the two runs' answers, the routing reasons, the verdict | record_id, over_r1, over_r2, disagree, uncertain, not_individual, unknown, route, verdict |
| `results/n_unit.csv` | the unit pass: what the earlier judge's number counted | record_id, unit, is_people, people_n |
| `human_labels/n_sample_key.csv + labels_pilot.json` | the pilot (30 papers): the key and the reader's labels | record_id, over_200, sizes, unit, certainty, from_snippets |
| `human_labels/n_sample_excluded_key.csv + labels_set2.json` | the second set (60 automatic exclusions, passes mixed in) | record_id, gate, band |
| `human_labels/n_sample_routed_key.csv` | the third set: the routed papers under rules A-D (labels pending) | record_id, group, rule, kept_pass2 |
| `human_labels/*.html` | the blind labelling pages |  |
