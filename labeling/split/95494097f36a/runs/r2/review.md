# Split extraction, a trial — Lawyering in the Age of Artificial Intelligence (95494097f36a)

Four passes run 2026-11-17 05:49 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 228,084 input and 81,281 output tokens, about $1.43. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Complaint Drafting | Drafting a complaint for a fictional client to be filed in federal court based on a memo. | Law students | p. 23 ✓ “The first assignment involved drafting a complaint for a fictional client to be filed in federal court” |
| T2 | Contract Drafting | Drafting a simple contract between a homeowner and housepainter. | Law students | p. 23 ✓ “The second task required drafting a simple contract between a homeowner and housepainter.” |
| T3 | Employee Handbook | Drafting a short section of an employee handbook regarding breastfeeding accommodations. | Law students | p. 23 ✓ “The third assignment required participants to draft a short section of an employee handbook that explains employees’ rights” |
| T4 | Client Memo | Drafting an objective, predictive legal memo regarding a product liability issue. | Law students | p. 23 ✓ “The fourth and final task involved a fictional client with a potential product liability issue” |
| T5 | Survey | An anonymous survey completed by participants to report their perceptions of using GPT-4. | Law students | p. 24 ✓ “At the completion of the experiment, all participants were asked to take an anonymous survey regarding their experience.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Group B (Without GPT-4) | No access to GPT-4 for Complaint Drafting | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| T1 | T1 |  |  | Group A (With GPT-4) | Access to GPT-4 for Complaint Drafting | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| C2 | T2 | yes | no_ai_concurrent | Group B (Without GPT-4) | No access to GPT-4 for Contract Drafting | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| T2 | T2 |  |  | Group A (With GPT-4) | Access to GPT-4 for Contract Drafting | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| C3 | T3 | yes | no_ai_concurrent | Group A (Without GPT-4) | No access to GPT-4 for Employee Handbook | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| T3 | T3 |  |  | Group B (With GPT-4) | Access to GPT-4 for Employee Handbook | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| C4 | T4 | yes | no_ai_concurrent | Group A (Without GPT-4) | No access to GPT-4 for Client Memo | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| T4 | T4 |  |  | Group B (With GPT-4) | Access to GPT-4 for Client Memo | Law students |  |  | p. 24 ✓ “Group A used GPT-4 for the contract drafting and complaint drafting tasks, while Group B used GPT-4 for the employee handbook and client memo tasks.” |
| C5 | T5 | yes | other | Group B | Survey responses from Group B | Law students |  |  | p. 25 ✓ “Although the survey was anonymous on a per-respondent basis, we tracked responses separately for Groups A and B” |
| T5 | T5 |  |  | Group A | Survey responses from Group A | Law students |  |  | p. 25 ✓ “Although the survey was anonymous on a per-respondent basis, we tracked responses separately for Groups A and B” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Grade on 4.0 Scale | Grade | up | performance | rating | productivity_quality | output | Grades were assigned based on grading standards and norms at the University of Minnesota Law School... graded in its entirety by a single investigator | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| O2 | Time Taken on Tasks | Minutes | down | performance | duration | productivity_time | worker | each participant was asked to track the time they spent completing each task | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| O3 | Slope of Performance Between Tasks | Slope | neutral | performance | dispersion | performance_dispersion | worker | The difference in the slopes of the blue and red lines measures the extent to which access to GPT-4 flattens performance. | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| O4 | Slope of Time Taken Between Tasks | Slope | neutral | performance | dispersion | performance_dispersion | worker | We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task | p. 36 ✓ “We can conduct the same sort of analysis for the effect of AI assistance on the amount of time taken to complete each task” |
| O5 | Perceived impact on quality of work | Likert scale | up | subjective |  | secondary_outcome | worker | survey questions asked participants to report their perceptions of the impact GPT-4 access had on the quality of their work | p. 40 ✓ “For the assignments on which you had access to GPT-4, to what extent did this access impact the quality of the work that you completed” |
| O6 | Perceived impact on speed | Likert scale | up | subjective |  | secondary_outcome | worker | survey questions asked participants to report their perceptions of the impact GPT-4 access had on the speed | p. 40 ✓ “For the assignments on which you had access to GPT-4, to what extent did this access impact the speed with which you could complete” |
| O7 | Impact on personal satisfaction | Likert scale | up | subjective |  | secondary_outcome | worker | survey questions asked participants to report their perceptions of the impact GPT-4 access had on the personal satisfaction | p. 40 ✓ “For the assignments on which you had access to GPT-4, to what extent did this access impact the personal satisfaction that you experienced” |
| O8 | Perceived improvement in ability to use GPT-4 | Likert scale | up | subjective |  | secondary_outcome | worker | survey question asking whether ability to use GPT-4 effectively for legal drafting improved | p. 41 ✓ “To what extent did you find that your ability to use GPT-4 effectively for legal drafting improved over the course of the experiment?” |
| O9 | Anticipate using tools like GPT-4 in future | Likert scale | up | subjective |  | secondary_outcome | worker | survey question asking extent to which they anticipate using tools like GPT-4 in future | p. 41 ✓ “How did your experience in this experiment impact the extent to which you anticipate using tools like GPT-4 for legal work in the future?” |
| O10 | Perceived helpfulness for complaint drafting | Likert scale | up | subjective |  | secondary_outcome | worker | survey question asking helpfulness for complaint drafting | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the complaint drafting assignment specifically?” |
| O11 | Perceived helpfulness for contract drafting | Likert scale | up | subjective |  | secondary_outcome | worker | survey question asking helpfulness for contract drafting | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the contract drafting assignment specifically?” |
| O12 | Perceived helpfulness for employee handbook | Likert scale | up | subjective |  | secondary_outcome | worker | survey question asking helpfulness for employee handbook | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the Employee Handbook drafting assignment specifically?” |
| O13 | Perceived helpfulness for legal memo | Likert scale | up | subjective |  | secondary_outcome | worker | survey question asking helpfulness for legal memo | p. 41 ✓ “To what extent did you find access to GPT-4 to be helpful for the Legal Memo drafting assignment specifically?” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 1, Figure 18 | In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Grade on 4.0 Scale, for full sample. | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| E1_2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 5, Figure 22 | In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Time Taken on Tasks, for full sample. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| E1_3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 9 | In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Performance Between Tasks, for full sample. | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| E1_4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 13 | In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |
| E2_1 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2, Figure 19 | In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Grade on 4.0 Scale, for full sample. | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| E2_2 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 6, Figure 23 | In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Time Taken on Tasks, for full sample. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| E2_3 | T2 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 10 | In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Performance Between Tasks, for full sample. | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| E2_4 | T2 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 14 | In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |
| E3_1 | T3 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure 20 | In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Grade on 4.0 Scale, for full sample. | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| E3_2 | T3 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 7, Figure 24 | In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Time Taken on Tasks, for full sample. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| E3_3 | T3 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 11 | In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Performance Between Tasks, for full sample. | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| E3_4 | T3 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 15 | In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |
| E4_1 | T4 | T4 vs C4 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 4, Figure 21 | In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Grade on 4.0 Scale, for full sample. | p. 26 ✓ “Table 1: Average Performance at Tasks with and Without GPT-4 (Grade on 4.0 Scale)” |
| E4_2 | T4 | T4 vs C4 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 8, Figure 25 | In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Time Taken on Tasks, for full sample. | p. 29 ✓ “Table 2: Average Time Taken on Tasks with and Without GPT-4 (Minutes)” |
| E4_3 | T4 | T4 vs C4 | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 12 | In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Performance Between Tasks, for full sample. | p. 36 ✓ “Table 3: Slope of Performance Between Tasks 1 and 2 (Grade)” |
| E4_4 | T4 | T4 vs C4 | O4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 16 | In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample. | p. 40 ✓ “Table 4: Slope of GPT-4 on Performance (Grade)” |
| E5_1 | T5 | T5 vs C5 | O5 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Perceived impact on quality of work, for full sample. | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E5_2 | T5 | T5 vs C5 | O6 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Perceived impact on speed, for full sample. | p. 42 ✓ “Group A reported on average that GPT-4 had a larger effect both on the quality and speed of their work.” |
| E5_3 | T5 | T5 vs C5 | O7 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Impact on personal satisfaction, for full sample. | p. 42 ✓ “Participants in Group A also reported a larger boost to personal satisfaction when provided access to GPT-4.” |
| E5_4 | T5 | T5 vs C5 | O8 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Perceived improvement in ability to use GPT-4, for full sample. | p. 42 ✓ “Both groups reported that their ability to use GPT-4 improved over the course of the assignments” |
| E5_5 | T5 | T5 vs C5 | O9 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Anticipate using tools like GPT-4 in future, for full sample. | p. 42 ✓ “participating in the study made them more likely to use GPT-4 for future work.” |
| E5_6 | T5 | T5 vs C5 | O10 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Perceived helpfulness for complaint drafting, for full sample. | p. 42 ✓ “Finally, respondents accurately perceived how useful GPT-4 was for specific tasks.” |
| E5_7 | T5 | T5 vs C5 | O11 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Perceived helpfulness for contract drafting, for full sample. | p. 42 ✓ “Finally, respondents accurately perceived how useful GPT-4 was for specific tasks.” |
| E5_8 | T5 | T5 vs C5 | O12 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Perceived helpfulness for employee handbook, for full sample. | p. 42 ✓ “Finally, respondents accurately perceived how useful GPT-4 was for specific tasks.” |
| E5_9 | T5 | T5 vs C5 | O13 | full sample |  | other |  | Figure 17 | In Survey, Group A versus Group B on Perceived helpfulness for legal memo, for full sample. | p. 42 ✓ “Finally, respondents accurately perceived how useful GPT-4 was for specific tasks.” |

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

