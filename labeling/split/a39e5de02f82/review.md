# Split extraction, a trial — Decision Making on Draft: Human-AI Collaboration in Supply Chains (a39e5de02f82)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 117,423 input and 79,558 output tokens, about $1.19. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Beer Game Study 1 | Participants played the Beer Game in four-role supply chains and were randomly assigned by segment to receive free-form qualitative AI advice, quantitative AI advice, or no AI advice. Post-game quiz on learning was measured afterwards without AI. | 189 undergraduates from a business school program | p. 8 ✓ “In our first study, we recruited 189 undergraduates from a business school program at a large public university. Participants were split into groups of one to three and randomly assigned to a role within a supply chain.” |
| T2 | Beer Game Study 2 | Participants played the Beer Game individually in a custom application where supply chains were randomly assigned to no recommendation, a standard algorithm recommendation, or a standard algorithm recommendation with a generative AI amendment. Post-game quiz on learning was measured afterwards without AI. | 204 undergraduate students from a business school program | p. 17 ✓ “We recruited 204 undergraduate students from a business school program at a large public university. Participants played individually through a custom Beer Game application developed for this project.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | no AI advisor | undergraduates assigned to control segments |  |  | p. 9 ✓ “Participants in control segments were instructed not to use external AI tools during gameplay and were closely monitored by proctors.” |
| T1 | T1 |  |  | Qualitative AI | qualitative AI advisor providing directional guidance without an exact order quantity | undergraduates assigned to qualitative AI segments |  |  | p. 9 ✓ “the qualitative advisor offered only logical guidance for the ordering decision, with no explicit numerical order recommendation.” |
| T2 | T1 |  |  | Quantitative AI | quantitative AI advisor providing explicit numerical ordering guidance | undergraduates assigned to quantitative AI segments |  |  | p. 9 ✓ “the quantitative advisor provided explicit numerical ordering guidance with a brief rationale.” |
| C2 | T2 | yes | no_ai_concurrent | Control | no order recommendation | undergraduates in control supply chains |  |  | p. 18 ✓ “In the control condition, participants received no order recommendation and submitted weekly orders using only their local game state.” |
| T3 | T2 |  |  | Std. Algorithm | standard algorithmic order suggestion based on an adaptive base-stock rule | undergraduates in Std. Algorithm supply chains |  |  | p. 18 ✓ “In Treatment 1, participants received a standard algorithmic order suggestion based on a transparent adaptive base-stock rule.” |
| T4 | T2 |  |  | Std. Algorithm with AI | both the standard algorithmic suggestion and an AI-adjusted suggestion | undergraduates in Std. Algorithm with AI supply chains |  |  | p. 18 ✓ “In Treatment 2, participants received both the standard algorithmic suggestion and an AI-adjusted suggestion.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Weekly Cost | $ | down | performance | other | other | worker | calculated using holding costs for excess inventory and backorder costs for unmet demand | p. 7 ✓ “Weekly cost is calculated using the common Beer Game cost structure described above, with holding costs for excess inventory and backorder costs for unmet demand.” |
| O2 | Average variance of orders placed (AVPO) | variance | down | performance | dispersion | performance_dispersion | worker | time-series variance of placed orders for a given role | p. 7 ✓ “Order volatility is measured using the average variance of orders placed (AVPO), calculated at the role level over the course of the game” |
| O3 | Order Volume | units | neutral | performance | output_count | productivity_time (from the kind; the model said other) | worker | the order placed by the participant in that week | p. 13 ✓ “Let Order_ict denote the order placed by role i in chain c during week t.” |
| O4 | Absolute Order Deviation | units | down | performance | other | productivity_quality | worker | absolute difference between the realized order and the adaptive base-stock benchmark | p. 33 ✓ “We measure order deviation as the absolute difference between the realized order and this benchmark: Deviation_ict = \|O_ict - O*_ict\|.” |
| O5 | Helpfulness rating | 1-5 scale | up | subjective |  | secondary_outcome | worker | self-reported rating on a 5-point scale | p. 8 ✓ “Participants who received advice also rated the helpfulness of the advice on a 5-point scale.” |
| O6 | Standard Algorithm Deviation | units | down | performance | other | productivity_quality | worker | absolute distance between the participant’s order and the displayed standard algorithmic recommendation | p. 20 ✓ “Standard algorithm deviation (StdAlgDeviation) is the absolute distance between the participant’s order and the displayed standard algorithmic recommendation” |
| O7 | AI Amendment Weight | index (0 to 1) | neutral | behaviour |  | adoption_usage | worker | ratio measuring extent to which participants move from the standard algorithm recommendation toward the AI-amended recommendation | p. 20 ✓ “we define an AI amendment weight as AIWeight_ict = min{1, max{0, (O_ict - O^StdAlg_ict)/(O^AI_ict - O^StdAlg_ict)}}.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Table B4 | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for full sample. | p. 11 ✓ “In the baseline model in column (1), qualitative AI assistance is associated with significantly lower weekly costs relative to control” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Table B4 | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for full sample. | p. 11 ✓ “whereas quantitative AI assistance is associated with significantly higher weekly costs relative to control” |
| E3 | T1 | C vs C | O1 | by L1 Qualitative Neighbors |  | association |  | Table 1 | In Beer Game Study 1, Control versus Control on Weekly Cost, for by L1 Qualitative Neighbors. | p. 11 ✓ “Having an immediately adjacent qualitative-treated neighbor increases weekly cost by 102.1” |
| E4 | T1 | C vs C | O1 | by L1 Quantitative Neighbors |  | association |  | Table 1 | In Beer Game Study 1, Control versus Control on Weekly Cost, for by L1 Quantitative Neighbors. | p. 11 ✓ “while an immediately adjacent quantitative-treated neighbor increases weekly cost by 50.71” |
| E5 | T1 | C vs C | O1 | by L2 Qualitative Neighbors |  | association |  | Table 1 | In Beer Game Study 1, Control versus Control on Weekly Cost, for by L2 Qualitative Neighbors. | p. 11 ✓ “The small and statistically insignificant coefficients on more distant treated neighbors suggest that these externalities attenuate” |
| E6 | T1 | C vs C | O1 | by L2 Quantitative Neighbors |  | association |  | Table 1 | In Beer Game Study 1, Control versus Control on Weekly Cost, for by L2 Quantitative Neighbors. | p. 11 ✓ “The small and statistically insignificant coefficients on more distant treated neighbors suggest that these externalities attenuate” |
| E7 | T1 | C vs C | O3 | by Inventory/Backlog |  | association |  | Table 2 | In Beer Game Study 1, Control versus Control on Order Volume, for by Inventory/Backlog. | p. 13 ✓ “The baseline model in column (1) estimates how participants in the control condition map locally available information into orders on average” |
| E8 | T1 | C vs C | O3 | by Outstanding Orders |  | association |  | Table 2 | In Beer Game Study 1, Control versus Control on Order Volume, for by Outstanding Orders. | p. 13 ✓ “At the same time, the coefficient on outstanding orders is positive, highly significant” |
| E9 | T1 | C vs C | O3 | by Downstream Demand |  | association |  | Table 2 | In Beer Game Study 1, Control versus Control on Order Volume, for by Downstream Demand. | p. 13 ✓ “while the coefficient on downstream demand is also small” |
| E10 | T1 | T1 vs C | O3 | by Outstanding Orders |  | interaction |  | Table 2 | In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for by Outstanding Orders. | p. 13 ✓ “The interaction between outstanding orders and qualitative treatment is large and negative” |
| E11 | T1 | T2 vs C | O3 | by Outstanding Orders |  | interaction |  | Table 2 | In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for by Outstanding Orders. | p. 13 ✓ “and the corresponding interaction for quantitative treatment is also negative” |
| E12 | T1 | T1 vs C | O3 | by Downstream Demand |  | interaction |  | Table 2 | In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for by Downstream Demand. | p. 14 ✓ “In addition, the qualitative advisor substantially increases responsiveness to downstream demand: the interaction term is positive” |
| E13 | T1 | T2 vs C | O3 | by Downstream Demand |  | interaction |  | Table 2 | In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for by Downstream Demand. | p. 14 ✓ “By contrast, the quantitative advisor shows a weaker and statistically insignificant change on this margin.” |
| E14 | T1 | T1 vs C | O3 | by Inventory/Backlog |  | interaction |  | Table 2 | In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for by Inventory/Backlog. | p. 14 ✗ “The interaction between inventory/backlog and qualitative” |
| E15 | T1 | T2 vs C | O3 | by Inventory/Backlog |  | interaction |  | Table 2 | In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for by Inventory/Backlog. | p. 14 ✗ “The interaction between inventory/backlog and quantitative” |
| E16 | T1 | T1 vs C | O1 | by AI Engagement |  | interaction |  | Figure 3, Table B4 | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for by AI Engagement. | p. 15 ✓ “We include fixed effects and spillover controls as in the main specification.” |
| E17 | T1 | T2 vs C | O1 | by AI Engagement |  | interaction |  | Figure 3, Table B4 | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for by AI Engagement. | p. 15 ✓ “Second, quantitative AI performs worse at low levels of engagement but improves as engagement increases” |
| E18 | T2 | T3 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 3 | In Beer Game Study 2, Std. Algorithm versus Control on Weekly Cost, for full sample. | p. 21 ✓ “The standard algorithm recommendation reduces weekly cost by 5.954” |
| E19 | T2 | T4 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 3 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Weekly Cost, for full sample. | p. 21 ✓ “while the standard-algorithm-plus-AI condition reduces weekly cost by 8.634” |
| E20 | T2 | T4 vs T3 | O1 | full sample |  | ai_vs_ai |  | Table 3, Table 4 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for full sample. | p. 21 ✓ “Treatment 2 lowers weekly cost by an additional 2.680 relative to Treatment 1” |
| E21 | T2 | T3 vs T3 | O1 | by StdAlgDeviation |  | association |  | Table 4 | In Beer Game Study 2, Std. Algorithm versus Std. Algorithm on Weekly Cost, for by StdAlgDeviation. | p. 21 ✓ “greater distance from the standard algorithm recommendation is associated with higher weekly cost” |
| E22 | T2 | T4 vs T4 | O1 | by AI Amendment Weight |  | association |  | Table 4 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm with AI on Weekly Cost, for by AI Amendment Weight. | p. 21 ✓ “In column (2), AIWeight_ict is negative and significant.” |
| E23 | T2 | C2 vs C2 | O3 | by Downstream Demand |  | association |  | Table 5 | In Beer Game Study 2, Control versus Control on Order Volume, for by Downstream Demand. | p. 23 ✓ “Control participants respond strongly to downstream demand” |
| E24 | T2 | C2 vs C2 | O3 | by Inventory/Backlog |  | association |  | Table 5 | In Beer Game Study 2, Control versus Control on Order Volume, for by Inventory/Backlog. | p. 23 ✓ “while inventory/backlog has little independent association with order volume.” |
| E25 | T2 | C2 vs C2 | O3 | by Outstanding Orders |  | association |  | Table 5 | In Beer Game Study 2, Control versus Control on Order Volume, for by Outstanding Orders. | p. 23 ✓ “At the same time, outstanding orders are positively associated with orders placed” |
| E26 | T2 | T3 vs C2 | O3 | by Outstanding Orders |  | interaction |  | Table 5 | In Beer Game Study 2, Std. Algorithm versus Control on Order Volume, for by Outstanding Orders. | p. 23 ✓ “Both recommendation treatments reduce the positive response to outstanding orders: the interaction is negative for Treatment 1” |
| E27 | T2 | T4 vs C2 | O3 | by Outstanding Orders |  | interaction |  | Table 5 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Order Volume, for by Outstanding Orders. | p. 23 ✓ “and even more negative for Treatment 2” |
| E28 | T2 | T3 vs C2 | O3 | by Downstream Demand |  | interaction |  | Table 5 | In Beer Game Study 2, Std. Algorithm versus Control on Order Volume, for by Downstream Demand. | p. 23 ✓ “Both treatments also increase responsiveness to downstream demand” |
| E29 | T2 | T4 vs C2 | O3 | by Downstream Demand |  | interaction |  | Table 5 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Order Volume, for by Downstream Demand. | p. 23 ✓ “Both treatments also increase responsiveness to downstream demand” |
| E30 | T2 | T4 vs T3 | O6 | full sample |  | ai_vs_ai |  | Table 6 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Standard Algorithm Deviation, for full sample. | p. 26 ✓ “These results show that Treatment 2 participants deviate 3.886 fewer units from the displayed benchmark than Treatment 1 participants” |
| E31 | T1 | T2 vs T1 | O5 | full sample |  | ai_vs_ai |  | Table B2 | In Beer Game Study 1, Quantitative AI versus Qualitative AI on Helpfulness rating, for full sample. | p. 34 ✓ “participants assigned to the quantitative AI condition rated the advisor as significantly more helpful than those assigned to the qualitative AI condition” |
| E32 | T2 | T3 vs T4 | O5 | full sample |  | ai_vs_ai |  | Table D6 | In Beer Game Study 2, Std. Algorithm versus Std. Algorithm with AI on Helpfulness rating, for full sample. | p. 39 ✓ “The Treatment 1 coefficient is small and statistically insignificant in both specifications, indicating no evidence that adding the AI recommendation reduced perceived helpfulness” |
| E33 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table B1 | In Beer Game Study 1, Qualitative AI versus Control on Absolute Order Deviation, for full sample. | p. 33 ✓ “Table B1 shows that qualitative AI consistently reduces absolute deviation from the adaptive benchmark across EWMA specifications” |
| E34 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table B1 | In Beer Game Study 1, Quantitative AI versus Control on Absolute Order Deviation, for full sample. | p. 33 ✓ “Table B1 shows that qualitative AI consistently reduces absolute deviation from the adaptive benchmark across EWMA specifications, whereas quantitative AI does not.” |
| E35 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Beer Game Study 1, Qualitative AI versus Control on Average variance of orders placed (AVPO), for full sample. | p. 10 ✓ “The figure illustrates how advisor format and treatment location correspond to differences in ordering variability across the supply chain.” |
| E36 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Beer Game Study 1, Quantitative AI versus Control on Average variance of orders placed (AVPO), for full sample. | p. 10 ✓ “The figure illustrates how advisor format and treatment location correspond to differences in ordering variability across the supply chain.” |
| E37 | T2 | T3 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Beer Game Study 2, Std. Algorithm versus Control on Average variance of orders placed (AVPO), for full sample. | p. 21 ✓ “The figure plots the log-transformed mean average variance of orders placed (AVPO) by role and treatment condition.” |
| E38 | T2 | T4 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Average variance of orders placed (AVPO), for full sample. | p. 21 ✓ “The Treatment 2 (Std. Algorithm with AI) condition shows lower mean order variance than the other conditions.” |
| E39 | T2 | T4 vs T4 | O7 | full sample |  | none |  | Figure 6 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm with AI on AI Amendment Weight, for full sample. | p. 26 ✓ “The right panel plots mean AI amendment weight by game phase among observations where the AI differed from the standard algorithm.” |

