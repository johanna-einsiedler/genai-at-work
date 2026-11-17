# Split extraction, a trial — Utilizing AI Assistance for Excel-based Decision Support: The Role of Psychological Ownership, Autonomy, and Task Complexity (f17ee25ae843)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 141,082 input and 107,382 output tokens, about $1.57. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Excel-based DSS creation | Participants completed two Excel-based tasks of varying complexity: calculating customer purchasing behaviors (higher complexity) and data parsing and string manipulation (lower complexity). | 213 undergraduate students | p. 7 ✓ “We conducted a lab experiment by manipulating the presence or absence of AI assistance and varying task complexity (relatively higher or lower task complexity) in a This preprint research” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Not Assigned AI | Participants were not assigned AI assistance for the task. | Undergraduate students | 213 | p. 27 ✓ “Three of the 216 participants failed the attention check and were removed from the analysis, for a final sample size of 213.” | p. 32 ✓ “To incorporate participants who were assigned AI assistance but chose not to use it, we estimated the multilevel models using a three-group specification: (1) not assigned AI (base case)” |
| T1 | T1 |  |  | Assigned AI and used it | Participants were assigned generative AI assistance (Llama-2 70b) and chose to use it. | Undergraduate students who used the assigned AI | 130 | p. 28 ✓ “Interestingly, 83 participants chose not to use AI assistance when it was assigned” | p. 32 ✓ “we estimated the multilevel models using a three-group specification... (2) assigned AI and used it” |
| T2 | T1 |  |  | Assigned AI but did not use it | Participants were assigned generative AI assistance (Llama-2 70b) but chose not to use it. | Undergraduate students who eschewed the assigned AI | 83 | p. 28 ✓ “Interestingly, 83 participants chose not to use AI assistance when it was assigned” | p. 32 ✓ “we estimated the multilevel models using a three-group specification... (3) assigned AI but did not use it.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Objective Performance | points (0-10) | up | performance | rating | productivity_quality | output | Assessed based on the number of correctly executed steps required to reach the final solution, scored out of a maximum of 10 points. | p. 30 ✓ “Objective performance was assessed based on the number of correctly executed steps required to reach the final solution... scored out of a maximum of 10 points” |
| O2 | Perceived Performance | 7-point scale | up | subjective |  | secondary_outcome | worker | Subjective assessment using self-reported items adapted from Bala (2013). | p. 30 ✓ “Perceived performance was measured using items from Bala (2013)” |
| O3 | Process Satisfaction | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported using items adapted from Fuller et al. (2006). | p. 30 ✓ “process satisfaction by items adapted from Fuller et al. (2006)” |
| O4 | Perceived Efficiency | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported using items adapted from Devaraj et al. (2002). | p. 30 ✓ “perceived efficiency by items adapted from Devaraj et al. (2002)” |
| O5 | Psychological Ownership | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported using items adapted from Pierce et al. (2001) and Avey et al. (2009). | p. 30 ✓ “Psychological ownership was measured with items adapted from Pierce et al. (2001) and Avey et al. (2009).” |
| O6 | Perceived Autonomy | 7-point scale | up | subjective |  | secondary_outcome | worker | Self-reported by adapting items from decision-making autonomy and work methods autonomy. | p. 30 ✓ “Perceived autonomy was measured by adapting items from decision-making autonomy and work methods autonomy” |
| O7 | Perceived Task Complexity | 7-point scale | neutral | subjective |  | secondary_outcome | worker | Evaluated using self-reported items based on Campbell (1988). | p. 30 ✓ “Task complexity was evaluated using items based on Campbell (1988).” |
| O8 | AI Attitude | 7-point scale | up | subjective |  | secondary_outcome | worker | Assessed using self-reported items from Grassini (2023). | p. 33 ✓ “Finally, attitudes toward AI were assessed using items from Grassini” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E2 | T1 | T2 vs C | O1 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E3 | T1 | T1 vs C | O1 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E4 | T1 | T2 vs C | O1 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E5 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E6 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E7 | T1 | T1 vs C | O1 | Higher vs Lower Complexity |  | interaction |  | Table 2 | In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for Higher vs Lower Complexity. | p. 33 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance” |
| E8 | T1 | T2 vs C | O1 | Higher vs Lower Complexity |  | interaction |  | Table 2 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for Higher vs Lower Complexity. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E9 | T1 | T1 vs C | O2 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E10 | T1 | T2 vs C | O2 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E11 | T1 | T1 vs C | O2 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E12 | T1 | T2 vs C | O2 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E13 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E14 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E15 | T1 | T1 vs C | O2 | Higher vs Lower Complexity |  | interaction |  | Table 3 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for Higher vs Lower Complexity. | p. 33 ✓ “The AI Assistance Used × Task Complexity interaction is significant for perceived performance (p < .05), indicating the negative association between AI use and perceived performance was weaker under higher complexity.” |
| E16 | T1 | T2 vs C | O2 | Higher vs Lower Complexity |  | interaction |  | Table 3 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for Higher vs Lower Complexity. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E17 | T1 | T1 vs C | O3 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E18 | T1 | T2 vs C | O3 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E19 | T1 | T1 vs C | O3 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E20 | T1 | T2 vs C | O3 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E21 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 4 | In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E22 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 4 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E23 | T1 | T1 vs C | O3 | Higher vs Lower Complexity |  | interaction |  | Table 4 | In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for Higher vs Lower Complexity. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E24 | T1 | T2 vs C | O3 | Higher vs Lower Complexity |  | interaction |  | Table 4 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for Higher vs Lower Complexity. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E25 | T1 | T1 vs C | O4 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E26 | T1 | T2 vs C | O4 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E27 | T1 | T1 vs C | O4 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E28 | T1 | T2 vs C | O4 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E29 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E30 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 5 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for full sample. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E31 | T1 | T1 vs C | O4 | Higher vs Lower Complexity |  | interaction |  | Table 5 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for Higher vs Lower Complexity. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E32 | T1 | T2 vs C | O4 | Higher vs Lower Complexity |  | interaction |  | Table 5 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for Higher vs Lower Complexity. | p. 33 ✓ “Step 1 (direct effects) assessed the end-to-end effects of AI assistance and task complexity on the four outcome variables without considering mediation.” |
| E33 | T1 | T1 vs C | O5 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E34 | T1 | T2 vs C | O5 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E35 | T1 | T1 vs C | O5 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E36 | T1 | T2 vs C | O5 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E37 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for full sample. | p. 36 ✓ “Step 2 revealed a significant negative effect of AI assistance use on the two mediators, i.e., psychological ownership (p < 0.001) and perceived autonomy (p < 0.001).” |
| E38 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for full sample. | p. 34 ✓ “Receiving but not utilizing AI assistance was not significantly associated with either mediator.” |
| E39 | T1 | T1 vs C | O5 | Higher vs Lower Complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for Higher vs Lower Complexity. | p. 35 ✓ “The interaction effect of AI assistance and task complexity on psychological ownership, in Step 2, was not significant (p = 0.263).” |
| E40 | T1 | T2 vs C | O5 | Higher vs Lower Complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for Higher vs Lower Complexity. | p. 34 ✓ “Receiving but not utilizing AI assistance was not significantly associated with either mediator.” |
| E41 | T1 | T1 vs C | O6 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E42 | T1 | T2 vs C | O6 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E43 | T1 | T1 vs C | O6 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E44 | T1 | T2 vs C | O6 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E45 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for full sample. | p. 36 ✓ “Step 2 revealed a significant negative effect of AI assistance use on the two mediators, i.e., psychological ownership (p < 0.001) and perceived autonomy (p < 0.001).” |
| E46 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for full sample. | p. 34 ✓ “Receiving but not utilizing AI assistance was not significantly associated with either mediator.” |
| E47 | T1 | T1 vs C | O6 | Higher vs Lower Complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for Higher vs Lower Complexity. | p. 35 ✓ “The interaction effect of AI assistance utilization and task complexity on autonomy, in Step 2, was not significant (p = 0.376).” |
| E48 | T1 | T2 vs C | O6 | Higher vs Lower Complexity |  | interaction |  | Table 2, Table 3, Table 4, Table 5 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for Higher vs Lower Complexity. | p. 34 ✓ “Receiving but not utilizing AI assistance was not significantly associated with either mediator.” |
| E49 | T1 | T1 vs C | O7 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Task Complexity, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E50 | T1 | T2 vs C | O7 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Task Complexity, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E51 | T1 | T1 vs C | O7 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Task Complexity, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E52 | T1 | T2 vs C | O7 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Task Complexity, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E53 | T1 | T1 vs C | O8 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on AI Attitude, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E54 | T1 | T2 vs C | O8 | Lower Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on AI Attitude, for Lower Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E55 | T1 | T1 vs C | O8 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI and used it versus Not Assigned AI on AI Attitude, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E56 | T1 | T2 vs C | O8 | Higher Complexity |  | ai_vs_no_ai |  | Table 1 | In Task1, Assigned AI but did not use it versus Not Assigned AI on AI Attitude, for Higher Complexity. | p. 31 ✓ “Table 1 presents the treatment-level descriptive statistics for the variables.” |
| E57 | T1 | T1 vs T2 | O8 | full sample |  | association |  |  | In Task1, Assigned AI and used it versus Assigned AI but did not use it on AI Attitude, for full sample. | p. 35 ✓ “There were no significant differences in participants’ attitude towards AI (Grassini, 2023) between the participants who used AI (mean=5.53) and those who did not (mean=5.58, p=.530).” |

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

