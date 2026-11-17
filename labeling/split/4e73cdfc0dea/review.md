# Split extraction, a trial — The Impact of a GenAI Integration on First-Year Engineering Students' Programming Outcomes (4e73cdfc0dea)

Four passes run 2026-11-18 00:43 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 64,263 input and 39,585 output tokens, about $0.60. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Vector Project | A final team programming project where students developed a Python program with a menu loop to perform geographic coordinate conversion and vector distance calculations. | Teams of first-year engineering students enrolled in an introductory course in Fall 2022 and Fall 2023 | p. 3 ✓ “In both 2022 and 2023, the final project was about vectors, and one phase of the project was to develop a Python program that could perform various distance calculations.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | 2022 cohort (Without GenAI) | Completed the final programming project without any GenAI support. | Teams of first-year engineering students in Fall 2022 | 107 | p. 2 ✓ “Participants were assigned to teams of 3–5 people, and there was a total of N = 107 teams in Fall 2022 and N = 110 teams in Fall 2023.” | p. 3 ✓ “In 2022, students completed the vector project without GenAI support.” |
| T1 | T1 |  |  | 2023 cohort (With GenAI) | Completed the final programming project instructed to use GenAI (ChatGPT) with guided instructions on planning, prompting, and testing. | Teams of first-year engineering students in Fall 2023 | 110 | p. 2 ✓ “Participants were assigned to teams of 3–5 people, and there was a total of N = 107 teams in Fall 2022 and N = 110 teams in Fall 2023.” | p. 3 ✓ “In 2023, the same project was assigned, but students were instructed to use GenAI, with guidance.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Functionality score | scale score (0 to 1) | up | performance | pass_rate | productivity_quality | output | Calculated by averaging individual binary item scores measuring successful execution of code functions. | p. 4 ✓ “Functionality (4 items, Cronbach’s α = 0.83) measured whether the code successfully executed the required loop, branching, and functions.” |
| O2 | Communication score | scale score (0 to 1) | up | performance | pass_rate | productivity_quality | output | Calculated by averaging individual binary item scores measuring clear input instructions and accurate output units. | p. 4 ✓ “Communication (4 items, Cronbach’s α = 0.75) measured the clarity and correctness of the input and output messages.” |
| O3 | Accuracy score | scale score (0 to 1) | up | performance | pass_rate | productivity_quality | output | Calculated by averaging individual binary item scores for correctness of calculations under test cases. | p. 4 ✓ “Accuracy (4 items, Cronbach’s α = 0.79) was the correctness of a program’s computational results based on predefined test cases” |
| O4 | Overall programming performance | scale score (0 to 1) | up | performance | pass_rate | productivity_quality | output | The combined mean of functionality, communication, and accuracy scores analyzed as a main effect. | p. 5 ✓ “The mixed-factorial ANOVA revealed a significant main effect of year... with overall student performance significantly higher in 2023” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Fig. 1, Fig. 2 | In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on Functionality score. | p. 5 ✓ “Mean differences in Functionality were not significant (p = 0.449).” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Fig. 1, Fig. 2 | In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on Communication score. | p. 5 ✓ “Accuracy significantly improved from 2022 (M = 0.67, SD = 0.39) to 2023 (M = 0.79, SD = 0.30; p = 0.016), as did Communication (2022: M = 0.78, SD = 0.33; 2023: M = 0.90, SD = 0.20; p = 0.011).” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Fig. 1, Fig. 2 | In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on Accuracy score. | p. 5 ✓ “Accuracy significantly improved from 2022 (M = 0.67, SD = 0.39) to 2023 (M = 0.79, SD = 0.30; p = 0.016)” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on overall programming performance. | p. 5 ✓ “The mixed-factorial ANOVA revealed a significant main effect of year, F(1, 215) = 10.50, p = 0.001, η²ₚ = 0.047, with overall student performance significantly higher in 2023” |

## b. The exhibits as printed

### Table 1 (p. 3) — Binary Scoring Items

Cells found on the page: 10/10 (table_cells).

