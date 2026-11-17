# Split extraction, a trial — Scaling Laws for Economic Productivity: Experimental Evidence in LLM-Assisted Consulting, Data Analyst, and Management Tasks (9505d2b709f9)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 139,020 input and 132,206 output tokens, about $1.86. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Professional workflow tasks | Participants completed complex workflows representative of their professions (Management, Consulting, Data Analysis), categorized into agentic and non-agentic tasks, with performance evaluated by expert peer graders. | Professionals across three high-skill domains (management, data analysis, and consulting) | p. 6 ✓ “Participants completed one of three tasks specific to their profession during the experiment. These tasks were designed to simulate real-world workflows” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Completed the task without AI assistance. | Professionals assigned to control |  |  | p. 2 ✓ “Workers were randomly assigned to a control group or to a treatment group equipped with one of thirteen different LLMs” |
| T1 | T1 |  |  | Any AI | Equipped with one of thirteen different LLMs. | Professionals assigned to AI access |  |  | p. 2 ✓ “Workers were randomly assigned to a control group or to a treatment group equipped with one of thirteen different LLMs” |
| C2 | T1 | yes | other_ai | Lower compute AI models | Assigned to an AI model with lower log training compute. | Professionals assigned to AI access |  |  | p. 11 ✓ “we replace calendar time with log training compute and recover elasticities with respect to a tenfold increase in compute.” |
| T2 | T1 |  |  | Higher compute AI models | Assigned to an AI model with higher log training compute. | Professionals assigned to AI access |  |  | p. 11 ✓ “we replace calendar time with log training compute and recover elasticities with respect to a tenfold increase in compute.” |
| C3 | T1 | yes | ai_alone | Lower compute AI models (AI alone) | AI model's autonomous output with no human, for lower compute models. | AI models |  |  | p. 18 ✓ “We collected "AI-only" responses for the same non-agentic tasks across a range of models, grading them using the same expert rubric” |
| T3 | T1 |  |  | Higher compute AI models (AI alone) | AI model's autonomous output with no human, for higher compute models. | AI models |  |  | p. 18 ✓ “We collected "AI-only" responses for the same non-agentic tasks across a range of models, grading them using the same expert rubric” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Earnings Per Minute (EPM) | $/min | up | performance | throughput | productivity_time | worker | Base payment for task divided by time taken | p. 7 ✓ “AI usage drives a statistically significant increase in base Earnings Per Minute (EPM) of $0.56 (p = 0.001), representing a 81.3% increase” |
| O2 | Output Quality (Grade) | 0-7 scale | up | performance | rating | productivity_quality | output | Assigned by expert peer graders | p. 7 ✓ “AI assistance raised output quality by 0.6 points (p < 0.001), an increase of 18% or 0.34 standard deviations.” |
| O3 | Total Earnings Per Minute (TEPM) | $/min | up | performance | throughput | productivity_time | worker | Total payment including bonuses divided by time taken | p. 7 ✓ “we consider the impact of AI assistance on Total Earnings Per Minute (TEPM), which incorporates both base pay and performance bonuses.” |
| O4 | Time Taken | seconds | down | performance | duration | productivity_time | worker | Time to complete the assigned task | p. 11 ✓ “we estimate how log time taken, earnings per minute (EPM), and total earnings per minute (TEPM) vary with model release month” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 1, Figure 1 | In T1, T1 versus C on EPM, for Full sample. | p. 7 ✓ “For tasks meeting the minimum quality threshold... the average earnings rose from $0.69 per minute for the control group to $1.24 per minute” |
| E2 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In T1, T1 versus C on Grade, for Full sample. | p. 7 ✓ “the average grade increases from 3.32 without AI to 3.91 with AI, an improvement of 0.60 points on a seven-point scale” |
| E3 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 3, Figure 3 | In T1, T1 versus C on TEPM, for Full sample. | p. 9 ✓ “Using the same paid-task sample and controlling for profession and task, AI assistance raises TEPM from $0.73 per minute to $1.79 per minute” |
| E4 | T1 | T1 vs C | O1 | Non-agentic vs Agentic tasks |  | interaction |  | Table 4 | In T1, T1 versus C on EPM, for Non-agentic vs Agentic tasks. | p. 10 ✓ “For Earnings Per Minute, the effect of any AI usage is $0.83 per minute on non-agentic tasks (p < 0.001) but only $0.18 per minute on agentic tasks” |
| E5 | T1 | T1 vs C | O1 | Non-agentic tasks |  | ai_vs_no_ai |  |  | In T1, T1 versus C on EPM, for Non-agentic tasks. | p. 10 ✓ “For Earnings Per Minute, the effect of any AI usage is $0.83 per minute on non-agentic tasks (p < 0.001)” |
| E6 | T1 | T1 vs C | O1 | Agentic tasks |  | ai_vs_no_ai |  |  | In T1, T1 versus C on EPM, for Agentic tasks. | p. 10 ✓ “but only $0.18 per minute on agentic tasks (p= 0.48), with the difference between the two significant at the 5% level” |
| E7 | T1 | T1 vs C | O2 | Non-agentic vs Agentic tasks |  | interaction |  | Table 5 | In T1, T1 versus C on Grade, for Non-agentic vs Agentic tasks. | p. 10 ✓ “For grades, AI raises quality by 0.82 points on a seven-point scale on non-agentic tasks... compared to 0.27 points on agentic tasks” |
| E8 | T1 | T1 vs C | O2 | Non-agentic tasks |  | ai_vs_no_ai |  | Figure 11 | In T1, T1 versus C on Grade, for Non-agentic tasks. | p. 10 ✓ “For grades, AI raises quality by 0.82 points on a seven-point scale on non-agentic tasks” |
| E9 | T1 | T1 vs C | O2 | Agentic tasks |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Grade, for Agentic tasks. | p. 10 ✓ “compared to 0.27 points on agentic tasks (p= 0.31); the difference is not statistically significant” |
| E10 | T1 | T1 vs C | O3 | Non-agentic vs Agentic tasks |  | interaction |  | Table 6 | In T1, T1 versus C on TEPM, for Non-agentic vs Agentic tasks. | p. 10 ✓ “Total Earnings Per Minute displays the sharpest heterogeneity: AI increases total earnings by $1.58 per minute on non-agentic tasks” |
| E11 | T1 | T1 vs C | O3 | Non-agentic tasks |  | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C on TEPM, for Non-agentic tasks. | p. 10 ✓ “Total Earnings Per Minute displays the sharpest heterogeneity: AI increases total earnings by $1.58 per minute on non-agentic tasks” |
| E12 | T1 | T1 vs C | O3 | Agentic tasks |  | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C on TEPM, for Agentic tasks. | p. 10 ✓ “but only $0.34 per minute on agentic tasks (p = 0.46), with the difference between these effects significant” |
| E13 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 7, Figure A1 | In T1, T1 versus C on Time Taken, for Full sample. | p. 33 ✓ “Table 7: Impact of AI Assistance on Time Taken (Grade≥2)” |
| E14 | T1 | T1 vs C | O4 | Non-agentic vs Agentic tasks |  | interaction |  | Table 8 | In T1, T1 versus C on Time Taken, for Non-agentic vs Agentic tasks. | p. 33 ✓ “Table 8: Heterogeneity by Task Type: Impact of AI on Time Taken” |
| E15 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 9, Figure 5 | In T1, T1 versus C on Time Taken, for Full sample. | p. 11 ✓ “Moving one year forward in model release date is associated with roughly an 8% reduction in time taken to complete a task” |
| E16 | T1 | T1 vs C | O4 | Consultants |  | ai_vs_no_ai |  | Figure A2 | In T1, T1 versus C on Time Taken, for Consultants. | p. 11 ✓ “full regression results and a breakdown of the scaling law by profession can be found in Table 9 and Figure A2 of Appendix A respectively” |
| E17 | T1 | T1 vs C | O4 | Data Analysts |  | ai_vs_no_ai |  | Figure A2 | In T1, T1 versus C on Time Taken, for Data Analysts. | p. 11 ✓ “full regression results and a breakdown of the scaling law by profession can be found in Table 9 and Figure A2 of Appendix A respectively” |
| E18 | T1 | T1 vs C | O4 | Managers |  | ai_vs_no_ai |  | Figure A2 | In T1, T1 versus C on Time Taken, for Managers. | p. 11 ✓ “full regression results and a breakdown of the scaling law by profession can be found in Table 9 and Figure A2 of Appendix A respectively” |
| E19 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 10, Figure 6 | In T1, T1 versus C on EPM, for Full sample. | p. 12 ✓ “Our regression estimates indicate that each month of frontier model progress is associated with an increase in base earnings of $0.019 per minute” |
| E20 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 11, Figure 7 | In T1, T1 versus C on TEPM, for Full sample. | p. 13 ✓ “our estimates indicate that for every month of frontier model progress, a worker’s total earnings capacity increases by $0.037 per minute” |
| E21 | T1 | T1 vs C | O4 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 16, Figure 8 | In T1, T1 versus C on Time Taken, for Non-agentic tasks. | p. 39 ✓ “Table 16: Scaling Laws for Time Taken over Calendar Time (Non-agentic Tasks)” |
| E22 | T1 | T1 vs C | O4 | Agentic tasks |  | ai_vs_no_ai |  | Table 17, Figure 8 | In T1, T1 versus C on Time Taken, for Agentic tasks. | p. 39 ✓ “Table 17: Scaling Laws for Time Taken over Calendar Time (Agentic Tasks)” |
| E23 | T1 | T1 vs C | O1 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 20, Figure 9 | In T1, T1 versus C on EPM, for Non-agentic tasks. | p. 42 ✓ “Table 20: Scaling Laws for Earnings Per Minute over Calendar Time (Non-agentic Tasks)” |
| E24 | T1 | T1 vs C | O1 | Agentic tasks |  | ai_vs_no_ai |  | Table 21, Figure 9 | In T1, T1 versus C on EPM, for Agentic tasks. | p. 42 ✓ “Table 21: Scaling Laws for Earnings Per Minute over Calendar Time (Agentic Tasks)” |
| E25 | T1 | T1 vs C | O3 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 24, Figure A7 | In T1, T1 versus C on TEPM, for Non-agentic tasks. | p. 45 ✓ “Table 24: Scaling Laws for Total Earnings Per Minute over Calendar Time (Non-agentic Tasks)” |
| E26 | T1 | T1 vs C | O3 | Agentic tasks |  | ai_vs_no_ai |  | Table 25, Figure A7 | In T1, T1 versus C on TEPM, for Agentic tasks. | p. 45 ✓ “Table 25: Scaling Laws for Total Earnings Per Minute over Calendar Time (Agentic Tasks)” |
| E27 | T1 | T1 vs C | O2 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 28 | In T1, T1 versus C on Grade, for Non-agentic tasks. | p. 47 ✓ “Table 28: Scaling Laws for Output Quality over Calendar Time, by Task Type” |
| E28 | T1 | T1 vs C | O2 | Agentic tasks |  | ai_vs_no_ai |  | Table 28 | In T1, T1 versus C on Grade, for Agentic tasks. | p. 47 ✓ “Table 28: Scaling Laws for Output Quality over Calendar Time, by Task Type” |
| E29 | T1 | T2 vs C2 | O4 | Full sample |  | ai_vs_ai |  | Table 12, Figure 8 | In T1, T2 versus C2 on Time Taken, for Full sample. | p. 17 ✓ “The regression analysis reveals a log-linear relationship where a ten-fold increase in training compute corresponds to approximately a 6% reduction in task completion time” |
| E30 | T1 | T2 vs C2 | O4 | Consultants |  | ai_vs_ai |  | Table 13 | In T1, T2 versus C2 on Time Taken, for Consultants. | p. 36 ✓ “Table 13: Scaling Laws for Time Taken over Log Compute, by Profession (AI Users Only, Grade>0)” |
| E31 | T1 | T2 vs C2 | O4 | Data Analysts |  | ai_vs_ai |  | Table 13 | In T1, T2 versus C2 on Time Taken, for Data Analysts. | p. 36 ✓ “Table 13: Scaling Laws for Time Taken over Log Compute, by Profession (AI Users Only, Grade>0)” |
| E32 | T1 | T2 vs C2 | O4 | Managers |  | ai_vs_ai |  | Table 13 | In T1, T2 versus C2 on Time Taken, for Managers. | p. 36 ✓ “Table 13: Scaling Laws for Time Taken over Log Compute, by Profession (AI Users Only, Grade>0)” |
| E33 | T1 | T2 vs C2 | O1 | Full sample |  | ai_vs_ai |  | Table 14, Figure A3 | In T1, T2 versus C2 on EPM, for Full sample. | p. 37 ✓ “Table 14: Scaling Laws for Earnings Per Minute over Log Compute (AI Users Only, Grade>0)” |
| E34 | T1 | T2 vs C2 | O3 | Full sample |  | ai_vs_ai |  | Table 15, Figure A4 | In T1, T2 versus C2 on TEPM, for Full sample. | p. 38 ✓ “Table 15: Scaling Laws for Total Earnings Per Minute over Log Compute (AI Users Only, Grade>0)” |
| E35 | T1 | T2 vs C2 | O4 | Non-agentic tasks |  | ai_vs_ai |  | Table 18, Figure A5 | In T1, T2 versus C2 on Time Taken, for Non-agentic tasks. | p. 40 ✓ “Table 18: Scaling Laws for Time Taken over Log Compute (Non-agentic Tasks, AI Users Only)” |
| E36 | T1 | T2 vs C2 | O4 | Agentic tasks |  | ai_vs_ai |  | Table 19, Figure A5 | In T1, T2 versus C2 on Time Taken, for Agentic tasks. | p. 41 ✓ “Table 19: Scaling Laws for Time Taken over Log Compute (Agentic Tasks, AI Users Only)” |
| E37 | T1 | T2 vs C2 | O1 | Non-agentic tasks |  | ai_vs_ai |  | Table 22, Figure A6 | In T1, T2 versus C2 on EPM, for Non-agentic tasks. | p. 43 ✓ “Table 22: Scaling Laws for Earnings Per Minute over Log Compute (Non-agentic Tasks, AI Users Only)” |
| E38 | T1 | T2 vs C2 | O1 | Agentic tasks |  | ai_vs_ai |  | Table 23, Figure A6 | In T1, T2 versus C2 on EPM, for Agentic tasks. | p. 43 ✓ “Table 23: Scaling Laws for Earnings Per Minute over Log Compute (Agentic Tasks, AI Users Only)” |
| E39 | T1 | T2 vs C2 | O3 | Non-agentic tasks |  | ai_vs_ai |  | Table 26, Figure A8 | In T1, T2 versus C2 on TEPM, for Non-agentic tasks. | p. 46 ✓ “Table 26: Scaling Laws for Total Earnings Per Minute over Log Compute (Non-agentic Tasks, AI Users Only)” |
| E40 | T1 | T2 vs C2 | O3 | Agentic tasks |  | ai_vs_ai |  | Table 27, Figure A8 | In T1, T2 versus C2 on TEPM, for Agentic tasks. | p. 46 ✓ “Table 27: Scaling Laws for Total Earnings Per Minute over Log Compute (Agentic Tasks, AI Users Only)” |
| E41 | T1 | T2 vs C2 | O2 | Non-agentic tasks |  | ai_vs_ai |  | Table 29, Figure 13 | In T1, T2 versus C2 on Grade, for Non-agentic tasks. | p. 19 ✓ “The average grades of human participants assisted by AI are displayed against the log compute of the model they used in Figure 13.” |
| E42 | T1 | T2 vs C2 | O2 | Agentic tasks |  | ai_vs_ai |  | Table 29 | In T1, T2 versus C2 on Grade, for Agentic tasks. | p. 47 ✓ “Table 29: Scaling Laws for Output Quality over Log Compute, by Task Type (AI Users Only)” |
| E43 | T1 | T3 vs C3 | O2 | Non-agentic tasks |  | human_ai_vs_ai |  | Table 30, Figure 12 | In T1, T3 versus C3 on Grade, for Non-agentic tasks. | p. 19 ✓ “The relationship between these grades and the log training compute of the model is plotted in Figure 12” |

