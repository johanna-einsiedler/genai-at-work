# Split extraction, a trial — Lawyering in the Age of Artificial Intelligence (95494097f36a)

Four passes run 2026-10-27 23:24 with gemini-3.1-pro-preview, prompt version e70d3eb723+fefeff93b1; 227,625 input and 67,479 output tokens, about $1.26. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Complaint Drafting | Drafting a complaint for a fictional client to be filed in federal court based on provided elements. | Law students | p. 23 ✓ “The first assignment involved drafting a complaint for a fictional client to be filed in federal court on the basis of Section 1983” |
| T2 | Contract Drafting | Drafting a simple contract between a homeowner and a housepainter. | Law students | p. 23 ✓ “The second task required drafting a simple contract between a homeowner and housepainter.” |
| T3 | Employee Handbook | Drafting a short section of an employee handbook regarding employees' rights to pump breastmilk. | Law students | p. 23 ✓ “The third assignment required participants to draft a short section of an employee handbook that explains employees’ rights under federal and state (Minnesota) law to take breaks in order to pump breastmilk” |
| T4 | Client Memo | Drafting a legal memorandum advising a client on a product liability issue regarding warning labels. | Law students | p. 23 ✓ “The fourth and final task involved a fictional client with a potential product liability issue—namely, whether the client should be advised to place a warning label on a product” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4 | yes | no_ai_concurrent | No GPT-4 | Completed the assigned legal task without access to AI. | Law students assigned to the control condition for the specific task |  |  | p. 24 ✓ “each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” |
| T1 | T1, T2, T3, T4 |  |  | With GPT-4 | Completed the assigned legal task with access to GPT-4 clone after training. | Law students assigned to the treatment condition for the specific task |  |  | p. 24 ✓ “each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| o_grade | Average Performance | Grade on 4.0 Scale | up | productivity_quality | performance | output | Blind-graded by a single investigator using a pre-determined grading rubric. | p. 24 ✓ “After all study participants had completed the four tasks in the experiment, we graded all participant work product anonymously, with no knowledge of participant identity or GPA, GPT use, or time spent on task.” |
| o_time | Average Time Taken | Minutes | down | productivity_time | performance | worker | Self-tracked by participant. | p. 23 ✗ “In addition to submitting their work product, each participant was asked to track the time they spent completing each task, and that time allocation was recorded separately” |
| o_slope_grade | Slope of Performance | Slope coefficient | neutral | performance_dispersion | performance | worker | Linear regression slope predicting performance with AI based on baseline performance without AI. | p. 33 ✓ “The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance.” |
| o_slope_time | Slope of Time Taken | Slope coefficient | neutral | performance_dispersion | performance | worker | Linear regression slope predicting time taken with AI based on baseline time without AI. | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task, shown in Figures 13 through 16 below.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_complaint_grade | T1 | T1 vs C | o_grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 1, Figure 18 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Performance. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| e_complaint_time | T1 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 5, Figure 22 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| e_complaint_slope_grade | T1 | T1 vs C | o_slope_grade | full sample |  | interaction | itt | Table 3, Figure 9 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of Performance. | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large and statistically significant” |
| e_complaint_slope_time | T1 | T1 vs C | o_slope_time | full sample |  | interaction | itt | Table 4, Figure 13 | In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of Time Taken. | p. 40 ✓ “Table 4 reflects these results.” |
| e_contract_grade | T2 | T1 vs C | o_grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 2, Figure 19 | In Contract Drafting, With GPT-4 versus No GPT-4 on Average Performance. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| e_contract_time | T2 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 6, Figure 23 | In Contract Drafting, With GPT-4 versus No GPT-4 on Average Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| e_contract_slope_grade | T2 | T1 vs C | o_slope_grade | full sample |  | interaction | itt | Table 3, Figure 10 | In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of Performance. | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large and statistically significant” |
| e_contract_slope_time | T2 | T1 vs C | o_slope_time | full sample |  | interaction | itt | Table 4, Figure 14 | In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of Time Taken. | p. 40 ✓ “Table 4 reflects these results.” |
| e_handbook_grade | T3 | T1 vs C | o_grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 3, Figure 20 | In Employee Handbook, With GPT-4 versus No GPT-4 on Average Performance. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| e_handbook_time | T3 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 7, Figure 24 | In Employee Handbook, With GPT-4 versus No GPT-4 on Average Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| e_handbook_slope_grade | T3 | T1 vs C | o_slope_grade | full sample |  | interaction | itt | Table 3, Figure 11 | In Employee Handbook, With GPT-4 versus No GPT-4 on Slope of Performance. | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large and statistically significant” |
| e_handbook_slope_time | T3 | T1 vs C | o_slope_time | full sample |  | interaction | itt | Table 4, Figure 15 | In Employee Handbook, With GPT-4 versus No GPT-4 on Slope of Time Taken. | p. 40 ✓ “Table 4 reflects these results.” |
| e_memo_grade | T4 | T1 vs C | o_grade | full sample |  | ai_vs_no_ai | itt | Table 1, Figure 4, Figure 21 | In Client Memo, With GPT-4 versus No GPT-4 on Average Performance. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| e_memo_time | T4 | T1 vs C | o_time | full sample |  | ai_vs_no_ai | itt | Table 2, Figure 8, Figure 25 | In Client Memo, With GPT-4 versus No GPT-4 on Average Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| e_memo_slope_grade | T4 | T1 vs C | o_slope_grade | full sample |  | interaction | itt | Table 3, Figure 12 | In Client Memo, With GPT-4 versus No GPT-4 on Slope of Performance. | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large and statistically significant” |
| e_memo_slope_time | T4 | T1 vs C | o_slope_time | full sample |  | interaction | itt | Table 4, Figure 16 | In Client Memo, With GPT-4 versus No GPT-4 on Slope of Time Taken. | p. 40 ✓ “Table 4 reflects these results.” |