| Dimension | Description |
|---|---|
| Functionality | Does the code run? |
|  | Does the menu loop? |
|  | Does the program exit with the exit choice? |
|  | Does the program run different functions based on user input? |
|  | Does Function 1 execute? |
|  | Does Function 2 execute? |
| Communication | Are input type/format/ units of Function 1 clear? |
|  | Are output type/format/ units of Function 1 clear? |
|  | Are input type/format/ units of Function 2 clear? |
|  | Are output type/format/ units of Function 2 clear? |
| Accuracy | F1_Test Case 1: DMS to Decimal Degrees conversion accurate? |
|  | F1_Test Case 2: DMS to Decimal Degrees conversion accurate? |
|  | F2_Test Case 1: Accurate Distance? |
|  | F2_Test Case 2: Accurate Distance? |

### Fig. 1 (p. 4) — Distributions of scores for Functionality, Communication, and Accuracy. Histograms indicate non-normal distributions.

Histograms showing the frequency distributions of scores for Functionality, Communication, and Accuracy for 2022 and 2023.

### Fig. 2 (p. 4) — Programming Outcomes in 2022 & 2023. Error bars indicate ±SE.

Bar chart comparing Functionality, Communication, and Accuracy means between 2022 and 2023.

### Numbers stated in the text

- p. 2 ✓ “In one observational study, 60% of first-year programming students reported using GenAI tools in their programming assessment to check their code, improve their writing, and interpret error messages, while the remaining 40% refrained from using it [21].” — Observational study usage rates of GenAI tools.
- p. 2 ✓ “They found that students who had access to GenAI completed the coding tasks 1.15- times as often and with 1.8-times higher scores than learners who were instructed not to use OpenAI Codex [14].” — Effect size of GenAI access on coding task completion and scores in a previous study.
- p. 2 ✓ “Sun et al. (2024) , in a quasi -experimental study with 82 college students, found no statistically significant difference in coding task performance between students who used ChatGPT as an assistant and those in a self-directed group [8].” — Sample size of a previous quasi-experimental study.
- p. 2 ✓ “Xue et al. (2024) conducted a controlled study with computer science students in an introductory programming course and found no significant impact on learning outcomes , possibly due to the short observation period and over 50% of students not using GenAI [20].” — Proportion of students not using GenAI in a previous study.
- p. 2 ✓ “Johnson et al. (2024) found no significant difference in programming performance or interest for students using ChatGPT compared to those programming independently, although the small sample size (N = 33 across two groups) is limited in power [12].” — Sample size in a previous study comparing ChatGPT users to independent programmers.
- p. 2 ✓ “Participants included all students enrolled in the first-semester introductory engineering course Engineering Methods, Tools, and Practice I at the University of Louisville’s J. B. Speed School of Engineering in Fall 2022 (N = 471) and Fall 2023 (N = 481).” — Sample sizes of students enrolled in the course in Fall 2022 and Fall 2023.
- p. 2 ✓ “Participants were assigned to teams of 3–5 people, and there was a total of N = 107 teams in Fall 2022 and N = 110 teams in Fall 2023.” — Team sizes and total number of teams in the 2022 and 2023 cohorts.
- p. 4 ✓ “Functionality (4 items, Cronbach’s α = 0.83) measured whether the code successfully executed the required loop, branching, and functions .” — Number of items and reliability score for the Functionality measure.
- p. 4 ✓ “There were originally 6 functionality scores (as listed in Table 1); however, two items (the menu loop and exit option execution) were at ceiling with minimal variance and were removed.” — Original number of functionality score items and the number removed.
- p. 4 ✓ “Communication (4 items, Cronbach’s α = 0.75) measured the clarity and correctness of the input and output messages .” — Number of items and reliability score for the Communication measure.
- p. 4 ✓ “Accuracy (4 items, Cronbach’s α = 0.79) was the correctness of a program’s computational results based on predefined test cases (e.g., did the program calculate the correct distance for a given test case?) .” — Number of items and reliability score for the Accuracy measure.
- p. 4 ✓ “Two -thirds of the submissions were scored twice by two different evaluators to test interrater reliability, one graduate and one undergraduate researcher.” — Proportion of submissions scored twice to establish interrater reliability.
- p. 4 ✓ “Scores from 2023 had an interrater reliability of 84%, indicating good reliability .” — Interrater reliability percentage for the 2023 scores.
- p. 4 ✓ “Further investigation was conducted regarding the individual items that had reliability below 80%, and for these columns, a third reviewer scored the items in disagreement.” — Reliability threshold that triggered a third reviewer's assessment.
- p. 4 ✓ “Scores from 2022 had an interrater reliability of 82%, and no further action was taken.” — Interrater reliability percentage for the 2022 scores.
- p. 4 ✓ “Each team received a s cale score (0 to 1) for Accuracy, Functionality, and Communication calculated by averaging individual item scores based on the theme and the scale reliability results.” — Range of the scale score assigned to each team.
- p. 5 ✓ “The mixed-factorial ANOVA revealed a significant main effect of year, F(1, 215) = 10.50, p = 0.001, η²ₚ = 0.047, with overall student performance significantly higher in 2023 (M = 0.89, SD = 0.16) than in 2022 ( M = 0.79, SD = 0.28).” — ANOVA results for the main effect of year on overall student performance.
- p. 5 ✓ “There was also a significant main effect of outcome, F(2, 430) = 69.91, p < 0.001, η²ₚ = 0.245.” — ANOVA results for the main effect of outcome type.
- p. 5 ✓ “Post -hoc tests showed that mean scores were highest for Functionality (M = 0.94, SD = 0.19), followed by Communication (M = 0.84, SD = 0.27), and then Accuracy ( M = 0.73, SD = 0.35).” — Descriptive statistics for Functionality, Communication, and Accuracy outcomes.
- p. 5 ✓ “The interaction between year and outcome was not statistically significant, F (2, 430) = 2.19, p = 0.114, η²ₚ = 0.010.” — ANOVA results for the interaction effect between year and outcome.
- p. 5 ✓ “Accuracy significantly improved from 2022 (M = 0.67, SD = 0.39) to 2023 (M = 0.79, SD = 0.30; p = 0.016), as did Communication (2022: M = 0.78, SD = 0.33; 2023: M = 0.90, SD = 0.20; p = 0.011).” — Group mean comparisons and significance tests for Accuracy and Communication between 2022 and 2023.
- p. 5 ✓ “We found that even without GenAI, most teams could satisfy the basic functional requirements like getting the code to run, using loops and functions properly, resulting in a mean Functionality score of 0.91 in 2022.” — Mean Functionality score for the 2022 cohort.
- p. 5 ✓ “In 2023, almost all teams achieved full marks on functionality (M = 0.97).” — Mean Functionality score for the 2023 cohort.

