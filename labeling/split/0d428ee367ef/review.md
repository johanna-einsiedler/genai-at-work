# Split extraction, a trial — Agentic AI and Human-in-the-Loop Interventions: Field Experimental Evidence from Alibaba's Customer Service Operations (0d428ee367ef)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 126,204 input and 58,770 output tokens, about $0.96. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Customer service chats | Customer service workers handling and resolving online customer inquiries on Alibaba's Taobao e-commerce platform. | 647 customer service workers | p. 2 ✗ “Workers assigned to the treatment condition supervised AI-eligible chats and intervened when necessary, while continuing to resolve AI-ineligible chats themselves.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Workers fully handled all chats manually without the agentic AI system. | Control group workers | 345 | p. 8 ✓ “345 workers (53.3%) in the control group and 302 workers (46.7%) in the treatment group” | p. 3 ✓ “Workers in the control condition fully handled all chats throughout the study period.” |
| T1 | T1 |  |  | Treatment | Agentic AI system deployment where workers supervised AI-handled chats (and intervened if necessary) and fully handled AI-ineligible chats. | Treatment group workers | 302 | p. 8 ✓ “345 workers (53.3%) in the control group and 302 workers (46.7%) in the treatment group” | p. 8 ✓ “During this period, treated workers supervised AI-eligible chats while continuing to handle AI-ineligible chats themselves.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_duration | Chat Duration | log seconds | down | performance | duration | productivity_time | worker | Time elapsed between chat initiation and termination | p. 9 ✓ “Service speed is captured by chat duration, defined as the time elapsed between chat initiation and termination” |
| out_retrial | Retrial Rate | share | down | performance | error_count | productivity_quality | output | Indicator if customer contacts again within 7 days | p. 9 ✓ “Retrial is an indicator equal to one if the customer contacts the platform again regarding the same issue within seven days” |
| out_rating | Customer Rating | points | up | performance | rating | productivity_quality | recipient | 1 to 5 customer satisfaction scale after service | p. 9 ✓ “Rating is measured on a five-point scale, with five being the highest rating.” |
| out_concurrent | Concurrency | chats | neutral | behaviour |  | other | worker | Number of simultaneous chats handled by a worker | p. 10 ✓ “concurrency, defined as the number of simultaneous chats at the start of the focal session” |
| out_switch | Number of Chat Switch-Aways | count | neutral | behaviour |  | other | worker | Number of times a worker switched away from the focal chat | p. 3 ✓ “multitasking analyses show that treated workers switched away from these focal chats less frequently” |
| out_away | Total Away Time from Focal Chat | seconds | neutral | behaviour |  | other | worker | Total seconds spent away from the focal chat | p. 10 ✓ “total away time, defined as the total time the worker spends away from the focal chat interface” |
| out_share | Share of Away Time from Focal Chat | share | neutral | behaviour |  | other | worker | Proportion of active chat time spent on other simultaneous chats | p. 18 ✓ “devote a smaller share of chat time to other chats.” |
| out_response_rate | Rating Response Rate | share | neutral | behaviour |  | other | recipient | Share of customers who submit a rating after the chat | p. 9 ✓ “Rating response rates remain stable and comparable across treatment and control groups throughout the experiment (Figure A3, Online Appendix A).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_duration | full sample |  | ai_vs_no_ai |  | Table 2, Table A4 | In task_1, Treatment versus Control on Chat Duration, for full sample | p. 24 ✓ “Table 2. Total Effects on All Chats” |
| est_2 | T1 | T1 vs C | out_retrial | full sample |  | ai_vs_no_ai |  | Table 2, Table A4 | In task_1, Treatment versus Control on Retrial Rate, for full sample | p. 24 ✓ “Table 2. Total Effects on All Chats” |
| est_3 | T1 | T1 vs C | out_rating | full sample |  | ai_vs_no_ai |  | Table 2, Table A4 | In task_1, Treatment versus Control on Customer Rating, for full sample | p. 24 ✓ “Table 2. Total Effects on All Chats” |
| est_4 | T1 | T1 vs C | out_concurrent | full sample |  | ai_vs_no_ai |  | Table A2 | In task_1, Treatment versus Control on Concurrency, for full sample | p. 33 ✓ “Table A2. Effects on Concurrency” |
| est_5 | T1 | T1 vs C | out_response_rate | full sample |  | ai_vs_no_ai |  | Figure A3 | In task_1, Treatment versus Control on Rating Response Rate, for full sample | p. 9 ✓ “Rating response rates remain stable and comparable across treatment and control groups throughout the experiment (Figure A3, Online Appendix A).” |
| est_6 | T1 | T1 vs C | out_duration | AI-Eligible Chats |  | ai_vs_no_ai |  | Table 3, Table A4 | In task_1, Treatment versus Control on Chat Duration, for AI-Eligible Chats | p. 24 ✓ “Table 3. Direct Effects on AI-Eligible Chats” |
| est_7 | T1 | T1 vs C | out_retrial | AI-Eligible Chats |  | ai_vs_no_ai |  | Table 3, Table A4 | In task_1, Treatment versus Control on Retrial Rate, for AI-Eligible Chats | p. 24 ✓ “Table 3. Direct Effects on AI-Eligible Chats” |
| est_8 | T1 | T1 vs C | out_rating | AI-Eligible Chats |  | ai_vs_no_ai |  | Table 3, Table A4 | In task_1, Treatment versus Control on Customer Rating, for AI-Eligible Chats | p. 24 ✓ “Table 3. Direct Effects on AI-Eligible Chats” |
| est_9 | T1 | T1 vs C | out_concurrent | AI-Eligible Chats |  | ai_vs_no_ai |  | Table A2 | In task_1, Treatment versus Control on Concurrency, for AI-Eligible Chats | p. 33 ✓ “Table A2. Effects on Concurrency” |
| est_10 | T1 | T1 vs C | out_duration | AI-Ineligible Chats |  | ai_vs_no_ai |  | Table 4, Table A4 | In task_1, Treatment versus Control on Chat Duration, for AI-Ineligible Chats | p. 25 ✓ “Table 4. Spillover Effects on AI-Ineligible Chats” |
| est_11 | T1 | T1 vs C | out_retrial | AI-Ineligible Chats |  | ai_vs_no_ai |  | Table 4, Table A4 | In task_1, Treatment versus Control on Retrial Rate, for AI-Ineligible Chats | p. 25 ✓ “Table 4. Spillover Effects on AI-Ineligible Chats” |
| est_12 | T1 | T1 vs C | out_rating | AI-Ineligible Chats |  | ai_vs_no_ai |  | Table 4, Table A4 | In task_1, Treatment versus Control on Customer Rating, for AI-Ineligible Chats | p. 25 ✓ “Table 4. Spillover Effects on AI-Ineligible Chats” |
| est_13 | T1 | T1 vs C | out_concurrent | AI-Ineligible Chats |  | ai_vs_no_ai |  | Table A2 | In task_1, Treatment versus Control on Concurrency, for AI-Ineligible Chats | p. 33 ✓ “Table A2. Effects on Concurrency” |
| est_14 | T1 | T1 vs C | out_switch | AI-Ineligible Chats |  | ai_vs_no_ai |  | Table 7 | In task_1, Treatment versus Control on Number of Chat Switch-Aways, for AI-Ineligible Chats | p. 27 ✓ “Table 7. (Mechanism) AI-Ineligible Chats: Worker Multitasking Behavior” |
| est_15 | T1 | T1 vs C | out_away | AI-Ineligible Chats |  | ai_vs_no_ai |  | Table 7 | In task_1, Treatment versus Control on Total Away Time from Focal Chat, for AI-Ineligible Chats | p. 27 ✓ “Table 7. (Mechanism) AI-Ineligible Chats: Worker Multitasking Behavior” |
| est_16 | T1 | T1 vs C | out_share | AI-Ineligible Chats |  | ai_vs_no_ai |  | Table 7 | In task_1, Treatment versus Control on Share of Away Time from Focal Chat, for AI-Ineligible Chats | p. 27 ✓ “Table 7. (Mechanism) AI-Ineligible Chats: Worker Multitasking Behavior” |
| est_17 | T1 | T1 vs C | out_duration | Algorithm-Triggered Technical Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Chat Duration, for Algorithm-Triggered Technical Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel A. Algorithm-Triggered Technical Escalation” |
| est_18 | T1 | T1 vs C | out_retrial | Algorithm-Triggered Technical Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Retrial Rate, for Algorithm-Triggered Technical Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel A. Algorithm-Triggered Technical Escalation” |
| est_19 | T1 | T1 vs C | out_rating | Algorithm-Triggered Technical Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Customer Rating, for Algorithm-Triggered Technical Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel A. Algorithm-Triggered Technical Escalation” |
| est_20 | T1 | T1 vs C | out_duration | Algorithm-Triggered Emotional Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Chat Duration, for Algorithm-Triggered Emotional Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel B. Algorithm-Triggered Emotional Escalation” |
| est_21 | T1 | T1 vs C | out_retrial | Algorithm-Triggered Emotional Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Retrial Rate, for Algorithm-Triggered Emotional Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel B. Algorithm-Triggered Emotional Escalation” |
| est_22 | T1 | T1 vs C | out_rating | Algorithm-Triggered Emotional Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Customer Rating, for Algorithm-Triggered Emotional Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel B. Algorithm-Triggered Emotional Escalation” |
| est_23 | T1 | T1 vs C | out_duration | Human-Initiated Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Chat Duration, for Human-Initiated Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel C. Human-Initiated Escalation” |
| est_24 | T1 | T1 vs C | out_retrial | Human-Initiated Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Retrial Rate, for Human-Initiated Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel C. Human-Initiated Escalation” |
| est_25 | T1 | T1 vs C | out_rating | Human-Initiated Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Customer Rating, for Human-Initiated Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel C. Human-Initiated Escalation” |
| est_26 | T1 | T1 vs C | out_duration | No Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Chat Duration, for No Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel D. No Escalation” |
| est_27 | T1 | T1 vs C | out_retrial | No Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Retrial Rate, for No Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel D. No Escalation” |
| est_28 | T1 | T1 vs C | out_rating | No Escalation |  | ai_vs_no_ai |  | Table 5 | In task_1, Treatment versus Control on Customer Rating, for No Escalation | p. 25 ✓ “Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type... Panel D. No Escalation” |

