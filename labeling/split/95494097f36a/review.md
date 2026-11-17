# Split extraction, a trial — Lawyering in the Age of Artificial Intelligence (95494097f36a)

Four passes run 2026-11-17 02:05 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 226,740 input and 52,440 output tokens, about $1.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Complaint Drafting | Drafting a legal complaint for a fictional client to be filed in federal court. | students at the University of Minnesota Law School | p. 23 ✓ “The first assignment involved drafting a complaint for a fictional client to be filed in federal court on the basis of Section 1983, intentional interference with a business relationship, and malicious prosecution.” |
| T2 | Contract Drafting | Drafting a simple contract between a homeowner and a housepainter. | students at the University of Minnesota Law School | p. 23 ✓ “The second task required drafting a simple contract between a homeowner and housepainter.” |
| T3 | Employee Handbook Drafting | Drafting a short section of an employee handbook explaining employees' rights to take breaks. | students at the University of Minnesota Law School | p. 23 ✓ “The third assignment required participants to draft a short section of an employee handbook that explains employees’ rights under federal and state (Minnesota) law to take breaks in order to pump breastmilk for a child.” |
| T4 | Client Memo Drafting | Drafting a legal memorandum for a fictional client offering legal analysis on a potential product liability issue. | students at the University of Minnesota Law School | p. 23 ✓ “The fourth and final task involved a fictional client with a potential product liability issue... Each participant drafted a legal memorandum to the client offering legal analysis and advice on how best to proceed.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4 | yes | no_ai_concurrent | No GPT-4 | Completed tasks without access to GPT-4 or any other AI. | students at the University of Minnesota Law School | 59 | p. 22 ✓ “Ultimately fifty-nine students completed the experiment.” | p. 24 ✓ “each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” |
| T1 | T1, T2, T3, T4 |  |  | With GPT-4 | Completed tasks with access to GPT-4. | students at the University of Minnesota Law School | 59 | p. 22 ✓ “Ultimately fifty-nine students completed the experiment.” | p. 24 ✓ “each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| grade | Average Performance (Grade) | 4.0 scale | up | performance | rating | productivity_quality | output | Blind grading of work product by an investigator using a predetermined rubric. | p. 24 ✓ “After all study participants had completed the four tasks in the experiment, we graded all participant work product anonymously... Grades were assigned based on grading standards and norms at the University of Minnesota Law School” |
| time | Time taken | minutes | down | performance | duration | productivity_time | worker | Self-reported time tracking by participants. | p. 23 ✓ “In addition to submitting their work product, each participant was asked to track the time they spent completing each” |
| slope_grade | Slope of performance (Grade) | slope | neutral | performance | dispersion | performance_dispersion | worker | Slope of a linear regression predicting grade with and without GPT-4 from baseline grade on a separate unassisted task. | p. 33 ✓ “The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance.” |
| slope_time | Slope of time taken | slope | neutral | performance | dispersion | performance_dispersion | worker | Slope of a linear regression predicting time taken with and without GPT-4 from baseline time taken on a separate unassisted task. | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task, shown in Figures 13 through 16 below.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| complaint_grade | T1 | T1 vs C | grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 1, Figure 18 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade). | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| complaint_time | T1 | T1 vs C | time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 5, Figure 22 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Time taken. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| complaint_slope_grade | T1 | T1 vs C | slope_grade | full sample |  | ai_vs_no_ai | itt | Table 3, Figure 9 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade). | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| complaint_slope_time | T1 | T1 vs C | slope_time | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 13 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of time taken. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |
| contract_grade | T2 | T1 vs C | grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 2, Figure 19 | In Contract Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade). | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| contract_time | T2 | T1 vs C | time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 6, Figure 23 | In Contract Drafting, With GPT-4 versus No GPT-4 on Time taken. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| contract_slope_grade | T2 | T1 vs C | slope_grade | full sample |  | ai_vs_no_ai | itt | Table 3, Figure 10 | In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade). | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| contract_slope_time | T2 | T1 vs C | slope_time | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 14 | In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of time taken. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |
| handbook_grade | T3 | T1 vs C | grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 3, Figure 20 | In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade). | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| handbook_time | T3 | T1 vs C | time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 7, Figure 24 | In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Time taken. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| handbook_slope_grade | T3 | T1 vs C | slope_grade | full sample |  | ai_vs_no_ai | itt | Table 3, Figure 11 | In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade). | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| handbook_slope_time | T3 | T1 vs C | slope_time | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 15 | In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Slope of time taken. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |
| memo_grade | T4 | T1 vs C | grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 4, Figure 21 | In Client Memo Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade). | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| memo_time | T4 | T1 vs C | time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 8, Figure 25 | In Client Memo Drafting, With GPT-4 versus No GPT-4 on Time taken. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| memo_slope_grade | T4 | T1 vs C | slope_grade | full sample |  | ai_vs_no_ai | itt | Table 3, Figure 12 | In Client Memo Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade). | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| memo_slope_time | T4 | T1 vs C | slope_time | full sample |  | ai_vs_no_ai | itt | Table 4, Figure 16 | In Client Memo Drafting, With GPT-4 versus No GPT-4 on Slope of time taken. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |

