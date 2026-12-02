# Split extraction, a trial — Can AI help teachers? Experimental evidence on the effects of generative AI use and AI training on teachers’ lesson preparation (a57bcd6a998d)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 152,579 input and 139,412 output tokens, about $1.98. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Task 1 - Intro quiz | prepare an introductory quiz with eight single-choice questions for an integration course | teachers from adult education | p. 11 ✓ “The first task required teachers to prepare an introductory quiz for the first lesson of the integration course in Germany.” |
| T2 | Task 2 - Course mail | write an invitation email to course participants | teachers from adult education | p. 11 ✓ “Teachers had to write an invitation email to course participants of an integration course, containing the topic, purpose and outline of the course.” |
| T3 | Task 3 - Extended textbook exercise | extend a textbook exercise by creating ten analogue sentences | teachers from adult education | p. 11 ✓ “Teachers were asked to extend this textbook exercise by creating ten analogue sentences.” |
| T4 | Task 4 - Text & transfer questions | create five text- and three transfer questions based on a given text about electoral systems | teachers from adult education | p. 11 ✓ “For the last task, teachers had to create five text- and three transfer questions to a given text.” |
| T5 | Pooled experimental tasks | pooled over T1, T2, T3, T4 | teachers from adult education | p. 15 ✓ “Figure 2 displays overall treatment effects (across all four tasks) using estimates from Lasso regressions with regard to the main outcomes” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5 | yes | no_ai_concurrent | Control | instructed to solve each task without GenAI | teachers from adult education | 67 | p. 10 ✓ “Control (C) N = 67 (32.8%)” | p. 11 ✓ “The control group (C) was instructed to solve each task without GenAI but were allowed to use regular tools such as internet search.” |
| T1 | T1, T2, T3, T4, T5 |  |  | ChatGPT | encouraged to use the integrated version of ChatGPT to solve the tasks | teachers from adult education | 65 | p. 10 ✓ “ChatGPT (T1) N = 65 (31.9%)” | p. 12 ✓ “The first treatment involved access to GenAI (participants of T1 and T2). We embedded ChatGPT 4o directly into the experimental environment which was one of the most advanced GenAI models” |
| T2 | T1, T2, T3, T4, T5 |  |  | ChatGPT + Training | access to AI training prior to the experimental tasks | teachers from adult education | 72 | p. 14 ✓ “ChatGPT + Training (T2) N = 67 N = 65 N = 72” | p. 12 ✓ “The second treatment involved access to AI training for participants of T2 prior to the experimental tasks. For this purpose, our research team used instructional materials (videos) of the AI-Campus” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Average quality per task | percentage points or z-standardized | up | performance | rating | productivity_quality | output | blinded expert ratings that were based on a detailed set of criteria | p. 13 ✓ “The quality of the prepared materials was assessed by means of blinded expert ratings that were based on a detailed set of criteria.” |
| O2 | Time on tasks | minutes | down | performance | duration | productivity_time | worker | tracked in milliseconds by the experimental software | p. 13 ✓ “Time was tracked in milliseconds by the experimental software.” |
| O3 | Zero value on task quality | percentage | down | performance | error_count | productivity_quality | worker | result from teachers not submitting any solution to a task | p. 17 ✓ “Zero values could result from teachers not submitting any solution to a task.” |
| O4 | Average words per prompt and task | count | neutral | behaviour |  | adoption_usage | worker | calculated from the recorded prompt strings | p. 19 ✓ “average words per prompt and task, calculated from the recorded prompt strings” |
| O5 | Average number of prompts per task | count | neutral | behaviour |  | adoption_usage | worker | recorded prompt strings by the experimental software | p. 19 ✓ “prompt- and ChatGPT output data recorded by the experimental software.” |
| O6 | Average number of open chats per task | count | neutral | behaviour |  | adoption_usage | worker | recorded by the experimental software | p. 19 ✓ “five metrics related to prompting behavior that were expected to be affected by AI training: ... average number of open chats per task” |
| O7 | TF-IDF cosine similarity between prompts and task description | cosine similarity | neutral | behaviour |  | adoption_usage | worker | calculated in Python, measuring how much context-relevant information of the task is incorporated into a prompt | p. 19 ✓ “TF-IDF cosine similarity between prompts and the task description, quantifying the lexical similarity between written prompts and the task instruction.” |
| O8 | TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers | cosine similarity | neutral | behaviour |  | adoption_usage | worker | calculated in Python, indicating the extent to which generated outputs were retained versus refined or post-curated | p. 19 ✓ “TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers, indicating the extent to which generated outputs were retained versus refined” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T5 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A1, Figure 2 | In Pooled experimental tasks, ChatGPT versus Control on Average quality per task. | p. 15 ✓ “The results show that teachers with access to ChatGPT (T1) solved tasks significantly better than the control group” |
| E2 | T5 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A1, Figure 2 | In Pooled experimental tasks, ChatGPT + Training versus Control on Average quality per task. | p. 15 ✓ “Teachers who received access to ChatGPT and prior AI training (T2) also solved tasks significantly better than the control group” |
| E3 | T5 | T2 vs T1 | O1 | full sample |  | other |  | Table 3, Table A1, Figure 2 | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average quality per task. | p. 15 ✓ “However, teachers with prior AI training (T2) did not solve tasks significantly better (p>0.1) than untrained teachers (T1)” |
| E4 | T5 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A2, Figure 2 | In Pooled experimental tasks, ChatGPT versus Control on Time on tasks. | p. 15 ✓ “teachers with access to ChatGPT (T1) needed on average 34.27 minutes less (p<0.01).” |
| E5 | T5 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A2, Figure 2 | In Pooled experimental tasks, ChatGPT + Training versus Control on Time on tasks. | p. 15 ✓ “Those who received prior AI training (T2) did not only spend 47.37 minutes less on all tasks compared to the control group” |
| E6 | T5 | T2 vs T1 | O2 | full sample |  | other |  | Table 4, Table A2, Figure 2 | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Time on tasks. | p. 15 ✓ “but also needed 13.10 minutes less than untrained teachers (T1) (p<0.05), a significant difference we did not observe for quality.” |
| E7 | T5 | T2 vs T1 | O4 | full sample |  | other |  | Table 5 | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average words per prompt and task. | p. 19 ✓ “First, trained teachers used 32 more words per prompt and task on average (p < 0.05).” |
| E8 | T5 | T2 vs T1 | O5 | full sample |  | other |  | Table 5 | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average number of prompts per task. | p. 19 ✓ “Second, they required 0.46 fewer prompts per task (p < 0.05)” |
| E9 | T5 | T2 vs T1 | O6 | full sample |  | other |  | Table 5 | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average number of open chats per task. | p. 19 ✓ “There were no significant differences in the number of open chat sessions per task or the similarity between submitted task answers and ChatGPT’s output.” |
| E10 | T5 | T2 vs T1 | O7 | full sample |  | other |  | Table 5 | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on TF-IDF cosine similarity between prompts and task description. | p. 19 ✓ “demonstrated higher similarity between their prompts and the task instructions (p < 0.05).” |
| E11 | T5 | T2 vs T1 | O8 | full sample |  | other |  | Table 5 | In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers. | p. 19 ✓ “Trained and untrained teachers edited ChatGPT’s output to a similar degree, as there was no significant difference between the similarity of ChatGPT outputs and submitted answers.” |
| E12 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A3, Figure 3 | In Task 1 - Intro quiz, ChatGPT versus Control on Average quality per task. | p. 23 ✓ “Table A3. Regressions of quality (z-standardized) on treatment status: Task - Intro quiz.” |
| E13 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A3, Figure 3 | In Task 1 - Intro quiz, ChatGPT + Training versus Control on Average quality per task. | p. 17 ✓ “Notably, AI training did lead to small improvements in quality on task one and three (0.16, and 0.17 SD increase) which however were not statistically significant” |
| E14 | T1 | T2 vs T1 | O1 | full sample |  | other |  | Table 3, Table A3, Figure 3 | In Task 1 - Intro quiz, ChatGPT + Training versus ChatGPT on Average quality per task. | p. 16 ✓ “Echoing the previous findings, no significant differences in task quality were found between T1 and T2 on any of the tasks.” |
| E15 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A7, Figure 4 | In Task 1 - Intro quiz, ChatGPT versus Control on Time on tasks. | p. 17 ✓ “Herein, teachers in T1 required 19.69 minutes less and teachers in T2 25.27 minutes less than the control group to complete the task.” |
| E16 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A7, Figure 4 | In Task 1 - Intro quiz, ChatGPT + Training versus Control on Time on tasks. | p. 25 ✓ “Table A7. Regressions of time in minutes on treatment status: Task - Intro quiz.” |
| E17 | T1 | T2 vs T1 | O2 | full sample |  | other |  | Table 4, Table A7, Figure 4 | In Task 1 - Intro quiz, ChatGPT + Training versus ChatGPT on Time on tasks. | p. 18 ✓ “Trained teachers required 5.58 minutes less on task one and 2.57 minutes less on task four to complete the respective task.” |
| E18 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A4, Figure 3 | In Task 2 - Course mail, ChatGPT versus Control on Average quality per task. | p. 16 ✓ “The results indicate that the main drivers of the difference in overall task quality between the control group (C) and both treatment groups (T1 & T2) are the second” |
| E19 | T2 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A4, Figure 3 | In Task 2 - Course mail, ChatGPT + Training versus Control on Average quality per task. | p. 24 ✓ “Table A4. Regressions of quality (z-standardized) on treatment status: Task - Course mail.” |
| E20 | T2 | T2 vs T1 | O1 | full sample |  | other |  | Table 3, Table A4, Figure 3 | In Task 2 - Course mail, ChatGPT + Training versus ChatGPT on Average quality per task. | p. 17 ✓ “In sum, access to ChatGPT improved task quality on two out of four tasks, while AI training did not lead to further quality improvements on any of the tasks.” |
| E21 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A8, Figure 4 | In Task 2 - Course mail, ChatGPT versus Control on Time on tasks. | p. 25 ✓ “Table A8. Regressions of time in minutes on treatment status: Task - Course mail.” |
| E22 | T2 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A8, Figure 4 | In Task 2 - Course mail, ChatGPT + Training versus Control on Time on tasks. | p. 18 ✗ “In contrast, the effect sizes for the other tasks are less pronounced, showing speed improvements between 3.22 to 9.17 minutes when comparing T1 and T2 with the control group.” |
| E23 | T2 | T2 vs T1 | O2 | full sample |  | other |  | Table 4, Table A8, Figure 4 | In Task 2 - Course mail, ChatGPT + Training versus ChatGPT on Time on tasks. | p. 18 ✓ “The results also show that teachers with prior AI training (T2) generally required less time to complete the tasks than untrained teachers (T1)” |
| E24 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A5, Figure 3 | In Task 3 - Extended textbook exercise, ChatGPT versus Control on Average quality per task. | p. 16 ✓ “In contrast, the effect sizes for the first ("Intro Quiz") and third (“Extend textbook exercise”) tasks are a lot smaller and insignificant, ranging from 0.04 to 0.22 (p>0.1).” |
| E25 | T3 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A5, Figure 3 | In Task 3 - Extended textbook exercise, ChatGPT + Training versus Control on Average quality per task. | p. 24 ✓ “Table A5. Regressions of quality (z-standardized) on treatment status: Task - Extended textbook exercise.” |
| E26 | T3 | T2 vs T1 | O1 | full sample |  | other |  | Table 3, Table A5, Figure 3 | In Task 3 - Extended textbook exercise, ChatGPT + Training versus ChatGPT on Average quality per task. | p. 17 ✓ “Figure 3. Treatment effects on quality at task-level - estimates from LASSO regression. — Bar chart displaying quality effects separated by the four tasks.” |
| E27 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A9, Figure 4 | In Task 3 - Extended textbook exercise, ChatGPT versus Control on Time on tasks. | p. 17 ✓ “Specifically, teachers with access to ChatGPT (T1) were significantly faster than the control group in three out of four tasks (p<0.05)” |
| E28 | T3 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A9, Figure 4 | In Task 3 - Extended textbook exercise, ChatGPT + Training versus Control on Time on tasks. | p. 25 ✓ “Table A9. Regressions of time in minutes on treatment status: Task - Extended textbook exercise.” |
| E29 | T3 | T2 vs T1 | O2 | full sample |  | other |  | Table 4, Table A9, Figure 4 | In Task 3 - Extended textbook exercise, ChatGPT + Training versus ChatGPT on Time on tasks. | p. 18 ✓ “Figure 4. Treatment effects on time at task-level - estimates from LASSO regression. — Bar chart showing time effects separately across the four tasks.” |
| E30 | T4 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A6, Figure 3 | In Task 4 - Text & transfer questions, ChatGPT versus Control on Average quality per task. | p. 17 ✓ “As the treatment effect on the fourth task (“Text & transfer questions”) was particularly large (0.87 SD increase), we examined whether this could be attributable” |
| E31 | T4 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3, Table A6, Figure 3 | In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Average quality per task. | p. 24 ✓ “Table A6. Regressions of quality (z-standardized) on treatment status: Task - Text & transfer questions.” |
| E32 | T4 | T2 vs T1 | O1 | full sample |  | other |  | Table 3, Table A6, Figure 3 | In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Average quality per task. | p. 14 ✓ “Table 3. Means (SDs in parentheses) of quality on experimental tasks. Values indicate percentage points of total points achieved.” |
| E33 | T4 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A10, Figure 4 | In Task 4 - Text & transfer questions, ChatGPT versus Control on Time on tasks. | p. 26 ✓ “Table A10. Regressions of time in minutes on treatment status: Task - Text & transfer questions.” |
| E34 | T4 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 4, Table A10, Figure 4 | In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Time on tasks. | p. 17 ✓ “while teachers with prior training (T2) were always significantly faster (p<0.05).” |
| E35 | T4 | T2 vs T1 | O2 | full sample |  | other |  | Table 4, Table A10, Figure 4 | In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Time on tasks. | p. 18 ✓ “and 2.57 minutes less on task four to complete the respective task.” |
| E36 | T4 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Task 4 - Text & transfer questions, ChatGPT versus Control on Zero value on task quality. | p. 17 ✓ “While 7.69 % of teachers in T1, and 13.89 % of teachers in T2 had a zero value on task quality, 23.88 % of teachers in the control group obtained a zero value, a statistically significant difference” |
| E37 | T4 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Zero value on task quality. | p. 17 ✓ “This difference can explain the size of the treatment effect and can be interpreted as a sign of fatigue in the control group.” |
| E38 | T4 | T2 vs T1 | O3 | full sample |  | other |  |  | In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Zero value on task quality. | p. 17 ✓ “On the fourth task, zero values were indeed unequally distributed.” |

