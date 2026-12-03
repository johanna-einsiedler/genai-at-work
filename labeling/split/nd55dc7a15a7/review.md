# Split extraction, a trial — How AI Helps the Best and Hurts the Rest (nd55dc7a15a7)

Four passes run 2026-12-03 05:32 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 38,766 input and 25,755 output tokens, about $0.39. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Small business management | Managing a small business in Kenya, with access to an adviser over a six-month period. | small business owners in Kenya | p. 2 ✓ “We recruited 640 small business owners in Kenya from a range of sectors — including food and beverage, agriculture, and car-wash services — and ran a randomized controlled trial” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Control (online business training guide) | the control group received an online business training guide instead of AI access. | small business owners in Kenya | 320 | p. 2 ✓ “We recruited 640 small business owners in Kenya... half of the participants were given access to a GPT-4-powered AI business adviser” | p. 2 ✓ “the control group received an online business training guide instead of AI access.” |
| T1 | T1 |  |  | AI adviser via WhatsApp | half of the participants were given access to a GPT-4-powered AI business adviser delivered via WhatsApp | small business owners in Kenya | 320 | p. 2 ✓ “We recruited 640 small business owners in Kenya... half of the participants were given access to a GPT-4-powered AI business adviser” | p. 2 ✓ “half of the participants were given access to a GPT-4-powered AI business adviser delivered via WhatsApp, the dominant messaging platform in Kenya.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | revenues | percent | up | performance |  | other | worker | tracked sales and profits over time | p. 2 ✓ “Having access to generative AI boosted revenues and profits by 15% among business owners who had already been doing well” |
| O2 | profits | percent | up | performance |  | other | worker | tracked sales and profits over time | p. 2 ✓ “We tracked sales and profits over time, comparing entrepreneurs who got the AI assistant against the control group, who did not.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on revenues. | p. 2 ✓ “On average, the difference between the control group’s and the experimental group’s business performance was close to zero and not statistically significant.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on profits. | p. 2 ✓ “On average, the difference between the control group’s and the experimental group’s business performance was close to zero and not statistically significant.” |
| E3 | T1 | T1 vs C | O1 | top 50% of performance before the experiment |  | ai_vs_no_ai |  |  | In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on revenues, for top 50% of performance before the experiment. | p. 2 ✓ “Having access to generative AI boosted revenues and profits by 15% among business owners who had already been doing well” |
| E4 | T1 | T1 vs C | O2 | top 50% of performance before the experiment |  | ai_vs_no_ai |  |  | In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on profits, for top 50% of performance before the experiment. | p. 2 ✓ “Having access to generative AI boosted revenues and profits by 15% among business owners who had already been doing well” |
| E5 | T1 | T1 vs C | O1 | bottom 50% |  | ai_vs_no_ai |  |  | In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on revenues, for bottom 50%. | p. 2 ✓ “but among those in the bottom 50%, AI use led to a nearly 10% decline in revenues and profits.” |
| E6 | T1 | T1 vs C | O2 | bottom 50% |  | ai_vs_no_ai |  |  | In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on profits, for bottom 50%. | p. 2 ✓ “but among those in the bottom 50%, AI use led to a nearly 10% decline in revenues and profits.” |

## b. The exhibits as printed

### Numbers stated in the text

- p. 2 ✓ “We recruited 640 small business owners in Kenya from a range of sectors — including food and beverage, agriculture, and car-wash services — and ran a randomized controlled trial from May to November 2023.” — sample size and study timeframe
- p. 2 ✓ “Since most of the country’s population communicates via mobile phone, half of the participants were given access to a GPT-4-powered AI business adviser delivered via WhatsApp, the dominant messaging platform in Kenya.” — proportion of participants assigned to the treatment arm
- p. 2 ✓ “Eighty percent had never used ChatGPT or any other generative AI tool.” — baseline generative AI usage in the sample
- p. 2 ✓ “On average, the difference between the control group’s and the experimental group’s business performance was close to zero and not statistically significant.” — average treatment effect on business performance
- p. 2 ✓ “But the average for the experimental group masked a striking split: Having access to generative AI boosted revenues and profits by 15% among business owners who had already been doing well (that is, they were in the top 50% of performance before the experiment), but among those in the bottom 50%, AI use led to a nearly 10% decline in revenues and profits.” — heterogeneous treatment effects on revenues and profits by baseline performance