### E1 — In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row Objective Performance | Per-arm means | 107 | 8.131 | 3.732 | 71 | 7.324 | 4.038 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “7.324 (4.038)” |  |

*Why est_E1_T1 is the main estimate:* Only estimate of this subgroup mean.

### E2 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row Objective Performance | Per-arm means | 107 | 8.131 | 3.732 | 35 | 8.571 | 3.109 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “8.571 (3.109)” |  |

*Why est_E2_T2 is the main estimate:* Only estimate of this subgroup mean.

### E3 — In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row Objective Performance | Per-arm means | 106 | 5.354 | 4.583 | 59 | 6.102 | 4.362 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “6.102 (4.362)” |  |

*Why est_E3_T1 is the main estimate:* Only estimate of this subgroup mean.

### E4 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row Objective Performance | Per-arm means | 106 | 5.354 | 4.583 | 48 | 6.25 | 4.525 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “6.250 (4.525)” |  |

*Why est_E4_T2 is the main estimate:* Only estimate of this subgroup mean.

### E5 — In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | Table 2, col Step 1: Direct Effects, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.191 | -0.191 | regression_coefficient | SDs |  |  | 0.328 |  |  |  | p. 56 ✗ “-0.191” | p. 36 ✓ “Contrary to our expectations, AI assistance did not significantly affect objective performance (p = 0.328)” |
| est_E5_supp | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | -0.007 | -0.007 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “-0.007” |  |

*Why est_E5_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E6 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.114 | 0.114 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “0.114” |  |
| est_E6_supp | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.122 | 0.122 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “0.122” |  |

*Why est_E6_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E7 — In Task1, Assigned AI and used it versus Not Assigned AI on Objective Performance, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 2, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.381 | 0.381 | regression_coefficient | SDs |  |  | 0.272 |  |  |  | p. 56 ✗ “0.381” | p. 36 ✓ “Step 1 across the outcome variables also shows that there is no significant effect of the interaction between use of AI assistance and task complexity across objective performance (p = 0.272)” |
| est_E7_supp | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.301 | 0.301 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “0.301” |  |

*Why est_E7_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E8 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Objective Performance, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.078 | 0.078 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “0.078” |  |
| est_E8_supp | supporting | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.104 | 0.104 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “0.104” |  |

*Why est_E8_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E9 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row Perceived Performance | Per-arm means | 107 | 5.941 | 1.155 | 71 | 5.023 | 1.626 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.023 (1.626)” |  |

*Why est_E9_T1 is the main estimate:* Only estimate of this subgroup mean.

### E10 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Performance | Per-arm means | 107 | 5.941 | 1.155 | 35 | 6.019 | 0.997 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “6.019 (0.997)” |  |

*Why est_E10_T2 is the main estimate:* Only estimate of this subgroup mean.