## b. The exhibits as printed

### Table 1 (p. 29) — Impact of AI Assistance on Earnings Per Minute (Grade≥2)

Cells found on the page: 12/12 (table_cells).

|  | (1) EPM | (2) EPM |
|---|---|---|
| Bot Dummy | 0.492*** | 0.558*** |
| Bot Dummy (SE) | (0.171) | (0.164) |
| Constant | 0.982*** | 0.686** |
| Constant (SE) | (0.140) | (0.277) |
| Controls | No | Yes |
| Observations | 437 | 437 |
| R-squared | 0.0187 | 0.1219 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 2 (p. 30) — Impact of AI Assistance on Output Quality (Grade̸= 0)

Cells found on the page: 12/12 (table_cells).

|  | (1) Grade | (2) Grade |
|---|---|---|
| Bot Dummy | 0.561*** | 0.595*** |
| Bot Dummy (SE) | (0.169) | (0.170) |
| Constant | 3.609*** | 3.319*** |
| Constant (SE) | (0.138) | (0.281) |
| Controls | No | Yes |
| Observations | 479 | 479 |
| R-squared | 0.0225 | 0.0565 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 3 (p. 30) — Impact of AI Assistance on Total Earnings Per Minute (Grade≥2)

Cells found on the page: 12/12 (table_cells).

|  | (1) TEPM | (2) TEPM |
|---|---|---|
| Bot Dummy | 0.955*** | 1.060*** |
| Bot Dummy (SE) | (0.307) | (0.300) |
| Constant | 1.342*** | 0.727 |
| Constant (SE) | (0.251) | (0.506) |
| Controls | No | Yes |
| Observations | 437 | 437 |
| R-squared | 0.0217 | 0.0990 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 4 (p. 31) — Heterogeneity by Task Type: Impact of AI on Earnings Per Minute

Cells found on the page: 10/10 (table_cells).

|  | (1) EPM ($/min) |
|---|---|
| Bot Dummy | 0.832*** |
| Bot Dummy (SE) | (0.215) |
| Agentic Task | 0.225 |
| Agentic Task (SE) | (0.287) |
| Bot Dummy×Agentic | -0.654** |
| Bot Dummy×Agentic (SE) | (0.332) |
| Constant | 0.527* |
| Constant (SE) | (0.288) |
| Profession×Task FE | Yes |
| Observations | 437 |
| R-squared | 0.130 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 5 (p. 31) — Heterogeneity by Task Type: Impact of AI on Output Quality

Cells found on the page: 10/10 (table_cells).

|  | (1) Grade (0–7) |
|---|---|
| Bot Dummy | 0.824*** |
| Bot Dummy (SE) | (0.222) |
| Agentic Task | 0.468 |
| Agentic Task (SE) | (0.294) |
| Bot Dummy×Agentic | -0.553 |
| Bot Dummy×Agentic (SE) | (0.344) |
| Constant | 3.191*** |
| Constant (SE) | (0.292) |
| Profession×Task FE | Yes |
| Observations | 479 |
| R-squared | 0.062 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 6 (p. 32) — Heterogeneity by Task Type: Impact of AI on Total Earnings Per Minute

Cells found on the page: 10/10 (table_cells).

|  | (1) TEPM ($/min) |
|---|---|
| Bot Dummy | 1.576*** |
| Bot Dummy (SE) | (0.392) |
| Agentic Task | 0.603 |
| Agentic Task (SE) | (0.523) |
| Bot Dummy×Agentic | -1.232** |
| Bot Dummy×Agentic (SE) | (0.606) |
| Constant | 0.428 |
| Constant (SE) | (0.525) |
| Profession×Task FE | Yes |
| Observations | 437 |
| R-squared | 0.108 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 7 (p. 33) — Impact of AI Assistance on Time Taken (Grade≥2)

Cells found on the page: 14/14 (table_cells).

|  | (1) Time (seconds) | (2) Time (seconds) |
|---|---|---|
| Bot Dummy | -100.99 | -143.47 |
| Bot Dummy (SE) | (124.56) | (116.19) |
| Constant | 1599.99*** | 1404.33*** |
| Constant (SE) | (101.82) | (195.74) |
| Controls (Prof.×Task) | No | Yes |
| Observations | 437 | 437 |
| R-squared | 0.0015 | 0.1628 |
| Adj. R-squared | -0.0008 | 0.1451 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 8 (p. 33) — Heterogeneity by Task Type: Impact of AI on Time Taken

Cells found on the page: 11/11 (table_cells).

|  | (1) Time (seconds) |
|---|---|
| Bot Dummy | -171.45 |
| Bot Dummy (SE) | (152.54) |
| Agentic Task | 456.21** |
| Agentic Task (SE) | (203.46) |
| Bot Dummy×Agentic | 66.83 |
| Bot Dummy×Agentic (SE) | (235.77) |
| Constant | 1420.52*** |
| Constant (SE) | (204.11) |
| Profession×Task FE | Yes |
| Observations | 437 |
| R-squared | 0.163 |
| Adj. R-squared | 0.143 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 9 (p. 34) — Scaling Laws for Time Taken over Calendar Time

Cells found on the page: 14/14 (table_cells).

|  | (1) Log Time | (2) Log Time |
|---|---|---|
| Months since Nov 2022 | -0.0071** | -0.0069** |
| Months since Nov 2022 (SE) | (0.0034) | (0.0033) |
| Constant | 7.045*** | 7.092*** |
| Constant (SE) | (0.113) | (0.051) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 473 | 470 |
| R-squared | 0.1681 | 0.2538 |

*Notes:* Standard errors in parentheses
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 10 (p. 35) — Scaling Laws for Earnings Per Minute over Calendar Time

Cells found on the page: 14/14 (table_cells).

|  | (1) EPM ($/min) | (2) EPM ($/min) |
|---|---|---|
| Months since Nov 2022 | 0.0194*** | 0.0239*** |
| Months since Nov 2022 (SE) | (0.0061) | (0.0064) |
| Constant | 0.9447*** | 4.3201*** |
| Constant (SE) | (0.1672) | (1.2081) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 477 | 474 |
| R-squared | 0.1107 | 0.2480 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 11 (p. 35) — Scaling Laws for Total Earnings Per Minute over Calendar Time

Cells found on the page: 14/14 (table_cells).

|  | (1) TEPM ($/min) | (2) TEPM ($/min) |
|---|---|---|
| Months since Nov 2022 | 0.0365*** | 0.0428*** |
| Months since Nov 2022 (SE) | (0.0103) | (0.0104) |
| Constant | 1.0292*** | 2.0394 |
| Constant (SE) | (0.2695) | (1.8310) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 477 | 474 |
| R-squared | 0.0910 | 0.2392 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 12 (p. 36) — Scaling Laws for Time Taken over Log Compute (AI Users Only, Grade>0)

Cells found on the page: 12/12 (table_cells).

|  | (1) Log Time | (2) Log Time |
|---|---|---|
| Log training compute | -0.0463 | -0.0608 |
| Log training compute (SE) | (0.0635) | (0.0593) |
| Constant | 8.1141*** | 8.4926*** |
| Constant (SE) | (1.5924) | (1.5029) |
| Profession×Task FE | No | Yes |
| Observations | 316 | 316 |
| R-squared | 0.0017 | 0.1912 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 13 (p. 36) — Scaling Laws for Time Taken over Log Compute, by Profession (AI Users Only, Grade>0)

Cells found on the page: 18/18 (table_cells).

|  | (1) Consultants | (2) Data Analysts | (3) Managers |
|---|---|---|---|
| Log training compute | 0.0564 | -0.0959 | -0.0963 |
| Log training compute (SE) | (0.1301) | (0.0909) | (0.0964) |
| Constant | 5.5589* | 9.3227*** | 9.8636*** |
| Constant (SE) | (3.2798) | (2.2841) | (2.4264) |
| Task FE | Yes | Yes | Yes |
| Observations | 85 | 131 | 100 |
| R-squared | 0.0910 | 0.0385 | 0.3751 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 14 (p. 37) — Scaling Laws for Earnings Per Minute over Log Compute (AI Users Only, Grade>0)

Cells found on the page: 12/12 (table_cells).

|  | (1) EPM ($/min) | (2) EPM ($/min) |
|---|---|---|
| Log training compute | 0.1152 | 0.1213 |
| Log training compute (SE) | (0.1238) | (0.1181) |
| Constant | -1.4430 | -1.7521 |
| Constant (SE) | (3.1080) | (3.0359) |
| Profession×Task FE | No | Yes |
| Observations | 316 | 316 |
| R-squared | 0.0025 | 0.1386 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 15 (p. 38) — Scaling Laws for Total Earnings Per Minute over Log Compute (AI Users Only, Grade>0)

Cells found on the page: 12/12 (table_cells).

|  | (1) TEPM ($/min) | (2) TEPM ($/min) |
|---|---|---|
| Log training compute | 0.2288 | 0.2211 |
| Log training compute (SE) | (0.2168) | (0.2127) |
| Constant | -3.5457 | -3.8920 |
| Constant (SE) | (5.4446) | (5.3639) |
| Profession×Task FE | No | Yes |
| Observations | 316 | 316 |
| R-squared | 0.0031 | 0.1245 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 16 (p. 39) — Scaling Laws for Time Taken over Calendar Time (Non-agentic Tasks)

Cells found on the page: 14/14 (table_cells).

|  | (1) Log Time | (2) Log Time |
|---|---|---|
| Months since Nov 2022 | -0.0095** | -0.0092** |
| Months since Nov 2022 (SE) | (0.0041) | (0.0045) |
| Constant | 7.0781*** | 3.5840*** |
| Constant (SE) | (0.1156) | (0.3345) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 266 | 264 |
| R-squared | 0.1255 | 0.3444 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 17 (p. 39) — Scaling Laws for Time Taken over Calendar Time (Agentic Tasks)

Cells found on the page: 14/14 (table_cells).

|  | (1) Log Time | (2) Log Time |
|---|---|---|
| Months since Nov 2022 | -0.0041 | -0.0084 |
| Months since Nov 2022 (SE) | (0.0053) | (0.0061) |
| Constant | 7.2173*** | 5.5049*** |
| Constant (SE) | (0.1514) | (1.0205) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 211 | 210 |
| R-squared | 0.0174 | 0.2025 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 18 (p. 40) — Scaling Laws for Time Taken over Log Compute (Non-agentic Tasks, AI Users Only)

Cells found on the page: 12/12 (table_cells).

|  | (1) Log Time | (2) Log Time |
|---|---|---|
| Log training compute | -0.0553 | -0.0097 |
| Log training compute (SE) | (0.0804) | (0.0933) |
| Constant | 8.3546*** | 4.5927*** |
| Constant (SE) | (2.0338) | (1.2875) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 167 | 165 |
| R-squared | 0.1429 | 0.4589 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 19 (p. 41) — Scaling Laws for Time Taken over Log Compute (Agentic Tasks, AI Users Only)

Cells found on the page: 12/12 (table_cells).

|  | (1) Log Time | (2) Log Time |
|---|---|---|
| Log training compute | -0.0674 | -0.0726 |
| Log training compute (SE) | (0.0880) | (0.0931) |
| Constant | 8.7038*** | 5.1763*** |
| Constant (SE) | (2.1882) | (1.6082) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 149 | 148 |
| R-squared | 0.0391 | 0.2713 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 20 (p. 42) — Scaling Laws for Earnings Per Minute over Calendar Time (Non-agentic Tasks)

Cells found on the page: 14/14 (table_cells).