## b. The exhibits as printed

### Numbers stated in the text

- p. 43 ✓ “We recruited upper-level law students rather than laypeople, designed realistic lawyering tasks that took an average of 463.5 minutes (7.725 hours) for participants to complete, and provided several hours of training prior to task completion.” — Average time required for participants to complete the assigned lawyering tasks.
- p. 43 ✓ “All participants completed their tasks in the same order, because we did not want the treatment effect of AI assistance to be confounded with ordering effects—if, for example, we reordered the tasks so that all participants first completed two tasks without AI assistance and then two tasks with assistance, performance improvements might be attributable to increased familiarity with the tasks rather than the AI assistance itself.” — Hypothetical task ordering and AI assistance arms to explain study design choices.
- p. 43 ✓ “Relatedly, we assigned all participants into one of two groups rather than conducting full randomization.” — Number of groups participants were assigned to in the study.
- p. 43 ✓ “We did this because it made the experiment easier to administer and in order to guarantee that each participant completed two tasks with AI assistance and two tasks without.” — Number of tasks each participant completed with and without AI assistance.

## c. The estimates mapped to the estimands

### complaint_grade — In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| complaint_grade_main | main | Table 1, col Diff., row Complaint Drafting | Difference in mean grade with and without GPT-4 |  | 3.14 | 0.59 |  | 3.31 | 0.5 |  | 0.17 | 0.17 | mean_difference | points |  | [-0.03, 0.37] | 0.0862 |  |  |  | p. 26 ✓ “3.14 (0.59) 3.31 (0.50) 0.17 (-0.03, 0.37) 0.0862” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).14” |

*Why complaint_grade_main is the main estimate:* Main table reporting treatment effects on task performance.

### complaint_time — In Complaint Drafting, With GPT-4 versus No GPT-4 on Time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| complaint_time_main | main | Table 2, col Difference, row Complaint Drafting | Difference in mean time with and without GPT-4 |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | -38.77 | -38.77 | mean_difference | minutes |  | [-64.0, -13.36] | 0.0018 |  |  |  | p. 29 ✓ “160.69 (72.38) 122.00 (66.80) -38.77 (-64.00, -13.36) 24.1 0.0018” |  |
| complaint_time_supp | supporting | Table 2, col % Diff., row Complaint Drafting | Percentage difference in mean time with and without GPT-4 |  |  |  |  |  |  |  | 24.1 | 24.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “160.69 (72.38) 122.00 (66.80) -38.77 (-64.00, -13.36) 24.1 0.0018” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).15” |

*Why complaint_time_main is the main estimate:* Main table reporting treatment effects on task time.