## b. The exhibits as printed

### Table 1 (p. 24) — Table 1. Variable Definitions and Summary Statistics

Cells found on the page: 48/49 (table_cells).

| Variables | Definition | Obs. | Mean | SD |
|---|---|---|---|---|
| Worker Demographics |  |  |  |  |
| treat | 1 if the AI system was deployed for the worker, and 0 otherwise | 647 | 0.53 | 0.50 |
| age | worker age (years) | 647 | 34.12 | 6.86 |
| gender | 1 if male; 0 if female | 647 | 0.19 | 0.39 |
| tenure | years since the worker’s initial employment | 647 | 1.04 | 0.67 |
| Chat Characteristics |  |  |  |  |
| chat duration | time elapsed between chat initaition and termination (seconds) | 680,676 | 462.36 | 405.20 |
| if retrial | 1 if the customer contacted the platform again for the same issue within 7 days | 680,676 | 0.43 | 0.50 |
| customer rating | customer rating of a chat (scaled 1-5) | 115,243 | 3.57 | 1.77 |
| chat rounds | total number of back-and-forth message exchanges in a chat | 680,676 | 7.24 | 5.03 |
| total message count | total number of messages send to the customer in a chat | 680,676 | 13.82 | 8.34 |
| total word count | total number of words sent to the customer in a chat | 680,676 | 202.35 | 157.80 |
| avg response delay | average response delays to customer messages (seconds) | 680,676 | 14.76 | 8.23 |
| total response delay | cumulative response delays to customer messages (seconds) | 680,676 | 107.19 | 98.51 |
| concurrency | number of parallel chats a worker handles or supervises when starting a chat | 680,676 | 3.14 | 1.16 |
| total active time | total active time a worker spends on a chat (seconds) | 680,676 | 248.07 | 240.46 |
| total away time | total time a worker spends away from a chat (seconds) | 680,676 | 212.83 | 250.78 |

### Table 2 (p. 24) — Table 2. Total Effects on All Chats

Cells found on the page: 12/12 (table_cells).

|  | Service Speed ln(Chat Duration) (1) | Service Quality Retrial Rate (2) | Service Quality Customer Rating (3) |
|---|---|---|---|
| Treat | -0.032**** | 0.003 | 0.055 |
| Treat (SE) | (0.007) | (0.004) | (0.033) |
| Time-Variant Controls | Y | Y | Y |
| Worker Fixed Effects | Y | Y | Y |
| Calendar-Day Fixed Effects | Y | Y | Y |
| Observations | 15,172 | 15,172 | 14,467 |
| R-Squared | 0.436 | 0.099 | 0.218 |

*Notes:* * p<0.1; **p<0.05; ***p<0.01; ****p<0.001. Robust standard errors are clustered by workers.

### Table 3 (p. 24) — Table 3. Direct Effects on AI-Eligible Chats

Cells found on the page: 12/12 (table_cells).

|  | Service Speed ln(Chat Duration) (1) | Service Quality Retrial Rate (2) | Service Quality Customer Rating (3) |
|---|---|---|---|
| Treat | -0.168**** | 0.023 | -0.412**** |
| Treat (SE) | (0.032) | (0.015) | (0.114) |
| Time-Variant Controls | Y | Y | Y |
| Worker Fixed Effects | Y | Y | Y |
| Calendar-Day Fixed Effects | Y | Y | Y |
| Observations | 8,077 | 8,077 | 3,865 |
| R-Squared | 0.131 | 0.097 | 0.211 |

*Notes:* * p<0.1; **p<0.05; ***p<0.01; ****p<0.001. Robust standard errors are clustered by workers.

### Table 4 (p. 25) — Table 4. Spillover Effects on AI-Ineligible Chats

Cells found on the page: 12/12 (table_cells).

|  | Service Speed ln(Chat Duration) (1) | Service Quality Retrial Rate (2) | Service Quality Customer Rating (3) |
|---|---|---|---|
| Treat | -0.018** | 0.002 | 0.091*** |
| Treat (SE) | (0.007) | (0.004) | (0.033) |
| Time-Variant Controls | Y | Y | Y |
| Worker Fixed Effects | Y | Y | Y |
| Calendar-Day Fixed Effects | Y | Y | Y |
| Observations | 15,159 | 15,159 | 14,319 |
| R-Squared | 0.417 | 0.099 | 0.187 |

*Notes:* * p<0.1; **p<0.05; ***p<0.01; ****p<0.001. Robust standard errors are clustered by workers.

### Table 5 (p. 25) — Table 5. AI-Eligible Chats: Subsample Analysis by Escalation Type

Cells found on the page: 48/48 (table_cells).

**Panel Panel A. Algorithm-Triggered Technical Escalation**

**Panel A. Algorithm-Triggered Technical Escalation**
|  | Service Speed ln(Chat Duration) (1) | Service Quality Retrial Rate (2) | Service Quality Customer Rating (3) |
|---|---|---|---|
| Treat | 0.191**** | 0.004 | -0.007 |
| Treat (SE) | (0.017) | (0.009) | (0.089) |
| Customer Characteristics | Y | Y | Y |
| Worker Characteristics | Y | Y | Y |
| Chat Characteristics | Y | Y | Y |
| Observations | 9,758 | 9,758 | 1,667 |
| R-Squared | 0.087 | 0.036 | 0.144 |

**Panel Panel B. Algorithm-Triggered Emotional Escalation**

**Panel B. Algorithm-Triggered Emotional Escalation**
|  | Service Speed ln(Chat Duration) (1) | Service Quality Retrial Rate (2) | Service Quality Customer Rating (3) |
|---|---|---|---|
| Treat | 0.408**** | 0.060*** | -0.928**** |
| Treat (SE) | (0.035) | (0.021) | (0.176) |
| Customer Characteristics | Y | Y | Y |
| Worker Characteristics | Y | Y | Y |
| Chat Characteristics | Y | Y | Y |
| Observations | 1,908 | 1,908 | 446 |
| R-Squared | 0.170 | 0.049 | 0.177 |

**Panel Panel C. Human-Initiated Escalation**

**Panel C. Human-Initiated Escalation**
|  | Service Speed ln(Chat Duration) (1) | Service Quality Retrial Rate (2) | Service Quality Customer Rating (3) |
|---|---|---|---|
| Treat | 0.095*** | -0.032* | -0.524*** |
| Treat (SE) | (0.033) | (0.019) | (0.185) |
| Customer Characteristics | Y | Y | Y |
| Worker Characteristics | Y | Y | Y |
| Chat Characteristics | Y | Y | Y |
| Observations | 2,724 | 2,724 | 418 |
| R-Squared | 0.094 | 0.069 | 0.175 |

**Panel Panel D. No Escalation**

**Panel D. No Escalation**
|  | Service Speed ln(Chat Duration) (1) | Service Quality Retrial Rate (2) | Service Quality Customer Rating (3) |
|---|---|---|---|
| Treat | -0.646**** | -0.006 | -0.858**** |
| Treat (SE) | (0.021) | (0.009) | (0.093) |
| Customer Characteristics | Y | Y | Y |
| Worker Characteristics | Y | Y | Y |
| Chat Characteristics | Y | Y | Y |
| Observations | 7,748 | 7,748 | 1,208 |
| R-Squared | 0.156 | 0.033 | 0.153 |

*Notes:* Notes. *p<0.1; **p<0.05; ***p<0.01; ****p<0.001. Robust standard errors are clustered by workers. Treated AI-eligible chats are first classified by escalation type, and then matched to comparable control chats on customer, worker, and chat characteristics. Each panel reports results for the matched sample within the corresponding escalation type.

### Table 6 (p. 26) — Table 6. (Mechanism) AI-Eligible Chats: Post-Escalation Intervention Effort

Cells found on the page: 54/54 (table_cells).

**Panel Panel A. AI Eligible Chats: Post-Escalation Human Chat Process Characteristics**

**Panel A. AI Eligible Chats: Post-Escalation Human Chat Process Characteristics**
|  | N | Average Human Response Delay (1) | Human Chat Rounds (2) | Human Chat Rounds / Total Chat Rounds (3) | Human Messages (4) |
|---|---|---|---|---|---|
| Human-Initiated Escalation | 1362 | 18.663 | 5.421 | 0.601 | 9.907 |
| Human-Initiated Escalation (CI) |  | [17.812–19.514] | [5.153–5.690] | [0.587–0.616] | [9.487–10.328] |
| Algorithm-Triggered Technical Escalation | 4879 | 20.006 | 5.452 | 0.654 | 9.966 |
| Algorithm-Triggered Technical Escalation (CI) |  | [19.589–20.423] | [5.318–5.587] | [0.647–0.662] | [9.750–10.183] |
| Algorithm-Triggered Emotional Escalation | 954 | 20.965 | 5.135 | 0.433 | 8.907 |
| Algorithm-Triggered Emotional Escalation (CI) |  | [19.884–22.045] | [4.831–5.440] | [0.417–0.449] | [8.450–9.364] |

**Panel Panel B. AI Eligible Chats: Post-Escalation Human Chat Content Characteristics**

