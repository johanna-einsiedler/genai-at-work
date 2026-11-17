# Split extraction, a trial — Can AI help teachers? Experimental evidence on the effects of generative AI use and AI training on teachers’ lesson preparation (a57bcd6a998d)

Four passes run 2026-11-17 09:11 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 131,011 input and 84,092 output tokens, about $1.27. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Lesson preparation tasks | Teachers completed four incentivized tasks related to lesson preparation: crafting an introductory quiz, writing a course mail, extending a textbook exercise and creating text and transfer questions. | teachers from adult education | p. 4 ✓ “All teachers completed four incentivized tasks related to lesson preparation - crafting an introductory quiz, writing a course mail, extending a textbook exercise and creating text and transfer questions.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (C) | No access to ChatGPT | teachers from adult education | 67 | p. 9 ✓ “Finally, N = 204 teachers completed all four experimental tasks (n = 67 (C), n = 65 (T1), n = 72 (T2)).” | p. 4 ✓ “Using a between-subjects design, teachers were randomly assigned to one of three groups: (1) No access to ChatGPT,” |
| C2 | T1 | yes | other_ai | ChatGPT (T1) | access to ChatGPT | teachers from adult education | 65 | p. 9 ✓ “Finally, N = 204 teachers completed all four experimental tasks (n = 67 (C), n = 65 (T1), n = 72 (T2)).” | p. 4 ✓ “Using a between-subjects design, teachers were randomly assigned to one of three groups: (1) No access to ChatGPT, (2) access to ChatGPT,” |
| T1 | T1 |  |  | ChatGPT (T1) | access to ChatGPT | teachers from adult education | 65 | p. 9 ✓ “Finally, N = 204 teachers completed all four experimental tasks (n = 67 (C), n = 65 (T1), n = 72 (T2)).” | p. 4 ✓ “Using a between-subjects design, teachers were randomly assigned to one of three groups: (1) No access to ChatGPT, (2) access to ChatGPT,” |
| T2 | T1 |  |  | ChatGPT + Training (T2) | access to ChatGPT with prior AI training | teachers from adult education | 72 | p. 9 ✓ “Finally, N = 204 teachers completed all four experimental tasks (n = 67 (C), n = 65 (T1), n = 72 (T2)).” | p. 4 ✓ “and (3) access to ChatGPT with prior AI training.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_qual_avg | Average quality per task | standard deviations | up | performance | rating | productivity_quality | output | Blinded expert ratings based on a detailed set of criteria, then z-standardized. | p. 23 ✓ “Table A1. Regressions of average quality per task (z-standardized) on treatment status.” |
| O_time_total | Total time on tasks | minutes | down | performance | duration | productivity_time | worker | Tracked in milliseconds by the experimental software from start to finish. | p. 23 ✓ “Table A2. Regressions of total time on tasks (minutes) on treatment status.” |
| O_qual_1 | Quality: Task - Intro quiz | standard deviations | up | performance | rating | productivity_quality | output | Blinded expert ratings based on a detailed set of criteria, then z-standardized. | p. 23 ✓ “Table A3. Regressions of quality (z-standardized) on treatment status: Task - Intro quiz.” |
| O_qual_2 | Quality: Task - Course mail | standard deviations | up | performance | rating | productivity_quality | output | Blinded expert ratings based on a detailed set of criteria, then z-standardized. | p. 24 ✓ “Table A4. Regressions of quality (z-standardized) on treatment status: Task - Course mail.” |
| O_qual_3 | Quality: Task - Extended textbook exercise | standard deviations | up | performance | rating | productivity_quality | output | Blinded expert ratings based on a detailed set of criteria, then z-standardized. | p. 24 ✓ “Table A5. Regressions of quality (z-standardized) on treatment status: Task - Extended textbook exercise.” |
| O_qual_4 | Quality: Task - Text & transfer questions | standard deviations | up | performance | rating | productivity_quality | output | Blinded expert ratings based on a detailed set of criteria, then z-standardized. | p. 24 ✓ “Table A6. Regressions of quality (z-standardized) on treatment status: Task - Text & transfer questions.” |
| O_time_1 | Time: Task - Intro quiz | minutes | down | performance | duration | productivity_time | worker | Tracked in milliseconds by the experimental software from start to finish. | p. 25 ✓ “Table A7. Regressions of time in minutes on treatment status: Task - Intro quiz.” |
| O_time_2 | Time: Task - Course mail | minutes | down | performance | duration | productivity_time | worker | Tracked in milliseconds by the experimental software from start to finish. | p. 25 ✓ “Table A8. Regressions of time in minutes on treatment status: Task - Course mail.” |
| O_time_3 | Time: Task - Extended textbook exercise | minutes | down | performance | duration | productivity_time | worker | Tracked in milliseconds by the experimental software from start to finish. | p. 25 ✓ “Table A9. Regressions of time in minutes on treatment status: Task - Extended textbook exercise.” |
| O_time_4 | Time: Task - Text & transfer questions | minutes | down | performance | duration | productivity_time | worker | Tracked in milliseconds by the experimental software from start to finish. | p. 26 ✓ “Table A10. Regressions of time in minutes on treatment status: Task - Text & transfer questions.” |
| O_prompt_words | Average words per prompt and task | words | neutral | behaviour |  | adoption_usage | worker | Calculated from the recorded prompt strings. | p. 19 ✓ “(1) average words per prompt and task, calculated from the recorded prompt strings;” |
| O_prompt_count | Average number of prompts per task | count | neutral | behaviour |  | adoption_usage | worker | Recorded by the experimental software. | p. 19 ✓ “(2) average number of prompts per task ;” |
| O_prompt_chats | Average number of open chats per task | count | neutral | behaviour |  | adoption_usage | worker | Recorded by the experimental software. | p. 19 ✓ “(3) average number of open chats per task;” |
| O_prompt_sim_desc | TF-IDF cosine similarity between prompts and task description | index | neutral | behaviour |  | adoption_usage | worker | Calculated in Python quantifying the lexical similarity between written prompts and the task instruction. | p. 19 ✓ “(4) TF-IDF cosine similarity between prompts and the task description, quantifying the lexical similarity between written prompts and the task instruction.” |
| O_prompt_sim_out | TF-IDF cosine similarity between ChatGPT outputs and teachers' submitted answers | index | neutral | behaviour |  | adoption_usage | worker | Calculated in Python indicating the lexical similarity between texts. | p. 19 ✓ “(5) TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers, indicating the extent to which generated outputs were retained versus refined/post-curated by teachers.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_qual_avg_T1_C | T1 | T1 vs C | O_qual_avg | full sample |  | ai_vs_no_ai |  | Table 3, Figure 2, Table A1 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Average quality per task. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_avg_T2_C | T1 | T2 vs C | O_qual_avg | full sample |  | ai_vs_no_ai |  | Table 3, Figure 2, Table A1 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Average quality per task. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_avg_T2_T1 | T1 | T2 vs C2 | O_qual_avg | full sample |  | ai_vs_ai |  | Table 3, Figure 2, Table A1 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average quality per task. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_total_T1_C | T1 | T1 vs C | O_time_total | full sample |  | ai_vs_no_ai |  | Table 4, Figure 2, Table A2 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Total time on tasks. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_total_T2_C | T1 | T2 vs C | O_time_total | full sample |  | ai_vs_no_ai |  | Table 4, Figure 2, Table A2 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Total time on tasks. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_total_T2_T1 | T1 | T2 vs C2 | O_time_total | full sample |  | ai_vs_ai |  | Table 4, Figure 2, Table A2 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Total time on tasks. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_1_T1_C | T1 | T1 vs C | O_qual_1 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A3 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Intro quiz. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_1_T2_C | T1 | T2 vs C | O_qual_1 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A3 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Intro quiz. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_1_T2_T1 | T1 | T2 vs C2 | O_qual_1 | full sample |  | ai_vs_ai |  | Table 3, Figure 3, Table A3 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Intro quiz. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_2_T1_C | T1 | T1 vs C | O_qual_2 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A4 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Course mail. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_2_T2_C | T1 | T2 vs C | O_qual_2 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A4 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Course mail. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_2_T2_T1 | T1 | T2 vs C2 | O_qual_2 | full sample |  | ai_vs_ai |  | Table 3, Figure 3, Table A4 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Course mail. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_3_T1_C | T1 | T1 vs C | O_qual_3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A5 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Extended textbook exercise. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_3_T2_C | T1 | T2 vs C | O_qual_3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A5 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Extended textbook exercise. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_3_T2_T1 | T1 | T2 vs C2 | O_qual_3 | full sample |  | ai_vs_ai |  | Table 3, Figure 3, Table A5 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Extended textbook exercise. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_4_T1_C | T1 | T1 vs C | O_qual_4 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A6 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Text & transfer questions. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_4_T2_C | T1 | T2 vs C | O_qual_4 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3, Table A6 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Text & transfer questions. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_qual_4_T2_T1 | T1 | T2 vs C2 | O_qual_4 | full sample |  | ai_vs_ai |  | Table 3, Figure 3, Table A6 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Text & transfer questions. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_1_T1_C | T1 | T1 vs C | O_time_1 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A7 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Intro quiz. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_1_T2_C | T1 | T2 vs C | O_time_1 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A7 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Intro quiz. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_1_T2_T1 | T1 | T2 vs C2 | O_time_1 | full sample |  | ai_vs_ai |  | Table 4, Figure 4, Table A7 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Intro quiz. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_2_T1_C | T1 | T1 vs C | O_time_2 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A8 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Course mail. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_2_T2_C | T1 | T2 vs C | O_time_2 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A8 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Course mail. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_2_T2_T1 | T1 | T2 vs C2 | O_time_2 | full sample |  | ai_vs_ai |  | Table 4, Figure 4, Table A8 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Course mail. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_3_T1_C | T1 | T1 vs C | O_time_3 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A9 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Extended textbook exercise. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_3_T2_C | T1 | T2 vs C | O_time_3 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A9 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Extended textbook exercise. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_3_T2_T1 | T1 | T2 vs C2 | O_time_3 | full sample |  | ai_vs_ai |  | Table 4, Figure 4, Table A9 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Extended textbook exercise. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_4_T1_C | T1 | T1 vs C | O_time_4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A10 | In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Text & transfer questions. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_4_T2_C | T1 | T2 vs C | O_time_4 | full sample |  | ai_vs_no_ai |  | Table 4, Figure 4, Table A10 | In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Text & transfer questions. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_time_4_T2_T1 | T1 | T2 vs C2 | O_time_4 | full sample |  | ai_vs_ai |  | Table 4, Figure 4, Table A10 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Text & transfer questions. | p. 15 ✓ “The analyses estimate average treatment effects for all treatment conditions. We therefore compare T1 with C, T2 with C as well as T2 with T1.” |
| E_prompt_words_T2_T1 | T1 | T2 vs C2 | O_prompt_words | full sample |  | ai_vs_ai |  | Table 5 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average words per prompt and task. | p. 19 ✓ “We used bivariate linear regression to compare all five metrics of trained (T2) and untrained teachers (T1).” |
| E_prompt_count_T2_T1 | T1 | T2 vs C2 | O_prompt_count | full sample |  | ai_vs_ai |  | Table 5 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average number of prompts per task. | p. 19 ✓ “We used bivariate linear regression to compare all five metrics of trained (T2) and untrained teachers (T1).” |
| E_prompt_chats_T2_T1 | T1 | T2 vs C2 | O_prompt_chats | full sample |  | ai_vs_ai |  | Table 5 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average number of open chats per task. | p. 19 ✓ “We used bivariate linear regression to compare all five metrics of trained (T2) and untrained teachers (T1).” |
| E_prompt_sim_desc_T2_T1 | T1 | T2 vs C2 | O_prompt_sim_desc | full sample |  | ai_vs_ai |  | Table 5 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on TF-IDF cosine similarity between prompts and task description. | p. 19 ✓ “We used bivariate linear regression to compare all five metrics of trained (T2) and untrained teachers (T1).” |
| E_prompt_sim_out_T2_T1 | T1 | T2 vs C2 | O_prompt_sim_out | full sample |  | ai_vs_ai |  | Table 5 | In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on TF-IDF cosine similarity between ChatGPT outputs and teachers' submitted answers. | p. 19 ✓ “We used bivariate linear regression to compare all five metrics of trained (T2) and untrained teachers (T1).” |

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
- p. 6 ✓ “study with in-service teachers (N = 34), the integration of GenAI (ChatGPT) fostered more e laborated and synthesis -oriented discussions within teacher communities and significantly strengthened teachers’ professional agency while designing instruction” — Sample size of an earlier study on in-service teachers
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

