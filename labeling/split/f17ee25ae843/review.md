# Split extraction, a trial — Utilizing AI Assistance for Excel-based Decision Support: The Role of Psychological Ownership, Autonomy, and Task Complexity (f17ee25ae843)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 116,636 input and 87,918 output tokens, about $1.29. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Lower Complexity Task | Data parsing and string manipulation to separate employee names and generate new IDs. | Undergraduate students | p. 32 ✓ “The lower complexity task required writing Excel formulas for data parsing and string manipulation to separate employee names and generate new IDs” |
| T2 | Higher Complexity Task | Writing Excel formulas to assess customer purchasing behaviors and determine discount eligibility. | Undergraduate students | p. 31 ✓ “The higher complexity task involved writing Excel formulas to assess customer purchasing behaviors by calculating total orders, average, and total sales revenue” |
| T3 | Pooled Excel Tasks | Pooled over T1 and T2: combined analysis of both the lower and higher complexity Excel tasks. | Undergraduate students | p. 34 ✓ “The experiment design is multi-level with two observations from each participant. Level 1 of the model is at the task level” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Not Assigned AI | No AI assistance was provided for the task. | Undergraduate students | 213 | p. 30 ✓ “Three of the 216 participants failed the attention check and were removed from the analysis, for a final sample size of 213.” | p. 35 ✓ “To incorporate participants who were assigned AI assistance but chose not to use it, we estimated the multilevel models using a three-group specification: (1) not assigned AI (base case)” |
| T1 | T1, T2, T3 |  |  | Assigned, did not use AI | Assigned to the AI assistance condition but chose not to use it. | Undergraduate students | 83 | p. 31 ✓ “83 participants chose not to use AI assistance when it was assigned and are considered a separate subgroup for the analysis” | p. 35 ✓ “(3) assigned AI but did not use it.” |
| T2 | T1, T2, T3 |  |  | Assigned, used AI | Assigned to the AI assistance condition and chose to use it (a general-purpose LLM, Llama-2 70b). | Undergraduate students |  |  | p. 35 ✓ “(2) assigned AI and used it” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Objective Performance | points | up | performance | rating | productivity_quality | output | using the same automated grading system employed in the course | p. 33 ✓ “Objective performance was assessed based on the number of correctly executed steps required to reach the final solution” |
| O2 | Perceived Performance | 7-point scale | up | subjective |  | secondary_outcome | worker | self-report on a 7-point scale | p. 33 ✓ “Perceived performance was measured using items from Bala (2013)” |
| O3 | Process Satisfaction | 7-point scale | up | subjective |  | secondary_outcome | worker | self-report on a 7-point scale | p. 33 ✓ “process satisfaction by items adapted from Fuller et al. (2006)” |
| O4 | Perceived Efficiency | 7-point scale | up | subjective |  | secondary_outcome | worker | self-report on a 7-point scale | p. 34 ✓ “perceived efficiency by items adapted from Devaraj et al. (2002)” |
| O5 | Psychological Ownership | 7-point scale | up | subjective |  | secondary_outcome | worker | self-report on a 7-point scale | p. 33 ✓ “Psychological ownership was measured with items adapted from Pierce et al. (2001) and Avey et al. (2009).” |
| O6 | Perceived Autonomy | 7-point scale | up | subjective |  | secondary_outcome | worker | self-report on a 7-point scale | p. 33 ✓ “Perceived autonomy was measured by adapting items from decision-making autonomy and work methods autonomy” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T3 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Objective Performance. | p. 36 ✓ “AI assistance did not significantly affect objective performance (p = 0.328)” |
| E2 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Objective Performance. | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| E3 | T3 | T2 vs C | O1 | Higher complexity vs Lower complexity |  | interaction |  | Table 2 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Objective Performance, for Higher complexity vs Lower complexity. | p. 36 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance (p = 0.272)” |
| E4 | T3 | T1 vs C | O1 | Higher complexity vs Lower complexity |  | interaction |  | Table 2 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Objective Performance, for Higher complexity vs Lower complexity. | p. 57 ✓ “AI Assistance Not Used x Task Complexity” |
| E5 | T3 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Performance. | p. 36 ✓ “we observed a significant negative main effect of AI assistance on perceived performance (p < 0.001)” |
| E6 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Performance. | p. 57 ✓ “AI Assistance Not Used” |
| E7 | T3 | T2 vs C | O2 | Higher complexity vs Lower complexity |  | interaction |  | Table 3 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Performance, for Higher complexity vs Lower complexity. | p. 36 ✓ “The AI Assistance Used × Task Complexity interaction is significant for perceived performance (p < .05)” |
| E8 | T3 | T1 vs C | O2 | Higher complexity vs Lower complexity |  | interaction |  | Table 3 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Performance, for Higher complexity vs Lower complexity. | p. 57 ✓ “AI Assistance Not Used x Task Complexity” |
| E9 | T3 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 4 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Process Satisfaction. | p. 36 ✓ “we observed a significant negative main effect of AI assistance on perceived performance (p < 0.001), process satisfaction (p < 0.001), and perceived efficiency (p < 0.01).” |
| E10 | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 4 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Process Satisfaction. | p. 58 ✓ “AI Assistance Not Used” |
| E11 | T3 | T2 vs C | O3 | Higher complexity vs Lower complexity |  | interaction |  | Table 4 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Process Satisfaction, for Higher complexity vs Lower complexity. | p. 36 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance (p = 0.272), process satisfaction (p = 0.112), or perceived efficiency (p = 0.921).” |
| E12 | T3 | T1 vs C | O3 | Higher complexity vs Lower complexity |  | interaction |  | Table 4 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Process Satisfaction, for Higher complexity vs Lower complexity. | p. 58 ✓ “AI Assistance Not Used x Task Complexity” |
| E13 | T3 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Efficiency. | p. 36 ✓ “we observed a significant negative main effect of AI assistance on... and perceived efficiency (p < 0.01).” |
| E14 | T3 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Efficiency. | p. 59 ✓ “AI Assistance Not Used” |
| E15 | T3 | T2 vs C | O4 | Higher complexity vs Lower complexity |  | interaction |  | Table 5 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Efficiency, for Higher complexity vs Lower complexity. | p. 36 ✓ “there is no significant effect of the interaction between use of AI assistance and task complexity across... or perceived efficiency (p = 0.921).” |
| E16 | T3 | T1 vs C | O4 | Higher complexity vs Lower complexity |  | interaction |  | Table 5 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Efficiency, for Higher complexity vs Lower complexity. | p. 59 ✓ “AI Assistance Not Used x Task Complexity” |
| E17 | T3 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Psychological Ownership. | p. 37 ✓ “In other words, the utilization of AI assistance reduced the individual’s psychological ownership of the output and reduced the perceived autonomy of the process.” |
| E18 | T3 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Psychological Ownership. | p. 37 ✓ “Receiving but not utilizing AI assistance was not significantly associated with either mediator.” |
| E19 | T3 | T2 vs C | O5 | Higher complexity vs Lower complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Psychological Ownership, for Higher complexity vs Lower complexity. | p. 38 ✓ “The interaction effect of AI assistance and task complexity on psychological ownership, in Step 2, was not significant (p = 0.263).” |
| E20 | T3 | T1 vs C | O5 | Higher complexity vs Lower complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Psychological Ownership, for Higher complexity vs Lower complexity. | p. 56 ✓ “AI Assistance Not Used x Task Complexity” |
| E21 | T3 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Autonomy. | p. 37 ✓ “Step 2 revealed a significant negative effect of AI assistance use on the two mediators... and perceived autonomy” |
| E22 | T3 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Autonomy. | p. 56 ✓ “AI Assistance Not Used” |
| E23 | T3 | T2 vs C | O6 | Higher complexity vs Lower complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Autonomy, for Higher complexity vs Lower complexity. | p. 38 ✓ “The interaction effect of AI assistance utilization and task complexity on autonomy, in Step 2, was not significant (p = 0.376).” |
| E24 | T3 | T1 vs C | O6 | Higher complexity vs Lower complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Autonomy, for Higher complexity vs Lower complexity. | p. 56 ✓ “AI Assistance Not Used x Task Complexity” |