|  | (1) EPM ($/min) | (2) EPM ($/min) |
|---|---|---|
| Months since Nov 2022 | 0.0280*** | 0.0323*** |
| Months since Nov 2022 (SE) | (0.0092) | (0.0102) |
| Constant | 0.8403*** | 0.0587 |
| Constant (SE) | (0.2199) | (0.3396) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 266 | 264 |
| R-squared | 0.0912 | 0.3249 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 21 (p. 42) — Scaling Laws for Earnings Per Minute over Calendar Time (Agentic Tasks)

Cells found on the page: 14/14 (table_cells).

|  | (1) EPM ($/min) | (2) EPM ($/min) |
|---|---|---|
| Months since Nov 2022 | 0.0070 | 0.0108 |
| Months since Nov 2022 (SE) | (0.0065) | (0.0071) |
| Constant | 0.7164*** | 0.2586 |
| Constant (SE) | (0.1597) | (0.3939) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 211 | 210 |
| R-squared | 0.0107 | 0.2624 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 22 (p. 43) — Scaling Laws for Earnings Per Minute over Log Compute (Non-agentic Tasks, AI Users Only)

Cells found on the page: 12/12 (table_cells).

|  | (1) EPM ($/min) | (2) EPM ($/min) |
|---|---|---|
| Log training compute | 0.1122 | -0.0082 |
| Log training compute (SE) | (0.1894) | (0.2048) |
| Constant | -1.1943 | 0.8403 |
| Constant (SE) | (4.7931) | (1.2500) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 167 | 165 |
| R-squared | 0.0967 | 0.4721 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 23 (p. 43) — Scaling Laws for Earnings Per Minute over Log Compute (Agentic Tasks, AI Users Only)

Cells found on the page: 12/12 (table_cells).

|  | (1) EPM ($/min) | (2) EPM ($/min) |
|---|---|---|
| Log training compute | 0.1320 | 0.1353 |
| Log training compute (SE) | (0.1282) | (0.1144) |
| Constant | -2.4216 | -2.1840** |
| Constant (SE) | (3.2615) | (0.9598) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 149 | 148 |
| R-squared | 0.0298 | 0.3411 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 24 (p. 45) — Scaling Laws for Total Earnings Per Minute over Calendar Time (Non-agentic Tasks)

Cells found on the page: 14/14 (table_cells).

|  | (1) TEPM ($/min) | (2) TEPM ($/min) |
|---|---|---|
| Months since Nov 2022 | 0.0541*** | 0.0595*** |
| Months since Nov 2022 (SE) | (0.0155) | (0.0162) |
| Constant | 1.2509*** | 0.4246 |
| Constant (SE) | (0.3665) | (0.5264) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 266 | 264 |
| R-squared | 0.0873 | 0.3399 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 25 (p. 45) — Scaling Laws for Total Earnings Per Minute over Calendar Time (Agentic Tasks)

Cells found on the page: 14/14 (table_cells).

|  | (1) TEPM ($/min) | (2) TEPM ($/min) |
|---|---|---|
| Months since Nov 2022 | 0.0112 | 0.0177 |
| Months since Nov 2022 (SE) | (0.0118) | (0.0119) |
| Constant | 1.0106*** | -0.1575 |
| Constant (SE) | (0.2886) | (0.6751) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 211 | 210 |
| R-squared | 0.0065 | 0.3168 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 26 (p. 46) — Scaling Laws for Total Earnings Per Minute over Log Compute (Non-agentic Tasks, AI Users Only)

Cells found on the page: 12/12 (table_cells).

|  | (1) TEPM ($/min) | (2) TEPM ($/min) |
|---|---|---|
| Log training compute | 0.2205 | 0.0707 |
| Log training compute (SE) | (0.3322) | (0.3371) |
| Constant | -3.3331 | 2.1330 |
| Constant (SE) | (8.4104) | (2.0598) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 167 | 165 |
| R-squared | 0.0961 | 0.4758 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 27 (p. 46) — Scaling Laws for Total Earnings Per Minute over Log Compute (Agentic Tasks, AI Users Only)

Cells found on the page: 12/12 (table_cells).

|  | (1) TEPM ($/min) | (2) TEPM ($/min) |
|---|---|---|
| Log training compute | 0.2217 | 0.1772 |
| Log training compute (SE) | (0.2485) | (0.1947) |
| Constant | -3.9494 | -2.8145** |
| Constant (SE) | (6.3202) | (1.6344) |
| Profession×Task FE | Yes | Yes |
| Full controls | No | Yes |
| Observations | 149 | 148 |
| R-squared | 0.0184 | 0.3614 |

*Notes:* Robust (HC1) standard errors in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 28 (p. 47) — Scaling Laws for Output Quality over Calendar Time, by Task Type

Cells found on the page: 14/14 (table_cells).

|  | (1) Non-agentic | (2) Agentic |
|---|---|---|
| Months since Nov 2022 | 0.0320*** | 0.0042 |
| Months since Nov 2022 (SE) | (0.0090) | (0.0109) |
| Constant | 3.262*** | 3.989*** |
| Constant (SE) | (0.275) | (0.327) |
| Profession×Task FE | Yes | Yes |
| Observations | 266 | 211 |
| R-squared | 0.0754 | 0.0348 |

*Notes:* Robust (HC1) standard errors in parentheses. Sample excludes Grade = 0.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 29 (p. 47) — Scaling Laws for Output Quality over Log Compute, by Task Type (AI Users Only)

Cells found on the page: 12/12 (table_cells).

|  | (1) Non-agentic | (2) Agentic |
|---|---|---|
| Log training compute | -0.0302 | -0.0151 |
| Log training compute (SE) | (0.1549) | (0.1907) |
| Constant | 4.839 | 4.645 |
| Constant (SE) | (3.954) | (4.789) |
| Profession×Task FE | Yes | Yes |
| Observations | 167 | 149 |
| R-squared | 0.0490 | 0.0611 |

*Notes:* Robust (HC1) standard errors in parentheses. Sample excludes Grade = 0 and restricts to compute>0.
* p¡0.1, ** p¡0.05, *** p¡0.01

### Table 30 (p. 48) — Scaling Laws for Output Quality over Log Compute (AI-only, 11 Models)

Cells found on the page: 6/6 (table_cells).

|  | (1) Grade (0–7) |
|---|---|
| Log training compute | 0.513*** |
| Log training compute (SE) | (3.27) |
| Constant | -8.342** |
| Constant (SE) | (-2.10) |
| Observations | 109 |
| R-squared | 0.091 |

*Notes:* t-statistics in parentheses.
* p¡0.1, ** p¡0.05, *** p¡0.01

### A/B Test Data Summary (p. 59) — A/B Test Data Summary

Cells found on the page: 18/18 (table_cells).

| Version | Users Tested | Conversion Rate (%) | Avg. Time to Checkout | Drop-off Rate (%) |
|---|---|---|---|---|
| A (Old Design) | 1,000 | 12.5% | 95s | 18.2% |
| B (New Design) | 1,000 | 14.2% | 92s | 15.2% |
| C (Alternative Design 1) | 3,000 | 14.1% | 86s | 15.5% |
| D (Alternative Design 2) | 250 | 13.9% | 87s | 15.8% |

### Dataset: (p. 61) — Dataset:

Cells found on the page: 60/60 (table_cells).

| Client ID | Sale Completed | Sales Amount ($) | No. of Employees | Lead Score | Partner Assigned |
|---|---|---|---|---|---|
| 101 | 0 | 0 | 316 | 0.57 | 1 |
| 102 | 0 | 0 | 144 | 0.69 | 1 |
| 103 | 1 | 10699 | 30 | 0.70 | 1 |
| 104 | 1 | 8987 | 338 | 0.50 | 0 |
| 105 | 0 | 0 | 176 | 0.93 | 1 |
| 106 | 1 | 12875 | 400 | 88. | 0 |
| 107 | 0 | 0 | 200 | 0.55 | 1 |
| 108 | 1 | 17456 | 35 | 0.95 | 1 |
| 109 | 0 | 0 | 90 | 0.62 | 0 |
| 110 | 1 | 19342 | 500 | 0.91 | 1 |
| 111 | - | 0 | 60 | 0.50 | 0 |
| 112 | - | 13452 | 110 | 83. | 1 |
| 113 | - | 0 | 45 | 0.65 | 0 |
| 114 | - | 14789 | 320 | 0.87 | 1 |
| 115 | - | 0 | 75 | 0.59 | 0 |
| 116 | 1 | 16004 | 50 | 86. | 1 |
| 117 | 0 | 0 | 90 | 0.57 | 0 |
| 118 | 1 | 21089 | 280 | 0.90 | 1 |
| 119 | 1 | 9875 | 60 | 81. | 1 |
| 120 | 0 | 0 | 100 | 0.63 | 0 |

### Vendor Options & Key Considerations (p. 68) — Vendor Options & Key Considerations

Cells found on the page: 9/9 (table_cells).

| Vendor | Price per Ton ($) | Delivery Reliability | Contract Terms | Additional Notes |
|---|---|---|---|---|
| Apex Metals | 1,500 | High (98% on-time) | 30% upfront, balance on delivery | Strong industry reputation, but least flexible on pricing. |
| Titanium Corp | 1,350 | Medium (90% on-time) | 50% upfront, balance over 6 months | Lower price but has had some delays in past projects. |
| Delta Steel | 1,420 | High (97% on-time) | 20% upfront, balance over 12 months | Competitive pricing and favorable payment terms, but a newer player in the industry. |

### Figure 1 (p. 8) — Impact on Earnings Per Minute of AI Usage

Effect of AI on base earnings per minute.

| label | value |
|---|---|
| Without AI | 0.69 |
| With AI | 1.24 |

Numbers found on the page: 2/2.

### Figure 2 (p. 8) — Impact on Grades of AI Usage

Effect of AI on average grade.

| label | value |
|---|---|
| Without AI | 3.32 |
| With AI | 3.91 |

Numbers found on the page: 2/2.

### Figure 3 (p. 9) — Impact on Total Earnings Per Minute (TEPM) of AI Usage

Effect of AI on total earnings per minute.

| label | value |
|---|---|
| Without AI | 0.73 |
| With AI | 1.79 |

Numbers found on the page: 2/2.

### Figure 4 (p. 10) — Heterogeneity in TEPM Gains by Task Type

Effect of AI on TEPM by task type.

| label | value |
|---|---|
| Non-agentic | 1.58 |
| Agentic | 0.34 |

Numbers found on the page: 2/2.

### Figure 5 (p. 12) — Scaling Laws for Time Taken over Calendar Time

Effect of calendar time on log time taken.

| label | value |
|---|---|
| Annotation | ≈8% reduction in time per year |

Numbers found on the page: 1/1.

### Figure 6 (p. 13) — Scaling Laws for Earnings over Calendar Time

Effect of calendar time on earnings per minute.

| label | value |
|---|---|
| Annotation | ≈$13.97/hour increase in earnings per year |

Numbers found on the page: 1/1.

### Figure 7 (p. 14) — Scaling Laws for Total Earnings Per Minute over Calendar Time

Effect of calendar time on total earnings per minute.

| label | value |
|---|---|
| Annotation | ≈$26.30/hour increase per year |

Numbers found on the page: 1/1.

### Figure 8 (p. 15) — Scaling Laws for Time Taken over Calendar Time, by Task Type

Effect of calendar time on time taken by task type.

| label | value |
|---|---|
| Non-agentic tasks | ≈10.7% reduction in time per year |
| Agentic tasks | ≈4.8% reduction in time per year |

Numbers found on the page: 2/2.

### Figure 9 (p. 16) — Scaling Laws for Earnings Per Minute over Calendar Time, by Task Type

Effect of calendar time on EPM by task type.

| label | value |
|---|---|
| Non-agentic tasks | ≈$20.40/hour increase per year |
| Agentic tasks | ≈$4.80/hour increase per year |

Numbers found on the page: 2/2.

### Figure 8 (p. 17) — Scaling Laws for Time Taken over Log Compute

Effect of log compute on time taken.

| label | value |
|---|---|
| Annotation | ≈5.9% reduction in time per 10x compute (p = 0.305) |

Numbers found on the page: 1/1.

### Figure 11 (p. 19) — Impact on Grades of AI Usage (Non-agentic Tasks Only)

AI effect on non-agentic task grades.

| label | value |
|---|---|
| Without AI | 3.52 |
| With AI | 4.34 |

Numbers found on the page: 2/2.

### Figure 12 (p. 20) — Average Grade of AI-only Response over Log Compute

Effect of log compute on AI-only grades.

| label | value |
|---|---|
| Annotation | 0.51 point increase in grade per 10x compute |

Numbers found on the page: 1/1.

### Figure 13 (p. 21) — Scaling Laws for Human + AI Output Quality over Log Compute (Non-agentic Tasks Only)

Effect of log compute on Human+AI grades.

| label | value |
|---|---|
| Annotation | ≈ −0.03 grade points per 10x compute |

Numbers found on the page: 1/1.

### Figure A1 (p. 32) — Impact on Time Taken of AI Usage

Effect of AI on task completion time.

| label | value |
|---|---|
| Without AI | 1,628 |
| With AI | 1,485 |

Numbers found on the page: 2/2.

### Figure A2 (p. 34) — Scaling Laws for Time Taken over Calendar Time, by Profession

Effect of calendar time on time taken by profession.

| label | value |
|---|---|
| Consultants | ≈15% quicker/yr |
| Data Analysts | ≈8% quicker/yr |
| Managers | ≈4% quicker/yr |

Numbers found on the page: 3/3.

### Figure A3 (p. 37) — Scaling Laws for Earnings Per Minute over Log Compute

Effect of log compute on EPM.

| label | value |
|---|---|
| Annotation | ≈$7.20/hour per 10x compute |

Numbers found on the page: 1/1.

### Figure A4 (p. 38) — Scaling Laws for Total Earnings Per Minute over Log Compute

Effect of log compute on TEPM.

| label | value |
|---|---|
| Annotation | ≈$13.20/hour per 10x compute |

Numbers found on the page: 1/1.