## b. The exhibits as printed

### Table 1 (p. 12) — Study 1: Role Treatment and Spillover Effects on Cost

Cells found on the page: 36/36 (table_cells).

|  | (1) DV: Cost | (2) DV: Cost |
|---|---|---|
| Baseline | Control | Control |
| T1: Qualitative AI | −38.72 ** | −154.3 * |
| T1: Qualitative AI (SE) | (13.26) | (61.58) |
| T2: Quantitative AI | 48.42 * | 13.52 |
| T2: Quantitative AI (SE) | (21.51) | (24.59) |
| L1 Qualitative Neighbors (QualNeighbors (1)) |  | 102.1 * |
| L1 Qualitative Neighbors (QualNeighbors (1)) (SE) |  | (47.35) |
| L1 Quantitative Neighbors (QuantNeighbors (1)) |  | 50.71 * |
| L1 Quantitative Neighbors (QuantNeighbors (1)) (SE) |  | (24.79) |
| L2 Qualitative Neighbors (QualNeighbors (2)) |  | −6.842 |
| L2 Qualitative Neighbors (QualNeighbors (2)) (SE) |  | (17.03) |
| L2 Quantitative Neighbors (QuantNeighbors (2)) |  | −41.16 |
| L2 Quantitative Neighbors (QuantNeighbors (2)) (SE) |  | (26.76) |
| Fixed Effects: |  |  |
| Role-position | ✓ | ✓ |
| Week | ✓ | ✓ |
| Observations | 2,858 | 2,858 |
| R2 | 0.09181 | 0.09647 |
| Within R2 | 0.00562 | 0.01073 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. All models include role-position and week fixed effects and are robust to inclusion of player group size as a control.

### Table 2 (p. 14) — Study 1: Treatment Effect on Order Volume – Behavioral Causes of the Bullwhip Effect

Cells found on the page: 40/40 (table_cells).

|  | (1) DV: Order | (2) DV: Order |
|---|---|---|
| Inventory/Backlog | −0.0723 | −0.0675 |
| Inventory/Backlog (SE) | (0.1142) | (0.1146) |
| Outstanding Orders | 0.3445 *** | 0.3426 *** |
| Outstanding Orders (SE) | (0.0812) | (0.0821) |
| Downstream Demand | 0.0524 | 0.0599 |
| Downstream Demand (SE) | (0.1618) | (0.1589) |
| T1: Qualitative AI |  | 68.71 ** |
| T1: Qualitative AI (SE) |  | (26.65) |
| T2: Quantitative AI |  | 76.40 ** |
| T2: Quantitative AI (SE) |  | (24.59) |
| Inventory/Backlog × Qualitative |  | 0.1107 |
| Inventory/Backlog × Qualitative (SE) |  | (0.1878) |
| Inventory/Backlog × Quantitative |  | −0.3018 . |
| Inventory/Backlog × Quantitative (SE) |  | (0.1773) |
| Outstanding Orders × Qualitative |  | −0.3530 *** |
| Outstanding Orders × Qualitative (SE) |  | (0.0824) |
| Outstanding Orders × Quantitative |  | −0.2239 * |
| Outstanding Orders × Quantitative (SE) |  | (0.1030) |
| Downstream Demand × Qualitative |  | 0.9657 *** |
| Downstream Demand × Qualitative (SE) |  | (0.2638) |
| Downstream Demand × Quantitative |  | 0.3449 |
| Downstream Demand × Quantitative (SE) |  | (0.3359) |
| Role-position Fixed Effects | ✓ | ✓ |
| Week Fixed Effects | ✓ | ✓ |
| Treated-neighbor controls |  | ✓ |
| Observations | 1,542 | 2,858 |
| R2 | 0.54827 | 0.51423 |
| Within R2 | 0.52676 | 0.49376 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. Column (1) is estimated on the Control group only. Column (2) is estimated on all treatment conditions, omits the Control group as the reference category, and includes all spillover controls.

### Table 3 (p. 22) — Study 2: Treatment Effects on Weekly Cost

Cells found on the page: 16/16 (table_cells).

|  | (1) DV: Cost |
|---|---|
| Baseline | Control |
| T1: Std. Algorithm | −5.954 ** |
| T1: Std. Algorithm (SE) | (2.036) |
| T2: Std. Algorithm with AI | −8.634 *** |
| T2: Std. Algorithm with AI (SE) | (1.905) |
| Role-position Fixed Effects | ✓ |
| Week Fixed Effects | ✓ |
| Observations | 4,966 |
| R2 | 0.19477 |
| Within R2 | 0.00477 |
| T2 − T1 | −2.680 * |
| p-value | 0.0247 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. The final two rows report a statistical test of equality between the T1: Std. Algorithm and T2: Std. Algorithm with AI coefficients.

### Table 4 (p. 22) — Study 2: Recommendation Adherence and Weekly Cost

Cells found on the page: 24/24 (table_cells).

|  | (1) DV: Weekly Cost | (2) DV: Weekly Cost |
|---|---|---|
| Baseline | T1: Std. Algorithm | T1: Std. Algorithm |
| T2: Std. Algorithm + AI | −1.939 . | −0.9129 |
| T2: Std. Algorithm + AI (SE) | (1.148) | (1.263) |
| Deviation from T1 (StdAlgDeviation ict) | 0.1970 ** | 0.2050 ** |
| Deviation from T1 (StdAlgDeviation ict) (SE) | (0.0737) | (0.0741) |
| AI Amendment Weight (AIWeight ict) |  | −5.199 ** |
| AI Amendment Weight (AIWeight ict) (SE) |  | (1.579) |
| Role-position Fixed Effects | ✓ | ✓ |
| Week Fixed Effects | ✓ | ✓ |
| Observations | 3,216 | 3,216 |
| R2 | 0.36444 | 0.36544 |
| Within R2 | 0.01260 | 0.01416 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. Models include only treated orders.

### Table 5 (p. 24) — Study 2: Treatment Effect on Order Volume – Behavioral Causes of the Bullwhip Effect

Cells found on the page: 52/52 (table_cells).

|  | (1) DV: Order | (2) DV: Order |
|---|---|---|
| Sample | Control only | All conditions |
| Inventory/Backlog | 0.0187 | 0.0152 |
| Inventory/Backlog (SE) | (0.0353) | (0.0347) |
| Outstanding Orders | 0.1214 *** | 0.1217 *** |
| Outstanding Orders (SE) | (0.0223) | (0.0219) |
| Downstream Demand | 0.9981 *** | 1.004 *** |
| Downstream Demand (SE) | (0.1839) | (0.1810) |
| T1: Std. Algorithm |  | −2.637 |
| T1: Std. Algorithm (SE) |  | (3.916) |
| T2: Std. Algorithm with AI |  | 0.0189 |
| T2: Std. Algorithm with AI (SE) |  | (2.495) |
| Inventory/Backlog × T1 |  | −0.0598 |
| Inventory/Backlog × T1 (SE) |  | (0.0403) |
| Inventory/Backlog × T2 |  | −0.0687 . |
| Inventory/Backlog × T2 (SE) |  | (0.0370) |
| Outstanding Orders × T1 |  | −0.1424 * |
| Outstanding Orders × T1 (SE) |  | (0.0571) |
| Outstanding Orders × T2 |  | −0.2156 *** |
| Outstanding Orders × T2 (SE) |  | (0.0452) |
| Downstream Demand × T1 |  | 0.8019 * |
| Downstream Demand × T1 (SE) |  | (0.3447) |
| Downstream Demand × T2 |  | 0.7978 ** |
| Downstream Demand × T2 (SE) |  | (0.2424) |
| Role-position Fixed Effects | ✓ | ✓ |
| Week Fixed Effects | ✓ | ✓ |
| Observations | 1,750 | 4,966 |
| R2 | 0.59752 | 0.64877 |
| Within R2 | 0.54582 | 0.63433 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. Column (1) is estimated using only the Control group. Column (2) is estimated using all treatment conditions, with Control as the omitted reference category.