## b. The exhibits as printed

### Table 1 (p. 56) — Table 1: Treatment Level Means (and Standard Deviations)

Cells found on the page: 54/54 (table_cells).

|  | Not Assigned AI Lower Complexity | Not Assigned AI Higher Complexity | Assigned, did not use AI Lower Complexity | Assigned, did not use AI Higher Complexity | Assigned, used AI Lower Complexity | Assigned, used AI Higher Complexity |
|---|---|---|---|---|---|---|
| Objective Performance | 8.131 (3.732) | 5.354 (4.583) | 8.571 (3.109) | 6.250 (4.525) | 7.324 (4.038) | 6.102 (4.362) |
| Perceived Performance | 5.941 (1.155) | 4.739 (1.847) | 6.019 (0.997) | 4.826 (1.814) | 5.023 (1.626) | 4.565 (1.604) |
| Perceived Efficiency | 5.919 (0.855) | 5.138 (1.446) | 5.838 (0.991) | 5.056 (1.800) | 5.066 (1.584) | 4.395 (1.610) |
| Process Satisfaction | 5.517 (1.091) | 4.682 (1.651) | 5.314 (1.338) | 4.840 (1.906) | 4.394 (1.511) | 4.186 (1.654) |
| Psychological Ownership | 5.129 (1.455) | 4.943 (1.477) | 4.979 (1.412) | 4.688 (1.638) | 3.729 (1.359) | 4.144 (1.351) |
| Perceived Autonomy | 5.607 (0.972) | 5.536 (1.228) | 5.362 (1.381) | 5.514 (1.441) | 4.493 (1.517) | 4.856 (1.387) |
| Perceived Task Complexity | 2.949 (1.182) | 4.059 (1.446) | 3.164 (1.618) | 3.995 (1.508) | 3.232 (1.297) | 3.983 (1.329) |
| AI Attitude | 5.554 (1.027) | 5.550 (0.854) | 5.564 (0.991) | 5.604 (1.031) | 5.542 (0.785) | 5.513 (1.030) |
| N | 107 | 106 | 35 | 48 | 71 | 59 |

### Table 2 (p. 56) — Table 2. Multilevel Regression Result for Objective Performance

Cells found on the page: 42/42 (table_cells).

| Dependent variable: Objective Performance | Step 1: Direct Effects | Step 2: Effects on Mediators Psychological Ownership | Step 2: Effects on Mediators Perceived Autonomy | Step 3: Mediated Model Objective Performance |
|---|---|---|---|---|
| AI Assistance Used | -0.191 | -0.910*** | -0.846*** | -0.007 |
| AI Assistance Not Used | 0.114 | -0.113 | -0.145 | 0.122 |
| Task Complexity | -0.648*** | -0.120 | -0.053 | -0.613*** |
| AI Assistance Used x Task Complexity | 0.381 | 0.429+ | 0.366 | 0.301 |
| AI Assistance Not Used x Task Complexity | 0.078 | -0.109 | 0.098 | 0.104 |
| Psychological Ownership |  |  |  | 0.194** |
| Perceived Autonomy |  |  |  | -0.061 |
| AI Attitude | 0.078 | -0.002 | 0.024 | 0.074 |
| Task Order (Second Task) | -0.116 | 0.120 | -0.050 | -0.134 |
| Constant | 0.357*** | 0.253** | 0.276*** | 0.298*** |
| Number of Observations | 426 | 426 | 426 | 426 |
| Number of Participants | 213 | 213 | 213 | 213 |

*Notes:* Note: * p<0.05, ** p<0.01, *** p<0.001; Base Case is Not Assigned AI

### Table 3 (p. 57) — Table 3. Multilevel Regression Result for Perceived Performance

Cells found on the page: 42/42 (table_cells).

| Dependent variable: Perceived Performance | Step 1: Direct Effects | Step 2: Effects on Mediators Psychological Ownership | Step 2: Effects on Mediators Perceived Autonomy | Step 3: Mediated Model Perceived Performance |
|---|---|---|---|---|
| AI Assistance Used | -0.549*** | -0.910*** | -0.846*** | -0.107 |
| AI Assistance Not Used | 0.048 | -0.113 | -0.145 | 0.054 |
| Task Complexity | -0.728*** | -0.120 | -0.053 | -0.646*** |
| AI Assistance Used x Task Complexity | 0.472* | 0.429 | 0.366 | 0.295 |
| AI Assistance Not Used x Task Complexity | -0.024 | -0.109 | 0.098 | 0.012 |
| Psychological Ownership |  |  |  | 0.345*** |
| Perceived Autonomy |  |  |  | -0.050 |
| AI Attitude | 0.154** | -0.002 | 0.024 | 0.138** |
| Task Order (Second Task) | -0.234** | 0.120 | -0.050 | -0.253*** |
| Constant | 0.576*** | 0.253** | 0.276*** | 0.429*** |
| Number of Observations | 426 | 426 | 426 | 426 |
| Number of Participants | 213 | 213 | 213 | 213 |

