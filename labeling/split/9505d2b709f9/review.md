# Split extraction, a trial — Scaling Laws for Economic Productivity: Experimental Evidence in LLM-Assisted Consulting, Data Analyst, and Management Tasks (9505d2b709f9)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 164,032 input and 131,940 output tokens, about $1.91. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Professional workflows (management, consulting, data analysis) | Participants completed complex workflows designed to be representative of their professions. | experienced professionals | p. 2 ✓ “Participants were tasked with completing complex workflows designed to be representative of their professions” |
| T2 | AI-only non-agentic tasks | AI models completing non-agentic tasks autonomously without human intervention. | AI models | p. 18 ✓ “We collected ”AI-only” responses for the same non-agentic tasks across a range of models” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Completed tasks without AI assistance. | experienced professionals |  |  | p. 2 ✓ “Workers were randomly assigned to a control group or to a treatment group” |
| T1 | T1 |  |  | AI treatment group | Equipped with one of thirteen different LLMs. | experienced professionals |  |  | p. 2 ✓ “equipped with one of thirteen different LLMs, spanning various compute scales and release dates.” |
| C2 | T1, T2 | yes | other_ai | Baseline AI model | Assigned to an AI model with lower training compute or earlier release date. | experienced professionals and autonomous AI models |  |  | p. 2 ✓ “thirteen different LLMs, spanning various compute scales and release dates.” |
| T2 | T1, T2 |  |  | Advanced AI model | Assigned to a more advanced AI model with higher training compute or later release date. | experienced professionals and autonomous AI models |  |  | p. 11 ✓ “Second, we replace calendar time with log training compute and recover elasticities with respect to a tenfold increase in compute.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Earnings Per Minute | $/min | up | performance | other | productivity_time | worker | calculated from fixed base pay and time taken | p. 7 ✓ “We find that AI usage drives a statistically significant increase in base Earnings Per Minute (EPM)” |
| O2 | Output Quality | Grade (0-7) | up | performance | rating | productivity_quality | output | evaluated by expert peer graders | p. 7 ✓ “Simultaneously, AI assistance raised output quality by 0.6 points (p < 0.001), an increase of 18%” |
| O3 | Total Earnings Per Minute | $/min | up | performance | other | productivity_time | worker | calculated from base pay plus quality bonus, divided by time taken | p. 7 ✓ “this dual improvement in speed and quality compounded to raise Total Earnings Per Minute (TEPM)” |
| O4 | Time Taken | seconds or log time | down | performance | duration | productivity_time | worker | automatically recorded on custom-built website | p. 11 ✓ “we estimate how log time taken... vary with model release month” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 1 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute. | p. 29 ✓ “Table 1: Impact of AI Assistance on Earnings Per Minute (Grade≥2)” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality. | p. 30 ✓ “Table 2: Impact of AI Assistance on Output Quality (Grade̸= 0)” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3, Figure 3 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute. | p. 30 ✓ “Table 3: Impact of AI Assistance on Total Earnings Per Minute (Grade≥2)” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 7, Figure A1 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken. | p. 33 ✓ “Table 7: Impact of AI Assistance on Time Taken (Grade≥2)” |
| E5 | T1 | T1 vs C | O1 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 4 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Non-agentic tasks. | p. 31 ✓ “Table 4: Heterogeneity by Task Type: Impact of AI on Earnings Per Minute” |
| E6 | T1 | T1 vs C | O1 | Agentic tasks |  | ai_vs_no_ai |  |  | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Agentic tasks. | p. 10 ✓ “but only $0.18 per minute on agentic tasks (p= 0.48), with the difference between the two significant at the 5% level” |
| E7 | T1 | T1 vs C | O1 | Agentic vs non-agentic tasks |  | interaction |  | Table 4 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Agentic vs non-agentic tasks. | p. 10 ✓ “Using the same specifications as above, we find much larger gains from AI usage on non-agentic tasks” |
| E8 | T1 | T1 vs C | O2 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 5, Figure 11 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Non-agentic tasks. | p. 31 ✓ “Table 5: Heterogeneity by Task Type: Impact of AI on Output Quality” |
| E9 | T1 | T1 vs C | O2 | Agentic tasks |  | ai_vs_no_ai |  |  | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Agentic tasks. | p. 10 ✓ “compared to 0.27 points on agentic tasks (p= 0.31); the difference is not statistically significant” |
| E10 | T1 | T1 vs C | O2 | Agentic vs non-agentic tasks |  | interaction |  | Table 5 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Agentic vs non-agentic tasks. | p. 10 ✓ “AI raises quality by 0.82 points on a seven-point scale on non-agentic tasks (p < 0.001)” |
| E11 | T1 | T1 vs C | O3 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 6, Figure 4 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute, for Non-agentic tasks. | p. 32 ✓ “Table 6: Heterogeneity by Task Type: Impact of AI on Total Earnings Per Minute” |
| E12 | T1 | T1 vs C | O3 | Agentic tasks |  | ai_vs_no_ai |  | Figure 4 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute, for Agentic tasks. | p. 10 ✓ “but only $0.34 per minute on agentic tasks (p= 0.46), with the difference between these effects significant” |
| E13 | T1 | T1 vs C | O3 | Agentic vs non-agentic tasks |  | interaction |  | Table 6 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute, for Agentic vs non-agentic tasks. | p. 10 ✓ “AI increases total earnings by $1.58 per minute on non-agentic tasks (p < 0.001)” |
| E14 | T1 | T1 vs C | O4 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 8 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken, for Non-agentic tasks. | p. 33 ✓ “Table 8: Heterogeneity by Task Type: Impact of AI on Time Taken” |
| E15 | T1 | T1 vs C | O4 | Agentic vs non-agentic tasks |  | interaction |  | Table 8 | In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken, for Agentic vs non-agentic tasks. | p. 15 ✓ “This divergence suggests that while scaling effectively compresses the time required for well-defined analytical and managerial workflows” |
| E16 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 9, Figure 5 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken. | p. 34 ✓ “Table 9: Scaling Laws for Time Taken over Calendar Time” |
| E17 | T1 | T2 vs C | O4 | Consultants |  | ai_vs_no_ai |  | Figure A2 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Consultants. | p. 34 ✓ “Figure A2: Scaling Laws for Time Taken over Calendar Time, by Profession” |
| E18 | T1 | T2 vs C | O4 | Data Analysts |  | ai_vs_no_ai |  | Figure A2 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Data Analysts. | p. 11 ✓ “a breakdown of the scaling law by profession can be found in Table 9 and Figure A2” |
| E19 | T1 | T2 vs C | O4 | Managers |  | ai_vs_no_ai |  | Figure A2 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Managers. | p. 34 ✓ “Scaling Laws for Time Taken over Calendar Time, by Profession” |
| E20 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 10, Figure 6 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute. | p. 35 ✓ “Table 10: Scaling Laws for Earnings Per Minute over Calendar Time” |
| E21 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 11, Figure 7 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute. | p. 35 ✓ “Table 11: Scaling Laws for Total Earnings Per Minute over Calendar Time” |
| E22 | T1 | T2 vs C | O4 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 16, Figure 8 (p. 15) | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Non-agentic tasks. | p. 39 ✓ “Table 16: Scaling Laws for Time Taken over Calendar Time (Non-agentic Tasks)” |
| E23 | T1 | T2 vs C | O4 | Agentic tasks |  | ai_vs_no_ai |  | Table 17, Figure 8 (p. 15) | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Agentic tasks. | p. 39 ✓ “Table 17: Scaling Laws for Time Taken over Calendar Time (Agentic Tasks)” |
| E24 | T1 | T2 vs C | O1 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 20, Figure 9 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute, for Non-agentic tasks. | p. 42 ✓ “Table 20: Scaling Laws for Earnings Per Minute over Calendar Time (Non-agentic Tasks)” |
| E25 | T1 | T2 vs C | O1 | Agentic tasks |  | ai_vs_no_ai |  | Table 21, Figure 9 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute, for Agentic tasks. | p. 42 ✓ “Table 21: Scaling Laws for Earnings Per Minute over Calendar Time (Agentic Tasks)” |
| E26 | T1 | T2 vs C | O3 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 24, Figure A7 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute, for Non-agentic tasks. | p. 45 ✓ “Table 24: Scaling Laws for Total Earnings Per Minute over Calendar Time (Non-agentic Tasks)” |
| E27 | T1 | T2 vs C | O3 | Agentic tasks |  | ai_vs_no_ai |  | Table 25, Figure A7 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute, for Agentic tasks. | p. 45 ✓ “Table 25: Scaling Laws for Total Earnings Per Minute over Calendar Time (Agentic Tasks)” |
| E28 | T1 | T2 vs C | O2 | Non-agentic tasks |  | ai_vs_no_ai |  | Table 28 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Output Quality, for Non-agentic tasks. | p. 47 ✓ “Table 28: Scaling Laws for Output Quality over Calendar Time, by Task Type” |
| E29 | T1 | T2 vs C | O2 | Agentic tasks |  | ai_vs_no_ai |  | Table 28 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Output Quality, for Agentic tasks. | p. 47 ✓ “Table 28: Scaling Laws for Output Quality over Calendar Time” |
| E30 | T1 | T2 vs C2 | O4 | full sample |  | ai_vs_ai |  | Table 12, Figure 8 (p. 17) | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken. | p. 36 ✓ “Table 12: Scaling Laws for Time Taken over Log Compute (AI Users Only, Grade>0)” |
| E31 | T1 | T2 vs C2 | O4 | Consultants |  | ai_vs_ai |  | Table 13 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Consultants. | p. 36 ✓ “Table 13: Scaling Laws for Time Taken over Log Compute, by Profession (AI Users Only, Grade>0)” |
| E32 | T1 | T2 vs C2 | O4 | Data Analysts |  | ai_vs_ai |  | Table 13 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Data Analysts. | p. 36 ✓ “Scaling Laws for Time Taken over Log Compute, by Profession (AI Users Only, Grade>0)” |
| E33 | T1 | T2 vs C2 | O4 | Managers |  | ai_vs_ai |  | Table 13 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Managers. | p. 36 ✓ “Time Taken over Log Compute, by Profession (AI Users Only, Grade>0)” |
| E34 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_ai |  | Table 14, Figure A3 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute. | p. 37 ✓ “Table 14: Scaling Laws for Earnings Per Minute over Log Compute (AI Users Only, Grade>0)” |
| E35 | T1 | T2 vs C2 | O3 | full sample |  | ai_vs_ai |  | Table 15, Figure A4 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute. | p. 38 ✓ “Table 15: Scaling Laws for Total Earnings Per Minute over Log Compute (AI Users Only, Grade>0)” |
| E36 | T1 | T2 vs C2 | O4 | Non-agentic tasks |  | ai_vs_ai |  | Table 18, Figure A5 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Non-agentic tasks. | p. 40 ✓ “Table 18: Scaling Laws for Time Taken over Log Compute (Non-agentic Tasks, AI Users Only)” |
| E37 | T1 | T2 vs C2 | O4 | Agentic tasks |  | ai_vs_ai |  | Table 19, Figure A5 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Agentic tasks. | p. 41 ✓ “Table 19: Scaling Laws for Time Taken over Log Compute (Agentic Tasks, AI Users Only)” |
| E38 | T1 | T2 vs C2 | O1 | Non-agentic tasks |  | ai_vs_ai |  | Table 22, Figure A6 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute, for Non-agentic tasks. | p. 43 ✓ “Table 22: Scaling Laws for Earnings Per Minute over Log Compute (Non-agentic Tasks, AI Users Only)” |
| E39 | T1 | T2 vs C2 | O1 | Agentic tasks |  | ai_vs_ai |  | Table 23, Figure A6 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute, for Agentic tasks. | p. 43 ✓ “Table 23: Scaling Laws for Earnings Per Minute over Log Compute (Agentic Tasks, AI Users Only)” |
| E40 | T1 | T2 vs C2 | O3 | Non-agentic tasks |  | ai_vs_ai |  | Table 26, Figure A8 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute, for Non-agentic tasks. | p. 46 ✓ “Table 26: Scaling Laws for Total Earnings Per Minute over Log Compute (Non-agentic Tasks, AI Users Only)” |
| E41 | T1 | T2 vs C2 | O3 | Agentic tasks |  | ai_vs_ai |  | Table 27, Figure A8 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute, for Agentic tasks. | p. 46 ✓ “Table 27: Scaling Laws for Total Earnings Per Minute over Log Compute (Agentic Tasks, AI Users Only)” |
| E42 | T1 | T2 vs C2 | O2 | Non-agentic tasks |  | ai_vs_ai |  | Table 29, Figure 13 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Output Quality, for Non-agentic tasks. | p. 47 ✓ “Table 29: Scaling Laws for Output Quality over Log Compute, by Task Type (AI Users Only)” |
| E43 | T1 | T2 vs C2 | O2 | Agentic tasks |  | ai_vs_ai |  | Table 29 | In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Output Quality, for Agentic tasks. | p. 47 ✓ “Scaling Laws for Output Quality over Log Compute, by Task Type (AI Users Only)” |
| E44 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_ai |  | Table 30, Figure 12 | In AI-only non-agentic tasks, Advanced AI model versus Baseline AI model on Output Quality. | p. 48 ✓ “Table 30: Scaling Laws for Output Quality over Log Compute (AI-only, 11 Models)” |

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
- p. 13 ✓ “As shown in Figure 7, the economic scaling law is steepest here: our estimates indicate that for every month of frontier model progress, a worker’s total earnings capacity increases by $0.037 per minute (p <0.001), or an effective hourly wage increase of approximately $26.30 per year.” — Estimated monthly increase in total earnings from model progress.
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