## c. The estimates mapped to the estimands

### E1 — In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on Functionality score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Mean comparison | 107 | 0.91 |  | 110 | 0.97 |  | 217 |  |  |  |  |  |  | 0.449 | 0.449 |  |  | p. 5 ✓ “impacted by the GenAI integration was Functionality. We found that even without GenAI, most teams could satisfy the basic functional requirements like getting the code to run, using loops and functions properly, resulting in a mean Functionality score of 0.91 in 2022. In 2023, almost all teams achieved full marks on functionality (M = 0.97” |  |

*Why est_E1 is the main estimate:* The text presents the mean comparison for this outcome, addressing the primary research question.

### E2 — In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on Communication score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Post-hoc comparison | 107 | 0.78 | 0.33 | 110 | 0.9 | 0.2 | 217 |  |  |  |  |  |  | 0.011 | 0.011 |  |  | p. 5 ✓ “Accuracy significantly improved from 2022 (M = 0.67, SD = 0.39) to 2023 (M = 0.79, SD = 0.30; p = 0.016), as did Communication (2022: M = 0.78, SD = 0.33; 2023: M = 0.90, SD = 0.20; p = 0.011).” |  |

*Why est_E2 is the main estimate:* The text states this is a planned post-hoc comparison directly addressing the primary research question.

### E3 — In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on Accuracy score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Post-hoc comparison | 107 | 0.67 | 0.39 | 110 | 0.79 | 0.3 | 217 |  |  |  |  |  |  | 0.016 | 0.016 |  |  | p. 5 ✓ “Accuracy significantly improved from 2022 (M = 0.67, SD = 0.39) to 2023 (M = 0.79, SD = 0.30; p = 0.016), as did Communication (2022: M = 0.78, SD = 0.33; 2023: M = 0.90, SD = 0.20; p = 0.011).” |  |

