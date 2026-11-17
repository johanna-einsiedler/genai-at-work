# Split extraction, a trial — Lawyering in the Age of Artificial Intelligence (95494097f36a)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 228,223 input and 98,226 output tokens, about $1.64. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Complaint Drafting | Drafting a complaint for a fictional client to be filed in federal court on the basis of Section 1983, with provided elements and no research required. | Law students | p. 23 ✓ “The first assignment involved drafting a complaint for a fictional client to be filed in federal court on the basis of Section 1983” |
| T2 | Contract Drafting | Drafting a simple contract between a homeowner and housepainter in plain English. | Law students | p. 23 ✓ “The second task required drafting a simple contract between a homeowner and housepainter.” |
| T3 | Employee Handbook | Drafting a short section of an employee handbook that explains employees’ rights, requiring independent legal research. | Law students | p. 23 ✓ “The third assignment required participants to draft a short section of an employee handbook that explains employees’ rights” |
| T4 | Client Memo | Drafting an objective legal memorandum on a product liability issue based on four provided cases. | Law students | p. 23 ✓ “The fourth and final task involved a fictional client with a potential product liability issue” |
| T5 | Post-Experiment Survey | An anonymous survey completed by all participants regarding their experience with the tasks and GPT-4. | Law students | p. 25 ✓ “At the completion of the experiment, all participants were asked to take an anonymous survey regarding their experience.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Group B (No GPT-4) | No GPT-4 | Group B | 30 | p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups” | p. 24 ✓ “each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” |
| T1 | T1, T2 |  |  | Group A (GPT-4) | GPT-4 | Group A | 30 | p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups” | p. 24 ✓ “Specifically, Group A used GPT-4 for the contract drafting and complaint drafting tasks” |
| C2 | T3, T4 | yes | no_ai_concurrent | Group A (No GPT-4) | No GPT-4 | Group A | 30 | p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups” | p. 24 ✓ “each group was instructed to use the assistance of GPT-4 on two of the four tasks, and to refrain from using GPT-4 or any other type of AI for the remaining two tasks.” |
| T2 | T3, T4 |  |  | Group B (GPT-4) | GPT-4 | Group B | 30 | p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups” | p. 24 ✓ “while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| C3 | T5 | yes | other_ai | Group B (Survey) | Completed tasks with GPT-4 for Handbook and Memo | Group B | 30 | p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups” | p. 25 ✓ “we tracked responses separately for Groups A and B, allowing us to register how each group felt on average about their respective assignments.” |
| T3 | T5 |  |  | Group A (Survey) | Completed tasks with GPT-4 for Contract and Complaint drafting | Group A | 30 | p. 22 ✓ “We then randomly sorted these participants into two thirty-person groups” | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| C4 | T1, T2, T3, T4, T5 | yes | none | Descriptive Benchmark | None | None |  |  | p. 42 ✓ “The ordinal ranking of the impact of AI assistance on task performance exactly corresponds with the ranking of how useful participants perceived AI to be on each task” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Grade | 4.0 Scale | up | performance | rating | productivity_quality | output | Graded anonymously by a single investigator using a pre-determined grading rubric | p. 26 ✓ “Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| O2 | Time Taken | Minutes | down | performance | duration | productivity_time | worker | Each participant was asked to track the time they spent completing each task | p. 29 ✓ “Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| O3 | Slope of Performance Between Tasks | Slope | neutral | performance | dispersion | performance_dispersion | worker | Regression of grade on task 2 against grade on task 1 | p. 36 ✓ “Table 3 below confirms that, for the tasks on which AI assistance was most useful (Complaint Drafting and Contract Drafting) the differences in slopes are large” |
| O4 | Slope of GPT-4 on Performance (Grade) | Slope | neutral | performance | dispersion | performance_dispersion | worker | Regression of scaled time on task 2 against scaled time on task 1 | p. 40 ✓ “Table 4 reflects these results. Table 4: Slope of GPT-4 on Performance (Grade)” |
| O5 | Perceived impact on quality | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 40 ✓ “For the assignments on which you had access to GPT-4, to what extent did this access impact the quality of the work that you completed for these assignments?” |
| O6 | Perceived impact on speed | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 40 ✓ “For the assignments on which you had access to GPT-4, to what extent did this access impact the speed with which you could complete the assignments?” |
| O7 | Perceived impact on personal satisfaction | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 40 ✓ “For the assignments on which you had access to GPT-4, to what extent did this access impact the personal satisfaction that you experienced in completing these assignments?” |
| O8 | Perceived improvement in ability to use GPT-4 | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 41 ✓ “To what extent did you find that your ability to use GPT-4 effectively for legal drafting improved over the course of the experiment?” |
| O9 | Anticipated future use of GPT-4 | Likert scale | up | subjective |  | adoption_usage | worker | Anonymous survey | p. 41 ✓ “How did your experience in this experiment impact the extent to which you anticipate using tools like GPT-4 for legal work in the future?” |
| O10 | Perceived helpfulness for Complaint Drafting | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the complaint drafting assignment specifically?” |
| O11 | Perceived helpfulness for Contract Drafting | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the contract drafting assignment specifically?” |
| O12 | Perceived helpfulness for Employee Handbook | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the Employee Handbook drafting assignment specifically?” |
| O13 | Perceived helpfulness for Client Memo | Likert scale | up | subjective |  | secondary_outcome | worker | Anonymous survey | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the Legal Memo drafting assignment specifically?” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 1, Figure 18 | In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Grade. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| E2 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2, Figure 19 | In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Grade. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| E3 | T3 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure 20 | In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Grade. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| E4 | T4 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 4, Figure 21 | In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Grade. | p. 25 ✓ “Table 1 below shows statistics for the grades received and time taken for each task.” |
| E5 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 5, Figure 22 | In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| E6 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 6, Figure 23 | In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| E7 | T3 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 7, Figure 24 | In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| E8 | T4 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 8, Figure 25 | In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Time Taken. | p. 29 ✓ “Table 2 below depicts the effect of access to GPT on the amount of time taken on each task.” |
| E9 | T1 | T1 vs C | O3 | full sample |  | interaction |  | Table 3, Figure 9 | In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks. | p. 33 ✓ “The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance.” |
| E10 | T2 | T1 vs C | O3 | full sample |  | interaction |  | Table 3, Figure 10 | In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks. | p. 33 ✓ “The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance.” |
| E11 | T3 | T2 vs C2 | O3 | full sample |  | interaction |  | Table 3, Figure 11 | In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks. | p. 33 ✓ “The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance.” |
| E12 | T4 | T2 vs C2 | O3 | full sample |  | interaction |  | Table 3, Figure 12 | In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks. | p. 33 ✓ “The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance.” |
| E13 | T1 | T1 vs C | O4 | full sample |  | interaction |  | Table 4, Figure 13 | In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Performance (Grade). | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task” |
| E14 | T2 | T1 vs C | O4 | full sample |  | interaction |  | Table 4, Figure 14 | In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Performance (Grade). | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task” |
| E15 | T3 | T2 vs C2 | O4 | full sample |  | interaction |  | Table 4, Figure 15 | In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Performance (Grade). | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task” |
| E16 | T4 | T2 vs C2 | O4 | full sample |  | interaction |  | Table 4, Figure 16 | In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Performance (Grade). | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task” |
| E17 | T5 | T3 vs C3 | O5 | full sample |  | ai_vs_ai |  | Figure 17 | In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived impact on quality. | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E18 | T5 | T3 vs C3 | O6 | full sample |  | ai_vs_ai |  | Figure 17 | In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived impact on speed. | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E19 | T5 | T3 vs C3 | O7 | full sample |  | ai_vs_ai |  | Figure 17 | In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived impact on personal satisfaction. | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E20 | T5 | T3 vs C3 | O8 | full sample |  | ai_vs_ai |  | Figure 17 | In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived improvement in ability to use GPT-4. | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E21 | T5 | T3 vs C3 | O9 | full sample |  | ai_vs_ai |  | Figure 17 | In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Anticipated future use of GPT-4. | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E22 | T1 | T1 vs C4 | O10 | full sample |  | none |  | Figure 17 | In Complaint Drafting, Group A (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Complaint Drafting. | p. 42 ✓ “respondents accurately perceived how useful GPT-4 was for specific tasks. In fact, the ordinal ranking of the impact of AI assistance on task performance exactly corresponds with the ranking of how useful participants perceived AI to be on each task” |
| E23 | T2 | T1 vs C4 | O11 | full sample |  | none |  | Figure 17 | In Contract Drafting, Group A (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Contract Drafting. | p. 42 ✓ “respondents accurately perceived how useful GPT-4 was for specific tasks. In fact, the ordinal ranking of the impact of AI assistance on task performance exactly corresponds with the ranking of how useful participants perceived AI to be on each task” |
| E24 | T3 | T2 vs C4 | O12 | full sample |  | none |  | Figure 17 | In Employee Handbook, Group B (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Employee Handbook. | p. 42 ✓ “respondents accurately perceived how useful GPT-4 was for specific tasks. In fact, the ordinal ranking of the impact of AI assistance on task performance exactly corresponds with the ranking of how useful participants perceived AI to be on each task” |
| E25 | T4 | T2 vs C4 | O13 | full sample |  | none |  | Figure 17 | In Client Memo, Group B (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Client Memo. | p. 42 ✓ “respondents accurately perceived how useful GPT-4 was for specific tasks. In fact, the ordinal ranking of the impact of AI assistance on task performance exactly corresponds with the ranking of how useful participants perceived AI to be on each task” |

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

### E1 — In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T1 | main | Table 1, col Diff. (95% CI), row Complaint Drafting | Difference in means |  | 3.14 | 0.59 |  | 3.31 | 0.5 |  | 0.17 | 0.17 | mean_difference | Grade |  | [-0.03, 0.37] | 0.0862 |  |  |  | p. 26 ✓ “Complaint Drafting 3.14 3.31 0.17 0.0862 (0.59) (0.50) (-0.03, 0.37” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E1_T1 is the main estimate:* Primary result on grade discussed in the text.

### E2 — In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T1 | main | Table 1, col Diff. (95% CI), row Contract Drafting | Difference in means |  | 3.0 | 0.56 |  | 3.24 | 0.4 |  | 0.24 | 0.24 | mean_difference | Grade |  | [0.07, 0.41] | 0.006 |  |  |  | p. 26 ✓ “Contract Drafting 3.00 3.24 0.24 0.0060 (0.56) (0.40) (0.07, 0.41” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E2_T1 is the main estimate:* Primary result on grade discussed in the text.

### E3 — In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T1 | main | Table 1, col Diff. (95% CI), row Employee Handbook | Difference in means |  | 3.2 | 0.41 |  | 3.26 | 0.39 |  | 0.07 | 0.07 | mean_difference | Grade |  | [-0.07, 0.21] | 0.3532 |  |  |  | p. 26 ✓ “Employee Handbook 3.20 3.26 0.07 0.3532 (0.41) (0.39) (-0.07, 0.21” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E3_T1 is the main estimate:* Primary result on grade discussed in the text.

### E4 — In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T1 | main | Table 1, col Diff. (95% CI), row Client Memo | Difference in means |  | 2.92 | 0.69 |  | 2.85 | 0.76 |  | -0.07 | -0.07 | mean_difference | Grade |  | [-0.34, 0.18] | 0.598 |  |  |  | p. 26 ✓ “Client Memo 2.92 2.85 -0.07 0.5980 (0.69) (0.76) (-0.34, 0.18” | p. 9 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E4_T1 is the main estimate:* Primary result on grade discussed in the text.

### E5 — In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_diff | main | Table 2, col Difference (95% CI), row Complaint Drafting | Difference in means |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | -38.77 | -38.77 | mean_difference | Minutes |  | [-64.0, -13.36] | 0.0018 |  |  |  | p. 29 ✓ “Complaint Drafting 160.69 122.00 -38.77 24.1 0.0018 (72.38) (66.80) (-64.00, -13.36” |  |
| E5_pct | supporting | Table 2, col % Diff., row Complaint Drafting | Percent difference |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | 24.1 | 24.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Complaint Drafting \| 160.69 \| 122.00 \| -38.77 \| 24.1 \| 0.0018 \|” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E5_diff is the main estimate:* Primary result on time discussed in the text.

### E6 — In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_diff | main | Table 2, col Difference (95% CI), row Contract Drafting | Difference in means |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | -22.40 | -22.4 | mean_difference | Minutes |  | [-33.71, -10.91] | 0.0 | 0.0000 |  |  | p. 29 ✓ “Contract Drafting 69.72 47.59 -22.40 32.1 0.0000 (32.00) (31.09) (-33.71, -10.91” |  |
| E6_pct | supporting | Table 2, col % Diff., row Contract Drafting | Percent difference |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | 32.1 | 32.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Contract Drafting \| 69.72 \| 47.59 \| -22.40 \| 32.1 \| 0.0000 \|” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E6_diff is the main estimate:* Primary result on time discussed in the text.

### E7 — In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_diff | main | Table 2, col Difference (95% CI), row Employee Handbook | Difference in means |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | -7.84 | -7.84 | mean_difference | Minutes |  | [-12.03, -3.74] | 0.0 | 0.0000 |  |  | p. 29 ✓ “Employee Handbook 37.24 29.41 -7.84 21.1 0.0000 (9.55) (13.42) (-12.03, -3.74” |  |
| E7_pct | supporting | Table 2, col % Diff., row Employee Handbook | Percent difference |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | 21.1 | 21.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Employee Handbook \| 37.24 \| 29.41 \| -7.84 \| 21.1 \| 0.0000 \|” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E7_diff is the main estimate:* Primary result on time discussed in the text.

### E8 — In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_diff | main | Table 2, col Difference (95% CI), row Client Memo | Difference in means |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | -28.75 | -28.75 | mean_difference | Minutes |  | [-52.59, -5.05] | 0.0152 |  |  |  | p. 29 ✓ “Client Memo 244.41 215.69 -28.75 11.8 0.0152 (58.03) (72.96) (-52.59, -5.05” |  |
| E8_pct | supporting | Table 2, col % Diff., row Client Memo | Percent difference |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | 11.8 | 11.8 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Client Memo \| 244.41 \| 215.69 \| -28.75 \| 11.8 \| 0.0152 \|” | p. 9 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E8_diff is the main estimate:* Primary result on time discussed in the text.

### E9 — In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_T3 | main | Table 3, col Difference (95% CI), row Complaint Drafting | Difference in slopes |  | 0.66 |  |  | 0.16 |  |  | 0.50 | 0.5 | interaction | Slope |  | [0.2, 0.84] |  |  |  |  | p. 36 ✓ “Complaint Drafting 0.66 0.16 0.50 (0.35, 0.95) (0.00, 0.28) (0.20, 0.84” |  |

*Why E9_T3 is the main estimate:* Main result for heterogeneous effects by task performance slope.

### E10 — In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of Performance Between Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_T3 | main | Table 3, col Difference (95% CI), row Contract Drafting | Difference in slopes |  | 0.56 |  |  | 0.19 |  |  | 0.37 | 0.37 | interaction | Slope |  | [0.22, 0.74] |  |  |  |  | p. 36 ✓ “Contract Drafting 0.56 0.19 0.37 (0.33, 0.80) (-0.06, 0.20) (0.22, 0.74” |  |

*Why E10_T3 is the main estimate:* Main result for heterogeneous effects by task performance slope.

### E11 — In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_T3 | main | Table 3, col Difference (95% CI), row Employee Handbook | Difference in slopes |  | 0.01 |  |  | 0.06 |  |  | -0.05 | -0.05 | interaction | Slope |  | [-0.33, 0.13] |  |  |  |  | p. 36 ✓ “Employee Handbook 0.01 0.06 -0.05 (-0.21, 0.19) (-0.03, 0.21) (-0.33, 0.13” |  |

*Why E11_T3 is the main estimate:* Main result for heterogeneous effects by task performance slope.

### E12 — In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Slope of Performance Between Tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_T3 | main | Table 3, col Difference (95% CI), row Client Memo | Difference in slopes |  | 0.29 |  |  | 0.25 |  |  | 0.01 | 0.01 | interaction | Slope |  | [-1.16, 0.06] |  |  |  |  | p. 36 ✓ “Client Memo 0.29 0.25 0.01 (-0.64, 0.48) (0.25, 0.75) (-1.16, 0.06” |  |

*Why E12_T3 is the main estimate:* Main result for heterogeneous effects by task performance slope.

### E13 — In Complaint Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T4 | main | Table 4, col Difference (95% CI), row Complaint Drafting | Difference in slopes |  | 0.63 |  |  | 0.6 |  |  | 0.03 | 0.03 | interaction | Slope |  | [-0.32, 0.48] |  |  |  |  | p. 40 ✓ “Complaint Drafting 0.63 0.60 0.03 (0.39, 0.90) (0.26, 0.88) (-0.32, 0.48” |  |

*Why E13_T4 is the main estimate:* Main result for heterogeneous effects on time by task.

### E14 — In Contract Drafting, Group A (GPT-4) versus Group B (No GPT-4) on Slope of GPT-4 on Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_T4 | main | Table 4, col Difference (95% CI), row Contract Drafting | Difference in slopes |  | 0.74 |  |  | 0.4 |  |  | 0.34 | 0.34 | interaction | Slope |  | [-0.08, 0.68] |  |  |  |  | p. 40 ✓ “Contract Drafting 0.74 0.40 0.34 (0.52, 0.96) (0.12, 0.75) (-0.08, 0.68” |  |

*Why E14_T4 is the main estimate:* Main result for heterogeneous effects on time by task.

### E15 — In Employee Handbook, Group B (GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_T4 | main | Table 4, col Difference (95% CI), row Employee Handbook | Difference in slopes |  | 0.28 |  |  | 0.34 |  |  | -0.06 | -0.06 | interaction | Slope |  | [-0.3, 0.71] |  |  |  |  | p. 40 ✓ “Employee Handbook 0.28 0.34 -0.06 (0.05, 1.03) (0.16, 0.45) (-0.30, 0.71” |  |

*Why E15_T4 is the main estimate:* Main result for heterogeneous effects on time by task.

### E16 — In Client Memo, Group B (GPT-4) versus Group A (No GPT-4) on Slope of GPT-4 on Performance (Grade).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_T4 | main | Table 4, col Difference (95% CI), row Client Memo | Difference in slopes |  | 0.32 |  |  | 0.29 |  |  | 0.03 | 0.03 | interaction | Slope |  | [-0.22, 0.31] |  |  |  |  | p. 40 ✓ “Client Memo 0.32 0.29 0.03 (0.07, 0.58) (0.18, 0.38) (-0.22, 0.31” |  |

*Why E16_T4 is the main estimate:* Main result for heterogeneous effects on time by task.

### E17 — In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived impact on quality.

*No estimate mapped.*

### E18 — In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived impact on speed.

*No estimate mapped.*

### E19 — In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived impact on personal satisfaction.

*No estimate mapped.*

### E20 — In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Perceived improvement in ability to use GPT-4.

*No estimate mapped.*

### E21 — In Post-Experiment Survey, Group A (Survey) versus Group B (Survey) on Anticipated future use of GPT-4.

*No estimate mapped.*

### E22 — In Complaint Drafting, Group A (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Complaint Drafting.

*No estimate mapped.*

### E23 — In Contract Drafting, Group A (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Contract Drafting.

*No estimate mapped.*

### E24 — In Employee Handbook, Group B (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Employee Handbook.

*No estimate mapped.*

### E25 — In Client Memo, Group B (GPT-4) versus Descriptive Benchmark on Perceived helpfulness for Client Memo.

*No estimate mapped.*

### Estimands without a number

- E17: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E18: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E19: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E20: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E21: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E22: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E23: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E24: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.
- E25: Figure 17 is a bar chart that displays distributions of survey responses across questions, but provides no specific numbers for extraction.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "online_rct" (p. 22 ✓) |
| identification_strategy | "random_assignment" (p. 22 ✓) |
| experimental_design | "across_person" (p. 24 ✓) |
| unit_of_analysis | "individual" (p. 43 ✓) |
| data_source | ["experimental_data", "worker_household_survey"] (p. 7 ✓) |
| period_start_year | 2023 (p. 22 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 22 ✓) |
| period_end_month | 8 |
| sample_size | 59 (p. 22 ✓) |
| preregistered | "yes" (p. 25 ✓) |
| incentivized | "no" (p. 24 ✓) |
| focus_topic | "productivity" (p. 21 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 21 ✓) |
| study_notes | "The study assigned participants to complete a subset of tasks with AI and a subset without it. At the task level, it operates as an across-person comparison." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Complaint Drafting" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Participants drafted a legal complaint using provided elements." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Group B (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "No GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Group A (GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Descriptive Benchmark" |
| is_baseline | true |
| control_type | "none" (p. 42 ✓) |
| sample_population | "None" (p. 1 ✗) |
| sample_population_type | null (p. 1 ✗) |
| sample_expertise | null (p. 1 ✗) |
| sample_representativeness | null (p. 1 ✗) |
| countries | [] (p. 1 ✗) |
| n_arm | null (p. 42 ✓) |
| arm_description | "None" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✗) |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null (p. 1 ✗) |
| ai_measure | null (p. 1 ✗) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Contract Drafting" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Participants drafted a contract using provided facts." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Group B (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "No GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Group A (GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Descriptive Benchmark" |
| is_baseline | true |
| control_type | "none" (p. 42 ✓) |
| sample_population | "None" (p. 1 ✗) |
| sample_population_type | null (p. 1 ✗) |
| sample_expertise | null (p. 1 ✗) |
| sample_representativeness | null (p. 1 ✗) |
| countries | [] (p. 1 ✗) |
| n_arm | null (p. 42 ✓) |
| arm_description | "None" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✗) |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null (p. 1 ✗) |
| ai_measure | null (p. 1 ✗) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Employee Handbook" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✗) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Participants conducted independent legal research and drafted a handbook section." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Group A (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "No GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Group B (GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Descriptive Benchmark" |
| is_baseline | true |
| control_type | "none" (p. 42 ✓) |
| sample_population | "None" (p. 1 ✗) |
| sample_population_type | null (p. 1 ✗) |
| sample_expertise | null (p. 1 ✗) |
| sample_representativeness | null (p. 1 ✗) |
| countries | [] (p. 1 ✗) |
| n_arm | null (p. 42 ✓) |
| arm_description | "None" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✗) |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null (p. 1 ✗) |
| ai_measure | null (p. 1 ✗) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Client Memo" |
| task_label | "problem_solving_reasoning" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Participants drafted an objective legal memo based on four provided cases without needing independent research." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Group A (No GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "No GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Group B (GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "GPT-4" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 24 ✓) |
| is_agentic | false (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Descriptive Benchmark" |
| is_baseline | true |
| control_type | "none" (p. 42 ✓) |
| sample_population | "None" (p. 1 ✗) |
| sample_population_type | null (p. 1 ✗) |
| sample_expertise | null (p. 1 ✗) |
| sample_representativeness | null (p. 1 ✗) |
| countries | [] (p. 1 ✗) |
| n_arm | null (p. 42 ✓) |
| arm_description | "None" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✗) |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null (p. 1 ✗) |
| ai_measure | null (p. 1 ✗) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Post-Experiment Survey" |
| task_label | "other" [proposed: survey] (p. 25 ✓) |
| soc_major_group | "not_applicable" (p. 25 ✓) |
| task_structure | "open_ended" (p. 41 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "Participants answered a post-experiment survey rating their experience with GPT-4 across the tasks they used it for." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Group B (Survey)" |
| is_baseline | true |
| control_type | "other_ai" (p. 25 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "Completed tasks with GPT-4 for Handbook and Memo" (p. 25 ✓) |
| arm_notes | null |
| ai_model | null (p. 25 ✓) |
| ai_role | "none" (p. 25 ✓) |
| is_agentic | null (p. 25 ✓) |
| ai_measure | null (p. 25 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Group A (Survey)" |
| is_baseline | false |
| control_type | null (p. 42 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | 30 (p. 22 ✓) |
| arm_description | "Completed tasks with GPT-4 for Contract and Complaint drafting" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null (p. 25 ✓) |
| ai_role | "none" (p. 25 ✓) |
| is_agentic | null (p. 25 ✓) |
| ai_measure | null (p. 25 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Descriptive Benchmark" |
| is_baseline | true |
| control_type | "none" (p. 42 ✓) |
| sample_population | "None" (p. 1 ✗) |
| sample_population_type | null (p. 1 ✗) |
| sample_expertise | null (p. 1 ✗) |
| sample_representativeness | null (p. 1 ✗) |
| countries | [] (p. 1 ✗) |
| n_arm | null (p. 42 ✓) |
| arm_description | "None" (p. 42 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✗) |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null (p. 1 ✗) |
| ai_measure | null (p. 1 ✗) |

## The assembled record and its checks

5 task(s), 15 arm(s), 36 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 242/290.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Grade | full sample |  | reference | ✓ |  | 3.14 | 0.59 |  |  |  | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T1 | T1 | C | Grade | full sample |  | main | ✓ |  | 3.31 | 0.5 | 0.17 |  | 0.0862 | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T1 | C |  | Time Taken | full sample |  | reference | ✓ |  | 160.69 | 72.38 |  |  |  | Table 2, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Time Taken | full sample |  | main | ✓ |  | 122.0 | 66.8 | -38.77 |  | 0.0018 | Table 2, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Time Taken | full sample |  | supporting |  |  | 122.0 | 66.8 | 24.1 |  |  | Table 2, col % Diff., row Complaint Drafting |
| T1 | C |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.66 |  |  |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.16 |  | 0.50 |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T1 | C |  | Slope of GPT-4 on Performance (Grade) | full sample |  | reference | ✓ |  | 0.63 |  |  |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Slope of GPT-4 on Performance (Grade) | full sample |  | main | ✓ |  | 0.6 |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T2 | C |  | Grade | full sample |  | reference | ✓ |  | 3.0 | 0.56 |  |  |  | Table 1, col Diff. (95% CI), row Contract Drafting |
| T2 | T1 | C | Grade | full sample |  | main | ✓ |  | 3.24 | 0.4 | 0.24 |  | 0.006 | Table 1, col Diff. (95% CI), row Contract Drafting |
| T2 | C |  | Time Taken | full sample |  | reference | ✓ |  | 69.72 | 32.0 |  |  |  | Table 2, col Difference (95% CI), row Contract Drafting |
| T2 | T1 | C | Time Taken | full sample |  | main | ✓ |  | 47.59 | 31.09 | -22.40 |  | 0.0 | Table 2, col Difference (95% CI), row Contract Drafting |
| T2 | T1 | C | Time Taken | full sample |  | supporting |  |  | 47.59 | 31.09 | 32.1 |  |  | Table 2, col % Diff., row Contract Drafting |
| T2 | C |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.56 |  |  |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T2 | T1 | C | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.19 |  | 0.37 |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T2 | C |  | Slope of GPT-4 on Performance (Grade) | full sample |  | reference | ✓ |  | 0.74 |  |  |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T2 | T1 | C | Slope of GPT-4 on Performance (Grade) | full sample |  | main | ✓ |  | 0.4 |  | 0.34 |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T3 | C2 |  | Grade | full sample |  | reference | ✓ |  | 3.2 | 0.41 |  |  |  | Table 1, col Diff. (95% CI), row Employee Handbook |
| T3 | T2 | C2 | Grade | full sample |  | main | ✓ |  | 3.26 | 0.39 | 0.07 |  | 0.3532 | Table 1, col Diff. (95% CI), row Employee Handbook |
| T3 | C2 |  | Time Taken | full sample |  | reference | ✓ |  | 37.24 | 9.55 |  |  |  | Table 2, col Difference (95% CI), row Employee Handbook |
| T3 | T2 | C2 | Time Taken | full sample |  | main | ✓ |  | 29.41 | 13.42 | -7.84 |  | 0.0 | Table 2, col Difference (95% CI), row Employee Handbook |
| T3 | T2 | C2 | Time Taken | full sample |  | supporting |  |  | 29.41 | 13.42 | 21.1 |  |  | Table 2, col % Diff., row Employee Handbook |
| T3 | C2 |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T3 | T2 | C2 | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.06 |  | -0.05 |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T3 | C2 |  | Slope of GPT-4 on Performance (Grade) | full sample |  | reference | ✓ |  | 0.28 |  |  |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T3 | T2 | C2 | Slope of GPT-4 on Performance (Grade) | full sample |  | main | ✓ |  | 0.34 |  | -0.06 |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T4 | C2 |  | Grade | full sample |  | reference | ✓ |  | 2.92 | 0.69 |  |  |  | Table 1, col Diff. (95% CI), row Client Memo |
| T4 | T2 | C2 | Grade | full sample |  | main | ✓ |  | 2.85 | 0.76 | -0.07 |  | 0.598 | Table 1, col Diff. (95% CI), row Client Memo |
| T4 | C2 |  | Time Taken | full sample |  | reference | ✓ |  | 244.41 | 58.03 |  |  |  | Table 2, col Difference (95% CI), row Client Memo |
| T4 | T2 | C2 | Time Taken | full sample |  | main | ✓ |  | 215.69 | 72.96 | -28.75 |  | 0.0152 | Table 2, col Difference (95% CI), row Client Memo |
| T4 | T2 | C2 | Time Taken | full sample |  | supporting |  |  | 215.69 | 72.96 | 11.8 |  |  | Table 2, col % Diff., row Client Memo |
| T4 | C2 |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.29 |  |  |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T4 | T2 | C2 | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.25 |  | 0.01 |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T4 | C2 |  | Slope of GPT-4 on Performance (Grade) | full sample |  | reference | ✓ |  | 0.32 |  |  |  |  | Table 4, col Difference (95% CI), row Client Memo |
| T4 | T2 | C2 | Slope of GPT-4 on Performance (Grade) | full sample |  | main | ✓ |  | 0.29 |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Client Memo |

### Checks: 67 failing, 37 warnings

- **fail** `tasks[0].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[0].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[1].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].soc_major_group` quote_not_found: quote not found in the PDF text (p. 23): "drafting a short section of an employee handbook that explains employees’ rights, requiring independent legal research."
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 23): "requiring independent legal research."
- **fail** `tasks[2].resources_context` quote_not_found: quote not found in the PDF text (p. 23): "requiring independent legal research."
- **fail** `tasks[2].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[2].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[3].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `tasks[4].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "None"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 59 does not appear in its quote
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[2].arms[0].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[2].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[3].arms[0].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[3].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[4].arms[0].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[4].arms[1].n_arm` number_not_in_quote: n_arm = 30 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 66.8 does not appear in its quote
- **fail** `tasks[1].results[4].stats:sd` number_not_in_quote: sd = 31.09 does not appear in its quote
- **fail** `tasks[2].results[4].stats:sd` number_not_in_quote: sd = 13.42 does not appear in its quote
- **fail** `tasks[3].results[4].stats:sd` number_not_in_quote: sd = 72.96 does not appear in its quote
- **fail** `tasks[0].results[4].effect_value` sign_disagrees: a percent change of +24.1 but the means go from 160.69 to 122.0 (-24.1%): a reduction printed as a positive number
- **fail** `tasks[1].results[4].effect_value` sign_disagrees: a percent change of +32.1 but the means go from 69.72 to 47.59 (-31.7%): a reduction printed as a positive number
- **fail** `tasks[2].results[4].effect_value` sign_disagrees: a percent change of +21.1 but the means go from 37.24 to 29.41 (-21.0%): a reduction printed as a positive number
- **fail** `tasks[3].results[4].effect_value` sign_disagrees: a percent change of +11.8 but the means go from 244.41 to 215.69 (-11.8%): a reduction printed as a positive number
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT-4 (Std. Dev.)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT-4 (Std. Dev.)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT-4 (Std. Dev.)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT-4 (Std. Dev.)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT (95% CI)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT (95% CI)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT (95% CI)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT (95% CI)” of Table 4 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C on O11
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C4 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C4 on O4
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C4 on O3
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T1 vs C4 on O1
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T2 vs C2 on O12
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T2 vs C4 on O2
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T2 vs C4 on O4
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T2 vs C4 on O3
- **info** `estimands[T3]` grid_gap: task T3: no estimand for T2 vs C4 on O1
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T2 vs C2 on O13
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T2 vs C4 on O2
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T2 vs C4 on O4
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T2 vs C4 on O3
- **info** `estimands[T4]` grid_gap: task T4: no estimand for T2 vs C4 on O1
- **info** `estimands[T5]` grid_gap: task T5: no estimand for T3 vs C4 on O6
- **info** `estimands[T5]` grid_gap: task T5: no estimand for T3 vs C4 on O7
- **info** `estimands[T5]` grid_gap: task T5: no estimand for T3 vs C4 on O5
- **info** `estimands[T5]` grid_gap: task T5: no estimand for T3 vs C4 on O8
- **info** `estimands[T5]` grid_gap: task T5: no estimand for T3 vs C4 on O9
- **warn** `estimates[E5_pct]` sign_vs_text: effect 24.1 but the sentence says it went down: “However, we found that AI assistance consistently induced large declines in the amount of time taken”
- **warn** `estimates[E6_pct]` sign_vs_text: effect 32.1 but the sentence says it went down: “However, we found that AI assistance consistently induced large declines in the amount of time taken”
- **warn** `estimates[E7_pct]` sign_vs_text: effect 21.1 but the sentence says it went down: “However, we found that AI assistance consistently induced large declines in the amount of time taken”
- **warn** `estimates[E8_pct]` sign_vs_text: effect 11.8 but the sentence says it went down: “However, we found that AI assistance consistently induced large declines in the amount of time taken”

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 6 of 7; outcomes 13 of 13
- estimands: 9 in both runs, 16 only here, 16 only in r2
- estimates: 20 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2 (15 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 18/20, arms 39/40
- design cells over 0 runs and the primary: 136 agree, 10 settled by a majority (uncertainty marker), 6 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[2].ai_role`: 2 readings, no majority: none (1), None (1)
- `tasks[1].arms[2].ai_role`: 2 readings, no majority: none (1), None (1)
- `tasks[2].arms[2].ai_role`: 2 readings, no majority: none (1), None (1)
- `tasks[3].task_label`: 3 readings, no majority: problem_solving_reasoning (1), advising_recommending (1), writing (1)
- `tasks[3].arms[2].ai_role`: 2 readings, no majority: none (1), None (1)
- `tasks[4].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[4].arms[0].control_type`: 'other_ai' by 2 of 3 readings; also other (1)
- `tasks[4].arms[0].ai_role`: 'none' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[4].arms[0].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[4].arms[0].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[1].ai_role`: 'none' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[4].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[4].arms[1].ai_measure`: None by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[2].ai_role`: 2 readings, no majority: none (1), None (1)