### Table 6 (p. 25) — Study 2: Treatment 2 Effects on Displayed Benchmark Adherence

Cells found on the page: 10/10 (table_cells).

|  | (1) DV: Benchmark Dev. |
|---|---|
| Baseline | Treatment 1 |
| T2: Std. Algorithm with AI | −3.886 *** |
| T2: Std. Algorithm with AI (SE) | (0.6113) |
| Role-position Fixed Effects | ✓ |
| Week Fixed Effects | ✓ |
| Observations | 3,216 |
| R2 | 0.06953 |
| Within R2 | 0.01187 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. The sample includes observations where the benchmark recommendation was displayed.

### Table B1 (p. 33) — Sensitivity of Treatment Effects on Absolute Order Deviation to EWMA Smoothing

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) |
|---|---|---|---|---|---|---|
| λ | 0.1 | 0.3 | 0.5 | 0.7 | 0.9 | 1.0 |
| Ta | 9.00 | 2.33 | 1.00 | 0.43 | 0.11 | 0.00 |
| Baseline: Control |  |  |  |  |  |  |
| T1: Qualitative AI | −62.22 * | −71.02 * | −81.76 * | −91.51 * | −98.14 * | −99.79 * |
| T1: Qualitative AI (SE) | (25.86) | (31.05) | (35.97) | (40.58) | (45.18) | (47.65) |
| T2: Quantitative AI | −9.224 | −8.318 | −6.187 | −8.022 | −9.868 | −10.37 |
| T2: Quantitative AI (SE) | (21.25) | (28.14) | (34.17) | (39.05) | (43.62) | (45.99) |
| Role-position Fixed Effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Week Fixed Effects | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Observations | 2,858 | 2,858 | 2,858 | 2,858 | 2,858 | 2,858 |
| R2 | 0.04092 | 0.03902 | 0.03600 | 0.03287 | 0.02975 | 0.02795 |
| Within R2 | 0.00171 | 0.00142 | 0.00136 | 0.00130 | 0.00118 | 0.00109 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. Absolute order deviation (Deviation ict) is the outcome. Ta denotes the average demand information age in weeks, computed as (1−λ)/λ. For example, Ta = 0 indicates that only the current demand signal is incorporated into the forecast.

### Table B2 (p. 34) — Study 1: Effect of Quantitative AI on Perceived Helpfulness

Cells found on the page: 7/7 (table_cells).

|  | (1) DV: Helpfulness |
|---|---|
| Baseline | Qualitative AI |
| Quantitative AI | 0.6441 * |
| Quantitative AI (SE) | (0.2612) |
| Role Fixed Effects | ✓ |
| Observations | 80 |
| R2 | 0.13091 |
| Within R2 | 0.06906 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1.

### Table B3 (p. 35) — Study 1: Treatment Effects on Post-Game Learning

Cells found on the page: 12/12 (table_cells).

|  | (1) DV: Correctness |
|---|---|
| Baseline | Control |
| T1: Qualitative AI | −0.4479 |
| T1: Qualitative AI (SE) | (0.2796) |
| T2: Quantitative AI | −0.4501 . |
| T2: Quantitative AI (SE) | (0.2486) |
| Participant Random Effect Intercept | ✓ |
| Observations | 539 |
| Log Likelihood | −319.87 |
| AIC | 647.75 |
| BIC | 664.90 |

*Notes:* Standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. The model is a mixed-effects logit with a random intercept for participant.

### Table B4 (p. 36) — AI Engagement and Treatment Effects on Cost

Cells found on the page: 17/17 (table_cells).

|  | (1) DV: Cost |
|---|---|
| Baseline | Control |
| T1: Qualitative AI | −144.5 * |
| T1: Qualitative AI (SE) | (70.68) |
| T2: Quantitative AI | 46.54 |
| T2: Quantitative AI (SE) | (33.57) |
| Qualitative AI × AI Engagement | −0.0708 |
| Qualitative AI × AI Engagement (SE) | (0.0795) |
| Quantitative AI × AI Engagement | −0.3330 . |
| Quantitative AI × AI Engagement (SE) | (0.1818) |
| Observations | 2,858 |
| R2 | 0.09829 |
| Within R2 | 0.01272 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. The model includes role and week fixed effects as well as all spillover controls.

### Table D5 (p. 38) — Week-Specific Distance from the Standard Algorithm Recommendation by Treatment Condition

Cells found on the page: 60/60 (table_cells).

|  | (1) Control | (2) T1: Std. Algorithm | (3) T2: Std. Algorithm + AI |
|---|---|---|---|
| Dependent variable | Benchmark Dev. | Benchmark Dev. | Benchmark Dev. |
| Reference week | Week 1 | Week 1 | Week 1 |
| Week 2 | 0.1286 | −0.8676 | −0.0469 |
| Week 2 (SE) | (1.426) | (0.5600) | (0.3897) |
| Week 3 | 2.857 . | 0.2206 | 0.2969 |
| Week 3 (SE) | (1.590) | (0.7363) | (0.4167) |
| Week 4 | 2.114 | 0.1029 | 0.1250 |
| Week 4 (SE) | (1.472) | (0.6999) | (0.4075) |
| Week 5 | 6.000 ** | 3.279 * | 1.789 . |
| Week 5 (SE) | (1.898) | (1.288) | (0.9996) |
| Week 6 | 7.143 ** | 1.897 * | 0.8219 |
| Week 6 (SE) | (2.192) | (0.9326) | (0.5615) |
| Week 7 | 8.314 *** | 5.574 *** | 3.089 *** |
| Week 7 (SE) | (2.306) | (1.691) | (0.8841) |
| Week 8 | 10.64 *** | 5.015 ** | 2.172 ** |
| Week 8 (SE) | (2.449) | (1.621) | (0.7830) |
| Week 9 | 11.87 *** | 8.779 *** | 10.31 *** |
| Week 9 (SE) | (2.402) | (2.487) | (2.785) |
| Week 10 | 16.44 *** | 8.647 ** | 9.655 ** |
| Week 10 (SE) | (2.712) | (3.282) | (3.364) |
| Week 11 | 18.04 *** | 17.59 *** | 19.56 ** |
| Week 11 (SE) | (2.865) | (4.142) | (6.184) |
| Week 12 | 21.01 *** | 15.51 *** | 6.522 ** |
| Week 12 (SE) | (2.838) | (3.834) | (1.988) |
| Week 13 | 24.73 *** | 14.22 *** | 2.772 ** |
| Week 13 (SE) | (4.130) | (4.131) | (0.9371) |
| Week 14 | 28.41 *** | 7.632 * | 2.405 ** |
| Week 14 (SE) | (4.378) | (3.254) | (0.9071) |
| Week 15 | 38.04 *** | 8.632 ** | 1.722 * |
| Week 15 (SE) | (5.422) | (3.278) | (0.8208) |
| Week 16 | 42.71 *** | 10.56 * | 1.839 * |
| Week 16 (SE) | (6.403) | (4.307) | (0.7877) |
| Week 17 | 46.44 *** | 7.985 ** | 3.172 * |
| Week 17 (SE) | (7.347) | (2.971) | (1.585) |
| Week 18 | 54.97 *** | 4.191 ** | 0.4052 |
| Week 18 (SE) | (10.46) | (1.584) | (0.4897) |
| Week 19 | 53.46 *** | 4.632 * | 0.5719 |
| Week 19 (SE) | (9.851) | (1.949) | (0.5798) |
| Week 20 | 56.11 *** | 5.662 . | 0.3552 |
| Week 20 (SE) | (11.91) | (3.053) | (0.5803) |
| Week 21 | 60.99 *** | 4.838 | 0.6219 |
| Week 21 (SE) | (11.90) | (3.135) | (0.5536) |
| Week 22 | 63.97 *** | 4.794 . | 0.1219 |
| Week 22 (SE) | (15.26) | (2.761) | (0.4809) |
| Week 23 | 71.30 *** | 4.544 . | 0.3219 |
| Week 23 (SE) | (20.06) | (2.418) | (0.5507) |
| Week 24 | 73.01 ** | 2.868 . | 2.289 |
| Week 24 (SE) | (23.10) | (1.709) | (1.575) |
| Week 25 | 74.89 ** | 3.132 . | 1.072 |
| Week 25 (SE) | (26.81) | (1.602) | (0.7564) |
| Observations | 1,750 | 1,700 | 1,516 |
| R2 | 0.09059 | 0.05430 | 0.10873 |
| Within R2 | 0.08281 | 0.04777 | 0.10020 |

*Notes:* Robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. Week 1 is the omitted reference week. All models include role fixed effects.

### Table D6 (p. 39) — Study 2 Helpfulness Ratings

Cells found on the page: 25/25 (table_cells).

|  | (1) DV: Helpfulness | (2) DV: Helpfulness | (3) DV: Helpfulness |
|---|---|---|---|
| Baseline | T2: Std. Algorithm with AI | T2: Std. Algorithm with AI | T1: Std. Algorithm |
| T1: Std. Algorithm | 0.1011 | 0.1011 |  |
| T1: Std. Algorithm (SE) | (0.1610) | (0.1608) |  |
| T2: Std. Algorithm with AI |  |  | 0.6250 *** |
| T2: Std. Algorithm with AI (SE) |  |  | (0.1290) |
| Constant | 3.281 *** |  |  |
| Constant (SE) | (0.1167) |  |  |
| Role Fixed Effects | ✓ | ✓ |  |
| Observations | 132 | 132 | 128 |
| R2 | 0.00303 | 0.03025 | 0.13983 |
| Within R2 | – | 0.00311 | 0.11230 |

*Notes:* Robust standard errors in parentheses in columns (1)–(2); standard errors in column (3) are clustered by participant. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. Columns (1)–(2) compare ratings of the standard algorithm recommendation across Treatment 1 and Treatment 2. Column (3) uses Treatment 2 observations only and compares ratings of the AI-adjusted recommendation to ratings of the standard algorithm recommendation.

### Table D7 (p. 40) — Study 2 Treatment Effects on Post-Game Quiz Correctness

Cells found on the page: 23/23 (table_cells).

|  | (1) DV: Correctness | (2) DV: Correctness |
|---|---|---|
| Baseline | Control | Control |
| T1: Std. Algorithm | 0.2362 | 0.2411 |
| T1: Std. Algorithm (SE) | (0.2796) | (0.2805) |
| T2: Std. Algorithm with AI | −0.1778 | −0.1754 |
| T2: Std. Algorithm with AI (SE) | (0.2639) | (0.2663) |
| Constant | 1.644 *** |  |
| Constant (SE) | (0.1878) |  |
| Role Fixed Effects |  | ✓ |
| Observations | 606 | 606 |
| Squared Cor. | 0.00371 | 0.00942 |
| Pseudo R2 | 0.00424 | 0.01175 |
| BIC | 549.97 | 565.19 |

*Notes:* Logistic regression coefficients are reported with heteroskedasticity-robust standard errors in parentheses. *** p<0.001, ** p<0.01, * p<0.05, . p<0.1. The dependent variable is an indicator equal to one if the participant answered a quiz question correctly. Control is the omitted treatment condition.

### Figure 1 (p. 7) — Beer Game Supply Chain Structure and Delay Configuration

Illustrates the experimental Beer Game supply chain, including the four decision-making roles, upstream and downstream segments, and the delay structure governing information and product flows. Information delays denoted by dotted left arrows. Shipping delays denoted by solid right arrows.

