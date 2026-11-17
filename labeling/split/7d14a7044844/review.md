# Split extraction, a trial — From helping hand to stumbling block: the ChatGPT paradox in competency experiment (7d14a7044844)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 56,007 input and 45,160 output tokens, about $0.65. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Reading and writing task (W-task) | A task assessing reading and writing competency, where participants answered questions based on an announcement and composed a formal email application. | Korean-speaking university students | p. 12 ✓ “Both control and treatment group participants took the reading and writing task (hereinafter W-task)” |
| T2 | Mathematical problem-solving task (M-task) | A task assessing mathematical competency involving questions on compound interest, data interpretation, probability, and pattern recognition. | Korean-speaking university students | p. 12 ✓ “they were randomly assigned to take either the mathematical problem-solving task (M-task) or the computational thinking task (C-task).” |
| T3 | Computational thinking task (C-task) | A computational thinking task requiring participants to construct algorithms using natural language and pseudo code without needing prior programming language experience. | Korean-speaking university students | p. 6 ✓ “For the C-task, we asked participants to complete natural language algorithms, pseudo codes, and logic flowcharts” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | placebo_tool | Control Group | Not allowed to use ChatGPT; practiced advanced search functions by querying Google. | Korean-speaking university students | 168 | p. 12 ✓ “This randomization lead to 181 subjects being in the treatment group and 168 in the control group.” | p. 6 ✓ “The control group was allowed to use the Internet except for ChatGPT, while the treatment group was instructed to utilize ChatGPT actively.” |
| T1 | T1, T2, T3 |  |  | Treatment Group | Instructed to actively utilize ChatGPT and practiced by copying and pasting prepared prompts. | Korean-speaking university students | 181 | p. 12 ✓ “This randomization lead to 181 subjects being in the treatment group and 168 in the control group.” | p. 6 ✓ “To give a common experience with ChatGPT, the treatment group participants copied and pasted the prepared three prompts into ChatGPT before performing the required task.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Average task score | points | up | performance | rating | productivity_quality | output | Evaluated by three hired experts based on a scoring rubric and test responses. | p. 7 ✓ “Figure 2 shows the average scores of three tasks in each control and treatment group.” |
| O2 | Score distribution | distribution | neutral | performance | dispersion | performance_dispersion | output | Empirical cumulative distribution function (CDF) and Wilcoxon rank-sum test. | p. 8 ✗ “Line plots showing the empirical cumulative distribution functions of scores for the three assigned tasks across the control and treatment groups.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In the reading and writing task, the Treatment Group versus the Control Group on the average task score. | p. 7 ✓ “In the W-task, the null hypothesis that the average score of the treatment group is the same as the control group cannot be rejected” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 3 | In the reading and writing task, the Treatment Group versus the Control Group on the score distribution. | p. 7 ✓ “the null hypothesis that the score distribution of the control group and the treatment group is the same is rejected at the 5% significance level” |
| E3 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In the mathematical problem-solving task, the Treatment Group versus the Control Group on the average task score. | p. 8 ✓ “For the M-task, the average score of the treatment group is also significantly lower than the control group” |
| E4 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 3 | In the mathematical problem-solving task, the Treatment Group versus the Control Group on the score distribution. | p. 8 ✗ “Line plots showing the empirical cumulative distribution functions of scores for the three assigned tasks across the control and treatment groups.” |
| E5 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In the computational thinking task, the Treatment Group versus the Control Group on the average task score. | p. 8 ✓ “The null hypothesis that the data were drawn from the same population is not rejected (p-value=0.482), and the mean score difference is statistically insignificant (p-value=0.544).” |
| E6 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 3 | In the computational thinking task, the Treatment Group versus the Control Group on the score distribution. | p. 8 ✓ “The null hypothesis that the data were drawn from the same population is not rejected (p-value=0.482), and the mean score difference is statistically insignificant (p-value=0.544).” |

## b. The exhibits as printed

### Figure 1 (p. 7) — Experimental Design

Flowchart describing the experimental procedure and randomization into control and treatment groups.

### Figure 2 (p. 7) — Average Scores of Each Task

Bar charts displaying the average scores for reading and writing, mathematical problem-solving, and computational thinking tasks for the control and treatment groups.

| label | value |
|---|---|
| Y-axis | 1, 3, 5, 7, 9, 11 |
| W-task | p = 0.138 |
| M-task | p = 0.002 |
| C-task | p = 0.544 |

Numbers found on the page: 4/4.

### Figure 3 (p. 8) — Empirical CDFs of Each Task

Line plots showing the empirical cumulative distribution functions of scores for the three assigned tasks across the control and treatment groups.

| label | value |
|---|---|
| X-axis | 2, 4, 6, 8, 10, 12 |
| Y-axis | 20%, 40%, 60%, 80%, 100% |