### E1 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 1, col (2) EPM, row Bot Dummy | OLS regression with full controls |  | 0.686 |  |  |  |  | 437 | 0.558*** | 0.558 | regression_coefficient | $/min | 0.164 |  | 0.001 | *** |  |  | p. 29 ✓ “Bot Dummy \| 0.492*** \| 0.558*** \|” | p. 7 ✓ “We find that AI usage drives a statistically significant increase in base Earnings Per Minute (EPM) of $0.56 (p= 0.001), representing a 81.3% increase relative to the control group baseline.” |
| E1_supp1 | supporting | Table 1, col (1) EPM, row Bot Dummy | OLS regression without controls |  | 0.982 |  |  |  |  | 437 | 0.492*** | 0.492 | regression_coefficient | $/min | 0.171 |  |  | *** |  |  | p. 29 ✓ “Bot Dummy \| 0.492*** \| 0.558*** \|” |  |
| E1_supp2 | supporting | Figure 1 | Raw means |  | 0.69 |  |  | 1.24 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Without AI: 0.69” | p. 7 ✓ “For tasks meeting the minimum quality threshold (a grade of at least 2 out of 7), the average earnings rose from $0.69 per minute for the control group to $1.24 per minute for the treatment group as depicted by Figure 1 below” |
| E1_supp3 | supporting | text | Percentage relative change |  |  |  |  |  |  |  | 81.3% | 81.3 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “representing a 81.3% increase relative to the control group baseline.” |  |

*Why E1_main is the main estimate:* This specification with full controls matches the $0.56 effect cited in the text as the primary finding.

### E2 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 2, col (2) Grade, row Bot Dummy | OLS regression with full controls |  | 3.319 |  |  |  |  | 479 | 0.595*** | 0.595 | regression_coefficient | points | 0.17 |  |  | <0.001 |  |  | p. 30 ✓ “Bot Dummy \| 0.561*** \| 0.595*** \|” | p. 7 ✓ “the average grade increases from 3.32 without AI to 3.91 with AI, an improvement of 0.60 points on a seven-point scale (p <0.001)” |
| E2_supp1 | supporting | Table 2, col (1) Grade, row Bot Dummy | OLS regression without controls |  | 3.609 |  |  |  |  | 479 | 0.561*** | 0.561 | regression_coefficient | points | 0.169 |  |  | *** |  |  | p. 30 ✓ “Bot Dummy \| 0.561*** \| 0.595*** \|” |  |
| E2_supp2 | supporting | Figure 2 | Raw means |  | 3.32 |  |  | 3.91 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Without AI: 3.32” |  |
| E2_supp3 | supporting | text | Percentage relative change |  |  |  |  |  |  |  | 18% | 18 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “an increase of 18%” |  |
| E2_supp4 | supporting | text | Standardized effect size |  |  |  |  |  |  |  | 0.34 | 0.34 | standardized_difference | SDs |  |  |  |  |  |  | p. 7 ✓ “or 0.34 standard deviations.” |  |

*Why E2_main is the main estimate:* This column includes full controls and its point estimate matches the text.

### E3 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 3, col (2) TEPM, row Bot Dummy | OLS regression with full controls |  | 0.727 |  |  |  |  | 437 | 1.060*** | 1.06 | regression_coefficient | $/min | 0.3 |  |  | <0.001 |  |  | p. 30 ✓ “Bot Dummy \| 0.955*** \| 1.060*** \|” | p. 7 ✓ “this dual improvement in speed and quality compounded to raise Total Earnings Per Minute (TEPM) by $1.06 (p <0.001)” |
| E3_supp1 | supporting | Table 3, col (1) TEPM, row Bot Dummy | OLS regression without controls |  | 1.342 |  |  |  |  | 437 | 0.955*** | 0.955 | regression_coefficient | $/min | 0.307 |  |  | *** |  |  | p. 30 ✓ “Bot Dummy \| 0.955*** \| 1.060*** \|” |  |
| E3_supp2 | supporting | Figure 3 | Raw means |  | 0.73 |  |  | 1.79 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “Without AI: 0.73” |  |
| E3_supp3 | supporting | text | Percentage relative change |  |  |  |  |  |  |  | 146% | 146 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “- a 146% increase in overall economic value.” |  |

*Why E3_main is the main estimate:* Column with full controls that exactly matches the $1.06 quoted in the text.

### E4 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 7, col (2) Time (seconds), row Bot Dummy | OLS regression with controls |  | 1404.33 |  |  |  |  | 437 | -143.47 | -143.47 | regression_coefficient | seconds | 116.19 |  |  |  |  |  | p. 33 ✓ “Bot Dummy \| -100.99 \| -143.47 \|” |  |
| E4_supp1 | supporting | Table 7, col (1) Time (seconds), row Bot Dummy | OLS regression without controls |  | 1599.99 |  |  |  |  | 437 | -100.99 | -100.99 | regression_coefficient | seconds | 124.56 |  |  |  |  |  | p. 33 ✓ “Bot Dummy \| -100.99 \| -143.47 \|” |  |
| E4_supp2 | supporting | Figure A1 | Raw means |  | 1628 |  |  | 1485 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Without AI: 1,628” |  |

*Why E4_main is the main estimate:* Column with full controls in the main table estimating time taken.

### E5 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 4, col (1) EPM ($/min), row Bot Dummy | OLS regression with task type interaction |  | 0.527 |  |  |  |  | 437 | 0.832*** | 0.832 | regression_coefficient | $/min | 0.215 |  |  | <0.001 |  |  | p. 31 ✓ “Bot Dummy \| 0.832*** \|” | p. 10 ✓ “For Earnings Per Minute, the effect of any AI usage is $0.83 per minute on non-agentic tasks (p <0.001)” |

*Why E5_main is the main estimate:* The main table estimating the heterogeneous effect, where the base bot dummy captures the effect on non-agentic tasks.

### E6 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | text | Linear combination from OLS with interaction |  |  |  |  |  |  |  | $0.18 | 0.18 | regression_coefficient | $/min |  |  | 0.48 |  |  |  | p. 10 ✓ “but only $0.18 per minute on agentic tasks (p= 0.48)” |  |

*Why E6_main is the main estimate:* The text directly states the composite effect for agentic tasks, which is not printed as a single number in the table.

### E7 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Earnings Per Minute, for Agentic vs non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic | OLS regression with task type interaction |  |  |  |  |  |  | 437 | -0.654** | -0.654 | regression_coefficient | $/min | 0.332 |  | 0.05 | ** |  |  | p. 31 ✓ “Bot Dummy×Agentic \| -0.654** \|” | p. 10 ✓ “with the difference between the two significant at the 5% level (p= 0.050).” |

*Why E7_main is the main estimate:* The main table estimating the difference in effect between agentic and non-agentic tasks.

### E8 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 5, col (1) Grade (0–7), row Bot Dummy | OLS regression with task type interaction |  | 3.191 |  |  |  |  | 479 | 0.824*** | 0.824 | regression_coefficient | points | 0.222 |  |  | <0.001 |  |  | p. 31 ✓ “Bot Dummy \| 0.824*** \|” | p. 10 ✓ “For grades, AI raises quality by 0.82 points on a seven-point scale on non-agentic tasks (p <0.001)” |
| E8_supp1 | supporting | Figure 11 | Raw means |  | 3.52 |  |  | 4.34 |  |  |  |  |  |  |  |  |  |  |  |  | p. 19 ✓ “Without AI: 3.52” |  |