### E_qual_avg_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_avg_T1_C_main | main | Table A1, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | 0.368 ** | 0.368 | regression_coefficient | standard deviations |  |  | 0.002 |  |  |  | p. 23 ✓ “ChatGPT (T1) \| 0.368 **” | p. 15 ✓ “indicated by a 0.37 standard deviation increase in average task quality” |

*Why est_qual_avg_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_avg_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_avg_T2_C_main | main | Table A1, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.418 *** | 0.418 | regression_coefficient | standard deviations |  |  | 0.001 |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) 0.481 *** 0.418” | p. 15 ✓ “evident by an even stronger increase of 0.42 standard deviations.” |

*Why est_qual_avg_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_avg_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average quality per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_avg_T2_T1_main | main | Table A1, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.050 | 0.05 | regression_coefficient | standard deviations |  |  | 0.689 |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) 0.481 *** 0.418 *** 0” | p. 15 ✓ “indicated by a small difference in task quality of 0.05 standard deviations.” |

*Why est_qual_avg_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_total_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Total time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_total_T1_C_main | main | Table A2, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | -34.266 *** | -34.266 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 23 ✓ “ChatGPT (T1) \| -34.266 ***” | p. 15 ✓ “teachers with access to ChatGPT (T1) needed on average 34.27 minutes less (p<0.01).” |