## b. The exhibits as printed

### Table 1 (p. 26) — Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)

Cells found on the page: 28/28 (table_cells).

| Task | No GPT-4 (Std. Dev.) | With GPT-4 (Std. Dev.) | Diff. (95% CI) | p-value |
|---|---|---|---|---|
| Complaint Drafting | 3.14 | 3.31 | 0.17 | 0.0862 |
| Complaint Drafting (SE) | (0.59) | (0.50) | (-0.03, 0.37) |  |
| Contract Drafting | 3.00 | 3.24 | 0.24 | 0.0060 |
| Contract Drafting (SE) | (0.56) | (0.40) | (0.07, 0.41) |  |
| Employee Handbook | 3.20 | 3.26 | 0.07 | 0.3532 |
| Employee Handbook (SE) | (0.41) | (0.39) | (-0.07, 0.21) |  |
| Client Memo | 2.92 | 2.85 | -0.07 | 0.5980 |
| Client Memo (SE) | (0.69) | (0.76) | (-0.34, 0.18) |  |

### Table 2 (p. 29) — Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)

Cells found on the page: 32/32 (table_cells).

| Task | No GPT-4 (Std. Dev.) | With GPT-4 (Std. Dev.) | Difference (95% CI) | % Diff. | p-value |
|---|---|---|---|---|---|
| Complaint Drafting | 160.69 | 122.00 | -38.77 | 24.1 | 0.0018 |
| Complaint Drafting (SE) | (72.38) | (66.80) | (-64.00, -13.36) |  |  |
| Contract Drafting | 69.72 | 47.59 | -22.40 | 32.1 | 0.0000 |
| Contract Drafting (SE) | (32.00) | (31.09) | (-33.71, -10.91) |  |  |
| Employee Handbook | 37.24 | 29.41 | -7.84 | 21.1 | 0.0000 |
| Employee Handbook (SE) | (9.55) | (13.42) | (-12.03, -3.74) |  |  |
| Client Memo | 244.41 | 215.69 | -28.75 | 11.8 | 0.0152 |
| Client Memo (SE) | (58.03) | (72.96) | (-52.59, -5.05) |  |  |

### Table 3 (p. 36) — Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)

Cells found on the page: 24/24 (table_cells).