*Why E8_main is the main estimate:* The main table estimating the heterogeneous effect, where the base bot dummy captures the effect on non-agentic tasks.

### E9 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | text | Linear combination from OLS with interaction |  |  |  |  |  |  |  | 0.27 | 0.27 | regression_coefficient | points |  |  | 0.31 |  |  |  | p. 10 ✓ “compared to 0.27 points on agentic tasks (p= 0.31)” |  |

*Why E9_main is the main estimate:* The text directly states the composite effect for agentic tasks, which is not printed as a single number in the table.

### E10 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Output Quality, for Agentic vs non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic | OLS regression with task type interaction |  |  |  |  |  |  | 479 | -0.553 | -0.553 | regression_coefficient | points | 0.344 |  |  |  |  |  | p. 31 ✓ “Bot Dummy×Agentic \| -0.553 \|” | p. 10 ✓ “the difference is not statistically significant (p= 0.11).” |

*Why E10_main is the main estimate:* The main table estimating the difference in effect between agentic and non-agentic tasks.

### E11 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 6, col (1) TEPM ($/min), row Bot Dummy | OLS regression with task type interaction |  | 0.428 |  |  |  |  | 437 | 1.576*** | 1.576 | regression_coefficient | $/min | 0.392 |  |  | <0.001 |  |  | p. 32 ✓ “Bot Dummy \| 1.576*** \|” | p. 10 ✓ “AI increases total earnings by $1.58 per minute on non-agentic tasks (p <0.001)” |
| E11_supp1 | supporting | Figure 4 | Plotted point estimate |  |  |  |  |  |  |  | 1.58 | 1.58 | regression_coefficient | $/min |  |  |  |  |  |  | p. 10 ✓ “Non-agentic: 1.58” |  |

*Why E11_main is the main estimate:* The main table estimating the heterogeneous effect, where the base bot dummy captures the effect on non-agentic tasks.

### E12 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Figure 4 | Linear combination from OLS with interaction |  |  |  |  |  |  |  | 0.34 | 0.34 | regression_coefficient | $/min |  |  | 0.46 |  |  |  | p. 10 ✓ “Agentic: 0.34” | p. 10 ✓ “but only $0.34 per minute on agentic tasks (p= 0.46)” |

*Why E12_main is the main estimate:* The text directly states the composite effect for agentic tasks, which matches the bar in the figure.

### E13 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Total Earnings Per Minute, for Agentic vs non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 6, col (1) TEPM ($/min), row Bot Dummy×Agentic | OLS regression with task type interaction |  |  |  |  |  |  | 437 | -1.232** | -1.232 | regression_coefficient | $/min | 0.606 |  | 0.043 | ** |  |  | p. 32 ✓ “Bot Dummy×Agentic \| -1.232** \|” | p. 10 ✓ “with the difference between these effects significant at the 5% level (p= 0.043).” |

*Why E13_main is the main estimate:* The main table estimating the difference in effect between agentic and non-agentic tasks.

### E14 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 8, col (1) Time (seconds), row Bot Dummy | OLS regression with task type interaction |  | 1420.52 |  |  |  |  | 437 | -171.45 | -171.45 | regression_coefficient | seconds | 152.54 |  |  |  |  |  | p. 33 ✓ “Bot Dummy \| -171.45 \|” |  |

*Why E14_main is the main estimate:* The main table estimating the heterogeneous effect, where the base bot dummy captures the effect on non-agentic tasks.

### E15 — In Professional workflows (management, consulting, data analysis), AI treatment group versus Control group on Time Taken, for Agentic vs non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 8, col (1) Time (seconds), row Bot Dummy×Agentic | OLS regression with task type interaction |  |  |  |  |  |  | 437 | 66.83 | 66.83 | regression_coefficient | seconds | 235.77 |  |  |  |  |  | p. 33 ✓ “Bot Dummy×Agentic \| 66.83 \|” |  |

*Why E15_main is the main estimate:* The main table estimating the difference in effect between agentic and non-agentic tasks.

### E16 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 9, col (2) Log Time, row Months since Nov 2022 | OLS regression with full controls over calendar time |  | 7.092 |  |  |  |  | 470 | -0.0069** | -0.0069 | regression_coefficient | log points | 0.0033 |  |  | ** |  |  | p. 34 ✓ “Months since Nov 2022” | p. 17 ✓ “The calendar time regression (Table 9 in Appendix A) yields a monthly log time reduction of 0.0069, which translates to a total annualized efficiency gain of roughly 8.3%” |
| E16_supp1 | supporting | Table 9, col (1) Log Time, row Months since Nov 2022 | OLS regression without full controls over calendar time |  | 7.045 |  |  |  |  | 473 | -0.0071** | -0.0071 | regression_coefficient | log points | 0.0034 |  |  | ** |  |  | p. 34 ✓ “Months since Nov 2022” |  |
| E16_supp2 | supporting | Figure 5 | Annualized percentage reduction derived from regression |  |  |  |  |  |  |  | 8% | -8 | regression_coefficient | percent |  |  |  |  |  |  | p. 12 ✓ “≈8% reduction in time per year” | p. 11 ✓ “Moving one year forward in model release date is associated with roughly an 8% reduction in time taken to complete a task as shown in Figure 5” |

*Why E16_main is the main estimate:* The column with full controls whose estimate exactly matches the computed annualized reduction of 8.3% described in the text as roughly 8%.

### E17 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Consultants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Figure A2 | Annualized percentage reduction derived from regression by profession |  |  |  |  |  |  |  | 15% | -15 | regression_coefficient | percent |  |  |  |  |  |  | p. 34 ✓ “Consultants: ≈15% quicker/yr” |  |

*Why E17_main is the main estimate:* Only estimate of the scaling law per profession.

### E18 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Data Analysts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Figure A2 | Annualized percentage reduction derived from regression by profession |  |  |  |  |  |  |  | 8% | -8 | regression_coefficient | percent |  |  |  |  |  |  | p. 34 ✓ “Data Analysts: ≈8% quicker/yr” |  |

*Why E18_main is the main estimate:* Only estimate of the scaling law per profession.

### E19 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Managers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Figure A2 | Annualized percentage reduction derived from regression by profession |  |  |  |  |  |  |  | 4% | -4 | regression_coefficient | percent |  |  |  |  |  |  | p. 34 ✓ “Managers: ≈4% quicker/yr” |  |

*Why E19_main is the main estimate:* Only estimate of the scaling law per profession.

### E20 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 10, col (1) EPM ($/min), row Months since Nov 2022 | OLS regression without full controls over calendar time |  | 0.9447 |  |  |  |  | 477 | 0.0194*** | 0.0194 | regression_coefficient | $/min | 0.0061 |  |  | <0.01 |  |  | p. 35 ✓ “Months since Nov 2022” | p. 12 ✓ “Our regression estimates indicate that each month of frontier model progress is associated with an increase in base earnings of $0.019 per minute (p <0.01).” |
| E20_supp1 | supporting | Table 10, col (2) EPM ($/min), row Months since Nov 2022 | OLS regression with full controls over calendar time |  | 4.3201 |  |  |  |  | 474 | 0.0239*** | 0.0239 | regression_coefficient | $/min | 0.0064 |  |  | *** |  |  | p. 35 ✓ “Months since Nov 2022” |  |
| E20_supp2 | supporting | Figure 6 | Annualized hourly rate derived from regression |  |  |  |  |  |  |  | 13.97 | 13.97 | regression_coefficient | $/hour/year |  |  |  |  |  |  | p. 13 ✓ “≈$13.97/hour increase in earnings per year” | p. 12 ✓ “raises the value of professional output by approximately $14 per hour annually.” |

*Why E20_main is the main estimate:* Column explicitly quoted in the text for the monthly EPM increase.

### E21 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 11, col (1) TEPM ($/min), row Months since Nov 2022 | OLS regression without full controls over calendar time |  | 1.0292 |  |  |  |  | 477 | 0.0365*** | 0.0365 | regression_coefficient | $/min | 0.0103 |  |  | <0.001 |  |  | p. 35 ✓ “Months since Nov 2022” | p. 13 ✓ “a worker’s total earnings capacity increases by $0.037 per minute (p <0.001)” |
| E21_supp1 | supporting | Table 11, col (2) TEPM ($/min), row Months since Nov 2022 | OLS regression with full controls over calendar time |  | 2.0394 |  |  |  |  | 474 | 0.0428*** | 0.0428 | regression_coefficient | $/min | 0.0104 |  |  | *** |  |  | p. 35 ✓ “Months since Nov 2022” |  |
| E21_supp2 | supporting | Figure 7 | Annualized hourly rate derived from regression |  |  |  |  |  |  |  | 26.30 | 26.3 | regression_coefficient | $/hour/year |  |  |  |  |  |  | p. 14 ✓ “≈$26.30/hour increase per year” | p. 13 ✓ “or an effective hourly wage increase of approximately $26.30 per year.” |

*Why E21_main is the main estimate:* Column explicitly quoted in the text for the monthly TEPM increase.

### E22 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 16, col (1) Log Time, row Months since Nov 2022 | OLS regression without full controls over calendar time on non-agentic tasks |  | 7.0781 |  |  |  |  | 266 | -0.0095** | -0.0095 | regression_coefficient | log points | 0.0041 |  |  | ** |  |  | p. 39 ✓ “Months since Nov 2022” |  |
| E22_supp1 | supporting | Table 16, col (2) Log Time, row Months since Nov 2022 | OLS regression with full controls over calendar time on non-agentic tasks |  | 3.584 |  |  |  |  | 264 | -0.0092** | -0.0092 | regression_coefficient | log points | 0.0045 |  |  | ** |  |  | p. 39 ✓ “Months since Nov 2022” |  |
| E22_supp2 | supporting | Figure 8 (p. 15), panel Non-agentic tasks | Annualized percentage reduction derived from regression |  |  |  |  |  |  |  | 10.7% | -10.7 | regression_coefficient | percent |  |  |  | <0.05 |  |  | p. 15 ✓ “≈10.7% reduction in time per year” | p. 15 ✓ “For non-agentic tasks, the scaling curve is steep: the estimated coefficient implies that task completion time falls by approximately 10.7% per year of frontier model progress (p <0.05).” |

*Why E22_main is the main estimate:* Column computing the non-agentic scaling trend that matches the 10.7% annual estimate from the text.

