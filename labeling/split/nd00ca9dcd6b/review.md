# Split extraction, a trial — Cognitive Load in AI-Assisted Programming Environments: An Empirical Study (nd00ca9dcd6b)

Four passes run 2026-12-03 05:28 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 56,407 input and 42,279 output tokens, about $0.62. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Programming tasks | Participants completed three types of programming tasks (code implementation, code debugging, and code understanding) with and without AI assistance. | 508 students and professional software developers | p. 7 ✓ “All of the subjects conducted three task types (implementation, debugging, and comprehension) in the two conditions or 3,048 task-level observations.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-AI-Assisted | Baseline (Non-assisted) condition, where no AI-supported feature is used and participants can only use standard IDE features. | 508 students and professional software developers | 508 | p. 7 ✓ “After data scrubbing and the exclusion of partial responders, there were a total number of 508 subject records available for analysis.” | p. 5 ✓ “Baseline (Non-assisted) condition, where no AI-supported feature is used and participants can only use standard IDE features.” |
| T1 | T1 |  |  | AI-Assisted | AI-supported condition, supported with an AI-based programming assistant (e.g., GitHub Copilot) | 508 students and professional software developers | 508 | p. 7 ✓ “After data scrubbing and the exclusion of partial responders, there were a total number of 508 subject records available for analysis.” | p. 5 ✓ “In the AI-assisted treatment, users are given access to an AI-based code generation and completion aid that is added-on to a normal IDE.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Subjective cognitive load | score | down | subjective |  | secondary_outcome | worker | NASA-TLX questionnaire | p. 7 ✓ “Subjective cognitive load was measured using the NASA Task Load Index (NASA-TLX).” |
| O2 | Mental demand subscale | score | down | subjective |  | secondary_outcome | worker | NASA-TLX questionnaire subscale | p. 7 ✓ “Subscale analysis showed the largest reductions in: (a). Mental demand (−18.4%) (b). Effort (−22.7%)” |
| O3 | Effort subscale | score | down | subjective |  | secondary_outcome | worker | NASA-TLX questionnaire subscale | p. 7 ✓ “Subscale analysis showed the largest reductions in: (a). Mental demand (−18.4%) (b). Effort (−22.7%)” |
| O4 | Frustration subscale | score | down | subjective |  | secondary_outcome | worker | NASA-TLX questionnaire subscale | p. 8 ✓ “Yet, frustration scores tended to rise slightly (+4.1%) in AI-assisted condition, which may imply that more cognitive efforts were needed for code checking and trust reasoning.” |
| O5 | Task Completion Time | mins | down | performance | duration | productivity_time | worker | automatically recorded by the experimental platform | p. 6 ✓ “Objective performance indicators like time taken, number of compilation errors and solution correctness are automatically recorded by the experimental platform.” |
| O6 | Compilation Errors | errors | down | performance | error_count | productivity_quality | output | automatically recorded by the experimental platform | p. 6 ✓ “Objective performance indicators like time taken, number of compilation errors and solution correctness are automatically recorded by the experimental platform.” |
| O7 | Correct Solutions | % | up | performance | pass_rate | productivity_quality | output | automatically recorded by the experimental platform | p. 6 ✓ “Objective performance indicators like time taken, number of compilation errors and solution correctness are automatically recorded by the experimental platform.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, AI-Assisted versus Non-AI-Assisted on Subjective cognitive load. | p. 7 ✓ “An paired-sample t-test showed a significant decrease for perceived cognitive load in the AI condition (t(507) = 21.36, p < 0.001).” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  |  | In T1, AI-Assisted versus Non-AI-Assisted on Mental demand subscale. | p. 7 ✓ “Subscale analysis showed the largest reductions in: (a). Mental demand (−18.4%) (b). Effort (−22.7%)” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In T1, AI-Assisted versus Non-AI-Assisted on Effort subscale. | p. 7 ✓ “Subscale analysis showed the largest reductions in: (a). Mental demand (−18.4%) (b). Effort (−22.7%)” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In T1, AI-Assisted versus Non-AI-Assisted on Frustration subscale. | p. 8 ✓ “Yet, frustration scores tended to rise slightly (+4.1%) in AI-assisted condition, which may imply that more cognitive efforts were needed for code checking and trust reasoning.” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, AI-Assisted versus Non-AI-Assisted on Task Completion Time. | p. 8 ✓ “AI-assisted programming reduced the task completion time by 23.0% and compilation errors by 31.4%.” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, AI-Assisted versus Non-AI-Assisted on Compilation Errors. | p. 8 ✓ “AI-assisted programming reduced the task completion time by 23.0% and compilation errors by 31.4%.” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, AI-Assisted versus Non-AI-Assisted on Correct Solutions. | p. 8 ✓ “The gains in solution correctness were highly significant (p < 0.001), especially on implement and debug tasks.” |
| E8 | T1 | T1 vs C | O1 | students |  | ai_vs_no_ai |  |  | In T1, AI-Assisted versus Non-AI-Assisted on Subjective cognitive load, for students. | p. 8 ✓ “Cognitive load was the most decreased (−27.6%) among students, indicating significant cognitive offloading benefits.” |
| E9 | T1 | T1 vs C | O1 | professional developers |  | ai_vs_no_ai |  |  | In T1, AI-Assisted versus Non-AI-Assisted on Subjective cognitive load, for professional developers. | p. 8 ✓ “There was a more moderate drop for professional developers (−14.3%) and higher verification behaviour, as indicated from log interaction data.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1: Mean NASA-TLX Scores

