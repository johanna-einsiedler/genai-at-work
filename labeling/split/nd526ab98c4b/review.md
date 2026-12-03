# Split extraction, a trial — PromptHive: Demonstrating Collaborative, Human-Centered OER Creation with LLMs (nd526ab98c4b)

Four passes run 2026-12-03 01:02 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 38,980 input and 41,915 output tokens, about $0.58. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Usability and Cognitive Load Study | Subject matter experts authored hints using manual methods and then using PromptHive, assessing cognitive load, time, and usability. | 10 subject matter experts (SMEs) with prior experience curating hint content | p. 2 ✓ “a 1.5-hour prompt engineering session where participants first worked individually to create textbook-level prompts, then collaborated by upvoting and refining each other’s prompts” |
| T2 | Learning Gains Study | College students completed a college algebra sequence with an acquisition phase receiving either manually curated or PromptHive-generated hints. | 358 current college students via Prolific | p. 2 ✓ “Participants completed a college algebra sequence consisting of: (1) a three-question pre-test with no hints or correctness feedback, (2) a five-question acquisition phase” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Manual authoring | manually authoring hints for OATutor | subject matter experts | 10 | p. 2 ✓ “we recruited ten subject matter experts (SMEs) with prior experience curating hint content” | p. 2 ✓ “a 30-minute pre-interview session during which participants completed the NASA-TLX instrument to assess the workload of manually authoring hints for OATutor;” |
| T1 | T1 |  |  | PromptHive authoring | authoring hints using PromptHive | subject matter experts | 10 | p. 2 ✓ “we recruited ten subject matter experts (SMEs) with prior experience curating hint content” | p. 2 ✓ “a 30-minute post-interview session in which participants completed the NASA-TLX instrument again—this time to assess the workload of authoring hints using PromptHive” |
| C2 | T1 | yes | external_norm | Spreadsheet-based tools | spreadsheet-based hint authoring tools | participants in prior studies |  |  | p. 2 ✓ “In comparison, prior studies report significantly lower usability scores for spreadsheet-based (40/100)” |
| C3 | T1 | yes | external_norm | Graphical interface-based tools | graphical interface-based hint authoring tools | participants in prior studies |  |  | p. 2 ✓ “scores for spreadsheet-based (40/100) and graphical interface-based (62/100) hint authoring tools [12].” |
| C4 | T2 | yes | no_ai_concurrent | Manually curated hints | manually curated hints | college students |  |  | p. 2 ✓ “We recruited 358 current college students via Prolific, a popular crowdsourcing platform, to compare the learning gains associated with manually curated hints” |
| T2 | T2 |  |  | PromptHive-generated hints | PromptHive-generated hints | college students |  |  | p. 2 ✓ “a five-question acquisition phase in which they received either manually curated or PromptHive-generated hints, and (3) a three-question post-test” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Cognitive load | NASA-TLX score | down | subjective |  | secondary_outcome | worker | NASA-TLX instrument | p. 2 ✓ “participants completed the NASA-TLX instrument to assess the workload of manually authoring hints for OATutor” |
| O2 | Hint creation time | time | down | performance | duration | productivity_time | worker | time taken to create hints | p. 2 ✓ “Additionally, PromptHive reduced cognitive load by 50% and decreased hint creation time from months to hours.” |
| O3 | Usability score | score out of 100 | up | subjective |  | secondary_outcome | worker | System Usability Scale (SUS) | p. 2 ✓ “the System Usability Scale (SUS) [5] and the XAI Trust Scale adapted from Hoffman et al. [3].” |
| O4 | Learning gains | difference in score | up | performance | rating | productivity_quality | worker | difference between post-test and pre-test scores | p. 2 ✓ “Learning gain was calculated as the difference between post-test and pre-test scores.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  |  | In Usability and Cognitive Load Study, PromptHive authoring versus Manual authoring on Cognitive load. | p. 2 ✓ “Additionally, PromptHive reduced cognitive load by 50% and decreased hint creation time from months to hours.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  |  | In Usability and Cognitive Load Study, PromptHive authoring versus Manual authoring on Hint creation time. | p. 2 ✓ “Additionally, PromptHive reduced cognitive load by 50% and decreased hint creation time from months to hours.” |
| E3 | T1 | T1 vs C2 | O3 | full sample |  | vs_benchmark |  |  | In Usability and Cognitive Load Study, PromptHive authoring versus Spreadsheet-based tools on Usability score. | p. 2 ✓ “PromptHive received a usability score of 89 out of 100 from subject matter experts. In comparison, prior studies report significantly lower usability scores for spreadsheet-based” |
| E4 | T1 | T1 vs C3 | O3 | full sample |  | vs_benchmark |  |  | In Usability and Cognitive Load Study, PromptHive authoring versus Graphical interface-based tools on Usability score. | p. 2 ✓ “In comparison, prior studies report significantly lower usability scores for spreadsheet-based (40/100) and graphical interface-based (62/100) hint authoring tools [12].” |
| E5 | T2 | T2 vs C4 | O4 | full sample |  | ai_vs_no_ai |  |  | In Learning Gains Study, PromptHive-generated hints versus Manually curated hints on Learning gains. | p. 2 ✓ “Results showed that participants experienced statistically significant learning gains, with no statistically significant difference between the PromptHive-generated and human-authored hints.” |