### Figure A5 (p. 40) — Scaling Laws for Time Taken over Log Compute, by Task Type

Effect of log compute on time taken by task type.

| label | value |
|---|---|
| Non-agentic tasks | ≈5.4% reduction in time per 10x compute |
| Agentic tasks | ≈6.5% reduction in time per 10x compute |

Numbers found on the page: 2/2.

### Figure A6 (p. 41) — Scaling Laws for Earnings Per Minute over Log Compute, by Task Type

Effect of log compute on EPM by task type.

| label | value |
|---|---|
| Non-agentic tasks | ≈$0.11/min increase per 10x compute |
| Agentic tasks | ≈$0.13/min increase per 10x compute |

Numbers found on the page: 2/2.

### Figure A7 (p. 44) — Scaling Laws for Total Earnings Per Minute over Calendar Time, by Task Type

Effect of calendar time on TEPM by task type.

| label | value |
|---|---|
| Non-agentic tasks | ≈$0.65/min increase per year |
| Agentic tasks | ≈$0.13/min increase per year |

Numbers found on the page: 2/2.

### Figure A8 (p. 44) — Scaling Laws for Total Earnings Per Minute over Log Compute, by Task Type

Effect of log compute on TEPM by task type.

| label | value |
|---|---|
| Non-agentic tasks | +$0.22/min per 10x compute |
| Agentic tasks | +$0.22/min per 10x compute |

Numbers found on the page: 2/2.

### Numbers stated in the text

- p. 2 ✓ “To address this, we conducted a large-scale randomized controlled trial (RCT) involving over 500 professionals across three high-skill domains: manage-ment, data analysis, and consulting.” — Sample size and domains of the randomized controlled trial.
- p. 2 ✓ “First, we identify a robust ”calendar-time” scaling effect—which captures the aggregate of both factors—where each year of frontier model progress is associated with an 8% reduction in task completion time (p <0.05).” — Calendar-time effect on task completion time.
- p. 2 ✓ “Second, isolating the effect of scale, we find that a tenfold (10x) increase in model training compute is associated with a 6.3% reduction in time taken.” — Compute scale effect on task completion time.
- p. 3 ✓ “Access to any AI model increased base Earnings Per Minute (EPM) by 81.3% (p= 0.001) and raised expert-assessed quality by 0.34 standard deviations.” — AI effect on base Earnings Per Minute and output quality.
- p. 3 ✓ “The compounding effects of speed and quality resulted in an 146% increase in Total Earnings Per Minute (TEPM), inclusive of performance bonuses with almost equal contributions for this increase coming from greater speed (52.6%) and higher quality (47.4%).” — AI effect on Total Earnings Per Minute and its decomposition.
- p. 3 ✓ “While AI assistance delivered total earnings gains of $1.58 per minute on non-agentic, analytical tasks, the gain fell to just $0.34 per minute for ”agentic” tasks requiring multi-step interactions with external tools—a dis-parity significant at the 5% level (p= 0.043).” — Heterogeneity in TEPM gains between non-agentic and agentic tasks.
- p. 3 ✓ “We estimate that continued model scaling could boost U.S. productivity by approximately 20% over the next decade, assuming marginal costs of inference remain low.” — Estimated potential U.S. productivity boost over the next decade.
- p. 5 ✓ “For this experiment, over 500 participants were recruited, primarily through the online research platform Prolific, with a smaller subset of experienced professionals recruited directly.” — Participant recruitment sample size.
- p. 5 ✓ “Additionally, participants were required to pass a de-manding screening survey containing strict attention checks and competency verifications, which resulted in a screen-out rate of approximately 90% of initial applicants.” — Screen-out rate for initial applicants.
- p. 5 ✓ “Analysis of the sample indicates that over 79% of participants had at least three years of professional experience, with nearly 47% possessing five or more years of experience in their field.” — Participant demographics relating to professional experience.
- p. 6 ✗ “In self-reported assessments, participants rated their overall pro-fessional abilities at an average of 4.13 out of 5.” — Average self-rated professional abilities of participants.
- p. 6 ✓ “Furthermore, they reported a moderate familiarity with AI tools, rating their familiarity at 3.62 out of 5 and their ability to use such tools at 3.56 out of 5.” — Average self-rated AI familiarity and ability to use tools.
- p. 6 ✓ “On average, participants took approximately 26 minutes to complete each task and rated the difficulty of these tasks at 3.18 out of 5.” — Average task duration and self-rated difficulty.
- p. 6 ✓ “Participants in the treatment group reported high engagement with the tools, rating their usage of the bot at an average of 3.59 out of 5 and its helpfulness at 3.58 out of 5.” — Self-rated engagement and helpfulness of the AI bot.
- p. 7 ✓ “We find that AI usage drives a statistically significant increase in base Earn-ings Per Minute (EPM) of $0.56 (p= 0.001), representing a 81.3% increase relative to the control group baseline.” — Statistically significant AI effect on base Earnings Per Minute.
- p. 7 ✓ “Simultaneously, AI assistance raised output quality by 0.6 points (p <0.001), an increase of 18% or 0.34 stan-dard deviations.” — AI effect on output quality and standard deviations.
- p. 7 ✓ “When accounting for the performance bonuses awarded for high-scoring tasks (bonus payments doubled earnings and were awarded for grades of 5 or higher out of seven), this dual improvement in speed and quality compounded to raise Total Earnings Per Minute (TEPM) by $1.06 (p <0.001) - a 146% increase in overall economic value.” — Overall compounded AI effect on Total Earnings Per Minute.
- p. 7 ✓ “For tasks meeting the minimum quality threshold (a grade of at least 2 out of 7), the average earnings rose from $0.69 per minute for the control group to $1.24 per minute for the treatment group as depicted by Figure 1 below (p <0.001) with full regression results available in Table 1 in Appendix A (all results on Time Taken are also in Appendix A).” — Increase in average earnings per minute for valid tasks.
- p. 7 ✓ “In regression-adjusted terms (controlling for profession and task), the average grade increases from 3.32 without AI to 3.91 with AI, an improvement of 0.60 points on a seven-point scale (p <0.001), corresponding to roughly one-third of a standard deviation.” — Regression-adjusted improvement in average output grades.
- p. 9 ✓ “Using the same paid-task sample and controlling for profession and task, AI assistance raises TEPM from $0.73 per minute to $1.79 per minute, an increase of $1.06 (p <0.001), corresponding to an 146% increase in total earnings per unit of time.” — Increase in Total Earnings Per Minute from AI assistance.
- p. 9 ✓ “Roughly $0.56 per minute (52.6% of the total) comes from higher base earnings per minute (EPM), while the remaining $0.50 per minute (47.4%) is driven by improved quality that pushes more tasks above the bonus threshold.” — Decomposition of the total earnings per minute premium.
- p. 10 ✓ “For Earnings Per Minute, the effect of any AI usage is $0.83 per minute on non-agentic tasks (p <0.001) but only $0.18 per minute on agentic tasks (p= 0.48), with the difference between the two significant at the 5% level (p= 0.050).” — Heterogeneous AI effect on Earnings Per Minute across task types.
- p. 10 ✓ “For grades, AI raises quality by 0.82 points on a seven-point scale on non-agentic tasks (p <0.001), compared to 0.27 points on agentic tasks (p= 0.31); the difference is not statistically significant (p= 0.11).” — Heterogeneous AI effect on output grades across task types.
- p. 10 ✓ “Finally, Total Earnings Per Minute displays the sharpest heterogeneity: AI increases total earnings by $1.58 per minute on non-agentic tasks (p <0.001), but only $0.34 per minute on agentic tasks (p= 0.46), with the difference between these effects significant at the 5% level (p= 0.043).” — Heterogeneous AI effect on Total Earnings Per Minute across task types.
- p. 11 ✓ “Moving one year forward in model release date is associ-ated with roughly an 8% reduction in time taken to complete a task as shown in Figure 5 below (p≈0.04, full regression results and a breakdown of the scaling law by profession can be found in Table 9 and Figure A2 of Appendix A respectively)2.” — Estimated reduction in task time per year of calendar-time model progress.
- p. 12 ✓ “Our regression estimates indicate that each month of frontier model progress is associated with an increase in base earnings of $0.019 per minute (p <0.01).” — Estimated monthly increase in base earnings from model progress.
- p. 12 ✓ “Aggregated over a year, this implies that the algorithmic progress and increased model training compute raises the value of professional output by approximately $14 per hour annually.” — Annualized hourly productivity gain from model progress.
- p. 13 ✓ “EPM for Human-Only Participants scaling law is steepest here: our estimates indicate that for every month of frontier model progress, a worker’s total earnings capacity increases by$0.037 per minute (p <0.001), or an effective hourly wage increase of approximately $26.30 per year” — Estimated monthly increase in total earnings from model progress.
- p. 15 ✓ “For non-agentic tasks, the scaling curve is steep: the estimated coefficient implies that task completion time falls by approximately 10.7% per year of frontier model progress (p <0.05).” — Estimated reduction in completion time for non-agentic tasks per year.
- p. 15 ✓ “For agentic tasks, while the sign remains positive, the slope is considerably flatter (approximately 4.8% reduction per year) and statistically indistinguishable from zero in this sample.” — Estimated reduction in completion time for agentic tasks per year.
- p. 17 ✓ “The regression analysis reveals a log-linear relationship where a ten-fold increase in training compute corre-sponds to approximately a 6% reduction in task completion time (p <0.31).” — Estimated time reduction per ten-fold increase in model compute.
- p. 17 ✓ “The calendar time regression (Table 9 in Appendix A) yields a monthly log time reduction of 0.0069, which translates to a total annualized efficiency gain of roughly 8.3% (0.0069×12).” — Total annualized efficiency gain derived from calendar time regression.
- p. 17 ✓ “With training compute growing approximately 6.1× per year during the sample, and using the estimated coefficient of -0.0608 (Table 12 in Ap-pendix A), we calculate that raw scale contributes a 4.8% reduction in task time annually (log 10(6.2)×0.0608).” — Annualized contribution of raw compute scaling to time reduction.
- p. 18 ✓ “In percentage terms, this decomposition suggests that compute scaling drives approximately 56% of the total reduc-tion in time, while algorithmic advancements account for the remaining 44%.” — Decomposition of time reduction gains between compute scaling and algorithmic advancement.
- p. 18 ✓ “Comparing the average grade (on a 0–7 scale) for non-agentic tasks performed by participants in the control group against those with access to any AI model reveals a clear improvement: access to AI raises the average grade from 3.52 to 4.34 (p <0.01).” — Baseline effect of any AI on non-agentic task grades.
- p. 19 ✓ “The estimated slope suggests that a tenfold in-crease in compute corresponds to a 0.51-point increase in the average grade.” — Estimated point increase in grade per tenfold increase in compute.
- p. 22 ✓ “Pooling all thirteen models in our study, we find a baseline productivity premium—measured via Earnings Per Minute (EPM)—of 81.3% (p= 0.001) relative to the control group.” — Baseline average productivity premium for all thirteen models combined.
- p. 23 ✓ “Starting from our baseline premium of 81.3% (where AI-assisted workers are 1.81× as productive as unassisted workers), the 8% annual reduction in time implies that by year 5—the midpoint of the decade—tasks will require only 66% of the time they take with current AI models (0.92 5 ≈ 0.66).” — Compounded time reduction projection at year 5 of the decade.
- p. 23 ✓ “This yields an estimate of approximately 20.0% productivity growth over the next decade driven by LLMs.” — Aggregate estimated U.S. productivity growth over the next decade.
- p. 24 ✓ “By geometrically extrapolating the observed time-savings over the next decade, we estimate that AI-exposed tasks could see productivity improvements exceeding 175%, contributing approximately 20% to aggregate productivity growth.” — Estimated total productivity improvement for AI-exposed tasks and its aggregate contribution.
- p. 24 ✓ “Furthermore, our decomposition anal-ysis suggests that these gains are driven by dual engines of progress: roughly 58% of the efficiency improvements are attributable to the scaling of raw compute, while the remaining 42% stem from algorithmic innovations and software optimization.” — Decomposition of efficiency improvements driving economic gains.

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on EPM, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table 1, col (2) EPM, row Bot Dummy | Regression with controls |  |  |  |  |  |  | 437 | 0.558*** | 0.558 | regression_coefficient | $/min | 0.164 |  |  | *** |  |  | p. 29 ✓ “Bot Dummy \| 0.492*** \| 0.558***” | p. 7 ✓ “We find that AI usage drives a statistically significant increase in base Earn-ings Per Minute (EPM) of $0.56 (p= 0.001)” |
| est_1_2 | supporting | Table 1, col (1) EPM, row Bot Dummy | Regression without controls |  |  |  |  |  |  | 437 | 0.492*** | 0.492 | regression_coefficient | $/min | 0.171 |  |  | *** |  |  | p. 29 ✓ “Bot Dummy \| 0.492*** \| 0.558***” |  |
| est_1_3 | supporting | Figure 1 | Means |  | 0.69 |  |  | 1.24 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “- Without AI: 0.69  - With AI: 1.24” | p. 7 ✓ “average earnings rose from $0.69 per minute for the control group to $1.24 per minute for the treatment group as depicted by Figure 1” |
| est_1_4 | supporting | text | Percent change |  |  |  |  |  |  |  | 81.3% | 81.3 | percent_change | percent |  |  |  | p= 0.001 |  |  | p. 7 ✓ “representing a 81.3% increase relative to the control group baseline” |  |

*Why est_1_1 is the main estimate:* Column with controls; text cites a rounded version of this number.