Density plot of quality distributions with and without AI for complaint drafting.

### Figure 2 (p. 27) — Figure 2: Quality Distributions with and Without AI—Contract Drafting

Density plot of quality distributions with and without AI for contract drafting.

### Figure 3 (p. 28) — Figure 3: Quality Distributions with and Without AI—Employee Handbook

Density plot of quality distributions with and without AI for employee handbook.

### Figure 4 (p. 28) — Figure 4: Quality Distributions with and Without AI—Client Memo

Density plot of quality distributions with and without AI for client memo.

### Figure 5 (p. 30) — Figure 5: Time Distributions with and Without AI—Complaint Drafting

Density plot of time distributions with and without AI for complaint drafting.

### Figure 6 (p. 31) — Figure 6: Time Distributions with and Without AI—Contract Drafting

Density plot of time distributions with and without AI for contract drafting.

### Figure 7 (p. 31) — Figure 7: Time Distributions with and Without AI—Employee Handbook

Density plot of time distributions with and without AI for employee handbook.

### Figure 8 (p. 32) — Figure 8: Time Distributions with and Without AI—Client Memo

Density plot of time distributions with and without AI for client memo.

### Figure 9 (p. 34) — Figure 9: Task 1 vs. Task 2 Grades—Complaint Drafting

Scatter plot comparing performance across tasks for complaint drafting.