| Task | No GPT (95% CI) | With GPT (95% CI) | Difference (95% CI) |
|---|---|---|---|
| Complaint Drafting | 0.66 | 0.16 | 0.50 |
| Complaint Drafting (SE) | (0.35, 0.95) | (0.00, 0.28) | (0.20, 0.84) |
| Contract Drafting | 0.56 | 0.19 | 0.37 |
| Contract Drafting (SE) | (0.33, 0.80) | (-0.06, 0.20) | (0.22, 0.74) |
| Employee Handbook | 0.01 | 0.06 | -0.05 |
| Employee Handbook (SE) | (-0.21, 0.19) | (-0.03, 0.21) | (-0.33, 0.13) |
| Client Memo | 0.29 | 0.25 | 0.01 |
| Client Memo (SE) | (-0.64, 0.48) | (0.25, 0.75) | (-1.16, 0.06) |

### Table 4 (p. 40) — Table 4: Slope of GPT-4 on Performance (Grade)

Cells found on the page: 24/24 (table_cells).

| Task | No GPT (95% CI) | With GPT (95% CI) | Difference (95% CI) |
|---|---|---|---|
| Complaint Drafting | 0.63 | 0.60 | 0.03 |
| Complaint Drafting (SE) | (0.39, 0.90) | (0.26, 0.88) | (-0.32, 0.48) |
| Contract Drafting | 0.74 | 0.40 | 0.34 |
| Contract Drafting (SE) | (0.52, 0.96) | (0.12, 0.75) | (-0.08, 0.68) |
| Employee Handbook | 0.28 | 0.34 | -0.06 |
| Employee Handbook (SE) | (0.05, 1.03) | (0.16, 0.45) | (-0.30, 0.71) |
| Client Memo | 0.32 | 0.29 | 0.03 |
| Client Memo (SE) | (0.07, 0.58) | (0.18, 0.38) | (-0.22, 0.31) |

### Table 5 (p. 44) — Table 5: Group A and Group B Individual Characteristics

Cells found on the page: 14/14 (table_cells).

|  | Group A | Group B | Diff. (95% CI) |
|---|---|---|---|
| Class Year | 2024.38 | 2024.52 | 0.14 |
| Class Year (SE) | (0.68) | (0.69) | (-0.48, 0.21) |
| 1L Fall GPA | 3.35 | 3.34 | 0.01 |
| 1L Fall GPA (SE) | (0.36) | (0.35) | (-0.17, 0.19) |

### Figure 1 (p. 27) — Figure 1: Quality Distributions with and Without AI—Complaint Drafting

Density plot of distributions.

### Figure 2 (p. 27) — Figure 2: Quality Distributions with and Without AI—Contract Drafting

Density plot of distributions.

### Figure 3 (p. 28) — Figure 3: Quality Distributions with and Without AI—Employee Handbook

Density plot of distributions.

### Figure 4 (p. 28) — Figure 4: Quality Distributions with and Without AI—Client Memo

Density plot of distributions.

### Figure 5 (p. 30) — Figure 5: Time Distributions with and Without AI—Complaint Drafting

Density plot of distributions.

### Figure 6 (p. 31) — Figure 6: Time Distributions with and Without AI—Contract Drafting

Density plot of distributions.

### Figure 7 (p. 31) — Figure 7: Time Distributions with and Without AI—Employee Handbook

Density plot of distributions.

### Figure 8 (p. 32) — Figure 8: Time Distributions with and Without AI—Client Memo

Density plot of distributions.

### Figure 9 (p. 34) — Figure 9: Task 1 vs. Task 2 Grades—Complaint Drafting

Scatter plot with fitted lines.

### Figure 10 (p. 34) — Figure 10: Task 1 vs. Task 2 Grades—Contract Drafting

Scatter plot with fitted lines.

### Figure 11 (p. 35) — Figure 11: Task 1 vs. Task 2 Grades—Employee Handbook

Scatter plot with fitted lines.

### Figure 12 (p. 35) — Figure 12: Task 1 vs. Task 2 Grades—Client Memo

Scatter plot with fitted lines.