### E2 — In T1, T1 versus C on Grade, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | Table 2, col (2) Grade, row Bot Dummy | Regression with controls |  |  |  |  |  |  | 479 | 0.595*** | 0.595 | regression_coefficient | points | 0.17 |  |  | *** |  |  | p. 30 ✓ “Bot Dummy \| 0.561*** \| 0.595***” | p. 7 ✓ “average grade increases from 3.32 without AI to 3.91 with AI, an improvement of 0.60 points on a seven-point scale (p <0.001)” |
| est_2_2 | supporting | Table 2, col (1) Grade, row Bot Dummy | Regression without controls |  |  |  |  |  |  | 479 | 0.561*** | 0.561 | regression_coefficient | points | 0.169 |  |  | *** |  |  | p. 30 ✓ “Bot Dummy \| 0.561*** \| 0.595***” |  |
| est_2_3 | supporting | Figure 2 | Means |  | 3.32 |  |  | 3.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “- Without AI: 3.32  - With AI: 3.91” |  |
| est_2_4 | supporting | text | Standardized difference |  |  |  |  |  |  |  | 0.34 | 0.34 | standardized_difference | SDs |  |  |  |  |  |  | p. 3 ✓ “raised expert-assessed quality by 0.34 standard deviations” |  |

*Why est_2_1 is the main estimate:* Column with controls; text cites a rounded version.

### E3 — In T1, T1 versus C on TEPM, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | Table 3, col (2) TEPM, row Bot Dummy | Regression with controls |  |  |  |  |  |  | 437 | 1.060*** | 1.06 | regression_coefficient | $/min | 0.3 |  |  | *** |  |  | p. 30 ✓ “Bot Dummy \| 0.955*** \| 1.060***” | p. 9 ✓ “raises TEPM from $0.73 per minute to $1.79 per minute, an increase of $1.06 (p <0.001)” |
| est_3_2 | supporting | Table 3, col (1) TEPM, row Bot Dummy | Regression without controls |  |  |  |  |  |  | 437 | 0.955*** | 0.955 | regression_coefficient | $/min | 0.307 |  |  | *** |  |  | p. 30 ✓ “Bot Dummy \| 0.955*** \| 1.060***” |  |
| est_3_3 | supporting | Figure 3 | Means |  | 0.73 |  |  | 1.79 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “- Without AI: 0.73  - With AI: 1.79” |  |
| est_3_4 | supporting | text | Percent change |  |  |  |  |  |  |  | 146% | 146 | percent_change | percent |  |  |  |  |  |  | p. 9 ✓ “146% increase in total earnings per unit of time” |  |

*Why est_3_1 is the main estimate:* Column with controls; matches text quote.

### E4 — In T1, T1 versus C on EPM, for Non-agentic vs Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic | Interaction regression with controls |  |  |  |  |  |  | 437 | -0.654** | -0.654 | interaction | $/min | 0.332 |  |  | ** |  |  | p. 31 ✓ “Bot Dummy×Agentic \| -0.654**” | p. 10 ✓ “with the difference between the two significant at the 5% level (p= 0.050)” |

*Why est_4_1 is the main estimate:* Only column reported for this interaction.

### E5 — In T1, T1 versus C on EPM, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | Table 4, col (1) EPM ($/min), row Bot Dummy | Simple effect from interaction model |  |  |  |  |  |  | 437 | 0.832*** | 0.832 | regression_coefficient | $/min | 0.215 |  |  | *** |  |  | p. 31 ✓ “Bot Dummy \| 0.832***” | p. 10 ✓ “effect of any AI usage is $0.83 per minute on non-agentic tasks (p <0.001)” |

*Why est_5_1 is the main estimate:* Main effect in the interaction model serves as the simple effect for the reference group (Non-agentic).

### E6 — In T1, T1 versus C on EPM, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | text | Linear combination from interaction model |  |  |  |  |  |  |  | $0.18 | 0.18 | regression_coefficient | $/min |  |  |  | p= 0.48 |  |  | p. 10 ✓ “but only $0.18 per minute on agentic tasks (p= 0.48)” |  |

*Why est_6_1 is the main estimate:* Only estimate reported for this simple effect.

### E7 — In T1, T1 versus C on Grade, for Non-agentic vs Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic | Interaction regression with controls |  |  |  |  |  |  | 479 | -0.553 | -0.553 | interaction | points | 0.344 |  |  |  |  |  | p. 31 ✓ “Bot Dummy×Agentic \| -0.553” | p. 10 ✓ “the difference is not statistically significant (p= 0.11)” |

*Why est_7_1 is the main estimate:* Only column reported for this interaction.

### E8 — In T1, T1 versus C on Grade, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1 | main | Table 5, col (1) Grade (0–7), row Bot Dummy | Simple effect from interaction model |  |  |  |  |  |  | 479 | 0.824*** | 0.824 | regression_coefficient | points | 0.222 |  |  | *** |  |  | p. 31 ✓ “Bot Dummy \| 0.824***” | p. 10 ✓ “AI raises quality by 0.82 points on a seven-point scale on non-agentic tasks (p <0.001)” |
| est_8_2 | supporting | Figure 11 | Means |  | 3.52 |  |  | 4.34 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “- Without AI: 3.52  - With AI: 4.34” | p. 18 ✓ “access to AI raises the average grade from 3.52 to 4.34 (p <0.01)” |

*Why est_8_1 is the main estimate:* Main effect in the interaction model serves as the simple effect for the reference group.

### E9 — In T1, T1 versus C on Grade, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | text | Linear combination from interaction model |  |  |  |  |  |  |  | 0.27 | 0.27 | regression_coefficient | points |  |  |  | p= 0.31 |  |  | p. 10 ✓ “compared to 0.27 points on agentic tasks (p= 0.31)” |  |

*Why est_9_1 is the main estimate:* Only estimate reported for this simple effect.

### E10 — In T1, T1 versus C on TEPM, for Non-agentic vs Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_1 | main | Table 6, col (1) TEPM ($/min), row Bot Dummy×Agentic | Interaction regression with controls |  |  |  |  |  |  | 437 | -1.232** | -1.232 | interaction | $/min | 0.606 |  |  | ** |  |  | p. 32 ✓ “Bot Dummy×Agentic \| -1.232**” | p. 10 ✓ “difference between these effects significant at the 5% level (p= 0.043)” |

*Why est_10_1 is the main estimate:* Only column reported for this interaction.

### E11 — In T1, T1 versus C on TEPM, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_1 | main | Table 6, col (1) TEPM ($/min), row Bot Dummy | Simple effect from interaction model |  |  |  |  |  |  | 437 | 1.576*** | 1.576 | regression_coefficient | $/min | 0.392 |  |  | *** |  |  | p. 32 ✓ “Bot Dummy \| 1.576***” | p. 10 ✓ “AI increases total earnings by $1.58 per minute on non-agentic tasks (p <0.001)” |
| est_11_2 | supporting | Figure 4, row Non-agentic | Difference in means |  |  |  |  |  |  |  | 1.58 | 1.58 | mean_difference | $/min |  |  |  |  |  |  | p. 10 ✓ “- Non-agentic: 1.58” |  |

*Why est_11_1 is the main estimate:* Main effect in the interaction model serves as the simple effect for the reference group.

### E12 — In T1, T1 versus C on TEPM, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_1 | main | Figure 4, row Agentic | Linear combination from interaction model |  |  |  |  |  |  |  | 0.34 | 0.34 | mean_difference | $/min |  |  |  | p= 0.46 |  |  | p. 10 ✓ “- Agentic: 0.34” | p. 10 ✓ “only $0.34 per minute on agentic tasks (p= 0.46)” |

*Why est_12_1 is the main estimate:* Visual presentation matches the text finding for this subgroup.

### E13 — In T1, T1 versus C on Time Taken, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | Table 7, col (2) Time (seconds), row Bot Dummy | Regression with controls |  |  |  |  |  |  | 437 | -143.47 | -143.47 | regression_coefficient | seconds | 116.19 |  |  |  |  |  | p. 33 ✓ “Bot Dummy \| -100.99 \| -143.47” |  |
| est_13_2 | supporting | Table 7, col (1) Time (seconds), row Bot Dummy | Regression without controls |  |  |  |  |  |  | 437 | -100.99 | -100.99 | regression_coefficient | seconds | 124.56 |  |  |  |  |  | p. 33 ✓ “Bot Dummy \| -100.99 \| -143.47” |  |
| est_13_3 | supporting | Figure A1 | Means |  | 1628 |  |  | 1485 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “- Without AI: 1,628  - With AI: 1,485” |  |

*Why est_13_1 is the main estimate:* Column with controls.

### E14 — In T1, T1 versus C on Time Taken, for Non-agentic vs Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | Table 8, col (1) Time (seconds), row Bot Dummy×Agentic | Interaction regression with controls |  |  |  |  |  |  | 437 | 66.83 | 66.83 | interaction | seconds | 235.77 |  |  |  |  |  | p. 33 ✓ “Bot Dummy×Agentic \| 66.83” |  |

*Why est_14_1 is the main estimate:* Only column reported for this interaction.

### E15 — In T1, T1 versus C on Time Taken, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | Table 9, col (2) Log Time, row Months since Nov 2022 | Regression with controls (Time trend) |  |  |  |  |  |  | 470 | -0.0069** | -0.0069 | regression_coefficient | log points | 0.0033 |  |  | ** |  |  | p. 34 ✓ “Months since Nov 2022 \| -0.0071** \| -0.0069**” | p. 17 ✓ “yields a monthly log time reduction of 0.0069” |
| est_15_2 | supporting | Table 9, col (1) Log Time, row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 473 | -0.0071** | -0.0071 | regression_coefficient | log points | 0.0034 |  |  | ** |  |  | p. 34 ✓ “Months since Nov 2022 \| -0.0071** \| -0.0069**” |  |
| est_15_3 | supporting | Figure 5 | Percent change (Time trend) |  |  |  |  |  |  |  | -8% | -8 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “8% reduction in time per year” | p. 11 ✓ “roughly an 8% reduction in time taken to complete a task as shown in Figure 5 below” |

*Why est_15_1 is the main estimate:* Column with full controls is explicitly cited in the text.

### E16 — In T1, T1 versus C on Time Taken, for Consultants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_1 | main | Figure A2, row Consultants | Percent change (Time trend) |  |  |  |  |  |  |  | 15% | -15 | percent_change | percent |  |  |  |  |  |  | p. 34 ✓ “- Consultants: ≈15% quicker/yr” |  |

*Why est_16_1 is the main estimate:* Only estimate reported for this subgroup.

### E17 — In T1, T1 versus C on Time Taken, for Data Analysts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | main | Figure A2, row Data Analysts | Percent change (Time trend) |  |  |  |  |  |  |  | 8% | -8 | percent_change | percent |  |  |  |  |  |  | p. 34 ✓ “- Data Analysts: ≈8% quicker/yr” |  |

*Why est_17_1 is the main estimate:* Only estimate reported for this subgroup.

### E18 — In T1, T1 versus C on Time Taken, for Managers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | Figure A2, row Managers | Percent change (Time trend) |  |  |  |  |  |  |  | 4% | -4 | percent_change | percent |  |  |  |  |  |  | p. 34 ✓ “- Managers: ≈4% quicker/yr” |  |

*Why est_18_1 is the main estimate:* Only estimate reported for this subgroup.

### E19 — In T1, T1 versus C on EPM, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_1 | main | Table 10, col (1) EPM ($/min), row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 477 | 0.0194*** | 0.0194 | regression_coefficient | $/min | 0.0061 |  |  | *** |  |  | p. 35 ✓ “Months since Nov 2022 \| 0.0194*** \| 0.0239***” | p. 12 ✓ “each month of frontier model progress is associated with an increase in base earnings of $0.019 per minute (p <0.01)” |
| est_19_2 | supporting | Table 10, col (2) EPM ($/min), row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 474 | 0.0239*** | 0.0239 | regression_coefficient | $/min | 0.0064 |  |  | *** |  |  | p. 35 ✓ “Months since Nov 2022 \| 0.0194*** \| 0.0239***” |  |
| est_19_3 | supporting | Figure 6 | Regression scaled annually |  |  |  |  |  |  |  | 13.97 | 13.97 | other | $/hour |  |  |  |  |  |  | p. 13 ✓ “13.97/hour increase in earnings per year” | p. 12 ✓ “raises the value of professional output by approximately $14 per hour annually” |

*Why est_19_1 is the main estimate:* Column explicitly quoted in the text as the primary effect size.

### E20 — In T1, T1 versus C on TEPM, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_1 | main | Table 11, col (1) TEPM ($/min), row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 477 | 0.0365*** | 0.0365 | regression_coefficient | $/min | 0.0103 |  |  | *** |  |  | p. 35 ✓ “Months since Nov 2022 \| 0.0365*** \| 0.0428***” | p. 13 ✓ “total earnings capacity increases by $0.037 per minute (p <0.001)” |
| est_20_2 | supporting | Table 11, col (2) TEPM ($/min), row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 474 | 0.0428*** | 0.0428 | regression_coefficient | $/min | 0.0104 |  |  | *** |  |  | p. 35 ✓ “Months since Nov 2022 \| 0.0365*** \| 0.0428***” |  |
| est_20_3 | supporting | Figure 7 | Regression scaled annually |  |  |  |  |  |  |  | 26.30 | 26.3 | other | $/hour |  |  |  |  |  |  | p. 14 ✗ “- Annotation: ≈$26.30/hour increase per year” | p. 13 ✓ “effective hourly wage increase of approximately $26.30 per year” |

*Why est_20_1 is the main estimate:* Column explicitly quoted in the text as the primary effect size.

### E21 — In T1, T1 versus C on Time Taken, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_1 | main | Table 16, col (2) Log Time, row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 264 | -0.0092** | -0.0092 | regression_coefficient | log points | 0.0045 |  |  | ** |  |  | p. 39 ✓ “Months since Nov 2022 \| -0.0095** \| -0.0092**” |  |
| est_21_2 | supporting | Table 16, col (1) Log Time, row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 266 | -0.0095** | -0.0095 | regression_coefficient | log points | 0.0041 |  |  | ** |  |  | p. 39 ✓ “Months since Nov 2022 \| -0.0095** \| -0.0092**” |  |
| est_21_3 | supporting | Figure 8, row Non-agentic tasks | Percent change (Time trend) |  |  |  |  |  |  |  | -10.7% | -10.7 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “- Non-agentic tasks: ≈10.7% reduction in time per year” | p. 15 ✓ “task completion time falls by approximately 10.7% per year of frontier model progress (p <0.05)” |

