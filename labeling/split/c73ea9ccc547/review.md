# Split extraction, a trial — News (c73ea9ccc547)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 33,497 input and 31,462 output tokens, about $0.44. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative tasks | Creative tasks, including brainstorming and writing persuasively. | Consultants at Boston Consulting Group | p. 1 ✓ “The findings showed that consultants assisted by ChatGPT for creative tasks, including brainstorming and writing persuasively, produced work that independent human evaluators rated about 40% better on average” |
| T2 | Analytical tasks | Tasks requiring evidence-based reasoning such as interpreting data from spreadsheets. | Consultants at Boston Consulting Group | p. 1 ✓ “However, when tasks required evidence-based reasoning such as interpreting data from spreadsheets, AI was more of a hindrance than a help.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | No AI access | No AI access | Consultants at Boston Consulting Group |  |  | p. 1 ✓ “A total of 758 consultants were randomly assigned to carry out typical work-related tasks with either no AI access, GPT-4 AI access (i.e. ChatGPT), or GPT-4 AI access after 30 minutes of training.” |
| T1 | T1, T2 |  |  | GPT-4 AI access | GPT-4 AI access (i.e. ChatGPT) | Consultants at Boston Consulting Group |  |  | p. 1 ✓ “A total of 758 consultants were randomly assigned to carry out typical work-related tasks with either no AI access, GPT-4 AI access (i.e. ChatGPT), or GPT-4 AI access after 30 minutes of training.” |
| T2 | T1, T2 |  |  | GPT-4 AI access after training | GPT-4 AI access after 30 minutes of training | Consultants at Boston Consulting Group |  |  | p. 1 ✓ “A total of 758 consultants were randomly assigned to carry out typical work-related tasks with either no AI access, GPT-4 AI access (i.e. ChatGPT), or GPT-4 AI access after 30 minutes of training.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Work quality | % better | up | performance | rating | productivity_quality | output | rated by independent human evaluators | p. 1 ✓ “produced work that independent human evaluators rated about 40% better on average” |
| O2 | Time taken | % faster | down | performance | duration | productivity_time | worker | time taken to complete task | p. 1 ✓ “produced work that independent human evaluators rated about 40% better on average – and that they did so over 20% faster.” |
| O3 | Correctness | % of the time | up | performance | pass_rate | productivity_quality | output | percentage of time correct | p. 1 ✓ “Consultants not using ChatGPT were correct about 84.5% of the time, compared to 70% of those using the bot” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Creative tasks, GPT-4 AI access versus No AI access on Work quality. | p. 1 ✓ “The findings showed that consultants assisted by ChatGPT for creative tasks, including brainstorming and writing persuasively, produced work that independent human evaluators rated about 40% better on average” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Creative tasks, GPT-4 AI access versus No AI access on Time taken. | p. 1 ✓ “produced work that independent human evaluators rated about 40% better on average – and that they did so over 20% faster.” |
| E3 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Analytical tasks, GPT-4 AI access versus No AI access on Correctness. | p. 1 ✓ “Consultants not using ChatGPT were correct about 84.5% of the time, compared to 70% of those using the bot” |
| E4 | T2 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Analytical tasks, GPT-4 AI access after training versus No AI access on Correctness. | p. 1 ✓ “Consultants not using ChatGPT were correct about 84.5% of the time, compared to 70% of those using the bot, and 60% of those using the bot after training.” |

## b. The exhibits as printed

### Numbers stated in the text

- p. 1 ✓ “A total of 758 consultants were randomly assigned to carry out typical work-related tasks with either no AI access, GPT-4 AI access (i.e. ChatGPT), or GPT-4 AI access after 30 minutes of training.” — Sample size and study arms
- p. 1 ✓ “The findings showed that consultants assisted by ChatGPT for creative tasks, including brainstorming and writing persuasively, produced work that independent human evaluators rated about 40% better on average – and that they did so over 20% faster.” — Effect of AI on creative task quality and speed
- p. 1 ✓ “Consultants not using ChatGPT were correct about 84.5% of the time, compared to 70% of those using the bot, and 60% of those using the bot after training.” — Accuracy rates by AI usage group
- p. 2 ✓ “The first release estimates that, in the year to September 2023, the cost of living for the average UK family rose by 8.2%, which is higher than the 6.7% recorded by the CPI.” — Increase in UK cost of living compared to CPI
- p. 2 ✓ “Top of the list in the first data drop was thriller The Night Agent, which viewers spent 812 million hours watching.” — Hours spent watching top show
- p. 2 ✓ “Among the most interesting findings of the first 6-monthly report is that non-English stories received 30% of all viewing.” — Proportion of viewing for non-English stories
- p. 2 ✓ “The number of bachelor’s degrees in statistics also grew but there was a 15% drop in the number of master’s degrees in statistics (tinyurl.com/yp4wb3u2).” — Drop in master's degrees in statistics