*Notes:* Note: * p<0.05, ** p<0.01, *** p<0.001; Base Case is Not Assigned AI

### Table 4 (p. 58) — Table 4. Multilevel Regression Result for Process Satisfaction

Cells found on the page: 39/39 (table_cells).

| Dependent variable: Process Satisfaction | Step 1: Direct Effects | Step 2: Effects on Mediators Psychological Ownership | Step 2: Effects on Mediators Perceived Autonomy | Step 3: Mediated Model Process Satisfaction |
|---|---|---|---|---|
| AI Assistance Used | -0.691*** | -0.910***s | -0.846*** | -0.205+ |
| AI Assistance Not Used | -0.157 | -0.113 | -0.145 | -0.156 |
| Task Complexity | -0.528*** | -0.120 | -0.053 | -0.436*** |
| AI Assistance Used x Task Complexity | 0.409 | 0.429 | 0.366 | 0.220 |
| AI Assistance Not Used x Task Complexity | 0.222 | -0.109 | 0.098 | 0.242 |
| Psychological Ownership |  |  |  | 0.239*** |
| Perceived Autonomy |  |  |  | 0.029 |
| AI Attitude | 0.164** | -0.002 | 0.024 | 0.138*** |
| Task Order (Second Task) | -0.183** |  |  |  |
| Constant | 0.519*** | 0.253** | 0.276*** | 0.345*** |
| Number of Observations | 426 | 426 | 426 | 426 |
| Number of Participants | 213 | 213 | 213 | 213 |

*Notes:* Note: * p<0.05, ** p<0.01, *** p<0.001; Base Case is Not Assigned AI

### Table 5 (p. 59) — Table 5. Multilevel Regression Result for Perceived Efficiency

Cells found on the page: 42/42 (table_cells).

| Dependent variable: Perceived Efficiency | Step 1: Direct Effects | Step 2: Effects on Mediators Psychological Ownership | Step 2: Effects on Mediators Perceived Autonomy | Step 3: Mediated Model Perceived Efficiency |
|---|---|---|---|---|
| AI Assistance Used | -0.577*** | -0.910*** | -0.846*** | -0.196 |
| AI Assistance Not Used | -0.057 | -0.113 | -0.145 | -0.080 |
| Task Complexity | -0.531*** | -0.120 | -0.053 | -0.451*** |
| AI Assistance Used x Task Complexity | 0.085 | 0.429 | 0.366 | -0.054 |
| AI Assistance Not Used x Task Complexity | -0.014 | -0.109 | 0.098 | 0.009 |
| Psychological Ownership |  |  |  | 0.193** |
| Perceived Autonomy |  |  |  | -0.039 |
| AI Attitude | 0.138** | -0.002 | 0.024 | 0.115** |
| Task Order (Second Task) | -0.109 | 0.120 | -0.050 | -0.100 |
| Constant | 0.497*** | 0.253** | 0.276*** | 0.358*** |
| Number of Observations | 426 | 426 | 426 | 426 |
| Number of Participants | 213 | 213 | 213 | 213 |

*Notes:* Note: * p<0.05, ** p<0.01, *** p<0.001; Base Case is Not Assigned AI

### Table 6 (p. 60) — Table 6. Summary of Hypotheses

Cells found on the page: 5/5 (table_cells).

| Hypothesis | Supported? |
|---|---|
| H1a The utilization of AI assistance leads to decreased psychological ownership of the output. | Yes |
| H1b Psychological ownership of the output is positively associated with i) objective performance, | No |
| ii) perceived performance, | Yes |
| iii) process satisfaction, and | Yes |
| iv) perceived efficiency. | Yes |
| H2a The utilization of AI assistance leads to decreased autonomy. | Yes |
| H2b Perceived autonomy is positively associated with i) objective performance, ii) perceived performance, iii) process satisfaction, and iv) perceived efficiency. | No |
| H3 The relationship between AI assistance and (a) psychological ownership, (b) perceived autonomy is moderated by task complexity, such that the negative relationship between AI assistance and psychological ownership is weaker for relatively higher complexity tasks. | No |

### Table A1 (p. 64) — Table A1. Studies from the PRISMA Literature Review

Cells found on the page: 12/12 (table_cells).

| Citation | Study Design | AI Tool | Focus |
|---|---|---|---|
| (Fortino & Yang, 2024) | Case Study | ChatGPT | Evaluate ChatGPT 4 for statistical analysis in Excel |
| (Mukhtar et al., 2023) | Behavioral | Debugging Tool | Effect of explanations on trust in AI spreadsheet tool |
| (McElfresh, 2025) | Computational | TabPFM | Development of tabular foundation model |
| (Hollmann et al., 2025) | Computational | TabPFM | Development of tabular foundation model |
| (Zhang et al., 2024) | Computational | TableLLM | Development of tabular foundation model |
| (Lee, 2024) | Computational | Trade-Sweep | Developing LLMs for data pipelines in spreadsheets |
| (Li et al., 2024) | Computational | Table-GPT | Fine-tuning LLMs for spreadsheet-based tasks |
| (Xing et al., 2024) | Computational | TableLLM | Self-trained fine-tuning paradigm for spreadsheet tasks |
| (Schuster et al., 2024) | Computational | Spread-NaLa | Spreadsheet formula generation using LLMs |
| (Thorne, 2023) | Computational | ChatGPT | Effects of complexity on ChatGPT formula generation |
| (Li et al., 2023) | Computational | Sheet-Copilot | Agentic framework for spreadsheet tasks using LLMs |

### Figure 1 (p. 62) — Figure 1: Research Model

A conceptual diagram presenting the research model variables and relationships without quantitative effect estimates or sample sizes.

### Figure 2 (p. 62) — Figure 2: Experiment Design, Fully Crossed, Within-Subjects

Depicts experimental arms mapping without any numeric counts of participants or outcomes printed within the figure.

### Figure A1 (p. 63) — Figure A1. PRISMA Flow Diagram for Study Selection

Shows the PRISMA literature search results counting papers across various stages of inclusion and exclusion.