*Why est_time_total_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_total_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Total time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_total_T2_C_main | main | Table A2, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -47.370 *** | -47.37 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) -47.256 *** -47.370” | p. 15 ✓ “spend 47.37 minutes less on all tasks compared to the control group” |

*Why est_time_total_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_total_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Total time on tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_total_T2_T1_main | main | Table A2, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -13.104 * | -13.104 | regression_coefficient | minutes |  |  | 0.014 |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) 0.481 *** 0.418” | p. 15 ✓ “needed 13.10 minutes less than untrained teachers (T1)” |

*Why est_time_total_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_1_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Intro quiz.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_1_T1_C_main | main | Table A3, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | 0.041 | 0.041 | regression_coefficient | standard deviations |  |  | 0.811 |  |  |  | p. 23 ✓ “ChatGPT (T1) \| 0.041” |  |

*Why est_qual_1_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_1_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Intro quiz.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_1_T2_C_main | main | Table A3, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.199 | 0.199 | regression_coefficient | standard deviations |  |  | 0.219 |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) 0.481” |  |

*Why est_qual_1_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_1_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Intro quiz.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_1_T2_T1_main | main | Table A3, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.157 | 0.157 | regression_coefficient | standard deviations |  |  | 0.337 |  |  |  | p. 23 ✓ “ChatGPT + Training (T2) 0.481” |  |