### Figure 13 (p. 37) — Figure 13: Task 1 vs. Task 2 Time—Complaint Drafting

Scatter plot with fitted lines.

### Figure 14 (p. 38) — Figure 14: Task 1 vs. Task 2 Time—Contract Drafting

Scatter plot with fitted lines.

### Figure 15 (p. 38) — Figure 15: Task 1 vs. Task 2 Time—Employee Handbook

Scatter plot with fitted lines.

### Figure 16 (p. 39) — Figure 16: Task 1 vs. Task 2 Time—Client Memo

Scatter plot with fitted lines.

### Figure 17 (p. 41) — Figure 17: Survey Results by Question

Survey results chart.

### Figure 18 (p. 69) — Figure 18: Difference in Grade with Access to AI—Complaint Drafting

Density plot of bootstrapped differences.

### Figure 19 (p. 70) — Figure 19: Difference in Grade with Access to AI—Contract Drafting

Density plot of bootstrapped differences.

### Figure 20 (p. 70) — Figure 20: Difference in Grade with Access to AI—Employee Handbook

Density plot of bootstrapped differences.

### Figure 21 (p. 71) — Figure 21: Difference in Grade with Access to AI—Client Memo

Density plot of bootstrapped differences.

### Figure 22 (p. 71) — Figure 22: Difference in Time Taken with Access to AI—Complaint Drafting

Density plot of bootstrapped differences.

### Figure 23 (p. 72) — Figure 23: Difference in Time Taken with Access to AI—Contract Drafting

Density plot of bootstrapped differences.

### Figure 24 (p. 72) — Figure 24: Difference in Time Taken with Access to AI—Employee Handbook

Density plot of bootstrapped differences.

### Figure 25 (p. 73) — Figure 25: Difference in Time Taken with Access to AI—Client Memo

Density plot of bootstrapped differences.

### Numbers stated in the text

- p. 7 ✓ “To do so, we randomly assigned sixty students at the University of Minnesota Law School to complete four separate legal tasks (resulting in 240 total task completions), either with or without the assistance of the most advanced general-purpose generative AI tool then available, GPT-4.” — Study sample size and number of tasks
- p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” — AI effect on task grades
- p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” — AI effect on time taken
- p. 16 ✓ “One study found that GPT-4 alone performed in the ninetieth percentile on the Uniform Bar Examination (although scholars have subsequently raised methodological doubts about this claim).” — AI performance in prior study
- p. 17 ✓ “Tax scholars have tested GPT-4’s ability to answer questions about federal tax law, generally finding low accuracy with basic prompting to 70%–90% accuracy with significant human assistance (particularly prompting with hand-selected correct sources).” — AI accuracy in prior study
- p. 21 ✗ “We initially enrolled the first sixty such volunteers and placed the remaining volunteers on a waitlist.” — Initial sample size
- p. 22 ✓ “Over the duration of the study, twenty-two of the participants dropped out because they were unable to complete the entirety of the experiment; as they did so, we replaced them with new participants from the waitlist to ensure that we achieved roughly the target number of sixty study participants.” — Sample attrition and replacement
- p. 23 ✓ “The maximum time permitted for this task was five hours.” — Maximum time allowed for complaint drafting task
- p. 23 ✓ “Participants were instructed to spend no more than two hours on this task.” — Maximum time allowed for contract drafting task
- p. 23 ✓ “Participants were instructed to limit their work product to a single page and spend no more than one hour on this task.” — Maximum time and page limit for employee handbook task
- p. 23 ✓ “Participants were instructed to spend no more than five hours on this task.” — Maximum time allowed for client memo task
- p. 24 ✓ “The participants were divided between two groups: Group A and Group B.” — Number of study groups
- p. 24 ✓ “Each participant, whether assigned to Group A or Group B, was required to complete all four tasks.” — Number of tasks per participant
- p. 24 ✓ “However, each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” — Task allocation for AI assistance
- p. 24 ✓ “Specifically, Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” — Distribution of AI tasks among groups
- p. 42 ✓ “First, our experiment had a relatively small sample size, with fifty-nine participants each completing four tasks.” — Final study sample size and task count
- p. 42 ✓ “We recruited upper-level law students rather than laypeople, designed realistic lawyering tasks that took an average of 463.5 minutes (7.725 hours) for participants to complete, and provided several hours of training prior to task completion.” — Average time taken to complete tasks
- p. 44 ✓ “The differences have p-values of 0.44 for class year and 0.92 for grade point average and do not suggest any statistically significant differences between the two groups.” — Baseline balance p-values between groups
- p. 44 ✓ “The Kolmogorov-Smirnov statistic for class year was 0.14 ( p = 0.95) and for grade point average was 0.10 (p = 1.00), again not suggesting any difference between the two groups.” — Kolmogorov-Smirnov statistics for baseline balance