### complaint_slope_grade — In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| complaint_slope_grade_main | main | Table 3, col Difference, row Complaint Drafting | Difference in slopes of performance on Task 2 given performance on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | 0.50 | 0.5 | interaction |  |  | [0.2, 0.84] |  |  |  |  | p. 36 ✓ “0.66 (0.35, 0.95) 0.16 (0.00, 0.28) 0.50 (0.20, 0.84)” | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large and statistically significant at the ninety-five percent level.” |

*Why complaint_slope_grade_main is the main estimate:* Main table reporting difference in slopes (interaction effect) for grade.

### complaint_slope_time — In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| complaint_slope_time_main | main | Table 4, col Difference, row Complaint Drafting | Difference in slopes of time on Task 2 given time on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | 0.03 | 0.03 | interaction |  |  | [-0.32, 0.48] |  |  |  |  | p. 40 ✓ “0.63 (0.39, 0.90) 0.60 (0.26, 0.88) 0.03 (-0.32, 0.48)” |  |

*Why complaint_slope_time_main is the main estimate:* Main table reporting difference in slopes for time.

### contract_grade — In Contract Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| contract_grade_main | main | Table 1, col Diff., row Contract Drafting | Difference in mean grade with and without GPT-4 |  | 3.0 | 0.56 |  | 3.24 | 0.4 |  | 0.24 | 0.24 | mean_difference | points |  | [0.07, 0.41] | 0.006 |  |  |  | p. 26 ✓ “3.00 (0.56) 3.24 (0.40) 0.24 (0.07, 0.41) 0.0060” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).14” |

*Why contract_grade_main is the main estimate:* Main table reporting treatment effects on task performance.

### contract_time — In Contract Drafting, With GPT-4 versus No GPT-4 on Time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| contract_time_main | main | Table 2, col Difference, row Contract Drafting | Difference in mean time with and without GPT-4 |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | -22.40 | -22.4 | mean_difference | minutes |  | [-33.71, -10.91] | 0.0 |  |  |  | p. 29 ✓ “69.72 (32.00) 47.59 (31.09) -22.40 (-33.71, -10.91) 32.1 0.0000” |  |
| contract_time_supp | supporting | Table 2, col % Diff., row Contract Drafting | Percentage difference in mean time with and without GPT-4 |  |  |  |  |  |  |  | 32.1 | 32.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “69.72 (32.00) 47.59 (31.09) -22.40 (-33.71, -10.91) 32.1 0.0000” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).15” |

*Why contract_time_main is the main estimate:* Main table reporting treatment effects on task time.

### contract_slope_grade — In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| contract_slope_grade_main | main | Table 3, col Difference, row Contract Drafting | Difference in slopes of performance on Task 2 given performance on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | 0.37 | 0.37 | interaction |  |  | [0.22, 0.74] |  |  |  |  | p. 36 ✓ “0.56 (0.33, 0.80) 0.19 (-0.06, 0.20) 0.37 (0.22, 0.74)” | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large and statistically significant at the ninety-five percent level.” |

*Why contract_slope_grade_main is the main estimate:* Main table reporting difference in slopes (interaction effect) for grade.

### contract_slope_time — In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| contract_slope_time_main | main | Table 4, col Difference, row Contract Drafting | Difference in slopes of time on Task 2 given time on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | 0.34 | 0.34 | interaction |  |  | [-0.08, 0.68] |  |  |  |  | p. 40 ✓ “0.74 (0.52, 0.96) 0.40 (0.12, 0.75) 0.34 (-0.08, 0.68)” |  |

*Why contract_slope_time_main is the main estimate:* Main table reporting difference in slopes for time.

### handbook_grade — In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| handbook_grade_main | main | Table 1, col Diff., row Employee Handbook | Difference in mean grade with and without GPT-4 |  | 3.2 | 0.41 |  | 3.26 | 0.39 |  | 0.07 | 0.07 | mean_difference | points |  | [-0.07, 0.21] | 0.3532 |  |  |  | p. 26 ✓ “3.20 (0.41) 3.26 (0.39) 0.07 (-0.07, 0.21) 0.3532” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).14” |

*Why handbook_grade_main is the main estimate:* Main table reporting treatment effects on task performance.

