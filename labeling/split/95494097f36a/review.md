# Split extraction, a trial — Lawyering in the Age of Artificial Intelligence (95494097f36a)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 183,303 input and 75,655 output tokens, about $1.27. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Demographics Collection | Gathering basic information about study participants | Law students | p. 22 ✓ “During the enrollment process, we gathered basic information about study participants” |
| T2 | Complaint Drafting | Drafting a complaint for a fictional client to be filed in federal court | Law students | p. 23 ✓ “The first assignment involved drafting a complaint for a fictional client to be filed in federal court” |
| T3 | Contract Drafting | Drafting a simple contract between a homeowner and housepainter. | Law students | p. 23 ✓ “The second task required drafting a simple contract between a homeowner and housepainter.” |
| T4 | Employee Handbook | Drafting a section of an employee handbook regarding breastmilk pumping rights. | Law students | p. 23 ✓ “The third assignment required participants to draft a short section of an employee handbook that explains employees’ rights under federal and state (Minnesota) law to take breaks in order to pump breastmilk for a child.” |
| T5 | Client Memo | Drafting a legal memorandum offering legal analysis and advice on product liability. | Law students | p. 23 ✓ “The fourth and final task involved a fictional client with a potential product liability issue” |
| T6 | Survey | A survey of participant perceptions of how access to GPT-4 impacted their work. | Law students | p. 24 ✓ “At the completion of the experiment, all participants were asked to take an anonymous survey regarding their experience.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Group B | Random assignment to Group B | Group B |  |  | p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups” |
| T1 | T1 |  |  | Group A | Random assignment to Group A | Group A |  |  | p. 44 ✓ “Table 5 provides information about individual characteristics” |
| C2 | T2, T3 | yes | no_ai_concurrent | Group B (No GPT-4) | Completed task without access to GPT-4 | Group B |  |  | p. 24 ✓ “However, each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” |
| T2 | T2, T3 |  |  | Group A (With GPT-4) | Completed task with access to GPT-4 | Group A |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks” |
| C3 | T4, T5 | yes | no_ai_concurrent | Group A (No GPT-4) | Completed task without access to GPT-4 | Group A |  |  | p. 42 ✓ “Group A and Group B had access to GPT-4 on different assignments” |
| T3 | T4, T5 |  |  | Group B (With GPT-4) | Completed task with access to GPT-4 | Group B |  |  | p. 24 ✓ “Group B used GPT-4 for the employee handbook and client memo tasks.” |
| C4 | T6 | yes | other | Group B | Surveyed on experience (used AI for Handbook and Memo) | Group B |  |  | p. 25 ✓ “we tracked responses separately for Groups A and B, allowing us to register how each group felt on average about their respective assignments.” |
| T4 | T6 |  |  | Group A | Surveyed on experience (used AI for Complaint and Contract) | Group A |  |  | p. 25 ✓ “Although the survey was anonymous on a per-respondent basis, we tracked responses separately for Groups A and B” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Grade on 4.0 Scale | points | up | performance | rating | productivity_quality | output | graded by a single investigator using a pre-determined grading rubric | p. 24 ✓ “Grades were assigned based on grading standards and norms at the University of Minnesota Law School” |
| O2 | Time Taken on Tasks | minutes | down | performance | duration | productivity_time | worker | self-tracked time by participants | p. 23 ✓ “each participant was asked to track the time they spent completing each task” |
| O3 | Slope of Performance Between Tasks 1 and 2 | slope | neutral | performance | dispersion | performance_dispersion | output | regression slope predicting grade on task with AI based on grade on task without AI | p. 33 ✓ “The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance.” |
| O4 | Slope of GPT-4 on Time Taken | slope | neutral | performance | dispersion | performance_dispersion | worker | regression slope predicting scaled time with AI based on scaled time without AI | p. 36 ✓ “Because each task took a different amount of time on average, we scaled the raw minutes spent by dividing them by the mean minutes spent per task” |
| O5 | Impact on quality of work | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 40 ✓ “(a) For the assignments on which you had access to GPT-4, to what extent did this access impact the quality of the work that you completed for these assignments?” |
| O6 | Impact on speed | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 40 ✓ “(b) For the assignments on which you had access to GPT-4, to what extent did this access impact the speed with which you could complete the assignments?” |
| O7 | Impact on personal satisfaction | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 40 ✓ “(c) For the assignments on which you had access to GPT-4, to what extent did this access impact the personal satisfaction that you experienced in completing these assignments?” |
| O8 | Ability improved | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 41 ✓ “(d) To what extent did you find that your ability to use GPT-4 effectively for legal drafting improved over the course of the experiment?” |
| O9 | Future use anticipation | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 41 ✓ “(e) How did your experience in this experiment impact the extent to which you anticipate using tools like GPT-4 for legal work in the future?” |
| O10 | Helpful for complaint drafting | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 41 ✓ “(f) To what extent did you find access to GPT-4 to be helpful for the complaint drafting assignment specifically?” |
| O11 | Helpful for contract drafting | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 41 ✓ “(g) To what extent did you find access to GPT-4 to be helpful for the contract drafting assignment specifically?” |
| O12 | Helpful for Employee Handbook | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 41 ✓ “(h) To what extent did you find access to GPT-4 to be helpful for the Employee Handbook drafting assignment specifically?” |
| O13 | Helpful for Legal Memo | 1-5 scale | up | subjective |  | secondary_outcome | worker | survey | p. 41 ✓ “(i) To what extent did you find access to GPT-4 to be helpful for the Legal Memo drafting assignment specifically?” |
| O14 | Class Year | year | neutral | subjective |  | other | worker | self-reported | p. 43 ✓ “We collected individual-specific data for class year and first-year first-semester grade point average.” |
| O15 | 1L Fall GPA | GPA | up | subjective |  | other | worker | self-reported | p. 22 ✓ “including their first-semester first-year law school GPA and their anticipated graduation year.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 1, Figure 18 | In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Grade on 4.0 Scale. | p. 26 ✓ “Figure 1 through Figure 4 below depict the simple distribution of grades on tasks for groups with and without AI assistance.” |
| E2 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 5, Figure 22 | In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Time Taken on Tasks. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| E3 | T2 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 9 | In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks 1 and 2. | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large and statistically significant” |
| E4 | T2 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 13 | In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Time Taken. | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task, shown in Figures 13 through 16 below.” |
| E5 | T3 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2, Figure 19 | In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Grade on 4.0 Scale. | p. 25 ✓ “Access to GPT-4 had the largest positive effect for contract drafting, where the difference in grade it generated was approximately two thirds of the difference between a B and a B+.” |
| E6 | T3 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 6, Figure 23 | In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Time Taken on Tasks. | p. 29 ✓ “Interestingly, the largest gain in speed (in percentage terms) occurs in the task for which GPT-4 was the most useful in terms of grade improvement (contract drafting)” |
| E7 | T3 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 10 | In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks 1 and 2. | p. 36 ✓ “On the tasks where GPT-4 was most useful (the contract drafting and complaint drafting tasks) the slope of the line with access to GPT is substantially flatter than the line without” |
| E8 | T3 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 14 | In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Time Taken. | p. 37 ✓ “The one exception is contract drafting, where there is a difference in slopes, although it is not statistically significant at the ninety-five percent level.” |
| E9 | T4 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure 20 | In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Grade on 4.0 Scale. | p. 26 ✓ “On the client memo and employee handbook task, respondents saw, on average, a near zero effect on performance from using GPT-4.” |
| E10 | T4 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 7, Figure 24 | In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Time Taken on Tasks. | p. 29 ✓ “These results are more decisive, showing large and consistent decreases in the amount of time taken on each task.” |
| E11 | T4 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 11 | In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks 1 and 2. | p. 36 ✓ “On the tasks where GPT-4 had near zero effect on performance (the client memo and employee handbook tasks) the slopes of the treatment and control lines are almost identical” |
| E12 | T4 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 15 | In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Time Taken. | p. 36 ✓ “Although access to GPT-4 consistently decreased the time taken on each task (the red lines are consistently below the blue lines), they are generally parallel” |
| E13 | T5 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 4, Figure 21 | In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Grade on 4.0 Scale. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| E14 | T5 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 8, Figure 25 | In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Time Taken on Tasks. | p. 29 ✓ “and the smallest gain in speed occurs in the task for which GPT-4 was the least useful (client memo).” |
| E15 | T5 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 12 | In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks 1 and 2. | p. 36 ✓ “In sum, where assistance from GPT-4 is beneficial at all, it seems to benefit the worst performers the most, providing little or no benefit to top performers.” |
| E16 | T5 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 16 | In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Time Taken. | p. 40 ✓ “Table 4 reflects these results.” |
| E17 | T6 | T4 vs C4 | O5 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Impact on quality of work. | p. 42 ✓ “Consistent with those assignments, Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E18 | T6 | T4 vs C4 | O6 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Impact on speed. | p. 42 ✓ “The results are interesting along several different dimensions.” |
| E19 | T6 | T4 vs C4 | O7 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Impact on personal satisfaction. | p. 42 ✓ “Participants in Group A also reported a larger boost to personal satisfaction when provided access to GPT-4.” |
| E20 | T6 | T4 vs C4 | O8 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Ability improved. | p. 42 ✓ “Both groups reported that their ability to use GPT-4 improved over the course of the assignments” |
| E21 | T6 | T4 vs C4 | O9 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Future use anticipation. | p. 42 ✓ “and that participating in the study made them more likely to use GPT-4 for future work.” |
| E22 | T6 | T4 vs C4 | O10 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Helpful for complaint drafting. | p. 42 ✓ “Finally, respondents accurately perceived how useful GPT-4 was for specific tasks.” |
| E23 | T6 | T4 vs C4 | O11 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Helpful for contract drafting. | p. 42 ✓ “In fact, the ordinal ranking of the impact of AI assistance on task performance exactly corresponds with the ranking of how useful participants perceived AI to be on each task” |
| E24 | T6 | T4 vs C4 | O12 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Helpful for Employee Handbook. | p. 42 ✓ “with contract drafting ranked the highest and the client memo ranked the lowest.” |
| E25 | T6 | T4 vs C4 | O13 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Helpful for Legal Memo. | p. 41 ✓ “Figure 17: Survey Results by Question” |
| E26 | T1 | T1 vs C | O14 | full sample |  | other |  | Table 5 | In Demographics Collection, Group A versus Group B on Class Year. | p. 44 ✓ “The Kolmogorov-Smirnov statistic for class year was 0.14 ( p = 0.95)” |
| E27 | T1 | T1 vs C | O15 | full sample |  | other |  | Table 5 | In Demographics Collection, Group A versus Group B on 1L Fall GPA. | p. 44 ✓ “The differences have p-values of 0.44 for class year and 0.92 for grade point average and do not suggest any statistically significant differences between the two groups.” |