### Figure 2 (p. 10) — Mean AVPO by Supply Chain Treatment Condition

Plots the average variance of orders placed (A VPO) across supply-chain roles and treatment configurations. Lower A VPO indicates less order volatility. The figure illustrates how advisor format and treatment location correspond to differences in ordering variability across the supply chain.

### Figure 3 (p. 16) — Study 1: Treatment Effects on Cost by Raw AI Engagement

Plots the estimated treatment effects on cost relative to the control condition as a function of raw AI engagement. Lower values indicate cost reductions relative to control. Shaded regions show 95% confidence intervals. The figure shows that qualitative AI (solid green line) is associated with lower costs across much of the engagement range, while the estimated effect of quantitative AI (dashed orange line) improves as engagement increases.

### Figure 4 (p. 21) — Study 2: Mean Order Variance by Supply-Chain Role and Treatment Condition

The figure plots the log-transformed mean average variance of orders placed (A VPO) by role and treatment condition. Higher A VPO indicates greater order volatility, consistent with stronger bullwhip amplification. The Treatment 2 (Std. Algorithm with AI) condition shows lower mean order variance than the other conditions.

### Figure 5 (p. 25) — Study 2: Distance from the Standard Algorithm Recommendation Over Time

The figure plots week-specific estimates of absolute distance between participants’ orders and the standard algorithm recommendation, separately by treatment condition. Estimates are from models with role fixed effects and are relative to Week 1, the omitted reference week. Shaded regions show 95% confidence intervals.

### Figure 6 (p. 26) — Study 2: AI Amendments and Participant Adherence Over Time

The left panel plots the number of observations in which the AI recommendation differed from the standard algorithm recommendation, stacked by supply-chain role. The right panel plots mean AI amendment weight by game phase among observations where the AI differed from the standard algorithm. Shaded bands represent 95% confidence intervals.

### Figure A1 (p. 32) — Samples of AI Assistant Engagement

Examples of interactions with the qualitative and quantitative AI advisors. The qualitative advisor provides ordering logic without an explicit numeric recommendation; the quantitative advisor provides similar reasoning plus a specific order quantity.

### Figure C2 (p. 36) — Study 2: Example Recommendation Interface

The figure shows an example participant screen from the Std. Algorithm with AI condition. The central panel displays the role-specific Beer Game decision interface, including current demand, inventory, backlog, incoming shipment, and order-entry field. The recommendation panel on the left displays the standard algorithm order suggestion and the AI-adjusted order suggestion, each with a brief explanation. In this example, the standard algorithm suggests 8 cases, but the AI recommends 6 cases.

### Numbers stated in the text

- p. 7 ✓ “Each role incurs a holding cost of $0.50 per unit per week and a backorder cost of $1 per unit per week.” — holding and backorder costs
- p. 7 ✓ “Each role begins with 12 units of inventory and a fully loaded pipeline of 4 units of product at each delay stage.” — initial inventory and pipeline units
- p. 7 ✓ “End-customer demand is exogenous, beginning at 4 cases per week for the first four weeks, spiking to 8 cases in week 5, followed by 9 cases in week 6, then settling at 8 cases per week for the remainder of the game.” — customer demand pattern over time
- p. 7 ✓ “Each supply chain (or “game”) is played for ≈90 minutes of class time or 25 simulated weeks of the game, whichever happens first.” — game duration
- p. 8 ✓ “In our first study, we recruited 189 undergraduates from a business school program at a large public university.” — Study 1 sample size
- p. 8 ✓ “After these exclusions, our final dataset consists of 2,858 role-week observations from 122 unique roles within 31 supply chains.” — Study 1 final dataset size
- p. 11 ✓ “In the baseline model in column (1), qualitative AI assistance is associated with significantly lower weekly costs relative to control (−38.72, p < 0.01), whereas quantitative AI assistance is associated with significantly higher weekly costs relative to control (48.42, p < 0.05).” — effects of AI assistance on weekly costs
- p. 11 ✓ “Once indirect local treatment externalities are controlled for, the effect of qualitative treatment becomes substantially more negative (−154.3, p < 0.05), while the coefficient on quantitative treatment shrinks in magnitude and becomes statistically insignificant (13.52, n.s.).” — treatment effects controlling for spillovers
- p. 11 ✓ “Having an immediately adjacent qualitative-treated neighbor increases weekly cost by 102.1 (p < 0.05), while an immediately adjacent quantitative-treated neighbor increases weekly cost by 50.71 (p < 0.05).” — spillover effects on adjacent neighbors
- p. 13 ✓ “The coefficient on inventory/backlog is small and statistically insignificant (−0.0723), far from the target value of approximately −1, while the coefficient on downstream demand is also small (0.0524), far below the benchmark value of approximately 1.” — control group mapping of local information to orders
- p. 13 ✓ “At the same time, the coefficient on outstanding orders is positive, highly significant (0.3445, p < 0.001), and greater than the effect on inventory, indicating a distorted response to pipeline orders consistent with supply-line underweighting.” — control group coefficient on outstanding orders
- p. 13 ✓ “For the untreated baseline in this specification, the same broad pattern remains: participants respond weakly to inventory/backlog and downstream demand, while continuing to respond positively to outstanding orders (0.3426, p < 0.001).” — untreated baseline response to outstanding orders
- p. 13 ✓ “The interaction between outstanding orders and qualitative treatment is large and negative (−0.3530, p < 0.001), and the corresponding interaction for quantitative treatment is also negative (−0.2239, p < 0.05), indicating that both advisor types attenuate supply-line underweighting.” — treatment interactions on outstanding orders
- p. 14 ✓ “The effect is strongest for qualitative AI: the implied outstanding-orders response under qualitative treatment is approximately zero (0.3426 − 0.3530 ≈ −0.0104), whereas the implied response under quantitative treatment remains positive but smaller (0.3426 − 0.2239 ≈ 0.1187).” — implied response to outstanding orders under treatment
- p. 14 ✓ “In addition, the qualitative advisor substantially increases responsiveness to downstream demand: the interaction term is positive and highly significant (0.9657, p < 0.001), implying an overall downstream-demand response under qualitative treatment of roughly 1.03, close to the benchmark value of 1.” — implied downstream demand response under qualitative AI
- p. 17 ✓ “We recruited 204 undergraduate students from a business school program at a large public university.” — Study 2 sample size
- p. 17 ✓ “After exclusions, the final dataset includes 4,966 role-week observations from 202 roles across 51 supply chains.” — Study 2 final dataset size
- p. 21 ✓ “The standard algorithm recommendation reduces weekly cost by 5.954 (p < 0.01), while the standard-algorithm-plus-AI condition reduces weekly cost by 8.634 (p < 0.001).” — reduction in weekly costs by embedded recommendations
- p. 21 ✓ “Treatment 2 lowers weekly cost by an additional 2.680 relative to Treatment 1 (p < 0.05).” — incremental cost reduction from Treatment 2
- p. 21 ✓ “Across both columns, greater distance from the standard algorithm recommendation is associated with higher weekly cost: each additional unit of StdAlgDeviation ict corresponds to about 0.20 additional weekly cost units.” — cost association with standard algorithm deviation
- p. 21 ✓ “Moving fully from the standard algorithm recommendation to the AI recommendation is associated with about 5.20 lower weekly cost, conditional on treatment condition, role, week, and standard-algorithm deviation.” — cost association with AI recommendation adherence
- p. 23 ✓ “Control participants respond strongly to downstream demand (0.9981, p < 0.001), while inventory/backlog has little independent association with order volume.” — control participants response to downstream demand
- p. 23 ✓ “At the same time, outstanding orders are positively associated with orders placed (0.1214, p < 0.001), consistent with supply-line underweighting: participants order more when more units are already in the pipeline, rather than fully accounting for those pending receipts.” — control participants response to outstanding orders
- p. 23 ✓ “Both recommendation treatments reduce the positive response to outstanding orders: the interaction is negative for Treatment 1 (−0.1424, p < 0.05) and even more negative for Treatment 2 (−0.2156, p < 0.001).” — interaction of outstanding orders and treatments
- p. 26 ✓ “These results show that Treatment 2 participants deviate 3.886 fewer units from the displayed benchmark than Treatment 1 participants (p < 0.001), consistent with the dynamic pattern in Figure 5.” — difference in benchmark deviation between treatments
- p. 34 ✓ “Table B2 shows that participants assigned to the quantitative AI condition rated the advisor as significantly more helpful than those assigned to the qualitative AI condition (β = 0.644, p < 0.05).” — perceived helpfulness of quantitative vs qualitative AI
- p. 35 ✓ “Although the coefficient for the quantitative AI treatment is negative and marginally significant (−0.4501, p < 0.1), the qualitative AI estimate is also negative but statistically indistinguishable from zero.” — effects of treatment on post-game learning
- p. 35 ✓ “Qualitative AI significantly lowers weekly cost at low engagement levels (−144.5, p < 0.05), while quantitative AI has a positive but insignificant baseline effect (46.54, n.s.).” — treatment effects at low engagement levels
- p. 35 ✓ “However, the marginally significant negative interaction for quantitative AI (−0.3330, p < 0.1) suggests that its performance improves with engagement.” — interaction between quantitative AI and engagement
- p. 39 ✓ “Within Treatment 2, however, participants rated the AI-adjusted recommendation significantly more helpful than the standard algorithm recommendation by about 0.63 points on the rating scale.” — perceived helpfulness of AI-adjusted recommendation

## c. The estimates mapped to the estimands

### E1 — In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col (1) DV: Cost, row T1: Qualitative AI | Baseline fixed-effects model without spillovers |  |  |  |  |  |  | 2858 | −38.72 ** | -38.72 | regression_coefficient | outcome_units | 13.26 |  |  | <0.01 |  |  | p. 12 ✓ “T1: Qualitative AI” | p. 11 ✓ “In the baseline model in column (1), qualitative AI assistance is associated with significantly lower weekly costs relative to control (−38.72, p < 0.01)” |
| E1_2 | supporting | Table 1, col (2) DV: Cost, row T1: Qualitative AI | Fixed-effects model with treated-neighbor spillover controls |  |  |  |  |  |  | 2858 | −154.3 * | -154.3 | regression_coefficient | outcome_units | 61.58 |  |  | <0.05 |  |  | p. 12 ✓ “T1: Qualitative AI” | p. 11 ✓ “Once indirect local treatment externalities are controlled for, the effect of qualitative treatment becomes substantially more negative (−154.3, p < 0.05)” |
| E1_3 | robustness | Table B4, col (1) DV: Cost, row T1: Qualitative AI | Interaction model with raw AI engagement |  |  |  |  |  |  | 2858 | −144.5 * | -144.5 | regression_coefficient | outcome_units | 70.68 |  |  | <0.05 |  |  | p. 36 ✓ “T1: Qualitative AI” | p. 35 ✓ “Qualitative AI significantly lowers weekly cost at low engagement levels (−144.5, p < 0.05)” |

*Why E1_1 is the main estimate:* Lead estimate in the baseline model, quoted in the main text.