Cells found on the page: 4/4 (table_cells).

| Condition | Mean TLX Score | Standard Deviation |
|---|---|---|
| Non–AI-Assisted | 63.2 | 11.4 |
| AI-Assisted | 49.8 | 12.1 |

### Table 2 (p. 8) — Table 2: Task Performance Metrics

Cells found on the page: 6/6 (table_cells).

| Metric | Non-AI-Assisted | AI-Assisted |
|---|---|---|
| Mean Task Completion Time (mins) | 27.4 | 21.1 |
| Compilation Errors (mean) | 4.8 | 3.1 |
| Correct Solutions (%) | 71.6% | 84.9% |

### Numbers stated in the text

- p. 5 ✓ “The within subjects’ design is specifically chosen for three reasons. One reason is that it boosts the power of the statistical analysis, which is important even with sample sizes over 500.” — Sample size advantage of within subjects design.
- p. 5 ✓ “The study has more than 500 participants, and it is one of the largest controlled empirical studies of cognitive load in AI -based programming tools so far.” — Total sample size of the study.
- p. 6 ✓ “The overall length of the session will be approximately 90-120 minutes per participant.” — Duration of the experimental session per participant.
- p. 7 ✓ “Altogether 524 users participated in the study: 312 undergraduate and post graduate students in the department of computer science and post graduates and 212 working software developers having links with academy or industry -academy collaboratives.” — Detailed participant breakdown by background and profession.
- p. 7 ✓ “After data scrubbing and the exclusion of partial responders, there were a total number of 508 subject records available for analysis.” — Final sample size available for analysis after exclusions.
- p. 7 ✓ “All of the subjects conducted three task types (implementation, debugging, and comprehension) in the two conditions or 3,048 task-level observations.” — Total number of task-level observations.
- p. 7 ✓ “An paired -sample t -test showed a significant decrease for perceived cognitive load in the AI condition (t(507) = 21.36, p < 0.001).” — Statistical significance of the reduction in perceived cognitive load.
- p. 7 ✓ “This is a reduction of approximatively 21.2% in global cognitive load under AI help.” — Percentage reduction in global cognitive load.
- p. 7 ✓ “Subscale analysis showed the largest reductions in: (a). Mental demand (−18.4%) (b). Effort (−22.7%)” — Percentage reductions in mental demand and effort subscales.
- p. 8 ✓ “Yet, frustration scores tended to rise slightly (+4.1%) in AI -assisted condition, which may imply that more cognitive efforts were needed for code checking and trust reasoning.” — Increase in frustration scores in the AI-assisted condition.
- p. 8 ✓ “AI-assisted programming reduced the task completion time by 23.0% and compilation errors by 31.4%.” — Reductions in task completion time and compilation errors.
- p. 8 ✓ “The gains in solution correctness were highly significant (p < 0.001), especially on implement and debug tasks.” — Statistical significance of gains in solution correctness.
- p. 8 ✓ “(a). Cognitive load was the most decreased (−27.6%) among students, indicating significant cognitive offloading benefits.” — Percentage decrease in cognitive load among students.
- p. 8 ✓ “(b). There was a more moderate drop for professional developers (−14.3%) and higher verification behaviour, as indicated from log interaction data.” — Percentage decrease in cognitive load among professional developers.
- p. 9 ✓ “Employing a controlled within-subjects experimental design with more than 500 participants, the study offers stringent empirical findings of AI-assisted change in mental effort, task performance and developer experience while programming.” — Sample size mentioned in conclusion.