### E11 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row Perceived Performance | Per-arm means | 106 | 4.739 | 1.847 | 59 | 4.565 | 1.604 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.565 (1.604)” |  |

*Why est_E11_T1 is the main estimate:* Only estimate of this subgroup mean.

### E12 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Performance | Per-arm means | 106 | 4.739 | 1.847 | 48 | 4.826 | 1.814 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.826 (1.814)” |  |

*Why est_E12_T2 is the main estimate:* Only estimate of this subgroup mean.

### E13 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_main | main | Table 3, col Step 1: Direct Effects, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.549*** | -0.549 | regression_coefficient | SDs |  |  |  | <0.001 |  |  | p. 57 ✗ “-0.549***” | p. 36 ✓ “observed a significant negative main effect of AI assistance on perceived performance (p < 0.001)” |
| est_E13_supp | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | -0.107 | -0.107 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✗ “-0.107” |  |

*Why est_E13_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E14 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_main | main | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.048 | 0.048 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✗ “0.048” |  |
| est_E14_supp | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.054 | 0.054 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✗ “0.054” |  |

*Why est_E14_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E15 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Performance, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_main | main | Table 3, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.472* | 0.472 | regression_coefficient | SDs |  |  |  | <.05 |  |  | p. 57 ✗ “0.472*” | p. 36 ✓ “The AI Assistance Used × Task Complexity interaction is significant for perceived performance (p < .05)” |
| est_E15_supp | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.295 | 0.295 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✗ “0.295” |  |

*Why est_E15_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E16 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Performance, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_main | main | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.024 | -0.024 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✗ “-0.024” |  |
| est_E16_supp | supporting | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.012 | 0.012 | regression_coefficient | SDs |  |  |  |  |  |  | p. 57 ✗ “0.012” |  |

*Why est_E16_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E17 — In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row Process Satisfaction | Per-arm means | 107 | 5.517 | 1.091 | 71 | 4.394 | 1.511 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.394 (1.511)” |  |

*Why est_E17_T1 is the main estimate:* Only estimate of this subgroup mean.

### E18 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row Process Satisfaction | Per-arm means | 107 | 5.517 | 1.091 | 35 | 5.314 | 1.338 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.314 (1.338)” |  |

*Why est_E18_T2 is the main estimate:* Only estimate of this subgroup mean.

### E19 — In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row Process Satisfaction | Per-arm means | 106 | 4.682 | 1.651 | 59 | 4.186 | 1.654 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.186 (1.654)” |  |

*Why est_E19_T1 is the main estimate:* Only estimate of this subgroup mean.

### E20 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row Process Satisfaction | Per-arm means | 106 | 4.682 | 1.651 | 48 | 4.84 | 1.906 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.840 (1.906)” |  |

*Why est_E20_T2 is the main estimate:* Only estimate of this subgroup mean.

### E21 — In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_main | main | Table 4, col Step 1: Direct Effects, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.691*** | -0.691 | regression_coefficient | SDs |  |  |  | <0.001 |  |  | p. 58 ✗ “-0.691***” | p. 36 ✓ “observed a significant negative main effect of AI assistance on ... process satisfaction (p < 0.001)” |
| est_E21_supp | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | -0.205+ | -0.205 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✗ “-0.205+” |  |

*Why est_E21_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E22 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_main | main | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.157 | -0.157 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✗ “-0.157” |  |
| est_E22_supp | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | -0.156 | -0.156 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✗ “-0.156” |  |

*Why est_E22_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E23 — In Task1, Assigned AI and used it versus Not Assigned AI on Process Satisfaction, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_main | main | Table 4, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.409 | 0.409 | regression_coefficient | SDs |  |  | 0.112 |  |  |  | p. 58 ✗ “0.409” | p. 36 ✓ “interaction between use of AI assistance and task complexity across ... process satisfaction (p = 0.112)” |
| est_E23_supp | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.220 | 0.22 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✗ “0.220” |  |

*Why est_E23_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E24 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Process Satisfaction, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_main | main | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.222 | 0.222 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✗ “0.222” |  |
| est_E24_supp | supporting | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.242 | 0.242 | regression_coefficient | SDs |  |  |  |  |  |  | p. 58 ✗ “0.242” |  |

*Why est_E24_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E25 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row Perceived Efficiency | Per-arm means | 107 | 5.919 | 0.855 | 71 | 5.066 | 1.584 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.066 (1.584)” |  |

*Why est_E25_T1 is the main estimate:* Only estimate of this subgroup mean.

### E26 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Efficiency | Per-arm means | 107 | 5.919 | 0.855 | 35 | 5.838 | 0.991 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.838 (0.991)” |  |

*Why est_E26_T2 is the main estimate:* Only estimate of this subgroup mean.

### E27 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row Perceived Efficiency | Per-arm means | 106 | 5.138 | 1.446 | 59 | 4.395 | 1.61 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.395 (1.610)” |  |

*Why est_E27_T1 is the main estimate:* Only estimate of this subgroup mean.

### E28 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Efficiency | Per-arm means | 106 | 5.138 | 1.446 | 48 | 5.056 | 1.8 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.056 (1.800)” |  |

*Why est_E28_T2 is the main estimate:* Only estimate of this subgroup mean.

### E29 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_main | main | Table 5, col Step 1: Direct Effects, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.577*** | -0.577 | regression_coefficient | SDs |  |  |  | <0.01 |  |  | p. 59 ✗ “-0.577***” | p. 36 ✓ “observed a significant negative main effect of AI assistance on ... perceived efficiency (p < 0.01).” |
| est_E29_supp | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | -0.196 | -0.196 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✗ “-0.196” |  |

*Why est_E29_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E30 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_main | main | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.057 | -0.057 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✗ “-0.057” |  |
| est_E30_supp | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | -0.080 | -0.08 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✗ “-0.080” |  |

*Why est_E30_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E31 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Efficiency, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_main | main | Table 5, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | 0.085 | 0.085 | regression_coefficient | SDs |  |  | 0.921 |  |  |  | p. 59 ✗ “0.085” | p. 36 ✓ “interaction between use of AI assistance and task complexity across ... perceived efficiency (p = 0.921).” |
| est_E31_supp | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | -0.054 | -0.054 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✗ “-0.054” |  |