### Figure 10 (p. 34) — Figure 10: Task 1 vs. Task 2 Grades—Contract Drafting

Scatter plot comparing performance across tasks for contract drafting.

### Figure 11 (p. 35) — Figure 11: Task 1 vs. Task 2 Grades—Employee Handbook

Scatter plot comparing performance across tasks for employee handbook.

### Figure 12 (p. 35) — Figure 12: Task 1 vs. Task 2 Grades—Client Memo

Scatter plot comparing performance across tasks for client memo.

### Figure 13 (p. 37) — Figure 13: Task 1 vs. Task 2 Time—Complaint Drafting

Scatter plot comparing time across tasks for complaint drafting.

### Figure 14 (p. 38) — Figure 14: Task 1 vs. Task 2 Time—Contract Drafting

Scatter plot comparing time across tasks for contract drafting.

### Figure 15 (p. 38) — Figure 15: Task 1 vs. Task 2 Time—Employee Handbook

Scatter plot comparing time across tasks for employee handbook.

### Figure 16 (p. 39) — Figure 16: Task 1 vs. Task 2 Time—Client Memo

Scatter plot comparing time across tasks for client memo.

### Figure 17 (p. 41) — Figure 17: Survey Results by Question

Chart displaying results of a survey on AI tool perception.

### Figure 18 (p. 69) — Figure 18: Difference in Grade with Access to AI—Complaint Drafting

Distribution of difference in mean grade for complaint drafting.

### Figure 19 (p. 70) — Figure 19: Difference in Grade with Access to AI—Contract Drafting

Distribution of difference in mean grade for contract drafting.

### Figure 20 (p. 70) — Figure 20: Difference in Grade with Access to AI—Employee Handbook

Distribution of difference in mean grade for employee handbook.

### Figure 21 (p. 71) — Figure 21: Difference in Grade with Access to AI—Client Memo

Distribution of difference in mean grade for client memo.

### Figure 22 (p. 71) — Figure 22: Difference in Time Taken with Access to AI—Complaint Drafting

Distribution of difference in time taken for complaint drafting.

### Figure 23 (p. 72) — Figure 23: Difference in Time Taken with Access to AI—Contract Drafting

Distribution of difference in time taken for contract drafting.

### Figure 24 (p. 72) — Figure 24: Difference in Time Taken with Access to AI—Employee Handbook

Distribution of difference in time taken for employee handbook.

### Figure 25 (p. 73) — Figure 25: Difference in Time Taken with Access to AI—Client Memo

Distribution of difference in time taken for client memo.

### Numbers stated in the text

- p. 7 ✓ “To do so, we randomly assigned sixty students at the University of Minnesota Law School to complete four separate legal tasks (resulting in 240 total task completions), either with or without the assistance of the most advanced general-purpose generative AI tool then available, GPT-4.” — Sample size and tasks
- p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” — Effect size on grade quality
- p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” — Effect size on completion time
- p. 22 ✓ “Over the duration of the study, twenty-two of the participants dropped out because they were unable to complete the entirety of the experiment; as they did so, we replaced them with new participants from the waitlist to ensure that we achieved roughly the target number of sixty study participants.” — Attrition and replacement sample
- p. 23 ✓ “The maximum time permitted for this task was five hours.” — Time limit for first task
- p. 23 ✓ “Participants were instructed to spend no more than two hours on this task.” — Time limit for second task
- p. 23 ✓ “Participants were instructed to limit their work product to a single page and spend no more than one hour on this task.” — Length and time limit for third task
- p. 23 ✓ “Participants were instructed to spend no more than five hours on this task.” — Time limit for fourth task
- p. 42 ✓ “First, our experiment had a relatively small sample size, with fifty-nine participants each completing four tasks.” — Final sample size
- p. 44 ✓ “We recruited upper-level law students rather than laypeople, designed realistic lawyering tasks that took an average of 463.5 minutes (7.725 hours) for participants to complete, and provided several hours of training prior to task completion.” — Average time taken for completion
- p. 44 ✓ “The differences have p-values of 0.44 for class year and 0.92 for grade point average and do not suggest any statistically significant differences between the two groups.” — Balance check p-values
- p. 44 ✓ “The Kolmogorov-Smirnov statistic for class year was 0.14 (p = 0.95) and for grade point average was 0.10 (p = 1.00), again not suggesting any difference between the two groups.” — Balance check test statistics

