# Full-text screening, pass 1: the sample-size gate

Two runs of one prompt per paper (`prompt.md`, `n_first.py`) list every study with an AI-versus-no-AI comparison and its analysed people. The decision rule (`n_first.routing_v2`, results/n_first_routing_v2.csv): a paper both runs put over 200 people passes, one both runs put at 200 or under (or whose statistics both find reported per recipient or document only) is excluded, and the rest (no count, runs disagreeing, mixed units) go to a reader. The first version of the rule (results/n_first_routing.csv) also routed papers a run was unsure about or that counted teams; its automatic decisions are unchanged. The input is every record the abstract stage kept (`input_kept_records.csv`); the reader's blind pages (`human_labels/*.html`, sentences with numbers only) and labels validate the gate: the pilot, the second set (a random 60 of the first rule's automatic exclusions, with unmarked passes) and the third set (a random 30 of the exclusions the second rule adds, rule-D passes mixed in, and the routed papers whose size the reader settles).

| file | what it is | key fields |
|---|---|---|
| `prompt.md` | the gate's system instruction and answer schema, with its hash |  |
| `input_kept_records.csv` | the records the abstract stage kept, with the PDF and text status | record_id, abstract_verdict, pdf_file, has_text, marked_missing |
| `results/n_first.csv` | one row per paper and run | record_id, run, n_studies, n_max, over, certainty, units, basis, quote, page |
| `results/n_first_routing.csv` | one row per paper under the first rule: the two runs' answers, the routing reasons, the verdict | record_id, over_r1, over_r2, disagree, uncertain, not_individual, unknown, route, verdict |
| `results/n_first_routing_v2.csv` | one row per paper under the second rule: group (certain_pass / certain_exclude / A-E), verdict_v2 (pass / exclude / route), the route reason | record_id, group, verdict_v2, route_reason |
| `results/n_unit.csv` | the unit pass: what the earlier judge's number counted | record_id, unit, is_people, people_n |
| `human_labels/n_sample_key.csv + labels_pilot.json` | the pilot (30 papers): the key and the reader's labels | record_id, over_200, sizes, unit, certainty, from_snippets |
| `human_labels/n_sample_excluded_key.csv + labels_set2.json` | the second set (60 automatic exclusions, passes mixed in) | record_id, gate, band |
| `human_labels/n_sample_set3_key.csv + set3_decisions.csv` | the third set: the audit of rules A-C (30), rule-D passes (15), the routed papers to settle; the decisions once read | record_id, stratum, group, verdict_v2 |
| `human_labels/*.html` | the blind labelling pages |  |