## b. The exhibits as printed

### Table 1 (p. 26) — Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)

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

### Table 2 (p. 29) — Average Time Taken on Tasks with and Without GPT-4 (Minutes)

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

### Table 3 (p. 36) — Slope of Performance Between Tasks 1 and 2 (Grade)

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

### Table 4 (p. 40) — Slope of GPT-4 on Performance (Grade)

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

### Table 5 (p. 44) — Group A and Group B Individual Characteristics

Cells found on the page: 14/14 (table_cells).

|  | Group A | Group B | Diff. (95% CI) |
|---|---|---|---|
| Class Year | 2024.38 | 2024.52 | 0.14 |
| Class Year (SE) | (0.68) | (0.69) | (-0.48, 0.21) |
| 1L Fall GPA | 3.35 | 3.34 | 0.01 |
| 1L Fall GPA (SE) | (0.36) | (0.35) | (-0.17, 0.19) |

### Figure 1 (p. 27) — Quality Distributions with and Without AI—Complaint Drafting

Density plot of quality distributions with and without AI.

### Figure 2 (p. 27) — Quality Distributions with and Without AI—Contract Drafting

Density plot of quality distributions with and without AI.

### Figure 3 (p. 28) — Quality Distributions with and Without AI—Employee Handbook

Density plot of quality distributions with and without AI.