### handbook_time — In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| handbook_time_main | main | Table 2, col Difference, row Employee Handbook | Difference in mean time with and without GPT-4 |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | -7.84 | -7.84 | mean_difference | minutes |  | [-12.03, -3.74] | 0.0 |  |  |  | p. 29 ✓ “37.24 (9.55) 29.41 (13.42) -7.84 (-12.03, -3.74) 21.1 0.0000” |  |
| handbook_time_supp | supporting | Table 2, col % Diff., row Employee Handbook | Percentage difference in mean time with and without GPT-4 |  |  |  |  |  |  |  | 21.1 | 21.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “37.24 (9.55) 29.41 (13.42) -7.84 (-12.03, -3.74) 21.1 0.0000” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).15” |

*Why handbook_time_main is the main estimate:* Main table reporting treatment effects on task time.

### handbook_slope_grade — In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| handbook_slope_grade_main | main | Table 3, col Difference, row Employee Handbook | Difference in slopes of performance on Task 2 given performance on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | -0.05 | -0.05 | interaction |  |  | [-0.33, 0.13] |  |  |  |  | p. 36 ✓ “0.01 (-0.21, 0.19) 0.06 (-0.03, 0.21) -0.05 (-0.33, 0.13)” |  |

*Why handbook_slope_grade_main is the main estimate:* Main table reporting difference in slopes (interaction effect) for grade.

### handbook_slope_time — In Employee Handbook Drafting, With GPT-4 versus No GPT-4 on Slope of time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| handbook_slope_time_main | main | Table 4, col Difference, row Employee Handbook | Difference in slopes of time on Task 2 given time on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | -0.06 | -0.06 | interaction |  |  | [-0.3, 0.71] |  |  |  |  | p. 40 ✓ “0.28 (0.05, 1.03) 0.34 (0.16, 0.45) -0.06 (-0.30, 0.71)” |  |

*Why handbook_slope_time_main is the main estimate:* Main table reporting difference in slopes for time.

### memo_grade — In Client Memo Drafting, With GPT-4 versus No GPT-4 on Average Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| memo_grade_main | main | Table 1, col Diff., row Client Memo | Difference in mean grade with and without GPT-4 |  | 2.92 | 0.69 |  | 2.85 | 0.76 |  | -0.07 | -0.07 | mean_difference | points |  | [-0.34, 0.18] | 0.598 |  |  |  | p. 26 ✓ “2.92 (0.69) 2.85 (0.76) -0.07 (-0.34, 0.18) 0.5980” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).14” |

*Why memo_grade_main is the main estimate:* Main table reporting treatment effects on task performance.

### memo_time — In Client Memo Drafting, With GPT-4 versus No GPT-4 on Time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| memo_time_main | main | Table 2, col Difference, row Client Memo | Difference in mean time with and without GPT-4 |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | -28.75 | -28.75 | mean_difference | minutes |  | [-52.59, -5.05] | 0.0152 |  |  |  | p. 29 ✓ “244.41 (58.03) 215.69 (72.96) -28.75 (-52.59, -5.05) 11.8 0.0152” |  |
| memo_time_supp | supporting | Table 2, col % Diff., row Client Memo | Percentage difference in mean time with and without GPT-4 |  |  |  |  |  |  |  | 11.8 | 11.8 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “244.41 (58.03) 215.69 (72.96) -28.75 (-52.59, -5.05) 11.8 0.0152” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).15” |

*Why memo_time_main is the main estimate:* Main table reporting treatment effects on task time.

### memo_slope_grade — In Client Memo Drafting, With GPT-4 versus No GPT-4 on Slope of performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| memo_slope_grade_main | main | Table 3, col Difference, row Client Memo | Difference in slopes of performance on Task 2 given performance on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | 0.01 | 0.01 | interaction |  |  | [-1.16, 0.06] |  |  |  |  | p. 36 ✓ “0.29 (-0.64, 0.48) 0.25 (0.25, 0.75) 0.01 (-1.16, 0.06)” |  |