Numbers found on the page: 2/2.

### Figure 4 (p. 9) — Different Answers to the Same Query

Screenshots of ChatGPT interface displaying answers to a mathematical problem, demonstrating incorrect output from the AI.

### Numbers stated in the text

- p. 6 ✓ “The participants, Korean-speaking university students aged 19 or older with diverse academic disciplines, were randomly divided into one of two groups and asked to solve problems designed to assess their competence in two of the three—reading and writing (W-task hereinafter), mathematical problem-solving (M-task), and computational thinking (C-task)—tasks.” — Age of participants and number of task types
- p. 6 ✓ “To give a common experience with ChatGPT, the treatment group participants copied and pasted the prepared three prompts into ChatGPT before performing the required task.” — Number of prepared prompts for the treatment group
- p. 6 ✓ “To symmetrize the control group’s experimental procedure, the control group participants practiced advanced search functions by copying and pasting the prepared three queries into the Google search bar.” — Number of prepared queries for the control group
- p. 7 ✓ “Participants received performance-based payments which vary from 13,500KRW (about 10.24USD as of September 1, 2023) to 27,000KRW.” — Range of performance-based payments
- p. 7 ✓ “This section reports the results of our experiment which involved a total of 349 participants, focusing on how much the task scores improved with ChatGPT’s assistance.” — Total number of participants in the experiment
- p. 7 ✓ “In the W-task, the null hypothesis that the average score of the treatment group is the same as the control group cannot be rejected (t-test, p-value=0.138), but the null hypothesis that the score distribution of the control group and the treatment group is the same is rejected at the 5% significance level (Wilcoxon rank-sum test, p-value=0.0489).” — Statistical significance of W-task scores difference
- p. 8 ✓ “In the interval between the bottom 40% and 95%, the distribution of the control group (dashed line) is to the left of the treatment group (solid line), suggesting that participants with competence in this interval achieved better scores with ChatGPT’s assistance.” — Percentile interval where treatment group performed better
- p. 8 ✓ “For the M-task, the average score of the treatment group is also significantly lower than the control group (p-value=0.002).” — Statistical significance of lower average M-task score
- p. 8 ✓ “The null hypothesis that the data were drawn from the same population is not rejected (p-value=0.482), and the mean score difference is statistically insignificant (p-value=0.544).” — Statistical significance of C-task score difference
- p. 10 ✓ “However, according to the post-experiment survey, only 6.8% of the treatment group participants answered they "modified and typed the question into ChatGPT, checked that ChatGPT’s answer was correct, and submitted it".” — Proportion of participants correctly validating AI answers
- p. 12 ✓ “(Ex post, we confirm that there are no significant differences in gender (two-sample Kolmogorov-Smirnov test, p=0.917), age (p=1.000), and major (p=0.998) between the control and treatment groups.)” — P-values for demographic balance checks
- p. 12 ✓ “This randomization lead to 181 subjects being in the treatment group and 168 in the control group.” — Number of subjects in each experimental arm
- p. 13 ✓ “participant did not complete the task within the time limit, the experiment proceeds to the next section” — Time limit allocated for each task
- p. 13 ✓ “Participants were informed that in addition to receiving a fixed fee of KRW 13,500 (about 10.24 USD as of September 1, 2023) for completing the participation, they would receive additional compensation based on the results of the tests, up to a maximum of KRW 13,500.” — Fixed participation fee and maximum compensation amount
- p. 13 ✓ “The 20%, 30%, 30%, and 20% of participants in each treatment group received total payments worth 13,500, 18,000, 22,500, and 27,000 KRW, respectively.” — Distribution proportions of total compensation
- p. 13 ✓ “Since some of the questions in the tests required short-answer or narrative responses, we hired three experts to evaluate the participants’ answers.” — Number of experts hired to evaluate responses

## c. The estimates mapped to the estimands

### E1 — In the reading and writing task, the Treatment Group versus the Control Group on the average task score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Figure 2 | t-test |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.138 | 0.138 |  |  | p. 7 ✗ “p = 0.138” | p. 7 ✓ “In the W-task, the null hypothesis that the average score of the treatment group is the same as the control group cannot be rejected (t-test, p-value=0.138)” |

*Why est_1 is the main estimate:* Main result for the average W-task score as reported in Figure 2 and the text.

### E2 — In the reading and writing task, the Treatment Group versus the Control Group on the score distribution.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | text | Wilcoxon rank-sum test |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.0489 | 0.0489 |  |  | p. 7 ✓ “but the null hypothesis that the score distribution of the control group and the treatment group is the same is rejected at the 5% significance level (Wilcoxon rank-sum test, p-value=0.0489).” |  |

*Why est_2 is the main estimate:* Main result for the score distribution of the W-task as reported in the text.