## b. The exhibits as printed

### Table 1 (p. 10) — Table 1. Summary statistics of covariates and test for systematic differences.

Cells found on the page: 60/60 (table_cells).

|  | Control (C) N = 67 (32.8%) | ChatGPT (T1) N = 65 (31.9%) | ChatGPT + Training (T2) N = 72 (35.3%) | p-value |
|---|---|---|---|---|
| Categorical variables |  |  |  |  |
| Ever used GenAI before |  |  |  |  |
| No | 10 (15.2%) | 14 (21.5%) | 19 (26.4%) | 0.271 |
| Yes | 56 (84.8%) | 51 (78.5%) | 53 (73.6%) |  |
| Frequency of using GenAI in the last 4 weeks |  |  |  |  |
| Never | 17 (25.8%) | 18 (27.7%) | 26 (36.1%) | 0.299 |
| 1-3 times per month | 21 (31.8%) | 25 (38.5%) | 22 (30.6%) |  |
| 1-3 times per week | 16 (24.2%) | 16 (24.6%) | 10 (13.9%) |  |
| Daily | 12 (18.2%) | 6 (9.2%) | 14 (19.4%) |  |
| Perceived knowledge on the functioning of GenAI |  |  |  |  |
| Low | 16 (24.2%) | 21 (32.3%) | 23 (31.9%) | 0.515 |
| High | 50 (75.8%) | 44 (67.7%) | 49 (68.1%) |  |
| Perceived knowledge on the use of GenAI |  |  |  |  |
| Low | 28 (41.8%) | 20 (30.8%) | 32 (44.4%) | 0.228 |
| High | 39 (58.2%) | 45 (69.2%) | 40 (55.6%) |  |
| Previous Trainings on GenAI |  |  |  |  |
| No | 38 (57.6%) | 43 (66.2%) | 53 (73.6%) | 0.139 |
| Yes | 28 (42.4%) | 22 (33.8%) | 19 (26.4%) |  |
| Female |  |  |  |  |
| Males | 27 (40.3%) | 27 (41.5%) | 31 (43.1%) | 0.947 |
| Females | 40 (59.7%) | 38 (58.5%) | 41 (56.9%) |  |
| High school degree |  |  |  |  |
| No | 18 (26.9%) | 17 (26.2%) | 19 (26.4%) | 0.996 |
| Yes | 49 (73.1%) | 48 (73.8%) | 53 (73.6%) |  |
| College degree |  |  |  |  |
| No | 15 (22.4%) | 16 (24.6%) | 14 (19.4%) | 0.764 |
| Yes | 52 (77.6%) | 49 (75.4%) | 58 (80.6%) |  |
| Metric variables |  |  |  |  |
| Age | 51.82 (11.68) | 52.05 (10.85) | 51.26 (10.51) | 0.913 |
| Gross monthly income last year | 3426.30 (2470.30) | 3398.40 (3129.18) | 4060.24 (3365.44) | 0.362 |
| Teaching experience in adult education (years) | 15.06 (10.63) | 15.18 (9.18) | 12.68 (8.81) | 0.221 |
| Hours spent for employment in adult education last year | 28.30 (17.56) | 23.98 (17.01) | 26.69 (19.16) | 0.425 |
| Test on information and communication technology-related skills (ICT) | 0.29 (0.95) | 0.06 (0.91) | 0.36 (1.13) | 0.272 |
| Test on technological-pedagogical knowledge (TPK) | 0.76 (2.91) | -0.22 (2.67) | 0.82 (2.88) | 0.081 |

*Notes:* N = 204. Continuous variables: Mean (Standard deviation): p-value from linear regression. Categorical variables: Frequency (Percent%): p-value from Pearson test. All variables were collected prior to the experimental phase.

### Table 2 (p. 14) — Table 2. Interrater reliability (Pearson's r) for each experimental task.

Cells found on the page: 8/8 (table_cells).

|  | Intro quiz | Course mail | Ext. textbook exercise | Text & transfer questions |
|---|---|---|---|---|
| Persons with zero points excluded | 0.90 | 0.83 | 0.90 | 0.82 |
| Full sample | 0.96 | 0.92 | 0.98 | 0.92 |

### Table 3 (p. 14) — Table 3. Means (SDs in parentheses) of quality on experimental tasks. Values indicate percentage points of total points achieved. 0 = 0 % of total points achieved; 1 = 100 % of total points achieved.

Cells found on the page: 15/15 (table_cells).

|  | Control (C) N = 67 | ChatGPT (T1) N = 65 | ChatGPT + Training (T2) N = 72 |
|---|---|---|---|
| Average quality per task | 0.52 (0.26) | 0.62 (0.23) | 0.67 (0.25) |
| Task - Intro quiz | 0.59 (0.33) | 0.58 (0.30) | 0.67 (0.31) |
| Task - Course mail | 0.52 (0.26) | 0.64 (0.22) | 0.68 (0.26) |
| Task - Extended textbook exercise | 0.52 (0.38) | 0.51 (0.33) | 0.58 (0.33) |
| Task - Text & transfer questions | 0.44 (0.32) | 0.75 (0.29) | 0.77 (0.33) |

*Notes:* N = 204.

### Table 4 (p. 14) — Table 4. Means (SDs in parentheses) of time in minutes on experimental tasks.

Cells found on the page: 15/15 (table_cells).

|  | Control (C) N = 67 | ChatGPT (T1) N = 65 | ChatGPT + Training (T2) N = 72 |
|---|---|---|---|
| Total time on tasks | 89.62 (49.52) | 53.72 (34.10) | 42.36 (24.48) |
| Task - Intro quiz | 37.91 (22.76) | 18.22 (20.60) | 12.64 (9.60) |
| Task - Course mail | 18.54 (13.21) | 10.36 (6.17) | 9.37 (5.89) |
| Task - Extended textbook exercise | 17.29 (17.24) | 13.68 (10.23) | 11.46 (8.63) |
| Task - Text & transfer questions | 15.88 (15.42) | 11.46 (7.10) | 8.90 (5.07) |

*Notes:* N = 204.

### Table 5 (p. 19) — Table 5. Means (SDs in parentheses) of prompting behavior across experimental groups.

Cells found on the page: 15/15 (table_cells).

|  | ChatGPT (T1) N = 65 | ChatGPT + Training (T2) N = 72 | p-value |
|---|---|---|---|
| Average words per prompt and task | 116.11 (73.34) | 148.11 (82.26) | 0.018 |
| Average number of prompts per task | 2.40 (1.33) | 1.94 (1.32) | 0.048 |
| Average number of open chats per task | 1.17 (0.39) | 1.10 (0.27) | 0.181 |
| TF-IDF cosine similarity between prompts and task description | 0.43 (0.15) | 0.51 (0.19) | 0.011 |
| TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers | 0.73 (0.22) | 0.76 (0.21) | 0.405 |

*Notes:* N = 137 P-values from linear bivariate regressions.

### Table A1 (p. 23) — Table A1. Regressions of average quality per task (z-standardized) on treatment status.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | -0.311 * | -0.368 ** |
| Control (C) (SE) |  |  | 0.017 | 0.002 |
| ChatGPT (T1) | 0.311 * | 0.368 ** |  |  |
| ChatGPT (T1) (SE) | 0.017 | 0.002 |  |  |
| ChatGPT + Training (T2) | 0.481 *** | 0.418 *** | 0.171 | 0.050 |
| ChatGPT + Training (T2) (SE) | 0.000 | 0.001 | 0.176 | 0.689 |
| Intercept | -0.216 * | 0.154 | 0.094 | 0.522 |
| Intercept (SE) | 0.025 | 0.661 | 0.277 | 0.133 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A2 (p. 23) — Table A2. Regressions of total time on tasks (minutes) on treatment status.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | 35.900 *** | 34.266 *** |
| Control (C) (SE) |  |  | 0.000 | 0.000 |
| ChatGPT (T1) | -35.900 *** രാവിലെ | -34.266 *** |  |  |
| ChatGPT (T1) (SE) | (.000) | 0.000 |  |  |
| ChatGPT + Training (T2) | -47.256 *** | -47.370 *** | -11.357 * | -13.104 * |
| ChatGPT + Training (T2) (SE) | (.000) | 0.000 | 0.028 | 0.014 |
| Intercept | 89.620 *** | 96.851 *** | 53.721 *** | 62.586 *** |
| Intercept (SE) | 0.000 | 0.000 | 0.000 | 0.000 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A3 (p. 23) — Table A3. Regressions of quality (z-standardized) on treatment status: Task - Intro quiz.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | 0.051 | -0.041 |
| Control (C) (SE) |  |  | 0.766 | 0.811 |
| ChatGPT (T1) | -0.051 | 0.041 |  |  |
| ChatGPT (T1) (SE) | 0.766 | 0.811 |  |  |
| ChatGPT + Training (T2) | 0.233 | 0.199 | 0.284 | 0.157 |
| ChatGPT + Training (T2) (SE) | 0.166 | 0.219 | 0.082 | 0.337 |
| Intercept | -0.016 | 0.509 | -0.066 | 0.550 |
| Intercept (SE) | 0.899 | 0.220 | 0.569 | 0.157 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A4 (p. 24) — Table A4. Regressions of quality (z-standardized) on treatment status: Task - Course mail.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | -0.482 ** | -0.549 *** |
| Control (C) (SE) |  |  | 0.003 | 0.000 |
| ChatGPT (T1) | 0.482 ** | 0.549 *** |  |  |
| ChatGPT (T1) (SE) | 0.003 | 0.000 |  |  |
| ChatGPT + Training (T2) | 0.618 *** | 0.606 *** | 0.135 | 0.057 |
| ChatGPT + Training (T2) (SE) | 0.000 | 0.000 | 0.389 | 0.716 |
| Intercept | -0.343 ** | 0.455 | 0.139 | 1.004 *** |
| Intercept (SE) | 0.005 | 0.145 | 0.178 | 0.001 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A5 (p. 24) — Table A5. Regressions of quality (z-standardized) on treatment status: Task - Extended textbook exercise.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | 0.042 | -0.047 |
| Control (C) (SE) |  |  | 0.811 | 0.788 |
| ChatGPT (T1) | -0.042 | 0.047 |  |  |
| ChatGPT (T1) (SE) | 0.811 | 0.788 |  |  |
| ChatGPT + Training (T2) | 0.167 | 0.221 | 0.209 | 0.174 |
| ChatGPT + Training (T2) (SE) | 0.335 | 0.183 | 0.194 | 0.279 |
| Intercept | 0.023 | 0.058 | -0.019 | 0.105 |
| Intercept (SE) | 0.861 | 0.891 | 0.871 | 0.813 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A6 (p. 24) — Table A6. Regressions of quality (z-standardized) on treatment status: Task - Text & transfer questions.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | -0.852 *** | -0.869 *** |
| Control (C) (SE) |  |  | 0.000 | 0.000 |
| ChatGPT (T1) | 0.852 *** | 0.869 *** |  |  |
| ChatGPT (T1) (SE) | 0.000 | 0.000 |  |  |
| ChatGPT + Training (T2) | 0.907 *** | 0.871 *** | 0.055 | 0.002 |
| ChatGPT + Training (T2) (SE) | 0.000 | 0.000 | 0.713 | 0.986 |
| Intercept | -0.530 *** | -0.813 *** | 0.322 ** | 0.056 |
| Intercept (SE) | 0.000 | 0.000 | 0.002 | 0.791 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A7 (p. 25) — Table A7. Regressions of time in minutes on treatment status: Task - Intro quiz.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | 19.693 *** | 19.693 *** |
| Control (C) (SE) |  |  | 0.000 | 0.000 |
| ChatGPT (T1) | -19.693 *** | -19.693 *** |  |  |
| ChatGPT (T1) (SE) | 0.000 | 0.000 |  |  |
| ChatGPT + Training (T2) | -25.269 *** | -25.269 *** | -5.576 * | -5.576 * |
| ChatGPT + Training (T2) (SE) | 0.000 | 0.000 | 0.047 | 0.047 |
| Intercept | 37.913 *** | 37.913 *** | 18.220 *** | 18.220 *** |
| Intercept (SE) | 0.000 | 0.000 | 0.000 | 0.000 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A8 (p. 25) — Table A8. Regressions of time in minutes on treatment status: Task - Course mail.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | 8.176 *** | 8.176 *** |
| Control (C) (SE) |  |  | 0.000 | 0.000 |
| ChatGPT (T1) | -8.176 *** | -8.176 *** |  |  |
| ChatGPT (T1) (SE) | 0.000 | 0.000 |  |  |
| ChatGPT + Training (T2) | -9.171 *** | -9.171 *** | -0.995 | -0.995 |
| ChatGPT + Training (T2) (SE) | 0.000 | 0.000 | 0.337 | 0.337 |
| Intercept | 18.537 *** | 18.537 *** | 10.362 *** | 10.362 *** |
| Intercept (SE) | 0.000 | 0.000 | 0.000 | 0.000 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A9 (p. 25) — Table A9. Regressions of time in minutes on treatment status: Task - Extended textbook exercise.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | 3.613 | 3.217 |
| Control (C) (SE) |  |  | 0.143 | 0.203 |
| ChatGPT (T1) | -3.613 | -3.217 |  |  |
| ChatGPT (T1) (SE) | 0.143 | 0.203 |  |  |
| ChatGPT + Training (T2) | -5.832 * | -5.843 * | -2.220 | -2.626 |
| ChatGPT + Training (T2) (SE) | 0.013 | 0.012 | 0.174 | 0.117 |
| Intercept | 17.290 *** | 15.207 *** | 13.677 *** | 11.990 *** |
| Intercept (SE) | 0.000 | 0.000 | 0.000 | 0.001 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Table A10 (p. 26) — Table A10. Regressions of time in minutes on treatment status: Task - Text & transfer questions.