**Panel B. AI Eligible Chats: Post-Escalation Human Chat Content Characteristics**
|  | N | Empathy (1) | Information Seeking (2) | Solution Provision (3) | Proactivity (4) |
|---|---|---|---|---|---|
| Human-Initiated Escalation | 1362 | 1.692 | 1.602 | 1.857 | 0.566 |
| Human-Initiated Escalation (CI) |  | [1.664–1.719] | [1.567–1.636] | [1.825–1.890] | [0.538–0.593] |
| Algorithm-Triggered Technical Escalation | 4879 | 1.734 | 1.567 | 1.863 | 0.575 |
| Algorithm-Triggered Technical Escalation (CI) |  | [1.719–1.748] | [1.549–1.584] | [1.846–1.881] | [0.561–0.589] |
| Algorithm-Triggered Emotional Escalation | 954 | 1.709 | 1.474 | 1.713 | 0.444 |
| Algorithm-Triggered Emotional Escalation (CI) |  | [1.675–1.743] | [1.434–1.513] | [1.672–1.754] | [0.410–0.477] |

*Notes:* Notes. Reported values are sample means; values in brackets denote 95% confidence intervals. Panel A summarizes human workers’ chat process characteristics following intervention in AI-eligible chats, by escalation type. Panel B reports LLM-based measures of human workers’ chat content following intervention in AI-eligible chats, by escalation type.

### Table 7 (p. 27) — Table 7. (Mechanism) AI-Ineligible Chats: Worker Multitasking Behavior

Cells found on the page: 12/12 (table_cells).

|  | Number of Chat Switch-Aways (1) | Total Away Time from Focal Chat (2) | Share of Away Time from Focal Chat (3) |
|---|---|---|---|
| Treat | -0.150** | -5.995** | -0.008** |
| Treat (SE) | (0.060) | (2.502) | (0.003) |
| Time-Variant Controls | Y | Y | Y |
| Worker Fixed Effects | Y | Y | Y |
| Calendar-Day Fixed Effects | Y | Y | Y |
| Observations | 15,159 | 15,159 | 15,159 |
| R-Squared | 0.675 | 0.513 | 0.742 |

*Notes:* * p<0.1; **p<0.05; ***p<0.01; ****p<0.001. Robust standard errors are clustered by workers.

### Table A1 (p. 32) — Table A1. Balance Check

Cells found on the page: 60/60 (table_cells).

**Panel Worker Demographics**

**Worker Demographics**
|  | treatment | control | p-value |
|---|---|---|---|
| N | 302 | 345 |  |
| Age | 34.35 | 33.92 | 0.431 |
| Age (SE) | (6.89) | (6.85) |  |
| Gender | 0.18 | 0.19 | 0.684 |
| Gender (SE) | (0.38) | (0.39) |  |
| Tenure (year) | 0.99 | 1.02 | 0.525 |
| Tenure (year) (SE) | (0.62) | (0.63) |  |

**Panel Chat Characteristics**

**Chat Characteristics**
|  | treatment | control | p-value |
|---|---|---|---|
| N | 3320 | 3994 |  |
| Chat Duration | 481.51 | 479.31 | 0.420 |
| Chat Duration (SE) | (119.16) | (113.94) |  |
| Customer Rating | 3.54 | 3.57 | 0.173 |
| Customer Rating (SE) | (0.91) | (0.89) |  |
| Retrial Rate | 0.44 | 0.45 | 0.152 |
| Retrial Rate (SE) | (0.04) | (0.05) |  |
| Total Chat Rounds | 7.36 | 7.31 | 0.069 |
| Total Chat Rounds (SE) | (1.35) | (1.29) |  |
| Total Message Count | 13.84 | 13.94 | 0.146 |
| Total Message Count (SE) | (2.81) | (3.00) |  |
| Average Response Delay | 15.13 | 15.34 | 0.020 |
| Average Response Delay (SE) | (3.74) | (3.96) |  |
| Total Response Delay | 112.03 | 112.43 | 0.602 |
| Total Response Delay (SE) | (33.45) | (32.26) |  |
| Concurrency | 2.84 | 2.82 | 0.553 |
| Concurrency (SE) | (0.75) | (0.76) |  |
| Total Active Time | 284.39 | 282.84 | 0.236 |
| Total Active Time (SE) | (122.40) | (100.46) |  |
| Total Away Time | 200.90 | 200.07 | 0.644 |
| Total Away Time (SE) | (76.60) | (77.09) |  |
| Rating Response Rate | 0.17 | 0.17 | 0.159 |
| Rating Response Rate (SE) | (0.08) | (0.08) |  |

*Notes:* Notes. Worker demographics are evaluated at the worker level. Chat characteristics are evaluated at the worker-day level, where each observation corresponds to the set of chats handled by a given worker on a given day during the pretreatment period (August 1–14, 2024).

### Table A2 (p. 33) — Table A2. Effects on Concurrency

Cells found on the page: 12/12 (table_cells).

|  | All Chats (1) | AI-Eligible Chats (2) | AI-Ineligible Chats (3) |
|---|---|---|---|
| Treat | -0.005 | 0.004 | -0.003 |
| Treat (SE) | (0.018) | (0.031) | (0.019) |
| Time-Variant Controls | Y | Y | Y |
| Worker Fixed Effects | Y | Y | Y |
| Calendar-Day Fixed Effects | Y | Y | Y |
| Observations | 15,172 | 8,077 | 15,159 |
| R-Squared | 0.828 | 0.670 | 0.818 |

*Notes:* * p<0.1; **p<0.05; ***p<0.01; ****p<0.001. Robust standard errors are clustered by workers.

### Table A3 (p. 33) — Table A3. Distribution of Issue Categories: Pretreatment vs. Treatment Periods

Cells found on the page: 22/22 (table_cells).

| Issue Category | Pretreatment (%) | Treatment (%) |
|---|---|---|
| aftersales | 46.825 | 47.215 |
| shipping | 11.023 | 10.11 |
| risk | 7.846 | 7.603 |
| payment | 6.213 | 7.281 |
| promotion | 6.006 | 5.731 |
| longtail | 5.54 | 5.127 |
| complaint | 5.695 | 6.986 |
| logistics | 5.407 | 4.771 |
| membership | 1.644 | 1.403 |
| account | 1.285 | 1.191 |
| others | 2.517 | 2.582 |

### Table A4 (p. 33) — Table A4. Agent-Hour Level Treatment Effects on Service Performance

Cells found on the page: 36/36 (table_cells).

|  | AI-Ineligible Chats ln(Chat Duration) (1) | AI-Ineligible Chats Retrial Rate (2) | AI-Ineligible Chats Customer Rating (3) | AI-Eligible Chats ln(Chat Duration) (4) | AI-Eligible Chats Retrial Rate (5) | AI-Eligible Chats Customer Rating (6) | All Chats ln(Chat Duration) (7) | All Chats Retrial Rate (8) | All Chats Customer Rating (9) |
|---|---|---|---|---|---|---|---|---|---|
| Treat | -0.025**** | 0.002 | 0.022 | -0.140**** | 0.025** | -0.420**** | -0.014** | 0.000 | 0.058** |
| Treat (SE) | (0.007) | (0.004) | (0.028) | (0.027) | (0.012) | (0.105) | (0.007) | (0.004) | (0.028) |
| Time-Variant Controls | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| Worker Fixed Effects | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| Calendar-Day Fixed Effects | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| Observations | 96,577 | 95,677 | 61,908 | 22,898 | 22,898 | 5,939 | 95,641 | 95,641 | 59,855 |
| R-Squared | 0.112 | 0.023 | 0.059 | 0.058 | 0.036 | 0.137 | 0.110 | 0.023 | 0.047 |

*Notes:* * p<0.1; **p<0.05; ***p<0.01; ****p<0.001. Robust standard errors are clustered by workers.

### Table A5 (p. 34) — Table A5: Balance Check of Matched AI-Eligible Chats by Escalation Type

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. Customer Characteristics**

**Panel A. Customer Characteristics**
|  | Group | N | Number of Customer Chats | Customer Tenure (Years) | VIP Indicator | Initial Sentiment Score | Initial Urgency Score | First Message Word Count |
|---|---|---|---|---|---|---|---|---|
| No Escalation - Control | Control | 3874 | 2.500 | 7.210 | 0.280 | 1.660 | 1.520 | 8.540 |
| No Escalation - Treatment | Treatment | 3874 | 2.420 | 7.120 | 0.270 | 1.660 | 1.520 | 8.310 |
| No Escalation - p-value | p-value |  | 0.583 | 0.377 | 0.541 | 1.000 | 1.000 | 0.321 |
| Algorithm-Triggered Technical Escalation - Control | Control | 4879 | 2.880 | 7.940 | 0.280 | 1.840 | 1.650 | 12.950 |
| Algorithm-Triggered Technical Escalation - Treatment | Treatment | 4879 | 2.820 | 7.870 | 0.270 | 1.840 | 1.650 | 13.040 |
| Algorithm-Triggered Technical Escalation - p-value | p-value |  | 0.690 | 0.405 | 0.330 | 1.000 | 1.000 | 0.742 |
| Algorithm-Triggered Emotional Escalation - Control | Control | 954 | 2.940 | 7.800 | 0.320 | 1.670 | 1.500 | 10.500 |
| Algorithm-Triggered Emotional Escalation - Treatment | Treatment | 954 | 2.800 | 7.780 | 0.300 | 1.730 | 1.530 | 10.030 |
| Algorithm-Triggered Emotional Escalation - p-value | p-value |  | 0.686 | 0.890 | 0.399 | 0.101 | 0.184 | 0.540 |
| Human-Initiated Escalation - Control | Control | 1362 | 2.400 | 7.430 | 0.250 | 1.700 | 1.540 | 10.140 |
| Human-Initiated Escalation - Treatment | Treatment | 1362 | 2.850 | 7.480 | 0.250 | 1.700 | 1.550 | 10.120 |
| Human-Initiated Escalation - p-value | p-value |  | 0.123 | 0.747 | 0.860 | 1.000 | 0.942 | 0.974 |

**Panel Panel B. Worker Characteristics**