### Figure 4 (p. 28) — Quality Distributions with and Without AI—Client Memo

Density plot of quality distributions with and without AI.

### Figure 5 (p. 30) — Time Distributions with and Without AI—Complaint Drafting

Density plot of time distributions with and without AI.

### Figure 6 (p. 31) — Time Distributions with and Without AI—Contract Drafting

Density plot of time distributions with and without AI.

### Figure 7 (p. 31) — Time Distributions with and Without AI—Employee Handbook

Density plot of time distributions with and without AI.

### Figure 8 (p. 32) — Time Distributions with and Without AI—Client Memo

Density plot of time distributions with and without AI.

### Figure 9 (p. 34) — Task 1 vs. Task 2 Grades—Complaint Drafting

Scatter plot with regression lines showing Task 1 vs Task 2 grades.

### Figure 10 (p. 34) — Task 1 vs. Task 2 Grades—Contract Drafting

Scatter plot with regression lines showing Task 1 vs Task 2 grades.

### Figure 11 (p. 35) — Task 1 vs. Task 2 Grades—Employee Handbook

Scatter plot with regression lines showing Task 1 vs Task 2 grades.

### Figure 12 (p. 35) — Task 1 vs. Task 2 Grades—Client Memo

Scatter plot with regression lines showing Task 1 vs Task 2 grades.

### Figure 13 (p. 37) — Task 1 vs. Task 2 Time—Complaint Drafting

Scatter plot with regression lines showing Task 1 vs Task 2 time.

### Figure 14 (p. 38) — Task 1 vs. Task 2 Time—Contract Drafting

Scatter plot with regression lines showing Task 1 vs Task 2 time.

### Figure 15 (p. 38) — Task 1 vs. Task 2 Time—Employee Handbook

Scatter plot with regression lines showing Task 1 vs Task 2 time.

### Figure 16 (p. 39) — Task 1 vs. Task 2 Time—Client Memo

Scatter plot with regression lines showing Task 1 vs Task 2 time.

### Figure 17 (p. 41) — Survey Results by Question

Bar chart displaying distributions of survey responses across questions.

### Figure 18 (p. 69) — Difference in Grade with Access to AI—Complaint Drafting