## b. The exhibits as printed

### Figure 1 (p. 2) — PromptHive: a collaborative, AI-powered platform that enables educators and subject matter experts to design, iterate, and assess structured instructional content through guided prompt engineering.

The figure is a system diagram/interface screenshot and does not report numbers that estimate an effect or describe an arm.

### Numbers stated in the text

- p. 1 ✓ “Given that generative AI can accelerate content creation by 20x [7], it holds significant potential for scaling the development of high-quality OERs.” — acceleration factor of content creation using generative AI
- p. 1 ✓ “PromptHive (Figure 1 [9]) centers domain experts in the content creation process and enables collaboration with AI through a four-stage workflow:” — number of stages in the PromptHive workflow
- p. 2 ✓ “We conducted two studies to evaluate the impact of PromptHive on: (1) usability and cognitive load for subject matter experts, and (2) learning gains for learners.” — number of evaluation studies conducted
- p. 2 ✓ “In this study, we recruited ten subject matter experts (SMEs) with prior experience curating hint content through the OATutor system to participate in a three-stage user study.” — sample size of subject matter experts and number of stages in the user study
- p. 2 ✓ “(1) a 30-minute pre-interview session during which participants completed the NASA-TLX instrument to assess the workload of manually authoring hints for OATutor;” — duration of the pre-interview session
- p. 2 ✓ “(2) a 1.5-hour prompt engineering session where participants first worked individually to create textbook-level prompts, then collaborated by upvoting and refining each other’s prompts, ultimately generating a comprehensive set of prompts that covered an entire college algebra textbook; and” — duration of the prompt engineering session
- p. 2 ✓ “(3) a 30-minute post-interview session in which participants completed the NASA-TLX instrument again—this time to assess the workload of authoring hints using PromptHive—as well as the System Usability Scale (SUS) [5] and the XAI Trust Scale adapted from Hoffman et al. [3].” — duration of the post-interview session
- p. 2 ✓ “Results show that PromptHive received a usability score of 89 out of 100 from subject matter experts.” — usability score of PromptHive
- p. 2 ✓ “In comparison, prior studies report significantly lower usability scores for spreadsheet-based (40/100) and graphical interface-based (62/100) hint authoring tools [12].” — usability scores of baseline spreadsheet and graphical interface tools
- p. 2 ✓ “Additionally, PromptHive reduced cognitive load by 50% and decreased hint creation time from months to hours.” — percentage reduction in cognitive load achieved by PromptHive
- p. 2 ✓ “We recruited 358 current college students via Prolific, a popular crowdsourcing platform, to compare the learning gains associated with manually curated hints versus PromptHive-generated hints.” — sample size of college students recruited for the learning gains study
- p. 2 ✓ “Participants completed a college algebra sequence consisting of: (1) a three-question pre-test with no hints or correctness feedback, (2) a five-question acquisition phase in which they received either manually curated or PromptHive-generated hints, and (3) a three-question post-test using the same questions as the pre-test.” — number of questions in the pre-test, acquisition phase, and post-test

## c. The estimates mapped to the estimands

### E1 — In Usability and Cognitive Load Study, PromptHive authoring versus Manual authoring on Cognitive load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Pre-post comparison |  |  |  |  |  |  |  | 50% | -50 | percent_change | percent |  |  |  |  |  |  | p. 2 ✓ “Additionally, PromptHive reduced cognitive load by 50% and decreased hint creation time from months to hours.” |  |

*Why est_E1 is the main estimate:* The only estimate for this estimand reported in the text.