*Why est_qual_1_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_2_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Course mail.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_2_T1_C_main | main | Table A4, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | 0.549 *** | 0.549 | regression_coefficient | standard deviations |  |  | 0.0 |  |  |  | p. 24 ✓ “ChatGPT (T1) \| 0.549 ***” |  |

*Why est_qual_2_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_2_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Course mail.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_2_T2_C_main | main | Table A4, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.606 *** | 0.606 | regression_coefficient | standard deviations |  |  | 0.0 |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) 0.618 *** 0.606” |  |

*Why est_qual_2_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_2_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Course mail.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_2_T2_T1_main | main | Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.057 | 0.057 | regression_coefficient | standard deviations |  |  | 0.716 |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) 0.618 *** 0” |  |

*Why est_qual_2_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_3_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Extended textbook exercise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_3_T1_C_main | main | Table A5, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | 0.047 | 0.047 | regression_coefficient | standard deviations |  |  | 0.788 |  |  |  | p. 24 ✓ “ChatGPT (T1) \| 0.047” |  |

*Why est_qual_3_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_3_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Extended textbook exercise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_3_T2_C_main | main | Table A5, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.221 | 0.221 | regression_coefficient | standard deviations |  |  | 0.183 |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) 0.618” |  |

*Why est_qual_3_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_3_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Extended textbook exercise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_3_T2_T1_main | main | Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.174 | 0.174 | regression_coefficient | standard deviations |  |  | 0.279 |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) 0.167” |  |

*Why est_qual_3_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_4_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Quality: Task - Text & transfer questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_4_T1_C_main | main | Table A6, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | 0.869 *** | 0.869 | regression_coefficient | standard deviations |  |  | 0.0 |  |  |  | p. 24 ✓ “ChatGPT (T1) \| 0.869 ***” |  |

*Why est_qual_4_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_4_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Quality: Task - Text & transfer questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_4_T2_C_main | main | Table A6, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.871 *** | 0.871 | regression_coefficient | standard deviations |  |  | 0.0 |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) 0.618” |  |

*Why est_qual_4_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_qual_4_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Quality: Task - Text & transfer questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_qual_4_T2_T1_main | main | Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | 0.002 | 0.002 | regression_coefficient | standard deviations |  |  | 0.986 |  |  |  | p. 24 ✓ “ChatGPT + Training (T2) 0.618 *** 0.606” |  |

*Why est_qual_4_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_1_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Intro quiz.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_1_T1_C_main | main | Table A7, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | -19.693 *** | -19.693 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “ChatGPT (T1) \| -19.693 ***” | p. 17 ✓ “teachers in T1 required 19.69 minutes less” |