Distribution curve of differences in mean grade.

### Figure 19 (p. 70) — Difference in Grade with Access to AI—Contract Drafting

Distribution curve of differences in mean grade.

### Figure 20 (p. 70) — Difference in Grade with Access to AI—Employee Handbook

Distribution curve of differences in mean grade.

### Figure 21 (p. 71) — Difference in Grade with Access to AI—Client Memo

Distribution curve of differences in mean grade.

### Figure 22 (p. 71) — Difference in Time Taken with Access to AI—Complaint Drafting

Distribution curve of differences in mean time taken.

### Figure 23 (p. 72) — Difference in Time Taken with Access to AI—Contract Drafting

Distribution curve of differences in mean time taken.

### Figure 24 (p. 72) — Difference in Time Taken with Access to AI—Employee Handbook

Distribution curve of differences in mean time taken.

### Figure 25 (p. 73) — Difference in Time Taken with Access to AI—Client Memo

Distribution curve of differences in mean time taken.

### Numbers stated in the text

- p. 8 ✓ “To do so, we randomly assigned sixty students at the University of Minnesota Law School to complete four separate legal tasks (resulting in 240 total task completions), either with or without the assistance of the most advanced general-purpose generative AI tool then available, GPT-4.” — sample size and study arms
- p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” — impact of GPT-4 on grades
- p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” — impact of AI assistance on time taken
- p. 21 ✗ “We initially enrolled the first sixty such volunteers and placed the remaining volunteers on a waitlist.” — initial sample size
- p. 22 ✓ “Over the duration of the study, twenty-two of the participants dropped out because they were unable to complete the entirety of the experiment; as they did so, we replaced them with new participants from the waitlist to ensure that we achieved roughly the target number of sixty study participants.” — attrition and sample replacements
- p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups and confirmed that these two groups were roughly balanced with respect to graduation year and first-semester law school grade point average.” — random assignment into groups
- p. 22 ✓ “The maximum time permitted for this task was five hours.” — time limit for complaint drafting task
- p. 22 ✓ “Participants were instructed to spend no more than two hours on this task.” — time limit for contract drafting task
- p. 22 ✓ “Participants were instructed to limit their work product to a single page and spend no more than one hour on this task.” — time limit for employee handbook task
- p. 22 ✓ “Participants were instructed to spend no more than five hours on this task.” — time limit for client memo task
- p. 24 ✓ “Specifically, Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” — group task assignments for AI usage
- p. 42 ✓ “First, our experiment had a relatively small sample size, with fifty-nine participants each completing four tasks.” — final sample size for the experiment
- p. 43 ✓ “We recruited upper-level law students rather than laypeople, designed realistic lawyering tasks that took an average of 463.5 minutes (7.725 hours) for participants to complete, and provided several hours of training prior to task completion.” — average time spent by participants on tasks
- p. 44 ✓ “The differences have p-values of 0.44 for class year and 0.92 for grade point average and do not suggest any statistically significant differences between the two groups.” — p-values for differences between group demographics
- p. 44 ✓ “The Kolmogorov-Smirnov statistic for class year was 0.14 ( p = 0.95) and for grade point average was 0.10 (p = 1.00), again not suggesting any difference between the two groups.” — KS statistics comparing group demographics

## c. The estimates mapped to the estimands

### E1 — In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Grade on 4.0 Scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | Table 1, col Diff. (95% CI), row Complaint Drafting | Difference in means |  | 3.14 | 0.59 |  | 3.31 | 0.5 |  | 0.17 | 0.17 | mean_difference | points |  | [-0.03, 0.37] | 0.0862 | 0.0862 |  |  | p. 26 ✓ “Complaint Drafting 3.14 3.31 0.17 0.0862 (0.59) (0.50) (-0.03, 0.37” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E1_est1 is the main estimate:* Main table result with the primary difference in grades, quoted in text.

### E2 — In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Time Taken on Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | Table 2, col Difference (95% CI), row Complaint Drafting | Difference in means |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | -38.77 | -38.77 | mean_difference | minutes |  | [-64.0, -13.36] | 0.0018 | 0.0018 |  |  | p. 29 ✓ “Complaint Drafting 160.69 122.00 -38.77 24.1 0.0018 (72.38) (66.80) (-64.00, -13.36” |  |
| E2_est2 | supporting | Table 2, col % Diff., row Complaint Drafting | Percentage change |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | 24.1 | 24.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “Complaint Drafting \| 160.69 \| 122.00 \| -38.77 \| 24.1 \| 0.0018” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E2_est1 is the main estimate:* Main table raw difference result with CI and p-value.