*Why est_E31_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E32 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Efficiency, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_main | main | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 1: Direct Effects |  |  |  |  |  |  | 426 | -0.014 | -0.014 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✗ “-0.014” |  |
| est_E32_supp | supporting | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 3: Mediated Model |  |  |  |  |  |  | 426 | 0.009 | 0.009 | regression_coefficient | SDs |  |  |  |  |  |  | p. 59 ✗ “0.009” |  |

*Why est_E32_main is the main estimate:* Direct effects model discussed as the main effect in the text.

### E33 — In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row Psychological Ownership | Per-arm means | 107 | 5.129 | 1.455 | 71 | 3.729 | 1.359 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “3.729 (1.359)” |  |

*Why est_E33_T1 is the main estimate:* Only estimate of this subgroup mean.

### E34 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row Psychological Ownership | Per-arm means | 107 | 5.129 | 1.455 | 35 | 4.979 | 1.412 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.979 (1.412)” |  |

*Why est_E34_T2 is the main estimate:* Only estimate of this subgroup mean.

### E35 — In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row Psychological Ownership | Per-arm means | 106 | 4.943 | 1.477 | 59 | 4.144 | 1.351 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.144 (1.351)” |  |

*Why est_E35_T1 is the main estimate:* Only estimate of this subgroup mean.

### E36 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row Psychological Ownership | Per-arm means | 106 | 4.943 | 1.477 | 48 | 4.688 | 1.638 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.688 (1.638)” |  |

*Why est_E36_T2 is the main estimate:* Only estimate of this subgroup mean.

### E37 — In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_main | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | -0.910*** | -0.91 | regression_coefficient | SDs |  |  |  | <0.001 |  |  | p. 56 ✗ “-0.910***” | p. 36 ✓ “Step 2 revealed a significant negative effect of AI assistance use on the two mediators, i.e., psychological ownership (p < 0.001)” |

*Why est_E37_main is the main estimate:* Model estimating the direct effect on the mediator.

### E38 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_main | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | -0.113 | -0.113 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “-0.113” |  |

*Why est_E38_main is the main estimate:* Model estimating the direct effect on the mediator.

### E39 — In Task1, Assigned AI and used it versus Not Assigned AI on Psychological Ownership, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_main | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | 0.429+ | 0.429 | regression_coefficient | SDs |  |  | 0.263 |  |  |  | p. 56 ✗ “0.429+” | p. 38 ✓ “The interaction effect of AI assistance and task complexity on psychological ownership, in Step 2, was not significant (p = 0.263).” |

*Why est_E39_main is the main estimate:* Model estimating the direct effect on the mediator.

### E40 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Psychological Ownership, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_main | main | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | -0.109 | -0.109 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “-0.109” |  |

*Why est_E40_main is the main estimate:* Model estimating the direct effect on the mediator.

### E41 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row Perceived Autonomy | Per-arm means | 107 | 5.607 | 0.972 | 71 | 4.493 | 1.517 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.493 (1.517)” |  |

*Why est_E41_T1 is the main estimate:* Only estimate of this subgroup mean.

### E42 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Autonomy | Per-arm means | 107 | 5.607 | 0.972 | 35 | 5.362 | 1.381 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.362 (1.381)” |  |

*Why est_E42_T2 is the main estimate:* Only estimate of this subgroup mean.

### E43 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row Perceived Autonomy | Per-arm means | 106 | 5.536 | 1.228 | 59 | 4.856 | 1.387 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “4.856 (1.387)” |  |

*Why est_E43_T1 is the main estimate:* Only estimate of this subgroup mean.

### E44 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Autonomy | Per-arm means | 106 | 5.536 | 1.228 | 48 | 5.514 | 1.441 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.514 (1.441)” |  |

*Why est_E44_T2 is the main estimate:* Only estimate of this subgroup mean.

### E45 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_main | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | -0.846*** | -0.846 | regression_coefficient | SDs |  |  |  | <0.001 |  |  | p. 56 ✗ “-0.846***” | p. 37 ✓ “and perceived autonomy (p < 0.001).” |

*Why est_E45_main is the main estimate:* Model estimating the direct effect on the mediator.

### E46 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_main | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | -0.145 | -0.145 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “-0.145” |  |

*Why est_E46_main is the main estimate:* Model estimating the direct effect on the mediator.

### E47 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Autonomy, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_main | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | 0.366 | 0.366 | regression_coefficient | SDs |  |  | 0.376 |  |  |  | p. 56 ✗ “0.366” | p. 38 ✓ “The interaction effect of AI assistance utilization and task complexity on autonomy, in Step 2, was not significant (p = 0.376).” |

*Why est_E47_main is the main estimate:* Model estimating the direct effect on the mediator.

### E48 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Autonomy, for Higher vs Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48_main | main | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity | Multilevel mixed-effect linear regression, Step 2: Effects on Mediators |  |  |  |  |  |  | 426 | 0.098 | 0.098 | regression_coefficient | SDs |  |  |  |  |  |  | p. 56 ✗ “0.098” |  |

*Why est_E48_main is the main estimate:* Model estimating the direct effect on the mediator.

### E49 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Task Complexity, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row Perceived Task Complexity | Per-arm means | 107 | 2.949 | 1.182 | 71 | 3.232 | 1.297 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “3.232 (1.297)” |  |

*Why est_E49_T1 is the main estimate:* Only estimate of this subgroup mean.

### E50 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Task Complexity, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Task Complexity | Per-arm means | 107 | 2.949 | 1.182 | 35 | 3.164 | 1.618 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “3.164 (1.618)” |  |

*Why est_E50_T2 is the main estimate:* Only estimate of this subgroup mean.

### E51 — In Task1, Assigned AI and used it versus Not Assigned AI on Perceived Task Complexity, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row Perceived Task Complexity | Per-arm means | 106 | 4.059 | 1.446 | 59 | 3.983 | 1.329 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “3.983 (1.329)” |  |

*Why est_E51_T1 is the main estimate:* Only estimate of this subgroup mean.