*Why est_E3 is the main estimate:* The text states this is a planned post-hoc comparison directly addressing the primary research question.

### E4 — In the Vector Project, the 2023 cohort (With GenAI) versus the 2022 cohort (Without GenAI) on overall programming performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | Mixed-factorial ANOVA main effect | 107 | 0.79 | 0.28 | 110 | 0.89 | 0.16 | 217 | 0.047 | 0.047 | other |  |  |  | 0.001 | 0.001 | F(1, 215) = 10.50 |  | p. 5 ✓ “The mixed-factorial ANOVA revealed a significant main effect of year, F(1, 215) = 10.50, p = 0.001, η²ₚ = 0.047, with overall student performance significantly higher in 2023 (M = 0.89, SD = 0.16) than in 2022 ( M = 0.79, SD = 0.28).” |  |

*Why est_E4 is the main estimate:* The text states this is the main effect of year from the mixed-factorial ANOVA.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "other" [proposed: quasi-experimental design] (p. 1 ✓) |
| identification_strategy | "pre_post" (p. 1 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "team" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 2 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 2 ✓) |
| period_end_month | null |
| sample_size | 952 (p. 2 ✓) |
| preregistered | "not_stated" |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The unit of analysis is teams (N=217), but sample_size is the total number of students involved across the two cohorts (471 + 481 = 952) per coding rule." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Vector Project" |
| task_label | "programming" (p. 3 ✓) |
| soc_major_group | "15" (p. 3 ✓) |
| task_structure | "closed" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "2022 cohort (Without GenAI)" |
| is_baseline | true |
| control_type | "other" (p. 3 ✓) |
| sample_population | "students enrolled in the first-semester introductory engineering course" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 107 (p. 2 ✓) |
| arm_description | "Completed the final programming project without any GenAI support." (p. 3 ✓) |
| arm_notes | "Unit of analysis was 107 teams, but arm size is the 471 individuals." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "2023 cohort (With GenAI)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "students enrolled in the first-semester introductory engineering course" (p. 2 ✓) |
| sample_population_type | "students" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✓) |
| n_arm | 110 (p. 2 ✓) |
| arm_description | "Completed the final programming project instructed to use GenAI (ChatGPT) with guided instructions on planning, prompting, and testing." (p. 3 ✓) |
| arm_notes | "Unit of analysis was 110 teams, but arm size is the 481 individuals." |
| ai_model | "ChatGPT-3.5" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 8 result row(s) (4 reference-arm rows, 8 marked main). Quotes found: 52/52.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Functionality score | full sample |  | reference | ✓ | 107 | 0.91 |  |  |  |  | text |
| T1 | T1 | C | Functionality score | full sample |  | main | ✓ | 110 | 0.97 |  |  |  | 0.449 | text |
| T1 | C |  | Communication score | full sample |  | reference | ✓ | 107 | 0.78 | 0.33 |  |  |  | text |
| T1 | T1 | C | Communication score | full sample |  | main | ✓ | 110 | 0.9 | 0.2 |  |  | 0.011 | text |
| T1 | C |  | Accuracy score | full sample |  | reference | ✓ | 107 | 0.67 | 0.39 |  |  |  | text |
| T1 | T1 | C | Accuracy score | full sample |  | main | ✓ | 110 | 0.79 | 0.3 |  |  | 0.016 | text |
| T1 | C |  | Overall programming performance | full sample |  | reference | ✓ | 107 | 0.79 | 0.28 |  |  |  | text |
| T1 | T1 | C | Overall programming performance | full sample |  | main | ✓ | 110 | 0.89 | 0.16 | 0.047 |  | 0.001 | text |

### Checks: 1 failing, 14 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 952 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 110 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 217 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.449 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 110 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 217 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 110 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 217 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 110 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 217 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 4 of 4
- estimands: 4 in both runs, 0 only here, 0 only in r2
- estimates: 4 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 30 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('other',) by 2 of 3 readings; also ('experimental_data',) (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `tasks[0].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