### E3 — In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks 1 and 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | Table 3, col Difference (95% CI), row Complaint Drafting | Difference in regression slopes |  | 0.66 |  |  | 0.16 |  |  | 0.50 | 0.5 | interaction | coefficient |  | [0.2, 0.84] |  |  |  |  | p. 36 ✓ “Complaint Drafting 0.66 0.16 0.50 (0.35, 0.95) (0.00, 0.28) (0.20, 0.84” |  |

*Why E3_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E4 — In Complaint Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | Table 4, col Difference (95% CI), row Complaint Drafting | Difference in regression slopes |  | 0.63 |  |  | 0.6 |  |  | 0.03 | 0.03 | interaction | coefficient |  | [-0.32, 0.48] |  |  |  |  | p. 40 ✓ “Complaint Drafting 0.63 0.60 0.03 (0.39, 0.90) (0.26, 0.88) (-0.32, 0.48” |  |

*Why E4_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E5 — In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Grade on 4.0 Scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | Table 1, col Diff. (95% CI), row Contract Drafting | Difference in means |  | 3.0 | 0.56 |  | 3.24 | 0.4 |  | 0.24 | 0.24 | mean_difference | points |  | [0.07, 0.41] | 0.006 | 0.0060 |  |  | p. 26 ✓ “Contract Drafting 3.00 3.24 0.24 0.0060 (0.56) (0.40) (0.07, 0.41” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E5_est1 is the main estimate:* Main table result with the primary difference in grades, quoted in text.

### E6 — In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Time Taken on Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | Table 2, col Difference (95% CI), row Contract Drafting | Difference in means |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | -22.40 | -22.4 | mean_difference | minutes |  | [-33.71, -10.91] | 0.0 | 0.0000 |  |  | p. 29 ✓ “Contract Drafting 69.72 47.59 -22.40 32.1 0.0000 (32.00) (31.09) (-33.71, -10.91” |  |
| E6_est2 | supporting | Table 2, col % Diff., row Contract Drafting | Percentage change |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | 32.1 | 32.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “Contract Drafting \| 69.72 \| 47.59 \| -22.40 \| 32.1 \| 0.0000” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E6_est1 is the main estimate:* Main table raw difference result with CI and p-value.

### E7 — In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks 1 and 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | Table 3, col Difference (95% CI), row Contract Drafting | Difference in regression slopes |  | 0.56 |  |  | 0.19 |  |  | 0.37 | 0.37 | interaction | coefficient |  | [0.22, 0.74] |  |  |  |  | p. 36 ✓ “Contract Drafting 0.56 0.19 0.37 (0.33, 0.80) (-0.06, 0.20) (0.22, 0.74” |  |

*Why E7_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E8 — In Contract Drafting, Group A (With GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | Table 4, col Difference (95% CI), row Contract Drafting | Difference in regression slopes |  | 0.74 |  |  | 0.4 |  |  | 0.34 | 0.34 | interaction | coefficient |  | [-0.08, 0.68] |  |  |  |  | p. 40 ✓ “Contract Drafting 0.74 0.40 0.34 (0.52, 0.96) (0.12, 0.75) (-0.08, 0.68” |  |

*Why E8_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E9 — In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Grade on 4.0 Scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | main | Table 1, col Diff. (95% CI), row Employee Handbook | Difference in means |  | 3.2 | 0.41 |  | 3.26 | 0.39 |  | 0.07 | 0.07 | mean_difference | points |  | [-0.07, 0.21] | 0.3532 | 0.3532 |  |  | p. 26 ✓ “Employee Handbook 3.20 3.26 0.07 0.3532 (0.41) (0.39) (-0.07, 0.21” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E9_est1 is the main estimate:* Main table result with the primary difference in grades, quoted in text.

### E10 — In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Time Taken on Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | Table 2, col Difference (95% CI), row Employee Handbook | Difference in means |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | -7.84 | -7.84 | mean_difference | minutes |  | [-12.03, -3.74] | 0.0 | 0.0000 |  |  | p. 29 ✓ “Employee Handbook 37.24 29.41 -7.84 21.1 0.0000 (9.55) (13.42) (-12.03, -3.74” |  |
| E10_est2 | supporting | Table 2, col % Diff., row Employee Handbook | Percentage change |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | 21.1 | 21.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “Employee Handbook \| 37.24 \| 29.41 \| -7.84 \| 21.1 \| 0.0000” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E10_est1 is the main estimate:* Main table raw difference result with CI and p-value.

### E11 — In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks 1 and 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | Table 3, col Difference (95% CI), row Employee Handbook | Difference in regression slopes |  | 0.01 |  |  | 0.06 |  |  | -0.05 | -0.05 | interaction | coefficient |  | [-0.33, 0.13] |  |  |  |  | p. 36 ✓ “Employee Handbook 0.01 0.06 -0.05 (-0.21, 0.19) (-0.03, 0.21) (-0.33, 0.13” |  |

*Why E11_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E12 — In Employee Handbook, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | Table 4, col Difference (95% CI), row Employee Handbook | Difference in regression slopes |  | 0.28 |  |  | 0.34 |  |  | -0.06 | -0.06 | interaction | coefficient |  | [-0.3, 0.71] |  |  |  |  | p. 40 ✓ “Employee Handbook 0.28 0.34 -0.06 (0.05, 1.03) (0.16, 0.45) (-0.30, 0.71” |  |

*Why E12_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E13 — In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Grade on 4.0 Scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | Table 1, col Diff. (95% CI), row Client Memo | Difference in means |  | 2.92 | 0.69 |  | 2.85 | 0.76 |  | -0.07 | -0.07 | mean_difference | points |  | [-0.34, 0.18] | 0.598 | 0.5980 |  |  | p. 26 ✓ “Client Memo 2.92 2.85 -0.07 0.5980 (0.69) (0.76) (-0.34, 0.18” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E13_est1 is the main estimate:* Main table result with the primary difference in grades, quoted in text.

### E14 — In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Time Taken on Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | Table 2, col Difference (95% CI), row Client Memo | Difference in means |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | -28.75 | -28.75 | mean_difference | minutes |  | [-52.59, -5.05] | 0.0152 | 0.0152 |  |  | p. 29 ✓ “Client Memo 244.41 215.69 -28.75 11.8 0.0152 (58.03) (72.96) (-52.59, -5.05” |  |
| E14_est2 | supporting | Table 2, col % Diff., row Client Memo | Percentage change |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | 11.8 | 11.8 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “Client Memo \| 244.41 \| 215.69 \| -28.75 \| 11.8 \| 0.0152” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E14_est1 is the main estimate:* Main table raw difference result with CI and p-value.

### E15 — In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks 1 and 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Table 3, col Difference (95% CI), row Client Memo | Difference in regression slopes |  | 0.29 |  |  | 0.25 |  |  | 0.01 | 0.01 | interaction | coefficient |  | [-1.16, 0.06] |  |  |  |  | p. 36 ✓ “Client Memo 0.29 0.25 0.01 (-0.64, 0.48) (0.25, 0.75) (-1.16, 0.06” |  |

*Why E15_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E16 — In Client Memo, Group B (With GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | Table 4, col Difference (95% CI), row Client Memo | Difference in regression slopes |  | 0.32 |  |  | 0.29 |  |  | 0.03 | 0.03 | interaction | coefficient |  | [-0.22, 0.31] |  |  |  |  | p. 40 ✓ “Client Memo 0.32 0.29 0.03 (0.07, 0.58) (0.18, 0.38) (-0.22, 0.31” |  |

*Why E16_est1 is the main estimate:* Main table result for the effect of AI on regression slopes.

### E17 — In Survey, Group A versus Group B on Impact on quality of work.

*No estimate mapped.*

### E18 — In Survey, Group A versus Group B on Impact on speed.

*No estimate mapped.*

### E19 — In Survey, Group A versus Group B on Impact on personal satisfaction.

*No estimate mapped.*

### E20 — In Survey, Group A versus Group B on Ability improved.

*No estimate mapped.*

### E21 — In Survey, Group A versus Group B on Future use anticipation.

*No estimate mapped.*

### E22 — In Survey, Group A versus Group B on Helpful for complaint drafting.

*No estimate mapped.*

### E23 — In Survey, Group A versus Group B on Helpful for contract drafting.

*No estimate mapped.*

### E24 — In Survey, Group A versus Group B on Helpful for Employee Handbook.

*No estimate mapped.*

### E25 — In Survey, Group A versus Group B on Helpful for Legal Memo.

*No estimate mapped.*

### E26 — In Demographics Collection, Group A versus Group B on Class Year.

*No estimate mapped.*

### E27 — In Demographics Collection, Group A versus Group B on 1L Fall GPA.

*No estimate mapped.*

### Estimands without a number

- E17: Figure 17 is a bar chart with no printed numbers.
- E18: Figure 17 is a bar chart with no printed numbers.
- E19: Figure 17 is a bar chart with no printed numbers.
- E20: Figure 17 is a bar chart with no printed numbers.
- E21: Figure 17 is a bar chart with no printed numbers.
- E22: Figure 17 is a bar chart with no printed numbers.
- E23: Figure 17 is a bar chart with no printed numbers.
- E24: Figure 17 is a bar chart with no printed numbers.
- E25: Figure 17 is a bar chart with no printed numbers.
- E26: Balance check of baseline covariates, not a treatment effect.
- E27: Balance check of baseline covariates, not a treatment effect.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "online_rct" (p. 21 ✓) |
| identification_strategy | "random_assignment" (p. 21 ✓) |
| experimental_design | "across_person" (p. 24 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2023 (p. 21 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 21 ✓) |
| period_end_month | 8 |
| sample_size | 59 (p. 21 ✓) |
| preregistered | "yes" (p. 25 ✓) |
| preregistration_id | "https://osf.io/n5saz" (p. 25 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 24 ✓) |
| focus_topic | "productivity" (p. 8 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 8 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Demographics Collection" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 21 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | "Survey entry collecting information before tasks begin." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Group B" |
| is_baseline | true |
| control_type | "other" (p. 22 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 22 ✓) |
| arm_description | "Random assignment to Group B" (p. 22 ✓) |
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
| arm_label | "Group A" |
| is_baseline | false |
| control_type | null (p. 44 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 44 ✓) |
| arm_description | "Random assignment to Group A" (p. 44 ✓) |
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
| task_name | "Drafting a complaint for a fictional client to be filed in federal court" |
| task_label | "analytical_problem_solving" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Group B (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed task without access to GPT-4" (p. 24 ✓) |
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
| arm_label | "Group A (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed task with access to GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| ai_use_required | "required" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Drafting a simple contract between a homeowner and housepainter." |
| task_label | "analytical_problem_solving" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Group B (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed task without access to GPT-4" (p. 24 ✓) |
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
| arm_label | "Group A (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed task with access to GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| ai_use_required | "required" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Drafting a short section of an employee handbook regarding breastmilk pumping rights." |
| task_label | "analytical_problem_solving" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Group A (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 42 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 42 ✓) |
| arm_description | "Completed task without access to GPT-4" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Group B (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed task with access to GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| ai_use_required | "required" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Drafting a legal memorandum offering legal analysis and advice on product liability." |
| task_label | "analytical_problem_solving" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 24 ✓) |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Group A (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 42 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 42 ✓) |
| arm_description | "Completed task without access to GPT-4" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Group B (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Completed task with access to GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 API" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| ai_use_required | "required" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "A survey of participant perceptions of how access to GPT-4 impacted their work." |
| task_label | null |
| soc_major_group | "not_applicable" (p. 24 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 21 ✓) |
| task_notes | "Survey entry collecting post-experiment perceptions." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Group B" |
| is_baseline | true |
| control_type | "other" (p. 25 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Surveyed on experience (used AI for Handbook and Memo)" (p. 25 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Group A" |
| is_baseline | false |
| control_type | null (p. 25 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 7 ✓) |
| sample_population_type | "students" (p. 7 ✓) |
| sample_expertise | "intermediate" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Surveyed on experience (used AI for Complaint and Contract)" (p. 25 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

6 task(s), 12 arm(s), 36 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 230/230.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2 | C2 |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 3.14 | 0.59 |  |  |  | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T2 | T2 | C2 | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 3.31 | 0.5 | 0.17 |  | 0.0862 | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T2 | C2 |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 160.69 | 72.38 |  |  |  | Table 2, col Difference (95% CI), row Complaint Drafting |
| T2 | T2 | C2 | Time Taken on Tasks | full sample |  | main | ✓ |  | 122.0 | 66.8 | -38.77 |  | 0.0018 | Table 2, col Difference (95% CI), row Complaint Drafting |
| T2 | T2 | C2 | Time Taken on Tasks | full sample |  | supporting |  |  | 122.0 | 66.8 | 24.1 |  |  | Table 2, col % Diff., row Complaint Drafting |
| T2 | C2 |  | Slope of Performance Between Tasks 1 and 2 | full sample |  | reference | ✓ |  | 0.66 |  |  |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T2 | T2 | C2 | Slope of Performance Between Tasks 1 and 2 | full sample |  | main | ✓ |  | 0.16 |  | 0.50 |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T2 | C2 |  | Slope of GPT-4 on Time Taken | full sample |  | reference | ✓ |  | 0.63 |  |  |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T2 | T2 | C2 | Slope of GPT-4 on Time Taken | full sample |  | main | ✓ |  | 0.6 |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T3 | C2 |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 3.0 | 0.56 |  |  |  | Table 1, col Diff. (95% CI), row Contract Drafting |
| T3 | T2 | C2 | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 3.24 | 0.4 | 0.24 |  | 0.006 | Table 1, col Diff. (95% CI), row Contract Drafting |
| T3 | C2 |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 69.72 | 32.0 |  |  |  | Table 2, col Difference (95% CI), row Contract Drafting |
| T3 | T2 | C2 | Time Taken on Tasks | full sample |  | main | ✓ |  | 47.59 | 31.09 | -22.40 |  | 0.0 | Table 2, col Difference (95% CI), row Contract Drafting |
| T3 | T2 | C2 | Time Taken on Tasks | full sample |  | supporting |  |  | 47.59 | 31.09 | 32.1 |  |  | Table 2, col % Diff., row Contract Drafting |
| T3 | C2 |  | Slope of Performance Between Tasks 1 and 2 | full sample |  | reference | ✓ |  | 0.56 |  |  |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T3 | T2 | C2 | Slope of Performance Between Tasks 1 and 2 | full sample |  | main | ✓ |  | 0.19 |  | 0.37 |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T3 | C2 |  | Slope of GPT-4 on Time Taken | full sample |  | reference | ✓ |  | 0.74 |  |  |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T3 | T2 | C2 | Slope of GPT-4 on Time Taken | full sample |  | main | ✓ |  | 0.4 |  | 0.34 |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T4 | C3 |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 3.2 | 0.41 |  |  |  | Table 1, col Diff. (95% CI), row Employee Handbook |
| T4 | T3 | C3 | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 3.26 | 0.39 | 0.07 |  | 0.3532 | Table 1, col Diff. (95% CI), row Employee Handbook |
| T4 | C3 |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 37.24 | 9.55 |  |  |  | Table 2, col Difference (95% CI), row Employee Handbook |
| T4 | T3 | C3 | Time Taken on Tasks | full sample |  | main | ✓ |  | 29.41 | 13.42 | -7.84 |  | 0.0 | Table 2, col Difference (95% CI), row Employee Handbook |
| T4 | T3 | C3 | Time Taken on Tasks | full sample |  | supporting |  |  | 29.41 | 13.42 | 21.1 |  |  | Table 2, col % Diff., row Employee Handbook |
| T4 | C3 |  | Slope of Performance Between Tasks 1 and 2 | full sample |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T4 | T3 | C3 | Slope of Performance Between Tasks 1 and 2 | full sample |  | main | ✓ |  | 0.06 |  | -0.05 |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T4 | C3 |  | Slope of GPT-4 on Time Taken | full sample |  | reference | ✓ |  | 0.28 |  |  |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T4 | T3 | C3 | Slope of GPT-4 on Time Taken | full sample |  | main | ✓ |  | 0.34 |  | -0.06 |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T5 | C3 |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 2.92 | 0.69 |  |  |  | Table 1, col Diff. (95% CI), row Client Memo |
| T5 | T3 | C3 | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 2.85 | 0.76 | -0.07 |  | 0.598 | Table 1, col Diff. (95% CI), row Client Memo |
| T5 | C3 |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 244.41 | 58.03 |  |  |  | Table 2, col Difference (95% CI), row Client Memo |
| T5 | T3 | C3 | Time Taken on Tasks | full sample |  | main | ✓ |  | 215.69 | 72.96 | -28.75 |  | 0.0152 | Table 2, col Difference (95% CI), row Client Memo |
| T5 | T3 | C3 | Time Taken on Tasks | full sample |  | supporting |  |  | 215.69 | 72.96 | 11.8 |  |  | Table 2, col % Diff., row Client Memo |
| T5 | C3 |  | Slope of Performance Between Tasks 1 and 2 | full sample |  | reference | ✓ |  | 0.29 |  |  |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T5 | T3 | C3 | Slope of Performance Between Tasks 1 and 2 | full sample |  | main | ✓ |  | 0.25 |  | 0.01 |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T5 | C3 |  | Slope of GPT-4 on Time Taken | full sample |  | reference | ✓ |  | 0.32 |  |  |  |  | Table 4, col Difference (95% CI), row Client Memo |
| T5 | T3 | C3 | Slope of GPT-4 on Time Taken | full sample |  | main | ✓ |  | 0.29 |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Client Memo |

### Checks: 5 failing, 14 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 59 does not appear in its quote
- **fail** `tasks[1].results[4].stats:sd` number_not_in_quote: sd = 66.8 does not appear in its quote
- **fail** `tasks[2].results[4].stats:sd` number_not_in_quote: sd = 31.09 does not appear in its quote
- **fail** `tasks[3].results[4].stats:sd` number_not_in_quote: sd = 13.42 does not appear in its quote
- **fail** `tasks[4].results[4].stats:sd` number_not_in_quote: sd = 72.96 does not appear in its quote
- **info** `tasks[1].results[4].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[2].results[4].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[3].results[4].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[4].results[4].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `tasks[0].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[5].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT-4 (Std. Dev.)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT-4 (Std. Dev.)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT-4 (Std. Dev.)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT-4 (Std. Dev.)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT (95% CI)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT (95% CI)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT (95% CI)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT (95% CI)” of Table 4 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 6 of 6 aligned (6 in r2); arms 8 of 8; outcomes 15 of 15
- estimands: 27 in both runs, 0 only here, 0 only in r2
- estimates: 20 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 22/24, arms 92/96
- design cells over 0 runs and the primary: 128 agree, 5 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `study.focus_topic_secondary`: 3 readings, no majority: () (1), ('substitute_complement',) (1), ('inequality', 'substitute_complement') (1)
- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[2].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also writing_editing (1)
- `tasks[3].task_label`: 'analytical_problem_solving' by 2 of 3 readings; also finding_information (1)
- `tasks[5].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