| label | value |
|---|---|
| Business Source Ultimate | n = 77 |
| Scopus | n = 22 |
| PsycInfo | n = 30 |
| Web of Science | n = 28 |
| ProQuest D&TG | n = 62 |
| Google Scholar | n = 199 |
| Duplicate records removed | n = 50 |
| Papers assessed for eligibility | n = 368 |
| Papers excluded | n = 356 |
| Total papers included in review | n = 11 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 5 ✓ “Excel-related tasks comprise up to 30% of daily activities for finance and research professionals (Lacey & Ashby, 2021).” — Proportion of daily activities comprising Excel-related tasks
- p. 8 ✓ “Interestingly, about a third of our participants eschewed AI assistance.” — Proportion of participants opting out of AI
- p. 8 ✓ “For the two-thirds who used AI, it had no effect on objective performance but led them to believe their performance was lower.” — Proportion of participants who used AI and their perception of performance
- p. 30 ✓ “We recruited 216 undergraduate students at a large US state university.” — Initial sample size recruited
- p. 30 ✓ “Three of the 216 participants failed the attention check and were removed from the analysis, for a final sample size of 213.” — Number of participants removed and final sample size
- p. 31 ✓ “Interestingly, 83 participants chose not to use AI assistance when it was assigned and are considered a separate subgroup for the analysis since we are interested in the utilization of AI assistance.” — Number of participants choosing not to use AI
- p. 31 ✓ “With N = 213, α = .05 (two-tailed), the study achieved power = 0.84 to detect a small effect of f = 0.12 for the primary within-subject effects, i.e., AI assistance and task complexity.” — Statistical power analysis parameters
- p. 33 ✓ “Each task was scored out of a maximum of 10 points, following the established assignment rubric.” — Maximum score per task
- p. 36 ✓ “Contrary to our expectations, AI assistance did not significantly affect objective performance (p = 0.328), and we observed a significant negative main effect of AI assistance on perceived performance (p < 0.001), process satisfaction (p < 0.001), and perceived efficiency (p < 0.01).” — Main effects of AI assistance
- p. 36 ✓ “On the other hand, as expected, task complexity negatively affected objective performance (p < 0.001), perceived performance (p < 0.001), process satisfaction (p < 0.001), and perceived efficiency (p < 0.001).” — Main effects of task complexity
- p. 36 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance (p = 0.272), process satisfaction (p = 0.112), or perceived efficiency (p = 0.921).” — Interaction effects of AI and task complexity
- p. 36 ✓ “The AI Assistance Used × Task Complexity interaction is significant for perceived performance (p < .05), indicating the negative association between AI use and perceived performance was weaker under higher complexity.” — Interaction effect on perceived performance
- p. 37 ✓ “The explanatory power for psychological ownership (R2=.36) and autonomy (R2=.35) was both what Cohen (Cohen, 1988) calls “large” effect sizes.” — R-squared for mediators
- p. 37 ✓ “Step 3, the mediated model, showed that psychological ownership did not impact (i) objective performance (p = 0.086), but significantly influenced (ii) perceived performance (p < 0.001), (iii) process satisfaction (p < 0.01), and (iv) perceived efficiency (p < 0.01), indicating a mediation effect.” — Mediation analysis results for psychological ownership
- p. 38 ✓ “The interaction effect of AI assistance and task complexity on psychological ownership, in Step 2, was not significant (p = 0.263).” — Interaction effect on psychological ownership
- p. 38 ✓ “The interaction effect of AI assistance utilization and task complexity on autonomy, in Step 2, was not significant (p = 0.376).” — Interaction effect on autonomy
- p. 39 ✓ “There were no significant differences in participants’ attitude towards AI (Grassini, 2023) between the participants who used AI (mean=5.53) and those who did not (mean=5.58, p=.530).” — Post-hoc analysis comparing AI attitudes
- p. 63 ✓ “The initial search yielded 472 results, of which 54 were duplicate records, leaving 418 papers (see Figure 1).” — Number of initial PRISMA literature review search results
- p. 63 ✓ “Our final sample included 11 papers, summarized in Table A1.” — Final number of papers included in the PRISMA review

## c. The estimates mapped to the estimands

### E1 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Objective Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 2, col Step 1: Direct Effects, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.357 |  |  |  |  | 426 | -0.191 | -0.191 | regression_coefficient | SDs |  |  | 0.328 |  |  |  | p. 56 ✓ “AI Assistance Used \| -0.191 \| -0.910*** \| -0.846*** \| -0.007 \|” | p. 36 ✓ “Contrary to our expectations, AI assistance did not significantly affect objective performance (p = 0.328)” |
| est_E1_2 | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.298 |  |  |  |  | 426 | -0.007 | -0.007 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Used \| -0.191 \| -0.910*** \| -0.846*** \| -0.007 \|” |  |

*Why est_E1_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E2 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Objective Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.357 |  |  |  |  | 426 | 0.114 | 0.114 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used \| 0.114 \| -0.113 \| -0.145 \| 0.122 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E2_2 | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.298 |  |  |  |  | 426 | 0.122 | 0.122 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used \| 0.114 \| -0.113 \| -0.145 \| 0.122 \|” |  |

*Why est_E2_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E3 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Objective Performance, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 2, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.357 |  |  |  |  | 426 | 0.381 | 0.381 | regression_coefficient | SDs |  |  | 0.272 |  |  |  | p. 56 ✓ “AI Assistance Used x Task Complexity \| 0.381 \| 0.429+ \| 0.366 \| 0.301 \|” | p. 36 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance (p = 0.272), process satisfaction (p = 0.112), or perceived efficiency (p = 0.921).” |
| est_E3_2 | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.298 |  |  |  |  | 426 | 0.301 | 0.301 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Used x Task Complexity \| 0.381 \| 0.429+ \| 0.366 \| 0.301 \|” |  |

*Why est_E3_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E4 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Objective Performance, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.357 |  |  |  |  | 426 | 0.078 | 0.078 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used x Task Complexity \| 0.078 \| -0.109 \| 0.098 \| 0.104 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E4_2 | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.298 |  |  |  |  | 426 | 0.104 | 0.104 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used x Task Complexity \| 0.078 \| -0.109 \| 0.098 \| 0.104 \|” |  |

*Why est_E4_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E5 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 3, col Step 1: Direct Effects, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.576 |  |  |  |  | 426 | -0.549*** | -0.549 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 57 ✓ “AI Assistance Used \| -0.549*** \| -0.910*** \| -0.846*** \| -0.107 \|” | p. 36 ✓ “we observed a significant negative main effect of AI assistance on perceived performance (p < 0.001), process satisfaction (p < 0.001), and perceived efficiency (p < 0.01).” |
| est_E5_2 | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.429 |  |  |  |  | 426 | -0.107 | -0.107 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Used \| -0.549*** \| -0.910*** \| -0.846*** \| -0.107 \|” |  |