## c. The estimates mapped to the estimands

### e_complaint_grade — In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_complaint_grade | main | Table 1, col Diff. (95% CI), row Complaint Drafting | Difference in means |  | 3.14 | 0.59 |  | 3.31 | 0.5 |  | 0.17 | 0.17 | mean_difference | Grade on 4.0 Scale |  | [-0.03, 0.37] | 0.0862 |  |  |  | p. 26 ✓ “Complaint Drafting 3.14 3.31 0.17 0.0862 (0.59) (0.50) (-0.03, 0.37” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why est_complaint_grade is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on task performance.

### e_complaint_time — In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_complaint_time | main | Table 2, col Difference (95% CI), row Complaint Drafting | Difference in means |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | -38.77 | -38.77 | mean_difference | Minutes |  | [-64.0, -13.36] | 0.0018 |  |  |  | p. 29 ✓ “Complaint Drafting 160.69 122.00 -38.77 24.1 0.0018 (72.38) (66.80) (-64.00, -13.36” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why est_complaint_time is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on time taken.

### e_complaint_slope_grade — In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_complaint_slope_grade | main | Table 3, col Difference (95% CI), row Complaint Drafting | Difference in slopes |  |  |  |  |  |  |  | 0.50 | 0.5 | other | Slope coefficient |  | [0.2, 0.84] |  |  |  |  | p. 36 ✓ “Complaint Drafting 0.66 0.16 0.50 (0.35, 0.95) (0.00, 0.28) (0.20, 0.84” |  |

*Why est_complaint_slope_grade is the main estimate:* The table reports the primary differences in the slope of performance.

### e_complaint_slope_time — In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_complaint_slope_time | main | Table 4, col Difference (95% CI), row Complaint Drafting | Difference in slopes |  |  |  |  |  |  |  | 0.03 | 0.03 | other | Slope coefficient |  | [-0.32, 0.48] |  |  |  |  | p. 40 ✓ “Complaint Drafting 0.63 0.60 0.03 (0.39, 0.90) (0.26, 0.88) (-0.32, 0.48” |  |

*Why est_complaint_slope_time is the main estimate:* The table reports differences in slopes for time taken.

### e_contract_grade — In Contract Drafting, With GPT-4 versus No GPT-4 on Average Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_contract_grade | main | Table 1, col Diff. (95% CI), row Contract Drafting | Difference in means |  | 3.0 | 0.56 |  | 3.24 | 0.4 |  | 0.24 | 0.24 | mean_difference | Grade on 4.0 Scale |  | [0.07, 0.41] | 0.006 |  |  |  | p. 26 ✓ “Contract Drafting 3.00 3.24 0.24 0.0060 (0.56) (0.40) (0.07, 0.41” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why est_contract_grade is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on task performance.

### e_contract_time — In Contract Drafting, With GPT-4 versus No GPT-4 on Average Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_contract_time | main | Table 2, col Difference (95% CI), row Contract Drafting | Difference in means |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | -22.40 | -22.4 | mean_difference | Minutes |  | [-33.71, -10.91] | 0.0 |  |  |  | p. 29 ✓ “Contract Drafting 69.72 47.59 -22.40 32.1 0.0000 (32.00) (31.09) (-33.71, -10.91” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why est_contract_time is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on time taken.