## c. The estimates mapped to the estimands

### E1_1 — In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Grade on 4.0 Scale, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1_main | main | Table 1, col Diff. (95% CI), row Complaint Drafting | Difference in mean grade with and without GPT-4 |  | 3.14 | 0.59 |  | 3.31 | 0.5 |  | 0.17 | 0.17 | mean_difference | Grade |  | [-0.03, 0.37] | 0.0862 |  |  |  | p. 26 ✓ “\| Complaint Drafting \| 3.14 \| 3.31 \| 0.17 \| 0.0862 \|” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E1_1_main is the main estimate:* Main table reporting the primary performance outcome (Grade) for the Complaint Drafting task.

### E1_2 — In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Time Taken on Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_2_main | main | Table 2, col Difference (95% CI), row Complaint Drafting | Difference in mean time taken with and without GPT-4 |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | -38.77 | -38.77 | mean_difference | Minutes |  | [-64.0, -13.36] | 0.0018 |  |  |  | p. 29 ✓ “\| Complaint Drafting \| 160.69 \| 122.00 \| -38.77 \| 24.1 \| 0.0018 \|” |  |
| E1_2_pct | supporting | Table 2, col % Diff., row Complaint Drafting | Percentage difference in mean time taken with and without GPT-4 |  | 160.69 | 72.38 |  | 122.0 | 66.8 |  | 24.1 | 24.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Complaint Drafting \| 160.69 \| 122.00 \| -38.77 \| 24.1 \| 0.0018 \|” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E1_2_main is the main estimate:* Main table reporting the raw difference in time taken for the Complaint Drafting task.

### E1_3 — In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Performance Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_3_main | main | Table 3, col Difference (95% CI), row Complaint Drafting | Difference in slopes of performance between tasks with and without GPT-4 |  | 0.66 |  |  | 0.16 |  |  | 0.50 | 0.5 | mean_difference | Grade |  | [0.2, 0.84] |  |  |  |  | p. 36 ✓ “\| Complaint Drafting \| 0.66 \| 0.16 \| 0.50 \|” |  |

*Why E1_3_main is the main estimate:* Main table reporting the difference in slopes between tasks for Complaint Drafting.

### E1_4 — In Complaint Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_4_main | main | Table 4, col Difference (95% CI), row Complaint Drafting | Difference in slopes of time taken with and without GPT-4 |  | 0.63 |  |  | 0.6 |  |  | 0.03 | 0.03 | mean_difference | Grade |  | [-0.32, 0.48] |  |  |  |  | p. 40 ✓ “\| Complaint Drafting \| 0.63 \| 0.60 \| 0.03 \|” |  |

*Why E1_4_main is the main estimate:* Main table reporting the difference in slopes of time taken for Complaint Drafting.

### E2_1 — In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Grade on 4.0 Scale, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1_main | main | Table 1, col Diff. (95% CI), row Contract Drafting | Difference in mean grade with and without GPT-4 |  | 3.0 | 0.56 |  | 3.24 | 0.4 |  | 0.24 | 0.24 | mean_difference | Grade |  | [0.07, 0.41] | 0.006 |  |  |  | p. 26 ✓ “\| Contract Drafting \| 3.00 \| 3.24 \| 0.24 \| 0.0060 \|” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E2_1_main is the main estimate:* Main table reporting the primary performance outcome (Grade) for the Contract Drafting task.

### E2_2 — In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Time Taken on Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_2_main | main | Table 2, col Difference (95% CI), row Contract Drafting | Difference in mean time taken with and without GPT-4 |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | -22.40 | -22.4 | mean_difference | Minutes |  | [-33.71, -10.91] | 0.0 |  |  |  | p. 29 ✓ “\| Contract Drafting \| 69.72 \| 47.59 \| -22.40 \| 32.1 \| 0.0000 \|” |  |
| E2_2_pct | supporting | Table 2, col % Diff., row Contract Drafting | Percentage difference in mean time taken with and without GPT-4 |  | 69.72 | 32.0 |  | 47.59 | 31.09 |  | 32.1 | 32.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Contract Drafting \| 69.72 \| 47.59 \| -22.40 \| 32.1 \| 0.0000 \|” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E2_2_main is the main estimate:* Main table reporting the raw difference in time taken for the Contract Drafting task.

### E2_3 — In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Performance Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_3_main | main | Table 3, col Difference (95% CI), row Contract Drafting | Difference in slopes of performance between tasks with and without GPT-4 |  | 0.56 |  |  | 0.19 |  |  | 0.37 | 0.37 | mean_difference | Grade |  | [0.22, 0.74] |  |  |  |  | p. 36 ✓ “\| Contract Drafting \| 0.56 \| 0.19 \| 0.37 \|” |  |