*Why est_E5_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E6 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Performance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.576 |  |  |  |  | 426 | 0.048 | 0.048 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used \| 0.048 \| -0.113 \| -0.145 \| 0.054 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E6_2 | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.429 |  |  |  |  | 426 | 0.054 | 0.054 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used \| 0.048 \| -0.113 \| -0.145 \| 0.054 \|” |  |

*Why est_E6_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E7 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Performance, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 3, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.576 |  |  |  |  | 426 | 0.472* | 0.472 | regression_coefficient | SDs |  |  |  | * |  |  | p. 57 ✓ “AI Assistance Used x Task Complexity \| 0.472* \| 0.429 \| 0.366 \| 0.295 \|” | p. 36 ✓ “The AI Assistance Used × Task Complexity interaction is significant for perceived performance (p < .05), indicating the negative association between AI use and perceived performance was weaker under higher complexity.” |
| est_E7_2 | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.429 |  |  |  |  | 426 | 0.295 | 0.295 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Used x Task Complexity \| 0.472* \| 0.429 \| 0.366 \| 0.295 \|” |  |

*Why est_E7_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E8 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Performance, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.576 |  |  |  |  | 426 | -0.024 | -0.024 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used x Task Complexity \| -0.024 \| -0.109 \| 0.098 \| 0.012 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E8_2 | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.429 |  |  |  |  | 426 | 0.012 | 0.012 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used x Task Complexity \| -0.024 \| -0.109 \| 0.098 \| 0.012 \|” |  |

*Why est_E8_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E9 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Process Satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 4, col Step 1: Direct Effects, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.519 |  |  |  |  | 426 | -0.691*** | -0.691 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 58 ✓ “AI Assistance Used \| -0.691*** \| -0.910***s \| -0.846*** \| -0.205+ \|” | p. 36 ✓ “we observed a significant negative main effect of AI assistance on perceived performance (p < 0.001), process satisfaction (p < 0.001), and perceived efficiency (p < 0.01).” |
| est_E9_2 | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.345 |  |  |  |  | 426 | -0.205+ | -0.205 | regression_coefficient | SDs |  |  |  | + |  |  | p. 58 ✓ “AI Assistance Used \| -0.691*** \| -0.910***s \| -0.846*** \| -0.205+ \|” |  |

*Why est_E9_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E10 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Process Satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.519 |  |  |  |  | 426 | -0.157 | -0.157 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used \| -0.157 \| -0.113 \| -0.145 \| -0.156 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E10_2 | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.345 |  |  |  |  | 426 | -0.156 | -0.156 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used \| -0.157 \| -0.113 \| -0.145 \| -0.156 \|” |  |

*Why est_E10_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E11 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Process Satisfaction, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 4, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.519 |  |  |  |  | 426 | 0.409 | 0.409 | regression_coefficient | SDs |  |  | 0.112 |  |  |  | p. 58 ✓ “AI Assistance Used x Task Complexity \| 0.409 \| 0.429 \| 0.366 \| 0.220 \|” | p. 36 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance (p = 0.272), process satisfaction (p = 0.112), or perceived efficiency (p = 0.921).” |
| est_E11_2 | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.345 |  |  |  |  | 426 | 0.220 | 0.22 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Used x Task Complexity \| 0.409 \| 0.429 \| 0.366 \| 0.220 \|” |  |

*Why est_E11_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E12 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Process Satisfaction, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.519 |  |  |  |  | 426 | 0.222 | 0.222 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used x Task Complexity \| 0.222 \| -0.109 \| 0.098 \| 0.242 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E12_2 | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.345 |  |  |  |  | 426 | 0.242 | 0.242 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used x Task Complexity \| 0.222 \| -0.109 \| 0.098 \| 0.242 \|” |  |

*Why est_E12_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E13 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Efficiency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 5, col Step 1: Direct Effects, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.497 |  |  |  |  | 426 | -0.577*** | -0.577 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 59 ✓ “AI Assistance Used \| -0.577*** \| -0.910*** \| -0.846*** \| -0.196 \|” | p. 36 ✓ “we observed a significant negative main effect of AI assistance on perceived performance (p < 0.001), process satisfaction (p < 0.001), and perceived efficiency (p < 0.01).” |
| est_E13_2 | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.358 |  |  |  |  | 426 | -0.196 | -0.196 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Used \| -0.577*** \| -0.910*** \| -0.846*** \| -0.196 \|” |  |

*Why est_E13_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E14 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Efficiency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.497 |  |  |  |  | 426 | -0.057 | -0.057 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used \| -0.057 \| -0.113 \| -0.145 \| -0.080 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E14_2 | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.358 |  |  |  |  | 426 | -0.080 | -0.08 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used \| -0.057 \| -0.113 \| -0.145 \| -0.080 \|” |  |

*Why est_E14_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E15 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Efficiency, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 5, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.497 |  |  |  |  | 426 | 0.085 | 0.085 | regression_coefficient | SDs |  |  | 0.921 |  |  |  | p. 59 ✓ “AI Assistance Used x Task Complexity \| 0.085 \| 0.429 \| 0.366 \| -0.054 \|” | p. 36 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance (p = 0.272), process satisfaction (p = 0.112), or perceived efficiency (p = 0.921).” |
| est_E15_2 | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.358 |  |  |  |  | 426 | -0.054 | -0.054 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Used x Task Complexity \| 0.085 \| 0.429 \| 0.366 \| -0.054 \|” |  |

*Why est_E15_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E16 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Efficiency, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.497 |  |  |  |  | 426 | -0.014 | -0.014 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used x Task Complexity \| -0.014 \| -0.109 \| 0.098 \| 0.009 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E16_2 | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.358 |  |  |  |  | 426 | 0.009 | 0.009 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used x Task Complexity \| -0.014 \| -0.109 \| 0.098 \| 0.009 \|” |  |

*Why est_E16_1 is the main estimate:* The direct effect from Step 1 is the main end-to-end effect reported.