### e_contract_slope_grade — In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_contract_slope_grade | main | Table 3, col Difference (95% CI), row Contract Drafting | Difference in slopes |  |  |  |  |  |  |  | 0.37 | 0.37 | other | Slope coefficient |  | [0.22, 0.74] |  |  |  |  | p. 36 ✓ “Contract Drafting 0.56 0.19 0.37 (0.33, 0.80) (-0.06, 0.20) (0.22, 0.74” |  |

*Why est_contract_slope_grade is the main estimate:* The table reports the primary differences in the slope of performance.

### e_contract_slope_time — In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_contract_slope_time | main | Table 4, col Difference (95% CI), row Contract Drafting | Difference in slopes |  |  |  |  |  |  |  | 0.34 | 0.34 | other | Slope coefficient |  | [-0.08, 0.68] |  |  |  |  | p. 40 ✓ “Contract Drafting 0.74 0.40 0.34 (0.52, 0.96) (0.12, 0.75) (-0.08, 0.68” |  |

*Why est_contract_slope_time is the main estimate:* The table reports differences in slopes for time taken.

### e_handbook_grade — In Employee Handbook, With GPT-4 versus No GPT-4 on Average Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_handbook_grade | main | Table 1, col Diff. (95% CI), row Employee Handbook | Difference in means |  | 3.2 | 0.41 |  | 3.26 | 0.39 |  | 0.07 | 0.07 | mean_difference | Grade on 4.0 Scale |  | [-0.07, 0.21] | 0.3532 |  |  |  | p. 26 ✓ “Employee Handbook 3.20 3.26 0.07 0.3532 (0.41) (0.39) (-0.07, 0.21” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why est_handbook_grade is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on task performance.

### e_handbook_time — In Employee Handbook, With GPT-4 versus No GPT-4 on Average Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_handbook_time | main | Table 2, col Difference (95% CI), row Employee Handbook | Difference in means |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | -7.84 | -7.84 | mean_difference | Minutes |  | [-12.03, -3.74] | 0.0 |  |  |  | p. 29 ✓ “Employee Handbook 37.24 29.41 -7.84 21.1 0.0000 (9.55) (13.42) (-12.03, -3.74” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why est_handbook_time is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on time taken.

### e_handbook_slope_grade — In Employee Handbook, With GPT-4 versus No GPT-4 on Slope of Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_handbook_slope_grade | main | Table 3, col Difference (95% CI), row Employee Handbook | Difference in slopes |  |  |  |  |  |  |  | -0.05 | -0.05 | other | Slope coefficient |  | [-0.33, 0.13] |  |  |  |  | p. 36 ✓ “Employee Handbook 0.01 0.06 -0.05 (-0.21, 0.19) (-0.03, 0.21) (-0.33, 0.13” |  |

*Why est_handbook_slope_grade is the main estimate:* The table reports the primary differences in the slope of performance.

### e_handbook_slope_time — In Employee Handbook, With GPT-4 versus No GPT-4 on Slope of Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_handbook_slope_time | main | Table 4, col Difference (95% CI), row Employee Handbook | Difference in slopes |  |  |  |  |  |  |  | -0.06 | -0.06 | other | Slope coefficient |  | [-0.3, 0.71] |  |  |  |  | p. 40 ✓ “Employee Handbook 0.28 0.34 -0.06 (0.05, 1.03) (0.16, 0.45) (-0.30, 0.71” |  |

*Why est_handbook_slope_time is the main estimate:* The table reports differences in slopes for time taken.

### e_memo_grade — In Client Memo, With GPT-4 versus No GPT-4 on Average Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_memo_grade | main | Table 1, col Diff. (95% CI), row Client Memo | Difference in means |  | 2.92 | 0.69 |  | 2.85 | 0.76 |  | -0.07 | -0.07 | mean_difference | Grade on 4.0 Scale |  | [-0.34, 0.18] | 0.598 |  |  |  | p. 26 ✓ “Client Memo 2.92 2.85 -0.07 0.5980 (0.69) (0.76) (-0.34, 0.18” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why est_memo_grade is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on task performance.