## c. The estimates mapped to the estimands

### E1 — In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on revenues.

*No estimate mapped.*

### E2 — In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on profits.

*No estimate mapped.*

### E3 — In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on revenues, for top 50% of performance before the experiment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Difference in revenues for the top 50% of baseline performers |  |  |  |  |  |  |  | 15% | 15 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “Having access to generative AI boosted revenues and profits by 15% among business owners who had already been doing well (that is, they were in the top 50% of performance before the experiment)” |  |

*Why est_E3_1 is the main estimate:* This is the only estimate provided in the text for this subgroup's revenues.

### E4 — In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on profits, for top 50% of performance before the experiment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | text | Difference in profits for the top 50% of baseline performers |  |  |  |  |  |  |  | 15% | 15 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “Having access to generative AI boosted revenues and profits by 15% among business owners who had already been doing well (that is, they were in the top 50% of performance before the experiment)” |  |

*Why est_E4_1 is the main estimate:* This is the only estimate provided in the text for this subgroup's profits.

### E5 — In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on revenues, for bottom 50%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | text | Difference in revenues for the bottom 50% of baseline performers |  |  |  |  |  |  |  | nearly 10% decline | -10 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “but among those in the bottom 50%, AI use led to a nearly 10% decline in revenues and profits.” |  |

*Why est_E5_1 is the main estimate:* This is the only estimate provided in the text for this subgroup's revenues.

### E6 — In Small business management, AI adviser via WhatsApp versus Control (online business training guide) on profits, for bottom 50%.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Difference in profits for the bottom 50% of baseline performers |  |  |  |  |  |  |  | nearly 10% decline | -10 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “but among those in the bottom 50%, AI use led to a nearly 10% decline in revenues and profits.” |  |

*Why est_E6_1 is the main estimate:* This is the only estimate provided in the text for this subgroup's profits.

### Estimands without a number

- E1: The text states the difference in business performance between the groups was 'close to zero' but provides no specific numerical estimate.
- E2: The text states the difference in business performance between the groups was 'close to zero' but provides no specific numerical estimate.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 2 ✓) |
| period_start_month | 5 |
| period_end_year | 2023 (p. 2 ✓) |
| period_end_month | 11 |
| sample_size | 640 (p. 2 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "inequality" (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "This appears to be a practitioner summary (MIT Sloan Management Review) of an underlying field experiment." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Managing a small business in Kenya" |
| task_label | null (p. 2 ✓) |
| soc_major_group | "11" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "physical" (p. 2 ✓) |
| task_notes | "The task is general business management in the field over a 6-month period, rather than a single standardized laboratory task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (online business training guide)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 2 ✓) |
| sample_population | "small business owners in Kenya" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Kenya"] (p. 2 ✓) |
| n_arm | 320 (p. 2 ✓) |
| arm_description | "the control group received an online business training guide instead of AI access." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI adviser via WhatsApp" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "small business owners in Kenya" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["Kenya"] (p. 2 ✓) |
| n_arm | 320 (p. 2 ✓) |
| arm_description | "half of the participants were given access to a GPT-4-powered AI business adviser delivered via WhatsApp" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-4" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 8 result row(s) (4 reference-arm rows, 8 marked main). Quotes found: 56/56.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | revenues | top 50% of performance before the experiment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | revenues | top 50% of performance before the experiment |  | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | C |  | profits | top 50% of performance before the experiment |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | profits | top 50% of performance before the experiment |  | main | ✓ |  |  |  | 15% |  |  | text |
| T1 | C |  | revenues | bottom 50% |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | revenues | bottom 50% |  | main | ✓ |  |  |  | nearly 10% decline |  |  | text |
| T1 | C |  | profits | bottom 50% |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | profits | bottom 50% |  | main | ✓ |  |  |  | nearly 10% decline |  |  | text |

### Checks: 2 failing, 0 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 320 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 320 does not appear in its quote

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 2 of 2
- estimands: 6 in both runs, 0 only here, 0 only in r2
- estimates: 4 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