*Why E2_3_main is the main estimate:* Main table reporting the difference in slopes between tasks for Contract Drafting.

### E2_4 — In Contract Drafting, Group A (With GPT-4) versus Group B (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_4_main | main | Table 4, col Difference (95% CI), row Contract Drafting | Difference in slopes of time taken with and without GPT-4 |  | 0.74 |  |  | 0.4 |  |  | 0.34 | 0.34 | mean_difference | Grade |  | [-0.08, 0.68] |  |  |  |  | p. 40 ✓ “\| Contract Drafting \| 0.74 \| 0.40 \| 0.34 \|” |  |

*Why E2_4_main is the main estimate:* Main table reporting the difference in slopes of time taken for Contract Drafting.

### E3_1 — In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Grade on 4.0 Scale, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1_main | main | Table 1, col Diff. (95% CI), row Employee Handbook | Difference in mean grade with and without GPT-4 |  | 3.2 | 0.41 |  | 3.26 | 0.39 |  | 0.07 | 0.07 | mean_difference | Grade |  | [-0.07, 0.21] | 0.3532 |  |  |  | p. 26 ✓ “\| Employee Handbook \| 3.20 \| 3.26 \| 0.07 \| 0.3532 \|” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E3_1_main is the main estimate:* Main table reporting the primary performance outcome (Grade) for the Employee Handbook task.

### E3_2 — In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Time Taken on Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_2_main | main | Table 2, col Difference (95% CI), row Employee Handbook | Difference in mean time taken with and without GPT-4 |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | -7.84 | -7.84 | mean_difference | Minutes |  | [-12.03, -3.74] | 0.0 |  |  |  | p. 29 ✓ “\| Employee Handbook \| 37.24 \| 29.41 \| -7.84 \| 21.1 \| 0.0000 \|” |  |
| E3_2_pct | supporting | Table 2, col % Diff., row Employee Handbook | Percentage difference in mean time taken with and without GPT-4 |  | 37.24 | 9.55 |  | 29.41 | 13.42 |  | 21.1 | 21.1 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Employee Handbook \| 37.24 \| 29.41 \| -7.84 \| 21.1 \| 0.0000 \|” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E3_2_main is the main estimate:* Main table reporting the raw difference in time taken for the Employee Handbook task.

### E3_3 — In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Performance Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_3_main | main | Table 3, col Difference (95% CI), row Employee Handbook | Difference in slopes of performance between tasks with and without GPT-4 |  | 0.01 |  |  | 0.06 |  |  | -0.05 | -0.05 | mean_difference | Grade |  | [-0.33, 0.13] |  |  |  |  | p. 36 ✓ “\| Employee Handbook \| 0.01 \| 0.06 \| -0.05 \|” |  |

*Why E3_3_main is the main estimate:* Main table reporting the difference in slopes between tasks for Employee Handbook.

### E3_4 — In Employee Handbook, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_4_main | main | Table 4, col Difference (95% CI), row Employee Handbook | Difference in slopes of time taken with and without GPT-4 |  | 0.28 |  |  | 0.34 |  |  | -0.06 | -0.06 | mean_difference | Grade |  | [-0.3, 0.71] |  |  |  |  | p. 40 ✓ “\| Employee Handbook \| 0.28 \| 0.34 \| -0.06 \|” |  |

*Why E3_4_main is the main estimate:* Main table reporting the difference in slopes of time taken for Employee Handbook.

### E4_1 — In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Grade on 4.0 Scale, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1_main | main | Table 1, col Diff. (95% CI), row Client Memo | Difference in mean grade with and without GPT-4 |  | 2.92 | 0.69 |  | 2.85 | 0.76 |  | -0.07 | -0.07 | mean_difference | Grade |  | [-0.34, 0.18] | 0.598 |  |  |  | p. 26 ✓ “\| Client Memo \| 2.92 \| 2.85 \| -0.07 \| 0.5980 \|” | p. 8 ✓ “We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” |

*Why E4_1_main is the main estimate:* Main table reporting the primary performance outcome (Grade) for the Client Memo task.

### E4_2 — In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Time Taken on Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_2_main | main | Table 2, col Difference (95% CI), row Client Memo | Difference in mean time taken with and without GPT-4 |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | -28.75 | -28.75 | mean_difference | Minutes |  | [-52.59, -5.05] | 0.0152 |  |  |  | p. 29 ✓ “\| Client Memo \| 244.41 \| 215.69 \| -28.75 \| 11.8 \| 0.0152 \|” |  |
| E4_2_pct | supporting | Table 2, col % Diff., row Client Memo | Percentage difference in mean time taken with and without GPT-4 |  | 244.41 | 58.03 |  | 215.69 | 72.96 |  | 11.8 | 11.8 | percent_change | percent |  |  |  |  |  |  | p. 29 ✓ “\| Client Memo \| 244.41 \| 215.69 \| -28.75 \| 11.8 \| 0.0152 \|” | p. 8 ✓ “However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, -21.1%, and -11.8%).” |

*Why E4_2_main is the main estimate:* Main table reporting the raw difference in time taken for the Client Memo task.