### e_memo_time — In Client Memo, With GPT-4 versus No GPT-4 on Average Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_memo_time | main | Table 2, col Difference (95% CI), row Client Memo | Difference in means |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | -28.75 | -28.75 | mean_difference | Minutes |  | [-52.59, -5.05] | 0.0152 |  |  |  | p. 29 ✓ “Client Memo 244.41 215.69 -28.75 11.8 0.0152 (58.03) (72.96) (-52.59, -5.05” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why est_memo_time is the main estimate:* This is the primary exhibit the authors use to report the effect of GPT-4 access on time taken.

### e_memo_slope_grade — In Client Memo, With GPT-4 versus No GPT-4 on Slope of Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_memo_slope_grade | main | Table 3, col Difference (95% CI), row Client Memo | Difference in slopes |  |  |  |  |  |  |  | 0.01 | 0.01 | other | Slope coefficient |  | [-1.16, 0.06] |  |  |  |  | p. 36 ✓ “Client Memo 0.29 0.25 0.01 (-0.64, 0.48) (0.25, 0.75) (-1.16, 0.06” |  |

*Why est_memo_slope_grade is the main estimate:* The table reports the primary differences in the slope of performance.

### e_memo_slope_time — In Client Memo, With GPT-4 versus No GPT-4 on Slope of Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_memo_slope_time | main | Table 4, col Difference (95% CI), row Client Memo | Difference in slopes |  |  |  |  |  |  |  | 0.03 | 0.03 | other | Slope coefficient |  | [-0.22, 0.31] |  |  |  |  | p. 40 ✓ “Client Memo 0.32 0.29 0.03 (0.07, 0.58) (0.18, 0.38) (-0.22, 0.31” |  |