Cells found on the page: 32/32 (table_cells).

|  | Bivariate - C as ref | Lasso - C as ref | Bivariate - T1 as ref | Lasso - T1 as ref |
|---|---|---|---|---|
| Experimental Groups |  |  |  |  |
| Control (C) |  |  | 4.418 * | 4.246 * |
| Control (C) (SE) |  |  | 0.035 | 0.035 |
| ChatGPT (T1) | -4.418 * | -4.246 * |  |  |
| ChatGPT (T1) (SE) | 0.035 | 0.035 |  |  |
| ChatGPT + Training (T2) | -6.984 *** | -6.811 *** | -2.566 * | -2.566 * |
| ChatGPT + Training (T2) (SE) | 0.001 | 0.000 | 0.017 | 0.015 |
| Intercept | 15.879 *** | 12.847 *** | 11.461 *** | 8.601 *** |
| Intercept (SE) | 0.000 | 0.000 | 0.000 | 0.000 |
| N | 204 | 204 | 204 | 204 |

*Notes:* Bivariate and Lasso-regressions. P-values in parentheses; significance levels indicated as: *** p<.001, ** p<.01, * p<.05.

### Figure 1 (p. 7) — Figure 1. Study design.

Diagram depicting the experimental design and group assignment.

### Figure 2 (p. 16) — Figure 2. Treatment effects on main outcomes - estimates from LASSO regression.

Bar chart showing overall treatment effects on task quality and preparation time.

### Figure 3 (p. 17) — Figure 3. Treatment effects on quality at task-level - estimates from LASSO regression.

Bar chart displaying quality effects separated by the four tasks.

### Figure 4 (p. 18) — Figure 4. Treatment effects on time at task-level - estimates from LASSO regression.

Bar chart showing time effects separately across the four tasks.

### Numbers stated in the text

- p. 4 ✓ “In fact, a representative survey suggests that up to 69 % of teachers would like to receive support or training to properly navigate the technology (Laak & Aru, 2024).” — Percentage of teachers who desire AI training
- p. 4 ✓ “Hence, we conducted a preregistered randomized controlled trial with N = 204 teachers from adult education to investigate whether GenAI (ChatGPT) can effectively support lesson preparation, and whether prior participation in AI training is beneficial.” — Number of teachers in the randomized controlled trial
- p. 4 ✓ “All teachers completed four incentivized tasks related to lesson preparation - crafting an introductory quiz, writing a course mail, extending a textbook exercise and creating text and transfer questions .” — Number of tasks completed by teachers
- p. 5 ✓ “In a study by Rutherford et al. (2025), elementary mathematics teachers (N = 8) used ChatGPT to prepare math classes that incorporated pupils’ interests.” — Sample size of an earlier study on math teachers
- p. 5 ✓ “In a design -based study with in-service teachers (N = 34), the integration of GenAI (ChatGPT) fostered more e laborated and synthesis -oriented discussions within teacher communities and significantly strengthened teachers’ professional agency while designing instruction.” — Sample size of an earlier study on in-service teachers
- p. 5 ✓ “Contradictory to those studies, interviews of secondary education teachers (N = 57) revealed that GenAI outputs require substantial additional effort and time to become suitable for classroom use.” — Sample size of an earlier study on secondary education teachers
- p. 6 ✓ “Roy et al. (2024) examined the effectiveness of using ChatGPT for lesson preparation among secondary school science teachers (N=259) in England.” — Sample size of an earlier field experiment
- p. 6 ✓ “Randomization was conducted at school -level, where 34 schools (129 teachers) were randomly allocated to a ChatGPT group and 34 schools (130 teachers) to a non -GenAI group.” — Number of schools and teachers in experimental groups from an earlier study
- p. 6 ✓ “Results indicated that teachers in the ChatGPT group needed 31% less time to prepare lessons compared to the control group.” — Reduction in preparation time found in an earlier study
- p. 6 ✓ “For example, early meta-analytical findings (Vaccaro et al., 2024) based on experimental studies (N=106) suggest that human-AI collaboration can lead to worse performance on decision -making tasks.” — Number of experimental studies in a previous meta-analysis
- p. 6 ✓ “Similarly, an experimental study by Noy & Zhang (2023) examined if GenAI could effectively support marketers, consultants or managers (N=453) during incentivized writing tasks.” — Sample size of an earlier experimental study in other professions
- p. 6 ✓ “Using a two -group between-subjects design, results indicated that access to GenAI increased output quality by 18 % while decreasing time necessary to complete the tasks by 40 %.” — Increase in output quality and decrease in time found in a prior non-education study
- p. 7 ✓ “They received 10 € per task if they uploaded a solution file (up to 40 € if all four tasks were solved) and an addition of 30 € if the study was successfully completed.” — Incentive payments provided for completing the experimental tasks
- p. 9 ✓ “While 39.71 % are teaching language- or integration courses, the remaining portion is teaching in various domains such as IT, health care, arts, psychology or marketing.” — Percentage of teachers teaching language or integration courses
- p. 9 ✓ “Overall, N = 269 teachers registered for the study (n = 96 (C), n = 87 (T1), n = 86 (T2)).” — Initial number of teachers who registered for the study
- p. 9 ✓ “N = 20 teachers had to be excluded due to invalid observations, as those interrupted the study during the experimental tasks.” — Number of teachers excluded due to interrupting tasks
- p. 9 ✓ “Additionally, N = 4 teachers were excluded as those changed the experimental group using another study link from a reminder mail.” — Number of teachers excluded for switching experimental groups
- p. 9 ✓ “The stated exclusions led to a remaining sample size of N = 245 teachers (n = 87 (C), n = 77 (T1), n = 81 (T2)).” — Remaining sample size after initial exclusions
- p. 9 ✓ “Out of those, N = 226 reached the experimental tasks (n = 82 (C), n = 70 (T1), n = 74 (T2)), while N = 208 completed the first task (n = 68 (C), n = 66 (T1), n = 74 (T2)).” — Number of teachers who reached and completed the first task
- p. 9 ✓ “Finally, N = 204 teachers completed all four experimental tasks (n = 67 (C), n = 65 (T1), n = 72 (T2)).” — Final analytical sample size of teachers completing all tasks
- p. 9 ✓ “Table 1 shows information on 14 covariates across experimental groups and additionally tests for systematic group differences using joint significance tests .” — Number of covariates analyzed for balance
- p. 11 ✓ “They were supposed to be solvable with and without GenAI in a reasonable amount of time (maximum estimated time of about 30 minutes per task for the control group) .” — Maximum estimated minutes per task for control group
- p. 11 ✓ “After specifying those objectives, tasks were designed in collaboration with two experts from adult education.” — Number of experts consulted for task design
- p. 11 ✓ “Additionally, four teachers with a background in integration - and language courses were interviewed to get a better idea of typical day -to-day tasks in their domains.” — Number of teachers interviewed about typical tasks
- p. 11 ✓ “Specifically, teachers had to prepare eight single -choice questions which were supposed to cover the foundational topics of the integration course: a) Politics, b) History (from WW2 onwards), and c) German Society.” — Number of single-choice questions to be prepared for the first task
- p. 11 ✓ “The single-choice questions must contain three distractors and one correct solution.” — Number of distractors and correct solutions required per question
- p. 11 ✓ “This exercise consisted of five sentences where learners must decide whether to capitalize a verb .” — Number of sentences in the original textbook exercise
- p. 11 ✓ “Teachers were asked to extend this textbook exercise by creating ten analogue sentences.” — Number of analogue sentences teachers had to create
- p. 11 ✓ “For the last task, teachers had to create five text- and three transfer questions to a given text.” — Number of text and transfer questions to create in the final task
- p. 11 ✓ “We used a variable incentive scheme, offering up to 70 €: Teachers would receive 10 € per solved task (up to 40 € if all four tasks were solved) and an addition of 30 € if the study was successfully completed.” — Details of the variable financial incentive scheme
- p. 11 ✓ “Out of 67 teachers in the control group, only two admitted having used GenAI for task completion.” — Number of control group teachers who admitted using GenAI
- p. 13 ✓ “Teachers of T2 spent on average 45 .21 minutes (SD = 32.25) watching instructional videos and key-learnings.” — Average time spent by treated teachers on training videos
- p. 13 ✓ “55.56 % of teachers reported that they were mostly or completely familiar with module one (fundamentals of GenAI), while only 35 % were mostly or completely familiar with module two (practical use of GenAI).” — Proportion of teachers familiar with the AI training modules
- p. 13 ✓ “After the input phase, teachers entered a practice phase (module three) including five exercises on prompt design.” — Number of practical exercises in the AI training
- p. 13 ✓ “On average, teachers spent 30.1 minutes in the practice session (SD = 19.47).” — Average minutes spent in the practical prompt training session
- p. 13 ✓ “47.22 % of teachers rated the training as “very good”, 45.83 % as “good” and the remaining 7 % as “satisfactory” or worse.” — Distribution of teacher ratings for the AI training quality
- p. 13 ✓ “Additionally, scores of certain observations were permuted, where for example, only a maximum of three single -choice questions on a specific topic (e.g. politics) could contribute to the quality score of the task.” — Maximum number of questions on a topic that count towards quality score
- p. 13 ✓ “We employed two raters per task, hence eight raters in total were involved in the process.” — Number of raters employed per task and in total
- p. 14 ✓ “Reliability coefficients range from r = .82 to r = . 9, indicating high reliability.” — Range of Pearson correlation values for interrater reliability
- p. 15 ✓ “The results show that teachers with access to ChatGPT (T1) solved tasks significantly better than the control group (p<0.01) which is indicated by a 0.37 standard deviation increase in average task quality, a small to moderate effect.” — Standard deviation increase in average task quality for T1
- p. 15 ✓ “Teachers who received access to ChatGPT and prior AI training (T2) also solved tasks significantly better than the control group (p<0.01) which is evident by an even stronger increase of 0.42 standard deviations.” — Standard deviation increase in average task quality for T2
- p. 15 ✓ “However, teachers with prior AI training (T2) did not solve tasks significantly better (p>0.1) than untrained teachers (T1) which is indicated by a small difference in task quality of 0.05 standard deviations.” — Quality effect difference between trained and untrained AI users
- p. 15 ✓ “While teachers in the control group needed on average 90 minutes to complete all experimental tasks, teachers with access to ChatGPT (T1) needed on average 34.27 minutes less (p<0.01).” — Overall task completion time for control and absolute time reduction for T1
- p. 15 ✓ “Those who received prior AI training (T2) did not only spend 47.37 minutes less on all tasks compared to the control group (p<0.01) but also needed 13.10 minutes less than untrained teachers (T1) (p<0.05), a significant difference we did not observe for quality.” — Absolute time reductions on tasks for T2 vs Control and T2 vs T1
- p. 15 ✓ “Teachers of T1 required 34 % less time, and teachers of T2 49 % less time than the control group.” — Percentage reduction in preparation time for T1 and T2 relative to control
- p. 15 ✓ “Additionally prior AI training led to a time improvement of 21 % compared to untrained teachers.” — Relative time improvement for trained users compared to untrained users
- p. 16 ✓ “The effect sizes range from 0.55 to 0.87 standard deviation increases (p<0.01).” — Effect size ranges for improvements in quality for tasks two and four
- p. 16 ✓ “In contrast, the effect sizes for the first ("Intro Quiz") and third (“Extend textbook exercise”) tasks are a lot smaller and insignificant, ranging from 0.04 to 0.22 (p>0.1).” — Effect size ranges for quality improvements in tasks one and three
- p. 17 ✓ “As the treatment effect on the fourth task (“Text & transfer questions”) was particularly large (0.87 SD increase), we examined whether this could be attributable to a disproportionate distribution of zero values across experimental groups.” — Quality treatment effect magnitude on the fourth experimental task
- p. 17 ✓ “While 7.69 % of teachers in T1, and 13.89 % of teachers in T2 had a zero value on task quality, 23.88 % of teachers in the control group obtained a zero value, a statistically significant difference (p<0.05).” — Percentage of zero scores on task 4 quality by experimental group
- p. 17 ✓ “Herein, teachers in T1 required 19.69 minutes less and teachers in T2 25.27 minutes less than the control group to complete the task .” — Reductions in time spent completing the first experimental task
- p. 18 ✓ “The results also show that teachers with prior AI training (T2) generally required less time to complete the tasks than untrained teachers (T1) , with significant differences in two tasks (p<0.05) : Trained teachers required 5.58 minutes less on task one and 2.57 minutes less on task four to complete the respective task.” — Significant task-specific time reductions achieved by AI training compared to basic AI access
- p. 19 ✓ “First, trained teachers used 32 more words per prompt and task on average (p < 0.05).” — Difference in average word count per prompt for trained teachers
- p. 19 ✓ “Second, they required 0.46 fewer prompts per task (p < 0.05) and third, demonstrated higher similarity between their prompts and the task instructions (p < 0.05).” — Difference in average number of prompts used per task by trained teachers
- p. 20 ✓ “This was demonstrated by small-to-moderate improvements in task quality and a 34 % reduction in preparation time.” — Total overall preparation time reduction utilizing GenAI without training
- p. 20 ✓ “The use of GenAI led to an increase in task quality on two out of four lesson preparation tasks but never led to inferior task quality.” — Number of tasks on which GenAI increased preparation quality
- p. 20 ✓ “AI training did not further improve task quality but led to an additional 21 % reduction in preparation time compared to untrained teachers.” — Preparation time reduction from participating in AI training