### E23 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Time Taken, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 17, col (1) Log Time, row Months since Nov 2022 | OLS regression without full controls over calendar time on agentic tasks |  | 7.2173 |  |  |  |  | 211 | -0.0041 | -0.0041 | regression_coefficient | log points | 0.0053 |  |  |  |  |  | p. 39 ✓ “Months since Nov 2022” |  |
| E23_supp1 | supporting | Table 17, col (2) Log Time, row Months since Nov 2022 | OLS regression with full controls over calendar time on agentic tasks |  | 5.5049 |  |  |  |  | 210 | -0.0084 | -0.0084 | regression_coefficient | log points | 0.0061 |  |  |  |  |  | p. 39 ✓ “Months since Nov 2022” |  |
| E23_supp2 | supporting | Figure 8 (p. 15), panel Agentic tasks | Annualized percentage reduction derived from regression |  |  |  |  |  |  |  | 4.8% | -4.8 | regression_coefficient | percent |  |  |  |  |  |  | p. 15 ✓ “≈4.8% reduction in time per year” | p. 15 ✓ “For agentic tasks, while the sign remains positive, the slope is considerably flatter (approximately 4.8% reduction per year)” |

*Why E23_main is the main estimate:* Column computing the agentic scaling trend that corresponds to the 4.8% annual estimate described in the text.

### E24 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 20, col (1) EPM ($/min), row Months since Nov 2022 | OLS regression without full controls over calendar time on non-agentic tasks |  | 0.8403 |  |  |  |  | 266 | 0.0280*** | 0.028 | regression_coefficient | $/min | 0.0092 |  |  | *** |  |  | p. 42 ✓ “Months since Nov 2022” |  |
| E24_supp1 | supporting | Table 20, col (2) EPM ($/min), row Months since Nov 2022 | OLS regression with full controls over calendar time on non-agentic tasks |  | 0.0587 |  |  |  |  | 264 | 0.0323*** | 0.0323 | regression_coefficient | $/min | 0.0102 |  |  | *** |  |  | p. 42 ✓ “Months since Nov 2022” |  |
| E24_supp2 | supporting | Figure 9, panel Non-agentic tasks | Annualized hourly rate derived from regression |  |  |  |  |  |  |  | 20.40 | 20.4 | regression_coefficient | $/hour/year |  |  |  |  |  |  | p. 16 ✓ “≈$20.40/hour increase per year” |  |

*Why E24_main is the main estimate:* The first column of the main table assessing calendar time scaling on non-agentic tasks.

### E25 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Earnings Per Minute, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 21, col (1) EPM ($/min), row Months since Nov 2022 | OLS regression without full controls over calendar time on agentic tasks |  | 0.7164 |  |  |  |  | 211 | 0.0070 | 0.007 | regression_coefficient | $/min | 0.0065 |  |  |  |  |  | p. 42 ✓ “Months since Nov 2022” |  |
| E25_supp1 | supporting | Table 21, col (2) EPM ($/min), row Months since Nov 2022 | OLS regression with full controls over calendar time on agentic tasks |  | 0.2586 |  |  |  |  | 210 | 0.0108 | 0.0108 | regression_coefficient | $/min | 0.0071 |  |  |  |  |  | p. 42 ✓ “Months since Nov 2022” |  |
| E25_supp2 | supporting | Figure 9, panel Agentic tasks | Annualized hourly rate derived from regression |  |  |  |  |  |  |  | 4.80 | 4.8 | regression_coefficient | $/hour/year |  |  |  |  |  |  | p. 16 ✓ “≈$4.80/hour increase per year” |  |

*Why E25_main is the main estimate:* The first column of the main table assessing calendar time scaling on agentic tasks.

### E26 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table 24, col (1) TEPM ($/min), row Months since Nov 2022 | OLS regression without full controls over calendar time on non-agentic tasks |  | 1.2509 |  |  |  |  | 266 | 0.0541*** | 0.0541 | regression_coefficient | $/min | 0.0155 |  |  | *** |  |  | p. 45 ✓ “Months since Nov 2022” |  |
| E26_supp1 | supporting | Table 24, col (2) TEPM ($/min), row Months since Nov 2022 | OLS regression with full controls over calendar time on non-agentic tasks |  | 0.4246 |  |  |  |  | 264 | 0.0595*** | 0.0595 | regression_coefficient | $/min | 0.0162 |  |  | *** |  |  | p. 45 ✓ “Months since Nov 2022” |  |
| E26_supp2 | supporting | Figure A7, panel Non-agentic tasks | Annualized rate derived from regression |  |  |  |  |  |  |  | 0.65 | 0.65 | regression_coefficient | $/min/year |  |  |  |  |  |  | p. 44 ✓ “≈$0.65/min increase per year” |  |

*Why E26_main is the main estimate:* The first column of the main table assessing calendar time scaling on non-agentic tasks.

### E27 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Total Earnings Per Minute, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table 25, col (1) TEPM ($/min), row Months since Nov 2022 | OLS regression without full controls over calendar time on agentic tasks |  | 1.0106 |  |  |  |  | 211 | 0.0112 | 0.0112 | regression_coefficient | $/min | 0.0118 |  |  |  |  |  | p. 45 ✓ “Months since Nov 2022” |  |
| E27_supp1 | supporting | Table 25, col (2) TEPM ($/min), row Months since Nov 2022 | OLS regression with full controls over calendar time on agentic tasks |  | -0.1575 |  |  |  |  | 210 | 0.0177 | 0.0177 | regression_coefficient | $/min | 0.0119 |  |  |  |  |  | p. 45 ✓ “Months since Nov 2022” |  |
| E27_supp2 | supporting | Figure A7, panel Agentic tasks | Annualized rate derived from regression |  |  |  |  |  |  |  | 0.13 | 0.13 | regression_coefficient | $/min/year |  |  |  |  |  |  | p. 44 ✓ “≈$0.13/min increase per year” |  |

*Why E27_main is the main estimate:* The first column of the main table assessing calendar time scaling on agentic tasks.

### E28 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Output Quality, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_T28_C1 | main | Table 28, col (1) Non-agentic, row Months since Nov 2022 | OLS, excludes Grade = 0 |  | 3.262 |  |  |  |  | 266 | 0.0320*** | 0.032 | regression_coefficient | points | 0.009 |  |  | *** |  | HC1 | p. 47 ✓ “Months since Nov 2022 \| 0.0320*** \| 0.0042” |  |

*Why E28_T28_C1 is the main estimate:* Primary specification reported in the main table for this subgroup.

### E29 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Control group on Output Quality, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_T28_C2 | main | Table 28, col (2) Agentic, row Months since Nov 2022 | OLS, excludes Grade = 0 |  | 3.989 |  |  |  |  | 211 | 0.0042 | 0.0042 | regression_coefficient | points | 0.0109 |  |  |  |  | HC1 | p. 47 ✓ “Months since Nov 2022 \| 0.0320*** \| 0.0042” |  |

*Why E29_T28_C2 is the main estimate:* Primary specification reported in the main table for this subgroup.