*Why est_time_1_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_1_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Intro quiz.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_1_T2_C_main | main | Table A7, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -25.269 *** | -25.269 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) \| -25.269 ***” | p. 17 ✓ “teachers in T2 25.27 minutes less than the control group” |

*Why est_time_1_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_1_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Intro quiz.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_1_T2_T1_main | main | Table A7, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -5.576 * | -5.576 | regression_coefficient | minutes |  |  | 0.047 |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) -5.832 * -5” | p. 18 ✓ “Trained teachers required 5.58 minutes less on task one” |

*Why est_time_1_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_2_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Course mail.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_2_T1_C_main | main | Table A8, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | -8.176 *** | -8.176 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “ChatGPT (T1) \| -8.176 ***” |  |

*Why est_time_2_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_2_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Course mail.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_2_T2_C_main | main | Table A8, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -9.171 *** | -9.171 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) \| -9.171 ***” |  |

*Why est_time_2_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_2_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Course mail.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_2_T2_T1_main | main | Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -0.995 | -0.995 | regression_coefficient | minutes |  |  | 0.337 |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) -25.269 *** -25” |  |

*Why est_time_2_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_3_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Extended textbook exercise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_3_T1_C_main | main | Table A9, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | -3.217 | -3.217 | regression_coefficient | minutes |  |  | 0.203 |  |  |  | p. 25 ✓ “ChatGPT (T1) \| -3.217” |  |

*Why est_time_3_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_3_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Extended textbook exercise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_3_T2_C_main | main | Table A9, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -5.843 * | -5.843 | regression_coefficient | minutes |  |  | 0.012 |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) -5.832 * -5.843” |  |

*Why est_time_3_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_3_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Extended textbook exercise.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_3_T2_T1_main | main | Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -2.626 | -2.626 | regression_coefficient | minutes |  |  | 0.117 |  |  |  | p. 25 ✓ “ChatGPT + Training (T2) -25.269” |  |

*Why est_time_3_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_4_T1_C — In Lesson preparation tasks, ChatGPT (T1) versus Control (C) on Time: Task - Text & transfer questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_4_T1_C_main | main | Table A10, col Lasso - C as ref, row ChatGPT (T1) | Lasso regression |  |  |  |  |  |  | 204 | -4.246 * | -4.246 | regression_coefficient | minutes |  |  | 0.035 |  |  |  | p. 26 ✓ “ChatGPT (T1) \| -4.246 *” |  |

*Why est_time_4_T1_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_4_T2_C — In Lesson preparation tasks, ChatGPT + Training (T2) versus Control (C) on Time: Task - Text & transfer questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_4_T2_C_main | main | Table A10, col Lasso - C as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -6.811 *** | -6.811 | regression_coefficient | minutes |  |  | 0.0 |  |  |  | p. 26 ✓ “ChatGPT + Training (T2) -6.984 *** -6.811” |  |