### E2 — In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 1, col (1) DV: Cost, row T2: Quantitative AI | Baseline fixed-effects model without spillovers |  |  |  |  |  |  | 2858 | 48.42 * | 48.42 | regression_coefficient | outcome_units | 21.51 |  |  | <0.05 |  |  | p. 12 ✓ “T2: Quantitative AI” | p. 11 ✓ “whereas quantitative AI assistance is associated with significantly higher weekly costs relative to control (48.42, p < 0.05).” |
| E2_2 | supporting | Table 1, col (2) DV: Cost, row T2: Quantitative AI | Fixed-effects model with treated-neighbor spillover controls |  |  |  |  |  |  | 2858 | 13.52 | 13.52 | regression_coefficient | outcome_units | 24.59 |  |  | n.s. |  |  | p. 12 ✓ “T2: Quantitative AI” | p. 11 ✓ “while the coefficient on quantitative treatment shrinks in magnitude and becomes statistically insignificant (13.52, n.s.).” |
| E2_3 | robustness | Table B4, col (1) DV: Cost, row T2: Quantitative AI | Interaction model with raw AI engagement |  |  |  |  |  |  | 2858 | 46.54 | 46.54 | regression_coefficient | outcome_units | 33.57 |  |  | n.s. |  |  | p. 36 ✓ “T2: Quantitative AI” | p. 35 ✓ “while quantitative AI has a positive but insignificant baseline effect (46.54, n.s.).” |

*Why E2_1 is the main estimate:* Lead estimate for quantitative AI in baseline model, quoted in text.

### E3 — In Beer Game Study 1, Control versus Control on Weekly Cost, for by L1 Qualitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 1, col (2) DV: Cost, row L1 Qualitative Neighbors (QualNeighbors (1)) | Fixed-effects model with treated-neighbor spillover controls |  |  |  |  |  |  | 2858 | 102.1 * | 102.1 | regression_coefficient | outcome_units | 47.35 |  |  | <0.05 |  |  | p. 12 ✓ “L1 Qualitative Neighbors (QualNeighbors (1))” | p. 11 ✓ “Having an immediately adjacent qualitative-treated neighbor increases weekly cost by 102.1 (p < 0.05)” |

*Why E3_1 is the main estimate:* Main spillover estimate quoted in text.

### E4 — In Beer Game Study 1, Control versus Control on Weekly Cost, for by L1 Quantitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 1, col (2) DV: Cost, row L1 Quantitative Neighbors (QuantNeighbors (1)) | Fixed-effects model with treated-neighbor spillover controls |  |  |  |  |  |  | 2858 | 50.71 * | 50.71 | regression_coefficient | outcome_units | 24.79 |  |  | <0.05 |  |  | p. 12 ✓ “L1 Quantitative Neighbors (QuantNeighbors (1))” | p. 11 ✓ “while an immediately adjacent quantitative-treated neighbor increases weekly cost by 50.71 (p < 0.05).” |

*Why E4_1 is the main estimate:* Main spillover estimate quoted in text.

### E5 — In Beer Game Study 1, Control versus Control on Weekly Cost, for by L2 Qualitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 1, col (2) DV: Cost, row L2 Qualitative Neighbors (QualNeighbors (2)) | Fixed-effects model with treated-neighbor spillover controls |  |  |  |  |  |  | 2858 | −6.842 | -6.842 | regression_coefficient | outcome_units | 17.03 |  |  |  |  |  | p. 12 ✓ “L2 Qualitative Neighbors (QualNeighbors (2))” |  |

*Why E5_1 is the main estimate:* Single reported estimate for L2 qualitative neighbors.

### E6 — In Beer Game Study 1, Control versus Control on Weekly Cost, for by L2 Quantitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 1, col (2) DV: Cost, row L2 Quantitative Neighbors (QuantNeighbors (2)) | Fixed-effects model with treated-neighbor spillover controls |  |  |  |  |  |  | 2858 | −41.16 | -41.16 | regression_coefficient | outcome_units | 26.76 |  |  |  |  |  | p. 12 ✓ “L2 Quantitative Neighbors (QuantNeighbors (2))” |  |

*Why E6_1 is the main estimate:* Single reported estimate for L2 quantitative neighbors.

### E7 — In Beer Game Study 1, Control versus Control on Order Volume, for by Inventory/Backlog.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 2, col (1) DV: Order, row Inventory/Backlog | Estimated on Control group only |  |  |  |  |  |  | 1542 | −0.0723 | -0.0723 | regression_coefficient | outcome_units | 0.1142 |  |  |  |  |  | p. 14 ✓ “Inventory/Backlog \| −0.0723 \| −0.0675 \|” | p. 13 ✓ “The coefficient on inventory/backlog is small and statistically insignificant (−0.0723)” |
| E7_2 | supporting | Table 2, col (2) DV: Order, row Inventory/Backlog | Main effect of covariate representing the omitted reference category (Control group) |  |  |  |  |  |  | 2858 | −0.0675 | -0.0675 | regression_coefficient | outcome_units | 0.1146 |  |  |  |  |  | p. 14 ✓ “Inventory/Backlog \| −0.0723 \| −0.0675 \|” |  |

*Why E7_1 is the main estimate:* Control-group only regression quoted in text.

### E8 — In Beer Game Study 1, Control versus Control on Order Volume, for by Outstanding Orders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 2, col (1) DV: Order, row Outstanding Orders | Estimated on Control group only |  |  |  |  |  |  | 1542 | 0.3445 *** | 0.3445 | regression_coefficient | outcome_units | 0.0812 |  |  | <0.001 |  |  | p. 14 ✓ “Outstanding Orders \| 0.3445 *** \| 0.3426 *** \|” | p. 13 ✓ “the coefficient on outstanding orders is positive, highly significant (0.3445, p < 0.001)” |
| E8_2 | supporting | Table 2, col (2) DV: Order, row Outstanding Orders | Main effect of covariate representing the omitted reference category (Control group) |  |  |  |  |  |  | 2858 | 0.3426 *** | 0.3426 | regression_coefficient | outcome_units | 0.0821 |  |  | <0.001 |  |  | p. 14 ✓ “Outstanding Orders \| 0.3445 *** \| 0.3426 *** \|” | p. 13 ✓ “while continuing to respond positively to outstanding orders (0.3426, p < 0.001).” |

*Why E8_1 is the main estimate:* Control-group only regression quoted in text.

### E9 — In Beer Game Study 1, Control versus Control on Order Volume, for by Downstream Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 2, col (1) DV: Order, row Downstream Demand | Estimated on Control group only |  |  |  |  |  |  | 1542 | 0.0524 | 0.0524 | regression_coefficient | outcome_units | 0.1618 |  |  |  |  |  | p. 14 ✓ “Downstream Demand \| 0.0524 \| 0.0599 \|” | p. 13 ✓ “while the coefficient on downstream demand is also small (0.0524)” |
| E9_2 | supporting | Table 2, col (2) DV: Order, row Downstream Demand | Main effect of covariate representing the omitted reference category (Control group) |  |  |  |  |  |  | 2858 | 0.0599 | 0.0599 | regression_coefficient | outcome_units | 0.1589 |  |  |  |  |  | p. 14 ✓ “Downstream Demand \| 0.0524 \| 0.0599 \|” |  |

*Why E9_1 is the main estimate:* Control-group only regression quoted in text.

### E10 — In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for by Outstanding Orders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 2, col (2) DV: Order, row Outstanding Orders × Qualitative | Interaction between outstanding orders and qualitative AI treatment |  |  |  |  |  |  | 2858 | −0.3530 *** | -0.353 | regression_coefficient | outcome_units | 0.0824 |  |  | <0.001 |  |  | p. 14 ✓ “Outstanding Orders × Qualitative \|  \| −0.3530 *** \|” | p. 13 ✓ “The interaction between outstanding orders and qualitative treatment is large and negative (−0.3530, p < 0.001)” |

*Why E10_1 is the main estimate:* Main interaction term quoted in text.

### E11 — In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for by Outstanding Orders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 2, col (2) DV: Order, row Outstanding Orders × Quantitative | Interaction between outstanding orders and quantitative AI treatment |  |  |  |  |  |  | 2858 | −0.2239 * | -0.2239 | regression_coefficient | outcome_units | 0.103 |  |  | <0.05 |  |  | p. 14 ✓ “Outstanding Orders × Quantitative \|  \| −0.2239 * \|” | p. 13 ✓ “and the corresponding interaction for quantitative treatment is also negative (−0.2239, p < 0.05)” |

*Why E11_1 is the main estimate:* Main interaction term quoted in text.

### E12 — In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for by Downstream Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 2, col (2) DV: Order, row Downstream Demand × Qualitative | Interaction between downstream demand and qualitative AI treatment |  |  |  |  |  |  | 2858 | 0.9657 *** | 0.9657 | regression_coefficient | outcome_units | 0.2638 |  |  | <0.001 |  |  | p. 14 ✓ “Downstream Demand × Qualitative \|  \| 0.9657 *** \|” | p. 14 ✓ “the interaction term is positive and highly significant (0.9657, p < 0.001)” |

*Why E12_1 is the main estimate:* Main interaction term quoted in text.

### E13 — In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for by Downstream Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 2, col (2) DV: Order, row Downstream Demand × Quantitative | Interaction between downstream demand and quantitative AI treatment |  |  |  |  |  |  | 2858 | 0.3449 | 0.3449 | regression_coefficient | outcome_units | 0.3359 |  |  |  |  |  | p. 14 ✓ “Downstream Demand × Quantitative \|  \| 0.3449 \|” |  |

*Why E13_1 is the main estimate:* Main interaction term presented alongside other qualitative interactions.

### E14 — In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for by Inventory/Backlog.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 2, col (2) DV: Order, row Inventory/Backlog × Qualitative | Interaction between inventory/backlog and qualitative AI treatment |  |  |  |  |  |  | 2858 | 0.1107 | 0.1107 | regression_coefficient | outcome_units | 0.1878 |  |  |  |  |  | p. 14 ✓ “Inventory/Backlog × Qualitative \|  \| 0.1107 \|” |  |

*Why E14_1 is the main estimate:* Main interaction term presented in the table.

### E15 — In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for by Inventory/Backlog.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 2, col (2) DV: Order, row Inventory/Backlog × Quantitative | Interaction between inventory/backlog and quantitative AI treatment |  |  |  |  |  |  | 2858 | −0.3018 . | -0.3018 | regression_coefficient | outcome_units | 0.1773 |  |  | <0.1 |  |  | p. 14 ✓ “Inventory/Backlog × Quantitative \|  \| −0.3018 . \|” |  |

*Why E15_1 is the main estimate:* Main interaction term presented in the table.

### E16 — In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for by AI Engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table B4, col (1) DV: Cost, row Qualitative AI × AI Engagement | Interaction of qualitative AI treatment indicator with raw AI engagement level |  |  |  |  |  |  | 2858 | −0.0708 | -0.0708 | regression_coefficient | outcome_units | 0.0795 |  |  |  |  |  | p. 36 ✓ “Qualitative AI × AI Engagement \| −0.0708 \|” |  |

*Why E16_1 is the main estimate:* Sole reported estimate in the engagement interaction model for qualitative AI.

### E17 — In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for by AI Engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table B4, col (1) DV: Cost, row Quantitative AI × AI Engagement | Interaction of quantitative AI treatment indicator with raw AI engagement level |  |  |  |  |  |  | 2858 | −0.3330 . | -0.333 | regression_coefficient | outcome_units | 0.1818 |  |  | <0.1 |  |  | p. 36 ✓ “Quantitative AI × AI Engagement \| −0.3330 . \|” | p. 35 ✓ “However, the marginally significant negative interaction for quantitative AI (−0.3330, p < 0.1) suggests that its performance improves with engagement.” |

*Why E17_1 is the main estimate:* Quoted in text to illustrate the engagement response for quantitative AI.