## c. The estimates mapped to the estimands

### E1 — In Pooled experimental tasks, ChatGPT versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_T3 | supporting | Table 3, col ChatGPT (T1) N = 65, row Average quality per task | Raw means | 67 | 0.52 | 0.26 | 65 | 0.62 | 0.23 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Average quality per task \| 0.52 (0.26) \| 0.62 (0.23) \| 0.67 (0.25)” |  |
| E1_A1_Biv | robustness | Table A1, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate linear regression |  | -0.216 |  |  |  |  | 204 | 0.311 * | 0.311 | regression_coefficient | SDs | 0.017 |  |  |  |  |  | p. 23 ✓ “ChatGPT (T1) \| 0.311 * \| 0.368 **” |  |
| E1_A1_Las | main | Table A1, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 0.154 |  |  |  |  | 204 | 0.368 ** | 0.368 | regression_coefficient | SDs | 0.002 |  |  |  |  |  | p. 23 ✓ “ChatGPT (T1) \| 0.311 * \| 0.368 **” | p. 15 ✓ “The results show that teachers with access to ChatGPT (T1) solved tasks significantly better than the control group (p<0.01) which is indicated by a 0.37 standard deviation increase in average task quality” |

*Why E1_A1_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E2 — In Pooled experimental tasks, ChatGPT + Training versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_T3 | supporting | Table 3, col ChatGPT + Training (T2) N = 72, row Average quality per task | Raw means | 67 | 0.52 | 0.26 | 72 | 0.67 | 0.25 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Average quality per task \| 0.52 (0.26) \| 0.62 (0.23) \| 0.67 (0.25)” |  |
| E2_A1_Biv | robustness | Table A1, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | -0.216 |  |  |  |  | 204 | 0.481 *** | 0.481 | regression_coefficient | SDs | 0.0 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.481 *** \| 0.418 *** \| 0.171 \| 0.050” |  |
| E2_A1_Las | main | Table A1, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.154 |  |  |  |  | 204 | 0.418 *** | 0.418 | regression_coefficient | SDs | 0.001 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.481 *** \| 0.418 *** \| 0.171 \| 0.050” | p. 15 ✓ “Teachers who received access to ChatGPT and prior AI training (T2) also solved tasks significantly better than the control group (p<0.01) which is evident by an even stronger increase of 0.42 standard deviations.” |

*Why E2_A1_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E3 — In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_T3 | supporting | Table 3, col ChatGPT + Training (T2) N = 72, row Average quality per task | Raw means | 65 | 0.62 | 0.23 | 72 | 0.67 | 0.25 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Average quality per task \| 0.52 (0.26) \| 0.62 (0.23) \| 0.67 (0.25)” |  |
| E3_A1_Biv | robustness | Table A1, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | 0.094 |  |  |  |  | 204 | 0.171 | 0.171 | regression_coefficient | SDs | 0.176 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.481 *** \| 0.418 *** \| 0.171 \| 0.050” |  |
| E3_A1_Las | main | Table A1, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.522 |  |  |  |  | 204 | 0.050 | 0.05 | regression_coefficient | SDs | 0.689 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.481 *** \| 0.418 *** \| 0.171 \| 0.050” | p. 15 ✓ “However, teachers with prior AI training (T2) did not solve tasks significantly better (p>0.1) than untrained teachers (T1) which is indicated by a small difference in task quality of 0.05 standard deviations.” |

*Why E3_A1_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E4 — In Pooled experimental tasks, ChatGPT versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_T4 | supporting | Table 4, col ChatGPT (T1) N = 65, row Total time on tasks | Raw means | 67 | 89.62 | 49.52 | 65 | 53.72 | 34.1 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Total time on tasks \| 89.62 (49.52) \| 53.72 (34.10) \| 42.36 (24.48)” |  |
| E4_A2_Biv | robustness | Table A2, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate linear regression |  | 89.62 |  |  |  |  | 204 | -35.900 *** രാവിലെ | -35.9 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 23 ✓ “ChatGPT (T1) \| -35.900 *** രാവിലെ \| -34.266 ***” |  |
| E4_A2_Las | main | Table A2, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 96.851 |  |  |  |  | 204 | -34.266 *** | -34.266 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 23 ✓ “ChatGPT (T1) \| -35.900 *** രാവിലെ \| -34.266 ***” | p. 15 ✓ “While teachers in the control group needed on average 90 minutes to complete all experimental tasks, teachers with access to ChatGPT (T1) needed on average 34.27 minutes less (p<0.01).” |
| E4_text | supporting | text | Percent change |  | 90.0 |  |  |  |  |  | 34 % | -34.0 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “Teachers of T1 required 34 % less time” |  |

*Why E4_A2_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E5 — In Pooled experimental tasks, ChatGPT + Training versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_T4 | supporting | Table 4, col ChatGPT + Training (T2) N = 72, row Total time on tasks | Raw means | 67 | 89.62 | 49.52 | 72 | 42.36 | 24.48 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Total time on tasks \| 89.62 (49.52) \| 53.72 (34.10) \| 42.36 (24.48)” |  |
| E5_A2_Biv | robustness | Table A2, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | 89.62 |  |  |  |  | 204 | -47.256 *** | -47.256 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| -47.256 *** \| -47.370 *** \| -11.357 * \| -13.104 *” |  |
| E5_A2_Las | main | Table A2, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 96.851 |  |  |  |  | 204 | -47.370 *** | -47.37 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| -47.256 *** \| -47.370 *** \| -11.357 * \| -13.104 *” | p. 15 ✓ “Those who received prior AI training (T2) did not only spend 47.37 minutes less on all tasks compared to the control group (p<0.01)” |
| E5_text | supporting | text | Percent change |  | 90.0 |  |  |  |  |  | 49 % | -49.0 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “and teachers of T2 49 % less time than the control group.” |  |

*Why E5_A2_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E6 — In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_T4 | supporting | Table 4, col ChatGPT + Training (T2) N = 72, row Total time on tasks | Raw means | 65 | 53.72 | 34.1 | 72 | 42.36 | 24.48 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Total time on tasks \| 89.62 (49.52) \| 53.72 (34.10) \| 42.36 (24.48)” |  |
| E6_A2_Biv | robustness | Table A2, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | 53.721 |  |  |  |  | 204 | -11.357 * | -11.357 | regression_coefficient | minutes | 0.028 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| -47.256 *** \| -47.370 *** \| -11.357 * \| -13.104 *” |  |
| E6_A2_Las | main | Table A2, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 62.586 |  |  |  |  | 204 | -13.104 * | -13.104 | regression_coefficient | minutes | 0.014 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| -47.256 *** \| -47.370 *** \| -11.357 * \| -13.104 *” | p. 15 ✓ “but also needed 13.10 minutes less than untrained teachers (T1) (p<0.05)” |
| E6_text | supporting | text | Percent change |  |  |  |  |  |  |  | 21 % | -21.0 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “Additionally prior AI training led to a time improvement of 21 % compared to untrained teachers.” |  |

*Why E6_A2_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E7 — In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average words per prompt and task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 5, col ChatGPT + Training (T2) N = 72, row Average words per prompt and task | Raw mean comparison | 65 | 116.11 | 73.34 | 72 | 148.11 | 82.26 | 137 | 32 | 32.0 | mean_difference | words |  |  | 0.018 | < 0.05 |  |  | p. 19 ✓ “Average words per prompt and task \| 116.11 (73.34) \| 148.11 (82.26) \| 0.018” | p. 19 ✓ “First, trained teachers used 32 more words per prompt and task on average (p < 0.05).” |

*Why E7_main is the main estimate:* Only specification presented for this outcome

### E8 — In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average number of prompts per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 5, col ChatGPT + Training (T2) N = 72, row Average number of prompts per task | Raw mean comparison | 65 | 2.4 | 1.33 | 72 | 1.94 | 1.32 | 137 | 0.46 | -0.46 | mean_difference | prompts |  |  | 0.048 | < 0.05 |  |  | p. 19 ✓ “Average number of prompts per task \| 2.40 (1.33) \| 1.94 (1.32) \| 0.048” | p. 19 ✓ “Second, they required 0.46 fewer prompts per task (p < 0.05)” |

*Why E8_main is the main estimate:* Only specification presented for this outcome

