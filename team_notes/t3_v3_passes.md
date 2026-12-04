# T3 `v3` extraction in three passes: draft schemas

**Status:** run on 4 December 2026 on all 804 included papers (`labeling/t3/v3/README.md` has the result). One thing differs from this draft: the three passes were run independently and the results linked to the estimands in code afterwards, so that one batch submission was the whole run (Section 1 recommended estimands before results). The rest of this file is the draft as written. It takes the fields of
`team_notes/t3_v3_extraction_spec.md` (María, 3 December) and sorts them into the three passes Johanna proposed, so that
every field of the spec has one place: a pass, or a rule in code.

## 1. The three passes

| Pass | Question | Unit | Reads |
|---|---|---|---|
| **A. Labels** | What kind of study is this? | one object per paper | the whole paper |
| **C. Estimands** | What does it estimate: which outcome, under which shock and intensity, for which group? | one object per estimand | abstract, introduction, data and empirical-strategy sections |
| **B. Results** | Which numbers does it report for each estimand, in which specification? | one object per reported number | tables and their notes, then the text |

A fourth, small call writes `methods_summary` from the coded fields alone, so that it cannot add anything the record does
not hold. Everything that can be computed from other fields is computed in code (Section 6).

**Order: A, then C, then B.** The proposal was to extract the numbers (B) and match them to the outcomes (C) afterwards.
I would turn the two around, as the experimental track does (estimands first, estimates carry the estimand's id): pass B
then gets the list of estimands from pass C and files every number under one of them, so no matching step is needed and
a number that fits no estimand is visible at once. Matching after the fact means comparing free-text descriptions of two
calls, which is where the first track lost the most time. The cost is that B depends on C; the two can still be checked
against each other (Section 7).

## 2. Are the relevant numbers in tables?

Mostly the uncertainty is. In the `v2` records of the 468 `fits = yes` papers (1,778 main findings):

| | Findings | Share |
|---|---:|---:|
| Main findings with a number | 1,551 of 1,778 | 87% |
| of these, the number stands in the quoted sentence | 1,187 | 76% |
| Main findings with a standard error, interval or p-value | 984 of 1,778 | 55% |
| of those with a number in it, the number stands in the quoted sentence | 345 of 954 | 36% |

So the point estimate is restated in running text three times in four, but its standard error or interval only one time
in three, and the comparison group's estimate (the senior side of an entry-level result) is usually printed in a table
only: the first pass found 33 entry-level findings and 6 senior ones. Pass B therefore reads the tables first and records
the cell; the sentence in the text is kept beside it as the authors' own statement of the result.

## 3. Pass A: labels (one object per paper)

The shared fields keep their `v2` codes, which are the first track's, so the two tracks stay comparable.

| Field | Type | Note |
|---|---|---|
| `scale` | micro, meso, macro | as `v2` |
| `research_design` | code | as `v2` |
| `identification_strategy` | code | as `v2` |
| `unit_of_analysis` | code, `other` with the paper's term | as `v2` |
| `data_source` | codes, several | as `v2` (the general types) |
| `primary_data_source` | one code | the source of the main labour-market outcomes; coding rules of the spec, Section 6, with `official_survey_or_census` |
| `data_names` | list of texts | as the paper names them; harmonised in code |
| `sample_representativeness` | code | as `v2` |
| `countries` | list of texts | as written; harmonised in code |
| `period_start`, `period_end` | YYYY-MM or YYYY | of the data |
| `sample_size`, `n_observations` | integers, or empty | |
| `document_type` | code | as `v2` |
| `is_primary_empirical` | true, false | |
| `ai_scope`, `ai_measure` | codes | as `v2` (with `ai_skill_demand`) |
| `ai_role` | one code | the gate of the spec; decided as an ordered test, first match wins (Section 8, question 3) |
| `sector_focus` | one code, `other_specific` with the paper's term | spec, Section 6 |
| `focus_topic` | code | as `v2` |
| `fits`, `fit_note` | yes, partly, no; one sentence | as `v2` |
| `quotes` | `ai_role`, `data`, `design`: each a quote with its page | one quote per decision that can exclude the paper |

## 4. Pass C: estimands (one object per estimand)

An estimand is one outcome, under one exposure, for one group. A paper with employment and wages, for young and for all
workers, has four.

| Field | Type | Note |
|---|---|---|
| `estimand_id` | E1, E2, … | |
| `outcome_concept` | code | the `v2` `finding_type` codes (employment_hiring, labor_demand, wages_earnings, task_shift, skill_split, adoption_usage, productivity_time, productivity_quality, secondary_outcome), `other` with the paper's term |
| `outcome_variable` | text | as the paper defines it: "new hires per firm and month" |
| `outcome_transform` | level, log, share, rate, count, index, other | needed to read a coefficient |
| `outcome_polarity` | higher_is_more_work_or_pay, higher_is_slack_or_loss, reallocation_or_neutral | spec, Section 7B |
| `job_scope` | overall_market, ai_specific_jobs_or_skills, exposed_or_specific_roles, complementary_or_augmented_roles | spec, 7B |
| `shock_event` | code, `other` with the paper's term, `none` | spec, Section 4; `other` is new (DeepSeek, ERNIE, a firm's ban) |
| `shock_date` | YYYY-MM, or empty | as used in the paper |
| `treatment_timing` | single_event, staggered, continuous_panel, cross_sectional | spec, 4 |
| `treatment_intensity_type` | code, `other` with the paper's term | spec, 4 |
| `treatment_intensity_detail` | text | the named index or construction |
| `contrast` | text | what one unit of the exposure is: "top against bottom quartile of exposure", "per standard deviation of the index", "treated against control" |
| `instrument` | text, or empty | spec, 4 |
| `channel` | automation_substitution, augmentation_complementarity, general_undifferentiated | spec, 7B (`finding_channel`) |
| `group_kind` | all, career_stage, occupation, sector, firm_size, gender, education, region, other | which split defines the group |
| `group` | text | as the paper names it: "workers aged 22 to 25" |
| `career_stage` | all_workers, entry_level_junior, mid_career, senior_experienced, junior_vs_senior_gap, other | spec, 7A |
| `seniority_definition_type` | code, or `not_applicable` | spec, 7A |
| `seniority_cutoff` | text, or empty | as printed |
| `effect_scope` | relative_comparison, aggregate_level, descriptive_share_or_level | spec, 7B |
| `is_main` | true, false | stated in the abstract or the introduction as a result of the paper |
| `quote` | quote with its page | where the paper defines the outcome, the exposure and the group; takes the place of `identification_quote` and `seniority_quote` |