**Panel B. Worker Characteristics**
|  | Group | N | Chat Duration | Resolution Rate | Customer Rating | Concurrency | Agent Tenure (Years) |
|---|---|---|---|---|---|---|---|
| No Escalation - Control | Control | 3874 | 459.780 | 0.610 | 3.330 | 2.880 | 1.050 |
| No Escalation - Treatment | Treatment | 3874 | 462.290 | 0.610 | 3.340 | 2.910 | 1.050 |
| No Escalation - p-value | p-value |  | 0.132 | 0.599 | 0.190 | 0.105 | 0.927 |
| Algorithm-Triggered Technical Escalation - Control | Control | 4879 | 457.760 | 0.600 | 3.330 | 2.860 | 1.050 |
| Algorithm-Triggered Technical Escalation - Treatment | Treatment | 4879 | 459.870 | 0.600 | 3.330 | 2.860 | 1.030 |
| Algorithm-Triggered Technical Escalation - p-value | p-value |  | 0.102 | 0.706 | 0.549 | 0.897 | 0.131 |
| Algorithm-Triggered Emotional Escalation - Control | Control | 954 | 463.190 | 0.610 | 3.370 | 2.970 | 1.080 |
| Algorithm-Triggered Emotional Escalation - Treatment | Treatment | 954 | 464.560 | 0.610 | 3.370 | 2.960 | 1.070 |
| Algorithm-Triggered Emotional Escalation - p-value | p-value |  | 0.688 | 0.636 | 0.742 | 0.649 | 0.730 |
| Human-Initiated Escalation - Control | Control | 1362 | 465.650 | 0.590 | 3.330 | 2.650 | 1.050 |
| Human-Initiated Escalation - Treatment | Treatment | 1362 | 467.150 | 0.590 | 3.300 | 2.650 | 1.030 |
| Human-Initiated Escalation - p-value | p-value |  | 0.590 | 0.113 | 0.097 | 0.723 | 0.348 |

**Panel Panel C1. Issue Category (Part 1)**

**Panel C1. Issue Category (Part 1)**
|  | Group | N | Aftersales | Shipping | Risk | Payment | Promotion | Longtail |
|---|---|---|---|---|---|---|---|---|
| No Escalation - Control | Control | 3874 | 0.034 | 0.001 | 0.003 | 0.739 | 0.112 | 0.083 |
| No Escalation - Treatment | Treatment | 3874 | 0.030 | 0.002 | 0.002 | 0.734 | 0.111 | 0.097 |
| No Escalation - p-value | p-value |  | 0.304 | 0.206 | 0.637 | 0.588 | 0.885 | 0.039 |
| Algorithm-Triggered Technical Escalation - Control | Control | 4879 | 0.188 | 0.019 | 0.025 | 0.401 | 0.205 | 0.039 |
| Algorithm-Triggered Technical Escalation - Treatment | Treatment | 4879 | 0.195 | 0.020 | 0.021 | 0.409 | 0.206 | 0.035 |
| Algorithm-Triggered Technical Escalation - p-value | p-value |  | 0.396 | 0.941 | 0.198 | 0.421 | 0.880 | 0.237 |
| Algorithm-Triggered Emotional Escalation - Control | Control | 954 | 0.103 | 0.011 | 0.025 | 0.566 | 0.116 | 0.025 |
| Algorithm-Triggered Emotional Escalation - Treatment | Treatment | 954 | 0.108 | 0.009 | 0.036 | 0.582 | 0.113 | 0.020 |
| Algorithm-Triggered Emotional Escalation - p-value | p-value |  | 0.709 | 0.818 | 0.182 | 0.487 | 0.829 | 0.441 |
| Human-Initiated Escalation - Control | Control | 1362 | 0.164 | 0.019 | 0.024 | 0.554 | 0.098 | 0.022 |
| Human-Initiated Escalation - Treatment | Treatment | 1362 | 0.150 | 0.020 | 0.027 | 0.539 | 0.110 | 0.027 |
| Human-Initiated Escalation - p-value | p-value |  | 0.317 | 0.890 | 0.542 | 0.419 | 0.316 | 0.287 |

**Panel Panel C2. Issue Category (Part 2)**

**Panel C2. Issue Category (Part 2)**
|  | Group | N | Complaint | Logistics | Membership | Account | Others |
|---|---|---|---|---|---|---|---|
| No Escalation - Control | Control | 3874 | 0.004 | 0.002 | 0.000 | 0.008 | 0.013 |
| No Escalation - Treatment | Treatment | 3874 | 0.003 | 0.002 | 0.000 | 0.008 | 0.011 |
| No Escalation - p-value | p-value |  | 0.352 | 0.808 | 1.000 | 0.795 | 0.465 |
| Algorithm-Triggered Technical Escalation - Control | Control | 4879 | 0.036 | 0.010 | 0.012 | 0.024 | 0.041 |
| Algorithm-Triggered Technical Escalation - Treatment | Treatment | 4879 | 0.036 | 0.011 | 0.008 | 0.024 | 0.037 |
| Algorithm-Triggered Technical Escalation - p-value | p-value |  | 0.870 | 0.762 | 0.086 | 0.894 | 0.229 |
| Algorithm-Triggered Emotional Escalation - Control | Control | 954 | 0.046 | 0.007 | 0.022 | 0.022 | 0.057 |
| Algorithm-Triggered Emotional Escalation - Treatment | Treatment | 954 | 0.045 | 0.004 | 0.016 | 0.024 | 0.043 |
| Algorithm-Triggered Emotional Escalation - p-value | p-value |  | 0.913 | 0.364 | 0.313 | 0.760 | 0.171 |
| Human-Initiated Escalation - Control | Control | 1362 | 0.032 | 0.004 | 0.009 | 0.029 | 0.046 |
| Human-Initiated Escalation - Treatment | Treatment | 1362 | 0.033 | 0.005 | 0.009 | 0.034 | 0.046 |
| Human-Initiated Escalation - p-value | p-value |  | 0.914 | 0.563 | 1.000 | 0.440 | 0.927 |

*Notes:* Notes . Number of customer chats are computed from 2024.1 to 2024.7.

### Table D1 (p. 41) — Table D1: Human Validation Results for LLM-Based Annotations

Cells found on the page: 35/35 (table_cells).

| Variable | Raw Sample Size | Validation Sample Size | Label Range | Percentage Agreement | Kappa Score |
|---|---|---|---|---|---|
| Empathy | 7,541 | 500 | 1-3 | 94.99% | 0.88 |
| Information Seeking | 7,541 | 500 | 1-3 | 92.18% | 0.86 |
| Solution Provision | 7,541 | 500 | 1-3 | 93.39% | 0.87 |
| Proactivity | 7,541 | 500 | 0-1 | 94.99% | 0.90 |
| Initial Sentiment | 27,469 | 500 | 1-5 | 91.09% | 0.84 |
| Initial Urgency | 27,469 | 500 | 1-3 | 100% | 1.00 |
| Customer Sentiment | 11,507 | 500 | 1-5 | 87.39% | 0.82 |

### Table D2 (p. 42) — Table D2: Illustrative Cases of Disagreement Between Human Annotators and LLM

Cells found on the page: 5/5 (table_cells).

| Type of Error | Example | Reason |
|---|---|---|
| Absence of Context | LLM Input: {Customer: I can use this payment function for my first order, but why can I not use this function for my following orders?} LLM Output: {Initial Sentiment: 2, Initial Urgency: 1} Human Output: {Initial Sentiment: 1, Initial Urgency: 1} | Because LLM was not provided with the full interaction history, it over-interprets mild inquiries as negative sentiment, whereas human annotators, drawing on broader operational experience, recognize it as a neutral, factual question. |
| Data Integrity & Observability | LLM Input: {Round:2, Customer content: {I can’t pay my order!}, Agent content: {Dear, what’s the prompt of this error?}, Round:3, Customer content: {The prompt says that my account is under risk.}, Agent content: {Please upload the screen shot to me, dear.}, Round: 4, Customer content: {<screen shot>}, Agent content: {Dear, please click the reason to find solutions.}, Round: 5, Customer content: {I cannot solve this question following the solutions, my problem is different with these examples}, Agent content: {Missing},….} LLM Output: {Empathy: 1, Information Seeking: 2, Solution Provision:1, Proactivity: 0} Human Output: {Empathy: 1, Information Seeking: 2, Solution Provision:1, Proactivity: 1} | Information Asymmetry: Incomplete chat logs (e.g., missing screenshots or omitted agent responses) lead to systematic measurement bias. The LLM fails to infer latent agent effort from context, whereas human experts can utilize domain knowledge to recognize that a proactivity score of "1" is warranted despite the missing record. |
| Implict Sentiment | LLM Input: {Customer: Hello, why can I not use the red envelopes?} LLM Output: {Initial Sentiment: 1, Initial Urgency: 1} Human Output: {Initial Sentiment: 2, Initial Urgency: 1} | The LLM exhibits a literal bias; the initial greeting ("Hello") misleads the model into classifying the sentiment as entirely neutral (Sentiment 1). However, human annotators, drawing on domain experience, recognize that inquiries about failed promotions ("red envelopes") inherently involve service friction and typically induce a mild sense of frustration or failure (Sentiment 2). |

### Figure 1 (p. 7) — Figure 1: Customer Service Process with the Agentic AI System

Diagram showing the customer service process workflow.

### Figure 2 (p. 8) — Figure 2: Experiment Timeline

Diagram showing the timeline of the experiment.

| label | value |
|---|---|
| Pretreatment Period (days) | 14 |
| Treatment Period (days) | 17 |

Numbers found on the page: 2/2.

### Figure A1 (p. 28) — Figure A1. Distribution of Worker Tenure at the Time of Experiment

Chart displaying the distribution of worker tenure.

### Figure A2 (p. 29) — Figure A2: Service Performance Measures for a Hypothetical Chat Session

Diagram illustrating service performance measures.