### E9 — In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on Average number of open chats per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 5, col ChatGPT + Training (T2) N = 72, row Average number of open chats per task | Raw mean comparison | 65 | 1.17 | 0.39 | 72 | 1.1 | 0.27 | 137 |  |  |  |  |  |  | 0.181 |  |  |  | p. 19 ✓ “Average number of open chats per task \| 1.17 (0.39) \| 1.10 (0.27) \| 0.181” |  |

*Why E9_main is the main estimate:* Only specification presented for this outcome

### E10 — In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on TF-IDF cosine similarity between prompts and task description.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 5, col ChatGPT + Training (T2) N = 72, row TF-IDF cosine similarity between prompts and task description | Raw mean comparison | 65 | 0.43 | 0.15 | 72 | 0.51 | 0.19 | 137 |  |  |  |  |  |  | 0.011 |  |  |  | p. 19 ✓ “TF-IDF cosine similarity between prompts and task description \| 0.43 (0.15) \| 0.51 (0.19) \| 0.011” |  |

*Why E10_main is the main estimate:* Only specification presented for this outcome

### E11 — In Pooled experimental tasks, ChatGPT + Training versus ChatGPT on TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 5, col ChatGPT + Training (T2) N = 72, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers | Raw mean comparison | 65 | 0.73 | 0.22 | 72 | 0.76 | 0.21 | 137 |  |  |  |  |  |  | 0.405 |  |  |  | p. 19 ✓ “TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers \| 0.73 (0.22) \| 0.76 (0.21) \| 0.405” |  |

*Why E11_main is the main estimate:* Only specification presented for this outcome

### E12 — In Task 1 - Intro quiz, ChatGPT versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_T3 | supporting | Table 3, col ChatGPT (T1) N = 65, row Task - Intro quiz | Raw means | 67 | 0.59 | 0.33 | 65 | 0.58 | 0.3 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Intro quiz \| 0.59 (0.33) \| 0.58 (0.30) \| 0.67 (0.31)” |  |
| E12_A3_Biv | robustness | Table A3, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate linear regression |  | -0.016 |  |  |  |  | 204 | -0.051 | -0.051 | regression_coefficient | SDs | 0.766 |  |  |  |  |  | p. 23 ✓ “ChatGPT (T1) \| -0.051 \| 0.041” |  |
| E12_A3_Las | main | Table A3, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 0.509 |  |  |  |  | 204 | 0.041 | 0.041 | regression_coefficient | SDs | 0.811 |  |  |  |  |  | p. 23 ✓ “ChatGPT (T1) \| -0.051 \| 0.041” | p. 16 ✓ “In contrast, the effect sizes for the first ("Intro Quiz") and third (“Extend textbook exercise”) tasks are a lot smaller and insignificant, ranging from 0.04 to 0.22 (p>0.1).” |

*Why E12_A3_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E13 — In Task 1 - Intro quiz, ChatGPT + Training versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_T3 | supporting | Table 3, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz | Raw means | 67 | 0.59 | 0.33 | 72 | 0.67 | 0.31 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Intro quiz \| 0.59 (0.33) \| 0.58 (0.30) \| 0.67 (0.31)” |  |
| E13_A3_Biv | robustness | Table A3, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | -0.016 |  |  |  |  | 204 | 0.233 | 0.233 | regression_coefficient | SDs | 0.166 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.233 \| 0.199 \| 0.284 \| 0.157” |  |
| E13_A3_Las | main | Table A3, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.509 |  |  |  |  | 204 | 0.199 | 0.199 | regression_coefficient | SDs | 0.219 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.233 \| 0.199 \| 0.284 \| 0.157” | p. 16 ✓ “In contrast, the effect sizes for the first ("Intro Quiz") and third (“Extend textbook exercise”) tasks are a lot smaller and insignificant, ranging from 0.04 to 0.22 (p>0.1).” |

*Why E13_A3_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E14 — In Task 1 - Intro quiz, ChatGPT + Training versus ChatGPT on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_T3 | supporting | Table 3, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz | Raw means | 65 | 0.58 | 0.3 | 72 | 0.67 | 0.31 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Intro quiz \| 0.59 (0.33) \| 0.58 (0.30) \| 0.67 (0.31)” |  |
| E14_A3_Biv | robustness | Table A3, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | -0.066 |  |  |  |  | 204 | 0.284 | 0.284 | regression_coefficient | SDs | 0.082 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.233 \| 0.199 \| 0.284 \| 0.157” |  |
| E14_A3_Las | main | Table A3, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.55 |  |  |  |  | 204 | 0.157 | 0.157 | regression_coefficient | SDs | 0.337 |  |  |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) \| 0.233 \| 0.199 \| 0.284 \| 0.157” |  |

*Why E14_A3_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E15 — In Task 1 - Intro quiz, ChatGPT versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_T4 | supporting | Table 4, col ChatGPT (T1) N = 65, row Task - Intro quiz | Raw means | 67 | 37.91 | 22.76 | 65 | 18.22 | 20.6 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Intro quiz \| 37.91 (22.76) \| 18.22 (20.60) \| 12.64 (9.60)” |  |
| E15_A7_Biv | robustness | Table A7, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate linear regression |  | 37.913 |  |  |  |  | 204 | -19.693 *** | -19.693 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 25 ✓ “ChatGPT (T1) \| -19.693 *** \| -19.693 ***” |  |
| E15_A7_Las | main | Table A7, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 37.913 |  |  |  |  | 204 | -19.693 *** | -19.693 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 25 ✓ “ChatGPT (T1) \| -19.693 *** \| -19.693 ***” | p. 17 ✓ “Herein, teachers in T1 required 19.69 minutes less and teachers in T2 25.27 minutes less than the control group to complete the task .” |

*Why E15_A7_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E16 — In Task 1 - Intro quiz, ChatGPT + Training versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_T4 | supporting | Table 4, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz | Raw means | 67 | 37.91 | 22.76 | 72 | 12.64 | 9.6 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Intro quiz \| 37.91 (22.76) \| 18.22 (20.60) \| 12.64 (9.60)” |  |
| E16_A7_Biv | robustness | Table A7, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | 37.913 |  |  |  |  | 204 | -25.269 *** | -25.269 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) \| -25.269 *** \| -25.269 *** \| -5.576 * \| -5.576 *” |  |
| E16_A7_Las | main | Table A7, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 37.913 |  |  |  |  | 204 | -25.269 *** | -25.269 | regression_coefficient | minutes | 0.0 |  |  |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) \| -25.269 *** \| -25.269 *** \| -5.576 * \| -5.576 *” | p. 17 ✓ “Herein, teachers in T1 required 19.69 minutes less and teachers in T2 25.27 minutes less than the control group to complete the task .” |

*Why E16_A7_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E17 — In Task 1 - Intro quiz, ChatGPT + Training versus ChatGPT on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_T4 | supporting | Table 4, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz | Raw means | 65 | 18.22 | 20.6 | 72 | 12.64 | 9.6 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Intro quiz \| 37.91 (22.76) \| 18.22 (20.60) \| 12.64 (9.60)” |  |
| E17_A7_Biv | robustness | Table A7, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | 18.22 |  |  |  |  | 204 | -5.576 * | -5.576 | regression_coefficient | minutes | 0.047 |  |  |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) \| -25.269 *** \| -25.269 *** \| -5.576 * \| -5.576 *” |  |
| E17_A7_Las | main | Table A7, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 18.22 |  |  |  |  | 204 | -5.576 * | -5.576 | regression_coefficient | minutes | 0.047 |  |  |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) \| -25.269 *** \| -25.269 *** \| -5.576 * \| -5.576 *” | p. 18 ✓ “Trained teachers required 5.58 minutes less on task one” |

*Why E17_A7_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E18 — In Task 2 - Course mail, ChatGPT versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_T3 | supporting | Table 3, col ChatGPT (T1) N = 65, row Task - Course mail | Raw means | 67 | 0.52 | 0.26 | 65 | 0.64 | 0.22 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Course mail \| 0.52 (0.26) \| 0.64 (0.22) \| 0.68 (0.26)” |  |
| E18_A4_Biv | robustness | Table A4, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate linear regression |  | -0.343 |  |  |  |  | 204 | 0.482 ** | 0.482 | regression_coefficient | SDs | 0.003 |  |  |  |  |  | p. 24 ✓ “ChatGPT (T1) \| 0.482 ** \| 0.549 ***” |  |
| E18_A4_Las | main | Table A4, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 0.455 |  |  |  |  | 204 | 0.549 *** | 0.549 | regression_coefficient | SDs | 0.0 |  |  |  |  |  | p. 24 ✓ “ChatGPT (T1) \| 0.482 ** \| 0.549 ***” | p. 16 ✓ “The effect sizes range from 0.55 to 0.87 standard deviation increases (p<0.01).” |

*Why E18_A4_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E19 — In Task 2 - Course mail, ChatGPT + Training versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_T3 | supporting | Table 3, col ChatGPT + Training (T2) N = 72, row Task - Course mail | Raw means | 67 | 0.52 | 0.26 | 72 | 0.68 | 0.26 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “Task - Course mail \| 0.52 (0.26) \| 0.64 (0.22) \| 0.68 (0.26)” |  |
| E19_A4_Biv | robustness | Table A4, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate linear regression |  | -0.343 |  |  |  |  | 204 | 0.618 *** | 0.618 | regression_coefficient | SDs | 0.0 |  |  |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) \| 0.618 *** \| 0.606 *** \| 0.135 \| 0.057” |  |
| E19_A4_Las | main | Table A4, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.455 |  |  |  |  | 204 | 0.606 *** | 0.606 | regression_coefficient | SDs | 0.0 |  |  |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) \| 0.618 *** \| 0.606 *** \| 0.135 \| 0.057” | p. 16 ✓ “The effect sizes range from 0.55 to 0.87 standard deviation increases (p<0.01).” |

*Why E19_A4_Las is the main estimate:* The results section quotes the Lasso estimates as the primary findings

### E20 — In Task 2 - Course mail, ChatGPT + Training versus ChatGPT on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 1.004 |  |  |  |  | 204 | 0.057 | 0.057 | regression_coefficient | SDs |  |  | 0.716 |  |  |  | p. 24 ✓ “0.057” |  |
| E20_2 | robustness | Table A4, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 0.139 |  |  |  |  | 204 | 0.135 | 0.135 | regression_coefficient | SDs |  |  | 0.389 |  |  |  | p. 24 ✓ “0.135” |  |
| E20_3 | robustness | Table 3, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Course mail | Descriptive means | 65 | 0.64 | 0.22 | 72 | 0.68 | 0.26 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “0.64 (0.22) / 0.68 (0.26)” |  |

*Why E20_1 is the main estimate:* The authors state in the text that treatment effects were calculated using Lasso regressions, which are also displayed in the main figures.

### E21 — In Task 2 - Course mail, ChatGPT versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table A8, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 18.537 |  |  |  |  | 204 | -8.176 *** | -8.176 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “-8.176 ***” |  |
| E21_2 | robustness | Table A8, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate regression |  | 18.537 |  |  |  |  | 204 | -8.176 *** | -8.176 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “-8.176 ***” |  |
| E21_3 | robustness | Table 4, col Control (C) / ChatGPT (T1), row Task - Course mail | Descriptive means | 67 | 18.54 | 13.21 | 65 | 10.36 | 6.17 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “18.54 (13.21) / 10.36 (6.17)” |  |

*Why E21_1 is the main estimate:* The authors preferred Lasso regressions for their main estimates of treatment effects.

### E22 — In Task 2 - Course mail, ChatGPT + Training versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table A8, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 18.537 |  |  |  |  | 204 | -9.171 *** | -9.171 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “-9.171 ***” |  |
| E22_2 | robustness | Table A8, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 18.537 |  |  |  |  | 204 | -9.171 *** | -9.171 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “-9.171 ***” |  |
| E22_3 | robustness | Table 4, col Control (C) / ChatGPT + Training (T2), row Task - Course mail | Descriptive means | 67 | 18.54 | 13.21 | 72 | 9.37 | 5.89 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “18.54 (13.21) / 9.37 (5.89)” |  |

*Why E22_1 is the main estimate:* Preferred Lasso specification.

### E23 — In Task 2 - Course mail, ChatGPT + Training versus ChatGPT on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 10.362 |  |  |  |  | 204 | -0.995 | -0.995 | regression_coefficient | minutes |  |  | 0.337 |  |  |  | p. 25 ✓ “-0.995” |  |
| E23_2 | robustness | Table A8, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 10.362 |  |  |  |  | 204 | -0.995 | -0.995 | regression_coefficient | minutes |  |  | 0.337 |  |  |  | p. 25 ✓ “-0.995” |  |
| E23_3 | robustness | Table 4, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Course mail | Descriptive means | 65 | 10.36 | 6.17 | 72 | 9.37 | 5.89 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “10.36 (6.17) / 9.37 (5.89)” |  |