*Why est_21_1 is the main estimate:* Column with full controls.

### E22 — In T1, T1 versus C on Time Taken, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_1 | main | Table 17, col (2) Log Time, row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 210 | -0.0084 | -0.0084 | regression_coefficient | log points | 0.0061 |  |  |  |  |  | p. 39 ✓ “Months since Nov 2022 \| -0.0041 \| -0.0084” |  |
| est_22_2 | supporting | Table 17, col (1) Log Time, row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 211 | -0.0041 | -0.0041 | regression_coefficient | log points | 0.0053 |  |  |  |  |  | p. 39 ✓ “Months since Nov 2022 \| -0.0041 \| -0.0084” |  |
| est_22_3 | supporting | Figure 8, row Agentic tasks | Percent change (Time trend) |  |  |  |  |  |  |  | -4.8% | -4.8 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “- Agentic tasks: ≈4.8% reduction in time per year” | p. 15 ✓ “approximately 4.8% reduction per year” |

*Why est_22_1 is the main estimate:* Column with full controls.

### E23 — In T1, T1 versus C on EPM, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_1 | main | Table 20, col (2) EPM ($/min), row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 264 | 0.0323*** | 0.0323 | regression_coefficient | $/min | 0.0102 |  |  | *** |  |  | p. 42 ✓ “Months since Nov 2022 \| 0.0280*** \| 0.0323***” |  |
| est_23_2 | supporting | Table 20, col (1) EPM ($/min), row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 266 | 0.0280*** | 0.028 | regression_coefficient | $/min | 0.0092 |  |  | *** |  |  | p. 42 ✓ “Months since Nov 2022 \| 0.0280*** \| 0.0323***” |  |
| est_23_3 | supporting | Figure 9, row Non-agentic tasks | Regression scaled annually |  |  |  |  |  |  |  | 20.40 | 20.4 | other | $/hour |  |  |  |  |  |  | p. 16 ✓ “- Non-agentic tasks: ≈$20.40/hour increase per year” |  |

*Why est_23_1 is the main estimate:* Column with full controls.

### E24 — In T1, T1 versus C on EPM, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_1 | main | Table 21, col (2) EPM ($/min), row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 210 | 0.0108 | 0.0108 | regression_coefficient | $/min | 0.0071 |  |  |  |  |  | p. 42 ✓ “Months since Nov 2022 \| 0.0070 \| 0.0108” |  |
| est_24_2 | supporting | Table 21, col (1) EPM ($/min), row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 211 | 0.0070 | 0.007 | regression_coefficient | $/min | 0.0065 |  |  |  |  |  | p. 42 ✓ “Months since Nov 2022 \| 0.0070 \| 0.0108” |  |
| est_24_3 | supporting | Figure 9, row Agentic tasks | Regression scaled annually |  |  |  |  |  |  |  | 4.80 | 4.8 | other | $/hour |  |  |  |  |  |  | p. 16 ✓ “- Agentic tasks: ≈$4.80/hour increase per year” |  |

*Why est_24_1 is the main estimate:* Column with full controls.

### E25 — In T1, T1 versus C on TEPM, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_1 | main | Table 24, col (2) TEPM ($/min), row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 264 | 0.0595*** | 0.0595 | regression_coefficient | $/min | 0.0162 |  |  | *** |  |  | p. 45 ✓ “Months since Nov 2022 \| 0.0541*** \| 0.0595***” |  |
| est_25_2 | supporting | Table 24, col (1) TEPM ($/min), row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 266 | 0.0541*** | 0.0541 | regression_coefficient | $/min | 0.0155 |  |  | *** |  |  | p. 45 ✓ “Months since Nov 2022 \| 0.0541*** \| 0.0595***” |  |
| est_25_3 | supporting | Figure A7, row Non-agentic tasks | Regression scaled annually |  |  |  |  |  |  |  | 0.65 | 0.65 | other | $/min |  |  |  |  |  |  | p. 44 ✓ “- Non-agentic tasks: ≈$0.65/min increase per year” |  |

*Why est_25_1 is the main estimate:* Column with full controls.

### E26 — In T1, T1 versus C on TEPM, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_1 | main | Table 25, col (2) TEPM ($/min), row Months since Nov 2022 | Regression with full controls (Time trend) |  |  |  |  |  |  | 210 | 0.0177 | 0.0177 | regression_coefficient | $/min | 0.0119 |  |  |  |  |  | p. 45 ✓ “Months since Nov 2022 \| 0.0112 \| 0.0177” |  |
| est_26_2 | supporting | Table 25, col (1) TEPM ($/min), row Months since Nov 2022 | Regression without full controls (Time trend) |  |  |  |  |  |  | 211 | 0.0112 | 0.0112 | regression_coefficient | $/min | 0.0118 |  |  |  |  |  | p. 45 ✓ “Months since Nov 2022 \| 0.0112 \| 0.0177” |  |
| est_26_3 | supporting | Figure A7, row Agentic tasks | Regression scaled annually |  |  |  |  |  |  |  | 0.13 | 0.13 | other | $/min |  |  |  |  |  |  | p. 44 ✓ “- Agentic tasks: ≈$0.13/min increase per year” |  |

*Why est_26_1 is the main estimate:* Column with full controls.

### E27 — In T1, T1 versus C on Grade, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27_1 | main | Table 28, col (1) Non-agentic, row Months since Nov 2022 | Regression with controls (Time trend) |  |  |  |  |  |  | 266 | 0.0320*** | 0.032 | regression_coefficient | points | 0.009 |  |  | *** |  |  | p. 47 ✓ “Months since Nov 2022 \| 0.0320*** \| 0.0042” |  |

*Why est_27_1 is the main estimate:* Only column reported for this subgroup.

### E28 — In T1, T1 versus C on Grade, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28_1 | main | Table 28, col (2) Agentic, row Months since Nov 2022 | Regression with controls (Time trend) |  |  |  |  |  |  | 211 | 0.0042 | 0.0042 | regression_coefficient | points | 0.0109 |  |  |  |  |  | p. 47 ✓ “Months since Nov 2022 \| 0.0320*** \| 0.0042” |  |

*Why est_28_1 is the main estimate:* Only column reported for this subgroup.