## c. The estimates mapped to the estimands

### E1 — In T1, AI-Assisted versus Non-AI-Assisted on Subjective cognitive load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col Mean TLX Score, row AI-Assisted | Raw means |  | 63.2 | 11.4 |  | 49.8 | 12.1 | 508 |  |  |  |  |  |  |  | < 0.001 | t(507) = 21.36 |  | p. 7 ✓ “AI-Assisted \| 49.8 \| 12.1” | p. 7 ✓ “An paired -sample t -test showed a significant decrease for perceived cognitive load in the AI condition (t(507) = 21.36, p < 0.001).” |
| E1_2 | supporting | text | Percentage change |  | 63.2 |  |  |  |  | 508 | 21.2% | 21.2 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “This is a reduction of approximatively 21.2% in global cognitive load under AI help.” |  |

*Why E1_1 is the main estimate:* Main table presenting the subjective cognitive load scores.

### E2 — In T1, AI-Assisted versus Non-AI-Assisted on Mental demand subscale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Percentage change |  |  |  |  |  |  | 508 | −18.4% | -18.4 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “(a). Mental demand (−18.4%)” |  |

*Why E2_1 is the main estimate:* Only estimate of the mental demand subscale reported.

### E3 — In T1, AI-Assisted versus Non-AI-Assisted on Effort subscale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Percentage change |  |  |  |  |  |  | 508 | −22.7% | -22.7 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “(b). Effort (−22.7%)” |  |

*Why E3_1 is the main estimate:* Only estimate of the effort subscale reported.

### E4 — In T1, AI-Assisted versus Non-AI-Assisted on Frustration subscale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Percentage change |  |  |  |  |  |  | 508 | +4.1% | 4.1 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “Yet, frustration scores tended to rise slightly (+4.1%) in AI -assisted condition, which may imply that more cognitive efforts were needed for code checking and trust reasoning.” |  |

*Why E4_1 is the main estimate:* Only estimate of the frustration subscale reported.

### E5 — In T1, AI-Assisted versus Non-AI-Assisted on Task Completion Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 2, col AI-Assisted, row Mean Task Completion Time (mins) | Raw means |  | 27.4 |  |  | 21.1 |  | 508 |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Mean Task Completion Time (mins) \| 27.4 \| 21.1” |  |
| E5_2 | supporting | text | Percentage change |  | 27.4 |  |  |  |  | 508 | 23.0% | 23.0 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “AI-assisted programming reduced the task completion time by 23.0% and compilation errors by 31.4%.” |  |

*Why E5_1 is the main estimate:* Main table presenting task completion time.

### E6 — In T1, AI-Assisted versus Non-AI-Assisted on Compilation Errors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 2, col AI-Assisted, row Compilation Errors (mean) | Raw means |  | 4.8 |  |  | 3.1 |  | 508 |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Compilation Errors (mean) \| 4.8 \| 3.1” |  |
| E6_2 | supporting | text | Percentage change |  | 4.8 |  |  |  |  | 508 | 31.4% | 31.4 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “AI-assisted programming reduced the task completion time by 23.0% and compilation errors by 31.4%.” |  |

*Why E6_1 is the main estimate:* Main table presenting compilation errors.

### E7 — In T1, AI-Assisted versus Non-AI-Assisted on Correct Solutions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 2, col AI-Assisted, row Correct Solutions (%) | Raw means printed as percentages. |  | 71.6 |  |  | 84.9 |  | 508 |  |  |  |  |  |  |  | < 0.001 |  |  | p. 8 ✓ “Correct Solutions (%) \| 71.6% \| 84.9%” | p. 8 ✓ “The gains in solution correctness were highly significant (p < 0.001), especially on implement and debug tasks.” |

*Why E7_1 is the main estimate:* Main table presenting correct solutions percentages.

### E8 — In T1, AI-Assisted versus Non-AI-Assisted on Subjective cognitive load, for students.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Percentage change |  |  |  |  |  |  |  | −27.6% | -27.6 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “(a). Cognitive load was the most decreased (−27.6%) among students, indicating significant cognitive offloading benefits.” |  |

*Why E8_1 is the main estimate:* Only estimate of cognitive load for students reported.

### E9 — In T1, AI-Assisted versus Non-AI-Assisted on Subjective cognitive load, for professional developers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | Percentage change |  |  |  |  |  |  |  | −14.3% | -14.3 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “(b). There was a more moderate drop for professional developers (−14.3%) and higher verification behaviour, as indicated from log interaction data.” |  |