### E18 — In Beer Game Study 2, Std. Algorithm versus Control on Weekly Cost, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 3, col (1) DV: Cost, row T1: Std. Algorithm | Baseline fixed-effects model for Study 2 cost outcomes |  |  |  |  |  |  | 4966 | −5.954 ** | -5.954 | regression_coefficient | outcome_units | 2.036 |  |  | <0.01 |  |  | p. 22 ✓ “T1: Std. Algorithm” | p. 21 ✓ “The standard algorithm recommendation reduces weekly cost by 5.954 (p < 0.01)” |

*Why E18_1 is the main estimate:* Lead estimate for Treatment 1 on cost, quoted in text.

### E19 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Weekly Cost, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 3, col (1) DV: Cost, row T2: Std. Algorithm with AI | Baseline fixed-effects model for Study 2 cost outcomes |  |  |  |  |  |  | 4966 | −8.634 *** | -8.634 | regression_coefficient | outcome_units | 1.905 |  |  | <0.001 |  |  | p. 22 ✓ “T2: Std. Algorithm with AI” | p. 21 ✓ “while the standard-algorithm-plus-AI condition reduces weekly cost by 8.634 (p < 0.001).” |

*Why E19_1 is the main estimate:* Lead estimate for Treatment 2 on cost, quoted in text.

### E20 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 3, col (1) DV: Cost, row T2 − T1 | Difference in coefficients between T2 and T1 in the baseline model |  |  |  |  |  |  | 4966 | −2.680 * | -2.68 | regression_coefficient | outcome_units |  |  | 0.0247 | 0.0247 |  |  | p. 22 ✓ “T2 − T1” | p. 21 ✓ “Treatment 2 lowers weekly cost by an additional 2.680 relative to Treatment 1 (p < 0.05).” |
| E20_2 | supporting | Table 4, col (1) DV: Weekly Cost, row T2: Std. Algorithm + AI | Model on treated observations controlling for deviation from standard algorithm |  |  |  |  |  |  | 3216 | −1.939 . | -1.939 | regression_coefficient | outcome_units | 1.148 |  |  | <0.1 |  |  | p. 22 ✓ “T2: Std. Algorithm + AI” |  |
| E20_3 | supporting | Table 4, col (2) DV: Weekly Cost, row T2: Std. Algorithm + AI | Model on treated observations controlling for deviation from standard algorithm and AI Amendment Weight |  |  |  |  |  |  | 3216 | −0.9129 | -0.9129 | regression_coefficient | outcome_units | 1.263 |  |  |  |  |  | p. 22 ✓ “T2: Std. Algorithm + AI” |  |

*Why E20_1 is the main estimate:* Direct test of T2 vs T1 quoted in the text.

### E21 — In Beer Game Study 2, Std. Algorithm versus Std. Algorithm on Weekly Cost, for by StdAlgDeviation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 4, col (1) DV: Weekly Cost, row Deviation from T1 (StdAlgDeviation ict) | Cost regressed on absolute deviation from standard algorithm |  |  |  |  |  |  | 3216 | 0.1970 ** | 0.197 | regression_coefficient | outcome_units | 0.0737 |  |  | <0.01 |  |  | p. 22 ✓ “Deviation from T1 (StdAlgDeviation ict)” | p. 21 ✓ “each additional unit of StdAlgDeviation ict corresponds to about 0.20 additional weekly cost units.” |
| E21_2 | supporting | Table 4, col (2) DV: Weekly Cost, row Deviation from T1 (StdAlgDeviation ict) | Cost regressed on absolute deviation from standard algorithm and AI Amendment Weight |  |  |  |  |  |  | 3216 | 0.2050 ** | 0.205 | regression_coefficient | outcome_units | 0.0741 |  |  | <0.01 |  |  | p. 22 ✓ “Deviation from T1 (StdAlgDeviation ict)” |  |

*Why E21_1 is the main estimate:* Main estimate of adherence quoted in text.

### E22 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm with AI on Weekly Cost, for by AI Amendment Weight.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 4, col (2) DV: Weekly Cost, row AI Amendment Weight (AIWeight ict) | Cost regressed on AI Amendment Weight |  |  |  |  |  |  | 3216 | −5.199 ** | -5.199 | regression_coefficient | outcome_units | 1.579 |  |  | <0.01 |  |  | p. 22 ✓ “AI Amendment Weight (AIWeight ict) \|  \| −5.199 ** \|” | p. 21 ✓ “Moving fully from the standard algorithm recommendation to the AI recommendation is associated with about 5.20 lower weekly cost” |

*Why E22_1 is the main estimate:* Main estimate of cost effect for adhering to the AI recommendation, quoted in text.

### E23 — In Beer Game Study 2, Control versus Control on Order Volume, for by Downstream Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 5, col (1) DV: Order, row Downstream Demand | Estimated using only the Control group |  |  |  |  |  |  | 1750 | 0.9981 *** | 0.9981 | regression_coefficient | outcome_units | 0.1839 |  |  | <0.001 |  |  | p. 24 ✓ “Downstream Demand \| 0.9981 *** \| 1.004 *** \|” | p. 23 ✓ “Control participants respond strongly to downstream demand (0.9981, p < 0.001)” |
| E23_2 | supporting | Table 5, col (2) DV: Order, row Downstream Demand | Main effect of covariate representing the omitted Control category |  |  |  |  |  |  | 4966 | 1.004 *** | 1.004 | regression_coefficient | outcome_units | 0.181 |  |  | <0.001 |  |  | p. 24 ✓ “Downstream Demand \| 0.9981 *** \| 1.004 *** \|” |  |

*Why E23_1 is the main estimate:* Control-group only estimate quoted in text.

### E24 — In Beer Game Study 2, Control versus Control on Order Volume, for by Inventory/Backlog.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 5, col (1) DV: Order, row Inventory/Backlog | Estimated using only the Control group |  |  |  |  |  |  | 1750 | 0.0187 | 0.0187 | regression_coefficient | outcome_units | 0.0353 |  |  |  |  |  | p. 24 ✓ “Inventory/Backlog \| 0.0187 \| 0.0152 \|” |  |
| E24_2 | supporting | Table 5, col (2) DV: Order, row Inventory/Backlog | Main effect of covariate representing the omitted Control category |  |  |  |  |  |  | 4966 | 0.0152 | 0.0152 | regression_coefficient | outcome_units | 0.0347 |  |  |  |  |  | p. 24 ✓ “Inventory/Backlog \| 0.0187 \| 0.0152 \|” |  |

*Why E24_1 is the main estimate:* Control-group only estimate discussed in text.

### E25 — In Beer Game Study 2, Control versus Control on Order Volume, for by Outstanding Orders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 5, col (1) DV: Order, row Outstanding Orders | Estimated using only the Control group |  |  |  |  |  |  | 1750 | 0.1214 *** | 0.1214 | regression_coefficient | outcome_units | 0.0223 |  |  | <0.001 |  |  | p. 24 ✓ “Outstanding Orders \| 0.1214 *** \| 0.1217 *** \|” | p. 23 ✓ “At the same time, outstanding orders are positively associated with orders placed (0.1214, p < 0.001)” |
| E25_2 | supporting | Table 5, col (2) DV: Order, row Outstanding Orders | Main effect of covariate representing the omitted Control category |  |  |  |  |  |  | 4966 | 0.1217 *** | 0.1217 | regression_coefficient | outcome_units | 0.0219 |  |  | <0.001 |  |  | p. 24 ✓ “Outstanding Orders \| 0.1214 *** \| 0.1217 *** \|” |  |

*Why E25_1 is the main estimate:* Control-group only estimate quoted in text.

### E26 — In Beer Game Study 2, Std. Algorithm versus Control on Order Volume, for by Outstanding Orders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 5, col (2) DV: Order, row Outstanding Orders × T1 | Interaction between outstanding orders and T1 treatment |  |  |  |  |  |  | 4966 | −0.1424 * | -0.1424 | regression_coefficient | outcome_units | 0.0571 |  |  | <0.05 |  |  | p. 24 ✓ “Outstanding Orders × T1” | p. 23 ✓ “the interaction is negative for Treatment 1 (−0.1424, p < 0.05)” |

*Why E26_1 is the main estimate:* Main interaction estimate for T1 quoted in text.

### E27 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Order Volume, for by Outstanding Orders.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 5, col (2) DV: Order, row Outstanding Orders × T2 | Interaction between outstanding orders and T2 treatment |  |  |  |  |  |  | 4966 | −0.2156 *** | -0.2156 | regression_coefficient | outcome_units | 0.0452 |  |  | <0.001 |  |  | p. 24 ✓ “Outstanding Orders × T2” | p. 23 ✓ “and even more negative for Treatment 2 (−0.2156, p < 0.001).” |

*Why E27_1 is the main estimate:* Main interaction estimate for T2 quoted in text.

### E28 — In Beer Game Study 2, Std. Algorithm versus Control on Order Volume, for by Downstream Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table 5, col (2) DV: Order, row Downstream Demand × T1 | Interaction between downstream demand and T1 treatment |  |  |  |  |  |  | 4966 | 0.8019 * | 0.8019 | regression_coefficient | outcome_units | 0.3447 |  |  | <0.05 |  |  | p. 24 ✓ “Downstream Demand × T1” |  |

*Why E28_1 is the main estimate:* Main interaction term presented in the table.

### E29 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Order Volume, for by Downstream Demand.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 5, col (2) DV: Order, row Downstream Demand × T2 | Interaction between downstream demand and T2 treatment |  |  |  |  |  |  | 4966 | 0.7978 ** | 0.7978 | regression_coefficient | outcome_units | 0.2424 |  |  | <0.01 |  |  | p. 24 ✓ “Downstream Demand × T2” |  |

*Why E29_1 is the main estimate:* Main interaction term presented in the table.

### E30 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Standard Algorithm Deviation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 6, col (1) DV: Benchmark Dev., row T2: Std. Algorithm with AI | Comparison of T2 and T1 on deviation from the benchmark when displayed |  |  |  |  |  |  | 3216 | −3.886 *** | -3.886 | regression_coefficient | outcome_units | 0.6113 |  |  | <0.001 |  |  | p. 25 ✓ “T2: Std. Algorithm with AI” | p. 26 ✓ “These results show that Treatment 2 participants deviate 3.886 fewer units from the displayed benchmark than Treatment 1 participants (p < 0.001)” |

*Why E30_1 is the main estimate:* Main estimate of adherence difference between T2 and T1 quoted in text.

### E31 — In Beer Game Study 1, Quantitative AI versus Qualitative AI on Helpfulness rating, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table B2, col (1) DV: Helpfulness, row Quantitative AI | Comparison of perceived helpfulness between quantitative and qualitative AI |  |  |  |  |  |  | 80 | 0.6441 * | 0.6441 | regression_coefficient | outcome_units | 0.2612 |  |  | <0.05 |  |  | p. 34 ✓ “Quantitative AI \| 0.6441 * \|” | p. 34 ✓ “Table B2 shows that participants assigned to the quantitative AI condition rated the advisor as significantly more helpful than those assigned to the qualitative AI condition (β = 0.644, p < 0.05).” |

*Why E31_1 is the main estimate:* Appendix analysis of subjective helpfulness ratings.