### E3 — In the mathematical problem-solving task, the Treatment Group versus the Control Group on the average task score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Figure 2 | Unconditional comparison |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.002 | 0.002 |  |  | p. 7 ✗ “p = 0.002” | p. 8 ✓ “For the M-task, the average score of the treatment group is also significantly lower than the control group (p-value=0.002).” |

*Why est_3 is the main estimate:* Main result for the average M-task score as reported in Figure 2 and the text.

### E4 — In the mathematical problem-solving task, the Treatment Group versus the Control Group on the score distribution.

*No estimate mapped.*

### E5 — In the computational thinking task, the Treatment Group versus the Control Group on the average task score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Figure 2 | Unconditional comparison |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.544 | 0.544 |  |  | p. 7 ✗ “p = 0.544” | p. 8 ✓ “and the mean score difference is statistically insignificant (p-value=0.544).” |

*Why est_5 is the main estimate:* Main result for the average C-task score as reported in Figure 2 and the text.

### E6 — In the computational thinking task, the Treatment Group versus the Control Group on the score distribution.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | text | Distribution test |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.482 | 0.482 |  |  | p. 8 ✓ “The null hypothesis that the data were drawn from the same population is not rejected (p-value=0.482)” |  |

*Why est_6 is the main estimate:* Main result for the score distribution of the C-task as reported in the text.

### Estimands without a number

- E4: Figure 3 plots the empirical CDFs but contains no printed numbers, and the text does not report a p-value or statistic for the distribution of the M-task.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 6 ✓) |
| research_design | "lab_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 12 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2023 (p. 7 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 7 ✓) |
| period_end_month | 10 |
| sample_size | 349 (p. 7 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Reading and writing task" |
| task_label | "writing" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 13 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 6 ✓) |
| sample_population | "Korean-speaking university students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["South Korea"] (p. 12 ✓) |
| n_arm | 168 (p. 12 ✓) |
| arm_description | "Not allowed to use ChatGPT; practiced advanced search functions by querying Google." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment Group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Korean-speaking university students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["South Korea"] (p. 12 ✓) |
| n_arm | 181 (p. 12 ✓) |
| arm_description | "Instructed to actively utilize ChatGPT and practiced by copying and pasting prepared prompts." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Mathematical problem-solving task" |
| task_label | "problem_solving_reasoning" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 15 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 6 ✓) |
| sample_population | "Korean-speaking university students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["South Korea"] (p. 12 ✓) |
| n_arm | 168 (p. 12 ✓) |
| arm_description | "Not allowed to use ChatGPT; practiced advanced search functions by querying Google." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment Group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Korean-speaking university students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["South Korea"] (p. 12 ✓) |
| n_arm | 181 (p. 12 ✓) |
| arm_description | "Instructed to actively utilize ChatGPT and practiced by copying and pasting prepared prompts." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Computational thinking task" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "not_applicable" (p. 6 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 6 ✓) |
| sample_population | "Korean-speaking university students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["South Korea"] (p. 12 ✓) |
| n_arm | 168 (p. 12 ✓) |
| arm_description | "Not allowed to use ChatGPT; practiced advanced search functions by querying Google." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment Group" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Korean-speaking university students" (p. 6 ✓) |
| sample_population_type | "students" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["South Korea"] (p. 12 ✓) |
| n_arm | 181 (p. 12 ✓) |
| arm_description | "Instructed to actively utilize ChatGPT and practiced by copying and pasting prepared prompts." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 10 result row(s) (5 reference-arm rows, 10 marked main). Quotes found: 124/124.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average task score | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2 |
| T1 | T1 | C | Average task score | full sample |  | main | ✓ |  |  |  |  |  | 0.138 | Figure 2 |
| T1 | C |  | Score distribution | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Score distribution | full sample |  | main | ✓ |  |  |  |  |  | 0.0489 | text |
| T2 | C |  | Average task score | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2 |
| T2 | T1 | C | Average task score | full sample |  | main | ✓ |  |  |  |  |  | 0.002 | Figure 2 |
| T3 | C |  | Average task score | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 2 |
| T3 | T1 | C | Average task score | full sample |  | main | ✓ |  |  |  |  |  | 0.544 | Figure 2 |
| T3 | C |  | Score distribution | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T1 | C | Score distribution | full sample |  | main | ✓ |  |  |  |  |  | 0.482 | text |

### Checks: 0 failing, 0 warnings

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 2 of 2; outcomes 2 of 2
- estimands: 6 in both runs, 0 only here, 0 only in r2
- estimates: 5 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 10/12, arms 48/48
- design cells over 0 runs and the primary: 67 agree, 3 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: 3 readings, no majority: ('substitute_complement',) (1), ('inequality',) (1), () (1)
- `tasks[2].task_label`: 'programming' by 2 of 3 readings; also problem_solving_reasoning (1)
- `tasks[2].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 15 (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