### E52 — In Task1, Assigned AI but did not use it versus Not Assigned AI on Perceived Task Complexity, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Task Complexity | Per-arm means | 106 | 4.059 | 1.446 | 48 | 3.995 | 1.508 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “3.995 (1.508)” |  |

*Why est_E52_T2 is the main estimate:* Only estimate of this subgroup mean.

### E53 — In Task1, Assigned AI and used it versus Not Assigned AI on AI Attitude, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_T1 | main | Table 1, col Assigned, used AI Lower Complexity, row AI Attitude | Per-arm means | 107 | 5.554 | 1.027 | 71 | 5.542 | 0.785 | 178 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.542 (0.785)” |  |

*Why est_E53_T1 is the main estimate:* Only estimate of this subgroup mean.

### E54 — In Task1, Assigned AI but did not use it versus Not Assigned AI on AI Attitude, for Lower Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_T2 | main | Table 1, col Assigned, did not use AI Lower Complexity, row AI Attitude | Per-arm means | 107 | 5.554 | 1.027 | 35 | 5.564 | 0.991 | 142 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.564 (0.991)” |  |

*Why est_E54_T2 is the main estimate:* Only estimate of this subgroup mean.

### E55 — In Task1, Assigned AI and used it versus Not Assigned AI on AI Attitude, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_T1 | main | Table 1, col Assigned, used AI Higher Complexity, row AI Attitude | Per-arm means | 106 | 5.55 | 0.854 | 59 | 5.513 | 1.03 | 165 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.513 (1.030)” |  |

*Why est_E55_T1 is the main estimate:* Only estimate of this subgroup mean.

### E56 — In Task1, Assigned AI but did not use it versus Not Assigned AI on AI Attitude, for Higher Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_T2 | main | Table 1, col Assigned, did not use AI Higher Complexity, row AI Attitude | Per-arm means | 106 | 5.55 | 0.854 | 48 | 5.604 | 1.031 | 154 |  |  |  |  |  |  |  |  |  |  | p. 56 ✓ “5.604 (1.031)” |  |

*Why est_E56_T2 is the main estimate:* Only estimate of this subgroup mean.

### E57 — In Task1, Assigned AI and used it versus Assigned AI but did not use it on AI Attitude, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_main | main | text | Post-hoc comparison of means |  | 5.58 |  |  | 5.53 |  |  |  |  | mean_difference |  |  |  | 0.53 | .530 |  |  | p. 39 ✓ “There were no significant differences in participants’ attitude towards AI (Grassini, 2023) between the participants who used AI (mean=5.53) and those who did not (mean=5.58, p=.530).” |  |