*Why E23_1 is the main estimate:* Preferred Lasso specification.

### E24 — In Task 3 - Extended textbook exercise, ChatGPT versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table A5, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 0.058 |  |  |  |  | 204 | 0.047 | 0.047 | regression_coefficient | SDs |  |  | 0.788 |  |  |  | p. 24 ✓ “0.047” |  |
| E24_2 | robustness | Table A5, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate regression |  | 0.023 |  |  |  |  | 204 | -0.042 | -0.042 | regression_coefficient | SDs |  |  | 0.811 |  |  |  | p. 24 ✓ “-0.042” |  |
| E24_3 | robustness | Table 3, col Control (C) / ChatGPT (T1), row Task - Extended textbook exercise | Descriptive means | 67 | 0.52 | 0.38 | 65 | 0.51 | 0.33 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “0.52 (0.38) / 0.51 (0.33)” |  |

*Why E24_1 is the main estimate:* Preferred Lasso specification.

### E25 — In Task 3 - Extended textbook exercise, ChatGPT + Training versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table A5, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.058 |  |  |  |  | 204 | 0.221 | 0.221 | regression_coefficient | SDs |  |  | 0.183 |  |  |  | p. 24 ✓ “0.221” |  |
| E25_2 | robustness | Table A5, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 0.023 |  |  |  |  | 204 | 0.167 | 0.167 | regression_coefficient | SDs |  |  | 0.335 |  |  |  | p. 24 ✓ “0.167” |  |
| E25_3 | robustness | Table 3, col Control (C) / ChatGPT + Training (T2), row Task - Extended textbook exercise | Descriptive means | 67 | 0.52 | 0.38 | 72 | 0.58 | 0.33 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “0.52 (0.38) / 0.58 (0.33)” |  |

*Why E25_1 is the main estimate:* Preferred Lasso specification.

### E26 — In Task 3 - Extended textbook exercise, ChatGPT + Training versus ChatGPT on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.105 |  |  |  |  | 204 | 0.174 | 0.174 | regression_coefficient | SDs |  |  | 0.279 |  |  |  | p. 24 ✓ “0.174” |  |
| E26_2 | robustness | Table A5, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate regression |  | -0.019 |  |  |  |  | 204 | 0.209 | 0.209 | regression_coefficient | SDs |  |  | 0.194 |  |  |  | p. 24 ✓ “0.209” |  |
| E26_3 | robustness | Table 3, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Extended textbook exercise | Descriptive means | 65 | 0.51 | 0.33 | 72 | 0.58 | 0.33 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “0.51 (0.33) / 0.58 (0.33)” |  |

*Why E26_1 is the main estimate:* Preferred Lasso specification.

### E27 — In Task 3 - Extended textbook exercise, ChatGPT versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table A9, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 15.207 |  |  |  |  | 204 | -3.217 | -3.217 | regression_coefficient | minutes |  |  | 0.203 |  |  |  | p. 25 ✓ “-3.217” |  |
| E27_2 | robustness | Table A9, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate regression |  | 17.29 |  |  |  |  | 204 | -3.613 | -3.613 | regression_coefficient | minutes |  |  | 0.143 |  |  |  | p. 25 ✓ “-3.613” |  |
| E27_3 | robustness | Table 4, col Control (C) / ChatGPT (T1), row Task - Extended textbook exercise | Descriptive means | 67 | 17.29 | 17.24 | 65 | 13.68 | 10.23 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “17.29 (17.24) / 13.68 (10.23)” |  |

*Why E27_1 is the main estimate:* Preferred Lasso specification.

### E28 — In Task 3 - Extended textbook exercise, ChatGPT + Training versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table A9, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 15.207 |  |  |  |  | 204 | -5.843 * | -5.843 | regression_coefficient | minutes |  |  | 0.012 |  |  |  | p. 25 ✓ “-5.843 *” |  |
| E28_2 | robustness | Table A9, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 17.29 |  |  |  |  | 204 | -5.832 * | -5.832 | regression_coefficient | minutes |  |  | 0.013 |  |  |  | p. 25 ✓ “-5.832 *” |  |
| E28_3 | robustness | Table 4, col Control (C) / ChatGPT + Training (T2), row Task - Extended textbook exercise | Descriptive means | 67 | 17.29 | 17.24 | 72 | 11.46 | 8.63 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “17.29 (17.24) / 11.46 (8.63)” |  |

*Why E28_1 is the main estimate:* Preferred Lasso specification.

### E29 — In Task 3 - Extended textbook exercise, ChatGPT + Training versus ChatGPT on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 11.99 |  |  |  |  | 204 | -2.626 | -2.626 | regression_coefficient | minutes |  |  | 0.117 |  |  |  | p. 25 ✓ “-2.626” |  |
| E29_2 | robustness | Table A9, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 13.677 |  |  |  |  | 204 | -2.220 | -2.22 | regression_coefficient | minutes |  |  | 0.174 |  |  |  | p. 25 ✓ “-2.220” |  |
| E29_3 | robustness | Table 4, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Extended textbook exercise | Descriptive means | 65 | 13.68 | 10.23 | 72 | 11.46 | 8.63 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “13.68 (10.23) / 11.46 (8.63)” |  |

*Why E29_1 is the main estimate:* Preferred Lasso specification.

### E30 — In Task 4 - Text & transfer questions, ChatGPT versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table A6, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | -0.813 |  |  |  |  | 204 | 0.869 *** | 0.869 | regression_coefficient | SDs |  |  | 0.0 |  |  |  | p. 24 ✓ “0.869 ***” |  |
| E30_2 | robustness | Table A6, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate regression |  | -0.53 |  |  |  |  | 204 | 0.852 *** | 0.852 | regression_coefficient | SDs |  |  | 0.0 |  |  |  | p. 24 ✓ “0.852 ***” |  |
| E30_3 | robustness | Table 3, col Control (C) / ChatGPT (T1), row Task - Text & transfer questions | Descriptive means | 67 | 0.44 | 0.32 | 65 | 0.75 | 0.29 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “0.44 (0.32) / 0.75 (0.29)” |  |

*Why E30_1 is the main estimate:* Preferred Lasso specification.

### E31 — In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table A6, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | -0.813 |  |  |  |  | 204 | 0.871 *** | 0.871 | regression_coefficient | SDs |  |  | 0.0 |  |  |  | p. 24 ✓ “0.871 ***” |  |
| E31_2 | robustness | Table A6, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate regression |  | -0.53 |  |  |  |  | 204 | 0.907 *** | 0.907 | regression_coefficient | SDs |  |  | 0.0 |  |  |  | p. 24 ✓ “0.907 ***” |  |
| E31_3 | robustness | Table 3, col Control (C) / ChatGPT + Training (T2), row Task - Text & transfer questions | Descriptive means | 67 | 0.44 | 0.32 | 72 | 0.77 | 0.33 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “0.44 (0.32) / 0.77 (0.33)” |  |

*Why E31_1 is the main estimate:* Preferred Lasso specification.

### E32 — In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 0.056 |  |  |  |  | 204 | 0.002 | 0.002 | regression_coefficient | SDs |  |  | 0.986 |  |  |  | p. 24 ✓ “0.002” |  |
| E32_2 | robustness | Table A6, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 0.322 |  |  |  |  | 204 | 0.055 | 0.055 | regression_coefficient | SDs |  |  | 0.713 |  |  |  | p. 24 ✓ “0.055” |  |
| E32_3 | robustness | Table 3, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Text & transfer questions | Descriptive means | 65 | 0.75 | 0.29 | 72 | 0.77 | 0.33 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “0.75 (0.29) / 0.77 (0.33)” |  |

*Why E32_1 is the main estimate:* Preferred Lasso specification.

### E33 — In Task 4 - Text & transfer questions, ChatGPT versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table A10, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  | 12.847 |  |  |  |  | 204 | -4.246 * | -4.246 | regression_coefficient | minutes |  |  | 0.035 |  |  |  | p. 26 ✓ “-4.246 *” |  |
| E33_2 | robustness | Table A10, col Bivariate - C as ref, row ChatGPT (T1) | Bivariate regression |  | 15.879 |  |  |  |  | 204 | -4.418 * | -4.418 | regression_coefficient | minutes |  |  | 0.035 |  |  |  | p. 26 ✓ “-4.418 *” |  |
| E33_3 | robustness | Table 4, col Control (C) / ChatGPT (T1), row Task - Text & transfer questions | Descriptive means | 67 | 15.88 | 15.42 | 65 | 11.46 | 7.1 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “15.88 (15.42) / 11.46 (7.10)” |  |

*Why E33_1 is the main estimate:* Preferred Lasso specification.

### E34 — In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table A10, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  | 12.847 |  |  |  |  | 204 | -6.811 *** | -6.811 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 26 ✓ “-6.811 ***” |  |
| E34_2 | robustness | Table A10, col Bivariate - C as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 15.879 |  |  |  |  | 204 | -6.984 *** | -6.984 | regression_coefficient | minutes |  |  | 0.001 |  |  |  | p. 26 ✓ “-6.984 ***” |  |
| E34_3 | robustness | Table 4, col Control (C) / ChatGPT + Training (T2), row Task - Text & transfer questions | Descriptive means | 67 | 15.88 | 15.42 | 72 | 8.9 | 5.07 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “15.88 (15.42) / 8.90 (5.07)” |  |

*Why E34_1 is the main estimate:* Preferred Lasso specification.

### E35 — In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  | 8.601 |  |  |  |  | 204 | -2.566 * | -2.566 | regression_coefficient | minutes |  |  | 0.015 |  |  |  | p. 26 ✓ “-2.566 *” | p. 18 ✓ “Trained teachers required 5.58 minutes less on task one and 2.57 minutes less on task four to complete the respective task.” |
| E35_2 | robustness | Table A10, col Bivariate - T1 as ref, row ChatGPT + Training (T2) | Bivariate regression |  | 11.461 |  |  |  |  | 204 | -2.566 * | -2.566 | regression_coefficient | minutes |  |  | 0.017 |  |  |  | p. 26 ✓ “-2.566 *” |  |
| E35_3 | robustness | Table 4, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Text & transfer questions | Descriptive means | 65 | 11.46 | 7.1 | 72 | 8.9 | 5.07 | 204 |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “11.46 (7.10) / 8.90 (5.07)” |  |

*Why E35_1 is the main estimate:* Preferred Lasso specification.

### E36 — In Task 4 - Text & transfer questions, ChatGPT versus Control on Zero value on task quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | text | Descriptive proportions |  | 23.88 |  |  | 7.69 |  |  |  |  |  |  |  |  |  | <0.05 |  |  | p. 17 ✓ “While 7.69 % of teachers in T1, and 13.89 % of teachers in T2 had a zero value on task quality, 23.88 % of teachers in the control group obtained a zero value, a statistically significant difference (p<0.05).” |  |

*Why E36_1 is the main estimate:* The only estimate for this outcome is reported in the text.

### E37 — In Task 4 - Text & transfer questions, ChatGPT + Training versus Control on Zero value on task quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | text | Descriptive proportions |  | 23.88 |  |  | 13.89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “While 7.69 % of teachers in T1, and 13.89 % of teachers in T2 had a zero value on task quality, 23.88 % of teachers in the control group obtained a zero value...” |  |

*Why E37_1 is the main estimate:* The only estimate for this outcome is reported in the text.

### E38 — In Task 4 - Text & transfer questions, ChatGPT + Training versus ChatGPT on Zero value on task quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | text | Descriptive proportions |  | 7.69 |  |  | 13.89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “While 7.69 % of teachers in T1, and 13.89 % of teachers in T2 had a zero value on task quality...” |  |

*Why E38_1 is the main estimate:* The only estimate for this outcome is reported in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table A1, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on average quality
- Table A2, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on total time
- Table A3, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on quality (Task 1)
- Table A4, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on quality (Task 2)
- Table A5, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on quality (Task 3)
- Table A6, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on quality (Task 4)
- Table A7, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on time (Task 1)
- Table A8, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on time (Task 2)
- Table A9, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on time (Task 3)
- Table A10, row Control (C), columns Bivariate - T1 as ref and Lasso - T1 as ref: Control versus ChatGPT on time (Task 4)