*Why est_time_4_T2_C_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_time_4_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Time: Task - Text & transfer questions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_4_T2_T1_main | main | Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2) | Lasso regression |  |  |  |  |  |  | 204 | -2.566 * | -2.566 | regression_coefficient | minutes |  |  | 0.015 |  |  |  | p. 23 ✓ “ChatGPT + Training (T2” | p. 18 ✓ “and 2.57 minutes less on task four to complete the respective task.” |

*Why est_time_4_T2_T1_main is the main estimate:* The text highlights the Lasso estimates as the primary findings.

### E_prompt_words_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average words per prompt and task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prompt_words_T2_T1_main | main | Table 5, col p-value, row Average words per prompt and task | Bivariate regressions on prompting metrics |  | 116.11 | 73.34 |  | 148.11 | 82.26 | 137 |  |  |  | words |  |  | 0.018 |  |  |  | p. 19 ✓ “Average words per prompt and task \| 116.11 (73.34) \| 148.11 (82.26) \| 0.018” | p. 19 ✓ “First, trained teachers used 32 more words per prompt and task on average (p < 0.05).” |

*Why est_prompt_words_T2_T1_main is the main estimate:* Only estimate of prompting words per task

### E_prompt_count_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average number of prompts per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prompt_count_T2_T1_main | main | Table 5, col p-value, row Average number of prompts per task | Bivariate regressions on prompting metrics |  | 2.4 | 1.33 |  | 1.94 | 1.32 | 137 |  |  |  | count |  |  | 0.048 |  |  |  | p. 19 ✓ “Average number of prompts per task \| 2.40 (1.33) \| 1.94 (1.32) \| 0.048” | p. 19 ✓ “they required 0.46 fewer prompts per task (p < 0.05)” |

*Why est_prompt_count_T2_T1_main is the main estimate:* Only estimate of prompt counts

### E_prompt_chats_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on Average number of open chats per task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prompt_chats_T2_T1_main | main | Table 5, col p-value, row Average number of open chats per task | Bivariate regressions on prompting metrics |  | 1.17 | 0.39 |  | 1.1 | 0.27 | 137 |  |  |  | count |  |  | 0.181 |  |  |  | p. 19 ✓ “Average number of open chats per task \| 1.17 (0.39) \| 1.10 (0.27) \| 0.181” |  |

*Why est_prompt_chats_T2_T1_main is the main estimate:* Only estimate of chats open per task

### E_prompt_sim_desc_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on TF-IDF cosine similarity between prompts and task description.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prompt_sim_desc_T2_T1_main | main | Table 5, col p-value, row TF-IDF cosine similarity between prompts and task description | Bivariate regressions on prompting metrics |  | 0.43 | 0.15 |  | 0.51 | 0.19 | 137 |  |  |  | index |  |  | 0.011 |  |  |  | p. 19 ✓ “TF-IDF cosine similarity between prompts and task description \| 0.43 (0.15) \| 0.51 (0.19) \| 0.011” | p. 19 ✓ “demonstrated higher similarity between their prompts and the task instructions (p < 0.05).” |

*Why est_prompt_sim_desc_T2_T1_main is the main estimate:* Only estimate of cosine similarity to description

### E_prompt_sim_out_T2_T1 — In Lesson preparation tasks, ChatGPT + Training (T2) versus ChatGPT (T1) on TF-IDF cosine similarity between ChatGPT outputs and teachers' submitted answers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prompt_sim_out_T2_T1_main | main | Table 5, col p-value, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers | Bivariate regressions on prompting metrics |  | 0.73 | 0.22 |  | 0.76 | 0.21 | 137 |  |  |  | index |  |  | 0.405 |  |  |  | p. 19 ✓ “TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers \| 0.73 (0.22) \| 0.76 (0.21) \| 0.405” |  |

*Why est_prompt_sim_out_T2_T1_main is the main estimate:* Only estimate of cosine similarity to output

### Effect estimates in the exhibits that belong to no estimand

- Table 3, All rows and columns: Descriptive means of quality by experimental group
- Table 4, All rows and columns: Descriptive means of time by experimental group
- Table A1, Bivariate columns: Bivariate regression estimates of average quality
- Table A2, Bivariate columns: Bivariate regression estimates of total time
- Table A3, Bivariate columns: Bivariate regression estimates of quality on Intro quiz
- Table A4, Bivariate columns: Bivariate regression estimates of quality on Course mail
- Table A5, Bivariate columns: Bivariate regression estimates of quality on Extended textbook exercise
- Table A6, Bivariate columns: Bivariate regression estimates of quality on Text & transfer questions
- Table A7, Bivariate columns: Bivariate regression estimates of time on Intro quiz
- Table A8, Bivariate columns: Bivariate regression estimates of time on Course mail
- Table A9, Bivariate columns: Bivariate regression estimates of time on Extended textbook exercise
- Table A10, Bivariate columns: Bivariate regression estimates of time on Text & transfer questions

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "online_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 204 (p. 9 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study was conducted online using Labvanced. It assesses the impact of ChatGPT on lesson preparation by adult education teachers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Lesson preparation tasks" |
| task_label | "writing" (p. 11 ✓) |
| soc_major_group | "25" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Teachers completed four different lesson preparation tasks (quiz, email, exercise extension, and questions)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (C)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 67 (p. 9 ✓) |
| arm_description | "No access to ChatGPT" (p. 4 ✓) |
| arm_notes | "Control group with internet search allowed." |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT (T1)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 65 (p. 9 ✓) |
| arm_description | "access to ChatGPT" (p. 4 ✓) |
| arm_notes | "T1 group acting as reference for AI vs AI comparison with T2." |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT (T1)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 65 (p. 9 ✓) |
| arm_description | "access to ChatGPT" (p. 4 ✓) |
| arm_notes | "ChatGPT group without prior AI training." |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT + Training (T2)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "teachers from adult education" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Germany"] (p. 11 ✓) |
| n_arm | 72 (p. 9 ✓) |
| arm_description | "access to ChatGPT with prior AI training" (p. 4 ✓) |
| arm_notes | "ChatGPT group with prior AI training." |
| ai_model | "ChatGPT 4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 60 result row(s) (25 reference-arm rows, 60 marked main). Quotes found: 159/159.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average quality per task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A1, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.368 ** |  | 0.002 | Table A1, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.418 *** |  | 0.001 | Table A1, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Average quality per task | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A1, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Average quality per task | full sample |  | main | ✓ |  |  |  | 0.050 |  | 0.689 | Table A1, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Total time on tasks | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Total time on tasks | full sample |  | main | ✓ |  |  |  | -34.266 *** |  | 0.0 | Table A2, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Total time on tasks | full sample |  | main | ✓ |  |  |  | -47.370 *** |  | 0.0 | Table A2, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Total time on tasks | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A2, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Total time on tasks | full sample |  | main | ✓ |  |  |  | -13.104 * |  | 0.014 | Table A2, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Quality: Task - Intro quiz | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Quality: Task - Intro quiz | full sample |  | main | ✓ |  |  |  | 0.041 |  | 0.811 | Table A3, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Quality: Task - Intro quiz | full sample |  | main | ✓ |  |  |  | 0.199 |  | 0.219 | Table A3, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Quality: Task - Intro quiz | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A3, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Quality: Task - Intro quiz | full sample |  | main | ✓ |  |  |  | 0.157 |  | 0.337 | Table A3, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Quality: Task - Course mail | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Quality: Task - Course mail | full sample |  | main | ✓ |  |  |  | 0.549 *** |  | 0.0 | Table A4, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Quality: Task - Course mail | full sample |  | main | ✓ |  |  |  | 0.606 *** |  | 0.0 | Table A4, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Quality: Task - Course mail | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Quality: Task - Course mail | full sample |  | main | ✓ |  |  |  | 0.057 |  | 0.716 | Table A4, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Quality: Task - Extended textbook exercise | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Quality: Task - Extended textbook exercise | full sample |  | main | ✓ |  |  |  | 0.047 |  | 0.788 | Table A5, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Quality: Task - Extended textbook exercise | full sample |  | main | ✓ |  |  |  | 0.221 |  | 0.183 | Table A5, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Quality: Task - Extended textbook exercise | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Quality: Task - Extended textbook exercise | full sample |  | main | ✓ |  |  |  | 0.174 |  | 0.279 | Table A5, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Quality: Task - Text & transfer questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Quality: Task - Text & transfer questions | full sample |  | main | ✓ |  |  |  | 0.869 *** |  | 0.0 | Table A6, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Quality: Task - Text & transfer questions | full sample |  | main | ✓ |  |  |  | 0.871 *** |  | 0.0 | Table A6, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Quality: Task - Text & transfer questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Quality: Task - Text & transfer questions | full sample |  | main | ✓ |  |  |  | 0.002 |  | 0.986 | Table A6, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Time: Task - Intro quiz | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A7, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Time: Task - Intro quiz | full sample |  | main | ✓ |  |  |  | -19.693 *** |  | 0.0 | Table A7, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Time: Task - Intro quiz | full sample |  | main | ✓ |  |  |  | -25.269 *** |  | 0.0 | Table A7, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Time: Task - Intro quiz | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A7, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Time: Task - Intro quiz | full sample |  | main | ✓ |  |  |  | -5.576 * |  | 0.047 | Table A7, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Time: Task - Course mail | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A8, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Time: Task - Course mail | full sample |  | main | ✓ |  |  |  | -8.176 *** |  | 0.0 | Table A8, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Time: Task - Course mail | full sample |  | main | ✓ |  |  |  | -9.171 *** |  | 0.0 | Table A8, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Time: Task - Course mail | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Time: Task - Course mail | full sample |  | main | ✓ |  |  |  | -0.995 |  | 0.337 | Table A8, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Time: Task - Extended textbook exercise | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A9, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Time: Task - Extended textbook exercise | full sample |  | main | ✓ |  |  |  | -3.217 |  | 0.203 | Table A9, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Time: Task - Extended textbook exercise | full sample |  | main | ✓ |  |  |  | -5.843 * |  | 0.012 | Table A9, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Time: Task - Extended textbook exercise | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Time: Task - Extended textbook exercise | full sample |  | main | ✓ |  |  |  | -2.626 |  | 0.117 | Table A9, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C |  | Time: Task - Text & transfer questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A10, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T1 | C | Time: Task - Text & transfer questions | full sample |  | main | ✓ |  |  |  | -4.246 * |  | 0.035 | Table A10, col Lasso - C as ref, row ChatGPT (T1) |
| T1 | T2 | C | Time: Task - Text & transfer questions | full sample |  | main | ✓ |  |  |  | -6.811 *** |  | 0.0 | Table A10, col Lasso - C as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Time: Task - Text & transfer questions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | T2 | C2 | Time: Task - Text & transfer questions | full sample |  | main | ✓ |  |  |  | -2.566 * |  | 0.015 | Table A10, col Lasso - T1 as ref, row ChatGPT + Training (T2) |
| T1 | C2 |  | Average words per prompt and task | full sample |  | reference | ✓ |  | 116.11 | 73.34 |  |  |  | Table 5, col p-value, row Average words per prompt and task |
| T1 | T2 | C2 | Average words per prompt and task | full sample |  | main | ✓ |  | 148.11 | 82.26 |  |  | 0.018 | Table 5, col p-value, row Average words per prompt and task |
| T1 | C2 |  | Average number of prompts per task | full sample |  | reference | ✓ |  | 2.4 | 1.33 |  |  |  | Table 5, col p-value, row Average number of prompts per task |
| T1 | T2 | C2 | Average number of prompts per task | full sample |  | main | ✓ |  | 1.94 | 1.32 |  |  | 0.048 | Table 5, col p-value, row Average number of prompts per task |
| T1 | C2 |  | Average number of open chats per task | full sample |  | reference | ✓ |  | 1.17 | 0.39 |  |  |  | Table 5, col p-value, row Average number of open chats per task |
| T1 | T2 | C2 | Average number of open chats per task | full sample |  | main | ✓ |  | 1.1 | 0.27 |  |  | 0.181 | Table 5, col p-value, row Average number of open chats per task |
| T1 | C2 |  | TF-IDF cosine similarity between prompts and task description | full sample |  | reference | ✓ |  | 0.43 | 0.15 |  |  |  | Table 5, col p-value, row TF-IDF cosine similarity between prompts and task description |
| T1 | T2 | C2 | TF-IDF cosine similarity between prompts and task description | full sample |  | main | ✓ |  | 0.51 | 0.19 |  |  | 0.011 | Table 5, col p-value, row TF-IDF cosine similarity between prompts and task description |
| T1 | C2 |  | TF-IDF cosine similarity between ChatGPT outputs and teachers' submitted answers | full sample |  | reference | ✓ |  | 0.73 | 0.22 |  |  |  | Table 5, col p-value, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers |
| T1 | T2 | C2 | TF-IDF cosine similarity between ChatGPT outputs and teachers' submitted answers | full sample |  | main | ✓ |  | 0.76 | 0.21 |  |  | 0.405 | Table 5, col p-value, row TF-IDF cosine similarity between ChatGPT outputs and teachers’ submitted answers |

### Checks: 10 failing, 157 warnings

- **fail** `tasks[0].results[12].effect:effect_value` number_not_in_quote: effect_value = 0.199 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.157 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.057 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = 0.221 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.174 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.871 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = 0.002 does not appear in its quote
- **fail** `tasks[0].results[39].effect:effect_value` number_not_in_quote: effect_value = -0.995 does not appear in its quote
- **fail** `tasks[0].results[44].effect:effect_value` number_not_in_quote: effect_value = -2.626 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 269 exceeds sample_size 204
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:p_value` number_on_page_not_in_quote: p_value = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:p_value` number_on_page_not_in_quote: p_value = 0.689 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.014 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:p_value` number_on_page_not_in_quote: p_value = 0.811 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:p_value` number_on_page_not_in_quote: p_value = 0.219 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:p_value` number_on_page_not_in_quote: p_value = 0.337 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.716 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:p_value` number_on_page_not_in_quote: p_value = 0.788 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.183 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:p_value` number_on_page_not_in_quote: p_value = 0.279 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.986 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:p_value` number_on_page_not_in_quote: p_value = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:p_value` number_on_page_not_in_quote: p_value = 0.337 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:p_value` number_on_page_not_in_quote: p_value = 0.203 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:p_value` number_on_page_not_in_quote: p_value = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:p_value` number_on_page_not_in_quote: p_value = 0.117 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:p_value` number_on_page_not_in_quote: p_value = 0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:p_value` number_on_page_not_in_quote: p_value = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 137 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 137 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 137 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 137 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 137 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 15 of 15
- estimands: 35 in both runs, 0 only here, 0 only in r2
- estimates: 35 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 32/32
- design cells over 0 runs and the primary: 50 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