Rule for the group: when a paper reports an entry-level or junior estimand, the senior or comparison group from the same
analysis is an estimand of its own, also when its number is printed in a table only (the spec's pairing rule).

## 5. Pass B: results

Pass B gets the estimands of pass C and returns three things.

**Specifications** (one object per column or model the main results come from):

| Field | Type | Note |
|---|---|---|
| `spec_id` | S1, S2, … | |
| `where` | text | "Table 3, column 2" |
| `is_preferred` | true, false | the specification behind the paper's headline results |
| `controls_confounders` | codes, several, `other` with the paper's term | spec, Section 5 |
| `fixed_effects` | codes, several, `other` with the paper's term | spec, 5; `other` is new |
| `clustered_at` | text, or empty | |
| `n_obs` | integer, or empty | |
| `quote` | quote with its page | from the specification or the table's notes (`controls_quote`) |

**Results** (one object per reported number):

| Field | Type | Note |
|---|---|---|
| `result_id` | R1, R2, … | |
| `estimand_id` | an id of pass C, or `none` | `none` is listed for review, it is not dropped |
| `spec_id` | an id above, or empty | empty for a descriptive number |
| `source` | `kind` (table, figure, text), `label` ("Table 3"), `row`, `column`, `page` | where the number is printed |
| `cell_as_printed` | text | exactly as printed, with stars and brackets: "-0.132***" |
| `value` | number | the same number, parsed |
| `kind` | coefficient, percent_change, percentage_point_change, level, share, elasticity, ratio, other | what the number is |
| `unit` | percent, percentage_points, log_points, standard_deviations, level, share, other | as `v2` |
| `se`, `ci_low`, `ci_high`, `ci_level`, `p_value`, `t_or_z` | numbers, or empty | as printed |
| `stars` | text, or empty | "***"; never written into `p_value` |
| `horizon` | text, or empty | "12 months after the release" |
| `direction_as_stated` | increase, decrease, no_clear_change, mixed, not_stated | how the authors describe the result in words |
| `text_statement` | quote with its page, or empty | the sentence in which the authors state this result |
| `is_main` | true, false | |

A result read from a figure with no printed number has `source.kind = figure`, an empty `value`, and its
`direction_as_stated`.

**Once per paper:**

| Field | Type | Note |
|---|---|---|
| `star_legend` | text, or empty | as printed: "* p<0.10, ** p<0.05, *** p<0.01"; one star is 10% in most economics papers and 5% elsewhere |
| `pre_trends_tested` | code | spec, Section 5, with `quote` |
| `robustness_checks` | codes, several, `other` with the paper's term | spec, 5 |
| `robustness_result` | holds, weakens, fails_or_reverses, mixed, not_applicable | spec, 5, with `quote` |
| `remote_work_is_tested_mechanism` | true, false | the one part of `controls_remote_work` that the lists above do not give |

Robustness tables are summarised, not transcribed: pass B records the numbers of the main estimands and of their
comparison groups, at most about twenty per paper.

## 6. Computed in code, not asked of the model

| Field of the spec | Computed from |
|---|---|
| `economic_direction` | the sign of `value` (or `direction_as_stated`) and `outcome_polarity`; a disagreement between the sign and the stated direction is listed for review |
| `stat_sig` | `p_value`, or `stars` read with the paper's `star_legend`, or the interval |
| `confounders_addressed` | `controls_confounders` of the preferred specification and the confounder-type `robustness_checks` |
| `controls_remote_work` | the same two lists, and `remote_work_is_tested_mechanism` |
| `main_spec_varies` | more than one preferred specification among the main results |
| `exposure_channel` (paper) | the `channel` of its estimands (`both_tested_separately` when two occur) |
| `paired_finding_id` | two results of one specification and outcome whose estimands differ in `career_stage` |
| `post_shock_months` | `period_end` and `shock_date` |
| `shock_event`, `treatment_timing`, `treatment_intensity_type` (paper) | those of the main estimand |
| `countries_harmonised` | `countries`, through the country table the dashboard uses (`dashboard/js/calc/countries.js`); a region is kept as a region, not counted as a country |
| `data_providers_harmonised` | `data_names`, through a dictionary of provider names |
| `n_obs_finding` | `n_obs` of the result's specification |
| `authors`, `publication_year`, `url` | the screening pool (`scripts/dashboard/t3_paper_meta.py`) |
| `methods_summary` | a last call that sees the coded fields only |

## 7. Coverage of the spec

Every field of Sections 4 to 7 of the spec, and where it is now.

| Spec field | Here |
|---|---|
| `shock_event`, `shock_date`, `treatment_timing`, `treatment_intensity_type`, `treatment_intensity_detail`, `instrument` | pass C, per estimand |
| `post_shock_months` | code |
| `identification_quote` | pass C, `quote` |
| `controls_confounders`, `fixed_effects`, `controls_quote` | pass B, per specification |
| `controls_remote_work`, `main_spec_varies`, `confounders_addressed` | code (with one true/false field in pass B) |
| `pre_trends_tested`, `robustness_checks`, `robustness_result`, `robustness_quote` | pass B, once per paper |
| `sector_focus`, `is_primary_empirical`, `ai_role`, `primary_data_source` | pass A |
| `exposure_channel` | code, from pass C's `channel` |
| `countries_harmonised`, `data_providers_harmonised` | code, from pass A's `countries` and `data_names` |
| `methods_summary` | the fourth call |
| `career_stage`, `seniority_definition_type`, `seniority_cutoff`, `seniority_quote` | pass C |
| `paired_finding_id` and the pairing rule | the rule in pass C, the link in code |
| `outcome_polarity`, `job_scope`, `effect_scope`, `finding_channel` | pass C |
| `economic_direction`, `stat_sig` | code |
| `se`, `ci_low`, `ci_high`, `p_value` | pass B |
| `n_obs_finding` | code, from pass B's specification |
| the `v2` fields (`estimate`, `estimate_unit`, `uncertainty`, `direction`, `horizon`, `quote`) | pass B: `value` with `cell_as_printed`, `unit`, the uncertainty fields, `direction_as_stated`, `horizon`, `text_statement` |

Not carried over as they stand: the values `needs_full_text` and `unclear`; `none_stated`, `none_reported` and
`not_stated_in_paper`, which become an empty list, an empty text or `not_reported`; `p_value` as "<0.05", which becomes
`stars`.

## 8. Open questions

1. **Order.** A, C, B as here, or the numbers first and the matching afterwards?
2. **Readings.** One reading per pass, or two with the differences listed, as on the first track? Two doubles the cost
   and gives an agreement figure per field before anything is shown.
3. **`ai_role` as an ordered test.** Proposed order: not AI in work; an employer's hiring tool; AI used by applicants;
   then, among studies of AI in work: a labour-market outcome (kept), only adoption or use, only productivity or quality.
4. **What is a main result.** Proposed: stated as a result in the abstract or the introduction. The comparison group of
   a main result is recorded but not main.
5. **The human check.** The spec asks for about 20 papers coded by a person before release. Who, and on which fields?
6. **The first batch.** The 112 papers of the page, or those and the 56 newly included (4 December), which have no
   `v2` record: with these passes a paper needs no `v2` record first.

## 9. Trial and cost

Trial: the ten papers of `labeling/t3/trial*/` and ten new ones (the prompts so far were tuned on the first ten), two
readings each, agreement reported per field. Cost, roughly: `v2` cost about 6 cents a paper for one reading in batch;
three passes and the summary each read the paper, so about 25 cents a paper per reading. That is about 55 dollars for
the 112 papers in two readings, and about 250 dollars for all 524 included papers that fit. These are estimates from the
`v2` run, not measurements.