### E29 — In T1, T2 versus C2 on Time Taken, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29_1 | main | Table 12, col (2) Log Time, row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 316 | -0.0608 | -0.0608 | regression_coefficient | log points | 0.0593 |  |  |  |  |  | p. 36 ✓ “Log training compute \| -0.0463 \| -0.0608” | p. 17 ✓ “using the estimated coefficient of -0.0608 (Table 12 in Ap-pendix A)” |
| est_29_2 | supporting | Table 12, col (1) Log Time, row Log training compute | Regression without controls (Log compute) |  |  |  |  |  |  | 316 | -0.0463 | -0.0463 | regression_coefficient | log points | 0.0635 |  |  |  |  |  | p. 36 ✓ “Log training compute \| -0.0463 \| -0.0608” |  |
| est_29_3 | supporting | Figure 8 | Percent change (Log compute) |  |  |  |  |  |  |  | -5.9% | -5.9 | percent_change | percent |  |  |  |  |  |  | p. 17 ✓ “5.9% reduction in time per 10x compute (p = 0.305” | p. 17 ✓ “a ten-fold increase in training compute corre-sponds to approximately a 6% reduction in task completion time (p <0.31)” |

*Why est_29_1 is the main estimate:* Column with controls is explicitly cited in the text.

### E30 — In T1, T2 versus C2 on Time Taken, for Consultants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30_1 | main | Table 13, col (1) Consultants, row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 85 | 0.0564 | 0.0564 | regression_coefficient | log points | 0.1301 |  |  |  |  |  | p. 36 ✓ “Log training compute \| 0.0564 \| -0.0959 \| -0.0963” |  |

*Why est_30_1 is the main estimate:* Only column reported for this subgroup.

### E31 — In T1, T2 versus C2 on Time Taken, for Data Analysts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31_1 | main | Table 13, col (2) Data Analysts, row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 131 | -0.0959 | -0.0959 | regression_coefficient | log points | 0.0909 |  |  |  |  |  | p. 36 ✓ “Log training compute \| 0.0564 \| -0.0959 \| -0.0963” |  |

*Why est_31_1 is the main estimate:* Only column reported for this subgroup.

### E32 — In T1, T2 versus C2 on Time Taken, for Managers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32_1 | main | Table 13, col (3) Managers, row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 100 | -0.0963 | -0.0963 | regression_coefficient | log points | 0.0964 |  |  |  |  |  | p. 36 ✓ “Log training compute \| 0.0564 \| -0.0959 \| -0.0963” |  |

*Why est_32_1 is the main estimate:* Only column reported for this subgroup.

### E33 — In T1, T2 versus C2 on EPM, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33_1 | main | Table 14, col (2) EPM ($/min), row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 316 | 0.1213 | 0.1213 | regression_coefficient | $/min | 0.1181 |  |  |  |  |  | p. 37 ✓ “Log training compute \| 0.1152 \| 0.1213” |  |
| est_33_2 | supporting | Table 14, col (1) EPM ($/min), row Log training compute | Regression without controls (Log compute) |  |  |  |  |  |  | 316 | 0.1152 | 0.1152 | regression_coefficient | $/min | 0.1238 |  |  |  |  |  | p. 37 ✓ “Log training compute \| 0.1152 \| 0.1213” |  |
| est_33_3 | supporting | Figure A3 | Regression scaled per 10x compute |  |  |  |  |  |  |  | 7.20 | 7.2 | other | $/hour |  |  |  |  |  |  | p. 37 ✓ “7.20/hour per 10x compute” |  |

*Why est_33_1 is the main estimate:* Column with controls.

### E34 — In T1, T2 versus C2 on TEPM, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34_1 | main | Table 15, col (2) TEPM ($/min), row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 316 | 0.2211 | 0.2211 | regression_coefficient | $/min | 0.2127 |  |  |  |  |  | p. 38 ✓ “Log training compute \| 0.2288 \| 0.2211” |  |
| est_34_2 | supporting | Table 15, col (1) TEPM ($/min), row Log training compute | Regression without controls (Log compute) |  |  |  |  |  |  | 316 | 0.2288 | 0.2288 | regression_coefficient | $/min | 0.2168 |  |  |  |  |  | p. 38 ✓ “Log training compute \| 0.2288 \| 0.2211” |  |
| est_34_3 | supporting | Figure A4 | Regression scaled per 10x compute |  |  |  |  |  |  |  | 13.20 | 13.2 | other | $/hour |  |  |  |  |  |  | p. 38 ✓ “13.20/hour per 10x compute” |  |

*Why est_34_1 is the main estimate:* Column with controls.

### E35 — In T1, T2 versus C2 on Time Taken, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35_1 | main | Table 18, col (2) Log Time, row Log training compute | Regression with full controls (Log compute) |  |  |  |  |  |  | 165 | -0.0097 | -0.0097 | regression_coefficient | log points | 0.0933 |  |  |  |  |  | p. 40 ✓ “Log training compute \| -0.0553 \| -0.0097” |  |
| est_35_2 | supporting | Table 18, col (1) Log Time, row Log training compute | Regression without full controls (Log compute) |  |  |  |  |  |  | 167 | -0.0553 | -0.0553 | regression_coefficient | log points | 0.0804 |  |  |  |  |  | p. 40 ✓ “Log training compute \| -0.0553 \| -0.0097” |  |
| est_35_3 | supporting | Figure A5, row Non-agentic tasks | Percent change (Log compute) |  |  |  |  |  |  |  | -5.4% | -5.4 | percent_change | percent |  |  |  |  |  |  | p. 40 ✓ “- Non-agentic tasks: ≈5.4% reduction in time per 10x compute” |  |

*Why est_35_1 is the main estimate:* Column with full controls.

### E36 — In T1, T2 versus C2 on Time Taken, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36_1 | main | Table 19, col (2) Log Time, row Log training compute | Regression with full controls (Log compute) |  |  |  |  |  |  | 148 | -0.0726 | -0.0726 | regression_coefficient | log points | 0.0931 |  |  |  |  |  | p. 41 ✓ “Log training compute \| -0.0674 \| -0.0726” |  |
| est_36_2 | supporting | Table 19, col (1) Log Time, row Log training compute | Regression without full controls (Log compute) |  |  |  |  |  |  | 149 | -0.0674 | -0.0674 | regression_coefficient | log points | 0.088 |  |  |  |  |  | p. 41 ✓ “Log training compute \| -0.0674 \| -0.0726” |  |
| est_36_3 | supporting | Figure A5, row Agentic tasks | Percent change (Log compute) |  |  |  |  |  |  |  | -6.5% | -6.5 | percent_change | percent |  |  |  |  |  |  | p. 17 ✓ “6 ≈5.9% reduction in time per 10x compute” |  |

*Why est_36_1 is the main estimate:* Column with full controls.

### E37 — In T1, T2 versus C2 on EPM, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37_1 | main | Table 22, col (2) EPM ($/min), row Log training compute | Regression with full controls (Log compute) |  |  |  |  |  |  | 165 | -0.0082 | -0.0082 | regression_coefficient | $/min | 0.2048 |  |  |  |  |  | p. 43 ✓ “Log training compute \| 0.1122 \| -0.0082” |  |
| est_37_2 | supporting | Table 22, col (1) EPM ($/min), row Log training compute | Regression without full controls (Log compute) |  |  |  |  |  |  | 167 | 0.1122 | 0.1122 | regression_coefficient | $/min | 0.1894 |  |  |  |  |  | p. 43 ✓ “Log training compute \| 0.1122 \| -0.0082” |  |
| est_37_3 | supporting | Figure A6, row Non-agentic tasks | Regression scaled per 10x compute |  |  |  |  |  |  |  | 0.11 | 0.11 | other | $/min |  |  |  |  |  |  | p. 41 ✓ “- Non-agentic tasks: ≈$0.11/min increase per 10x compute” |  |

*Why est_37_1 is the main estimate:* Column with full controls.

### E38 — In T1, T2 versus C2 on EPM, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38_1 | main | Table 23, col (2) EPM ($/min), row Log training compute | Regression with full controls (Log compute) |  |  |  |  |  |  | 148 | 0.1353 | 0.1353 | regression_coefficient | $/min | 0.1144 |  |  |  |  |  | p. 43 ✓ “Log training compute \| 0.1320 \| 0.1353” |  |
| est_38_2 | supporting | Table 23, col (1) EPM ($/min), row Log training compute | Regression without full controls (Log compute) |  |  |  |  |  |  | 149 | 0.1320 | 0.132 | regression_coefficient | $/min | 0.1282 |  |  |  |  |  | p. 43 ✓ “Log training compute \| 0.1320 \| 0.1353” |  |
| est_38_3 | supporting | Figure A6, row Agentic tasks | Regression scaled per 10x compute |  |  |  |  |  |  |  | 0.13 | 0.13 | other | $/min |  |  |  |  |  |  | p. 41 ✓ “0.13/min increase per 10x compute” |  |

*Why est_38_1 is the main estimate:* Column with full controls.

### E39 — In T1, T2 versus C2 on TEPM, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39_1 | main | Table 26, col (2) TEPM ($/min), row Log training compute | Regression with full controls (Log compute) |  |  |  |  |  |  | 165 | 0.0707 | 0.0707 | regression_coefficient | $/min | 0.3371 |  |  |  |  |  | p. 46 ✓ “Log training compute \| 0.2205 \| 0.0707” |  |
| est_39_2 | supporting | Table 26, col (1) TEPM ($/min), row Log training compute | Regression without full controls (Log compute) |  |  |  |  |  |  | 167 | 0.2205 | 0.2205 | regression_coefficient | $/min | 0.3322 |  |  |  |  |  | p. 46 ✓ “Log training compute \| 0.2205 \| 0.0707” |  |
| est_39_3 | supporting | Figure A8, row Non-agentic tasks | Regression scaled per 10x compute |  |  |  |  |  |  |  | 0.22 | 0.22 | other | $/min |  |  |  |  |  |  | p. 44 ✓ “- Non-agentic tasks: +$0.22/min per 10x compute” |  |

*Why est_39_1 is the main estimate:* Column with full controls.

### E40 — In T1, T2 versus C2 on TEPM, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40_1 | main | Table 27, col (2) TEPM ($/min), row Log training compute | Regression with full controls (Log compute) |  |  |  |  |  |  | 148 | 0.1772 | 0.1772 | regression_coefficient | $/min | 0.1947 |  |  |  |  |  | p. 46 ✓ “Log training compute \| 0.2217 \| 0.1772” |  |
| est_40_2 | supporting | Table 27, col (1) TEPM ($/min), row Log training compute | Regression without full controls (Log compute) |  |  |  |  |  |  | 149 | 0.2217 | 0.2217 | regression_coefficient | $/min | 0.2485 |  |  |  |  |  | p. 46 ✓ “Log training compute \| 0.2217 \| 0.1772” |  |
| est_40_3 | supporting | Figure A8, row Agentic tasks | Regression scaled per 10x compute |  |  |  |  |  |  |  | 0.22 | 0.22 | other | $/min |  |  |  |  |  |  | p. 44 ✓ “- Agentic tasks: +$0.22/min per 10x compute” |  |

*Why est_40_1 is the main estimate:* Column with full controls.

### E41 — In T1, T2 versus C2 on Grade, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41_1 | main | Table 29, col (1) Non-agentic, row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 167 | -0.0302 | -0.0302 | regression_coefficient | points | 0.1549 |  |  |  |  |  | p. 47 ✓ “Log training compute \| -0.0302 \| -0.0151” |  |
| est_41_2 | supporting | Figure 13 | Regression scaled per 10x compute |  |  |  |  |  |  |  | -0.03 | -0.03 | other | points |  |  |  |  |  |  | p. 21 ✓ “0.03 grade points per 10x compute” |  |

*Why est_41_1 is the main estimate:* Only column reported for this subgroup.

### E42 — In T1, T2 versus C2 on Grade, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42_1 | main | Table 29, col (2) Agentic, row Log training compute | Regression with controls (Log compute) |  |  |  |  |  |  | 149 | -0.0151 | -0.0151 | regression_coefficient | points | 0.1907 |  |  |  |  |  | p. 47 ✓ “Log training compute \| -0.0302 \| -0.0151” |  |

*Why est_42_1 is the main estimate:* Only column reported for this subgroup.

### E43 — In T1, T3 versus C3 on Grade, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43_1 | main | Table 30, col (1) Grade (0–7), row Log training compute | Regression (Log compute) for AI models |  |  |  |  |  |  | 109 | 0.513*** | 0.513 | regression_coefficient | points |  |  |  | *** | 3.27 |  | p. 48 ✓ “Log training compute \| 0.513***” | p. 19 ✓ “The estimated slope suggests that a tenfold in-crease in compute corresponds to a 0.51-point increase in the average grade.” |
| est_43_2 | supporting | Figure 12 | Regression scaled per 10x compute |  |  |  |  |  |  |  | 0.51 | 0.51 | other | points |  |  |  |  |  |  | p. 20 ✓ “0.51 point increase in grade per 10x compute” |  |

*Why est_43_1 is the main estimate:* Only column reported.

### Effect estimates in the exhibits that belong to no estimand

- A/B Test Data Summary, Entire table: Task stimulus material (Data analysis scenario)
- Dataset:, Entire table: Task stimulus material (Sales dataset)
- Vendor Options & Key Considerations, Entire table: Task stimulus material (Vendor selection scenario)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 25 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 25 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 500 (p. 2 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper mentions recruiting 'over 500 participants' and analyzes performance at the individual level." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Professional workflow tasks" |
| task_label | "other" [proposed: mixed professional tasks] (p. 2 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The tasks combine several scenarios across three high-skill domains." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "control group" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Completed the task without AI assistance." (p. 2 ✓) |
| arm_notes | "Control participants were not given access to AI assistance." |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Any AI" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "treatment group" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Equipped with one of thirteen different LLMs." (p. 2 ✓) |
| arm_notes | "Treated participants had access to one of 13 models." |
| ai_model | "thirteen different LLMs" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Lower compute AI models" |
| is_baseline | true |
| control_type | "other_ai" (p. 11 ✓) |
| sample_population | "treatment group" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Assigned to an AI model with lower log training compute." (p. 11 ✓) |
| arm_notes | "Represents the subset of participants assigned to less capable AI models." |
| ai_model | "thirteen different LLMs" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Higher compute AI models" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "treatment group" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Assigned to an AI model with higher log training compute." (p. 11 ✓) |
| arm_notes | "Represents the subset of participants assigned to more capable, frontier AI models." |
| ai_model | "thirteen different LLMs" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Lower compute AI models (AI alone)" |
| is_baseline | true |
| control_type | "ai_alone" (p. 18 ✓) |
| sample_population | "AI models" (p. 3 ✓) |
| sample_population_type | "other" [proposed: AI models] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "AI model's autonomous output with no human, for lower compute models." (p. 18 ✓) |
| arm_notes | "AI models performing the tasks entirely on their own." |
| ai_model | "thirteen different LLMs" (p. 2 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Higher compute AI models (AI alone)" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "AI models" (p. 3 ✓) |
| sample_population_type | "other" [proposed: AI models] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "AI model's autonomous output with no human, for higher compute models." (p. 18 ✓) |
| arm_notes | "AI models performing the tasks entirely on their own, scaled to higher compute." |
| ai_model | "thirteen different LLMs" (p. 2 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 6 arm(s), 128 result row(s) (34 reference-arm rows, 77 marked main). Quotes found: 296/310.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Earnings Per Minute (EPM) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) EPM, row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute (EPM) | Full sample |  | main | ✓ |  |  |  | 0.558*** | 0.164 | *** | Table 1, col (2) EPM, row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute (EPM) | Full sample |  | supporting |  |  |  |  | 0.492*** | 0.171 | *** | Table 1, col (1) EPM, row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute (EPM) | Full sample |  | supporting |  |  | 1.24 |  |  |  |  | Figure 1 |
| T1 | T1 | C | Earnings Per Minute (EPM) | Full sample |  | supporting |  |  |  |  | 81.3% |  | p= 0.001 | text |
| T1 | C |  | Output Quality (Grade) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) Grade, row Bot Dummy |
| T1 | T1 | C | Output Quality (Grade) | Full sample |  | main | ✓ |  |  |  | 0.595*** | 0.17 | *** | Table 2, col (2) Grade, row Bot Dummy |
| T1 | T1 | C | Output Quality (Grade) | Full sample |  | supporting |  |  |  |  | 0.561*** | 0.169 | *** | Table 2, col (1) Grade, row Bot Dummy |
| T1 | T1 | C | Output Quality (Grade) | Full sample |  | supporting |  |  | 3.91 |  |  |  |  | Figure 2 |
| T1 | T1 | C | Output Quality (Grade) | Full sample |  | supporting |  |  |  |  | 0.34 |  |  | text |
| T1 | C |  | Total Earnings Per Minute (TEPM) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (2) TEPM, row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Full sample |  | main | ✓ |  |  |  | 1.060*** | 0.3 | *** | Table 3, col (2) TEPM, row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Full sample |  | supporting |  |  |  |  | 0.955*** | 0.307 | *** | Table 3, col (1) TEPM, row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Full sample |  | supporting |  |  | 1.79 |  |  |  |  | Figure 3 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Full sample |  | supporting |  |  |  |  | 146% |  |  | text |
| T1 | C |  | Earnings Per Minute (EPM) | Non-agentic vs Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic |
| T1 | T1 | C | Earnings Per Minute (EPM) | Non-agentic vs Agentic tasks |  | main | ✓ |  |  |  | -0.654** | 0.332 | ** | Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic |
| T1 | C |  | Earnings Per Minute (EPM) | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) EPM ($/min), row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute (EPM) | Non-agentic tasks |  | main | ✓ |  |  |  | 0.832*** | 0.215 | *** | Table 4, col (1) EPM ($/min), row Bot Dummy |
| T1 | C |  | Earnings Per Minute (EPM) | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Earnings Per Minute (EPM) | Agentic tasks |  | main | ✓ |  |  |  | $0.18 |  | p= 0.48 | text |
| T1 | C |  | Output Quality (Grade) | Non-agentic vs Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic |
| T1 | T1 | C | Output Quality (Grade) | Non-agentic vs Agentic tasks |  | main | ✓ |  |  |  | -0.553 | 0.344 |  | Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic |
| T1 | C |  | Output Quality (Grade) | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Grade (0–7), row Bot Dummy |
| T1 | T1 | C | Output Quality (Grade) | Non-agentic tasks |  | main | ✓ |  |  |  | 0.824*** | 0.222 | *** | Table 5, col (1) Grade (0–7), row Bot Dummy |
| T1 | T1 | C | Output Quality (Grade) | Non-agentic tasks |  | supporting |  |  | 4.34 |  |  |  |  | Figure 11 |
| T1 | C |  | Output Quality (Grade) | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Output Quality (Grade) | Agentic tasks |  | main | ✓ |  |  |  | 0.27 |  | p= 0.31 | text |
| T1 | C |  | Total Earnings Per Minute (TEPM) | Non-agentic vs Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) TEPM ($/min), row Bot Dummy×Agentic |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Non-agentic vs Agentic tasks |  | main | ✓ |  |  |  | -1.232** | 0.606 | ** | Table 6, col (1) TEPM ($/min), row Bot Dummy×Agentic |
| T1 | C |  | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) TEPM ($/min), row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | main | ✓ |  |  |  | 1.576*** | 0.392 | *** | Table 6, col (1) TEPM ($/min), row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | supporting |  |  |  |  | 1.58 |  |  | Figure 4, row Non-agentic |
| T1 | C |  | Total Earnings Per Minute (TEPM) | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Figure 4, row Agentic |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Agentic tasks |  | main | ✓ |  |  |  | 0.34 |  | p= 0.46 | Figure 4, row Agentic |
| T1 | C |  | Time Taken | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Time (seconds), row Bot Dummy |
| T1 | T1 | C | Time Taken | Full sample |  | main | ✓ |  |  |  | -143.47 | 116.19 |  | Table 7, col (2) Time (seconds), row Bot Dummy |
| T1 | T1 | C | Time Taken | Full sample |  | supporting |  |  |  |  | -100.99 | 124.56 |  | Table 7, col (1) Time (seconds), row Bot Dummy |
| T1 | T1 | C | Time Taken | Full sample |  | supporting |  |  | 1485 |  |  |  |  | Figure A1 |
| T1 | C |  | Time Taken | Non-agentic vs Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Time (seconds), row Bot Dummy×Agentic |
| T1 | T1 | C | Time Taken | Non-agentic vs Agentic tasks |  | main | ✓ |  |  |  | 66.83 | 235.77 |  | Table 8, col (1) Time (seconds), row Bot Dummy×Agentic |
| T1 | T1 | C | Time Taken | Full sample |  | main | ✓ |  |  |  | -0.0069** | 0.0033 | ** | Table 9, col (2) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Full sample |  | supporting |  |  |  |  | -0.0071** | 0.0034 | ** | Table 9, col (1) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Full sample |  | supporting |  |  |  |  | -8% |  |  | Figure 5 |
| T1 | C |  | Time Taken | Consultants |  | reference | ✓ |  |  |  |  |  |  | Figure A2, row Consultants |
| T1 | T1 | C | Time Taken | Consultants |  | main | ✓ |  |  |  | 15% |  |  | Figure A2, row Consultants |
| T1 | C |  | Time Taken | Data Analysts |  | reference | ✓ |  |  |  |  |  |  | Figure A2, row Data Analysts |
| T1 | T1 | C | Time Taken | Data Analysts |  | main | ✓ |  |  |  | 8% |  |  | Figure A2, row Data Analysts |
| T1 | C |  | Time Taken | Managers |  | reference | ✓ |  |  |  |  |  |  | Figure A2, row Managers |
| T1 | T1 | C | Time Taken | Managers |  | main | ✓ |  |  |  | 4% |  |  | Figure A2, row Managers |
| T1 | T1 | C | Earnings Per Minute (EPM) | Full sample |  | main | ✓ |  |  |  | 0.0194*** | 0.0061 | *** | Table 10, col (1) EPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Earnings Per Minute (EPM) | Full sample |  | supporting |  |  |  |  | 0.0239*** | 0.0064 | *** | Table 10, col (2) EPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Earnings Per Minute (EPM) | Full sample |  | supporting |  |  |  |  | 13.97 |  |  | Figure 6 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Full sample |  | main | ✓ |  |  |  | 0.0365*** | 0.0103 | *** | Table 11, col (1) TEPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Full sample |  | supporting |  |  |  |  | 0.0428*** | 0.0104 | *** | Table 11, col (2) TEPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Full sample |  | supporting |  |  |  |  | 26.30 |  |  | Figure 7 |
| T1 | C |  | Time Taken | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 16, col (2) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0092** | 0.0045 | ** | Table 16, col (2) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Non-agentic tasks |  | supporting |  |  |  |  | -0.0095** | 0.0041 | ** | Table 16, col (1) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Non-agentic tasks |  | supporting |  |  |  |  | -10.7% |  |  | Figure 8, row Non-agentic tasks |
| T1 | C |  | Time Taken | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 17, col (2) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Agentic tasks |  | main | ✓ |  |  |  | -0.0084 | 0.0061 |  | Table 17, col (2) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Agentic tasks |  | supporting |  |  |  |  | -0.0041 | 0.0053 |  | Table 17, col (1) Log Time, row Months since Nov 2022 |
| T1 | T1 | C | Time Taken | Agentic tasks |  | supporting |  |  |  |  | -4.8% |  |  | Figure 8, row Agentic tasks |
| T1 | T1 | C | Earnings Per Minute (EPM) | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0323*** | 0.0102 | *** | Table 20, col (2) EPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Earnings Per Minute (EPM) | Non-agentic tasks |  | supporting |  |  |  |  | 0.0280*** | 0.0092 | *** | Table 20, col (1) EPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Earnings Per Minute (EPM) | Non-agentic tasks |  | supporting |  |  |  |  | 20.40 |  |  | Figure 9, row Non-agentic tasks |
| T1 | T1 | C | Earnings Per Minute (EPM) | Agentic tasks |  | main | ✓ |  |  |  | 0.0108 | 0.0071 |  | Table 21, col (2) EPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Earnings Per Minute (EPM) | Agentic tasks |  | supporting |  |  |  |  | 0.0070 | 0.0065 |  | Table 21, col (1) EPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Earnings Per Minute (EPM) | Agentic tasks |  | supporting |  |  |  |  | 4.80 |  |  | Figure 9, row Agentic tasks |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0595*** | 0.0162 | *** | Table 24, col (2) TEPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | supporting |  |  |  |  | 0.0541*** | 0.0155 | *** | Table 24, col (1) TEPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | supporting |  |  |  |  | 0.65 |  |  | Figure A7, row Non-agentic tasks |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Agentic tasks |  | main | ✓ |  |  |  | 0.0177 | 0.0119 |  | Table 25, col (2) TEPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Agentic tasks |  | supporting |  |  |  |  | 0.0112 | 0.0118 |  | Table 25, col (1) TEPM ($/min), row Months since Nov 2022 |
| T1 | T1 | C | Total Earnings Per Minute (TEPM) | Agentic tasks |  | supporting |  |  |  |  | 0.13 |  |  | Figure A7, row Agentic tasks |
| T1 | T1 | C | Output Quality (Grade) | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0320*** | 0.009 | *** | Table 28, col (1) Non-agentic, row Months since Nov 2022 |
| T1 | T1 | C | Output Quality (Grade) | Agentic tasks |  | main | ✓ |  |  |  | 0.0042 | 0.0109 |  | Table 28, col (2) Agentic, row Months since Nov 2022 |
| T1 | C2 |  | Time Taken | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Full sample |  | main | ✓ |  |  |  | -0.0608 | 0.0593 |  | Table 12, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Full sample |  | supporting |  |  |  |  | -0.0463 | 0.0635 |  | Table 12, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Full sample |  | supporting |  |  |  |  | -5.9% |  |  | Figure 8 |
| T1 | C2 |  | Time Taken | Consultants |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (1) Consultants, row Log training compute |
| T1 | T2 | C2 | Time Taken | Consultants |  | main | ✓ |  |  |  | 0.0564 | 0.1301 |  | Table 13, col (1) Consultants, row Log training compute |
| T1 | C2 |  | Time Taken | Data Analysts |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (2) Data Analysts, row Log training compute |
| T1 | T2 | C2 | Time Taken | Data Analysts |  | main | ✓ |  |  |  | -0.0959 | 0.0909 |  | Table 13, col (2) Data Analysts, row Log training compute |
| T1 | C2 |  | Time Taken | Managers |  | reference | ✓ |  |  |  |  |  |  | Table 13, col (3) Managers, row Log training compute |
| T1 | T2 | C2 | Time Taken | Managers |  | main | ✓ |  |  |  | -0.0963 | 0.0964 |  | Table 13, col (3) Managers, row Log training compute |
| T1 | C2 |  | Earnings Per Minute (EPM) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 14, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Full sample |  | main | ✓ |  |  |  | 0.1213 | 0.1181 |  | Table 14, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Full sample |  | supporting |  |  |  |  | 0.1152 | 0.1238 |  | Table 14, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Full sample |  | supporting |  |  |  |  | 7.20 |  |  | Figure A3 |
| T1 | C2 |  | Total Earnings Per Minute (TEPM) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 15, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Full sample |  | main | ✓ |  |  |  | 0.2211 | 0.2127 |  | Table 15, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Full sample |  | supporting |  |  |  |  | 0.2288 | 0.2168 |  | Table 15, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Full sample |  | supporting |  |  |  |  | 13.20 |  |  | Figure A4 |
| T1 | C2 |  | Time Taken | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 18, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0097 | 0.0933 |  | Table 18, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Non-agentic tasks |  | supporting |  |  |  |  | -0.0553 | 0.0804 |  | Table 18, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Non-agentic tasks |  | supporting |  |  |  |  | -5.4% |  |  | Figure A5, row Non-agentic tasks |
| T1 | C2 |  | Time Taken | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 19, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Agentic tasks |  | main | ✓ |  |  |  | -0.0726 | 0.0931 |  | Table 19, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Agentic tasks |  | supporting |  |  |  |  | -0.0674 | 0.088 |  | Table 19, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Agentic tasks |  | supporting |  |  |  |  | -6.5% |  |  | Figure A5, row Agentic tasks |
| T1 | C2 |  | Earnings Per Minute (EPM) | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 22, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0082 | 0.2048 |  | Table 22, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Non-agentic tasks |  | supporting |  |  |  |  | 0.1122 | 0.1894 |  | Table 22, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Non-agentic tasks |  | supporting |  |  |  |  | 0.11 |  |  | Figure A6, row Non-agentic tasks |
| T1 | C2 |  | Earnings Per Minute (EPM) | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 23, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Agentic tasks |  | main | ✓ |  |  |  | 0.1353 | 0.1144 |  | Table 23, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Agentic tasks |  | supporting |  |  |  |  | 0.1320 | 0.1282 |  | Table 23, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute (EPM) | Agentic tasks |  | supporting |  |  |  |  | 0.13 |  |  | Figure A6, row Agentic tasks |
| T1 | C2 |  | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 26, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0707 | 0.3371 |  | Table 26, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | supporting |  |  |  |  | 0.2205 | 0.3322 |  | Table 26, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Non-agentic tasks |  | supporting |  |  |  |  | 0.22 |  |  | Figure A8, row Non-agentic tasks |
| T1 | C2 |  | Total Earnings Per Minute (TEPM) | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 27, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Agentic tasks |  | main | ✓ |  |  |  | 0.1772 | 0.1947 |  | Table 27, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Agentic tasks |  | supporting |  |  |  |  | 0.2217 | 0.2485 |  | Table 27, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute (TEPM) | Agentic tasks |  | supporting |  |  |  |  | 0.22 |  |  | Figure A8, row Agentic tasks |
| T1 | C2 |  | Output Quality (Grade) | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (1) Non-agentic, row Log training compute |
| T1 | T2 | C2 | Output Quality (Grade) | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0302 | 0.1549 |  | Table 29, col (1) Non-agentic, row Log training compute |
| T1 | T2 | C2 | Output Quality (Grade) | Non-agentic tasks |  | supporting |  |  |  |  | -0.03 |  |  | Figure 13 |
| T1 | C2 |  | Output Quality (Grade) | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 29, col (2) Agentic, row Log training compute |
| T1 | T2 | C2 | Output Quality (Grade) | Agentic tasks |  | main | ✓ |  |  |  | -0.0151 | 0.1907 |  | Table 29, col (2) Agentic, row Log training compute |
| T1 | C3 |  | Output Quality (Grade) | Non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 30, col (1) Grade (0–7), row Log training compute |
| T1 | T3 | C3 | Output Quality (Grade) | Non-agentic tasks |  | main | ✓ |  |  |  | 0.513*** |  | *** | Table 30, col (1) Grade (0–7), row Log training compute |
| T1 | T3 | C3 | Output Quality (Grade) | Non-agentic tasks |  | supporting |  |  |  |  | 0.51 |  |  | Figure 12 |