### E32 — In Beer Game Study 2, Std. Algorithm versus Std. Algorithm with AI on Helpfulness rating, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | robustness | Table D6, col (1) DV: Helpfulness, row T1: Std. Algorithm | Compares ratings of standard algorithm recommendation across T1 and T2 without role fixed effects |  |  |  |  |  |  | 132 | 0.1011 | 0.1011 | regression_coefficient | outcome_units | 0.161 |  |  |  |  |  | p. 39 ✓ “T1: Std. Algorithm” |  |
| E32_2 | robustness | Table D6, col (2) DV: Helpfulness, row T1: Std. Algorithm | Compares ratings of standard algorithm recommendation across T1 and T2 with role fixed effects |  |  |  |  |  |  | 132 | 0.1011 | 0.1011 | regression_coefficient | outcome_units | 0.1608 |  |  |  |  |  | p. 39 ✓ “T1: Std. Algorithm” |  |
| E32_3 | main | Table D6, col (3) DV: Helpfulness, row T2: Std. Algorithm with AI | Within-T2 comparison of AI-adjusted vs standard algorithm ratings |  |  |  |  |  |  | 128 | 0.6250 *** | 0.625 | regression_coefficient | outcome_units | 0.129 |  |  |  |  | participant | p. 39 ✓ “T2: Std. Algorithm with AI” | p. 39 ✓ “participants rated the AI-adjusted recommendation significantly more helpful than the standard algorithm recommendation by about 0.63 points on the rating scale.” |

*Why E32_3 is the main estimate:* Quoted in text to highlight relative helpfulness rating within Treatment 2.

### E33 — In Beer Game Study 1, Qualitative AI versus Control on Absolute Order Deviation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table B1, col (3), row T1: Qualitative AI | Fixed-effects model for absolute benchmark deviation with smoothing lambda = 0.5 |  |  |  |  |  |  | 2858 | −81.76 * | -81.76 | regression_coefficient | outcome_units | 35.97 |  |  | <0.05 |  |  | p. 33 ✓ “T1: Qualitative AI” |  |

*Why E33_1 is the main estimate:* Appendix robustness check on absolute deviation across EWMA smoothing parameters.

### E34 — In Beer Game Study 1, Quantitative AI versus Control on Absolute Order Deviation, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table B1, col (3), row T2: Quantitative AI | Fixed-effects model for absolute benchmark deviation with smoothing lambda = 0.5 |  |  |  |  |  |  | 2858 | −6.187 | -6.187 | regression_coefficient | outcome_units | 34.17 |  |  |  |  |  | p. 33 ✓ “T2: Quantitative AI” |  |

*Why E34_1 is the main estimate:* Appendix robustness check on absolute deviation.

### E35 — In Beer Game Study 1, Qualitative AI versus Control on Average variance of orders placed (AVPO), for full sample.

*No estimate mapped.*

### E36 — In Beer Game Study 1, Quantitative AI versus Control on Average variance of orders placed (AVPO), for full sample.

*No estimate mapped.*

### E37 — In Beer Game Study 2, Std. Algorithm versus Control on Average variance of orders placed (AVPO), for full sample.

*No estimate mapped.*

### E38 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Average variance of orders placed (AVPO), for full sample.

*No estimate mapped.*

### E39 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm with AI on AI Amendment Weight, for full sample.

*No estimate mapped.*

### Estimands without a number

