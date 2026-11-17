# Full-text screening, pass 1: the sample-size gate

Two runs of one prompt per paper (`prompt.md`, `n_first.py`) list every study with an AI-versus-no-AI comparison and its analysed people, counted at the work unit. The decision rule (`n_first.routing_v2`, results/n_first_routing_v2.csv): a paper both runs put over 200 people passes (group D when a run was unsure or the sample is teams or firms), one both runs put at 200 or under, or whose statistics both find reported per recipient or document only, is excluded (certain_exclude under the strict form; A-C under the extension), and the rest (E: no count, runs disagreeing, mixed units) go to the coder. The first form of the rule (results/n_first_routing_v1.csv) routed more and excluded the same 304. The texts come from `../retrieval/`. Three blind reading sets (`n_sample.py`; pages that show the sentences carrying a number, nothing of the model) validate the gate: set 1, a pilot of 30 scored papers; set 2, a random 60 of the strict exclusions with passes mixed in (0 of 58 settled were over 200); set 3, a random 30 of the extension's exclusions with 15 group-D passes mixed in (0 of 30 over 200, 17 unclear and excluded; all 15 passes over 200) and the 38 routed papers that pass the other criteria, which the coder decided (5 kept, 21 under, 12 unclear and excluded). The first-pass judge's sample-size follow-ups (n_unit, n_check, apply_n_rule) were superseded by the gate and are not copied here.

| file | what it is | key fields |
|---|---|---|
| `prompt.md` | the gate's system instruction and answer schema, with its hash |  |
| `n_first.py` | the two runs, the quote check and the decision rule |  |
| `n_sample.py` | the reading sets, their pages and scoring |  |
| `results/n_first.csv` | one row per paper and run | record_id, run, n_studies, n_max, over, certainty, units, basis, quote, page |
| `results/n_first_routing_v2.csv` | one row per paper under the rule: group (certain_pass / certain_exclude / A-E), verdict_v2 (pass / exclude / route), the route reason | record_id, group, verdict_v2, route_reason |
| `results/n_first_routing_v1.csv` | the rule's first form, for the record | record_id, over_r1, over_r2, disagree, uncertain, not_individual, unknown, route, verdict |
| `human_labels/set1_pilot_*` | set 1, the pilot (30 papers): key, the coder's labels, the page | record_id, over_200, sizes, unit, certainty, from_snippets |
| `human_labels/set2_excluded_*` | set 2 (60 strict exclusions, passes mixed in): key, labels, page | record_id, gate, band |
| `human_labels/set3_*` | set 3 (30 extension exclusions, 15 passes, 38 routed): key, labels, decisions (pass / exclude / exclude (unclear)), page | record_id, stratum, group, decision |