### E17 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Psychological Ownership.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.910*** | -0.91 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 56 ✓ “AI Assistance Used \| -0.191 \| -0.910*** \| -0.846*** \| -0.007 \|” | p. 36 ✓ “Step 2 revealed a significant negative effect of AI assistance use on the two mediators, i.e., psychological ownership (p < 0.001) and perceived autonomy (p < 0.001).” |
| est_E17_2 | robustness | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.910*** | -0.91 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 57 ✓ “AI Assistance Used \| -0.549*** \| -0.910*** \| -0.846*** \| -0.107 \|” |  |
| est_E17_3 | robustness | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.910***s | -0.91 | regression_coefficient | SDs |  |  |  | ***s |  |  | p. 58 ✓ “AI Assistance Used \| -0.691*** \| -0.910***s \| -0.846*** \| -0.205+ \|” |  |
| est_E17_4 | robustness | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.910*** | -0.91 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 59 ✓ “AI Assistance Used \| -0.577*** \| -0.910*** \| -0.846*** \| -0.196 \|” |  |

*Why est_E17_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### E18 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Psychological Ownership.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.113 | -0.113 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used \| 0.114 \| -0.113 \| -0.145 \| 0.122 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E18_2 | robustness | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.113 | -0.113 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used \| 0.048 \| -0.113 \| -0.145 \| 0.054 \|” |  |
| est_E18_3 | robustness | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.113 | -0.113 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used \| -0.157 \| -0.113 \| -0.145 \| -0.156 \|” |  |
| est_E18_4 | robustness | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.113 | -0.113 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used \| -0.057 \| -0.113 \| -0.145 \| -0.080 \|” |  |

*Why est_E18_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### E19 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Psychological Ownership, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | 0.429+ | 0.429 | regression_coefficient | SDs |  |  | 0.263 | + |  |  | p. 56 ✓ “AI Assistance Used x Task Complexity \| 0.381 \| 0.429+ \| 0.366 \| 0.301 \|” | p. 38 ✓ “The interaction effect of AI assistance and task complexity on psychological ownership, in Step 2, was not significant (p = 0.263).” |
| est_E19_2 | robustness | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | 0.429 | 0.429 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Used x Task Complexity \| 0.472* \| 0.429 \| 0.366 \| 0.295 \|” |  |
| est_E19_3 | robustness | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | 0.429 | 0.429 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Used x Task Complexity \| 0.409 \| 0.429 \| 0.366 \| 0.220 \|” |  |
| est_E19_4 | robustness | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | 0.429 | 0.429 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Used x Task Complexity \| 0.085 \| 0.429 \| 0.366 \| -0.054 \|” |  |

*Why est_E19_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### E20 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Psychological Ownership, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.109 | -0.109 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used x Task Complexity \| 0.078 \| -0.109 \| 0.098 \| 0.104 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E20_2 | robustness | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.109 | -0.109 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used x Task Complexity \| -0.024 \| -0.109 \| 0.098 \| 0.012 \|” |  |
| est_E20_3 | robustness | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.109 | -0.109 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used x Task Complexity \| 0.222 \| -0.109 \| 0.098 \| 0.242 \|” |  |
| est_E20_4 | robustness | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.253 |  |  |  |  | 426 | -0.109 | -0.109 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used x Task Complexity \| -0.014 \| -0.109 \| 0.098 \| 0.009 \|” |  |

*Why est_E20_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### E21 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.846*** | -0.846 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 56 ✓ “AI Assistance Used \| -0.191 \| -0.910*** \| -0.846*** \| -0.007 \|” | p. 36 ✓ “Step 2 revealed a significant negative effect of AI assistance use on the two mediators, i.e., psychological ownership (p < 0.001) and perceived autonomy (p < 0.001).” |
| est_E21_2 | robustness | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.846*** | -0.846 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 57 ✓ “AI Assistance Used \| -0.549*** \| -0.910*** \| -0.846*** \| -0.107 \|” |  |
| est_E21_3 | robustness | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.846*** | -0.846 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 58 ✓ “AI Assistance Used \| -0.691*** \| -0.910***s \| -0.846*** \| -0.205+ \|” |  |
| est_E21_4 | robustness | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.846*** | -0.846 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 59 ✓ “AI Assistance Used \| -0.577*** \| -0.910*** \| -0.846*** \| -0.196 \|” |  |

*Why est_E21_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### E22 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Autonomy.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.145 | -0.145 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used \| 0.114 \| -0.113 \| -0.145 \| 0.122 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E22_2 | robustness | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.145 | -0.145 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used \| 0.048 \| -0.113 \| -0.145 \| 0.054 \|” |  |
| est_E22_3 | robustness | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.145 | -0.145 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used \| -0.157 \| -0.113 \| -0.145 \| -0.156 \|” |  |
| est_E22_4 | robustness | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | -0.145 | -0.145 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used \| -0.057 \| -0.113 \| -0.145 \| -0.080 \|” |  |

*Why est_E22_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### E23 — In Pooled Excel Tasks, Assigned, used AI versus Not Assigned AI on Perceived Autonomy, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.366 | 0.366 | regression_coefficient | SDs |  |  | 0.376 |  |  |  | p. 56 ✓ “AI Assistance Used x Task Complexity \| 0.381 \| 0.429+ \| 0.366 \| 0.301 \|” | p. 38 ✓ “The interaction effect of AI assistance utilization and task complexity on autonomy, in Step 2, was not significant (p = 0.376).” |
| est_E23_2 | robustness | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.366 | 0.366 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Used x Task Complexity \| 0.472* \| 0.429 \| 0.366 \| 0.295 \|” |  |
| est_E23_3 | robustness | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.366 | 0.366 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Used x Task Complexity \| 0.409 \| 0.429 \| 0.366 \| 0.220 \|” |  |
| est_E23_4 | robustness | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.366 | 0.366 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Used x Task Complexity \| 0.085 \| 0.429 \| 0.366 \| -0.054 \|” |  |

*Why est_E23_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### E24 — In Pooled Excel Tasks, Assigned, did not use AI versus Not Assigned AI on Perceived Autonomy, for Higher complexity vs Lower complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.098 | 0.098 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✓ “AI Assistance Not Used x Task Complexity \| 0.078 \| -0.109 \| 0.098 \| 0.104 \|” | p. 36 ✓ “In contrast, participants who were assigned AI but did not use it did not significantly differ from the base case across any outcome.” |
| est_E24_2 | robustness | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.098 | 0.098 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✓ “AI Assistance Not Used x Task Complexity \| -0.024 \| -0.109 \| 0.098 \| 0.012 \|” |  |
| est_E24_3 | robustness | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.098 | 0.098 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✓ “AI Assistance Not Used x Task Complexity \| 0.222 \| -0.109 \| 0.098 \| 0.242 \|” |  |
| est_E24_4 | robustness | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity | Mixed-effect linear regression with random intercepts, standardized variables |  | 0.276 |  |  |  |  | 426 | 0.098 | 0.098 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✓ “AI Assistance Not Used x Task Complexity \| -0.014 \| -0.109 \| 0.098 \| 0.009 \|” |  |