### Figure A3 (p. 30) — Figure A3: Average Daily Rating Response Rates for Treated vs. Control Workers

Chart plotting average daily rating response rates over time.

### Figure A4 (p. 30) — Figure A4: Pretreatment Distribution of Ratings for Treated vs. Control Workers

Histogram comparing pretreatment rating distributions.

### Figure A5 (p. 31) — Figure A5: Density of Chat Escalations Over Chat Progress

Kernel density plot of chat escalations over chat progress.

### Figure A6 (p. 31) — Figure A6: Customer Negative Sentiment Over Chat Progress by Escalation Type

Line charts showing customer negative sentiment trajectories.

### Figure B1 (p. 35) — Figure B1. Architecture of the Agentic AI System

Diagram of the AI system architecture.

### Figure D1 (p. 39) — Figure D1: An Example of LLM-Based Variable Construction from Chat Transcripts

Diagram showing an example of variable construction from dialogue.

### Numbers stated in the text

- p. 2 ✓ “In a recent survey of senior executives at leading companies, 35% of respondents reported having adopted AI agents by 2023, and another 44% indicated plans to deploy them in the near term (Ransbotham et al. 2025).” — AI adoption rates.
- p. 2 ✓ “We examine these questions using a randomized field experiment conducted on Alibaba’s e-commerce platform, Taobao.com, in August 2024, involving 647 customer service workers and 680,676 service chats.” — Sample size of the experiment.
- p. 6 ✓ “By 2024, this system employed approximately 38,000 service workers and served more than 380 million daily active users, handling up to one million chats per day during major promotional events.” — Alibaba customer support scale.
- p. 7 ✓ “At the time of the experiment, AI-eligible chats accounted for less than 10 percent of total chat volume.” — Share of AI-eligible chats.
- p. 8 ✓ “The experiment involved 647 randomly selected customer service workers and generated 680,676 online service chats during the study period.” — Sample size of the experiment.
- p. 8 ✓ “Workers were randomly assigned to treatment based on their employee ID, resulting in 345 workers (53.3%) in the control group and 302 workers (46.7%) in the treatment group.” — Treatment assignment split.
- p. 8 ✓ “The first 14 days, from August 1 to August 14, 2024, constitute the pretreatment period, during which the agentic AI system was not yet deployed and all service chats were handled by human workers.” — Pretreatment period length.
- p. 8 ✓ “The following 17 days, from August 15 to August 31, 2024, constitute the treatment period, during which the agentic AI system was deployed exclusively for workers in the treatment group.” — Treatment period length.
- p. 9 ✓ “Merging these sources yields a chat-level dataset of 680,676 chats, of which 115,243 include customer ratings.” — Dataset size and ratings availability.
- p. 9 ✓ “The average worker tenure is 12.5 months, and 19 percent of workers are male.” — Worker demographics.
- p. 9 ✓ “Service speed is captured by chat duration, defined as the time elapsed between chat initiation and termination; the average chat lasts 462.36 seconds.” — Average chat duration.
- p. 9 ✓ “In our sample, 17% of chats received a rating with an average score of 3.57.” — Rating response rate and average score.
- p. 9 ✓ “Retrial is an indicator equal to one if the customer contacts the platform again regarding the same issue within seven days; 43% of chats result in a retrial.” — Retrial rate.
- p. 9 ✓ “On average, each chat involves 7.24 rounds, 13.82 messages” — Average chat volume metrics.
- p. 10 ✓ “Across all chats, the average response delay is 14.76 seconds, and the cumulative delay is 107.19 seconds.” — Average response delays.
- p. 10 ✓ “On average, workers handle 3.14 concurrent chats, with 248.07 seconds of active time per chat and 212.83 seconds of time away from the focal chat.” — Multitasking metrics.
- p. 10 ✓ “The all -chats panel includes observations for all chats handled or supervised by a worker on a given day and serves as” — Main sample size.
- p. 11 ✓ “The AI-eligible panel aggregates observations using only chats classified as AI-eligible (39,432 chats, 5.8 percent of the main sample), whereas the AI-ineligible panel aggregates observations using only chats classified as AI-ineligible (641,244 chats, 94.2 percent of the main sample).” — Breakdown of AI-eligible and ineligible chats.
- p. 12 ✓ “Table 2 shows that the deployment of agentic AI improves service speed at the aggregate level, with average chat duration declining by 3.2 percent (p < 0.001).” — Effect on chat duration.
- p. 12 ✓ “As shown in Table 3 Column (1), average chat duration declines by 16.8 percent in AI-eligible chats (p < 0.001).” — Effect on AI-eligible chat duration.
- p. 12 ✓ “Table 4 Column (1) shows that average chat duration also declines by 1.8 percent in AI-ineligible chats (p < 0.05).” — Effect on AI-ineligible chat duration.
- p. 13 ✓ “For AI-eligible chats, Table 3 Column (3) shows that customer ratings decline by 0.412 points relative to those of control workers (p < 0.001).” — Effect on customer ratings in AI-eligible chats.
- p. 13 ✓ “For AI-ineligible chats, by contrast, Table 4 Column (3) shows that treated workers receive customer ratings that are 0.091 points higher than those of control workers (p < 0.01).” — Effect on customer ratings in AI-ineligible chats.
- p. 13 ✓ “To answer this question, we examine the 11,069 AI-eligible chats handled by the agentic AI system under the supervision of human workers and classify them by escalation type.” — Sample of AI-eligible chats with supervision.
- p. 13 ✓ “1) Algorithm-triggered technical escalations account for 4,879 chats, or 44.1 percent of the sample.” — Share of technical escalations.
- p. 13 ✓ “2) Algorithm-triggered emotional escalations account for 954 chats, or 8.6 percent of the sample.” — Share of emotional escalations.
- p. 14 ✓ “3) Human-initiated escalations account for 1,362 chats, or 12.3 percent of the sample.” — Share of human-initiated escalations.
- p. 14 ✓ “4) The remaining 3,874 chats, or 35.0 percent of the sample, involve no escalation and are resolved entirely by the agentic AI system.” — Share of non-escalated chats.
- p. 14 ✓ “Relative to comparable chats handled entirely by human workers in the control condition, chat duration increases by 19.1 percent (p < 0.001).” — Effect of technical escalation on duration.
- p. 14 ✗ “Relative to comparable chats handled entirely by human workers in the control condition, chat duration increases by 40.8 percent (p < 0.001), the retrial rate rises by 6 percentage points (p < 0.01), and customer ratings decline by 0.928 points (p < 0.001).” — Effect of emotional escalation on outcomes.
- p. 15 ✓ “Relative to chats handled entirely by human workers in the control condition, chat duration increases by 9.5 percent (p < 0.01), which is smaller than in either type of algorithm-triggered escalations.” — Effect of human-initiated escalation on duration.
- p. 15 ✓ “The retrial rate declines by 3.2 percentage points (p < 0.1), and although customer ratings still fall, the decline of 0.524 points (p < 0.01) is substantially smaller than in emotionally escalated chats.” — Effect of human-initiated escalation on quality.
- p. 15 ✓ “These chats exhibit the largest gain in service speed, with chat duration declining by 64.6 percent (p < 0.001).” — Effect of agentic AI with no escalation on speed.
- p. 15 ✓ “However, they also experience a substantial drop in customer ratings of 0.858 points (p < 0.001), which lies between the larger decline for emotional escalations and the smaller decline for human-initiated escalations.” — Effect of agentic AI with no escalation on ratings.
- p. 19 ✓ “To assess the robustness of the final prompts, we conducted a replication test by randomly sampling 500 chats for each use case and repeating the evaluation procedure 10 times with the same LLM and identical hyperparameter settings.” — LLM prompt replication test sample.
- p. 19 ✓ “From a population of 7,541 chats, we drew a random sample of 500 for manual annotation, exceeding the minimum sample size required for a 95 percent confidence level and a 5 percent margin of error.” — Manual annotation sample.
- p. 19 ✓ “Comparing these human labels with the LLM outputs, we find high agreement across all outcome variables: accuracy exceeds 0.85 and Cohen’s Kappa exceeds 0.8.” — Validation accuracy.

## c. The estimates mapped to the estimands

### est_1 — In task_1, Treatment versus Control on Chat Duration, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_main | main | Table 2, col Service Speed ln(Chat Duration) (1), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects; dependent variable is ln(Chat Duration). |  | 479.31 |  |  |  |  | 15172 | -0.032**** | -0.032 | regression_coefficient | log_points | 0.007 |  |  | **** |  | workers | p. 24 ✓ “Treat \| -0.032**** \| 0.003 \| 0.055 \|” | p. 12 ✓ “Table 2 shows that the deployment of agentic AI improves service speed at the aggregate level, with average chat duration declining by 3.2 percent (p < 0.001).” |
| est_1_rob | robustness | Table A4, col All Chats ln(Chat Duration) (7), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 479.31 |  |  |  |  | 95641 | -0.014** | -0.014 | regression_coefficient | log_points | 0.007 |  |  | ** |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_1_main is the main estimate:* Main text table and explicitly discussed as the main aggregate effect on speed.

### est_2 — In task_1, Treatment versus Control on Retrial Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_main | main | Table 2, col Service Quality Retrial Rate (2), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects; outcome is a 0/1 indicator, effect is a proportion difference. |  | 0.45 |  |  |  |  | 15172 | 0.003 | 0.003 | regression_coefficient | proportion | 0.004 |  |  |  |  | workers | p. 24 ✓ “Treat \| -0.032**** \| 0.003 \| 0.055 \|” |  |
| est_2_rob | robustness | Table A4, col All Chats Retrial Rate (8), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 0.45 |  |  |  |  | 95641 | 0.000 | 0.0 | regression_coefficient | proportion | 0.004 |  |  |  |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_2_main is the main estimate:* Main text table for the aggregate effect.