*Why est_E57_main is the main estimate:* Only estimate for this association.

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
| incentivized | "yes" (p. 30 ✓) |
| focus_topic | "other" [proposed: psychological ownership and autonomy] (p. 7 ✓) |
| focus_topic_secondary | ["productivity"] (p. 7 ✓) |
| focus_dimension | ["supply"] (p. 7 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Excel-based DSS creation" |
| task_label | "data_analysis" (p. 28 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "closed" (p. 30 ✓) |
| task_embodiment | "remote" (p. 28 ✓) |
| task_notes | "Two tasks of differing complexity were counterbalanced." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Not Assigned AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 32 ✓) |
| sample_population | "undergraduate students at a large US state university" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 213 (p. 27 ✓) |
| arm_description | "Participants were not assigned AI assistance for the task." (p. 32 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 35 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Assigned AI and used it" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "undergraduate students at a large US state university" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 130 (p. 28 ✓) |
| arm_description | "Participants were assigned generative AI assistance (Llama-2 70b) and chose to use it." (p. 32 ✓) |
| arm_notes | "N = 71 + 59 = 130" |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 35 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Assigned AI but did not use it" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "undergraduate students at a large US state university" (p. 27 ✓) |
| sample_population_type | "students" (p. 27 ✓) |
| sample_expertise | "intermediate" (p. 27 ✓) |
| sample_representativeness | "non_representative_sample" (p. 27 ✓) |
| countries | ["United States"] (p. 27 ✓) |
| n_arm | 83 (p. 28 ✓) |
| arm_description | "Participants were assigned generative AI assistance (Llama-2 70b) but chose not to use it." (p. 32 ✓) |
| arm_notes | null |
| ai_model | "Llama-2 70b" (p. 29 ✓) |
| ai_role | "open_ended_assistance" (p. 29 ✓) |
| is_agentic | false (p. 29 ✓) |
| ai_measure | "experimental_access" (p. 35 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 102 result row(s) (29 reference-arm rows, 86 marked main). Quotes found: 213/227.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Objective Performance | Lower Complexity |  | reference | ✓ | 107 | 8.131 | 3.732 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Objective Performance |
| T1 | T1 | C | Objective Performance | Lower Complexity |  | main | ✓ | 71 | 7.324 | 4.038 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Objective Performance |
| T1 | T2 | C | Objective Performance | Lower Complexity |  | main | ✓ | 35 | 8.571 | 3.109 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row Objective Performance |
| T1 | C |  | Objective Performance | Higher Complexity |  | reference | ✓ | 106 | 5.354 | 4.583 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Objective Performance |
| T1 | T1 | C | Objective Performance | Higher Complexity |  | main | ✓ | 59 | 6.102 | 4.362 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Objective Performance |
| T1 | T2 | C | Objective Performance | Higher Complexity |  | main | ✓ | 48 | 6.25 | 4.525 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row Objective Performance |
| T1 | C |  | Objective Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Objective Performance | full sample |  | main | ✓ |  |  |  | -0.191 |  | 0.328 | Table 2, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Objective Performance | full sample |  | supporting |  |  |  |  | -0.007 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used |
| T1 | T2 | C | Objective Performance | full sample |  | main | ✓ |  |  |  | 0.114 |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used |
| T1 | T2 | C | Objective Performance | full sample |  | supporting |  |  |  |  | 0.122 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used |
| T1 | C |  | Objective Performance | Higher vs Lower Complexity |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Objective Performance | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.381 |  | 0.272 | Table 2, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Objective Performance | Higher vs Lower Complexity |  | supporting |  |  |  |  | 0.301 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Used x Task Complexity |
| T1 | T2 | C | Objective Performance | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.078 |  |  | Table 2, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T1 | T2 | C | Objective Performance | Higher vs Lower Complexity |  | supporting |  |  |  |  | 0.104 |  |  | Table 2, col Step 3: Mediated Model Objective Performance, row AI Assistance Not Used x Task Complexity |
| T1 | C |  | Perceived Performance | Lower Complexity |  | reference | ✓ | 107 | 5.941 | 1.155 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Performance |
| T1 | T1 | C | Perceived Performance | Lower Complexity |  | main | ✓ | 71 | 5.023 | 1.626 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Performance |
| T1 | T2 | C | Perceived Performance | Lower Complexity |  | main | ✓ | 35 | 6.019 | 0.997 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Performance |
| T1 | C |  | Perceived Performance | Higher Complexity |  | reference | ✓ | 106 | 4.739 | 1.847 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Performance |
| T1 | T1 | C | Perceived Performance | Higher Complexity |  | main | ✓ | 59 | 4.565 | 1.604 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Performance |
| T1 | T2 | C | Perceived Performance | Higher Complexity |  | main | ✓ | 48 | 4.826 | 1.814 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Performance |
| T1 | C |  | Perceived Performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Perceived Performance | full sample |  | main | ✓ |  |  |  | -0.549*** |  | <0.001 | Table 3, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Perceived Performance | full sample |  | supporting |  |  |  |  | -0.107 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used |
| T1 | T2 | C | Perceived Performance | full sample |  | main | ✓ |  |  |  | 0.048 |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used |
| T1 | T2 | C | Perceived Performance | full sample |  | supporting |  |  |  |  | 0.054 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used |
| T1 | C |  | Perceived Performance | Higher vs Lower Complexity |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Perceived Performance | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.472* |  | <.05 | Table 3, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Perceived Performance | Higher vs Lower Complexity |  | supporting |  |  |  |  | 0.295 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Used x Task Complexity |
| T1 | T2 | C | Perceived Performance | Higher vs Lower Complexity |  | main | ✓ |  |  |  | -0.024 |  |  | Table 3, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T1 | T2 | C | Perceived Performance | Higher vs Lower Complexity |  | supporting |  |  |  |  | 0.012 |  |  | Table 3, col Step 3: Mediated Model Perceived Performance, row AI Assistance Not Used x Task Complexity |
| T1 | C |  | Process Satisfaction | Lower Complexity |  | reference | ✓ | 107 | 5.517 | 1.091 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Process Satisfaction |
| T1 | T1 | C | Process Satisfaction | Lower Complexity |  | main | ✓ | 71 | 4.394 | 1.511 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Process Satisfaction |
| T1 | T2 | C | Process Satisfaction | Lower Complexity |  | main | ✓ | 35 | 5.314 | 1.338 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row Process Satisfaction |
| T1 | C |  | Process Satisfaction | Higher Complexity |  | reference | ✓ | 106 | 4.682 | 1.651 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Process Satisfaction |
| T1 | T1 | C | Process Satisfaction | Higher Complexity |  | main | ✓ | 59 | 4.186 | 1.654 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Process Satisfaction |
| T1 | T2 | C | Process Satisfaction | Higher Complexity |  | main | ✓ | 48 | 4.84 | 1.906 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row Process Satisfaction |
| T1 | C |  | Process Satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Process Satisfaction | full sample |  | main | ✓ |  |  |  | -0.691*** |  | <0.001 | Table 4, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Process Satisfaction | full sample |  | supporting |  |  |  |  | -0.205+ |  |  | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used |
| T1 | T2 | C | Process Satisfaction | full sample |  | main | ✓ |  |  |  | -0.157 |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used |
| T1 | T2 | C | Process Satisfaction | full sample |  | supporting |  |  |  |  | -0.156 |  |  | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used |
| T1 | C |  | Process Satisfaction | Higher vs Lower Complexity |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Process Satisfaction | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.409 |  | 0.112 | Table 4, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Process Satisfaction | Higher vs Lower Complexity |  | supporting |  |  |  |  | 0.220 |  |  | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Used x Task Complexity |
| T1 | T2 | C | Process Satisfaction | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.222 |  |  | Table 4, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T1 | T2 | C | Process Satisfaction | Higher vs Lower Complexity |  | supporting |  |  |  |  | 0.242 |  |  | Table 4, col Step 3: Mediated Model Process Satisfaction, row AI Assistance Not Used x Task Complexity |
| T1 | C |  | Perceived Efficiency | Lower Complexity |  | reference | ✓ | 107 | 5.919 | 0.855 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Efficiency |
| T1 | T1 | C | Perceived Efficiency | Lower Complexity |  | main | ✓ | 71 | 5.066 | 1.584 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Efficiency |
| T1 | T2 | C | Perceived Efficiency | Lower Complexity |  | main | ✓ | 35 | 5.838 | 0.991 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Efficiency |
| T1 | C |  | Perceived Efficiency | Higher Complexity |  | reference | ✓ | 106 | 5.138 | 1.446 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Efficiency |
| T1 | T1 | C | Perceived Efficiency | Higher Complexity |  | main | ✓ | 59 | 4.395 | 1.61 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Efficiency |
| T1 | T2 | C | Perceived Efficiency | Higher Complexity |  | main | ✓ | 48 | 5.056 | 1.8 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Efficiency |
| T1 | C |  | Perceived Efficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Perceived Efficiency | full sample |  | main | ✓ |  |  |  | -0.577*** |  | <0.01 | Table 5, col Step 1: Direct Effects, row AI Assistance Used |
| T1 | T1 | C | Perceived Efficiency | full sample |  | supporting |  |  |  |  | -0.196 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used |
| T1 | T2 | C | Perceived Efficiency | full sample |  | main | ✓ |  |  |  | -0.057 |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used |
| T1 | T2 | C | Perceived Efficiency | full sample |  | supporting |  |  |  |  | -0.080 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used |
| T1 | C |  | Perceived Efficiency | Higher vs Lower Complexity |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Perceived Efficiency | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.085 |  | 0.921 | Table 5, col Step 1: Direct Effects, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Perceived Efficiency | Higher vs Lower Complexity |  | supporting |  |  |  |  | -0.054 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Used x Task Complexity |
| T1 | T2 | C | Perceived Efficiency | Higher vs Lower Complexity |  | main | ✓ |  |  |  | -0.014 |  |  | Table 5, col Step 1: Direct Effects, row AI Assistance Not Used x Task Complexity |
| T1 | T2 | C | Perceived Efficiency | Higher vs Lower Complexity |  | supporting |  |  |  |  | 0.009 |  |  | Table 5, col Step 3: Mediated Model Perceived Efficiency, row AI Assistance Not Used x Task Complexity |
| T1 | C |  | Psychological Ownership | Lower Complexity |  | reference | ✓ | 107 | 5.129 | 1.455 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Psychological Ownership |
| T1 | T1 | C | Psychological Ownership | Lower Complexity |  | main | ✓ | 71 | 3.729 | 1.359 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Psychological Ownership |
| T1 | T2 | C | Psychological Ownership | Lower Complexity |  | main | ✓ | 35 | 4.979 | 1.412 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row Psychological Ownership |
| T1 | C |  | Psychological Ownership | Higher Complexity |  | reference | ✓ | 106 | 4.943 | 1.477 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Psychological Ownership |
| T1 | T1 | C | Psychological Ownership | Higher Complexity |  | main | ✓ | 59 | 4.144 | 1.351 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Psychological Ownership |
| T1 | T2 | C | Psychological Ownership | Higher Complexity |  | main | ✓ | 48 | 4.688 | 1.638 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row Psychological Ownership |
| T1 | C |  | Psychological Ownership | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used |
| T1 | T1 | C | Psychological Ownership | full sample |  | main | ✓ |  |  |  | -0.910*** |  | <0.001 | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used |
| T1 | T2 | C | Psychological Ownership | full sample |  | main | ✓ |  |  |  | -0.113 |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used |
| T1 | C |  | Psychological Ownership | Higher vs Lower Complexity |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Psychological Ownership | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.429+ |  | 0.263 | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Used x Task Complexity |
| T1 | T2 | C | Psychological Ownership | Higher vs Lower Complexity |  | main | ✓ |  |  |  | -0.109 |  |  | Table 2, col Step 2: Effects on Mediators Psychological Ownership, row AI Assistance Not Used x Task Complexity |
| T1 | C |  | Perceived Autonomy | Lower Complexity |  | reference | ✓ | 107 | 5.607 | 0.972 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Autonomy |
| T1 | T1 | C | Perceived Autonomy | Lower Complexity |  | main | ✓ | 71 | 4.493 | 1.517 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Autonomy |
| T1 | T2 | C | Perceived Autonomy | Lower Complexity |  | main | ✓ | 35 | 5.362 | 1.381 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Autonomy |
| T1 | C |  | Perceived Autonomy | Higher Complexity |  | reference | ✓ | 106 | 5.536 | 1.228 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Autonomy |
| T1 | T1 | C | Perceived Autonomy | Higher Complexity |  | main | ✓ | 59 | 4.856 | 1.387 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Autonomy |
| T1 | T2 | C | Perceived Autonomy | Higher Complexity |  | main | ✓ | 48 | 5.514 | 1.441 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Autonomy |
| T1 | C |  | Perceived Autonomy | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used |
| T1 | T1 | C | Perceived Autonomy | full sample |  | main | ✓ |  |  |  | -0.846*** |  | <0.001 | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used |
| T1 | T2 | C | Perceived Autonomy | full sample |  | main | ✓ |  |  |  | -0.145 |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used |
| T1 | C |  | Perceived Autonomy | Higher vs Lower Complexity |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity |
| T1 | T1 | C | Perceived Autonomy | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.366 |  | 0.376 | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Used x Task Complexity |
| T1 | T2 | C | Perceived Autonomy | Higher vs Lower Complexity |  | main | ✓ |  |  |  | 0.098 |  |  | Table 2, col Step 2: Effects on Mediators Perceived Autonomy, row AI Assistance Not Used x Task Complexity |
| T1 | C |  | Perceived Task Complexity | Lower Complexity |  | reference | ✓ | 107 | 2.949 | 1.182 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Task Complexity |
| T1 | T1 | C | Perceived Task Complexity | Lower Complexity |  | main | ✓ | 71 | 3.232 | 1.297 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row Perceived Task Complexity |
| T1 | T2 | C | Perceived Task Complexity | Lower Complexity |  | main | ✓ | 35 | 3.164 | 1.618 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row Perceived Task Complexity |
| T1 | C |  | Perceived Task Complexity | Higher Complexity |  | reference | ✓ | 106 | 4.059 | 1.446 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Task Complexity |
| T1 | T1 | C | Perceived Task Complexity | Higher Complexity |  | main | ✓ | 59 | 3.983 | 1.329 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row Perceived Task Complexity |
| T1 | T2 | C | Perceived Task Complexity | Higher Complexity |  | main | ✓ | 48 | 3.995 | 1.508 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row Perceived Task Complexity |
| T1 | C |  | AI Attitude | Lower Complexity |  | reference | ✓ | 107 | 5.554 | 1.027 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row AI Attitude |
| T1 | T1 | C | AI Attitude | Lower Complexity |  | main | ✓ | 71 | 5.542 | 0.785 |  |  |  | Table 1, col Assigned, used AI Lower Complexity, row AI Attitude |
| T1 | T2 | C | AI Attitude | Lower Complexity |  | main | ✓ | 35 | 5.564 | 0.991 |  |  |  | Table 1, col Assigned, did not use AI Lower Complexity, row AI Attitude |
| T1 | C |  | AI Attitude | Higher Complexity |  | reference | ✓ | 106 | 5.55 | 0.854 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row AI Attitude |
| T1 | T1 | C | AI Attitude | Higher Complexity |  | main | ✓ | 59 | 5.513 | 1.03 |  |  |  | Table 1, col Assigned, used AI Higher Complexity, row AI Attitude |
| T1 | T2 | C | AI Attitude | Higher Complexity |  | main | ✓ | 48 | 5.604 | 1.031 |  |  |  | Table 1, col Assigned, did not use AI Higher Complexity, row AI Attitude |
| T1 | T2 |  | AI Attitude | full sample |  | reference | ✓ |  | 5.58 |  |  |  |  | text |
| T1 | T1 | T2 | AI Attitude | full sample |  | main | ✓ |  | 5.53 |  |  |  | 0.53 | text |

### Checks: 47 failing, 177 warnings

- **fail** `tasks[0].results[7].effect` quote_not_found: quote not found in the PDF text (p. 56): "-0.191 | Contrary to our expectations, AI assistance did not significantly affect objective performance (p = 0.328)"
- **fail** `tasks[0].results[12].effect` quote_not_found: quote not found in the PDF text (p. 56): "0.381 | Step 1 across the outcome variables also shows that there is no significant effect of the interaction between us"
- **fail** `tasks[0].results[23].effect` quote_not_found: quote not found in the PDF text (p. 57): "-0.549*** | observed a significant negative main effect of AI assistance on perceived performance (p < 0.001)"
- **fail** `tasks[0].results[39].stats` quote_not_found: quote not found in the PDF text (p. 58): "-0.691*** | observed a significant negative main effect of AI assistance on ... process satisfaction (p < 0.001)"
- **fail** `tasks[0].results[39].effect` quote_not_found: quote not found in the PDF text (p. 58): "-0.691*** | observed a significant negative main effect of AI assistance on ... process satisfaction (p < 0.001)"
- **fail** `tasks[0].results[44].stats` quote_not_found: quote not found in the PDF text (p. 58): "0.409 | interaction between use of AI assistance and task complexity across ... process satisfaction (p = 0.112)"
- **fail** `tasks[0].results[44].effect` quote_not_found: quote not found in the PDF text (p. 58): "0.409 | interaction between use of AI assistance and task complexity across ... process satisfaction (p = 0.112)"
- **fail** `tasks[0].results[55].effect` quote_not_found: quote not found in the PDF text (p. 59): "-0.577*** | observed a significant negative main effect of AI assistance on ... perceived efficiency (p < 0.01)."
- **fail** `tasks[0].results[60].stats` quote_not_found: quote not found in the PDF text (p. 59): "0.085 | interaction between use of AI assistance and task complexity across ... perceived efficiency (p = 0.921)."
- **fail** `tasks[0].results[60].effect` quote_not_found: quote not found in the PDF text (p. 59): "0.085 | interaction between use of AI assistance and task complexity across ... perceived efficiency (p = 0.921)."
- **fail** `tasks[0].results[71].stats` quote_not_found: quote not found in the PDF text (p. 56): "-0.910*** | Step 2 revealed a significant negative effect of AI assistance use on the two mediators, i.e., psychological"
- **fail** `tasks[0].results[71].effect` quote_not_found: quote not found in the PDF text (p. 56): "-0.910*** | Step 2 revealed a significant negative effect of AI assistance use on the two mediators, i.e., psychological"
- **fail** `tasks[0].results[74].effect` quote_not_found: quote not found in the PDF text (p. 56): "0.429+ | The interaction effect of AI assistance and task complexity on psychological ownership, in Step 2, was not sign"
- **fail** `tasks[0].results[86].effect` quote_not_found: quote not found in the PDF text (p. 56): "0.366 | The interaction effect of AI assistance utilization and task complexity on autonomy, in Step 2, was not signific"
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 130 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 8.131 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 3.732 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 5.354 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 4.583 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 5.941 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 1.155 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 4.739 does not appear in its quote
- **fail** `tasks[0].results[19].stats:sd` number_not_in_quote: sd = 1.847 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 5.517 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 1.091 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 4.682 does not appear in its quote
- **fail** `tasks[0].results[35].stats:sd` number_not_in_quote: sd = 1.651 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 5.919 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 0.855 does not appear in its quote
- **fail** `tasks[0].results[51].stats:mean` number_not_in_quote: mean = 5.138 does not appear in its quote
- **fail** `tasks[0].results[51].stats:sd` number_not_in_quote: sd = 1.446 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 5.129 does not appear in its quote
- **fail** `tasks[0].results[64].stats:sd` number_not_in_quote: sd = 1.455 does not appear in its quote
- **fail** `tasks[0].results[67].stats:mean` number_not_in_quote: mean = 4.943 does not appear in its quote
- **fail** `tasks[0].results[67].stats:sd` number_not_in_quote: sd = 1.477 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 5.607 does not appear in its quote
- **fail** `tasks[0].results[76].stats:sd` number_not_in_quote: sd = 0.972 does not appear in its quote
- **fail** `tasks[0].results[79].stats:mean` number_not_in_quote: mean = 5.536 does not appear in its quote
- **fail** `tasks[0].results[79].stats:sd` number_not_in_quote: sd = 1.228 does not appear in its quote
- **fail** `tasks[0].results[88].stats:mean` number_not_in_quote: mean = 2.949 does not appear in its quote
- **fail** `tasks[0].results[88].stats:sd` number_not_in_quote: sd = 1.182 does not appear in its quote
- **fail** `tasks[0].results[91].stats:mean` number_not_in_quote: mean = 4.059 does not appear in its quote
- **fail** `tasks[0].results[91].stats:sd` number_not_in_quote: sd = 1.446 does not appear in its quote
- **fail** `tasks[0].results[94].stats:mean` number_not_in_quote: mean = 5.554 does not appear in its quote
- **fail** `tasks[0].results[94].stats:sd` number_not_in_quote: sd = 1.027 does not appear in its quote
- **fail** `tasks[0].results[97].stats:mean` number_not_in_quote: mean = 5.55 does not appear in its quote
- **fail** `tasks[0].results[97].stats:sd` number_not_in_quote: sd = 0.854 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 71 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 178 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 35 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 106 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 165 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 48 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 154 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 71 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 178 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 35 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 106 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 165 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 48 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 154 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 71 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 178 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 35 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 106 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 59 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 165 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 48 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 154 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 107 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 71 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` n_not_in_quote: n_obs = 178 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 35 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:n_obs` number_on_page_not_in_quote: n_obs = 142 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 106 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 8 of 8
- estimands: 57 in both runs, 0 only here, 0 only in r2
- estimates: 73 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 24/24
- design cells over 0 runs and the primary: 39 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also yes (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