### E30 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_T12_C1 | supporting | Table 12, col (1) Log Time, row Log training compute | OLS, no full controls, AI users only, Grade>0 |  | 8.1141 |  |  |  |  | 316 | -0.0463 | -0.0463 | regression_coefficient | log_points | 0.0635 |  |  |  |  | HC1 | p. 36 ✓ “Log training compute \| -0.0463 \| -0.0608” |  |
| E30_T12_C2 | main | Table 12, col (2) Log Time, row Log training compute | OLS, full controls, AI users only, Grade>0 |  | 8.4926 |  |  |  |  | 316 | -0.0608 | -0.0608 | regression_coefficient | log_points | 0.0593 |  |  | <0.31 |  | HC1 | p. 36 ✓ “Log training compute \| -0.0463 \| -0.0608” | p. 17 ✓ “The regression analysis reveals a log-linear relationship where a ten-fold increase in training compute corre-sponds to approximately a 6% reduction in task completion time (p <0.31).” |
| E30_F8_p17 | robustness | Figure 8 (p. 17), row Annotation | Converted to percent reduction per 10x compute |  |  |  |  |  |  |  | 5.9 | 5.9 | regression_coefficient | percent |  |  | 0.305 | = 0.305 |  |  | p. 17 ✓ “5.9% reduction in time per 10x compute (p = 0.305” |  |

*Why E30_T12_C2 is the main estimate:* Primary specification with full controls highlighted in the text.

### E31 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Consultants.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_T13_C1 | main | Table 13, col (1) Consultants, row Log training compute | OLS, AI users only, Grade>0 |  | 5.5589 |  |  |  |  | 85 | 0.0564 | 0.0564 | regression_coefficient | log_points | 0.1301 |  |  |  |  | HC1 | p. 36 ✓ “Log training compute \| 0.0564 \| -0.0959 \| -0.0963” |  |

*Why E31_T13_C1 is the main estimate:* Only specification reported for this subgroup in the main table.

### E32 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Data Analysts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_T13_C2 | main | Table 13, col (2) Data Analysts, row Log training compute | OLS, AI users only, Grade>0 |  | 9.3227 |  |  |  |  | 131 | -0.0959 | -0.0959 | regression_coefficient | log_points | 0.0909 |  |  |  |  | HC1 | p. 36 ✓ “Log training compute \| 0.0564 \| -0.0959 \| -0.0963” |  |

*Why E32_T13_C2 is the main estimate:* Only specification reported for this subgroup in the main table.

### E33 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Managers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_T13_C3 | main | Table 13, col (3) Managers, row Log training compute | OLS, AI users only, Grade>0 |  | 9.8636 |  |  |  |  | 100 | -0.0963 | -0.0963 | regression_coefficient | log_points | 0.0964 |  |  |  |  | HC1 | p. 36 ✓ “Log training compute \| 0.0564 \| -0.0959 \| -0.0963” |  |

*Why E33_T13_C3 is the main estimate:* Only specification reported for this subgroup in the main table.

### E34 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_T14_C1 | supporting | Table 14, col (1) EPM ($/min), row Log training compute | OLS, no full controls, AI users only, Grade>0 |  | -1.443 |  |  |  |  | 316 | 0.1152 | 0.1152 | regression_coefficient | $/min | 0.1238 |  |  |  |  | HC1 | p. 37 ✓ “Log training compute \| 0.1152 \| 0.1213” |  |
| E34_T14_C2 | main | Table 14, col (2) EPM ($/min), row Log training compute | OLS, full controls, AI users only, Grade>0 |  | -1.7521 |  |  |  |  | 316 | 0.1213 | 0.1213 | regression_coefficient | $/min | 0.1181 |  |  |  |  | HC1 | p. 37 ✓ “Log training compute \| 0.1152 \| 0.1213” |  |
| E34_FA3 | robustness | Figure A3, row Annotation | Converted to $/hour per 10x compute |  |  |  |  |  |  |  | 7.20 | 7.2 | regression_coefficient | $/hour |  |  |  |  |  |  | p. 37 ✓ “7.20/hour per 10x compute” |  |

*Why E34_T14_C2 is the main estimate:* Primary specification with full controls.

### E35 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_T15_C1 | supporting | Table 15, col (1) TEPM ($/min), row Log training compute | OLS, no full controls, AI users only, Grade>0 |  | -3.5457 |  |  |  |  | 316 | 0.2288 | 0.2288 | regression_coefficient | $/min | 0.2168 |  |  |  |  | HC1 | p. 38 ✓ “Log training compute \| 0.2288 \| 0.2211” |  |
| E35_T15_C2 | main | Table 15, col (2) TEPM ($/min), row Log training compute | OLS, full controls, AI users only, Grade>0 |  | -3.892 |  |  |  |  | 316 | 0.2211 | 0.2211 | regression_coefficient | $/min | 0.2127 |  |  |  |  | HC1 | p. 38 ✓ “Log training compute \| 0.2288 \| 0.2211” |  |
| E35_FA4 | robustness | Figure A4, row Annotation | Converted to $/hour per 10x compute |  |  |  |  |  |  |  | 13.20 | 13.2 | regression_coefficient | $/hour |  |  |  |  |  |  | p. 38 ✓ “13.20/hour per 10x compute” |  |

*Why E35_T15_C2 is the main estimate:* Primary specification with full controls.

### E36 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_T18_C1 | supporting | Table 18, col (1) Log Time, row Log training compute | OLS, no full controls, AI users only |  | 8.3546 |  |  |  |  | 167 | -0.0553 | -0.0553 | regression_coefficient | log_points | 0.0804 |  |  |  |  | HC1 | p. 40 ✓ “Log training compute \| -0.0553 \| -0.0097” |  |
| E36_T18_C2 | main | Table 18, col (2) Log Time, row Log training compute | OLS, full controls, AI users only |  | 4.5927 |  |  |  |  | 165 | -0.0097 | -0.0097 | regression_coefficient | log_points | 0.0933 |  |  |  |  | HC1 | p. 40 ✓ “Log training compute \| -0.0553 \| -0.0097” |  |
| E36_FA5 | robustness | Figure A5, row Non-agentic tasks | Converted to percent reduction per 10x compute |  |  |  |  |  |  |  | 5.4 | 5.4 | regression_coefficient | percent |  |  |  |  |  |  | p. 40 ✓ “Non-agentic tasks: ≈5.4% reduction in time per 10x compute” |  |

*Why E36_T18_C2 is the main estimate:* Primary specification with full controls.

### E37 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Time Taken, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_T19_C1 | supporting | Table 19, col (1) Log Time, row Log training compute | OLS, no full controls, AI users only |  | 8.7038 |  |  |  |  | 149 | -0.0674 | -0.0674 | regression_coefficient | log_points | 0.088 |  |  |  |  | HC1 | p. 41 ✓ “Log training compute \| -0.0674 \| -0.0726” |  |
| E37_T19_C2 | main | Table 19, col (2) Log Time, row Log training compute | OLS, full controls, AI users only |  | 5.1763 |  |  |  |  | 148 | -0.0726 | -0.0726 | regression_coefficient | log_points | 0.0931 |  |  |  |  | HC1 | p. 41 ✓ “Log training compute \| -0.0674 \| -0.0726” |  |
| E37_FA5_2 | robustness | Figure A5, row Agentic tasks | Converted to percent reduction per 10x compute |  |  |  |  |  |  |  | 6.5 | 6.5 | regression_coefficient | percent |  |  |  |  |  |  | p. 17 ✓ “6 ≈5.9% reduction in time per 10x compute” |  |

*Why E37_T19_C2 is the main estimate:* Primary specification with full controls.

### E38 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_T22_C1 | supporting | Table 22, col (1) EPM ($/min), row Log training compute | OLS, no full controls, AI users only |  | -1.1943 |  |  |  |  | 167 | 0.1122 | 0.1122 | regression_coefficient | $/min | 0.1894 |  |  |  |  | HC1 | p. 43 ✓ “Log training compute \| 0.1122 \| -0.0082” |  |
| E38_T22_C2 | main | Table 22, col (2) EPM ($/min), row Log training compute | OLS, full controls, AI users only |  | 0.8403 |  |  |  |  | 165 | -0.0082 | -0.0082 | regression_coefficient | $/min | 0.2048 |  |  |  |  | HC1 | p. 43 ✓ “Log training compute \| 0.1122 \| -0.0082” |  |
| E38_FA6 | robustness | Figure A6, row Non-agentic tasks | Converted to per 10x compute |  |  |  |  |  |  |  | 0.11 | 0.11 | regression_coefficient | $/min |  |  |  |  |  |  | p. 41 ✓ “Non-agentic tasks: ≈$0.11/min increase per 10x compute” |  |

*Why E38_T22_C2 is the main estimate:* Primary specification with full controls.

### E39 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Earnings Per Minute, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_T23_C1 | supporting | Table 23, col (1) EPM ($/min), row Log training compute | OLS, no full controls, AI users only |  | -2.4216 |  |  |  |  | 149 | 0.1320 | 0.132 | regression_coefficient | $/min | 0.1282 |  |  |  |  | HC1 | p. 43 ✓ “Log training compute \| 0.1320 \| 0.1353” |  |
| E39_T23_C2 | main | Table 23, col (2) EPM ($/min), row Log training compute | OLS, full controls, AI users only |  | -2.184 |  |  |  |  | 148 | 0.1353 | 0.1353 | regression_coefficient | $/min | 0.1144 |  |  |  |  | HC1 | p. 43 ✓ “Log training compute \| 0.1320 \| 0.1353” |  |
| E39_FA6_2 | robustness | Figure A6, row Agentic tasks | Converted to per 10x compute |  |  |  |  |  |  |  | 0.13 | 0.13 | regression_coefficient | $/min |  |  |  |  |  |  | p. 41 ✓ “0.13/min increase per 10x compute” |  |

*Why E39_T23_C2 is the main estimate:* Primary specification with full controls.

### E40 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_T26_C1 | supporting | Table 26, col (1) TEPM ($/min), row Log training compute | OLS, no full controls, AI users only |  | -3.3331 |  |  |  |  | 167 | 0.2205 | 0.2205 | regression_coefficient | $/min | 0.3322 |  |  |  |  | HC1 | p. 46 ✓ “Log training compute \| 0.2205 \| 0.0707” |  |
| E40_T26_C2 | main | Table 26, col (2) TEPM ($/min), row Log training compute | OLS, full controls, AI users only |  | 2.133 |  |  |  |  | 165 | 0.0707 | 0.0707 | regression_coefficient | $/min | 0.3371 |  |  |  |  | HC1 | p. 46 ✓ “Log training compute \| 0.2205 \| 0.0707” |  |
| E40_FA8 | robustness | Figure A8, row Non-agentic tasks | Converted to per 10x compute |  |  |  |  |  |  |  | 0.22 | 0.22 | regression_coefficient | $/min |  |  |  |  |  |  | p. 44 ✓ “Non-agentic tasks: +$0.22/min per 10x compute” |  |

*Why E40_T26_C2 is the main estimate:* Primary specification with full controls.

### E41 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Total Earnings Per Minute, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_T27_C1 | supporting | Table 27, col (1) TEPM ($/min), row Log training compute | OLS, no full controls, AI users only |  | -3.9494 |  |  |  |  | 149 | 0.2217 | 0.2217 | regression_coefficient | $/min | 0.2485 |  |  |  |  | HC1 | p. 46 ✓ “Log training compute \| 0.2217 \| 0.1772” |  |
| E41_T27_C2 | main | Table 27, col (2) TEPM ($/min), row Log training compute | OLS, full controls, AI users only |  | -2.8145 |  |  |  |  | 148 | 0.1772 | 0.1772 | regression_coefficient | $/min | 0.1947 |  |  |  |  | HC1 | p. 46 ✓ “Log training compute \| 0.2217 \| 0.1772” |  |
| E41_FA8_2 | robustness | Figure A8, row Agentic tasks | Converted to per 10x compute |  |  |  |  |  |  |  | 0.22 | 0.22 | regression_coefficient | $/min |  |  |  |  |  |  | p. 44 ✓ “Agentic tasks: +$0.22/min per 10x compute” |  |

*Why E41_T27_C2 is the main estimate:* Primary specification with full controls.

### E42 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Output Quality, for Non-agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_T29_C1 | main | Table 29, col (1) Non-agentic, row Log training compute | OLS, AI users only, excludes Grade = 0 |  | 4.839 |  |  |  |  | 167 | -0.0302 | -0.0302 | regression_coefficient | points | 0.1549 |  | 0.85 | ≈0.85 |  | HC1 | p. 47 ✓ “Log training compute \| -0.0302 \| -0.0151” | p. 19 ✓ “Unlike the clear upward trend seen in the AI-only data (Figure 12) or the time-savings data discussed in Section 4.2, the scaling law for quality completely disappears (p≈0.85).” |
| E42_F13 | robustness | Figure 13, row Annotation | Converted to per 10x compute |  |  |  |  |  |  |  | -0.03 | -0.03 | regression_coefficient | points |  |  |  |  |  |  | p. 21 ✓ “0.03 grade points per 10x compute” |  |

*Why E42_T29_C1 is the main estimate:* Primary specification reported in the main table for this subgroup.

### E43 — In Professional workflows (management, consulting, data analysis), Advanced AI model versus Baseline AI model on Output Quality, for Agentic tasks.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_T29_C2 | main | Table 29, col (2) Agentic, row Log training compute | OLS, AI users only, excludes Grade = 0 |  | 4.645 |  |  |  |  | 149 | -0.0151 | -0.0151 | regression_coefficient | points | 0.1907 |  |  |  |  | HC1 | p. 47 ✓ “Log training compute \| -0.0302 \| -0.0151” |  |

*Why E43_T29_C2 is the main estimate:* Primary specification reported in the main table for this subgroup.

### E44 — In AI-only non-agentic tasks, Advanced AI model versus Baseline AI model on Output Quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_T30_C1 | main | Table 30, col (1) Grade (0–7), row Log training compute | OLS, AI-only responses |  | -8.342 |  |  |  |  | 109 | 0.513*** | 0.513 | regression_coefficient | points |  |  |  | *** | 3.27 |  | p. 48 ✓ “Log training compute \| 0.513***” | p. 19 ✓ “The estimated slope suggests that a tenfold in-crease in compute corresponds to a 0.51-point increase in the average grade.” |
| E44_F12 | robustness | Figure 12, row Annotation | Converted to per 10x compute |  |  |  |  |  |  |  | 0.51 | 0.51 | regression_coefficient | points |  |  |  |  |  |  | p. 20 ✓ “0.51 point increase in grade per 10x compute” |  |

*Why E44_T30_C1 is the main estimate:* Primary specification reported in the main table.

### Effect estimates in the exhibits that belong to no estimand

- Table 12, row Log training compute: Effect of log compute on Log Time
- Table 13, row Log training compute: Effect of log compute on Log Time by profession
- Table 14, row Log training compute: Effect of log compute on EPM
- Table 15, row Log training compute: Effect of log compute on TEPM
- Table 18, row Log training compute: Effect of log compute on Log Time for non-agentic tasks
- Table 19, row Log training compute: Effect of log compute on Log Time for agentic tasks
- Table 22, row Log training compute: Effect of log compute on EPM for non-agentic tasks
- Table 23, row Log training compute: Effect of log compute on EPM for agentic tasks
- Table 26, row Log training compute: Effect of log compute on TEPM for non-agentic tasks
- Table 27, row Log training compute: Effect of log compute on TEPM for agentic tasks
- Table 28, row Months since Nov 2022: Effect of calendar time on Output Quality by task type
- Table 29, row Log training compute: Effect of log compute on Output Quality by task type
- Table 30, row Log training compute: Effect of log compute on Grade (AI-only)
- Figure 8 (p. 17), Annotation: Effect of log compute on time taken
- Figure 12, Annotation: Effect of log compute on AI-only grades
- Figure 13, Annotation: Effect of log compute on Human+AI grades
- Figure A3, Annotation: Effect of log compute on EPM
- Figure A4, Annotation: Effect of log compute on TEPM
- Figure A5, Annotation: Effect of log compute on time taken by task type
- Figure A6, Annotation: Effect of log compute on EPM by task type
- Figure A8, Annotation: Effect of log compute on TEPM by task type

*Pass c was asked in 2 request(s) of 27, 17 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 479 (p. 30 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| preregistration_id | "AEARCTR-0013743" (p. 1 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates human-AI complementarity across multiple AI models spanning compute scale." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Professional workflows (management, consulting, data analysis)" |
| task_label | null (p. 6 ✓) |
| soc_major_group | null (p. 7 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Includes both agentic and non-agentic tasks across three different professions." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "experienced professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Completed tasks without AI assistance." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI treatment group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "experienced professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Equipped with one of thirteen different LLMs." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "thirteen different LLMs" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Baseline AI model" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "experienced professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Assigned to an AI model with lower training compute or earlier release date." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "early-generation model" (p. 19 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Advanced AI model" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "experienced professionals" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Assigned to a more advanced AI model with higher training compute or later release date." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "frontier giant" (p. 19 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "AI-only non-agentic tasks" |
| task_label | null (p. 18 ✓) |
| soc_major_group | null (p. 7 ✓) |
| task_structure | "open_ended" (p. 19 ✗) |
| task_embodiment | "remote" (p. 18 ✓) |
| task_notes | "AI models autonomously completed the same non-agentic tasks assigned to humans." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Baseline AI model" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "autonomous AI models" (p. 18 ✓) |
| sample_population_type | "ai_alone" (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 18 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Assigned to an AI model with lower training compute or earlier release date." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "early-generation model" (p. 19 ✓) |
| ai_role | "ai_only" (p. 18 ✓) |
| ai_use_required | "required" (p. 18 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Advanced AI model" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "autonomous AI models" (p. 18 ✓) |
| sample_population_type | "ai_alone" (p. 18 ✓) |
| sample_expertise | "not_applicable" (p. 18 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["online, unspecified"] (p. 18 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Assigned to a more advanced AI model with higher training compute or later release date." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "frontier giant" (p. 19 ✓) |
| ai_role | "ai_only" (p. 18 ✓) |
| ai_use_required | "required" (p. 18 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 130 result row(s) (34 reference-arm rows, 69 marked main). Quotes found: 314/328.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Earnings Per Minute | full sample |  | reference | ✓ |  | 0.686 |  |  |  |  | Table 1, col (2) EPM, row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute | full sample |  | main | ✓ |  |  |  | 0.558*** | 0.164 | *** | Table 1, col (2) EPM, row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute | full sample |  | supporting |  |  |  |  | 0.492*** | 0.171 | *** | Table 1, col (1) EPM, row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute | full sample |  | supporting |  |  | 1.24 |  |  |  |  | Figure 1 |
| T1 | T1 | C | Earnings Per Minute | full sample |  | supporting |  |  |  |  | 81.3% |  |  | text |
| T1 | C |  | Output Quality | full sample |  | reference | ✓ |  | 3.319 |  |  |  |  | Table 2, col (2) Grade, row Bot Dummy |
| T1 | T1 | C | Output Quality | full sample |  | main | ✓ |  |  |  | 0.595*** | 0.17 | <0.001 | Table 2, col (2) Grade, row Bot Dummy |
| T1 | T1 | C | Output Quality | full sample |  | supporting |  |  |  |  | 0.561*** | 0.169 | *** | Table 2, col (1) Grade, row Bot Dummy |
| T1 | T1 | C | Output Quality | full sample |  | supporting |  |  | 3.91 |  |  |  |  | Figure 2 |
| T1 | T1 | C | Output Quality | full sample |  | supporting |  |  |  |  | 18% |  |  | text |
| T1 | T1 | C | Output Quality | full sample |  | supporting |  |  |  |  | 0.34 |  |  | text |
| T1 | C |  | Total Earnings Per Minute | full sample |  | reference | ✓ |  | 0.727 |  |  |  |  | Table 3, col (2) TEPM, row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute | full sample |  | main | ✓ |  |  |  | 1.060*** | 0.3 | <0.001 | Table 3, col (2) TEPM, row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute | full sample |  | supporting |  |  |  |  | 0.955*** | 0.307 | *** | Table 3, col (1) TEPM, row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute | full sample |  | supporting |  |  | 1.79 |  |  |  |  | Figure 3 |
| T1 | T1 | C | Total Earnings Per Minute | full sample |  | supporting |  |  |  |  | 146% |  |  | text |
| T1 | C |  | Time Taken | full sample |  | reference | ✓ |  | 1404.33 |  |  |  |  | Table 7, col (2) Time (seconds), row Bot Dummy |
| T1 | T1 | C | Time Taken | full sample |  | main | ✓ |  |  |  | -143.47 | 116.19 |  | Table 7, col (2) Time (seconds), row Bot Dummy |
| T1 | T1 | C | Time Taken | full sample |  | supporting |  |  |  |  | -100.99 | 124.56 |  | Table 7, col (1) Time (seconds), row Bot Dummy |
| T1 | T1 | C | Time Taken | full sample |  | supporting |  |  | 1485 |  |  |  |  | Figure A1 |
| T1 | C |  | Earnings Per Minute | Non-agentic tasks |  | reference | ✓ |  | 0.527 |  |  |  |  | Table 4, col (1) EPM ($/min), row Bot Dummy |
| T1 | T1 | C | Earnings Per Minute | Non-agentic tasks |  | main | ✓ |  |  |  | 0.832*** | 0.215 | <0.001 | Table 4, col (1) EPM ($/min), row Bot Dummy |
| T1 | C |  | Earnings Per Minute | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Earnings Per Minute | Agentic tasks |  | main | ✓ |  |  |  | $0.18 |  | 0.48 | text |
| T1 | C |  | Earnings Per Minute | Agentic vs non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic |
| T1 | T1 | C | Earnings Per Minute | Agentic vs non-agentic tasks |  | main | ✓ |  |  |  | -0.654** | 0.332 | ** | Table 4, col (1) EPM ($/min), row Bot Dummy×Agentic |
| T1 | C |  | Output Quality | Non-agentic tasks |  | reference | ✓ |  | 3.191 |  |  |  |  | Table 5, col (1) Grade (0–7), row Bot Dummy |
| T1 | T1 | C | Output Quality | Non-agentic tasks |  | main | ✓ |  |  |  | 0.824*** | 0.222 | <0.001 | Table 5, col (1) Grade (0–7), row Bot Dummy |
| T1 | T1 | C | Output Quality | Non-agentic tasks |  | supporting |  |  | 4.34 |  |  |  |  | Figure 11 |
| T1 | C |  | Output Quality | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Output Quality | Agentic tasks |  | main | ✓ |  |  |  | 0.27 |  | 0.31 | text |
| T1 | C |  | Output Quality | Agentic vs non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic |
| T1 | T1 | C | Output Quality | Agentic vs non-agentic tasks |  | main | ✓ |  |  |  | -0.553 | 0.344 |  | Table 5, col (1) Grade (0–7), row Bot Dummy×Agentic |
| T1 | C |  | Total Earnings Per Minute | Non-agentic tasks |  | reference | ✓ |  | 0.428 |  |  |  |  | Table 6, col (1) TEPM ($/min), row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute | Non-agentic tasks |  | main | ✓ |  |  |  | 1.576*** | 0.392 | <0.001 | Table 6, col (1) TEPM ($/min), row Bot Dummy |
| T1 | T1 | C | Total Earnings Per Minute | Non-agentic tasks |  | supporting |  |  |  |  | 1.58 |  |  | Figure 4 |
| T1 | C |  | Total Earnings Per Minute | Agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Figure 4 |
| T1 | T1 | C | Total Earnings Per Minute | Agentic tasks |  | main | ✓ |  |  |  | 0.34 |  | 0.46 | Figure 4 |
| T1 | C |  | Total Earnings Per Minute | Agentic vs non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) TEPM ($/min), row Bot Dummy×Agentic |
| T1 | T1 | C | Total Earnings Per Minute | Agentic vs non-agentic tasks |  | main | ✓ |  |  |  | -1.232** | 0.606 | ** | Table 6, col (1) TEPM ($/min), row Bot Dummy×Agentic |
| T1 | C |  | Time Taken | Non-agentic tasks |  | reference | ✓ |  | 1420.52 |  |  |  |  | Table 8, col (1) Time (seconds), row Bot Dummy |
| T1 | T1 | C | Time Taken | Non-agentic tasks |  | main | ✓ |  |  |  | -171.45 | 152.54 |  | Table 8, col (1) Time (seconds), row Bot Dummy |
| T1 | C |  | Time Taken | Agentic vs non-agentic tasks |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (1) Time (seconds), row Bot Dummy×Agentic |
| T1 | T1 | C | Time Taken | Agentic vs non-agentic tasks |  | main | ✓ |  |  |  | 66.83 | 235.77 |  | Table 8, col (1) Time (seconds), row Bot Dummy×Agentic |
| T1 | T2 | C | Time Taken | full sample |  | main | ✓ |  |  |  | -0.0069** | 0.0033 | ** | Table 9, col (2) Log Time, row Months since Nov 2022 |
| T1 | T2 | C | Time Taken | full sample |  | supporting |  |  |  |  | -0.0071** | 0.0034 | ** | Table 9, col (1) Log Time, row Months since Nov 2022 |
| T1 | T2 | C | Time Taken | full sample |  | supporting |  |  |  |  | 8% |  |  | Figure 5 |
| T1 | C |  | Time Taken | Consultants |  | reference | ✓ |  |  |  |  |  |  | Figure A2 |
| T1 | T2 | C | Time Taken | Consultants |  | main | ✓ |  |  |  | 15% |  |  | Figure A2 |
| T1 | C |  | Time Taken | Data Analysts |  | reference | ✓ |  |  |  |  |  |  | Figure A2 |
| T1 | T2 | C | Time Taken | Data Analysts |  | main | ✓ |  |  |  | 8% |  |  | Figure A2 |
| T1 | C |  | Time Taken | Managers |  | reference | ✓ |  |  |  |  |  |  | Figure A2 |
| T1 | T2 | C | Time Taken | Managers |  | main | ✓ |  |  |  | 4% |  |  | Figure A2 |
| T1 | T2 | C | Earnings Per Minute | full sample |  | main | ✓ |  |  |  | 0.0194*** | 0.0061 | <0.01 | Table 10, col (1) EPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Earnings Per Minute | full sample |  | supporting |  |  |  |  | 0.0239*** | 0.0064 | *** | Table 10, col (2) EPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Earnings Per Minute | full sample |  | supporting |  |  |  |  | 13.97 |  |  | Figure 6 |
| T1 | T2 | C | Total Earnings Per Minute | full sample |  | main | ✓ |  |  |  | 0.0365*** | 0.0103 | <0.001 | Table 11, col (1) TEPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Total Earnings Per Minute | full sample |  | supporting |  |  |  |  | 0.0428*** | 0.0104 | *** | Table 11, col (2) TEPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Total Earnings Per Minute | full sample |  | supporting |  |  |  |  | 26.30 |  |  | Figure 7 |
| T1 | T2 | C | Time Taken | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0095** | 0.0041 | ** | Table 16, col (1) Log Time, row Months since Nov 2022 |
| T1 | T2 | C | Time Taken | Non-agentic tasks |  | supporting |  |  |  |  | -0.0092** | 0.0045 | ** | Table 16, col (2) Log Time, row Months since Nov 2022 |
| T1 | T2 | C | Time Taken | Non-agentic tasks |  | supporting |  |  |  |  | 10.7% |  | <0.05 | Figure 8 (p. 15), panel Non-agentic tasks |
| T1 | C |  | Time Taken | Agentic tasks |  | reference | ✓ |  | 7.2173 |  |  |  |  | Table 17, col (1) Log Time, row Months since Nov 2022 |
| T1 | T2 | C | Time Taken | Agentic tasks |  | main | ✓ |  |  |  | -0.0041 | 0.0053 |  | Table 17, col (1) Log Time, row Months since Nov 2022 |
| T1 | T2 | C | Time Taken | Agentic tasks |  | supporting |  |  |  |  | -0.0084 | 0.0061 |  | Table 17, col (2) Log Time, row Months since Nov 2022 |
| T1 | T2 | C | Time Taken | Agentic tasks |  | supporting |  |  |  |  | 4.8% |  |  | Figure 8 (p. 15), panel Agentic tasks |
| T1 | T2 | C | Earnings Per Minute | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0280*** | 0.0092 | *** | Table 20, col (1) EPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Earnings Per Minute | Non-agentic tasks |  | supporting |  |  |  |  | 0.0323*** | 0.0102 | *** | Table 20, col (2) EPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Earnings Per Minute | Non-agentic tasks |  | supporting |  |  |  |  | 20.40 |  |  | Figure 9, panel Non-agentic tasks |
| T1 | T2 | C | Earnings Per Minute | Agentic tasks |  | main | ✓ |  |  |  | 0.0070 | 0.0065 |  | Table 21, col (1) EPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Earnings Per Minute | Agentic tasks |  | supporting |  |  |  |  | 0.0108 | 0.0071 |  | Table 21, col (2) EPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Earnings Per Minute | Agentic tasks |  | supporting |  |  |  |  | 4.80 |  |  | Figure 9, panel Agentic tasks |
| T1 | T2 | C | Total Earnings Per Minute | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0541*** | 0.0155 | *** | Table 24, col (1) TEPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Total Earnings Per Minute | Non-agentic tasks |  | supporting |  |  |  |  | 0.0595*** | 0.0162 | *** | Table 24, col (2) TEPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Total Earnings Per Minute | Non-agentic tasks |  | supporting |  |  |  |  | 0.65 |  |  | Figure A7, panel Non-agentic tasks |
| T1 | T2 | C | Total Earnings Per Minute | Agentic tasks |  | main | ✓ |  |  |  | 0.0112 | 0.0118 |  | Table 25, col (1) TEPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Total Earnings Per Minute | Agentic tasks |  | supporting |  |  |  |  | 0.0177 | 0.0119 |  | Table 25, col (2) TEPM ($/min), row Months since Nov 2022 |
| T1 | T2 | C | Total Earnings Per Minute | Agentic tasks |  | supporting |  |  |  |  | 0.13 |  |  | Figure A7, panel Agentic tasks |
| T1 | T2 | C | Output Quality | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0320*** | 0.009 | *** | Table 28, col (1) Non-agentic, row Months since Nov 2022 |
| T1 | T2 | C | Output Quality | Agentic tasks |  | main | ✓ |  |  |  | 0.0042 | 0.0109 |  | Table 28, col (2) Agentic, row Months since Nov 2022 |
| T1 | C2 |  | Time Taken | full sample |  | reference |  |  | 8.1141 |  |  |  |  | Table 12, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | full sample |  | supporting |  |  |  |  | -0.0463 | 0.0635 |  | Table 12, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | full sample |  | main | ✓ |  |  |  | -0.0608 | 0.0593 | <0.31 | Table 12, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | full sample |  | robustness |  |  |  |  | 5.9 |  | 0.305 | Figure 8 (p. 17), row Annotation |
| T1 | C2 |  | Time Taken | Consultants |  | reference | ✓ |  | 5.5589 |  |  |  |  | Table 13, col (1) Consultants, row Log training compute |
| T1 | T2 | C2 | Time Taken | Consultants |  | main | ✓ |  |  |  | 0.0564 | 0.1301 |  | Table 13, col (1) Consultants, row Log training compute |
| T1 | C2 |  | Time Taken | Data Analysts |  | reference | ✓ |  | 9.3227 |  |  |  |  | Table 13, col (2) Data Analysts, row Log training compute |
| T1 | T2 | C2 | Time Taken | Data Analysts |  | main | ✓ |  |  |  | -0.0959 | 0.0909 |  | Table 13, col (2) Data Analysts, row Log training compute |
| T1 | C2 |  | Time Taken | Managers |  | reference | ✓ |  | 9.8636 |  |  |  |  | Table 13, col (3) Managers, row Log training compute |
| T1 | T2 | C2 | Time Taken | Managers |  | main | ✓ |  |  |  | -0.0963 | 0.0964 |  | Table 13, col (3) Managers, row Log training compute |
| T1 | C2 |  | Earnings Per Minute | full sample |  | reference |  |  | -1.443 |  |  |  |  | Table 14, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | full sample |  | supporting |  |  |  |  | 0.1152 | 0.1238 |  | Table 14, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | full sample |  | main | ✓ |  |  |  | 0.1213 | 0.1181 |  | Table 14, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | full sample |  | robustness |  |  |  |  | 7.20 |  |  | Figure A3, row Annotation |
| T1 | C2 |  | Total Earnings Per Minute | full sample |  | reference |  |  | -3.5457 |  |  |  |  | Table 15, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | full sample |  | supporting |  |  |  |  | 0.2288 | 0.2168 |  | Table 15, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | full sample |  | main | ✓ |  |  |  | 0.2211 | 0.2127 |  | Table 15, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | full sample |  | robustness |  |  |  |  | 13.20 |  |  | Figure A4, row Annotation |
| T1 | C2 |  | Time Taken | Non-agentic tasks |  | reference |  |  | 8.3546 |  |  |  |  | Table 18, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Non-agentic tasks |  | supporting |  |  |  |  | -0.0553 | 0.0804 |  | Table 18, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0097 | 0.0933 |  | Table 18, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Non-agentic tasks |  | robustness |  |  |  |  | 5.4 |  |  | Figure A5, row Non-agentic tasks |
| T1 | C2 |  | Time Taken | Agentic tasks |  | reference |  |  | 8.7038 |  |  |  |  | Table 19, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Agentic tasks |  | supporting |  |  |  |  | -0.0674 | 0.088 |  | Table 19, col (1) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Agentic tasks |  | main | ✓ |  |  |  | -0.0726 | 0.0931 |  | Table 19, col (2) Log Time, row Log training compute |
| T1 | T2 | C2 | Time Taken | Agentic tasks |  | robustness |  |  |  |  | 6.5 |  |  | Figure A5, row Agentic tasks |
| T1 | C2 |  | Earnings Per Minute | Non-agentic tasks |  | reference |  |  | -1.1943 |  |  |  |  | Table 22, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | Non-agentic tasks |  | supporting |  |  |  |  | 0.1122 | 0.1894 |  | Table 22, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0082 | 0.2048 |  | Table 22, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | Non-agentic tasks |  | robustness |  |  |  |  | 0.11 |  |  | Figure A6, row Non-agentic tasks |
| T1 | C2 |  | Earnings Per Minute | Agentic tasks |  | reference |  |  | -2.4216 |  |  |  |  | Table 23, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | Agentic tasks |  | supporting |  |  |  |  | 0.1320 | 0.1282 |  | Table 23, col (1) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | Agentic tasks |  | main | ✓ |  |  |  | 0.1353 | 0.1144 |  | Table 23, col (2) EPM ($/min), row Log training compute |
| T1 | T2 | C2 | Earnings Per Minute | Agentic tasks |  | robustness |  |  |  |  | 0.13 |  |  | Figure A6, row Agentic tasks |
| T1 | C2 |  | Total Earnings Per Minute | Non-agentic tasks |  | reference |  |  | -3.3331 |  |  |  |  | Table 26, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | Non-agentic tasks |  | supporting |  |  |  |  | 0.2205 | 0.3322 |  | Table 26, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | Non-agentic tasks |  | main | ✓ |  |  |  | 0.0707 | 0.3371 |  | Table 26, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | Non-agentic tasks |  | robustness |  |  |  |  | 0.22 |  |  | Figure A8, row Non-agentic tasks |
| T1 | C2 |  | Total Earnings Per Minute | Agentic tasks |  | reference |  |  | -3.9494 |  |  |  |  | Table 27, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | Agentic tasks |  | supporting |  |  |  |  | 0.2217 | 0.2485 |  | Table 27, col (1) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | Agentic tasks |  | main | ✓ |  |  |  | 0.1772 | 0.1947 |  | Table 27, col (2) TEPM ($/min), row Log training compute |
| T1 | T2 | C2 | Total Earnings Per Minute | Agentic tasks |  | robustness |  |  |  |  | 0.22 |  |  | Figure A8, row Agentic tasks |
| T1 | C2 |  | Output Quality | Non-agentic tasks |  | reference | ✓ |  | 4.839 |  |  |  |  | Table 29, col (1) Non-agentic, row Log training compute |
| T1 | T2 | C2 | Output Quality | Non-agentic tasks |  | main | ✓ |  |  |  | -0.0302 | 0.1549 | 0.85 | Table 29, col (1) Non-agentic, row Log training compute |
| T1 | T2 | C2 | Output Quality | Non-agentic tasks |  | robustness |  |  |  |  | -0.03 |  |  | Figure 13, row Annotation |
| T1 | C2 |  | Output Quality | Agentic tasks |  | reference | ✓ |  | 4.645 |  |  |  |  | Table 29, col (2) Agentic, row Log training compute |
| T1 | T2 | C2 | Output Quality | Agentic tasks |  | main | ✓ |  |  |  | -0.0151 | 0.1907 |  | Table 29, col (2) Agentic, row Log training compute |
| T2 | C2 |  | Output Quality | full sample |  | reference | ✓ |  | -8.342 |  |  |  |  | Table 30, col (1) Grade (0–7), row Log training compute |
| T2 | T2 | C2 | Output Quality | full sample |  | main | ✓ |  |  |  | 0.513*** |  | *** | Table 30, col (1) Grade (0–7), row Log training compute |
| T2 | T2 | C2 | Output Quality | full sample |  | robustness |  |  |  |  | 0.51 |  |  | Figure 12, row Annotation |

### Checks: 57 failing, 248 warnings

- **fail** `tasks[1].task_structure` quote_not_found: quote not found in the PDF text (p. 19): "grading them using the same expert rubric applied to human participants."
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 19): "grading them using the same expert rubric applied to human participants."
- **fail** `tasks[0].results[55].stats` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: Annotation: ≈$13.97/hour increase in earnings per year | raises the value of professional output by approximat"
- **fail** `tasks[0].results[55].effect` quote_not_found: quote not found in the PDF text (p. 13): "Figure 6: Annotation: ≈$13.97/hour increase in earnings per year | raises the value of professional output by approximat"
- **fail** `tasks[0].results[58].stats` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: Annotation: ≈$26.30/hour increase per year | or an effective hourly wage increase of approximately $26.30 per "
- **fail** `tasks[0].results[58].effect` quote_not_found: quote not found in the PDF text (p. 14): "Figure 7: Annotation: ≈$26.30/hour increase per year | or an effective hourly wage increase of approximately $26.30 per "
- **fail** `tasks[0].results[93].stats` quote_not_found: quote not found in the PDF text (p. 37): "Figure A3: Annotation: ≈$7.20/hour per 10x compute"
- **fail** `tasks[0].results[93].effect` quote_not_found: quote not found in the PDF text (p. 37): "Figure A3: Annotation: ≈$7.20/hour per 10x compute"
- **fail** `tasks[0].results[97].stats` quote_not_found: quote not found in the PDF text (p. 38): "Figure A4: Annotation: ≈$13.20/hour per 10x compute"
- **fail** `tasks[0].results[97].effect` quote_not_found: quote not found in the PDF text (p. 38): "Figure A4: Annotation: ≈$13.20/hour per 10x compute"
- **fail** `tasks[0].results[124].stats` quote_not_found: quote not found in the PDF text (p. 21): "Figure 13: Annotation: ≈ −0.03 grade points per 10x compute"
- **fail** `tasks[0].results[124].effect` quote_not_found: quote not found in the PDF text (p. 21): "Figure 13: Annotation: ≈ −0.03 grade points per 10x compute"
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 20): "Figure 12: Annotation: 0.51 point increase in grade per 10x compute"
- **fail** `tasks[1].results[2].effect` quote_not_found: quote not found in the PDF text (p. 20): "Figure 12: Annotation: 0.51 point increase in grade per 10x compute"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.686 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 3.319 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 0.727 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 1404.33 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.527 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 3.191 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 0.428 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 1420.52 does not appear in its quote
- **fail** `tasks[0].results[44].effect:se` number_not_in_quote: se = 0.0033 does not appear in its quote
- **fail** `tasks[0].results[45].effect:effect_value` number_not_in_quote: effect_value = -0.0071 does not appear in its quote
- **fail** `tasks[0].results[53].effect:effect_value` number_not_in_quote: effect_value = 0.0194 does not appear in its quote
- **fail** `tasks[0].results[54].effect:effect_value` number_not_in_quote: effect_value = 0.0239 does not appear in its quote
- **fail** `tasks[0].results[56].effect:effect_value` number_not_in_quote: effect_value = 0.0365 does not appear in its quote
- **fail** `tasks[0].results[56].effect:se` number_not_in_quote: se = 0.0103 does not appear in its quote
- **fail** `tasks[0].results[57].effect:effect_value` number_not_in_quote: effect_value = 0.0428 does not appear in its quote
- **fail** `tasks[0].results[59].effect:effect_value` number_not_in_quote: effect_value = -0.0095 does not appear in its quote
- **fail** `tasks[0].results[60].effect:effect_value` number_not_in_quote: effect_value = -0.0092 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 7.2173 does not appear in its quote
- **fail** `tasks[0].results[63].effect:effect_value` number_not_in_quote: effect_value = -0.0041 does not appear in its quote
- **fail** `tasks[0].results[64].effect:effect_value` number_not_in_quote: effect_value = -0.0084 does not appear in its quote
- **fail** `tasks[0].results[66].effect:effect_value` number_not_in_quote: effect_value = 0.028 does not appear in its quote
- **fail** `tasks[0].results[67].effect:effect_value` number_not_in_quote: effect_value = 0.0323 does not appear in its quote
- **fail** `tasks[0].results[69].effect:effect_value` number_not_in_quote: effect_value = 0.007 does not appear in its quote
- **fail** `tasks[0].results[70].effect:effect_value` number_not_in_quote: effect_value = 0.0108 does not appear in its quote
- **fail** `tasks[0].results[72].effect:effect_value` number_not_in_quote: effect_value = 0.0541 does not appear in its quote
- **fail** `tasks[0].results[73].effect:effect_value` number_not_in_quote: effect_value = 0.0595 does not appear in its quote
- **fail** `tasks[0].results[75].effect:effect_value` number_not_in_quote: effect_value = 0.0112 does not appear in its quote
- **fail** `tasks[0].results[76].effect:effect_value` number_not_in_quote: effect_value = 0.0177 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 8.1141 does not appear in its quote
- **fail** `tasks[0].results[84].stats:mean` number_not_in_quote: mean = 5.5589 does not appear in its quote
- **fail** `tasks[0].results[86].stats:mean` number_not_in_quote: mean = 9.3227 does not appear in its quote
- **fail** `tasks[0].results[88].stats:mean` number_not_in_quote: mean = 9.8636 does not appear in its quote
- **fail** `tasks[0].results[90].stats:mean` number_not_in_quote: mean = -1.443 does not appear in its quote
- **fail** `tasks[0].results[94].stats:mean` number_not_in_quote: mean = -3.5457 does not appear in its quote
- **fail** `tasks[0].results[98].stats:mean` number_not_in_quote: mean = 8.3546 does not appear in its quote
- **fail** `tasks[0].results[102].stats:mean` number_not_in_quote: mean = 8.7038 does not appear in its quote
- **fail** `tasks[0].results[106].stats:mean` number_not_in_quote: mean = -1.1943 does not appear in its quote
- **fail** `tasks[0].results[110].stats:mean` number_not_in_quote: mean = -2.4216 does not appear in its quote
- **fail** `tasks[0].results[114].stats:mean` number_not_in_quote: mean = -3.3331 does not appear in its quote
- **fail** `tasks[0].results[118].stats:mean` number_not_in_quote: mean = -3.9494 does not appear in its quote
- **fail** `tasks[0].results[122].stats:mean` number_not_in_quote: mean = 4.839 does not appear in its quote
- **fail** `tasks[0].results[125].stats:mean` number_not_in_quote: mean = 4.645 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = -8.342 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.164 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.171 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.169 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 437 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.307 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 116.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 124.56 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.215 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.332 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.222 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 479 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.344 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.392 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.606 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 152.54 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 437 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 235.77 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` n_not_in_quote: n_obs = 470 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 473 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.0034 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 477 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.0061 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 474 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.0064 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:n_obs` n_not_in_quote: n_obs = 477 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 474 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.0104 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 266 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.0041 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 264 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 0.0045 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 211 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.0053 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:n_obs` number_on_page_not_in_quote: n_obs = 210 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:se` number_on_page_not_in_quote: se = 0.0061 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:n_obs` number_on_page_not_in_quote: n_obs = 266 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 0.0092 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:n_obs` number_on_page_not_in_quote: n_obs = 264 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.0102 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 211 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 0.0065 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:n_obs` number_on_page_not_in_quote: n_obs = 210 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:se` number_on_page_not_in_quote: se = 0.0071 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:n_obs` number_on_page_not_in_quote: n_obs = 266 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:se` number_on_page_not_in_quote: se = 0.0155 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 4 of 4
- estimands: 44 in both runs, 0 only here, 0 only in r2
- estimates: 96 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 6/8, arms 44/48
- design cells over 0 runs and the primary: 63 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 500 by 2 of 3 readings; also 479 (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