### E4_3 — In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Performance Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_3_main | main | Table 3, col Difference (95% CI), row Client Memo | Difference in slopes of performance between tasks with and without GPT-4 |  | 0.29 |  |  | 0.25 |  |  | 0.01 | 0.01 | mean_difference | Grade |  | [-1.16, 0.06] |  |  |  |  | p. 36 ✓ “\| Client Memo \| 0.29 \| 0.25 \| 0.01 \|” |  |

*Why E4_3_main is the main estimate:* Main table reporting the difference in slopes between tasks for Client Memo.

### E4_4 — In Client Memo, Group B (With GPT-4) versus Group A (Without GPT-4) on Slope of Time Taken Between Tasks, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_4_main | main | Table 4, col Difference (95% CI), row Client Memo | Difference in slopes of time taken with and without GPT-4 |  | 0.32 |  |  | 0.29 |  |  | 0.03 | 0.03 | mean_difference | Grade |  | [-0.22, 0.31] |  |  |  |  | p. 40 ✓ “\| Client Memo \| 0.32 \| 0.29 \| 0.03 \|” |  |

*Why E4_4_main is the main estimate:* Main table reporting the difference in slopes of time taken for Client Memo.

### E5_1 — In Survey, Group A versus Group B on Perceived impact on quality of work, for full sample.

*No estimate mapped.*

### E5_2 — In Survey, Group A versus Group B on Perceived impact on speed, for full sample.

*No estimate mapped.*

### E5_3 — In Survey, Group A versus Group B on Impact on personal satisfaction, for full sample.

*No estimate mapped.*

### E5_4 — In Survey, Group A versus Group B on Perceived improvement in ability to use GPT-4, for full sample.

*No estimate mapped.*

### E5_5 — In Survey, Group A versus Group B on Anticipate using tools like GPT-4 in future, for full sample.

*No estimate mapped.*

### E5_6 — In Survey, Group A versus Group B on Perceived helpfulness for complaint drafting, for full sample.

*No estimate mapped.*

### E5_7 — In Survey, Group A versus Group B on Perceived helpfulness for contract drafting, for full sample.

*No estimate mapped.*

### E5_8 — In Survey, Group A versus Group B on Perceived helpfulness for employee handbook, for full sample.

*No estimate mapped.*

### E5_9 — In Survey, Group A versus Group B on Perceived helpfulness for legal memo, for full sample.

*No estimate mapped.*

### Estimands without a number