*Why est_E24_1 is the main estimate:* This is the primary presentation of the effect on the mediator.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, columns Not Assigned AI Lower Complexity to Assigned, used AI Higher Complexity, rows Objective Performance to AI Attitude: Mean outcomes per assignment group and task complexity subgroup

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "lab_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 28 ✓) |
| experimental_design | "within_person" (p. 29 ✓) |
| unit_of_analysis | "individual" (p. 31 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 213 (p. 27 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: psychological ownership and autonomy] (p. 7 ✓) |
| focus_topic_secondary | ["productivity"] (p. 7 ✓) |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "A lab experiment assessing the impact of providing AI assistance in Excel-based decision support system tasks of varying complexity using a within-person design where 83 participants chose not to use the assigned AI tool." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Lower Complexity Task — Data parsing and string manipulation" |
| task_label | "data_analysis" (p. 28 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 30 ✓) |
| task_embodiment | "remote" (p. 28 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Not Assigned AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 213 (p. 30 ✓) |
| arm_description | "No AI assistance was provided for the task." (p. 35 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 29 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Assigned, did not use AI" |
| is_baseline | false |
| control_type | null (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 83 (p. 31 ✓) |
| arm_description | "Assigned to the AI assistance condition but chose not to use it." (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| ai_use_required | "optional" (p. 28 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Assigned, used AI" |
| is_baseline | false |
| control_type | null (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "Assigned to the AI assistance condition and chose to use it (a general-purpose LLM, Llama-2 70b)." (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| ai_use_required | "optional" (p. 28 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Higher Complexity Task — Writing Excel formulas to assess customer purchasing behaviors" |
| task_label | "data_analysis" (p. 28 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 30 ✓) |
| task_embodiment | "remote" (p. 28 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Not Assigned AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 213 (p. 30 ✓) |
| arm_description | "No AI assistance was provided for the task." (p. 35 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 29 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Assigned, did not use AI" |
| is_baseline | false |
| control_type | null (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 83 (p. 31 ✓) |
| arm_description | "Assigned to the AI assistance condition but chose not to use it." (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| ai_use_required | "optional" (p. 28 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Assigned, used AI" |
| is_baseline | false |
| control_type | null (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "Assigned to the AI assistance condition and chose to use it (a general-purpose LLM, Llama-2 70b)." (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| ai_use_required | "optional" (p. 28 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Pooled Excel Tasks" |
| task_label | null |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 30 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | "Entry pooled over Lower Complexity and Higher Complexity tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Not Assigned AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 213 (p. 30 ✓) |
| arm_description | "No AI assistance was provided for the task." (p. 35 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 29 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Assigned, did not use AI" |
| is_baseline | false |
| control_type | null (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 83 (p. 31 ✓) |
| arm_description | "Assigned to the AI assistance condition but chose not to use it." (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| ai_use_required | "optional" (p. 28 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Assigned, used AI" |
| is_baseline | false |
| control_type | null (p. 35 ✓) |
| sample_population | "undergraduate students" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "Assigned to the AI assistance condition and chose to use it (a general-purpose LLM, Llama-2 70b)." (p. 35 ✓) |
| arm_notes | "Sample size for the subgroup that opted to utilize assigned AI across pooled tasks stems from deducting the 83 users who abstained from the whole final pooled base of 213." |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| ai_use_required | "optional" (p. 28 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

3 task(s), 9 arm(s), 76 result row(s) (12 reference-arm rows, 36 marked main). Quotes found: 278/278.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3 | C |  | Objective Performance | full sample |  | reference | ✓ |  | 0.357 |  |  |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Objective Performance | full sample |  | main | ✓ |  |  |  | -0.191 |  | 0.328 | Table 2, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Objective Performance | full sample |  | supporting |  |  |  |  | -0.007 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used |
| T3 | T1 | C | Objective Performance | full sample |  | main | ✓ |  |  |  | 0.114 |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used |
| T3 | T1 | C | Objective Performance | full sample |  | supporting |  |  |  |  | 0.122 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used |
| T3 | C |  | Objective Performance | Higher complexity vs Lower complexity |  | reference | ✓ |  | 0.357 |  |  |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Objective Performance | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.381 |  | 0.272 | Table 2, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Objective Performance | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | 0.301 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used x Task Complexity |
| T3 | T1 | C | Objective Performance | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.078 |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Objective Performance | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | 0.104 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used x Task Complexity |
| T3 | C |  | Perceived Performance | full sample |  | reference | ✓ |  | 0.576 |  |  |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Perceived Performance | full sample |  | main | ✓ |  |  |  | -0.549*** |  | *** | Table 3, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Perceived Performance | full sample |  | supporting |  |  |  |  | -0.107 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used |
| T3 | T1 | C | Perceived Performance | full sample |  | main | ✓ |  |  |  | 0.048 |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used |
| T3 | T1 | C | Perceived Performance | full sample |  | supporting |  |  |  |  | 0.054 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used |
| T3 | C |  | Perceived Performance | Higher complexity vs Lower complexity |  | reference | ✓ |  | 0.576 |  |  |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Performance | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.472* |  | * | Table 3, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Performance | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | 0.295 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used x Task Complexity |
| T3 | T1 | C | Perceived Performance | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | -0.024 |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Perceived Performance | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | 0.012 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used x Task Complexity |
| T3 | C |  | Process Satisfaction | full sample |  | reference | ✓ |  | 0.519 |  |  |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Process Satisfaction | full sample |  | main | ✓ |  |  |  | -0.691*** |  | *** | Table 4, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Process Satisfaction | full sample |  | supporting |  |  |  |  | -0.205+ |  | + | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used |
| T3 | T1 | C | Process Satisfaction | full sample |  | main | ✓ |  |  |  | -0.157 |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used |
| T3 | T1 | C | Process Satisfaction | full sample |  | supporting |  |  |  |  | -0.156 |  |  | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used |
| T3 | C |  | Process Satisfaction | Higher complexity vs Lower complexity |  | reference | ✓ |  | 0.519 |  |  |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Process Satisfaction | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.409 |  | 0.112 | Table 4, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Process Satisfaction | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | 0.220 |  |  | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used x Task Complexity |
| T3 | T1 | C | Process Satisfaction | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.222 |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Process Satisfaction | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | 0.242 |  |  | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used x Task Complexity |
| T3 | C |  | Perceived Efficiency | full sample |  | reference | ✓ |  | 0.497 |  |  |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Perceived Efficiency | full sample |  | main | ✓ |  |  |  | -0.577*** |  | *** | Table 5, col Step 1: Direct Effects, row AI Assistance Used |
| T3 | T2 | C | Perceived Efficiency | full sample |  | supporting |  |  |  |  | -0.196 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used |
| T3 | T1 | C | Perceived Efficiency | full sample |  | main | ✓ |  |  |  | -0.057 |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used |
| T3 | T1 | C | Perceived Efficiency | full sample |  | supporting |  |  |  |  | -0.080 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used |
| T3 | C |  | Perceived Efficiency | Higher complexity vs Lower complexity |  | reference | ✓ |  | 0.497 |  |  |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Efficiency | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.085 |  | 0.921 | Table 5, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Efficiency | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | -0.054 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used x Task Complexity |
| T3 | T1 | C | Perceived Efficiency | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | -0.014 |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Perceived Efficiency | Higher complexity vs Lower complexity |  | supporting |  |  |  |  | 0.009 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used x Task Complexity |
| T3 | C |  | Psychological Ownership | full sample |  | reference | ✓ |  | 0.253 |  |  |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used |
| T3 | T2 | C | Psychological Ownership | full sample |  | main | ✓ |  |  |  | -0.910*** |  | *** | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used |
| T3 | T2 | C | Psychological Ownership | full sample |  | robustness |  |  |  |  | -0.910*** |  | *** | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used |
| T3 | T2 | C | Psychological Ownership | full sample |  | robustness |  |  |  |  | -0.910***s |  | ***s | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used |
| T3 | T2 | C | Psychological Ownership | full sample |  | robustness |  |  |  |  | -0.910*** |  | *** | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used |
| T3 | T1 | C | Psychological Ownership | full sample |  | main | ✓ |  |  |  | -0.113 |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used |
| T3 | T1 | C | Psychological Ownership | full sample |  | robustness |  |  |  |  | -0.113 |  |  | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used |
| T3 | T1 | C | Psychological Ownership | full sample |  | robustness |  |  |  |  | -0.113 |  |  | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used |
| T3 | T1 | C | Psychological Ownership | full sample |  | robustness |  |  |  |  | -0.113 |  |  | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used |
| T3 | C |  | Psychological Ownership | Higher complexity vs Lower complexity |  | reference | ✓ |  | 0.253 |  |  |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.429+ |  | 0.263 | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.429 |  |  | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.429 |  |  | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.429 |  |  | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity |
| T3 | T1 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | -0.109 |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | -0.109 |  |  | Table 3, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | -0.109 |  |  | Table 4, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Psychological Ownership | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | -0.109 |  |  | Table 5, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity |
| T3 | C |  | Perceived Autonomy | full sample |  | reference | ✓ |  | 0.276 |  |  |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used |
| T3 | T2 | C | Perceived Autonomy | full sample |  | main | ✓ |  |  |  | -0.846*** |  | *** | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used |
| T3 | T2 | C | Perceived Autonomy | full sample |  | robustness |  |  |  |  | -0.846*** |  | *** | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used |
| T3 | T2 | C | Perceived Autonomy | full sample |  | robustness |  |  |  |  | -0.846*** |  | *** | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used |
| T3 | T2 | C | Perceived Autonomy | full sample |  | robustness |  |  |  |  | -0.846*** |  | *** | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used |
| T3 | T1 | C | Perceived Autonomy | full sample |  | main | ✓ |  |  |  | -0.145 |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used |
| T3 | T1 | C | Perceived Autonomy | full sample |  | robustness |  |  |  |  | -0.145 |  |  | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used |
| T3 | T1 | C | Perceived Autonomy | full sample |  | robustness |  |  |  |  | -0.145 |  |  | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used |
| T3 | T1 | C | Perceived Autonomy | full sample |  | robustness |  |  |  |  | -0.145 |  |  | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used |
| T3 | C |  | Perceived Autonomy | Higher complexity vs Lower complexity |  | reference | ✓ |  | 0.276 |  |  |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.366 |  | 0.376 | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.366 |  |  | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.366 |  |  | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity |
| T3 | T2 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.366 |  |  | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity |
| T3 | T1 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | main | ✓ |  |  |  | 0.098 |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.098 |  |  | Table 3, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.098 |  |  | Table 4, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity |
| T3 | T1 | C | Perceived Autonomy | Higher complexity vs Lower complexity |  | robustness |  |  |  |  | 0.098 |  |  | Table 5, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity |

### Checks: 12 failing, 198 warnings

- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.357 does not appear in its quote
- **fail** `tasks[2].results[5].stats:mean` number_not_in_quote: mean = 0.357 does not appear in its quote
- **fail** `tasks[2].results[10].stats:mean` number_not_in_quote: mean = 0.576 does not appear in its quote
- **fail** `tasks[2].results[15].stats:mean` number_not_in_quote: mean = 0.576 does not appear in its quote
- **fail** `tasks[2].results[20].stats:mean` number_not_in_quote: mean = 0.519 does not appear in its quote
- **fail** `tasks[2].results[25].stats:mean` number_not_in_quote: mean = 0.519 does not appear in its quote
- **fail** `tasks[2].results[30].stats:mean` number_not_in_quote: mean = 0.497 does not appear in its quote
- **fail** `tasks[2].results[35].stats:mean` number_not_in_quote: mean = 0.497 does not appear in its quote
- **fail** `tasks[2].results[40].stats:mean` number_not_in_quote: mean = 0.253 does not appear in its quote
- **fail** `tasks[2].results[49].stats:mean` number_not_in_quote: mean = 0.253 does not appear in its quote
- **fail** `tasks[2].results[58].stats:mean` number_not_in_quote: mean = 0.276 does not appear in its quote
- **fail** `tasks[2].results[67].stats:mean` number_not_in_quote: mean = 0.276 does not appear in its quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[48].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[54].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[56].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[60].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[62].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[64].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[65].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[66].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[68].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[69].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[70].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[2].results[71].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 3 of 3; outcomes 6 of 6
- estimands: 24 in both runs, 0 only here, 0 only in r2
- estimates: 64 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 12/12, arms 72/72
- design cells over 0 runs and the primary: 96 agree, 1 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('productivity',) (1), ('other',) (1), () (1)