## c. The estimates mapped to the estimands

### E1 — In Creative tasks, GPT-4 AI access versus No AI access on Work quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Percentage change reported in text |  |  |  |  |  |  |  | 40% | 40 | percent_change | percent |  |  |  |  |  |  | p. 1 ✓ “The findings showed that consultants assisted by ChatGPT for creative tasks, including brainstorming and writing persuasively, produced work that independent human evaluators rated about 40% better on average – and that they did so over 20% faster.” |  |

*Why E1_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E2 — In Creative tasks, GPT-4 AI access versus No AI access on Time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Percentage change reported in text |  |  |  |  |  |  |  | 20% | 20 | percent_change | percent |  |  |  |  |  |  | p. 1 ✓ “The findings showed that consultants assisted by ChatGPT for creative tasks, including brainstorming and writing persuasively, produced work that independent human evaluators rated about 40% better on average – and that they did so over 20% faster.” |  |

*Why E2_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E3 — In Analytical tasks, GPT-4 AI access versus No AI access on Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Raw per-arm means |  | 84.5 |  |  | 70 |  |  |  |  |  |  |  |  |  |  |  |  | p. 1 ✓ “Consultants not using ChatGPT were correct about 84.5% of the time, compared to 70% of those using the bot, and 60% of those using the bot after training.” |  |

*Why E3_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E4 — In Analytical tasks, GPT-4 AI access after training versus No AI access on Correctness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Raw per-arm means |  | 84.5 |  |  | 60 |  |  |  |  |  |  |  |  |  |  |  |  | p. 1 ✓ “Consultants not using ChatGPT were correct about 84.5% of the time, compared to 70% of those using the bot, and 60% of those using the bot after training.” |  |

*Why E4_1 is the main estimate:* The only estimate reported in the text for this estimand.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 758 (p. 1 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "This document is a short news summary from the Significance magazine reporting on a BCG working paper. The original paper's specific data collection dates and other fine details are not provided." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "creative tasks, including brainstorming and writing persuasively" |
| task_label | "thinking_creatively" (p. 1 ✓) |
| soc_major_group | "13" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Task summarizes the creative component described in the article." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "consultants at Boston Consulting Group" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] |
| n_arm | null (p. 1 ✓) |
| arm_description | "No AI access" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-4 AI access" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "consultants at Boston Consulting Group" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] |
| n_arm | null (p. 1 ✓) |
| arm_description | "GPT-4 AI access (i.e. ChatGPT)" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 (ChatGPT)" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GPT-4 AI access after training" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "consultants at Boston Consulting Group" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] |
| n_arm | null (p. 1 ✓) |
| arm_description | "GPT-4 AI access after 30 minutes of training" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 (ChatGPT)" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "evidence-based reasoning such as interpreting data from spreadsheets" |
| task_label | "data_analysis" (p. 1 ✓) |
| soc_major_group | "13" (p. 1 ✓) |
| task_structure | "closed" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Task summarizes the analytical components discussed in the article." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No AI access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "consultants at Boston Consulting Group" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] |
| n_arm | null (p. 1 ✓) |
| arm_description | "No AI access" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-4 AI access" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "consultants at Boston Consulting Group" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] |
| n_arm | null (p. 1 ✓) |
| arm_description | "GPT-4 AI access (i.e. ChatGPT)" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 (ChatGPT)" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GPT-4 AI access after training" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "consultants at Boston Consulting Group" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] |
| n_arm | null (p. 1 ✓) |
| arm_description | "GPT-4 AI access after 30 minutes of training" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 (ChatGPT)" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 7 result row(s) (3 reference-arm rows, 7 marked main). Quotes found: 95/96.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Work quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Work quality | full sample |  | main | ✓ |  |  |  | 40% |  |  | text |
| T1 | C |  | Time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time taken | full sample |  | main | ✓ |  |  |  | 20% |  |  | text |
| T2 | C |  | Correctness | full sample |  | reference | ✓ |  | 84.5 |  |  |  |  | text |
| T2 | T1 | C | Correctness | full sample |  | main | ✓ |  | 70 |  |  |  |  | text |
| T2 | T2 | C | Correctness | full sample |  | main | ✓ |  | 60 |  |  |  |  | text |

### Checks: 1 failing, 2 warnings

- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 1): "typical work-related tasks at Boston Consulting Group"
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 3 of 3; outcomes 3 of 3
- estimands: 4 in both runs, 0 only here, 0 only in r2
- estimates: 4 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 7/8, arms 44/48
- design cells over 0 runs and the primary: 69 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[1].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also data_analysis (1)