*Pass c was asked in 2 request(s) of 19, 19 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 204 (p. 9 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 11 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study evaluates both the access to ChatGPT and the incremental effect of prompt engineering training for teachers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Task 1 - Intro quiz" |
| task_label | "other" [proposed: creating a multiple-choice quiz] (p. 11 ✓) |
| soc_major_group | "25" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Teachers prepared 8 multiple-choice questions for a course." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 67 (p. 10 ✓) |
| arm_description | "instructed to solve each task without GenAI" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 65 (p. 10 ✓) |
| arm_description | "encouraged to use the integrated version of ChatGPT to solve the tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT + Training" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 72 (p. 14 ✓) |
| arm_description | "access to AI training prior to the experimental tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Task 2 - Course mail" |
| task_label | "writing_editing" (p. 11 ✓) |
| soc_major_group | "25" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Administrative task involving drafting a course invitation email." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 67 (p. 10 ✓) |
| arm_description | "instructed to solve each task without GenAI" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 65 (p. 10 ✓) |
| arm_description | "encouraged to use the integrated version of ChatGPT to solve the tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT + Training" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 72 (p. 14 ✓) |
| arm_description | "access to AI training prior to the experimental tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Task 3 - Extended textbook exercise" |
| task_label | "writing_editing" (p. 11 ✓) |
| soc_major_group | "25" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Grammar creation task based on existing examples." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 67 (p. 10 ✓) |
| arm_description | "instructed to solve each task without GenAI" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 65 (p. 10 ✓) |
| arm_description | "encouraged to use the integrated version of ChatGPT to solve the tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT + Training" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 72 (p. 14 ✓) |
| arm_description | "access to AI training prior to the experimental tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Task 4 - Text & transfer questions" |
| task_label | "other" [proposed: creating reading comprehension questions] (p. 11 ✓) |
| soc_major_group | "25" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Teachers formulate reading comprehension and transfer questions based on an provided text." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 67 (p. 10 ✓) |
| arm_description | "instructed to solve each task without GenAI" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 65 (p. 10 ✓) |
| arm_description | "encouraged to use the integrated version of ChatGPT to solve the tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT + Training" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 72 (p. 14 ✓) |
| arm_description | "access to AI training prior to the experimental tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Pooled experimental tasks" |
| task_label | null |
| soc_major_group | "25" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Pooled estimates across tasks 1-4." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 67 (p. 10 ✓) |
| arm_description | "instructed to solve each task without GenAI" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 65 (p. 10 ✓) |
| arm_description | "encouraged to use the integrated version of ChatGPT to solve the tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT + Training" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 72 (p. 14 ✓) |
| arm_description | "access to AI training prior to the experimental tasks" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

5 task(s), 15 arm(s), 128 result row(s) (27 reference-arm rows, 56 marked main). Quotes found: 454/454.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average quality per task | full sample |  | reference |  | 67 | 0.59 | 0.33 |  |  |  | Table 3, col ChatGPT (T1) N = 65, row Task - Intro quiz |
| T1 | T1 | C | Average quality per task | full sample |  | supporting |  | 65 | 0.58 | 0.3 |  |  |  | Table 3, col ChatGPT (T1) N = 65, row Task - Intro quiz |
| T1 | T1 | C | Average quality per task | full sample |  | robustness |  |  |  |  | -0.051 | 0.766 |  | Table A3, col Bivariate - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.041 | 0.811 |  | Table A3, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Average quality per task | full sample |  | supporting |  | 72 | 0.67 | 0.31 |  |  |  | Table 3, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz |
| T1 | T2 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.233 | 0.166 |  | Table A3, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.199 | 0.219 |  | Table A3, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | T1 |  | Average quality per task | full sample |  | reference |  | 65 | 0.58 | 0.3 |  |  |  | Table 3, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz |
| T1 | T2 | T1 | Average quality per task | full sample |  | supporting |  | 72 | 0.67 | 0.31 |  |  |  | Table 3, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz |
| T1 | T2 | T1 | Average quality per task | full sample |  | robustness |  |  |  |  | 0.284 | 0.082 |  | Table A3, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | T1 | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.157 | 0.337 |  | Table A3, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Time on tasks | full sample |  | reference |  | 67 | 37.91 | 22.76 |  |  |  | Table 4, col ChatGPT (T1) N = 65, row Task - Intro quiz |
| T1 | T1 | C | Time on tasks | full sample |  | supporting |  | 65 | 18.22 | 20.6 |  |  |  | Table 4, col ChatGPT (T1) N = 65, row Task - Intro quiz |
| T1 | T1 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -19.693 *** | 0.0 |  | Table A7, col Bivariate - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -19.693 *** | 0.0 |  | Table A7, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Time on tasks | full sample |  | supporting |  | 72 | 12.64 | 9.6 |  |  |  | Table 4, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz |
| T1 | T2 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -25.269 *** | 0.0 |  | Table A7, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -25.269 *** | 0.0 |  | Table A7, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | T1 |  | Time on tasks | full sample |  | reference |  | 65 | 18.22 | 20.6 |  |  |  | Table 4, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz |
| T1 | T2 | T1 | Time on tasks | full sample |  | supporting |  | 72 | 12.64 | 9.6 |  |  |  | Table 4, col ChatGPT + Training (T2) N = 72, row Task - Intro quiz |
| T1 | T2 | T1 | Time on tasks | full sample |  | robustness |  |  |  |  | -5.576 * | 0.047 |  | Table A7, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | T1 | Time on tasks | full sample |  | main | ✓ |  |  |  | -5.576 * | 0.047 |  | Table A7, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T2 | C |  | Average quality per task | full sample |  | reference |  | 67 | 0.52 | 0.26 |  |  |  | Table 3, col ChatGPT (T1) N = 65, row Task - Course mail |
| T2 | T1 | C | Average quality per task | full sample |  | supporting |  | 65 | 0.64 | 0.22 |  |  |  | Table 3, col ChatGPT (T1) N = 65, row Task - Course mail |
| T2 | T1 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.482 ** | 0.003 |  | Table A4, col Bivariate - C as ref, row ChatGPT (T1) |
| T2 | T1 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.549 *** | 0.0 |  | Table A4, col Lasso - C as ref, row ChatGPT (T1) |
| T2 | T2 | C | Average quality per task | full sample |  | supporting |  | 72 | 0.68 | 0.26 |  |  |  | Table 3, col ChatGPT + Training (T2) N = 72, row Task - Course mail |
| T2 | T2 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.618 *** | 0.0 |  | Table A4, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T2 | T2 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.606 *** | 0.0 |  | Table A4, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T2 | T1 |  | Average quality per task | full sample |  | reference | ✓ |  | 1.004 |  |  |  |  | Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T2 | T2 | T1 | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.057 |  | 0.716 | Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T2 | T2 | T1 | Average quality per task | full sample |  | robustness |  |  |  |  | 0.135 |  | 0.389 | Table A4, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T2 | T2 | T1 | Average quality per task | full sample |  | robustness |  | 72 | 0.68 | 0.26 |  |  |  | Table 3, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Course mail |
| T2 | C |  | Time on tasks | full sample |  | reference | ✓ |  | 18.537 |  |  |  |  | Table A8, col Lasso - C as ref, row ChatGPT (T1) |
| T2 | T1 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -8.176 *** |  | 0.0 | Table A8, col Lasso - C as ref, row ChatGPT (T1) |
| T2 | T1 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -8.176 *** |  | 0.0 | Table A8, col Bivariate - C as ref, row ChatGPT (T1) |
| T2 | T1 | C | Time on tasks | full sample |  | robustness |  | 65 | 10.36 | 6.17 |  |  |  | Table 4, col Control (C) / ChatGPT (T1), row Task - Course mail |
| T2 | T2 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -9.171 *** |  | 0.0 | Table A8, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T2 | T2 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -9.171 *** |  | 0.0 | Table A8, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T2 | T2 | C | Time on tasks | full sample |  | robustness |  | 72 | 9.37 | 5.89 |  |  |  | Table 4, col Control (C) / ChatGPT + Training (T2), row Task - Course mail |
| T2 | T1 |  | Time on tasks | full sample |  | reference | ✓ |  | 10.362 |  |  |  |  | Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T2 | T2 | T1 | Time on tasks | full sample |  | main | ✓ |  |  |  | -0.995 |  | 0.337 | Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T2 | T2 | T1 | Time on tasks | full sample |  | robustness |  |  |  |  | -0.995 |  | 0.337 | Table A8, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T2 | T2 | T1 | Time on tasks | full sample |  | robustness |  | 72 | 9.37 | 5.89 |  |  |  | Table 4, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Course mail |
| T3 | C |  | Average quality per task | full sample |  | reference | ✓ |  | 0.058 |  |  |  |  | Table A5, col Lasso - C as ref, row ChatGPT (T1) |
| T3 | T1 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.047 |  | 0.788 | Table A5, col Lasso - C as ref, row ChatGPT (T1) |
| T3 | T1 | C | Average quality per task | full sample |  | robustness |  |  |  |  | -0.042 |  | 0.811 | Table A5, col Bivariate - C as ref, row ChatGPT (T1) |
| T3 | T1 | C | Average quality per task | full sample |  | robustness |  | 65 | 0.51 | 0.33 |  |  |  | Table 3, col Control (C) / ChatGPT (T1), row Task - Extended textbook exercise |
| T3 | T2 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.221 |  | 0.183 | Table A5, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T3 | T2 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.167 |  | 0.335 | Table A5, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T3 | T2 | C | Average quality per task | full sample |  | robustness |  | 72 | 0.58 | 0.33 |  |  |  | Table 3, col Control (C) / ChatGPT + Training (T2), row Task - Extended textbook exercise |
| T3 | T1 |  | Average quality per task | full sample |  | reference | ✓ |  | 0.105 |  |  |  |  | Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T3 | T2 | T1 | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.174 |  | 0.279 | Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T3 | T2 | T1 | Average quality per task | full sample |  | robustness |  |  |  |  | 0.209 |  | 0.194 | Table A5, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T3 | T2 | T1 | Average quality per task | full sample |  | robustness |  | 72 | 0.58 | 0.33 |  |  |  | Table 3, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Extended textbook exercise |
| T3 | C |  | Time on tasks | full sample |  | reference | ✓ |  | 15.207 |  |  |  |  | Table A9, col Lasso - C as ref, row ChatGPT (T1) |
| T3 | T1 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -3.217 |  | 0.203 | Table A9, col Lasso - C as ref, row ChatGPT (T1) |
| T3 | T1 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -3.613 |  | 0.143 | Table A9, col Bivariate - C as ref, row ChatGPT (T1) |
| T3 | T1 | C | Time on tasks | full sample |  | robustness |  | 65 | 13.68 | 10.23 |  |  |  | Table 4, col Control (C) / ChatGPT (T1), row Task - Extended textbook exercise |
| T3 | T2 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -5.843 * |  | 0.012 | Table A9, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T3 | T2 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -5.832 * |  | 0.013 | Table A9, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T3 | T2 | C | Time on tasks | full sample |  | robustness |  | 72 | 11.46 | 8.63 |  |  |  | Table 4, col Control (C) / ChatGPT + Training (T2), row Task - Extended textbook exercise |
| T3 | T1 |  | Time on tasks | full sample |  | reference | ✓ |  | 11.99 |  |  |  |  | Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T3 | T2 | T1 | Time on tasks | full sample |  | main | ✓ |  |  |  | -2.626 |  | 0.117 | Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T3 | T2 | T1 | Time on tasks | full sample |  | robustness |  |  |  |  | -2.220 |  | 0.174 | Table A9, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T3 | T2 | T1 | Time on tasks | full sample |  | robustness |  | 72 | 11.46 | 8.63 |  |  |  | Table 4, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Extended textbook exercise |
| T4 | C |  | Average quality per task | full sample |  | reference | ✓ |  | -0.813 |  |  |  |  | Table A6, col Lasso - C as ref, row ChatGPT (T1) |
| T4 | T1 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.869 *** |  | 0.0 | Table A6, col Lasso - C as ref, row ChatGPT (T1) |
| T4 | T1 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.852 *** |  | 0.0 | Table A6, col Bivariate - C as ref, row ChatGPT (T1) |
| T4 | T1 | C | Average quality per task | full sample |  | robustness |  | 65 | 0.75 | 0.29 |  |  |  | Table 3, col Control (C) / ChatGPT (T1), row Task - Text & transfer questions |
| T4 | T2 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.871 *** |  | 0.0 | Table A6, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T4 | T2 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.907 *** |  | 0.0 | Table A6, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T4 | T2 | C | Average quality per task | full sample |  | robustness |  | 72 | 0.77 | 0.33 |  |  |  | Table 3, col Control (C) / ChatGPT + Training (T2), row Task - Text & transfer questions |
| T4 | T1 |  | Average quality per task | full sample |  | reference | ✓ |  | 0.056 |  |  |  |  | Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T4 | T2 | T1 | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.002 |  | 0.986 | Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T4 | T2 | T1 | Average quality per task | full sample |  | robustness |  |  |  |  | 0.055 |  | 0.713 | Table A6, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T4 | T2 | T1 | Average quality per task | full sample |  | robustness |  | 72 | 0.77 | 0.33 |  |  |  | Table 3, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Text & transfer questions |
| T4 | C |  | Time on tasks | full sample |  | reference | ✓ |  | 12.847 |  |  |  |  | Table A10, col Lasso - C as ref, row ChatGPT (T1) |
| T4 | T1 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -4.246 * |  | 0.035 | Table A10, col Lasso - C as ref, row ChatGPT (T1) |
| T4 | T1 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -4.418 * |  | 0.035 | Table A10, col Bivariate - C as ref, row ChatGPT (T1) |
| T4 | T1 | C | Time on tasks | full sample |  | robustness |  | 65 | 11.46 | 7.1 |  |  |  | Table 4, col Control (C) / ChatGPT (T1), row Task - Text & transfer questions |
| T4 | T2 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -6.811 *** |  | 0.0 | Table A10, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T4 | T2 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -6.984 *** |  | 0.001 | Table A10, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T4 | T2 | C | Time on tasks | full sample |  | robustness |  | 72 | 8.9 | 5.07 |  |  |  | Table 4, col Control (C) / ChatGPT + Training (T2), row Task - Text & transfer questions |
| T4 | T1 |  | Time on tasks | full sample |  | reference | ✓ |  | 8.601 |  |  |  |  | Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T4 | T2 | T1 | Time on tasks | full sample |  | main | ✓ |  |  |  | -2.566 * |  | 0.015 | Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T4 | T2 | T1 | Time on tasks | full sample |  | robustness |  |  |  |  | -2.566 * |  | 0.017 | Table A10, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T4 | T2 | T1 | Time on tasks | full sample |  | robustness |  | 72 | 8.9 | 5.07 |  |  |  | Table 4, col ChatGPT (T1) / ChatGPT + Training (T2), row Task - Text & transfer questions |
| T4 | C |  | Zero value on task quality | full sample |  | reference | ✓ |  | 23.88 |  |  |  |  | text |
| T4 | T1 | C | Zero value on task quality | full sample |  | main | ✓ |  | 7.69 |  |  |  | <0.05 | text |
| T4 | T2 | C | Zero value on task quality | full sample |  | main | ✓ |  | 13.89 |  |  |  |  | text |
| T4 | T1 |  | Zero value on task quality | full sample |  | reference | ✓ |  | 7.69 |  |  |  |  | text |
| T4 | T2 | T1 | Zero value on task quality | full sample |  | main | ✓ |  | 13.89 |  |  |  |  | text |
| T5 | C |  | Average quality per task | full sample |  | reference |  | 67 | 0.52 | 0.26 |  |  |  | Table 3, col ChatGPT (T1) N = 65, row Average quality per task |
| T5 | T1 | C | Average quality per task | full sample |  | supporting |  | 65 | 0.62 | 0.23 |  |  |  | Table 3, col ChatGPT (T1) N = 65, row Average quality per task |
| T5 | T1 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.311 * | 0.017 |  | Table A1, col Bivariate - C as ref, row ChatGPT (T1) |
| T5 | T1 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.368 ** | 0.002 |  | Table A1, col Lasso - C as ref, row ChatGPT (T1) |
| T5 | T2 | C | Average quality per task | full sample |  | supporting |  | 72 | 0.67 | 0.25 |  |  |  | Table 3, col ChatGPT + Training (T2) N = 72, row Average quality per task |
| T5 | T2 | C | Average quality per task | full sample |  | robustness |  |  |  |  | 0.481 *** | 0.0 |  | Table A1, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T5 | T2 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.418 *** | 0.001 |  | Table A1, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T5 | T1 |  | Average quality per task | full sample |  | reference |  | 65 | 0.62 | 0.23 |  |  |  | Table 3, col ChatGPT + Training (T2) N = 72, row Average quality per task |
| T5 | T2 | T1 | Average quality per task | full sample |  | supporting |  | 72 | 0.67 | 0.25 |  |  |  | Table 3, col ChatGPT + Training (T2) N = 72, row Average quality per task |
| T5 | T2 | T1 | Average quality per task | full sample |  | robustness |  |  |  |  | 0.171 | 0.176 |  | Table A1, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T5 | T2 | T1 | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.050 | 0.689 |  | Table A1, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T5 | C |  | Time on tasks | full sample |  | reference |  | 67 | 89.62 | 49.52 |  |  |  | Table 4, col ChatGPT (T1) N = 65, row Total time on tasks |
| T5 | T1 | C | Time on tasks | full sample |  | supporting |  | 65 | 53.72 | 34.1 |  |  |  | Table 4, col ChatGPT (T1) N = 65, row Total time on tasks |
| T5 | T1 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -35.900 *** രാവിലെ | 0.0 |  | Table A2, col Bivariate - C as ref, row ChatGPT (T1) |
| T5 | T1 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -34.266 *** | 0.0 |  | Table A2, col Lasso - C as ref, row ChatGPT (T1) |
| T5 | T1 | C | Time on tasks | full sample |  | supporting |  |  |  |  | 34 % |  |  | text |
| T5 | T2 | C | Time on tasks | full sample |  | supporting |  | 72 | 42.36 | 24.48 |  |  |  | Table 4, col ChatGPT + Training (T2) N = 72, row Total time on tasks |
| T5 | T2 | C | Time on tasks | full sample |  | robustness |  |  |  |  | -47.256 *** | 0.0 |  | Table A2, col Bivariate - C as ref, row ChatGPT + Training (T2) |
| T5 | T2 | C | Time on tasks | full sample |  | main | ✓ |  |  |  | -47.370 *** | 0.0 |  | Table A2, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T5 | T2 | C | Time on tasks | full sample |  | supporting |  |  |  |  | 49 % |  |  | text |
| T5 | T1 |  | Time on tasks | full sample |  | reference |  | 65 | 53.72 | 34.1 |  |  |  | Table 4, col ChatGPT + Training (T2) N = 72, row Total time on tasks |
| T5 | T2 | T1 | Time on tasks | full sample |  | supporting |  | 72 | 42.36 | 24.48 |  |  |  | Table 4, col ChatGPT + Training (T2) N = 72, row Total time on tasks |
| T5 | T2 | T1 | Time on tasks | full sample |  | robustness |  |  |  |  | -11.357 * | 0.028 |  | Table A2, col Bivariate - T1 as ref, row ChatGPT + Training (T2) |
| T5 | T2 | T1 | Time on tasks | full sample |  | main | ✓ |  |  |  | -13.104 * | 0.014 |  | Table A2, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T5 | T2 | T1 | Time on tasks | full sample |  | supporting |  |  |  |  | 21 % |  |  | text |
| T5 | T1 |  | Average words per prompt and task | full sample |  | reference | ✓ | 65 | 116.11 | 73.34 |  |  |  | Table 5, col ChatGPT + Training (T2) N = 72, row Average words per prompt and task |
| T5 | T2 | T1 | Average words per prompt and task | full sample |  | main | ✓ | 72 | 148.11 | 82.26 | 32 |  | < 0.05 | Table 5, col ChatGPT + Training (T2) N = 72, row Average words per prompt and task |
| T5 | T1 |  | Average number of prompts per task | full sample |  | reference | ✓ | 65 | 2.4 | 1.33 |  |  |  | Table 5, col ChatGPT + Training (T2) N = 72, row Average number of prompts per task |
| T5 | T2 | T1 | Average number of prompts per task | full sample |  | main | ✓ | 72 | 1.94 | 1.32 | 0.46 |  | < 0.05 | Table 5, col ChatGPT + Training (T2) N = 72, row Average number of prompts per task |
| T5 | T1 |  | Average number of open chats per task | full sample |  | reference | ✓ | 65 | 1.17 | 0.39 |  |  |  | Table 5, col ChatGPT + Training (T2) N = 72, row Average number of open chats per task |
| T5 | T2 | T1 | Average number of open chats per task | full sample |  | main | ✓ | 72 | 1.1 | 0.27 |  |  | 0.181 | Table 5, col ChatGPT + Training (T2) N = 72, row Average number of open chats per task |
| T5 | T1 |  | TF-IDF cosine similarity between prompts and task description | full sample |  | reference | ✓ | 65 | 0.43 | 0.15 |  |  |  | Table 5, col ChatGPT + Training (T2) N = 72, row TF-IDF cosine similarity between prompts and task description |
| T5 | T2 | T1 | TF-IDF cosine similarity between prompts and task description | full sample |  | main | ✓ | 72 | 0.51 | 0.19 |  |  | 0.011 | Table 5, col ChatGPT + Training (T2) N = 72, row TF-IDF cosine similarity between prompts and task description |
| T5 | T1 |  | TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers | full sample |  | reference | ✓ | 65 | 0.73 | 0.22 |  |  |  | Table 5, col ChatGPT + Training (T2) N = 72, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers |
| T5 | T2 | T1 | TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers | full sample |  | main | ✓ | 72 | 0.76 | 0.21 |  |  | 0.405 | Table 5, col ChatGPT + Training (T2) N = 72, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers |

### Checks: 20 failing, 365 warnings

- **fail** `tasks[1].results[7].stats:mean` number_not_in_quote: mean = 1.004 does not appear in its quote
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = 18.537 does not appear in its quote
- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = 10.362 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.058 does not appear in its quote
- **fail** `tasks[2].results[7].stats:mean` number_not_in_quote: mean = 0.105 does not appear in its quote
- **fail** `tasks[2].results[11].stats:mean` number_not_in_quote: mean = 15.207 does not appear in its quote
- **fail** `tasks[2].results[18].stats:mean` number_not_in_quote: mean = 11.99 does not appear in its quote
- **fail** `tasks[3].results[0].stats:mean` number_not_in_quote: mean = -0.813 does not appear in its quote
- **fail** `tasks[3].results[7].stats:mean` number_not_in_quote: mean = 0.056 does not appear in its quote
- **fail** `tasks[3].results[11].stats:mean` number_not_in_quote: mean = 12.847 does not appear in its quote
- **fail** `tasks[3].results[18].stats:mean` number_not_in_quote: mean = 8.601 does not appear in its quote
- **fail** `tasks[4].results[10].effect:se` number_not_in_quote: se = 0.689 does not appear in its quote
- **fail** `tasks[4].results[13].se` se_nonpositive: se = 0.0
- **fail** `tasks[4].results[17].se` se_nonpositive: se = 0.0
- **fail** `estimates[E7_main]` source_cell_mismatch: effect 32.0 is not printed in the cited cell “148.11 (82.26)” (Table 5, row “Average words per prompt and task”, column “ChatGPT + Training (T2) N = 72”)
- **fail** `estimates[E8_main]` source_cell_mismatch: effect -0.46 is not printed in the cited cell “1.94 (1.32)” (Table 5, row “Average number of prompts per task”, column “ChatGPT + Training (T2) N = 72”)
- **fail** `estimates[E2_T3]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 0, column 3): E2_T3, E3_T3
- **fail** `estimates[E5_T4]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 0, column 3): E5_T4, E6_T4
- **fail** `estimates[E13_T3]` duplicate_source_cell: 2 estimates cite the same cell (Table 3, row 1, column 3): E13_T3, E14_T3
- **fail** `estimates[E16_T4]` duplicate_source_cell: 2 estimates cite the same cell (Table 4, row 1, column 3): E16_T4, E17_T4
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.766 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.811 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 72 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.166 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.219 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 72 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.337 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 67 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 72 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 72 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 67 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 65 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].stats:n` number_on_page_not_in_quote: n = 72 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.0 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:p_value` number_on_page_not_in_quote: p_value = 0.716 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.389 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].stats:n` number_on_page_not_in_quote: n = 72 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 3 of 3; outcomes 8 of 8
- estimands: 38 in both runs, 0 only here, 0 only in r2
- estimates: 101 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 15/20, arms 120/120
- design cells over 0 runs and the primary: 149 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also other (1)
- `tasks[3].task_label`: 'writing_editing' by 2 of 3 readings; also other (1)
- `tasks[4].soc_major_group`: None by 2 of 3 readings; also 25 (1)
- `tasks[4].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[4].task_embodiment`: None by 2 of 3 readings; also remote (1)
