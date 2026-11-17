# Split extraction, a trial — Decision Making on Draft: Human-AI Collaboration in Supply Chains (a39e5de02f82)

Four passes run 2026-11-18 00:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 138,804 input and 105,514 output tokens, about $1.54. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Beer Game Study 1 | Participants played a 4-role supply chain simulation where upstream and downstream segments were randomly assigned to different free-form AI advisors. A post-game quiz on learning was administered but is excluded from outcomes as it is a post-treatment measure taken without the AI. | 189 undergraduate students (final dataset: 122 roles across 31 supply chains) | p. 8 ✓ “In our first study, we recruited 189 undergraduates from a business school program at a large public university.” |
| T2 | Beer Game Study 2 | Participants played a 4-role supply chain simulation individually, with their entire supply chain randomly assigned to a recommendation environment. A post-game quiz was administered but is excluded from outcomes as a post-treatment measure. | 204 undergraduate students (final dataset: 202 roles across 51 supply chains) | p. 17 ✓ “We recruited 204 undergraduate students from a business school program at a large public university. Participants played individually through a custom Beer Game application” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | No AI advisor | Supply chain segments without AI |  |  | p. 8 ✓ “We study three experimental conditions: (1) the control condition, a role receives no AI advisor” |
| T1 | T1 |  |  | Qualitative AI | Qualitative AI advisor providing directional guidance without an exact order quantity | Supply chain segments assigned to qualitative AI |  |  | p. 8 ✓ “Treatment 1, a role receives a qualitative AI advisor; and, (3) Treatment 2, a role receives a quantitative AI advisor. Treatment randomization occurs at the segment level” |
| T2 | T1 |  |  | Quantitative AI | Quantitative AI advisor providing explicit numerical ordering guidance | Supply chain segments assigned to quantitative AI |  |  | p. 8 ✓ “Treatment 2, a role receives a quantitative AI advisor. Treatment randomization occurs at the segment level within each supply chain.” |
| C2 | T2 | yes | no_ai_concurrent | Control | No recommendation | Supply chains in the control condition |  |  | p. 18 ✓ “In the control condition, participants received no order recommendation and submitted weekly orders using only their local game state.” |
| C3 | T2 | yes | placebo_tool | Std. Algorithm | Standard algorithmic order suggestion (non-generative software rule) | Supply chains assigned to the standard algorithmic recommendation |  |  | p. 18 ✓ “In Treatment 1, participants received a standard algorithmic order suggestion based on a transparent adaptive base-stock rule.” |
| T3 | T2 |  |  | Std. Algorithm with AI | Generative AI recommendation layered on top of the standard algorithmic recommendation | Supply chains assigned to the standard algorithmic suggestion and generative AI amendment |  |  | p. 18 ✓ “In Treatment 2, participants received both the standard algorithmic suggestion and an AI-adjusted suggestion.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| S1_Cost | Weekly Cost | $ | down | performance | other | other | worker | calculated using the common Beer Game cost structure | p. 7 ✓ “Weekly cost is calculated using the common Beer Game cost structure described above, with holding costs for excess inventory and backorder costs for unmet demand.” |
| S1_AVPO | Average Variance of Placed Orders (AVPO) | variance | down | performance | dispersion | performance_dispersion | worker | time-series variance of placed orders for a given role | p. 7 ✓ “Order volatility is measured using the average variance of orders placed (A VPO), calculated at the role level over the course of the game” |
| S1_Order | Order Volume | cases | neutral | behaviour |  | other | worker | the order placed by the role during the week | p. 13 ✗ “We regress this order on three key state variables observed by the participant in that week: current downstream demand, current inventory or backorder position, and outstanding orders” |
| S1_Resp_Inv | Responsiveness to Inventory/Backlog | coefficient | neutral | behaviour |  | other | worker | interaction between inventory/backlog and treatment condition | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_Resp_Out | Responsiveness to Outstanding Orders | coefficient | neutral | behaviour |  | other | worker | interaction between outstanding orders and treatment condition | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_Resp_Dem | Responsiveness to Downstream Demand | coefficient | neutral | behaviour |  | other | worker | interaction between downstream demand and treatment condition | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_Dev | Absolute Order Deviation from Benchmark | cases | down | performance | other | other | worker | absolute difference between the realized order and an adaptive base-stock target | p. 33 ✓ “We measure order deviation as the absolute difference between the realized order and this benchmark” |
| S1_Help | Perceived Helpfulness | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | participants rated the helpfulness of the advice on a 5-point scale | p. 8 ✓ “Participants who received advice also rated the helpfulness of the advice on a 5-point scale.” |
| S2_Cost | Weekly Cost | $ | down | performance | other | other | worker | calculated using the common Beer Game cost structure | p. 20 ✓ “Weekly cost is computed using the same holding and backorder cost structure as in the main Beer Game environment.” |
| S2_AVPO | Average Variance of Placed Orders (AVPO) | variance | down | performance | dispersion | performance_dispersion | worker | time-series variance of placed orders for a given role | p. 20 ✓ “Figure 4 plots ln(A V PO) by role and treatment condition. As in Study 1, order variance generally increases moving upstream” |
| S2_Order | Order Volume | cases | neutral | behaviour |  | other | worker | the order placed by the role during the week | p. 22 ✓ “Following the Study 1 order-volume analysis, we regress weekly orders on inventory/backlog, outstanding orders, and downstream demand” |
| S2_Resp_Inv | Responsiveness to Inventory/Backlog | coefficient | neutral | behaviour |  | other | worker | interaction between inventory/backlog and treatment condition | p. 22 ✗ “and then interact those behavioral drivers with the two recommendation-treatment indicators.” |
| S2_Resp_Out | Responsiveness to Outstanding Orders | coefficient | neutral | behaviour |  | other | worker | interaction between outstanding orders and treatment condition | p. 22 ✗ “and then interact those behavioral drivers with the two recommendation-treatment indicators.” |
| S2_Resp_Dem | Responsiveness to Downstream Demand | coefficient | neutral | behaviour |  | other | worker | interaction between downstream demand and treatment condition | p. 22 ✗ “and then interact those behavioral drivers with the two recommendation-treatment indicators.” |
| S2_Dev | Standard Algorithm Deviation | cases | down | performance | other | other | worker | absolute distance between the participant's order and the displayed standard algorithmic recommendation | p. 20 ✓ “Standard algorithm deviation (StdAlgDeviation) is the absolute distance between the participant’s order and the displayed standard algorithmic recommendation” |
| S2_Help | Perceived Helpfulness | 1 to 5 scale | up | subjective |  | secondary_outcome | worker | participants rated the helpfulness of the advice on a 5-point scale | p. 39 ✓ “We first examine participants’ helpfulness ratings of the displayed recommendations; see Table D6.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| S1_E1 | T1 | T1 vs C | S1_Cost | Full sample |  | ai_vs_no_ai |  | Table 1 | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for the full sample. | p. 10 ✓ “We first estimate a baseline specification without spillover terms to assess whether treated roles incur lower weekly costs than untreated roles.” |
| S1_E2 | T1 | T2 vs C | S1_Cost | Full sample |  | ai_vs_no_ai |  | Table 1 | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for the full sample. | p. 10 ✓ “We first estimate a baseline specification without spillover terms to assess whether treated roles incur lower weekly costs than untreated roles.” |
| S1_E3 | T1 | T1 vs C | S1_Cost | L1 Qualitative Neighbors |  | ai_vs_no_ai |  | Table 1 | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for L1 Qualitative Neighbors. | p. 10 ✓ “We then augment this model with measures of treatment spillover externalities, following the logic of Miguel and Kremer (2004)” |
| S1_E4 | T1 | T2 vs C | S1_Cost | L1 Quantitative Neighbors |  | ai_vs_no_ai |  | Table 1 | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for L1 Quantitative Neighbors. | p. 10 ✓ “We then augment this model with measures of treatment spillover externalities, following the logic of Miguel and Kremer (2004)” |
| S1_E5 | T1 | T1 vs C | S1_Cost | L2 Qualitative Neighbors |  | ai_vs_no_ai |  | Table 1 | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for L2 Qualitative Neighbors. | p. 10 ✓ “We then augment this model with measures of treatment spillover externalities, following the logic of Miguel and Kremer (2004)” |
| S1_E6 | T1 | T2 vs C | S1_Cost | L2 Quantitative Neighbors |  | ai_vs_no_ai |  | Table 1 | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for L2 Quantitative Neighbors. | p. 10 ✓ “We then augment this model with measures of treatment spillover externalities, following the logic of Miguel and Kremer (2004)” |
| S1_E7 | T1 | T1 vs C | S1_Cost | by AI Engagement |  | interaction |  | Table B4, Figure 3 | In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for by AI Engagement. | p. 15 ✓ “we estimate a variation of (1) that includes each role’s engagement with the AI assistant and its interaction with the qualitative- and quantitative-treatment indicators.” |
| S1_E8 | T1 | T2 vs C | S1_Cost | by AI Engagement |  | interaction |  | Table B4, Figure 3 | In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for by AI Engagement. | p. 15 ✓ “we estimate a variation of (1) that includes each role’s engagement with the AI assistant and its interaction with the qualitative- and quantitative-treatment indicators.” |
| S1_E9 | T1 | T1 vs C | S1_AVPO | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Beer Game Study 1, Qualitative AI versus Control on Average Variance of Placed Orders (AVPO), for the full sample. | p. 10 ✓ “Figure 2 presents ln(A V PO) by role and chain treatment condition.” |
| S1_E10 | T1 | T2 vs C | S1_AVPO | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Beer Game Study 1, Quantitative AI versus Control on Average Variance of Placed Orders (AVPO), for the full sample. | p. 10 ✓ “Figure 2 presents ln(A V PO) by role and chain treatment condition.” |
| S1_E11 | T1 | T1 vs C | S1_Order | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E12 | T1 | T2 vs C | S1_Order | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E13 | T1 | T1 vs C | S1_Resp_Inv | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Inventory/Backlog, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E14 | T1 | T2 vs C | S1_Resp_Inv | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Inventory/Backlog, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E15 | T1 | T1 vs C | S1_Resp_Out | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Outstanding Orders, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E16 | T1 | T2 vs C | S1_Resp_Out | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Outstanding Orders, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E17 | T1 | T1 vs C | S1_Resp_Dem | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Downstream Demand, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E18 | T1 | T2 vs C | S1_Resp_Dem | Full sample |  | ai_vs_no_ai |  | Table 2 | In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Downstream Demand, for the full sample. | p. 13 ✓ “The model in column (2) interacts these behavioral drivers with role-level treatment status to test whether AI advice changes those response patterns” |
| S1_E19 | T1 | T1 vs C | S1_Dev | Full sample |  | ai_vs_no_ai |  | Table B1 | In Beer Game Study 1, Qualitative AI versus Control on Absolute Order Deviation from Benchmark, for the full sample. | p. 33 ✓ “Table B1 shows that qualitative AI consistently reduces absolute deviation from the adaptive benchmark across EWMA specifications” |
| S1_E20 | T1 | T2 vs C | S1_Dev | Full sample |  | ai_vs_no_ai |  | Table B1 | In Beer Game Study 1, Quantitative AI versus Control on Absolute Order Deviation from Benchmark, for the full sample. | p. 33 ✓ “Table B1 shows that qualitative AI consistently reduces absolute deviation from the adaptive benchmark across EWMA specifications, whereas quantitative AI does not.” |
| S1_E21 | T1 | T2 vs T1 | S1_Help | Full sample |  | ai_vs_ai |  | Table B2 | In Beer Game Study 1, Quantitative AI versus Qualitative AI on Perceived Helpfulness, for the full sample. | p. 34 ✓ “Table B2 shows that participants assigned to the quantitative AI condition rated the advisor as significantly more helpful than those assigned to the qualitative AI condition” |
| S2_E1 | T2 | C3 vs C2 | S2_Cost | Full sample |  | ai_vs_no_ai |  | Table 3 | In Beer Game Study 2, Std. Algorithm versus Control on Weekly Cost, for the full sample. | p. 21 ✓ “We first estimate the role-week cost model from (1), replacing the Study 1 treatment indicators with indicators for Treatment 1 (Std. Algorithm) and Treatment 2” |
| S2_E2 | T2 | T3 vs C2 | S2_Cost | Full sample |  | ai_vs_no_ai |  | Table 3 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Weekly Cost, for the full sample. | p. 21 ✓ “We first estimate the role-week cost model from (1), replacing the Study 1 treatment indicators with indicators for Treatment 1 (Std. Algorithm) and Treatment 2” |
| S2_E3 | T2 | T3 vs C3 | S2_Cost | Full sample |  | ai_vs_no_ai |  | Table 3 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for the full sample. | p. 21 ✓ “The difference between Treatment 2 and Treatment 1 is also statistically significant: Treatment 2 lowers weekly cost by an additional 2.680” |
| S2_E4 | T2 | T3 vs C3 | S2_Cost | Controlling for recommendation adherence |  | ai_vs_no_ai |  | Table 4 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for Controlling for recommendation adherence. | p. 21 ✓ “Table 4 restricts the sample to treated observations, where the standard algorithm recommendation was displayed.” |
| S2_E5 | T2 | C3 vs C2 | S2_AVPO | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Beer Game Study 2, Std. Algorithm versus Control on Average Variance of Placed Orders (AVPO), for the full sample. | p. 20 ✓ “Figure 4 plots ln(A V PO) by role and treatment condition.” |
| S2_E6 | T2 | T3 vs C2 | S2_AVPO | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Average Variance of Placed Orders (AVPO), for the full sample. | p. 20 ✓ “Figure 4 plots ln(A V PO) by role and treatment condition.” |
| S2_E7 | T2 | T3 vs C3 | S2_AVPO | Full sample |  | ai_vs_no_ai |  | Figure 4 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Average Variance of Placed Orders (AVPO), for the full sample. | p. 20 ✓ “Figure 4 plots ln(A V PO) by role and treatment condition.” |
| S2_E8 | T2 | C3 vs C2 | S2_Order | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm versus Control on Order Volume, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E9 | T2 | T3 vs C2 | S2_Order | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Order Volume, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E10 | T2 | C3 vs C2 | S2_Resp_Inv | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Inventory/Backlog, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E11 | T2 | T3 vs C2 | S2_Resp_Inv | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Inventory/Backlog, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E12 | T2 | C3 vs C2 | S2_Resp_Out | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Outstanding Orders, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E13 | T2 | T3 vs C2 | S2_Resp_Out | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Outstanding Orders, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E14 | T2 | C3 vs C2 | S2_Resp_Dem | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Downstream Demand, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E15 | T2 | T3 vs C2 | S2_Resp_Dem | Full sample |  | ai_vs_no_ai |  | Table 5 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Downstream Demand, for the full sample. | p. 23 ✓ “The model in column (2) estimates the interacted model using all conditions, with control as the omitted category.” |
| S2_E16 | T2 | C3 vs C2 | S2_Dev | Full sample | Over time | ai_vs_no_ai |  | Figure 5 | In Beer Game Study 2, Std. Algorithm versus Control on Standard Algorithm Deviation, at Over time. | p. 23 ✓ “Figure 5 plots week-specific estimates of absolute distance from the standard algorithm recommendation.” |
| S2_E17 | T2 | T3 vs C2 | S2_Dev | Full sample | Over time | ai_vs_no_ai |  | Figure 5 | In Beer Game Study 2, Std. Algorithm with AI versus Control on Standard Algorithm Deviation, at Over time. | p. 23 ✓ “Figure 5 plots week-specific estimates of absolute distance from the standard algorithm recommendation.” |
| S2_E18 | T2 | T3 vs C3 | S2_Dev | Full sample |  | ai_vs_no_ai |  | Table 6, Figure 5 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Standard Algorithm Deviation, for the full sample. | p. 26 ✓ “To do so, we focus only on observations where the benchmark recommendation was displayed, comparing Treatment 2 to Treatment 1” |
| S2_E19 | T2 | T3 vs C3 | S2_Help | Full sample |  | ai_vs_no_ai |  | Table D6 | In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Perceived Helpfulness, for the full sample. | p. 39 ✓ “Columns (1) and (2) compare ratings of the standard algorithm recommendation across the two recommendation conditions.” |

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
- p. 14 ✓ “qualitative AI: the implied outstanding-orders response under qualitative treatment is approximately zero (0.3426−0.3530≈ −0.0104), whereas the implied response under quantitative treatment remains positive but smaller (0.3426−0.2239≈0.1187” — implied response to outstanding orders under treatment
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

### S1_E1 — In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E1_est1 | main | Table 1, col (1) DV: Cost, row T1: Qualitative AI | Baseline model without spillover controls |  |  |  |  |  |  | 2858 | −38.72 ** | -38.72 | regression_coefficient | $ | 13.26 |  |  | ** |  |  | p. 12 ✓ “T1: Qualitative AI \| −38.72 ** \| −154.3 *” | p. 11 ✓ “In the baseline model in column (1), qualitative AI assistance is associated with significantly lower weekly costs relative to control (−38.72, p < 0.01)” |
| S1_E1_est2 | supporting | Table 1, col (2) DV: Cost, row T1: Qualitative AI | Model controlling for local treatment externalities |  |  |  |  |  |  | 2858 | −154.3 * | -154.3 | regression_coefficient | $ | 61.58 |  |  | * |  |  | p. 12 ✓ “T1: Qualitative AI \| −38.72 ** \| −154.3 *” | p. 11 ✓ “Once indirect local treatment externalities are controlled for, the effect of qualitative treatment becomes substantially more negative (−154.3, p < 0.05)” |

*Why S1_E1_est1 is the main estimate:* The first column of the main text table reporting the baseline model.

### S1_E2 — In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E2_est1 | main | Table 1, col (1) DV: Cost, row T2: Quantitative AI | Baseline model without spillover controls |  |  |  |  |  |  | 2858 | 48.42 * | 48.42 | regression_coefficient | $ | 21.51 |  |  | * |  |  | p. 12 ✓ “T2: Quantitative AI \| 48.42 * \| 13.52” | p. 11 ✓ “whereas quantitative AI assistance is associated with significantly higher weekly costs relative to control (48.42, p < 0.05).” |
| S1_E2_est2 | supporting | Table 1, col (2) DV: Cost, row T2: Quantitative AI | Model controlling for local treatment externalities |  |  |  |  |  |  | 2858 | 13.52 | 13.52 | regression_coefficient | $ | 24.59 |  |  |  |  |  | p. 12 ✓ “T2: Quantitative AI \| 48.42 * \| 13.52” | p. 11 ✓ “while the coefficient on quantitative treatment shrinks in magnitude and becomes statistically insignificant (13.52, n.s.).” |

*Why S1_E2_est1 is the main estimate:* First column of the main text table reporting the baseline model.

### S1_E3 — In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for L1 Qualitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E3_est1 | main | Table 1, col (2) DV: Cost, row L1 Qualitative Neighbors (QualNeighbors (1)) | Spillover effect from L1 Qualitative Neighbors |  |  |  |  |  |  | 2858 | 102.1 * | 102.1 | regression_coefficient | $ | 47.35 |  |  | * |  |  | p. 12 ✓ “L1 Qualitative Neighbors (QualNeighbors (1)) \|  \| 102.1 *” | p. 11 ✓ “Having an immediately adjacent qualitative-treated neighbor increases weekly cost by 102.1 (p < 0.05)” |

*Why S1_E3_est1 is the main estimate:* Only estimate provided for this subgroup spillover effect.

### S1_E4 — In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for L1 Quantitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E4_est1 | main | Table 1, col (2) DV: Cost, row L1 Quantitative Neighbors (QuantNeighbors (1)) | Spillover effect from L1 Quantitative Neighbors |  |  |  |  |  |  | 2858 | 50.71 * | 50.71 | regression_coefficient | $ | 24.79 |  |  | * |  |  | p. 12 ✓ “L1 Quantitative Neighbors (QuantNeighbors (1)) \|  \| 50.71 *” | p. 11 ✓ “while an immediately adjacent quantitative-treated neighbor increases weekly cost by 50.71 (p < 0.05).” |

*Why S1_E4_est1 is the main estimate:* Only estimate provided for this subgroup spillover effect.

### S1_E5 — In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for L2 Qualitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E5_est1 | main | Table 1, col (2) DV: Cost, row L2 Qualitative Neighbors (QualNeighbors (2)) | Spillover effect from L2 Qualitative Neighbors |  |  |  |  |  |  | 2858 | −6.842 | -6.842 | regression_coefficient | $ | 17.03 |  |  |  |  |  | p. 12 ✓ “L2 Qualitative Neighbors (QualNeighbors (2)) \|  \| −6.842” |  |

*Why S1_E5_est1 is the main estimate:* Only estimate provided for this subgroup spillover effect.

### S1_E6 — In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for L2 Quantitative Neighbors.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E6_est1 | main | Table 1, col (2) DV: Cost, row L2 Quantitative Neighbors (QuantNeighbors (2)) | Spillover effect from L2 Quantitative Neighbors |  |  |  |  |  |  | 2858 | −41.16 | -41.16 | regression_coefficient | $ | 26.76 |  |  |  |  |  | p. 12 ✓ “L2 Quantitative Neighbors (QuantNeighbors (2)) \|  \| −41.16” |  |

*Why S1_E6_est1 is the main estimate:* Only estimate provided for this subgroup spillover effect.

### S1_E7 — In Beer Game Study 1, Qualitative AI versus Control on Weekly Cost, for by AI Engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E7_est1 | main | Table B4, col (1) DV: Cost, row Qualitative AI × AI Engagement | Interaction between qualitative AI treatment and raw AI engagement |  |  |  |  |  |  | 2858 | −0.0708 | -0.0708 | interaction | $ | 0.0795 |  |  |  |  |  | p. 36 ✓ “Qualitative AI × AI Engagement \| −0.0708” |  |

*Why S1_E7_est1 is the main estimate:* Reported in an appendix table for a specific mechanism.

### S1_E8 — In Beer Game Study 1, Quantitative AI versus Control on Weekly Cost, for by AI Engagement.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E8_est1 | main | Table B4, col (1) DV: Cost, row Quantitative AI × AI Engagement | Interaction between quantitative AI treatment and raw AI engagement |  |  |  |  |  |  | 2858 | −0.3330 . | -0.333 | interaction | $ | 0.1818 |  |  | . |  |  | p. 36 ✓ “Quantitative AI × AI Engagement \| −0.3330 .” | p. 35 ✓ “However, the marginally significant negative interaction for quantitative AI (−0.3330, p < 0.1) suggests that its performance improves with engagement.” |

*Why S1_E8_est1 is the main estimate:* Reported in an appendix table for a specific mechanism.

### S1_E9 — In Beer Game Study 1, Qualitative AI versus Control on Average Variance of Placed Orders (AVPO), for the full sample.

*No estimate mapped.*

### S1_E10 — In Beer Game Study 1, Quantitative AI versus Control on Average Variance of Placed Orders (AVPO), for the full sample.

*No estimate mapped.*

### S1_E11 — In Beer Game Study 1, Qualitative AI versus Control on Order Volume, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E11_est1 | main | Table 2, col (2) DV: Order, row T1: Qualitative AI | Full sample interacting treatment with behavioral covariates |  |  |  |  |  |  | 2858 | 68.71 ** | 68.71 | regression_coefficient | cases | 26.65 |  |  | ** |  |  | p. 14 ✓ “T1: Qualitative AI \|  \| 68.71 **” |  |

*Why S1_E11_est1 is the main estimate:* The main effect in the primary behavioral ordering response model.

### S1_E12 — In Beer Game Study 1, Quantitative AI versus Control on Order Volume, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E12_est1 | main | Table 2, col (2) DV: Order, row T2: Quantitative AI | Full sample interacting treatment with behavioral covariates |  |  |  |  |  |  | 2858 | 76.40 ** | 76.4 | regression_coefficient | cases | 24.59 |  |  | ** |  |  | p. 14 ✓ “T2: Quantitative AI \|  \| 76.40 **” |  |

*Why S1_E12_est1 is the main estimate:* The main effect in the primary behavioral ordering response model.

### S1_E13 — In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Inventory/Backlog, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E13_est1 | main | Table 2, col (2) DV: Order, row Inventory/Backlog × Qualitative | Interaction between inventory/backlog and qualitative treatment |  |  |  |  |  |  | 2858 | 0.1107 | 0.1107 | interaction | coefficient | 0.1878 |  |  |  |  |  | p. 14 ✓ “Inventory/Backlog × Qualitative \|  \| 0.1107” |  |

*Why S1_E13_est1 is the main estimate:* The central test of behavioral mechanism interaction reported in the main text.

### S1_E14 — In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Inventory/Backlog, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E14_est1 | main | Table 2, col (2) DV: Order, row Inventory/Backlog × Quantitative | Interaction between inventory/backlog and quantitative treatment |  |  |  |  |  |  | 2858 | −0.3018 . | -0.3018 | interaction | coefficient | 0.1773 |  |  | . |  |  | p. 14 ✓ “Inventory/Backlog × Quantitative \|  \| −0.3018 .” |  |

*Why S1_E14_est1 is the main estimate:* The central test of behavioral mechanism interaction reported in the main text.

### S1_E15 — In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Outstanding Orders, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E15_est1 | main | Table 2, col (2) DV: Order, row Outstanding Orders × Qualitative | Interaction between outstanding orders and qualitative treatment |  |  |  |  |  |  | 2858 | −0.3530 *** | -0.353 | interaction | coefficient | 0.0824 |  |  | *** |  |  | p. 14 ✓ “Outstanding Orders × Qualitative \|  \| −0.3530 ***” | p. 13 ✓ “The interaction between outstanding orders and qualitative treatment is large and negative (−0.3530, p < 0.001)” |

*Why S1_E15_est1 is the main estimate:* The central test of behavioral mechanism interaction reported in the main text.

### S1_E16 — In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Outstanding Orders, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E16_est1 | main | Table 2, col (2) DV: Order, row Outstanding Orders × Quantitative | Interaction between outstanding orders and quantitative treatment |  |  |  |  |  |  | 2858 | −0.2239 * | -0.2239 | interaction | coefficient | 0.103 |  |  | * |  |  | p. 14 ✓ “Outstanding Orders × Quantitative \|  \| −0.2239 *” | p. 13 ✓ “and the corresponding interaction for quantitative treatment is also negative (−0.2239, p < 0.05)” |

*Why S1_E16_est1 is the main estimate:* The central test of behavioral mechanism interaction reported in the main text.

### S1_E17 — In Beer Game Study 1, Qualitative AI versus Control on Responsiveness to Downstream Demand, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E17_est1 | main | Table 2, col (2) DV: Order, row Downstream Demand × Qualitative | Interaction between downstream demand and qualitative treatment |  |  |  |  |  |  | 2858 | 0.9657 *** | 0.9657 | interaction | coefficient | 0.2638 |  |  | *** |  |  | p. 14 ✓ “Downstream Demand × Qualitative \|  \| 0.9657 ***” | p. 14 ✓ “the qualitative advisor substantially increases responsiveness to downstream demand: the interaction term is positive and highly significant (0.9657, p < 0.001)” |

*Why S1_E17_est1 is the main estimate:* The central test of behavioral mechanism interaction reported in the main text.

### S1_E18 — In Beer Game Study 1, Quantitative AI versus Control on Responsiveness to Downstream Demand, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E18_est1 | main | Table 2, col (2) DV: Order, row Downstream Demand × Quantitative | Interaction between downstream demand and quantitative treatment |  |  |  |  |  |  | 2858 | 0.3449 | 0.3449 | interaction | coefficient | 0.3359 |  |  |  |  |  | p. 14 ✓ “Downstream Demand × Quantitative \|  \| 0.3449” |  |

*Why S1_E18_est1 is the main estimate:* The central test of behavioral mechanism interaction reported in the main text.

### S1_E19 — In Beer Game Study 1, Qualitative AI versus Control on Absolute Order Deviation from Benchmark, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E19_est1 | robustness | Table B1, col (1), row T1: Qualitative AI | Order deviation with EWMA smoothing lambda = 0.1 |  |  |  |  |  |  | 2858 | −62.22 * | -62.22 | regression_coefficient | cases | 25.86 |  |  | * |  |  | p. 33 ✓ “T1: Qualitative AI \| −62.22 * \| −71.02 * \| −81.76 * \| −91.51 * \| −98.14 * \| −99.79 *” |  |
| S1_E19_est2 | robustness | Table B1, col (2), row T1: Qualitative AI | Order deviation with EWMA smoothing lambda = 0.3 |  |  |  |  |  |  | 2858 | −71.02 * | -71.02 | regression_coefficient | cases | 31.05 |  |  | * |  |  | p. 33 ✓ “T1: Qualitative AI \| −62.22 * \| −71.02 * \| −81.76 * \| −91.51 * \| −98.14 * \| −99.79 *” |  |
| S1_E19_est3 | robustness | Table B1, col (3), row T1: Qualitative AI | Order deviation with EWMA smoothing lambda = 0.5 |  |  |  |  |  |  | 2858 | −81.76 * | -81.76 | regression_coefficient | cases | 35.97 |  |  | * |  |  | p. 33 ✓ “T1: Qualitative AI \| −62.22 * \| −71.02 * \| −81.76 * \| −91.51 * \| −98.14 * \| −99.79 *” |  |
| S1_E19_est4 | robustness | Table B1, col (4), row T1: Qualitative AI | Order deviation with EWMA smoothing lambda = 0.7 |  |  |  |  |  |  | 2858 | −91.51 * | -91.51 | regression_coefficient | cases | 40.58 |  |  | * |  |  | p. 33 ✓ “T1: Qualitative AI \| −62.22 * \| −71.02 * \| −81.76 * \| −91.51 * \| −98.14 * \| −99.79 *” |  |
| S1_E19_est5 | robustness | Table B1, col (5), row T1: Qualitative AI | Order deviation with EWMA smoothing lambda = 0.9 |  |  |  |  |  |  | 2858 | −98.14 * | -98.14 | regression_coefficient | cases | 45.18 |  |  | * |  |  | p. 33 ✓ “T1: Qualitative AI \| −62.22 * \| −71.02 * \| −81.76 * \| −91.51 * \| −98.14 * \| −99.79 *” |  |
| S1_E19_est6 | robustness | Table B1, col (6), row T1: Qualitative AI | Order deviation with EWMA smoothing lambda = 1.0 |  |  |  |  |  |  | 2858 | −99.79 * | -99.79 | regression_coefficient | cases | 47.65 |  |  | * |  |  | p. 33 ✓ “T1: Qualitative AI \| −62.22 * \| −71.02 * \| −81.76 * \| −91.51 * \| −98.14 * \| −99.79 *” |  |

### S1_E20 — In Beer Game Study 1, Quantitative AI versus Control on Absolute Order Deviation from Benchmark, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E20_est1 | robustness | Table B1, col (1), row T2: Quantitative AI | Order deviation with EWMA smoothing lambda = 0.1 |  |  |  |  |  |  | 2858 | −9.224 | -9.224 | regression_coefficient | cases | 21.25 |  |  |  |  |  | p. 33 ✓ “T2: Quantitative AI \| −9.224 \| −8.318 \| −6.187 \| −8.022 \| −9.868 \| −10.37” |  |
| S1_E20_est2 | robustness | Table B1, col (2), row T2: Quantitative AI | Order deviation with EWMA smoothing lambda = 0.3 |  |  |  |  |  |  | 2858 | −8.318 | -8.318 | regression_coefficient | cases | 28.14 |  |  |  |  |  | p. 33 ✓ “T2: Quantitative AI \| −9.224 \| −8.318 \| −6.187 \| −8.022 \| −9.868 \| −10.37” |  |
| S1_E20_est3 | robustness | Table B1, col (3), row T2: Quantitative AI | Order deviation with EWMA smoothing lambda = 0.5 |  |  |  |  |  |  | 2858 | −6.187 | -6.187 | regression_coefficient | cases | 34.17 |  |  |  |  |  | p. 33 ✓ “T2: Quantitative AI \| −9.224 \| −8.318 \| −6.187 \| −8.022 \| −9.868 \| −10.37” |  |
| S1_E20_est4 | robustness | Table B1, col (4), row T2: Quantitative AI | Order deviation with EWMA smoothing lambda = 0.7 |  |  |  |  |  |  | 2858 | −8.022 | -8.022 | regression_coefficient | cases | 39.05 |  |  |  |  |  | p. 33 ✓ “T2: Quantitative AI \| −9.224 \| −8.318 \| −6.187 \| −8.022 \| −9.868 \| −10.37” |  |
| S1_E20_est5 | robustness | Table B1, col (5), row T2: Quantitative AI | Order deviation with EWMA smoothing lambda = 0.9 |  |  |  |  |  |  | 2858 | −9.868 | -9.868 | regression_coefficient | cases | 43.62 |  |  |  |  |  | p. 33 ✓ “T2: Quantitative AI \| −9.224 \| −8.318 \| −6.187 \| −8.022 \| −9.868 \| −10.37” |  |
| S1_E20_est6 | robustness | Table B1, col (6), row T2: Quantitative AI | Order deviation with EWMA smoothing lambda = 1.0 |  |  |  |  |  |  | 2858 | −10.37 | -10.37 | regression_coefficient | cases | 45.99 |  |  |  |  |  | p. 33 ✓ “T2: Quantitative AI \| −9.224 \| −8.318 \| −6.187 \| −8.022 \| −9.868 \| −10.37” |  |

### S1_E21 — In Beer Game Study 1, Quantitative AI versus Qualitative AI on Perceived Helpfulness, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S1_E21_est1 | main | Table B2, col (1) DV: Helpfulness, row Quantitative AI | Model comparing perceived helpfulness ratings among treated participants |  |  |  |  |  |  | 80 | 0.6441 * | 0.6441 | regression_coefficient | 1 to 5 scale | 0.2612 |  |  | * |  |  | p. 34 ✓ “Quantitative AI \| 0.6441 *” | p. 34 ✓ “Table B2 shows that participants assigned to the quantitative AI condition rated the advisor as significantly more helpful than those assigned to the qualitative AI condition (β = 0.644, p < 0.05).” |

*Why S1_E21_est1 is the main estimate:* Secondary outcome analysis reported in an appendix table.

### S2_E1 — In Beer Game Study 2, Std. Algorithm versus Control on Weekly Cost, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E1_est1 | main | Table 3, col (1) DV: Cost, row T1: Std. Algorithm | Baseline model for Study 2 |  |  |  |  |  |  | 4966 | −5.954 ** | -5.954 | regression_coefficient | $ | 2.036 |  |  | ** |  |  | p. 22 ✓ “T1: Std. Algorithm \| −5.954 **” | p. 21 ✓ “The standard algorithm recommendation reduces weekly cost by 5.954 (p < 0.01)” |

*Why S2_E1_est1 is the main estimate:* Main text table reporting the primary treatment effect on cost.

### S2_E2 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Weekly Cost, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E2_est1 | main | Table 3, col (1) DV: Cost, row T2: Std. Algorithm with AI | Baseline model for Study 2 |  |  |  |  |  |  | 4966 | −8.634 *** | -8.634 | regression_coefficient | $ | 1.905 |  |  | *** |  |  | p. 22 ✓ “T2: Std. Algorithm with AI \| −8.634 ***” | p. 21 ✓ “while the standard-algorithm-plus-AI condition reduces weekly cost by 8.634 (p < 0.001).” |

*Why S2_E2_est1 is the main estimate:* Main text table reporting the primary treatment effect on cost.

### S2_E3 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E3_est1 | main | Table 3, col (1) DV: Cost, row T2 − T1 | Test of equality between T1 and T2 coefficients |  |  |  |  |  |  | 4966 | −2.680 * | -2.68 | regression_coefficient | $ |  |  | 0.0247 | * |  |  | p. 22 ✓ “T2 − T1 \| −2.680 *” | p. 21 ✓ “Treatment 2 lowers weekly cost by an additional 2.680 relative to Treatment 1 (p < 0.05).” |

*Why S2_E3_est1 is the main estimate:* The direct statistical test comparing the two treatments on cost.

### S2_E4 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Weekly Cost, for Controlling for recommendation adherence.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E4_est1 | main | Table 4, col (1) DV: Weekly Cost, row T2: Std. Algorithm + AI | Controlling for deviation from the standard algorithm |  |  |  |  |  |  | 3216 | −1.939 . | -1.939 | regression_coefficient | $ | 1.148 |  |  | . |  |  | p. 22 ✓ “T2: Std. Algorithm + AI \| −1.939 . \| −0.9129” |  |
| S2_E4_est2 | supporting | Table 4, col (2) DV: Weekly Cost, row T2: Std. Algorithm + AI | Controlling for deviation from standard algorithm and AI amendment weight |  |  |  |  |  |  | 3216 | −0.9129 | -0.9129 | regression_coefficient | $ | 1.263 |  |  |  |  |  | p. 22 ✓ “T2: Std. Algorithm + AI \| −1.939 . \| −0.9129” |  |

*Why S2_E4_est1 is the main estimate:* The first column of the main text table exploring recommendation adherence.

### S2_E5 — In Beer Game Study 2, Std. Algorithm versus Control on Average Variance of Placed Orders (AVPO), for the full sample.

*No estimate mapped.*

### S2_E6 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Average Variance of Placed Orders (AVPO), for the full sample.

*No estimate mapped.*

### S2_E7 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Average Variance of Placed Orders (AVPO), for the full sample.

*No estimate mapped.*

### S2_E8 — In Beer Game Study 2, Std. Algorithm versus Control on Order Volume, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E8_est1 | main | Table 5, col (2) DV: Order, row T1: Std. Algorithm | Full sample interacting treatments with behavioral covariates |  |  |  |  |  |  | 4966 | −2.637 | -2.637 | regression_coefficient | cases | 3.916 |  |  |  |  |  | p. 24 ✓ “T1: Std. Algorithm \|  \| −2.637” |  |

*Why S2_E8_est1 is the main estimate:* The main effect of T1 in the behavioral ordering response model.

### S2_E9 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Order Volume, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E9_est1 | main | Table 5, col (2) DV: Order, row T2: Std. Algorithm with AI | Full sample interacting treatments with behavioral covariates |  |  |  |  |  |  | 4966 | 0.0189 | 0.0189 | regression_coefficient | cases | 2.495 |  |  |  |  |  | p. 24 ✓ “T2: Std. Algorithm with AI \|  \| 0.0189” |  |

*Why S2_E9_est1 is the main estimate:* The main effect of T2 in the behavioral ordering response model.

### S2_E10 — In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Inventory/Backlog, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E10_est1 | main | Table 5, col (2) DV: Order, row Inventory/Backlog × T1 | Interaction between inventory/backlog and standard algorithm treatment |  |  |  |  |  |  | 4966 | −0.0598 | -0.0598 | interaction | coefficient | 0.0403 |  |  |  |  |  | p. 24 ✓ “Inventory/Backlog × T1 \|  \| −0.0598” |  |

*Why S2_E10_est1 is the main estimate:* The key behavioral mechanism interaction.

### S2_E11 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Inventory/Backlog, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E11_est1 | main | Table 5, col (2) DV: Order, row Inventory/Backlog × T2 | Interaction between inventory/backlog and AI augmented treatment |  |  |  |  |  |  | 4966 | −0.0687 . | -0.0687 | interaction | coefficient | 0.037 |  |  | . |  |  | p. 24 ✓ “Inventory/Backlog × T2 \|  \| −0.0687 .” |  |

*Why S2_E11_est1 is the main estimate:* The key behavioral mechanism interaction.

### S2_E12 — In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Outstanding Orders, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E12_est1 | main | Table 5, col (2) DV: Order, row Outstanding Orders × T1 | Interaction between outstanding orders and standard algorithm treatment |  |  |  |  |  |  | 4966 | −0.1424 * | -0.1424 | interaction | coefficient | 0.0571 |  |  | * |  |  | p. 24 ✓ “Outstanding Orders × T1 \|  \| −0.1424 *” | p. 23 ✓ “the interaction is negative for Treatment 1 (−0.1424, p < 0.05)” |

*Why S2_E12_est1 is the main estimate:* The key behavioral mechanism interaction reported in the main text.

### S2_E13 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Outstanding Orders, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E13_est1 | main | Table 5, col (2) DV: Order, row Outstanding Orders × T2 | Interaction between outstanding orders and AI augmented treatment |  |  |  |  |  |  | 4966 | −0.2156 *** | -0.2156 | interaction | coefficient | 0.0452 |  |  | *** |  |  | p. 24 ✓ “Outstanding Orders × T2 \|  \| −0.2156 ***” | p. 23 ✓ “and even more negative for Treatment 2 (−0.2156, p < 0.001).” |

*Why S2_E13_est1 is the main estimate:* The key behavioral mechanism interaction reported in the main text.

### S2_E14 — In Beer Game Study 2, Std. Algorithm versus Control on Responsiveness to Downstream Demand, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E14_est1 | main | Table 5, col (2) DV: Order, row Downstream Demand × T1 | Interaction between downstream demand and standard algorithm treatment |  |  |  |  |  |  | 4966 | 0.8019 * | 0.8019 | interaction | coefficient | 0.3447 |  |  | * |  |  | p. 24 ✓ “Downstream Demand × T1 \|  \| 0.8019 *” |  |

*Why S2_E14_est1 is the main estimate:* The key behavioral mechanism interaction.

### S2_E15 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Responsiveness to Downstream Demand, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E15_est1 | main | Table 5, col (2) DV: Order, row Downstream Demand × T2 | Interaction between downstream demand and AI augmented treatment |  |  |  |  |  |  | 4966 | 0.7978 ** | 0.7978 | interaction | coefficient | 0.2424 |  |  | ** |  |  | p. 24 ✓ “Downstream Demand × T2 \|  \| 0.7978 **” |  |

*Why S2_E15_est1 is the main estimate:* The key behavioral mechanism interaction.

### S2_E16 — In Beer Game Study 2, Std. Algorithm versus Control on Standard Algorithm Deviation, at Over time.

*No estimate mapped.*

### S2_E17 — In Beer Game Study 2, Std. Algorithm with AI versus Control on Standard Algorithm Deviation, at Over time.

*No estimate mapped.*

### S2_E18 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Standard Algorithm Deviation, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E18_est1 | main | Table 6, col (1) DV: Benchmark Dev., row T2: Std. Algorithm with AI | Treatment 2 vs Treatment 1 on benchmark deviation |  |  |  |  |  |  | 3216 | −3.886 *** | -3.886 | regression_coefficient | cases | 0.6113 |  |  | *** |  |  | p. 25 ✓ “T2: Std. Algorithm with AI \| −3.886 ***” | p. 26 ✓ “These results show that Treatment 2 participants deviate 3.886 fewer units from the displayed benchmark than Treatment 1 participants (p < 0.001)” |

*Why S2_E18_est1 is the main estimate:* Main text table evaluating treatment differences in benchmark deviation.

### S2_E19 — In Beer Game Study 2, Std. Algorithm with AI versus Std. Algorithm on Perceived Helpfulness, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S2_E19_est1 | robustness | Table D6, col (1) DV: Helpfulness, row T1: Std. Algorithm | Model comparing perceived helpfulness ratings of the standard algorithm between T1 and T2 |  |  |  |  |  |  | 132 | 0.1011 | 0.1011 | regression_coefficient | 1 to 5 scale | 0.161 |  |  |  |  |  | p. 39 ✓ “T1: Std. Algorithm \| 0.1011 \| 0.1011 \|” |  |
| S2_E19_est2 | robustness | Table D6, col (2) DV: Helpfulness, row T1: Std. Algorithm | Model comparing perceived helpfulness ratings of the standard algorithm between T1 and T2 with role fixed effects |  |  |  |  |  |  | 132 | 0.1011 | 0.1011 | regression_coefficient | 1 to 5 scale | 0.1608 |  |  |  |  |  | p. 39 ✓ “T1: Std. Algorithm \| 0.1011 \| 0.1011 \|” |  |

### Estimands without a number

- S1_E9: Figure 2 plots AVPO by condition but provides no printed numerical estimates for the treatment effects.
- S1_E10: Figure 2 plots AVPO by condition but provides no printed numerical estimates for the treatment effects.
- S2_E5: Figure 4 plots mean AVPO by condition but provides no printed numerical estimates for the treatment effects.
- S2_E6: Figure 4 plots mean AVPO by condition but provides no printed numerical estimates for the treatment effects.
- S2_E7: Figure 4 plots mean AVPO by condition but provides no printed numerical estimates for the treatment differences.
- S2_E16: Figure 5 plots week-specific estimates but provides no overall numerical estimates for T1 vs Control.
- S2_E17: Figure 5 plots week-specific estimates but provides no overall numerical estimates for T2 vs Control.

### Effect estimates in the exhibits that belong to no estimand

- Table B4, Row 'T1: Qualitative AI' (-144.5) and 'T2: Quantitative AI' (46.54): Treatment effects evaluated at zero AI engagement
- Table 4, Rows 'Deviation from T1 (StdAlgDeviation ict)' (0.1970, 0.2050): Association between deviation from the standard algorithm recommendation and cost
- Table 4, Row 'AI Amendment Weight (AIWeight ict)' (-5.199): Association between adherence to the AI recommendation and cost
- Table B3, All coefficients: Treatment effects on post-game learning quiz correctness in Study 1
- Table D7, All coefficients: Treatment effects on post-game quiz correctness in Study 2
- Table D6, Column (3): Comparison between the AI-adjusted recommendation rating and the standard algorithm rating within Treatment 2
- Table D5, All coefficients: Week-specific deviation from the standard algorithm recommendation relative to week 1

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "lab_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 202 (p. 17 ✓) |
| preregistered | "yes" (p. 8 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper does not state the date of the experiment and uses fictional future versions of GPT (GPT-5-mini, GPT-5.4-mini)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Beer Game with chat-based AI advisor" |
| task_label | "other" [proposed: inventory ordering] (p. 6 ✓) |
| soc_major_group | "13" (p. 6 ✓) |
| task_structure | "open_ended" (p. 18 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "undergraduates from a business school program" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "No AI advisor" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Qualitative AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "undergraduates from a business school program" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Qualitative AI advisor providing directional guidance without an exact order quantity" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-5-mini" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Quantitative AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "undergraduates from a business school program" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Quantitative AI advisor providing explicit numerical ordering guidance" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-5-mini" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Beer Game with embedded order recommendations" |
| task_label | "other" [proposed: inventory ordering] (p. 17 ✓) |
| soc_major_group | "13" (p. 17 ✓) |
| task_structure | "open_ended" (p. 18 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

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
| arm_description | "No recommendation" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Std. Algorithm" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 18 ✓) |
| sample_population | "undergraduate students from a business school program" (p. 17 ✓) |
| sample_population_type | "students" (p. 17 ✓) |
| sample_expertise | "intermediate" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "Standard algorithmic order suggestion (non-generative software rule)" (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 18 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Std. Algorithm with AI" |
| is_baseline | false |
| control_type | null (p. 18 ✓) |
| sample_population | "undergraduate students from a business school program" (p. 17 ✓) |
| sample_population_type | "students" (p. 17 ✓) |
| sample_expertise | "intermediate" (p. 17 ✓) |
| sample_representativeness | "non_representative_sample" (p. 17 ✓) |
| countries | ["online, unspecified"] (p. 17 ✓) |
| n_arm | null (p. 18 ✓) |
| arm_description | "Generative AI recommendation layered on top of the standard algorithmic recommendation" (p. 18 ✓) |
| arm_notes | null |
| ai_model | "OpenAI’s GPT-5.4-mini model" (p. 19 ✓) |
| ai_role | "ai_advice" (p. 20 ✓) |
| is_agentic | false (p. 18 ✓) |
| ai_measure | "experimental_access" (p. 18 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 66 result row(s) (19 reference-arm rows, 49 marked main). Quotes found: 203/203.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Weekly Cost | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (1) DV: Cost, row T1: Qualitative AI |
| T1 | T1 | C | Weekly Cost | Full sample |  | main | ✓ |  |  |  | −38.72 ** | 13.26 | ** | Table 1, col (1) DV: Cost, row T1: Qualitative AI |
| T1 | T1 | C | Weekly Cost | Full sample |  | supporting |  |  |  |  | −154.3 * | 61.58 | * | Table 1, col (2) DV: Cost, row T1: Qualitative AI |
| T1 | T2 | C | Weekly Cost | Full sample |  | main | ✓ |  |  |  | 48.42 * | 21.51 | * | Table 1, col (1) DV: Cost, row T2: Quantitative AI |
| T1 | T2 | C | Weekly Cost | Full sample |  | supporting |  |  |  |  | 13.52 | 24.59 |  | Table 1, col (2) DV: Cost, row T2: Quantitative AI |
| T1 | C |  | Weekly Cost | L1 Qualitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L1 Qualitative Neighbors (QualNeighbors (1)) |
| T1 | T1 | C | Weekly Cost | L1 Qualitative Neighbors |  | main | ✓ |  |  |  | 102.1 * | 47.35 | * | Table 1, col (2) DV: Cost, row L1 Qualitative Neighbors (QualNeighbors (1)) |
| T1 | C |  | Weekly Cost | L1 Quantitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L1 Quantitative Neighbors (QuantNeighbors (1)) |
| T1 | T2 | C | Weekly Cost | L1 Quantitative Neighbors |  | main | ✓ |  |  |  | 50.71 * | 24.79 | * | Table 1, col (2) DV: Cost, row L1 Quantitative Neighbors (QuantNeighbors (1)) |
| T1 | C |  | Weekly Cost | L2 Qualitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L2 Qualitative Neighbors (QualNeighbors (2)) |
| T1 | T1 | C | Weekly Cost | L2 Qualitative Neighbors |  | main | ✓ |  |  |  | −6.842 | 17.03 |  | Table 1, col (2) DV: Cost, row L2 Qualitative Neighbors (QualNeighbors (2)) |
| T1 | C |  | Weekly Cost | L2 Quantitative Neighbors |  | reference | ✓ |  |  |  |  |  |  | Table 1, col (2) DV: Cost, row L2 Quantitative Neighbors (QuantNeighbors (2)) |
| T1 | T2 | C | Weekly Cost | L2 Quantitative Neighbors |  | main | ✓ |  |  |  | −41.16 | 26.76 |  | Table 1, col (2) DV: Cost, row L2 Quantitative Neighbors (QuantNeighbors (2)) |
| T1 | C |  | Weekly Cost | by AI Engagement |  | reference | ✓ |  |  |  |  |  |  | Table B4, col (1) DV: Cost, row Qualitative AI × AI Engagement |
| T1 | T1 | C | Weekly Cost | by AI Engagement |  | main | ✓ |  |  |  | −0.0708 | 0.0795 |  | Table B4, col (1) DV: Cost, row Qualitative AI × AI Engagement |
| T1 | T2 | C | Weekly Cost | by AI Engagement |  | main | ✓ |  |  |  | −0.3330 . | 0.1818 | . | Table B4, col (1) DV: Cost, row Quantitative AI × AI Engagement |
| T1 | C |  | Order Volume | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) DV: Order, row T1: Qualitative AI |
| T1 | T1 | C | Order Volume | Full sample |  | main | ✓ |  |  |  | 68.71 ** | 26.65 | ** | Table 2, col (2) DV: Order, row T1: Qualitative AI |
| T1 | T2 | C | Order Volume | Full sample |  | main | ✓ |  |  |  | 76.40 ** | 24.59 | ** | Table 2, col (2) DV: Order, row T2: Quantitative AI |
| T1 | C |  | Responsiveness to Inventory/Backlog | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) DV: Order, row Inventory/Backlog × Qualitative |
| T1 | T1 | C | Responsiveness to Inventory/Backlog | Full sample |  | main | ✓ |  |  |  | 0.1107 | 0.1878 |  | Table 2, col (2) DV: Order, row Inventory/Backlog × Qualitative |
| T1 | T2 | C | Responsiveness to Inventory/Backlog | Full sample |  | main | ✓ |  |  |  | −0.3018 . | 0.1773 | . | Table 2, col (2) DV: Order, row Inventory/Backlog × Quantitative |
| T1 | C |  | Responsiveness to Outstanding Orders | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) DV: Order, row Outstanding Orders × Qualitative |
| T1 | T1 | C | Responsiveness to Outstanding Orders | Full sample |  | main | ✓ |  |  |  | −0.3530 *** | 0.0824 | *** | Table 2, col (2) DV: Order, row Outstanding Orders × Qualitative |
| T1 | T2 | C | Responsiveness to Outstanding Orders | Full sample |  | main | ✓ |  |  |  | −0.2239 * | 0.103 | * | Table 2, col (2) DV: Order, row Outstanding Orders × Quantitative |
| T1 | C |  | Responsiveness to Downstream Demand | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col (2) DV: Order, row Downstream Demand × Qualitative |
| T1 | T1 | C | Responsiveness to Downstream Demand | Full sample |  | main | ✓ |  |  |  | 0.9657 *** | 0.2638 | *** | Table 2, col (2) DV: Order, row Downstream Demand × Qualitative |
| T1 | T2 | C | Responsiveness to Downstream Demand | Full sample |  | main | ✓ |  |  |  | 0.3449 | 0.3359 |  | Table 2, col (2) DV: Order, row Downstream Demand × Quantitative |
| T1 | T1 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −62.22 * | 25.86 | * | Table B1, col (1), row T1: Qualitative AI |
| T1 | T1 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −71.02 * | 31.05 | * | Table B1, col (2), row T1: Qualitative AI |
| T1 | T1 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −81.76 * | 35.97 | * | Table B1, col (3), row T1: Qualitative AI |
| T1 | T1 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −91.51 * | 40.58 | * | Table B1, col (4), row T1: Qualitative AI |
| T1 | T1 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −98.14 * | 45.18 | * | Table B1, col (5), row T1: Qualitative AI |
| T1 | T1 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −99.79 * | 47.65 | * | Table B1, col (6), row T1: Qualitative AI |
| T1 | T2 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −9.224 | 21.25 |  | Table B1, col (1), row T2: Quantitative AI |
| T1 | T2 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −8.318 | 28.14 |  | Table B1, col (2), row T2: Quantitative AI |
| T1 | T2 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −6.187 | 34.17 |  | Table B1, col (3), row T2: Quantitative AI |
| T1 | T2 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −8.022 | 39.05 |  | Table B1, col (4), row T2: Quantitative AI |
| T1 | T2 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −9.868 | 43.62 |  | Table B1, col (5), row T2: Quantitative AI |
| T1 | T2 | C | Absolute Order Deviation from Benchmark | Full sample |  | robustness |  |  |  |  | −10.37 | 45.99 |  | Table B1, col (6), row T2: Quantitative AI |
| T1 | T1 |  | Perceived Helpfulness | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table B2, col (1) DV: Helpfulness, row Quantitative AI |
| T1 | T2 | T1 | Perceived Helpfulness | Full sample |  | main | ✓ |  |  |  | 0.6441 * | 0.2612 | * | Table B2, col (1) DV: Helpfulness, row Quantitative AI |
| T2 | C2 |  | Weekly Cost | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) DV: Cost, row T1: Std. Algorithm |
| T2 | C3 | C2 | Weekly Cost | Full sample |  | main | ✓ |  |  |  | −5.954 ** | 2.036 | ** | Table 3, col (1) DV: Cost, row T1: Std. Algorithm |
| T2 | T3 | C2 | Weekly Cost | Full sample |  | main | ✓ |  |  |  | −8.634 *** | 1.905 | *** | Table 3, col (1) DV: Cost, row T2: Std. Algorithm with AI |
| T2 | C3 |  | Weekly Cost | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col (1) DV: Cost, row T2 − T1 |
| T2 | T3 | C3 | Weekly Cost | Full sample |  | main | ✓ |  |  |  | −2.680 * |  | * | Table 3, col (1) DV: Cost, row T2 − T1 |
| T2 | C3 |  | Weekly Cost | Controlling for recommendation adherence |  | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) DV: Weekly Cost, row T2: Std. Algorithm + AI |
| T2 | T3 | C3 | Weekly Cost | Controlling for recommendation adherence |  | main | ✓ |  |  |  | −1.939 . | 1.148 | . | Table 4, col (1) DV: Weekly Cost, row T2: Std. Algorithm + AI |
| T2 | T3 | C3 | Weekly Cost | Controlling for recommendation adherence |  | supporting |  |  |  |  | −0.9129 | 1.263 |  | Table 4, col (2) DV: Weekly Cost, row T2: Std. Algorithm + AI |
| T2 | C2 |  | Order Volume | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) DV: Order, row T1: Std. Algorithm |
| T2 | C3 | C2 | Order Volume | Full sample |  | main | ✓ |  |  |  | −2.637 | 3.916 |  | Table 5, col (2) DV: Order, row T1: Std. Algorithm |
| T2 | T3 | C2 | Order Volume | Full sample |  | main | ✓ |  |  |  | 0.0189 | 2.495 |  | Table 5, col (2) DV: Order, row T2: Std. Algorithm with AI |
| T2 | C2 |  | Responsiveness to Inventory/Backlog | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) DV: Order, row Inventory/Backlog × T1 |
| T2 | C3 | C2 | Responsiveness to Inventory/Backlog | Full sample |  | main | ✓ |  |  |  | −0.0598 | 0.0403 |  | Table 5, col (2) DV: Order, row Inventory/Backlog × T1 |
| T2 | T3 | C2 | Responsiveness to Inventory/Backlog | Full sample |  | main | ✓ |  |  |  | −0.0687 . | 0.037 | . | Table 5, col (2) DV: Order, row Inventory/Backlog × T2 |
| T2 | C2 |  | Responsiveness to Outstanding Orders | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) DV: Order, row Outstanding Orders × T1 |
| T2 | C3 | C2 | Responsiveness to Outstanding Orders | Full sample |  | main | ✓ |  |  |  | −0.1424 * | 0.0571 | * | Table 5, col (2) DV: Order, row Outstanding Orders × T1 |
| T2 | T3 | C2 | Responsiveness to Outstanding Orders | Full sample |  | main | ✓ |  |  |  | −0.2156 *** | 0.0452 | *** | Table 5, col (2) DV: Order, row Outstanding Orders × T2 |
| T2 | C2 |  | Responsiveness to Downstream Demand | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) DV: Order, row Downstream Demand × T1 |
| T2 | C3 | C2 | Responsiveness to Downstream Demand | Full sample |  | main | ✓ |  |  |  | 0.8019 * | 0.3447 | * | Table 5, col (2) DV: Order, row Downstream Demand × T1 |
| T2 | T3 | C2 | Responsiveness to Downstream Demand | Full sample |  | main | ✓ |  |  |  | 0.7978 ** | 0.2424 | ** | Table 5, col (2) DV: Order, row Downstream Demand × T2 |
| T2 | C3 |  | Standard Algorithm Deviation | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) DV: Benchmark Dev., row T2: Std. Algorithm with AI |
| T2 | T3 | C3 | Standard Algorithm Deviation | Full sample |  | main | ✓ |  |  |  | −3.886 *** | 0.6113 | *** | Table 6, col (1) DV: Benchmark Dev., row T2: Std. Algorithm with AI |
| T2 | T3 | C3 | Perceived Helpfulness | Full sample |  | robustness |  |  |  |  | 0.1011 | 0.161 |  | Table D6, col (1) DV: Helpfulness, row T1: Std. Algorithm |
| T2 | T3 | C3 | Perceived Helpfulness | Full sample |  | robustness |  |  |  |  | 0.1011 | 0.1608 |  | Table D6, col (2) DV: Helpfulness, row T1: Std. Algorithm |

### Checks: 0 failing, 121 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 13.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 61.58 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 21.51 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 24.59 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 47.35 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 24.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 17.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 26.76 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0795 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.1818 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 26.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 24.59 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.1878 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.1773 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0824 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.103 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.2638 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.3359 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 25.86 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 31.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 35.97 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 40.58 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 45.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 47.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 21.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 28.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 34.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 39.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 43.62 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 2858 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 45.99 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 6 of 6; outcomes 16 of 16
- estimands: 40 in both runs, 0 only here, 0 only in r2
- estimates: 47 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 8/8, arms 47/48
- design cells over 0 runs and the primary: 61 agree, 9 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.sample_size`: 202 by 2 of 3 readings; also 204 (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[0].soc_major_group`: '13' by 2 of 3 readings; also 11 (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also ai_advice (1)
- `tasks[0].arms[2].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also ai_advice (1)
- `tasks[1].soc_major_group`: '13' by 2 of 3 readings; also 11 (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