### est_3 — In task_1, Treatment versus Control on Customer Rating, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_main | main | Table 2, col Service Quality Customer Rating (3), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 3.57 |  |  |  |  | 14467 | 0.055 | 0.055 | regression_coefficient | points | 0.033 |  |  |  |  | workers | p. 24 ✓ “Treat \| -0.032**** \| 0.003 \| 0.055 \|” |  |
| est_3_rob | robustness | Table A4, col All Chats Customer Rating (9), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 3.57 |  |  |  |  | 59855 | 0.058** | 0.058 | regression_coefficient | points | 0.028 |  |  | ** |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_3_main is the main estimate:* Main text table for the aggregate effect.

### est_4 — In task_1, Treatment versus Control on Concurrency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_main | main | Table A2, col All Chats (1), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 2.82 |  |  |  |  | 15172 | -0.005 | -0.005 | regression_coefficient | chats | 0.018 |  |  |  |  | workers | p. 33 ✓ “Treat \| -0.005 \| 0.004 \| -0.003 \|” |  |

*Why est_4_main is the main estimate:* The single estimate reported for this outcome and sample.

### est_5 — In task_1, Treatment versus Control on Rating Response Rate, for full sample

*No estimate mapped.*

### est_6 — In task_1, Treatment versus Control on Chat Duration, for AI-Eligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_main | main | Table 3, col Service Speed ln(Chat Duration) (1), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects; dependent variable is ln(Chat Duration). |  | 479.31 |  |  |  |  | 8077 | -0.168**** | -0.168 | regression_coefficient | log_points | 0.032 |  |  | **** |  | workers | p. 24 ✓ “Treat \| -0.168**** \| 0.023 \| -0.412**** \|” | p. 12 ✓ “As shown in Table 3 Column (1), average chat duration declines by 16.8 percent in AI-eligible chats (p < 0.001).” |
| est_6_rob | robustness | Table A4, col AI-Eligible Chats ln(Chat Duration) (4), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 479.31 |  |  |  |  | 22898 | -0.140**** | -0.14 | regression_coefficient | log_points | 0.027 |  |  | **** |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_6_main is the main estimate:* Main text table explicitly discussed as the primary effect on AI-eligible chats.

### est_7 — In task_1, Treatment versus Control on Retrial Rate, for AI-Eligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_main | main | Table 3, col Service Quality Retrial Rate (2), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects; outcome is a 0/1 indicator. |  | 0.45 |  |  |  |  | 8077 | 0.023 | 0.023 | regression_coefficient | proportion | 0.015 |  |  |  |  | workers | p. 24 ✓ “Treat \| -0.168**** \| 0.023 \| -0.412**** \|” |  |
| est_7_rob | robustness | Table A4, col AI-Eligible Chats Retrial Rate (5), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 0.45 |  |  |  |  | 22898 | 0.025** | 0.025 | regression_coefficient | proportion | 0.012 |  |  | ** |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_7_main is the main estimate:* Main text table for the direct effect.

### est_8 — In task_1, Treatment versus Control on Customer Rating, for AI-Eligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_main | main | Table 3, col Service Quality Customer Rating (3), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 3.57 |  |  |  |  | 3865 | -0.412**** | -0.412 | regression_coefficient | points | 0.114 |  |  | **** |  | workers | p. 24 ✓ “Treat \| -0.168**** \| 0.023 \| -0.412**** \|” | p. 13 ✓ “For AI-eligible chats, Table 3 Column (3) shows that customer ratings decline by 0.412 points relative to those of control workers (p < 0.001).” |
| est_8_rob | robustness | Table A4, col AI-Eligible Chats Customer Rating (6), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 3.57 |  |  |  |  | 5939 | -0.420**** | -0.42 | regression_coefficient | points | 0.105 |  |  | **** |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_8_main is the main estimate:* Main text table explicitly discussed as the primary effect on AI-eligible chats.

### est_9 — In task_1, Treatment versus Control on Concurrency, for AI-Eligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_main | main | Table A2, col AI-Eligible Chats (2), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 2.82 |  |  |  |  | 8077 | 0.004 | 0.004 | regression_coefficient | chats | 0.031 |  |  |  |  | workers | p. 33 ✓ “Treat \| -0.005 \| 0.004 \| -0.003 \|” |  |

*Why est_9_main is the main estimate:* The single estimate reported for this outcome and sample.

### est_10 — In task_1, Treatment versus Control on Chat Duration, for AI-Ineligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_main | main | Table 4, col Service Speed ln(Chat Duration) (1), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects; dependent variable is ln(Chat Duration). |  | 479.31 |  |  |  |  | 15159 | -0.018** | -0.018 | regression_coefficient | log_points | 0.007 |  |  | ** |  | workers | p. 25 ✓ “Treat \| -0.018** \| 0.002 \| 0.091*** \|” | p. 12 ✓ “Table 4 Column (1) shows that average chat duration also declines by 1.8 percent in AI-ineligible chats (p < 0.05).” |
| est_10_rob | robustness | Table A4, col AI-Ineligible Chats ln(Chat Duration) (1), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 479.31 |  |  |  |  | 96577 | -0.025**** | -0.025 | regression_coefficient | log_points | 0.007 |  |  | **** |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_10_main is the main estimate:* Main text table explicitly discussed as the primary effect on AI-ineligible chats.

### est_11 — In task_1, Treatment versus Control on Retrial Rate, for AI-Ineligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_main | main | Table 4, col Service Quality Retrial Rate (2), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects; outcome is a 0/1 indicator. |  | 0.45 |  |  |  |  | 15159 | 0.002 | 0.002 | regression_coefficient | proportion | 0.004 |  |  |  |  | workers | p. 25 ✓ “Treat \| -0.018** \| 0.002 \| 0.091*** \|” |  |
| est_11_rob | robustness | Table A4, col AI-Ineligible Chats Retrial Rate (2), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 0.45 |  |  |  |  | 95677 | 0.002 | 0.002 | regression_coefficient | proportion | 0.004 |  |  |  |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_11_main is the main estimate:* Main text table for the spillover effect.

### est_12 — In task_1, Treatment versus Control on Customer Rating, for AI-Ineligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_main | main | Table 4, col Service Quality Customer Rating (3), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 3.57 |  |  |  |  | 14319 | 0.091*** | 0.091 | regression_coefficient | points | 0.033 |  |  | *** |  | workers | p. 25 ✓ “Treat \| -0.018** \| 0.002 \| 0.091*** \|” | p. 13 ✓ “For AI-ineligible chats, by contrast, Table 4 Column (3) shows that treated workers receive customer ratings that are 0.091 points higher than those of control workers (p < 0.01).” |
| est_12_rob | robustness | Table A4, col AI-Ineligible Chats Customer Rating (3), row Treat | Difference-in-differences, agent-hour level, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 3.57 |  |  |  |  | 61908 | 0.022 | 0.022 | regression_coefficient | points | 0.028 |  |  |  |  | workers | p. 33 ✓ “Treat \| -0.025**** \| 0.002 \| 0.022 \| -0.140**** \| 0.025** \| -0.420**** \| -0.014** \| 0.000 \| 0.058** \|” |  |

*Why est_12_main is the main estimate:* Main text table explicitly discussed as the primary effect on AI-ineligible chats.

### est_13 — In task_1, Treatment versus Control on Concurrency, for AI-Ineligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_main | main | Table A2, col AI-Ineligible Chats (3), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 2.82 |  |  |  |  | 15159 | -0.003 | -0.003 | regression_coefficient | chats | 0.019 |  |  |  |  | workers | p. 33 ✓ “Treat \| -0.005 \| 0.004 \| -0.003 \|” |  |

*Why est_13_main is the main estimate:* The single estimate reported for this outcome and sample.

### est_14 — In task_1, Treatment versus Control on Number of Chat Switch-Aways, for AI-Ineligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_main | main | Table 7, col Number of Chat Switch-Aways (1), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  |  |  |  |  |  | 15159 | -0.150** | -0.15 | regression_coefficient | count | 0.06 |  |  | ** |  | workers | p. 27 ✓ “Treat \| -0.150** \| -5.995** \| -0.008** \|” |  |

*Why est_14_main is the main estimate:* The single estimate reported for this outcome and sample.

### est_15 — In task_1, Treatment versus Control on Total Away Time from Focal Chat, for AI-Ineligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_main | main | Table 7, col Total Away Time from Focal Chat (2), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  | 200.07 |  |  |  |  | 15159 | -5.995** | -5.995 | regression_coefficient | seconds | 2.502 |  |  | ** |  | workers | p. 27 ✓ “Treat \| -0.150** \| -5.995** \| -0.008** \|” |  |

*Why est_15_main is the main estimate:* The single estimate reported for this outcome and sample.

### est_16 — In task_1, Treatment versus Control on Share of Away Time from Focal Chat, for AI-Ineligible Chats

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_main | main | Table 7, col Share of Away Time from Focal Chat (3), row Treat | Difference-in-differences, with time-variant controls, worker fixed effects, and calendar-day fixed effects. |  |  |  |  |  |  | 15159 | -0.008** | -0.008 | regression_coefficient | proportion | 0.003 |  |  | ** |  | workers | p. 27 ✓ “Treat \| -0.150** \| -5.995** \| -0.008** \|” |  |

*Why est_16_main is the main estimate:* The single estimate reported for this outcome and sample.

### est_17 — In task_1, Treatment versus Control on Chat Duration, for Algorithm-Triggered Technical Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_main | main | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Speed ln(Chat Duration) (1), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; dependent variable is ln(Chat Duration). |  | 457.76 |  |  |  |  | 9758 | 0.191**** | 0.191 | regression_coefficient | log_points | 0.017 |  |  | **** |  | workers | p. 25 ✓ “Treat \| 0.191**** \| 0.004 \| -0.007 \|” | p. 14 ✓ “Relative to comparable chats handled entirely by human workers in the control condition, chat duration increases by 19.1 percent (p < 0.001).” |