### E2 — In Usability and Cognitive Load Study, PromptHive authoring versus Manual authoring on Hint creation time.

*No estimate mapped.*

### E3 — In Usability and Cognitive Load Study, PromptHive authoring versus Spreadsheet-based tools on Usability score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Comparison of usability scores |  | 40 |  |  | 89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 2 ✓ “Results show that PromptHive received a usability score of 89 out of 100 from subject matter experts. In comparison, prior studies report significantly lower usability scores for spreadsheet-based (40/100) and graphical interface-based (62/100) hint authoring tools [12].” |  |

*Why est_E3 is the main estimate:* The only estimate for this comparison reported in the text.

### E4 — In Usability and Cognitive Load Study, PromptHive authoring versus Graphical interface-based tools on Usability score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | Comparison of usability scores |  | 62 |  |  | 89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 2 ✓ “Results show that PromptHive received a usability score of 89 out of 100 from subject matter experts. In comparison, prior studies report significantly lower usability scores for spreadsheet-based (40/100) and graphical interface-based (62/100) hint authoring tools [12].” |  |

*Why est_E4 is the main estimate:* The only estimate for this comparison reported in the text.

### E5 — In Learning Gains Study, PromptHive-generated hints versus Manually curated hints on Learning gains.

*No estimate mapped.*

### Estimands without a number

- E2: The text states that creation time decreased 'from months to hours' but provides no specific quantitative numbers for the effect.
- E5: The text states there is 'no statistically significant difference' in learning gains but prints no numbers for this outcome.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 358 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper conducts a usability study with 10 SMEs (within-subjects, task T1) and an online RCT with 358 students on learning gains (across-subjects, task T2)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "authoring hints for OATutor" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "25" (p. 2 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "SMEs assessed the workload of manual authoring vs using the PromptHive platform, as well as compared to external benchmark scores for other tool formats." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Manual authoring" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 2 ✓) |
| sample_population | "ten subject matter experts (SMEs) with prior experience curating hint content through the OATutor system" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 10 (p. 2 ✓) |
| arm_description | "manually authoring hints for OATutor" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "PromptHive authoring" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "ten subject matter experts (SMEs) with prior experience curating hint content through the OATutor system" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 10 (p. 2 ✓) |
| arm_description | "authoring hints using PromptHive" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s schema-based models or Llama" (p. 1 ✓) |
| ai_role | "human_review" (p. 1 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Spreadsheet-based tools" |
| is_baseline | true |
| control_type | "external_norm" (p. 2 ✓) |
| sample_population | "prior studies" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "spreadsheet-based hint authoring tools" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Graphical interface-based tools" |
| is_baseline | true |
| control_type | "external_norm" (p. 2 ✓) |
| sample_population | "prior studies" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "graphical interface-based hint authoring tools" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "college algebra sequence" |
| task_label | "analytical_problem_solving" (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "closed" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Study 2 evaluates downstream learning gains when students read AI-generated hints versus manually curated hints." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Manually curated hints" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "current college students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "manually curated hints" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "PromptHive-generated hints" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "current college students" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "PromptHive-generated hints" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "PromptHive-generated" (p. 2 ✓) |
| ai_role | "ai_prepares_inputs" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 6 result row(s) (3 reference-arm rows, 6 marked main). Quotes found: 92/92.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Cognitive load | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Cognitive load | full sample |  | main | ✓ |  |  |  | 50% |  |  | text |
| T1 | C2 |  | Usability score | full sample |  | reference | ✓ |  | 40 |  |  |  |  | text |
| T1 | T1 | C2 | Usability score | full sample |  | main | ✓ |  | 89 |  |  |  |  | text |
| T1 | C3 |  | Usability score | full sample |  | reference | ✓ |  | 62 |  |  |  |  | text |
| T1 | T1 | C3 | Usability score | full sample |  | main | ✓ |  | 89 |  |  |  |  | text |

### Checks: 2 failing, 5 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 10 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 10 does not appear in its quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 6 of 6; outcomes 4 of 4
- estimands: 5 in both runs, 0 only here, 0 only in r2
- estimates: 3 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 37/48
- design cells over 0 runs and the primary: 59 agree, 9 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also human_review (1)
- `tasks[0].arms[2].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[2].sample_expertise`: 'not_stated' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[3].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[3].sample_expertise`: 'not_stated' by 2 of 3 readings; also expert (1)
- `tasks[1].arms[0].sample_population_type`: 'students' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[1].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[1].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[1].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