*Why est_memo_slope_time is the main estimate:* The table reports differences in slopes for time taken.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Row 'Class Year', Column 'Diff. (95% CI)': Baseline balance between Group A and Group B
- Table 5, Row '1L Fall GPA', Column 'Diff. (95% CI)': Baseline balance between Group A and Group B

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 22 ✓) |
| research_design | "online_rct" (p. 22 ✓) |
| experimental_design | "across_person" (p. 24 ✓) |
| unit_of_analysis | "individual" (p. 24 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2023 (p. 22 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 22 ✓) |
| period_end_month | 8 |
| sample_size | 59 (p. 22 ✓) |
| preregistered | "yes" (p. 25 ✓) |
| incentivized | "no" (p. 24 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "59 law students completed four lawyering tasks. Participants were divided into two groups, each using GPT-4 for two tasks and the control condition for two tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Complaint Drafting" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Drafting a complaint based on provided memo and legal elements." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task without access to AI." (p. 24 ✓) |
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
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task with access to GPT-4 clone after training." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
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
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task without access to AI." (p. 24 ✓) |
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
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task with access to GPT-4 clone after training." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Employee Handbook" |
| task_label | "writing" (p. 7 ✓) |
| soc_major_group | "23" (p. 7 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task without access to AI." (p. 24 ✓) |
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
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task with access to GPT-4 clone after training." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Client Memo" |
| task_label | "advising_recommending" (p. 7 ✗) |
| soc_major_group | "23" (p. 7 ✗) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No GPT-4" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task without access to AI." (p. 24 ✓) |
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
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed the assigned legal task with access to GPT-4 clone after training." (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

## The assembled record and its checks

4 task(s), 8 arm(s), 32 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 186/188.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average Performance | full sample |  | reference | ✓ |  | 3.14 | 0.59 |  |  |  | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T1 | T1 | C | Average Performance | full sample |  | main | ✓ |  | 3.31 | 0.5 | 0.17 |  | 0.0862 | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T1 | C |  | Average Time Taken | full sample |  | reference | ✓ |  | 160.69 | 72.38 |  |  |  | Table 2, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Average Time Taken | full sample |  | main | ✓ |  | 122.0 | 66.8 | -38.77 |  | 0.0018 | Table 2, col Difference (95% CI), row Complaint Drafting |
| T1 | C |  | Slope of Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Slope of Performance | full sample |  | main | ✓ |  |  |  | 0.50 |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T1 | C |  | Slope of Time Taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Slope of Time Taken | full sample |  | main | ✓ |  |  |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T2 | C |  | Average Performance | full sample |  | reference | ✓ |  | 3.0 | 0.56 |  |  |  | Table 1, col Diff. (95% CI), row Contract Drafting |
| T2 | T1 | C | Average Performance | full sample |  | main | ✓ |  | 3.24 | 0.4 | 0.24 |  | 0.006 | Table 1, col Diff. (95% CI), row Contract Drafting |
| T2 | C |  | Average Time Taken | full sample |  | reference | ✓ |  | 69.72 | 32.0 |  |  |  | Table 2, col Difference (95% CI), row Contract Drafting |
| T2 | T1 | C | Average Time Taken | full sample |  | main | ✓ |  | 47.59 | 31.09 | -22.40 |  | 0.0 | Table 2, col Difference (95% CI), row Contract Drafting |
| T2 | C |  | Slope of Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T2 | T1 | C | Slope of Performance | full sample |  | main | ✓ |  |  |  | 0.37 |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T2 | C |  | Slope of Time Taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T2 | T1 | C | Slope of Time Taken | full sample |  | main | ✓ |  |  |  | 0.34 |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T3 | C |  | Average Performance | full sample |  | reference | ✓ |  | 3.2 | 0.41 |  |  |  | Table 1, col Diff. (95% CI), row Employee Handbook |
| T3 | T1 | C | Average Performance | full sample |  | main | ✓ |  | 3.26 | 0.39 | 0.07 |  | 0.3532 | Table 1, col Diff. (95% CI), row Employee Handbook |
| T3 | C |  | Average Time Taken | full sample |  | reference | ✓ |  | 37.24 | 9.55 |  |  |  | Table 2, col Difference (95% CI), row Employee Handbook |
| T3 | T1 | C | Average Time Taken | full sample |  | main | ✓ |  | 29.41 | 13.42 | -7.84 |  | 0.0 | Table 2, col Difference (95% CI), row Employee Handbook |
| T3 | C |  | Slope of Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T3 | T1 | C | Slope of Performance | full sample |  | main | ✓ |  |  |  | -0.05 |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T3 | C |  | Slope of Time Taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T3 | T1 | C | Slope of Time Taken | full sample |  | main | ✓ |  |  |  | -0.06 |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T4 | C |  | Average Performance | full sample |  | reference | ✓ |  | 2.92 | 0.69 |  |  |  | Table 1, col Diff. (95% CI), row Client Memo |
| T4 | T1 | C | Average Performance | full sample |  | main | ✓ |  | 2.85 | 0.76 | -0.07 |  | 0.598 | Table 1, col Diff. (95% CI), row Client Memo |
| T4 | C |  | Average Time Taken | full sample |  | reference | ✓ |  | 244.41 | 58.03 |  |  |  | Table 2, col Difference (95% CI), row Client Memo |
| T4 | T1 | C | Average Time Taken | full sample |  | main | ✓ |  | 215.69 | 72.96 | -28.75 |  | 0.0152 | Table 2, col Difference (95% CI), row Client Memo |
| T4 | C |  | Slope of Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T4 | T1 | C | Slope of Performance | full sample |  | main | ✓ |  |  |  | 0.01 |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T4 | C |  | Slope of Time Taken | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Difference (95% CI), row Client Memo |
| T4 | T1 | C | Slope of Time Taken | full sample |  | main | ✓ |  |  |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Client Memo |

### Checks: 3 failing, 8 warnings

- **fail** `tasks[3].task_label` quote_not_found: quote not found in the PDF text (p. 7): "drafting a legal memorandum advising a client"
- **fail** `tasks[3].soc_major_group` quote_not_found: quote not found in the PDF text (p. 7): "drafting a legal memorandum advising a client"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 59 does not appear in its quote
- **warn** `tasks[0].results[5].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[7].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[1].results[5].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[1].results[7].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[2].results[5].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[2].results[7].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[3].results[5].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[3].results[7].effect_type` other_without_term: effect_type is other without a proposed term