- E5_1: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_2: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_3: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_4: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_5: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_6: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_7: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_8: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.
- E5_9: Figure 17 reports survey results using a chart that displays no printed numbers for the estimates.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "online_rct" (p. 22 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "across_person" (p. 24 ✓) |
| unit_of_analysis | "individual" (p. 43 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2023 (p. 22 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 22 ✓) |
| period_end_month | 8 |
| sample_size | 59 (p. 22 ✓) |
| preregistered | "yes" (p. 25 ✓) |
| incentivized | "no" (p. 24 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 7 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Complaint Drafting" |
| task_label | "writing" (p. 68 ✓) |
| soc_major_group | "23" (p. 68 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Group B (Without GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "No access to GPT-4 for Complaint Drafting" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Group A (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Access to GPT-4 for Complaint Drafting" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Contract Drafting" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Group B (Without GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "No access to GPT-4 for Contract Drafting" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Group A (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Access to GPT-4 for Contract Drafting" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Employee Handbook" |
| task_label | "writing" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Group A (Without GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "No access to GPT-4 for Employee Handbook" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Group B (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Access to GPT-4 for Employee Handbook" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Client Memo" |
| task_label | "advising_recommending" (p. 23 ✓) |
| soc_major_group | "23" (p. 23 ✓) |
| task_structure | "open_ended" (p. 25 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Group A (Without GPT-4)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "No access to GPT-4 for Client Memo" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Group B (With GPT-4)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Access to GPT-4 for Client Memo" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 24 ✓) |
| ai_role | "open_ended_assistance" (p. 22 ✓) |
| is_agentic | false (p. 22 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Survey" |
| task_label | "other" [proposed: survey completion] (p. 24 ✓) |
| soc_major_group | "not_applicable" (p. 24 ✓) |
| task_structure | null (p. 24 ✓) |
| task_embodiment | "remote" (p. 22 ✓) |
| task_notes | "A post-experiment survey measuring participants' perceptions and satisfaction." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Group B" |
| is_baseline | true |
| control_type | "other" (p. 25 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Survey responses from Group B" (p. 25 ✓) |
| arm_notes | null |
| ai_model | null (p. 25 ✓) |
| ai_role | "none" (p. 25 ✓) |
| is_agentic | null (p. 25 ✓) |
| ai_measure | null (p. 25 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Group A" |
| is_baseline | false |
| control_type | null (p. 25 ✓) |
| sample_population | "students from the University of Minnesota Law School" (p. 21 ✓) |
| sample_population_type | "students" (p. 21 ✓) |
| sample_expertise | "intermediate" (p. 21 ✓) |
| sample_representativeness | "non_representative_sample" (p. 21 ✓) |
| countries | ["United States"] (p. 21 ✓) |
| n_arm | null (p. 25 ✓) |
| arm_description | "Survey responses from Group A" (p. 25 ✓) |
| arm_notes | null |
| ai_model | null (p. 25 ✓) |
| ai_role | "none" (p. 25 ✓) |
| is_agentic | null (p. 25 ✓) |
| ai_measure | null (p. 25 ✓) |

## The assembled record and its checks

5 task(s), 10 arm(s), 36 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 230/230.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 3.14 | 0.59 |  |  |  | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T1 | T1 | C | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 3.31 | 0.5 | 0.17 |  | 0.0862 | Table 1, col Diff. (95% CI), row Complaint Drafting |
| T1 | C |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 160.69 | 72.38 |  |  |  | Table 2, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Time Taken on Tasks | full sample |  | main | ✓ |  | 122.0 | 66.8 | -38.77 |  | 0.0018 | Table 2, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Time Taken on Tasks | full sample |  | supporting |  |  | 122.0 | 66.8 | 24.1 |  |  | Table 2, col % Diff., row Complaint Drafting |
| T1 | C |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.66 |  |  |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.16 |  | 0.50 |  |  | Table 3, col Difference (95% CI), row Complaint Drafting |
| T1 | C |  | Slope of Time Taken Between Tasks | full sample |  | reference | ✓ |  | 0.63 |  |  |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T1 | T1 | C | Slope of Time Taken Between Tasks | full sample |  | main | ✓ |  | 0.6 |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Complaint Drafting |
| T2 | C2 |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 3.0 | 0.56 |  |  |  | Table 1, col Diff. (95% CI), row Contract Drafting |
| T2 | T2 | C2 | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 3.24 | 0.4 | 0.24 |  | 0.006 | Table 1, col Diff. (95% CI), row Contract Drafting |
| T2 | C2 |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 69.72 | 32.0 |  |  |  | Table 2, col Difference (95% CI), row Contract Drafting |
| T2 | T2 | C2 | Time Taken on Tasks | full sample |  | main | ✓ |  | 47.59 | 31.09 | -22.40 |  | 0.0 | Table 2, col Difference (95% CI), row Contract Drafting |
| T2 | T2 | C2 | Time Taken on Tasks | full sample |  | supporting |  |  | 47.59 | 31.09 | 32.1 |  |  | Table 2, col % Diff., row Contract Drafting |
| T2 | C2 |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.56 |  |  |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T2 | T2 | C2 | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.19 |  | 0.37 |  |  | Table 3, col Difference (95% CI), row Contract Drafting |
| T2 | C2 |  | Slope of Time Taken Between Tasks | full sample |  | reference | ✓ |  | 0.74 |  |  |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T2 | T2 | C2 | Slope of Time Taken Between Tasks | full sample |  | main | ✓ |  | 0.4 |  | 0.34 |  |  | Table 4, col Difference (95% CI), row Contract Drafting |
| T3 | C3 |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 3.2 | 0.41 |  |  |  | Table 1, col Diff. (95% CI), row Employee Handbook |
| T3 | T3 | C3 | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 3.26 | 0.39 | 0.07 |  | 0.3532 | Table 1, col Diff. (95% CI), row Employee Handbook |
| T3 | C3 |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 37.24 | 9.55 |  |  |  | Table 2, col Difference (95% CI), row Employee Handbook |
| T3 | T3 | C3 | Time Taken on Tasks | full sample |  | main | ✓ |  | 29.41 | 13.42 | -7.84 |  | 0.0 | Table 2, col Difference (95% CI), row Employee Handbook |
| T3 | T3 | C3 | Time Taken on Tasks | full sample |  | supporting |  |  | 29.41 | 13.42 | 21.1 |  |  | Table 2, col % Diff., row Employee Handbook |
| T3 | C3 |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T3 | T3 | C3 | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.06 |  | -0.05 |  |  | Table 3, col Difference (95% CI), row Employee Handbook |
| T3 | C3 |  | Slope of Time Taken Between Tasks | full sample |  | reference | ✓ |  | 0.28 |  |  |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T3 | T3 | C3 | Slope of Time Taken Between Tasks | full sample |  | main | ✓ |  | 0.34 |  | -0.06 |  |  | Table 4, col Difference (95% CI), row Employee Handbook |
| T4 | C4 |  | Grade on 4.0 Scale | full sample |  | reference | ✓ |  | 2.92 | 0.69 |  |  |  | Table 1, col Diff. (95% CI), row Client Memo |
| T4 | T4 | C4 | Grade on 4.0 Scale | full sample |  | main | ✓ |  | 2.85 | 0.76 | -0.07 |  | 0.598 | Table 1, col Diff. (95% CI), row Client Memo |
| T4 | C4 |  | Time Taken on Tasks | full sample |  | reference | ✓ |  | 244.41 | 58.03 |  |  |  | Table 2, col Difference (95% CI), row Client Memo |
| T4 | T4 | C4 | Time Taken on Tasks | full sample |  | main | ✓ |  | 215.69 | 72.96 | -28.75 |  | 0.0152 | Table 2, col Difference (95% CI), row Client Memo |
| T4 | T4 | C4 | Time Taken on Tasks | full sample |  | supporting |  |  | 215.69 | 72.96 | 11.8 |  |  | Table 2, col % Diff., row Client Memo |
| T4 | C4 |  | Slope of Performance Between Tasks | full sample |  | reference | ✓ |  | 0.29 |  |  |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T4 | T4 | C4 | Slope of Performance Between Tasks | full sample |  | main | ✓ |  | 0.25 |  | 0.01 |  |  | Table 3, col Difference (95% CI), row Client Memo |
| T4 | C4 |  | Slope of Time Taken Between Tasks | full sample |  | reference | ✓ |  | 0.32 |  |  |  |  | Table 4, col Difference (95% CI), row Client Memo |
| T4 | T4 | C4 | Slope of Time Taken Between Tasks | full sample |  | main | ✓ |  | 0.29 |  | 0.03 |  |  | Table 4, col Difference (95% CI), row Client Memo |

### Checks: 28 failing, 38 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 59 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.59 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 72.38 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 66.8 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 66.8 does not appear in its quote
- **fail** `tasks[1].results[0].stats:sd` number_not_in_quote: sd = 0.56 does not appear in its quote
- **fail** `tasks[1].results[1].stats:sd` number_not_in_quote: sd = 0.4 does not appear in its quote
- **fail** `tasks[1].results[3].stats:sd` number_not_in_quote: sd = 31.09 does not appear in its quote
- **fail** `tasks[1].results[4].stats:sd` number_not_in_quote: sd = 31.09 does not appear in its quote
- **fail** `tasks[2].results[0].stats:sd` number_not_in_quote: sd = 0.41 does not appear in its quote
- **fail** `tasks[2].results[1].stats:sd` number_not_in_quote: sd = 0.39 does not appear in its quote
- **fail** `tasks[2].results[2].stats:sd` number_not_in_quote: sd = 9.55 does not appear in its quote
- **fail** `tasks[2].results[3].stats:sd` number_not_in_quote: sd = 13.42 does not appear in its quote
- **fail** `tasks[2].results[4].stats:sd` number_not_in_quote: sd = 13.42 does not appear in its quote
- **fail** `tasks[3].results[0].stats:sd` number_not_in_quote: sd = 0.69 does not appear in its quote
- **fail** `tasks[3].results[1].stats:sd` number_not_in_quote: sd = 0.76 does not appear in its quote
- **fail** `tasks[3].results[2].stats:sd` number_not_in_quote: sd = 58.03 does not appear in its quote
- **fail** `tasks[3].results[3].stats:sd` number_not_in_quote: sd = 72.96 does not appear in its quote
- **fail** `tasks[3].results[4].stats:sd` number_not_in_quote: sd = 72.96 does not appear in its quote
- **fail** `tasks[0].results[6]` sign_disagrees: effect_value 0.5 has the opposite sign of mean difference -0.5
- **fail** `tasks[0].results[8]` sign_disagrees: effect_value 0.03 has the opposite sign of mean difference -0.03
- **fail** `tasks[1].results[6]` sign_disagrees: effect_value 0.37 has the opposite sign of mean difference -0.37
- **fail** `tasks[1].results[8]` sign_disagrees: effect_value 0.34 has the opposite sign of mean difference -0.34
- **fail** `tasks[2].results[6]` sign_disagrees: effect_value -0.05 has the opposite sign of mean difference 0.05
- **fail** `tasks[2].results[8]` sign_disagrees: effect_value -0.06 has the opposite sign of mean difference 0.06
- **fail** `tasks[3].results[6]` sign_disagrees: effect_value 0.01 has the opposite sign of mean difference -0.04
- **fail** `tasks[3].results[8]` sign_disagrees: effect_value 0.03 has the opposite sign of mean difference -0.03
- **warn** `tasks[0].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.37 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = -64.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = -13.36 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.84 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.48 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.41 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = -33.71 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = -10.91 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.22 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.74 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.08 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.68 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.21 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = -12.03 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = -3.74 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.33 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.13 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.3 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.71 is on the cited page but not in the quote
- **warn** `tasks[3].results[1].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.34 is on the cited page but not in the quote
- **warn** `tasks[3].results[1].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.18 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].effect:ci_low` number_on_page_not_in_quote: ci_low = -52.59 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].effect:ci_high` number_on_page_not_in_quote: ci_high = -5.05 is on the cited page but not in the quote
- **warn** `tasks[3].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = -1.16 is on the cited page but not in the quote
- **warn** `tasks[3].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.06 is on the cited page but not in the quote
- **warn** `tasks[3].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.22 is on the cited page but not in the quote
- **warn** `tasks[3].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.31 is on the cited page but not in the quote
- **warn** `tasks[4].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT-4 (Std. Dev.)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT-4 (Std. Dev.)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT-4 (Std. Dev.)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT-4 (Std. Dev.)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT (95% CI)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT (95% CI)” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “No GPT (95% CI)” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “With GPT (95% CI)” of Table 4 is never cited although the panel is in use