*Why est_17_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_18 — In task_1, Treatment versus Control on Retrial Rate, for Algorithm-Triggered Technical Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_main | main | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Quality Retrial Rate (2), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; outcome is a 0/1 indicator. |  |  |  |  |  |  | 9758 | 0.004 | 0.004 | regression_coefficient | proportion | 0.009 |  |  |  |  | workers | p. 25 ✓ “Treat \| 0.191**** \| 0.004 \| -0.007 \|” |  |

*Why est_18_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_19 — In task_1, Treatment versus Control on Customer Rating, for Algorithm-Triggered Technical Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_main | main | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Quality Customer Rating (3), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics. |  | 3.33 |  |  |  |  | 1667 | -0.007 | -0.007 | regression_coefficient | points | 0.089 |  |  |  |  | workers | p. 25 ✓ “Treat \| 0.191**** \| 0.004 \| -0.007 \|” |  |

*Why est_19_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_20 — In task_1, Treatment versus Control on Chat Duration, for Algorithm-Triggered Emotional Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_main | main | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Speed ln(Chat Duration) (1), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; dependent variable is ln(Chat Duration). |  | 463.19 |  |  |  |  | 1908 | 0.408**** | 0.408 | regression_coefficient | log_points | 0.035 |  |  | **** |  | workers | p. 25 ✓ “Treat \| 0.408**** \| 0.060*** \| -0.928**** \|” | p. 14 ✓ “Relative to comparable chats handled entirely by human workers in the control condition, chat duration increases by 40.8 percent (p < 0.001)” |

*Why est_20_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_21 — In task_1, Treatment versus Control on Retrial Rate, for Algorithm-Triggered Emotional Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_main | main | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Quality Retrial Rate (2), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; outcome is a 0/1 indicator. |  |  |  |  |  |  | 1908 | 0.060*** | 0.06 | regression_coefficient | proportion | 0.021 |  |  | *** |  | workers | p. 25 ✓ “Treat \| 0.408**** \| 0.060*** \| -0.928**** \|” | p. 14 ✓ “the retrial rate rises by 6 percentage points (p < 0.01)” |

*Why est_21_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_22 — In task_1, Treatment versus Control on Customer Rating, for Algorithm-Triggered Emotional Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_main | main | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Quality Customer Rating (3), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics. |  | 3.37 |  |  |  |  | 446 | -0.928**** | -0.928 | regression_coefficient | points | 0.176 |  |  | **** |  | workers | p. 25 ✓ “Treat \| 0.408**** \| 0.060*** \| -0.928**** \|” | p. 14 ✓ “and customer ratings decline by 0.928 points (p < 0.001).” |

*Why est_22_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_23 — In task_1, Treatment versus Control on Chat Duration, for Human-Initiated Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_main | main | Table 5, panel Panel C. Human-Initiated Escalation, col Service Speed ln(Chat Duration) (1), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; dependent variable is ln(Chat Duration). |  | 465.65 |  |  |  |  | 2724 | 0.095*** | 0.095 | regression_coefficient | log_points | 0.033 |  |  | *** |  | workers | p. 25 ✓ “Treat \| 0.095*** \| -0.032* \| -0.524*** \|” | p. 15 ✓ “Relative to chats handled entirely by human workers in the control condition, chat duration increases by 9.5 percent (p < 0.01)” |

*Why est_23_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_24 — In task_1, Treatment versus Control on Retrial Rate, for Human-Initiated Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_main | main | Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Retrial Rate (2), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; outcome is a 0/1 indicator. |  |  |  |  |  |  | 2724 | -0.032* | -0.032 | regression_coefficient | proportion | 0.019 |  |  | * |  | workers | p. 25 ✓ “Treat \| 0.095*** \| -0.032* \| -0.524*** \|” | p. 15 ✓ “The retrial rate declines by 3.2 percentage points (p < 0.1)” |

*Why est_24_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_25 — In task_1, Treatment versus Control on Customer Rating, for Human-Initiated Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_main | main | Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Customer Rating (3), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics. |  | 3.33 |  |  |  |  | 418 | -0.524*** | -0.524 | regression_coefficient | points | 0.185 |  |  | *** |  | workers | p. 25 ✓ “Treat \| 0.095*** \| -0.032* \| -0.524*** \|” | p. 15 ✓ “the decline of 0.524 points (p < 0.01) is substantially smaller than in emotionally escalated chats.” |

*Why est_25_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_26 — In task_1, Treatment versus Control on Chat Duration, for No Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_main | main | Table 5, panel Panel D. No Escalation, col Service Speed ln(Chat Duration) (1), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; dependent variable is ln(Chat Duration). |  | 459.78 |  |  |  |  | 7748 | -0.646**** | -0.646 | regression_coefficient | log_points | 0.021 |  |  | **** |  | workers | p. 26 ✓ “Treat \| -0.646**** \| -0.006 \| -0.858**** \|” | p. 15 ✓ “These chats exhibit the largest gain in service speed, with chat duration declining by 64.6 percent (p < 0.001).” |

*Why est_26_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_27 — In task_1, Treatment versus Control on Retrial Rate, for No Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27_main | main | Table 5, panel Panel D. No Escalation, col Service Quality Retrial Rate (2), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics; outcome is a 0/1 indicator. |  |  |  |  |  |  | 7748 | -0.006 | -0.006 | regression_coefficient | proportion | 0.009 |  |  |  |  | workers | p. 26 ✓ “Treat \| -0.646**** \| -0.006 \| -0.858**** \|” |  |

*Why est_27_main is the main estimate:* The single estimate reported for this outcome and subsample.

### est_28 — In task_1, Treatment versus Control on Customer Rating, for No Escalation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28_main | main | Table 5, panel Panel D. No Escalation, col Service Quality Customer Rating (3), row Treat | Subsample matching and OLS with customer, worker, and chat characteristics. |  | 3.33 |  |  |  |  | 1208 | -0.858**** | -0.858 | regression_coefficient | points | 0.093 |  |  | **** |  | workers | p. 26 ✓ “Treat \| -0.646**** \| -0.006 \| -0.858**** \|” | p. 15 ✓ “However, they also experience a substantial drop in customer ratings of 0.858 points (p < 0.001)” |

*Why est_28_main is the main estimate:* The single estimate reported for this outcome and subsample.

### Estimands without a number