- E35: Figure 2 presents mean AVPO as points without numeric labels.
- E36: Figure 2 presents mean AVPO as points without numeric labels.
- E37: Figure 4 presents mean order variance as bars without numeric labels.
- E38: Figure 4 presents mean order variance as bars without numeric labels.
- E39: Figure 6 plots average weights as a line graph without numeric labels.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Column (2), rows T1: Qualitative AI and T2: Quantitative AI: The main effect of AI treatment on order volume, evaluated at zero levels of covariates.
- Table 5, Column (2), rows T1: Std. Algorithm and T2: Std. Algorithm with AI: The main effect of recommendations on order volume, evaluated at zero levels of covariates.
- Table B3, Column (1), rows T1: Qualitative AI and T2: Quantitative AI: The treatment effect of Study 1 AI conditions on post-game quiz correctness (learning outcome).
- Table D5, Columns (1) to (3), all week-specific rows from Week 2 to Week 25: Time-varying estimates of absolute distance from the standard algorithm recommendation over the course of the game.
- Table D7, Columns (1) and (2), rows T1: Std. Algorithm and T2: Std. Algorithm with AI: The treatment effect of Study 2 embedded recommendations on post-game quiz correctness (learning outcome).

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 7 ✓) |
| research_design | "lab_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 204 (p. 17 ✓) |
| preregistered | "yes" (p. 8 ✓) |
| preregistration_id | "https://aspredicted.org/9hz3uv.pdf" (p. 8 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "Paper includes two studies, but Study 2 is the largest (N=204). Study 1 assigned players in groups of 1-3 per role, whereas Study 2 had individual players per role." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Beer Game simulation" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "11" (p. 1 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Players took part in the Beer Game using a chat-based generative AI advisor." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "undergraduates from a business school program" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "no AI advisor" (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Qualitative AI" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "undergraduates from a business school program" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "qualitative AI advisor providing directional guidance without an exact order quantity" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-5-mini through a standardized browser-based chat interface" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Quantitative AI" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "undergraduates from a business school program" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "quantitative AI advisor providing explicit numerical ordering guidance" (p. 9 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-5-mini through a standardized browser-based chat interface" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Beer Game simulation with custom interface" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "11" (p. 1 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | "Participants played via a custom interface displaying algorithmic and generative AI recommendations simultaneously." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 18 ✓) |
| sample_population | "undergraduate students from a business school program" (p. 17 ✓) |
| sample_population_type | "students" (p. 17 ✓) |
| sample_expertise | "intermediate" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "no order recommendation" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Std. Algorithm" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "undergraduate students from a business school program" (p. 17 ✓) |
| sample_population_type | "students" (p. 17 ✓) |
| sample_expertise | "intermediate" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "standard algorithmic order suggestion based on an adaptive base-stock rule" (p. 18 ✓) |
| arm_notes | "This arm uses a non-AI algorithm as a baseline placebo tool." |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Std. Algorithm with AI" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "undergraduate students from a business school program" (p. 17 ✓) |
| sample_population_type | "students" (p. 17 ✓) |
| sample_expertise | "intermediate" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "both the standard algorithmic suggestion and an AI-adjusted suggestion" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-5.4-mini model" (p. 19 ✓) |
| ai_role | "ai_advice" (p. 20 ✓) |
| ai_use_required | "optional" (p. 18 ✓) |
| is_agentic | false (p. 19 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 69 result row(s) (20 reference-arm rows, 54 marked main). Quotes found: 211/211.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Weekly Cost | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (1) DV: Cost, row T1: Qualitative AI |
| T1 | T1 | C | Weekly Cost | full sample |  | main | ✓ |  |  |  | −38.72 ** | 13.26 | <0.01 | Table 1, col (1) DV: Cost, row T1: Qualitative AI |
| T1 | T1 | C | Weekly Cost | full sample |  | supporting |  |  |  |  | −154.3 * | 61.58 | <0.05 | Table 1, col (2) DV: Cost, row T1: Qualitative AI |
| T1 | T1 | C | Weekly Cost | full sample |  | robustness |  |  |  |  | −144.5 * | 70.68 | <0.05 | Table B4, col (1) DV: Cost, row T1: Qualitative AI |
| T1 | T2 | C | Weekly Cost | full sample |  | main | ✓ |  |  |  | 48.42 * | 21.51 | <0.05 | Table 1, col (1) DV: Cost, row T2: Quantitative AI |
| T1 | T2 | C | Weekly Cost | full sample |  | supporting |  |  |  |  | 13.52 | 24.59 | n.s. | Table 1, col (2) DV: Cost, row T2: Quantitative AI |
| T1 | T2 | C | Weekly Cost | full sample |  | robustness |  |  |  |  | 46.54 | 33.57 | n.s. | Table B4, col (1) DV: Cost, row T2: Quantitative AI |
| T1 | C |  | Weekly Cost | by L1 Qualitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L1 Qualitative Neighbors (QualNeighbors (1)) |
| T1 | C | C | Weekly Cost | by L1 Qualitative Neighbors |  | main | ✓ |  |  |  | 102.1 * | 47.35 | <0.05 | Table 1, col (2) DV: Cost, row L1 Qualitative Neighbors (QualNeighbors (1)) |
| T1 | C |  | Weekly Cost | by L1 Quantitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L1 Quantitative Neighbors (QuantNeighbors (1)) |
| T1 | C | C | Weekly Cost | by L1 Quantitative Neighbors |  | main | ✓ |  |  |  | 50.71 * | 24.79 | <0.05 | Table 1, col (2) DV: Cost, row L1 Quantitative Neighbors (QuantNeighbors (1)) |
| T1 | C |  | Weekly Cost | by L2 Qualitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L2 Qualitative Neighbors (QualNeighbors (2)) |
| T1 | C | C | Weekly Cost | by L2 Qualitative Neighbors |  | main | ✓ |  |  |  | −6.842 | 17.03 |  | Table 1, col (2) DV: Cost, row L2 Qualitative Neighbors (QualNeighbors (2)) |
| T1 | C |  | Weekly Cost | by L2 Quantitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L2 Quantitative Neighbors (QuantNeighbors (2)) |
| T1 | C | C | Weekly Cost | by L2 Quantitative Neighbors |  | main | ✓ |  |  |  | −41.16 | 26.76 |  | Table 1, col (2) DV: Cost, row L2 Quantitative Neighbors (QuantNeighbors (2)) |
| T1 | C |  | Order Volume | by Inventory/Backlog |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1) DV: Order, row Inventory/Backlog |
| T1 | C | C | Order Volume | by Inventory/Backlog |  | main | ✓ |  |  |  | −0.0723 | 0.1142 |  | Table 2, col (1) DV: Order, row Inventory/Backlog |
| T1 | C | C | Order Volume | by Inventory/Backlog |  | supporting |  |  |  |  | −0.0675 | 0.1146 |  | Table 2, col (2) DV: Order, row Inventory/Backlog |
| T1 | C |  | Order Volume | by Outstanding Orders |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1) DV: Order, row Outstanding Orders |
| T1 | C | C | Order Volume | by Outstanding Orders |  | main | ✓ |  |  |  | 0.3445 *** | 0.0812 | <0.001 | Table 2, col (1) DV: Order, row Outstanding Orders |
| T1 | C | C | Order Volume | by Outstanding Orders |  | supporting |  |  |  |  | 0.3426 *** | 0.0821 | <0.001 | Table 2, col (2) DV: Order, row Outstanding Orders |
| T1 | C |  | Order Volume | by Downstream Demand |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (1) DV: Order, row Downstream Demand |
| T1 | C | C | Order Volume | by Downstream Demand |  | main | ✓ |  |  |  | 0.0524 | 0.1618 |  | Table 2, col (1) DV: Order, row Downstream Demand |
| T1 | C | C | Order Volume | by Downstream Demand |  | supporting |  |  |  |  | 0.0599 | 0.1589 |  | Table 2, col (2) DV: Order, row Downstream Demand |
| T1 | T1 | C | Order Volume | by Outstanding Orders |  | main | ✓ |  |  |  | −0.3530 *** | 0.0824 | <0.001 | Table 2, col (2) DV: Order, row Outstanding Orders × Qualitative |
| T1 | T2 | C | Order Volume | by Outstanding Orders |  | main | ✓ |  |  |  | −0.2239 * | 0.103 | <0.05 | Table 2, col (2) DV: Order, row Outstanding Orders × Quantitative |
| T1 | T1 | C | Order Volume | by Downstream Demand |  | main | ✓ |  |  |  | 0.9657 *** | 0.2638 | <0.001 | Table 2, col (2) DV: Order, row Downstream Demand × Qualitative |
| T1 | T2 | C | Order Volume | by Downstream Demand |  | main | ✓ |  |  |  | 0.3449 | 0.3359 |  | Table 2, col (2) DV: Order, row Downstream Demand × Quantitative |
| T1 | T1 | C | Order Volume | by Inventory/Backlog |  | main | ✓ |  |  |  | 0.1107 | 0.1878 |  | Table 2, col (2) DV: Order, row Inventory/Backlog × Qualitative |
| T1 | T2 | C | Order Volume | by Inventory/Backlog |  | main | ✓ |  |  |  | −0.3018 . | 0.1773 | <0.1 | Table 2, col (2) DV: Order, row Inventory/Backlog × Quantitative |
| T1 | C |  | Weekly Cost | by AI Engagement |  | reference | ✓ |  |  |  |  |  |  | Table B4, col (1) DV: Cost, row Qualitative AI × AI Engagement |
| T1 | T1 | C | Weekly Cost | by AI Engagement |  | main | ✓ |  |  |  | −0.0708 | 0.0795 |  | Table B4, col (1) DV: Cost, row Qualitative AI × AI Engagement |
| T1 | T2 | C | Weekly Cost | by AI Engagement |  | main | ✓ |  |  |  | −0.3330 . | 0.1818 | <0.1 | Table B4, col (1) DV: Cost, row Quantitative AI × AI Engagement |
| T1 | T1 |  | Helpfulness rating | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B2, col (1) DV: Helpfulness, row Quantitative AI |
| T1 | T2 | T1 | Helpfulness rating | full sample |  | main | ✓ |  |  |  | 0.6441 * | 0.2612 | <0.05 | Table B2, col (1) DV: Helpfulness, row Quantitative AI |
| T1 | C |  | Absolute Order Deviation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table B1, col (3), row T1: Qualitative AI |
| T1 | T1 | C | Absolute Order Deviation | full sample |  | main | ✓ |  |  |  | −81.76 * | 35.97 | <0.05 | Table B1, col (3), row T1: Qualitative AI |
| T1 | T2 | C | Absolute Order Deviation | full sample |  | main | ✓ |  |  |  | −6.187 | 34.17 |  | Table B1, col (3), row T2: Quantitative AI |
| T2 | C2 |  | Weekly Cost | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) DV: Cost, row T1: Std. Algorithm |
| T2 | T3 | C2 | Weekly Cost | full sample |  | main | ✓ |  |  |  | −5.954 ** | 2.036 | <0.01 | Table 3, col (1) DV: Cost, row T1: Std. Algorithm |
| T2 | T4 | C2 | Weekly Cost | full sample |  | main | ✓ |  |  |  | −8.634 *** | 1.905 | <0.001 | Table 3, col (1) DV: Cost, row T2: Std. Algorithm with AI |
| T2 | T3 |  | Weekly Cost | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) DV: Cost, row T2 − T1 |
| T2 | T4 | T3 | Weekly Cost | full sample |  | main | ✓ |  |  |  | −2.680 * |  | 0.0247 | Table 3, col (1) DV: Cost, row T2 − T1 |
| T2 | T4 | T3 | Weekly Cost | full sample |  | supporting |  |  |  |  | −1.939 . | 1.148 | <0.1 | Table 4, col (1) DV: Weekly Cost, row T2: Std. Algorithm + AI |
| T2 | T4 | T3 | Weekly Cost | full sample |  | supporting |  |  |  |  | −0.9129 | 1.263 |  | Table 4, col (2) DV: Weekly Cost, row T2: Std. Algorithm + AI |
| T2 | T3 |  | Weekly Cost | by StdAlgDeviation |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) DV: Weekly Cost, row Deviation from T1 (StdAlgDeviation ict) |
| T2 | T3 | T3 | Weekly Cost | by StdAlgDeviation |  | main | ✓ |  |  |  | 0.1970 ** | 0.0737 | <0.01 | Table 4, col (1) DV: Weekly Cost, row Deviation from T1 (StdAlgDeviation ict) |
| T2 | T3 | T3 | Weekly Cost | by StdAlgDeviation |  | supporting |  |  |  |  | 0.2050 ** | 0.0741 | <0.01 | Table 4, col (2) DV: Weekly Cost, row Deviation from T1 (StdAlgDeviation ict) |
| T2 | T4 |  | Weekly Cost | by AI Amendment Weight |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) DV: Weekly Cost, row AI Amendment Weight (AIWeight ict) |
| T2 | T4 | T4 | Weekly Cost | by AI Amendment Weight |  | main | ✓ |  |  |  | −5.199 ** | 1.579 | <0.01 | Table 4, col (2) DV: Weekly Cost, row AI Amendment Weight (AIWeight ict) |
| T2 | C2 |  | Order Volume | by Downstream Demand |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) DV: Order, row Downstream Demand |
| T2 | C2 | C2 | Order Volume | by Downstream Demand |  | main | ✓ |  |  |  | 0.9981 *** | 0.1839 | <0.001 | Table 5, col (1) DV: Order, row Downstream Demand |
| T2 | C2 | C2 | Order Volume | by Downstream Demand |  | supporting |  |  |  |  | 1.004 *** | 0.181 | <0.001 | Table 5, col (2) DV: Order, row Downstream Demand |
| T2 | C2 |  | Order Volume | by Inventory/Backlog |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) DV: Order, row Inventory/Backlog |
| T2 | C2 | C2 | Order Volume | by Inventory/Backlog |  | main | ✓ |  |  |  | 0.0187 | 0.0353 |  | Table 5, col (1) DV: Order, row Inventory/Backlog |
| T2 | C2 | C2 | Order Volume | by Inventory/Backlog |  | supporting |  |  |  |  | 0.0152 | 0.0347 |  | Table 5, col (2) DV: Order, row Inventory/Backlog |
| T2 | C2 |  | Order Volume | by Outstanding Orders |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) DV: Order, row Outstanding Orders |
| T2 | C2 | C2 | Order Volume | by Outstanding Orders |  | main | ✓ |  |  |  | 0.1214 *** | 0.0223 | <0.001 | Table 5, col (1) DV: Order, row Outstanding Orders |
| T2 | C2 | C2 | Order Volume | by Outstanding Orders |  | supporting |  |  |  |  | 0.1217 *** | 0.0219 | <0.001 | Table 5, col (2) DV: Order, row Outstanding Orders |
| T2 | T3 | C2 | Order Volume | by Outstanding Orders |  | main | ✓ |  |  |  | −0.1424 * | 0.0571 | <0.05 | Table 5, col (2) DV: Order, row Outstanding Orders × T1 |
| T2 | T4 | C2 | Order Volume | by Outstanding Orders |  | main | ✓ |  |  |  | −0.2156 *** | 0.0452 | <0.001 | Table 5, col (2) DV: Order, row Outstanding Orders × T2 |
| T2 | T3 | C2 | Order Volume | by Downstream Demand |  | main | ✓ |  |  |  | 0.8019 * | 0.3447 | <0.05 | Table 5, col (2) DV: Order, row Downstream Demand × T1 |
| T2 | T4 | C2 | Order Volume | by Downstream Demand |  | main | ✓ |  |  |  | 0.7978 ** | 0.2424 | <0.01 | Table 5, col (2) DV: Order, row Downstream Demand × T2 |
| T2 | T3 |  | Standard Algorithm Deviation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) DV: Benchmark Dev., row T2: Std. Algorithm with AI |
| T2 | T4 | T3 | Standard Algorithm Deviation | full sample |  | main | ✓ |  |  |  | −3.886 *** | 0.6113 | <0.001 | Table 6, col (1) DV: Benchmark Dev., row T2: Std. Algorithm with AI |
| T2 | T3 | T4 | Helpfulness rating | full sample |  | robustness |  |  |  |  | 0.1011 | 0.161 |  | Table D6, col (1) DV: Helpfulness, row T1: Std. Algorithm |
| T2 | T3 | T4 | Helpfulness rating | full sample |  | robustness |  |  |  |  | 0.1011 | 0.1608 |  | Table D6, col (2) DV: Helpfulness, row T1: Std. Algorithm |
| T2 | T4 |  | Helpfulness rating | full sample |  | reference | ✓ |  |  |  |  |  |  | Table D6, col (3) DV: Helpfulness, row T2: Std. Algorithm with AI |
| T2 | T3 | T4 | Helpfulness rating | full sample |  | main | ✓ |  |  |  | 0.6250 *** | 0.129 |  | Table D6, col (3) DV: Helpfulness, row T2: Std. Algorithm with AI |

### Checks: 32 failing, 186 warnings

- **fail** `tasks[0].results[12].effect:effect_value` number_not_in_quote: effect_value = -6.842 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = -41.16 does not appear in its quote
- **fail** `tasks[0].results[36].effect:effect_value` number_not_in_quote: effect_value = -81.76 does not appear in its quote
- **fail** `tasks[0].results[37].effect:effect_value` number_not_in_quote: effect_value = -6.187 does not appear in its quote
- **fail** `tasks[1].results[5].effect:effect_value` number_not_in_quote: effect_value = -1.939 does not appear in its quote
- **fail** `tasks[1].results[6].effect:effect_value` number_not_in_quote: effect_value = -0.9129 does not appear in its quote
- **fail** `tasks[1].results[8].effect:effect_value` number_not_in_quote: effect_value = 0.197 does not appear in its quote
- **fail** `tasks[1].results[9].effect:effect_value` number_not_in_quote: effect_value = 0.205 does not appear in its quote
- **fail** `tasks[1].results[23].effect:effect_value` number_not_in_quote: effect_value = 0.8019 does not appear in its quote
- **fail** `tasks[1].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.7978 does not appear in its quote
- **fail** `tasks[1].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.1011 does not appear in its quote
- **fail** `tasks[1].results[28].effect:effect_value` number_not_in_quote: effect_value = 0.1011 does not appear in its quote
- **fail** `tasks[1].results[30].effect:effect_value` number_not_in_quote: effect_value = 0.625 does not appear in its quote
- **fail** `tasks[0].results[8]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[10]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[12]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[14]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[16]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[17]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[19]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[20]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[22]` vs_self: vs_arm equals arm
- **fail** `tasks[0].results[23]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[8]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[9]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[11]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[13]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[14]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[16]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[17]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[19]` vs_self: vs_arm equals arm
- **fail** `tasks[1].results[20]` vs_self: vs_arm equals arm
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 13.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 61.58 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 70.68 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 21.51 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 24.59 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 33.57 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 47.35 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 24.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 17.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 26.76 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 1542 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.1142 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.1146 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1542 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.0812 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.0821 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1542 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.1618 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.1589 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.0824 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.103 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.2638 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.3359 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.1878 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.1773 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.0795 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.1818 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 80 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.2612 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 35.97 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 34.17 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 4966 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 2.036 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 4966 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 1.905 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 4966 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:p_value` number_on_page_not_in_quote: p_value = 0.0247 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 6 of 6; outcomes 7 of 7
- estimands: 39 in both runs, 0 only here, 0 only in r2
- estimates: 49 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 45/48
- design cells over 0 runs and the primary: 62 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 204 by 2 of 3 readings; also 202 (1)
- `tasks[0].soc_major_group`: '11' by 2 of 3 readings; also 13 (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[1].soc_major_group`: '11' by 2 of 3 readings; also 13 (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