*Why memo_slope_grade_main is the main estimate:* Main table reporting difference in slopes (interaction effect) for grade.

### memo_slope_time — In Client Memo Drafting, With GPT-4 versus No GPT-4 on Slope of time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| memo_slope_time_main | main | Table 4, col Difference, row Client Memo | Difference in slopes of time on Task 2 given time on Task 1, with and without GPT-4 |  |  |  |  |  |  |  | 0.03 | 0.03 | interaction |  |  | [-0.22, 0.31] |  |  |  |  | p. 40 ✓ “0.32 (0.07, 0.58) 0.29 (0.18, 0.38) 0.03 (-0.22, 0.31)” |  |

*Why memo_slope_time_main is the main estimate:* Main table reporting difference in slopes for time.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "online_rct" (p. 22 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "across_person" (p. 24 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2023 (p. 22 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 22 ✓) |
| period_end_month | 8 |
| sample_size | 59 (p. 22 ✓) |
| preregistered | "yes" (p. 25 ✓) |
| incentivized | "no" (p. 24 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study assigned 59 students across two groups to complete 4 tasks each, but the AI conditions varied such that different groups got AI for different tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Complaint Drafting" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks without access to GPT-4 or any other AI." (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With GPT-4" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks with access to GPT-4." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Contract Drafting" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks without access to GPT-4 or any other AI." (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With GPT-4" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks with access to GPT-4." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Employee Handbook Drafting" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks without access to GPT-4 or any other AI." (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With GPT-4" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks with access to GPT-4." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Client Memo Drafting" |
| task_label | "advising_recommending" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks without access to GPT-4 or any other AI." (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With GPT-4" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students at the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 59 (p. 22 ✓) |
| arm_description | "Completed tasks with access to GPT-4." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

## The assembled record and its checks

4 task(s), 8 arm(s), 36 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 198/198.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average Performance (Grade) | full sample |  | reference | ✓ |  | 3.14 | 0.59 |  |  |  | Table 1, col Diff., row Complaint Drafting |
| T1 | T1 | C | Average Performance (Grade) | full sample |  | main | ✓ |  | 3.31 | 0.5 | 0.17 |  | 0.0862 | Table 1, col Diff., row Complaint Drafting |
| T1 | C |  | Time taken | full sample |  | reference | ✓ |  | 160.69 | 72.38 |  |  |  | Table 2, col Difference, row Complaint Drafting |
| T1 | T1 | C | Time taken | full sample |  | main | ✓ |  | 122.0 | 66.8 | -38.77 |  | 0.0018 | Table 2, col Difference, row Complaint Drafting |
| T1 | T1 | C | Time taken | full sample |  | supporting |  |  |  |  | 24.1 |  |  | Table 2, col % Diff., row Complaint Drafting |
| T1 | C |  | Slope of performance (Grade) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference, row Complaint Drafting |
| T1 | T1 | C | Slope of performance (Grade) | full sample |  | main | ✓ |  |  |  | 0.50 |  |  | Table 3, col Difference, row Complaint Drafting |
| T1 | C |  | Slope of time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference, row Complaint Drafting |
| T1 | T1 | C | Slope of time taken | full sample |  | main | ✓ |  |  |  | 0.03 |  |  | Table 4, col Difference, row Complaint Drafting |
| T2 | C |  | Average Performance (Grade) | full sample |  | reference | ✓ |  | 3.0 | 0.56 |  |  |  | Table 1, col Diff., row Contract Drafting |
| T2 | T1 | C | Average Performance (Grade) | full sample |  | main | ✓ |  | 3.24 | 0.4 | 0.24 |  | 0.006 | Table 1, col Diff., row Contract Drafting |
| T2 | C |  | Time taken | full sample |  | reference | ✓ |  | 69.72 | 32.0 |  |  |  | Table 2, col Difference, row Contract Drafting |
| T2 | T1 | C | Time taken | full sample |  | main | ✓ |  | 47.59 | 31.09 | -22.40 |  | 0.0 | Table 2, col Difference, row Contract Drafting |
| T2 | T1 | C | Time taken | full sample |  | supporting |  |  |  |  | 32.1 |  |  | Table 2, col % Diff., row Contract Drafting |
| T2 | C |  | Slope of performance (Grade) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference, row Contract Drafting |
| T2 | T1 | C | Slope of performance (Grade) | full sample |  | main | ✓ |  |  |  | 0.37 |  |  | Table 3, col Difference, row Contract Drafting |
| T2 | C |  | Slope of time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference, row Contract Drafting |
| T2 | T1 | C | Slope of time taken | full sample |  | main | ✓ |  |  |  | 0.34 |  |  | Table 4, col Difference, row Contract Drafting |
| T3 | C |  | Average Performance (Grade) | full sample |  | reference | ✓ |  | 3.2 | 0.41 |  |  |  | Table 1, col Diff., row Employee Handbook |
| T3 | T1 | C | Average Performance (Grade) | full sample |  | main | ✓ |  | 3.26 | 0.39 | 0.07 |  | 0.3532 | Table 1, col Diff., row Employee Handbook |
| T3 | C |  | Time taken | full sample |  | reference | ✓ |  | 37.24 | 9.55 |  |  |  | Table 2, col Difference, row Employee Handbook |
| T3 | T1 | C | Time taken | full sample |  | main | ✓ |  | 29.41 | 13.42 | -7.84 |  | 0.0 | Table 2, col Difference, row Employee Handbook |
| T3 | T1 | C | Time taken | full sample |  | supporting |  |  |  |  | 21.1 |  |  | Table 2, col % Diff., row Employee Handbook |
| T3 | C |  | Slope of performance (Grade) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference, row Employee Handbook |
| T3 | T1 | C | Slope of performance (Grade) | full sample |  | main | ✓ |  |  |  | -0.05 |  |  | Table 3, col Difference, row Employee Handbook |
| T3 | C |  | Slope of time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference, row Employee Handbook |
| T3 | T1 | C | Slope of time taken | full sample |  | main | ✓ |  |  |  | -0.06 |  |  | Table 4, col Difference, row Employee Handbook |
| T4 | C |  | Average Performance (Grade) | full sample |  | reference | ✓ |  | 2.92 | 0.69 |  |  |  | Table 1, col Diff., row Client Memo |
| T4 | T1 | C | Average Performance (Grade) | full sample |  | main | ✓ |  | 2.85 | 0.76 | -0.07 |  | 0.598 | Table 1, col Diff., row Client Memo |
| T4 | C |  | Time taken | full sample |  | reference | ✓ |  | 244.41 | 58.03 |  |  |  | Table 2, col Difference, row Client Memo |
| T4 | T1 | C | Time taken | full sample |  | main | ✓ |  | 215.69 | 72.96 | -28.75 |  | 0.0152 | Table 2, col Difference, row Client Memo |
| T4 | T1 | C | Time taken | full sample |  | supporting |  |  |  |  | 11.8 |  |  | Table 2, col % Diff., row Client Memo |
| T4 | C |  | Slope of performance (Grade) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference, row Client Memo |
| T4 | T1 | C | Slope of performance (Grade) | full sample |  | main | ✓ |  |  |  | 0.01 |  |  | Table 3, col Difference, row Client Memo |
| T4 | C |  | Slope of time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference, row Client Memo |
| T4 | T1 | C | Slope of time taken | full sample |  | main | ✓ |  |  |  | 0.03 |  |  | Table 4, col Difference, row Client Memo |

### Checks: 33 failing, 0 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 59 does not appear in its quote
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[2].arms[0].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[2].arms[1].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[3].arms[0].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[3].arms[1].n_arm` number_not_in_quote: n_arm = 59 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 118 exceeds sample_size 59
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 118 exceeds sample_size 59
- **fail** `tasks[2].arms` n_arm_exceeds_sample: sum of n_arm 118 exceeds sample_size 59
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 118 exceeds sample_size 59
- **fail** `estimates[complaint_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 1', 'panel': None, 'column': 'Diff.', 'row': 'Complaint Drafting', 'page': 26}
- **fail** `estimates[contract_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 1', 'panel': None, 'column': 'Diff.', 'row': 'Contract Drafting', 'page': 26}
- **fail** `estimates[handbook_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 1', 'panel': None, 'column': 'Diff.', 'row': 'Employee Handbook', 'page': 26}
- **fail** `estimates[memo_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 1', 'panel': None, 'column': 'Diff.', 'row': 'Client Memo', 'page': 26}
- **fail** `estimates[complaint_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': 'Difference', 'row': 'Complaint Drafting', 'page': 29}
- **fail** `estimates[complaint_time_supp]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': '% Diff.', 'row': 'Complaint Drafting', 'page': 29}
- **fail** `estimates[contract_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': 'Difference', 'row': 'Contract Drafting', 'page': 29}
- **fail** `estimates[contract_time_supp]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': '% Diff.', 'row': 'Contract Drafting', 'page': 29}
- **fail** `estimates[handbook_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': 'Difference', 'row': 'Employee Handbook', 'page': 29}
- **fail** `estimates[handbook_time_supp]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': '% Diff.', 'row': 'Employee Handbook', 'page': 29}
- **fail** `estimates[memo_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': 'Difference', 'row': 'Client Memo', 'page': 29}
- **fail** `estimates[memo_time_supp]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 2', 'panel': None, 'column': '% Diff.', 'row': 'Client Memo', 'page': 29}
- **fail** `estimates[complaint_slope_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 3', 'panel': None, 'column': 'Difference', 'row': 'Complaint Drafting', 'page': 36}
- **fail** `estimates[contract_slope_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 3', 'panel': None, 'column': 'Difference', 'row': 'Contract Drafting', 'page': 36}
- **fail** `estimates[handbook_slope_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 3', 'panel': None, 'column': 'Difference', 'row': 'Employee Handbook', 'page': 36}
- **fail** `estimates[memo_slope_grade_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 3', 'panel': None, 'column': 'Difference', 'row': 'Client Memo', 'page': 36}
- **fail** `estimates[complaint_slope_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 4', 'panel': None, 'column': 'Difference', 'row': 'Complaint Drafting', 'page': 40}
- **fail** `estimates[contract_slope_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 4', 'panel': None, 'column': 'Difference', 'row': 'Contract Drafting', 'page': 40}
- **fail** `estimates[handbook_slope_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 4', 'panel': None, 'column': 'Difference', 'row': 'Employee Handbook', 'page': 40}
- **fail** `estimates[memo_slope_time_main]` source_exhibit_unknown: source exhibit unknown: {'exhibit': 'Table 4', 'panel': None, 'column': 'Difference', 'row': 'Client Memo', 'page': 40}

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 2 of 2; outcomes 4 of 4
- estimands: 16 in both runs, 0 only here, 0 only in r2
- estimates: 16 stable, 4 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 15/16, arms 64/64
- design cells over 0 runs and the primary: 91 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[4]`: estimate complaint_time_supp: run r2 gives mean_ref=160.69, sd_ref=72.38, mean_treat=122.0, sd_treat=66.8, p_value=0.0018
- `tasks[1].results[4]`: estimate contract_time_supp: run r2 gives mean_ref=69.72, sd_ref=32.0, mean_treat=47.59, sd_treat=31.09, p_value=0.0
- `tasks[2].results[4]`: estimate handbook_time_supp: run r2 gives mean_ref=37.24, sd_ref=9.55, mean_treat=29.41, sd_treat=13.42, p_value=0.0
- `tasks[3].results[4]`: estimate memo_time_supp: run r2 gives mean_ref=244.41, sd_ref=58.03, mean_treat=215.69, sd_treat=72.96, p_value=0.0152
- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('inequality',) (1)
- `tasks[3].task_label`: 'advising_recommending' by 2 of 3 readings; also writing (1)