- est_5: Figure A3 displays Rating Response Rates over time but prints no numerical point estimate of the treatment effect.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 9 ✓) |
| period_start_year | 2024 (p. 8 ✓) |
| period_start_month | 8 |
| period_end_year | 2024 (p. 8 ✓) |
| period_end_month | 8 |
| sample_size | 647 (p. 8 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 6 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Customer service chats" |
| task_label | "customer_interaction" (p. 6 ✓) |
| soc_major_group | "43" (p. 6 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "customer service workers" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 345 (p. 8 ✓) |
| arm_description | "Workers fully handled all chats manually without the agentic AI system." (p. 3 ✓) |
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
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "customer service workers" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 302 (p. 8 ✓) |
| arm_description | "Agentic AI system deployment where workers supervised AI-handled chats (and intervened if necessary) and fully handled AI-ineligible chats." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "agentic AI system" (p. 7 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 2 ✓) |
| ai_use_required | "required" (p. 8 ✓) |
| is_agentic | true (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 63 result row(s) (27 reference-arm rows, 54 marked main). Quotes found: 140/140.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Chat Duration | full sample |  | reference | ✓ |  | 479.31 |  |  |  |  | Table 2, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | full sample |  | main | ✓ |  |  |  | -0.032**** | 0.007 | **** | Table 2, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | full sample |  | robustness |  |  |  |  | -0.014** | 0.007 | ** | Table A4, col All Chats ln(Chat Duration) (7), row Treat |
| T1 | C |  | Retrial Rate | full sample |  | reference | ✓ |  | 0.45 |  |  |  |  | Table 2, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | full sample |  | main | ✓ |  |  |  | 0.003 | 0.004 |  | Table 2, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | full sample |  | robustness |  |  |  |  | 0.000 | 0.004 |  | Table A4, col All Chats Retrial Rate (8), row Treat |
| T1 | C |  | Customer Rating | full sample |  | reference | ✓ |  | 3.57 |  |  |  |  | Table 2, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | full sample |  | main | ✓ |  |  |  | 0.055 | 0.033 |  | Table 2, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | full sample |  | robustness |  |  |  |  | 0.058** | 0.028 | ** | Table A4, col All Chats Customer Rating (9), row Treat |
| T1 | C |  | Concurrency | full sample |  | reference | ✓ |  | 2.82 |  |  |  |  | Table A2, col All Chats (1), row Treat |
| T1 | T1 | C | Concurrency | full sample |  | main | ✓ |  |  |  | -0.005 | 0.018 |  | Table A2, col All Chats (1), row Treat |
| T1 | C |  | Chat Duration | AI-Eligible Chats |  | reference | ✓ |  | 479.31 |  |  |  |  | Table 3, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | AI-Eligible Chats |  | main | ✓ |  |  |  | -0.168**** | 0.032 | **** | Table 3, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | AI-Eligible Chats |  | robustness |  |  |  |  | -0.140**** | 0.027 | **** | Table A4, col AI-Eligible Chats ln(Chat Duration) (4), row Treat |
| T1 | C |  | Retrial Rate | AI-Eligible Chats |  | reference | ✓ |  | 0.45 |  |  |  |  | Table 3, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | AI-Eligible Chats |  | main | ✓ |  |  |  | 0.023 | 0.015 |  | Table 3, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | AI-Eligible Chats |  | robustness |  |  |  |  | 0.025** | 0.012 | ** | Table A4, col AI-Eligible Chats Retrial Rate (5), row Treat |
| T1 | C |  | Customer Rating | AI-Eligible Chats |  | reference | ✓ |  | 3.57 |  |  |  |  | Table 3, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | AI-Eligible Chats |  | main | ✓ |  |  |  | -0.412**** | 0.114 | **** | Table 3, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | AI-Eligible Chats |  | robustness |  |  |  |  | -0.420**** | 0.105 | **** | Table A4, col AI-Eligible Chats Customer Rating (6), row Treat |
| T1 | C |  | Concurrency | AI-Eligible Chats |  | reference | ✓ |  | 2.82 |  |  |  |  | Table A2, col AI-Eligible Chats (2), row Treat |
| T1 | T1 | C | Concurrency | AI-Eligible Chats |  | main | ✓ |  |  |  | 0.004 | 0.031 |  | Table A2, col AI-Eligible Chats (2), row Treat |
| T1 | C |  | Chat Duration | AI-Ineligible Chats |  | reference | ✓ |  | 479.31 |  |  |  |  | Table 4, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | AI-Ineligible Chats |  | main | ✓ |  |  |  | -0.018** | 0.007 | ** | Table 4, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | AI-Ineligible Chats |  | robustness |  |  |  |  | -0.025**** | 0.007 | **** | Table A4, col AI-Ineligible Chats ln(Chat Duration) (1), row Treat |
| T1 | C |  | Retrial Rate | AI-Ineligible Chats |  | reference | ✓ |  | 0.45 |  |  |  |  | Table 4, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | AI-Ineligible Chats |  | main | ✓ |  |  |  | 0.002 | 0.004 |  | Table 4, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | AI-Ineligible Chats |  | robustness |  |  |  |  | 0.002 | 0.004 |  | Table A4, col AI-Ineligible Chats Retrial Rate (2), row Treat |
| T1 | C |  | Customer Rating | AI-Ineligible Chats |  | reference | ✓ |  | 3.57 |  |  |  |  | Table 4, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | AI-Ineligible Chats |  | main | ✓ |  |  |  | 0.091*** | 0.033 | *** | Table 4, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | AI-Ineligible Chats |  | robustness |  |  |  |  | 0.022 | 0.028 |  | Table A4, col AI-Ineligible Chats Customer Rating (3), row Treat |
| T1 | C |  | Concurrency | AI-Ineligible Chats |  | reference | ✓ |  | 2.82 |  |  |  |  | Table A2, col AI-Ineligible Chats (3), row Treat |
| T1 | T1 | C | Concurrency | AI-Ineligible Chats |  | main | ✓ |  |  |  | -0.003 | 0.019 |  | Table A2, col AI-Ineligible Chats (3), row Treat |
| T1 | C |  | Number of Chat Switch-Aways | AI-Ineligible Chats |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Number of Chat Switch-Aways (1), row Treat |
| T1 | T1 | C | Number of Chat Switch-Aways | AI-Ineligible Chats |  | main | ✓ |  |  |  | -0.150** | 0.06 | ** | Table 7, col Number of Chat Switch-Aways (1), row Treat |
| T1 | C |  | Total Away Time from Focal Chat | AI-Ineligible Chats |  | reference | ✓ |  | 200.07 |  |  |  |  | Table 7, col Total Away Time from Focal Chat (2), row Treat |
| T1 | T1 | C | Total Away Time from Focal Chat | AI-Ineligible Chats |  | main | ✓ |  |  |  | -5.995** | 2.502 | ** | Table 7, col Total Away Time from Focal Chat (2), row Treat |
| T1 | C |  | Share of Away Time from Focal Chat | AI-Ineligible Chats |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Share of Away Time from Focal Chat (3), row Treat |
| T1 | T1 | C | Share of Away Time from Focal Chat | AI-Ineligible Chats |  | main | ✓ |  |  |  | -0.008** | 0.003 | ** | Table 7, col Share of Away Time from Focal Chat (3), row Treat |
| T1 | C |  | Chat Duration | Algorithm-Triggered Technical Escalation |  | reference | ✓ |  | 457.76 |  |  |  |  | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | Algorithm-Triggered Technical Escalation |  | main | ✓ |  |  |  | 0.191**** | 0.017 | **** | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | C |  | Retrial Rate | Algorithm-Triggered Technical Escalation |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | Algorithm-Triggered Technical Escalation |  | main | ✓ |  |  |  | 0.004 | 0.009 |  | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | C |  | Customer Rating | Algorithm-Triggered Technical Escalation |  | reference | ✓ |  | 3.33 |  |  |  |  | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | Algorithm-Triggered Technical Escalation |  | main | ✓ |  |  |  | -0.007 | 0.089 |  | Table 5, panel Panel A. Algorithm-Triggered Technical Escalation, col Service Quality Customer Rating (3), row Treat |
| T1 | C |  | Chat Duration | Algorithm-Triggered Emotional Escalation |  | reference | ✓ |  | 463.19 |  |  |  |  | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | Algorithm-Triggered Emotional Escalation |  | main | ✓ |  |  |  | 0.408**** | 0.035 | **** | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | C |  | Retrial Rate | Algorithm-Triggered Emotional Escalation |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | Algorithm-Triggered Emotional Escalation |  | main | ✓ |  |  |  | 0.060*** | 0.021 | *** | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | C |  | Customer Rating | Algorithm-Triggered Emotional Escalation |  | reference | ✓ |  | 3.37 |  |  |  |  | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | Algorithm-Triggered Emotional Escalation |  | main | ✓ |  |  |  | -0.928**** | 0.176 | **** | Table 5, panel Panel B. Algorithm-Triggered Emotional Escalation, col Service Quality Customer Rating (3), row Treat |
| T1 | C |  | Chat Duration | Human-Initiated Escalation |  | reference | ✓ |  | 465.65 |  |  |  |  | Table 5, panel Panel C. Human-Initiated Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | Human-Initiated Escalation |  | main | ✓ |  |  |  | 0.095*** | 0.033 | *** | Table 5, panel Panel C. Human-Initiated Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | C |  | Retrial Rate | Human-Initiated Escalation |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | Human-Initiated Escalation |  | main | ✓ |  |  |  | -0.032* | 0.019 | * | Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | C |  | Customer Rating | Human-Initiated Escalation |  | reference | ✓ |  | 3.33 |  |  |  |  | Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | Human-Initiated Escalation |  | main | ✓ |  |  |  | -0.524*** | 0.185 | *** | Table 5, panel Panel C. Human-Initiated Escalation, col Service Quality Customer Rating (3), row Treat |
| T1 | C |  | Chat Duration | No Escalation |  | reference | ✓ |  | 459.78 |  |  |  |  | Table 5, panel Panel D. No Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | T1 | C | Chat Duration | No Escalation |  | main | ✓ |  |  |  | -0.646**** | 0.021 | **** | Table 5, panel Panel D. No Escalation, col Service Speed ln(Chat Duration) (1), row Treat |
| T1 | C |  | Retrial Rate | No Escalation |  | reference | ✓ |  |  |  |  |  |  | Table 5, panel Panel D. No Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | T1 | C | Retrial Rate | No Escalation |  | main | ✓ |  |  |  | -0.006 | 0.009 |  | Table 5, panel Panel D. No Escalation, col Service Quality Retrial Rate (2), row Treat |
| T1 | C |  | Customer Rating | No Escalation |  | reference | ✓ |  | 3.33 |  |  |  |  | Table 5, panel Panel D. No Escalation, col Service Quality Customer Rating (3), row Treat |
| T1 | T1 | C | Customer Rating | No Escalation |  | main | ✓ |  |  |  | -0.858**** | 0.093 | **** | Table 5, panel Panel D. No Escalation, col Service Quality Customer Rating (3), row Treat |

### Checks: 30 failing, 129 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 479.31 does not appear in its quote
- **fail** `tasks[0].results[1].effect:se` number_not_in_quote: se = 0.007 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 0.45 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 3.57 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 2.82 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 479.31 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.45 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 3.57 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 2.82 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 479.31 does not appear in its quote
- **fail** `tasks[0].results[23].effect:se` number_not_in_quote: se = 0.007 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 0.45 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 3.57 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 2.82 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 200.07 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 457.76 does not appear in its quote
- **fail** `tasks[0].results[40].effect:se` number_not_in_quote: se = 0.017 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 3.33 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 463.19 does not appear in its quote
- **fail** `tasks[0].results[46].effect:se` number_not_in_quote: se = 0.035 does not appear in its quote
- **fail** `tasks[0].results[48].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 3.37 does not appear in its quote
- **fail** `tasks[0].results[50].effect:se` number_not_in_quote: se = 0.176 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 465.65 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 3.33 does not appear in its quote
- **fail** `tasks[0].results[56].effect:se` number_not_in_quote: se = 0.185 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 459.78 does not appear in its quote
- **fail** `tasks[0].results[58].effect:se` number_not_in_quote: se = 0.021 does not appear in its quote
- **fail** `tasks[0].results[61].stats:mean` number_not_in_quote: mean = 3.33 does not appear in its quote
- **fail** `tasks[0].results[62].effect:se` number_not_in_quote: se = 0.093 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 15172 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 95641 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 15172 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 95641 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 14467 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 59855 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 15172 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 8077 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 22898 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 8077 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 22898 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.012 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 3865 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.114 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 5939 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.105 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 8077 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 15159 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 96577 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 15159 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 95677 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 14319 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 61908 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 15159 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 15159 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.06 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 15159 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 2.502 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 15159 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` n_not_in_quote: n_obs = 9758 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 9758 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 1667 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` n_not_in_quote: n_obs = 1908 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[48].effect:n_obs` n_not_in_quote: n_obs = 1908 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[50].effect:n_obs` n_not_in_quote: n_obs = 446 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 2724 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 2724 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:n_obs` n_not_in_quote: n_obs = 418 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[58].effect:n_obs` n_not_in_quote: n_obs = 7748 is not in the quote (counts are often stated elsewhere)
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 8 of 8
- estimands: 28 in both runs, 0 only here, 0 only in r2
- estimates: 36 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