*Why E9_1 is the main estimate:* Only estimate of cognitive load for professional developers reported.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "lab_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 508 (p. 7 ✓) |
| preregistered | "not_stated" (p. 7 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Controlled within-subjects experiment assessing cognitive load differences with and without AI assistance." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Programming tasks" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "closed" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Three task types: code implementation, code debugging, code understanding. All three were performed by each participant under both conditions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-AI-Assisted" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "Undergraduate and postgraduate computer science students... and Professional software developers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: students and professionals] (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Nigeria"] (p. 7 ✓) |
| n_arm | 508 (p. 7 ✓) |
| arm_description | "Baseline (Non-assisted) condition, where no AI-supported feature is used and participants can only use standard IDE features." (p. 5 ✓) |
| arm_notes | "Within-subjects design, so the same 508 participants completed the tasks in both conditions." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-Assisted" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Undergraduate and postgraduate computer science students... and Professional software developers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: students and professionals] (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Nigeria"] (p. 7 ✓) |
| n_arm | 508 (p. 7 ✓) |
| arm_description | "AI-supported condition, supported with an AI-based programming assistant (e.g., GitHub Copilot)" (p. 5 ✓) |
| arm_notes | "Participants had access to GitHub Copilot in addition to normal IDE features." |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 21 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 74/74.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Subjective cognitive load | full sample |  | reference | ✓ |  | 63.2 | 11.4 |  |  |  | Table 1, col Mean TLX Score, row AI-Assisted |
| T1 | T1 | C | Subjective cognitive load | full sample |  | main | ✓ |  | 49.8 | 12.1 |  |  | < 0.001 | Table 1, col Mean TLX Score, row AI-Assisted |
| T1 | T1 | C | Subjective cognitive load | full sample |  | supporting |  |  |  |  | 21.2% |  |  | text |
| T1 | C |  | Mental demand subscale | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Mental demand subscale | full sample |  | main | ✓ |  |  |  | −18.4% |  |  | text |
| T1 | C |  | Effort subscale | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Effort subscale | full sample |  | main | ✓ |  |  |  | −22.7% |  |  | text |
| T1 | C |  | Frustration subscale | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Frustration subscale | full sample |  | main | ✓ |  |  |  | +4.1% |  |  | text |
| T1 | C |  | Task Completion Time | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | Table 2, col AI-Assisted, row Mean Task Completion Time (mins) |
| T1 | T1 | C | Task Completion Time | full sample |  | main | ✓ |  | 21.1 |  |  |  |  | Table 2, col AI-Assisted, row Mean Task Completion Time (mins) |
| T1 | T1 | C | Task Completion Time | full sample |  | supporting |  |  |  |  | 23.0% |  |  | text |
| T1 | C |  | Compilation Errors | full sample |  | reference | ✓ |  | 4.8 |  |  |  |  | Table 2, col AI-Assisted, row Compilation Errors (mean) |
| T1 | T1 | C | Compilation Errors | full sample |  | main | ✓ |  | 3.1 |  |  |  |  | Table 2, col AI-Assisted, row Compilation Errors (mean) |
| T1 | T1 | C | Compilation Errors | full sample |  | supporting |  |  |  |  | 31.4% |  |  | text |
| T1 | C |  | Correct Solutions | full sample |  | reference | ✓ |  | 71.6 |  |  |  |  | Table 2, col AI-Assisted, row Correct Solutions (%) |
| T1 | T1 | C | Correct Solutions | full sample |  | main | ✓ |  | 84.9 |  |  |  | < 0.001 | Table 2, col AI-Assisted, row Correct Solutions (%) |
| T1 | C |  | Subjective cognitive load | students |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Subjective cognitive load | students |  | main | ✓ |  |  |  | −27.6% |  |  | text |
| T1 | C |  | Subjective cognitive load | professional developers |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Subjective cognitive load | professional developers |  | main | ✓ |  |  |  | −14.3% |  |  | text |

### Checks: 2 failing, 15 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 63.2 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 11.4 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 508 is on the cited page but not in the quote
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 63.2 is not in the cited row “AI-Assisted” nor its SE row
- **warn** `estimates[E1_1]` number_not_in_source_row: sd_ref = 11.4 is not in the cited row “AI-Assisted” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Non–AI-Assisted” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Standard Deviation” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Non-AI-Assisted” of Table 2 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 7 of 7
- estimands: 9 in both runs, 0 only here, 0 only in r2
- estimates: 12 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