### Checks: 24 failing, 179 warnings

- **fail** `tasks[0].results[43].stats` quote_not_found: quote not found in the PDF text (p. 12): "Figure 5: Annotation: ≈8% reduction in time per year | roughly an 8% reduction in time taken to complete a task as shown"
- **fail** `tasks[0].results[43].effect` quote_not_found: quote not found in the PDF text (p. 12): "Figure 5: Annotation: ≈8% reduction in time per year | roughly an 8% reduction in time taken to complete a task as shown"
- **fail** `tasks[0].results[52].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: Annotation: ≈$13.97/hour increase in earnings per year | raises the value of professional output by approximat"
- **fail** `tasks[0].results[52].effect` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: Annotation: ≈$13.97/hour increase in earnings per year | raises the value of professional output by approximat"
- **fail** `tasks[0].results[55].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: Annotation: ≈$26.30/hour increase per year | effective hourly wage increase of approximately $26.30 per year"
- **fail** `tasks[0].results[55].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: Annotation: ≈$26.30/hour increase per year | effective hourly wage increase of approximately $26.30 per year"
- **fail** `tasks[0].results[91].stats` quote_not_found: quote not found in the PDF text (p. 37): "Figure A3: Annotation: ≈$7.20/hour per 10x compute"
- **fail** `tasks[0].results[91].effect` quote_not_found: quote not found in the PDF text (p. 37): "Figure A3: Annotation: ≈$7.20/hour per 10x compute"
- **fail** `tasks[0].results[95].stats` quote_not_found: quote not found in the PDF text (p. 38): "Figure A4: Annotation: ≈$13.20/hour per 10x compute"
- **fail** `tasks[0].results[95].effect` quote_not_found: quote not found in the PDF text (p. 38): "Figure A4: Annotation: ≈$13.20/hour per 10x compute"
- **fail** `tasks[0].results[122].stats` quote_not_found: quote not found in the PDF text (p. 21): "Figure 13: Annotation: ≈ −0.03 grade points per 10x compute"
- **fail** `tasks[0].results[122].effect` quote_not_found: quote not found in the PDF text (p. 21): "Figure 13: Annotation: ≈ −0.03 grade points per 10x compute"
- **fail** `tasks[0].results[127].stats` quote_not_found: quote not found in the PDF text (p. 20): "Figure 12: Annotation: 0.51 point increase in grade per 10x compute"
- **fail** `tasks[0].results[127].effect` quote_not_found: quote not found in the PDF text (p. 20): "Figure 12: Annotation: 0.51 point increase in grade per 10x compute"
- **fail** `tasks[0].results[81].effect:effect_value` number_not_in_quote: effect_value = -5.9 does not appear in its quote
- **fail** `tasks[0].results[41]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[50]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[53]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[64]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[67]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[70]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[73]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[76]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[77]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 437 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.164 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.171 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.169 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.307 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.332 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 437 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.215 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.344 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` n_not_in_quote: n_obs = 479 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.222 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.606 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 437 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.392 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 116.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 124.56 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 235.77 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 470 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.0033 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 473 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.0034 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` n_not_in_quote: n_obs = 477 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 474 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.0064 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 477 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.0103 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 474 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.0104 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 264 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.0045 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:n_obs` number_on_page_not_in_quote: n_obs = 266 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.0041 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 210 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.0061 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:n_obs` number_on_page_not_in_quote: n_obs = 211 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:se` number_on_page_not_in_quote: se = 0.0053 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` number_on_page_not_in_quote: n_obs = 264 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:se` number_on_page_not_in_quote: se = 0.0102 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 266 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.0092 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 210 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.0071 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:n_obs` number_on_page_not_in_quote: n_obs = 211 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 0.0065 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:n_obs` number_on_page_not_in_quote: n_obs = 264 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:se` number_on_page_not_in_quote: se = 0.0162 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 266 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 6 of 6; outcomes 4 of 4
- estimands: 43 in both runs, 0 only here, 0 only in r2
- estimates: 94 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 41/48
- design cells over 0 runs and the primary: 60 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[4].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[5].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
