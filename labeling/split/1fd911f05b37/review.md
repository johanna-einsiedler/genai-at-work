# Split extraction, a trial — When Generative AI Devalues Quantity Signals: Strategic Reallocation on Online Programming Platforms (1fd911f05b37)

Four passes run 2026-12-03 06:41 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 60,358 input and 51,779 output tokens, about $0.74. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | HackerRank algorithm submissions | Users solve algorithmic challenges and build public portfolios on HackerRank over a 27-week period centered around ChatGPT's public release. Estimates include placebo tests prior to AI access, which are excluded here. | HackerRank users | p. 2 ✓ “These platforms allow developers to solve algorithmic challenges and build public portfolios that record granular behavioral traces, including submission counts, problem-solving success, and task difficulty.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Geo-blocked users | No access to ChatGPT | Users from geo-blocked regions (e.g., China and Russia) | 12400 | p. 5 ✓ “to select 20,000 treated users to match with all 12,400 control users.” | p. 5 ✓ “The control group comprises users from geo-blocked regions (e.g., China and Russia) based on OpenAI's access list” |
| T1 | T1 |  |  | GAI-accessible users | Access to ChatGPT | Users from GAI-accessible regions | 20000 | p. 5 ✓ “to select 20,000 treated users to match with all 12,400 control users.” | p. 5 ✓ “while the treated group consists of users from GAI-accessible regions.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Weekly Submissions | Count | up | performance | output_count | productivity_time | worker | the total number of accepted submissions for user i in week t | p. 5 ✓ “Weekly Submissions, the total number of accepted submissions for user i in week t” |
| O2 | Weekly Avg. Difficulty | Standardized score [0, 1] | up | performance | other | other | output | the average difficulty of challenges submitted (standardized to [0, 1]) | p. 5 ✓ “Weekly Avg. Difficulty, the average difficulty of challenges submitted (standardized to [0, 1])” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 1 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions. | p. 6 ✓ “while overall practice intensity remains statistically unchanged (ATT Estimate = -0.00587, p = 0.647).” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 1 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty. | p. 6 ✓ “Following the GAI shock, we observe a significant increase in average task difficulty (ATT Estimate = 0.00046, p < 0.001)” |
| E3 | T1 | T1 vs C | O1 | Low-skill |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Low-skill. | p. 6 ✓ “The aggregate patterns mask significant structural shifts across user groups (Table 2).” |
| E4 | T1 | T1 vs C | O1 | High-skill |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for High-skill. | p. 6 ✓ “Conversely, high-skill users exhibited a significant reduction in practice intensity (ATT Estimate = -0.22447, p = 0.020)” |
| E5 | T1 | T1 vs C | O2 | Low-skill |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Low-skill. | p. 6 ✓ “the escalation in difficulty is primarily driven by low-skill users (ATT Estimate = 0.00081, p < 0.001).” |
| E6 | T1 | T1 vs C | O2 | High-skill |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for High-skill. | p. 7 ✓ “High-skill Weekly Avg. Difficulty -0.00074 0.610” |
| E7 | T1 | T1 vs C | O1 | Newcomers |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Newcomers. | p. 6 ✓ “while newcomers showed no significant change.” |
| E8 | T1 | T1 vs C | O1 | Incumbents |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Incumbents. | p. 6 ✓ “Regarding Platform Tenure, incumbents (established users) significantly reduced their submission volume (ATT Estimate = -0.08038, p < 0.001)” |
| E9 | T1 | T1 vs C | O2 | Newcomers |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Newcomers. | p. 7 ✓ “Newcomers Weekly Avg. Difficulty 0.00017 0.406” |
| E10 | T1 | T1 vs C | O2 | Incumbents |  | ai_vs_no_ai |  | Table 2 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Incumbents. | p. 7 ✓ “Incumbents Weekly Avg. Difficulty 0.00028 0.533” |
| E11 | T1 | T1 vs C | O1 | With alternative signaling |  | ai_vs_no_ai |  | Table 3 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for With alternative signaling. | p. 7 ✓ “The signal-insulated group (those with alternative signaling capital) showed no statistically significant change in behavior.” |
| E12 | T1 | T1 vs C | O1 | Without alternative signaling |  | ai_vs_no_ai |  | Table 3 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Without alternative signaling. | p. 7 ✓ “In contrast, the signal-vulnerable group exhibited a marginal contraction in submissions alongside a significant increase in difficulty.” |
| E13 | T1 | T1 vs C | O2 | With alternative signaling |  | ai_vs_no_ai |  | Table 3 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for With alternative signaling. | p. 7 ✓ “With alternative signaling Weekly Avg. Difficulty 0.00153 0.185” |
| E14 | T1 | T1 vs C | O2 | Without alternative signaling |  | ai_vs_no_ai |  | Table 3 | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Without alternative signaling. | p. 7 ✓ “Without alternative signaling Weekly Avg. Difficulty 0.00032* 0.090” |

## b. The exhibits as printed

### Table 1 (p. 6) — Table 1. Aggregate SDID Estimates

Cells found on the page: 4/4 (table_cells).

| Outcome Variable | ATT Estimate | p-value |
|---|---|---|
| Weekly Submissions | -0.00587 | 0.647 |
| Weekly Avg. Difficulty | 0.00046*** | < 0.001 |

*Notes:* Notes: Standard errors were obtained via Bootstrap (50 repetitions). *** p < 0.01, ** p < 0.05, * p < 0.10.

### Table 2 (p. 6) — Table 2. SDID Heterogeneity Analysis

Cells found on the page: 16/16 (table_cells).

| Dimension | Group | Outcome | ATT Estimate | p-value |
|---|---|---|---|---|
| Skill Tier | Low-skill | Weekly Submissions | 0.01063 | 0.420 |
|  | High-skill | Weekly Submissions | -0.22447** | 0.020 |
|  | Low-skill | Weekly Avg. Difficulty | 0.00081*** | < 0.001 |
|  | High-skill | Weekly Avg. Difficulty | -0.00074 | 0.610 |
| User Platform Tenure | Newcomers | Weekly Submissions | 0.00901 | 0.488 |
|  | Incumbents | Weekly Submissions | -0.08038*** | < 0.001 |
|  | Newcomers | Weekly Avg. Difficulty | 0.00017 | 0.406 |
|  | Incumbents | Weekly Avg. Difficulty | 0.00028 | 0.533 |

*Notes:* Notes: Standard errors were obtained via Bootstrap (50 repetitions). *** p < 0.01, ** p < 0.05, * p < 0.10.

### Table 3 (p. 7) — Table 3. Alternative Explanation Test: The Impact of Profile Completeness

Cells found on the page: 8/8 (table_cells).

| Group | Outcome | ATT Estimate | p-value |
|---|---|---|---|
| With alternative signaling | Weekly Submissions | 0.10026 | 0.144 |
|  | Weekly Avg. Difficulty | 0.00153 | 0.185 |
| Without alternative signaling | Weekly Submissions | -0.02438* | 0.080 |
|  | Weekly Avg. Difficulty | 0.00032* | 0.090 |

*Notes:* Notes: Standard errors were obtained via Bootstrap (50 repetitions). *** p < 0.01, ** p < 0.05, * p < 0.10.

### Figure 1 (p. 8) — Figure 1. Pre-treatment Fit and Parallel Trends

Panel A (left) displays the Weekly Submissions fit; Panel B (right) displays the Weekly Avg. Difficulty fit. The gray ribbon represents the residual difference between groups in the pre-treatment period.

### Numbers stated in the text

- p. 5 ✓ “We obtained a comprehensive dataset of 806,109 users via web scraping from HackerRank.” — Initial user dataset size
- p. 5 ✓ “To robustly identify the causal impact of the GAI shock, we constructed a strictly balanced week-level panel spanning 27 weeks (August 29, 2022, to March 5, 2023), centered around ChatGPT's public relea se (November 30, 2022) as Week 0.” — Duration and dates of the panel data
- p. 5 ✓ “During data cleaning, we applied strict quality controls: standardizing timestamps to UTC, excluding users without pre -treatment activity to mitigate reverse survivor bias, and truncating the top 5% of weekly submissions to remove potential bot activity.” — Percentage cutoff for removing outliers
- p. 5 ✓ “To mitigate attrition bias and accurately capture both intensive (output volume) and extensive (participation) margins of signaling behavior, we retained all selected users across the entire 27 -week window, applying zero -filling for weeks without successfu l activity.” — Number of weeks in the window
- p. 5 ✓ “Consequently, we employed stratified random sampling —ensuring baseline skill and geographical representativeness—to select 20,000 treated users to match with all 12,400 control users.” — Sample size for treated and control groups
- p. 5 ✓ “The final balanced panel contains 32,400 users and 874,800 observations (32,400 * 27).” — Total users and observations in final panel
- p. 5 ✓ “For heterogeneity analysis, we define Skill Tier as a dummy for the top 25% of users based on pre -shock cumulative difficulty, and User Platform Tenure to distinguish Incumbents (registered before Jan 1, 2022) from Newcomers.” — Threshold for defining top skill tier
- p. 5 ✓ “Users with < = 3 fields are classified as "signal-vulnerable" (lacking external endorsements), while those with > 3 fields are considered "signal - insulated."” — Number of fields defining signal-vulnerable vs insulated
- p. 6 ✓ “To ensure transparency and rule out outlier -driven results, we extracted the SDID weights: the donor pool distribution is highly dispersed, with no single control unit accounting for more than 0.02% of the weight, confirming a robust  synthetic counterfactual.” — Maximum weight of any individual control unit
- p. 6 ✓ “Finally, in -time placebo tests assigning artificial treatment dates (weeks -4, -8, and -11) yielded statistically insignificant estimates, ruling out anticipation effects.” — Weeks used for in-time placebo tests
- p. 6 ✓ “To rule out the possibility that incumbents are predominantly high -skill users, we conducted a cross-tabulation and independence test on the raw  sample (N = 806,109).” — Sample size used for independence test
- p. 6 ✓ “The analysis yielded a Cramér’s V of 0.038, indicating an extremely weak association.” — Cramér's V score assessing association
- p. 6 ✓ “Following the GAI shock, we observe a significant increase in average task difficulty (ATT Estimate = 0.00046, p < 0.001), while overall practice intensity remains statistically unchanged (ATT Estimate = -0.00587, p = 0.647).” — ATT estimates and p-values for difficulty and practice intensity
- p. 6 ✓ “Regarding Skill Tier, the escalation in difficulty is primarily driven by low -skill users (ATT Estimate = 0.00081, p < 0.001).” — ATT estimate for low-skill users' difficulty increase
- p. 6 ✓ “Conversely, high-skill users exhibited a significant reduction in practice intensity (ATT Estimate = -0.22447, p = 0.020), consistent with the "strategic withdrawal" prediction (H2 & H3).” — ATT estimate for high-skill users' practice intensity reduction
- p. 6 ✓ “Regarding Platform Tenure, incumbents (established users) significantly reduced their submission volume (ATT Estimate = -0.08038, p < 0.001), while newcomers showed no significant change.” — ATT estimate for incumbents' submission volume reduction
- p. 7 ✓ “To ensure transparency, we extracted the underlying weights: the donor pool distribution is highly dispersed, with no single control unit accounting for more than 0.02% of the weight.” — Maximum individual control unit weight
- p. 7 ✓ “In both dimensions, the trajectories are nearly identical prior to the shock (Submissions: p = 0.15; Difficulty: p = 0.22).” — P-values supporting parallel pre-trends
- p. 9 ✓ “SDID estimation on massive panels is intensive; our 50 bootstrap repetitions provide preliminary significance.” — Number of bootstrap repetitions performed

## c. The estimates mapped to the estimands

### E1 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 1, col ATT Estimate, row Weekly Submissions | Synthetic Difference-in-Differences (SDID) comparing GAI-accessible users to geo-blocked users |  |  |  |  |  |  |  | -0.00587 | -0.00587 | difference_in_differences | outcome_units |  |  | 0.647 | 0.647 |  |  | p. 6 ✓ “Weekly Submissions \| -0.00587 \| 0.647” | p. 6 ✓ “Following the GAI shock, we observe a significant increase in average task difficulty (ATT Estimate = 0.00046, p < 0.001), while overall practice intensity remains statistically unchanged (ATT Estimate = -0.00587, p = 0.647).” |

*Why est_E1_1 is the main estimate:* This is the primary SDID estimate for this estimand reported in the main results table.

### E2 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 1, col ATT Estimate, row Weekly Avg. Difficulty | Synthetic Difference-in-Differences (SDID) comparing GAI-accessible users to geo-blocked users |  |  |  |  |  |  |  | 0.00046*** | 0.00046 | difference_in_differences | outcome_units |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “Weekly Avg. Difficulty \| 0.00046*** \| < 0.001” | p. 6 ✓ “Following the GAI shock, we observe a significant increase in average task difficulty (ATT Estimate = 0.00046, p < 0.001), while overall practice intensity remains statistically unchanged (ATT Estimate = -0.00587, p = 0.647).” |

*Why est_E2_1 is the main estimate:* This is the primary SDID estimate for this estimand reported in the main results table.

### E3 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Low-skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 2, col ATT Estimate, row Low-skill | Synthetic Difference-in-Differences (SDID) for the Low-skill subgroup |  |  |  |  |  |  |  | 0.01063 | 0.01063 | difference_in_differences | outcome_units |  |  | 0.42 | 0.420 |  |  | p. 6 ✓ “Low-skill \| Weekly Submissions \| 0.01063 \| 0.420” |  |

*Why est_E3_1 is the main estimate:* This is the sole estimate for the low-skill subgroup on weekly submissions.

### E4 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for High-skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 2, col ATT Estimate, row High-skill | Synthetic Difference-in-Differences (SDID) for the High-skill subgroup |  |  |  |  |  |  |  | -0.22447** | -0.22447 | difference_in_differences | outcome_units |  |  | 0.02 | 0.020 |  |  | p. 6 ✓ “High-skill \| Weekly Submissions \| -0.22447** \| 0.020” | p. 6 ✓ “Conversely, high-skill users exhibited a significant reduction in practice intensity (ATT Estimate = -0.22447, p = 0.020), consistent with the "strategic withdrawal" prediction (H2 & H3).” |

*Why est_E4_1 is the main estimate:* This is the sole estimate for the high-skill subgroup on weekly submissions.

### E5 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Low-skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 2, col ATT Estimate, row Low-skill | Synthetic Difference-in-Differences (SDID) for the Low-skill subgroup |  |  |  |  |  |  |  | 0.00081*** | 0.00081 | difference_in_differences | outcome_units |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “Low-skill \| Weekly Avg. Difficulty \| 0.00081*** \| < 0.001” | p. 6 ✓ “Regarding Skill Tier, the escalation in difficulty is primarily driven by low -skill users (ATT Estimate = 0.00081, p < 0.001).” |

*Why est_E5_1 is the main estimate:* This is the sole estimate for the low-skill subgroup on weekly avg. difficulty.

### E6 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for High-skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 2, col ATT Estimate, row High-skill | Synthetic Difference-in-Differences (SDID) for the High-skill subgroup |  |  |  |  |  |  |  | -0.00074 | -0.00074 | difference_in_differences | outcome_units |  |  | 0.61 | 0.610 |  |  | p. 6 ✓ “High-skill \| Weekly Avg. Difficulty \| -0.00074 \| 0.610” |  |

*Why est_E6_1 is the main estimate:* This is the sole estimate for the high-skill subgroup on weekly avg. difficulty.

### E7 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Newcomers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 2, col ATT Estimate, row Newcomers | Synthetic Difference-in-Differences (SDID) for the Newcomers subgroup |  |  |  |  |  |  |  | 0.00901 | 0.00901 | difference_in_differences | outcome_units |  |  | 0.488 | 0.488 |  |  | p. 6 ✓ “Newcomers \| Weekly Submissions \| 0.00901 \| 0.488” |  |

*Why est_E7_1 is the main estimate:* This is the sole estimate for the newcomers subgroup on weekly submissions.

### E8 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Incumbents.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 2, col ATT Estimate, row Incumbents | Synthetic Difference-in-Differences (SDID) for the Incumbents subgroup |  |  |  |  |  |  |  | -0.08038*** | -0.08038 | difference_in_differences | outcome_units |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “Incumbents \| Weekly Submissions \| -0.08038*** \| < 0.001” | p. 6 ✓ “Regarding Platform Tenure, incumbents (established users) significantly reduced their submission volume (ATT Estimate = -0.08038, p < 0.001), while newcomers showed no significant change.” |

*Why est_E8_1 is the main estimate:* This is the sole estimate for the incumbents subgroup on weekly submissions.

### E9 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Newcomers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 2, col ATT Estimate, row Newcomers | Synthetic Difference-in-Differences (SDID) for the Newcomers subgroup |  |  |  |  |  |  |  | 0.00017 | 0.00017 | difference_in_differences | outcome_units |  |  | 0.406 | 0.406 |  |  | p. 6 ✓ “Newcomers \| Weekly Avg. Difficulty \| 0.00017 \| 0.406” |  |

*Why est_E9_1 is the main estimate:* This is the sole estimate for the newcomers subgroup on weekly avg. difficulty.

### E10 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Incumbents.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 2, col ATT Estimate, row Incumbents | Synthetic Difference-in-Differences (SDID) for the Incumbents subgroup |  |  |  |  |  |  |  | 0.00028 | 0.00028 | difference_in_differences | outcome_units |  |  | 0.533 | 0.533 |  |  | p. 6 ✓ “Incumbents \| Weekly Avg. Difficulty \| 0.00028 \| 0.533” |  |

*Why est_E10_1 is the main estimate:* This is the sole estimate for the incumbents subgroup on weekly avg. difficulty.

### E11 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for With alternative signaling.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 3, col ATT Estimate, row With alternative signaling | Synthetic Difference-in-Differences (SDID) for the With alternative signaling subgroup |  |  |  |  |  |  |  | 0.10026 | 0.10026 | difference_in_differences | outcome_units |  |  | 0.144 | 0.144 |  |  | p. 7 ✓ “With alternative signaling \| Weekly Submissions \| 0.10026 \| 0.144” |  |

*Why est_E11_1 is the main estimate:* This is the sole estimate for the with alternative signaling subgroup on weekly submissions.

### E12 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Without alternative signaling.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 3, col ATT Estimate, row Without alternative signaling | Synthetic Difference-in-Differences (SDID) for the Without alternative signaling subgroup |  |  |  |  |  |  |  | -0.02438* | -0.02438 | difference_in_differences | outcome_units |  |  | 0.08 | 0.080 |  |  | p. 7 ✓ “Without alternative signaling \| Weekly Submissions \| -0.02438* \| 0.080” |  |

*Why est_E12_1 is the main estimate:* This is the sole estimate for the without alternative signaling subgroup on weekly submissions.

### E13 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for With alternative signaling.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 3, col ATT Estimate, row With alternative signaling | Synthetic Difference-in-Differences (SDID) for the With alternative signaling subgroup |  |  |  |  |  |  |  | 0.00153 | 0.00153 | difference_in_differences | outcome_units |  |  | 0.185 | 0.185 |  |  | p. 7 ✓ “With alternative signaling \| Weekly Avg. Difficulty \| 0.00153 \| 0.185” |  |

*Why est_E13_1 is the main estimate:* This is the sole estimate for the with alternative signaling subgroup on weekly avg. difficulty.

### E14 — In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Without alternative signaling.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 3, col ATT Estimate, row Without alternative signaling | Synthetic Difference-in-Differences (SDID) for the Without alternative signaling subgroup |  |  |  |  |  |  |  | 0.00032* | 0.00032 | difference_in_differences | outcome_units |  |  | 0.09 | 0.090 |  |  | p. 7 ✓ “Without alternative signaling \| Weekly Avg. Difficulty \| 0.00032* \| 0.090” |  |

*Why est_E14_1 is the main estimate:* This is the sole estimate for the without alternative signaling subgroup on weekly avg. difficulty.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 5 ✓) |
| experimental_design | "within_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["online_platform_data"] (p. 5 ✓) |
| period_start_year | 2022 (p. 5 ✓) |
| period_start_month | 8 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 3 |
| sample_size | 32400 (p. 5 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: signaling] (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "HackerRank algorithm submissions" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Users solving algorithm challenges on HackerRank." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Geo-blocked users" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "users from geo-blocked regions (e.g., China and Russia)" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 2 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China", "Russia"] (p. 5 ✓) |
| n_arm | 12400 (p. 5 ✓) |
| arm_description | "No access to ChatGPT" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GAI-accessible users" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "users from GAI-accessible regions" (p. 5 ✓) |
| sample_population_type | "general_population" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 20000 (p. 5 ✓) |
| arm_description | "Access to ChatGPT" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 28 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 83/83.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Weekly Submissions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col ATT Estimate, row Weekly Submissions |
| T1 | T1 | C | Weekly Submissions | full sample |  | main | ✓ |  |  |  | -0.00587 |  | 0.647 | Table 1, col ATT Estimate, row Weekly Submissions |
| T1 | C |  | Weekly Avg. Difficulty | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col ATT Estimate, row Weekly Avg. Difficulty |
| T1 | T1 | C | Weekly Avg. Difficulty | full sample |  | main | ✓ |  |  |  | 0.00046*** |  | < 0.001 | Table 1, col ATT Estimate, row Weekly Avg. Difficulty |
| T1 | C |  | Weekly Submissions | Low-skill |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row Low-skill |
| T1 | T1 | C | Weekly Submissions | Low-skill |  | main | ✓ |  |  |  | 0.01063 |  | 0.42 | Table 2, col ATT Estimate, row Low-skill |
| T1 | C |  | Weekly Submissions | High-skill |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row High-skill |
| T1 | T1 | C | Weekly Submissions | High-skill |  | main | ✓ |  |  |  | -0.22447** |  | 0.02 | Table 2, col ATT Estimate, row High-skill |
| T1 | C |  | Weekly Avg. Difficulty | Low-skill |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row Low-skill |
| T1 | T1 | C | Weekly Avg. Difficulty | Low-skill |  | main | ✓ |  |  |  | 0.00081*** |  | < 0.001 | Table 2, col ATT Estimate, row Low-skill |
| T1 | C |  | Weekly Avg. Difficulty | High-skill |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row High-skill |
| T1 | T1 | C | Weekly Avg. Difficulty | High-skill |  | main | ✓ |  |  |  | -0.00074 |  | 0.61 | Table 2, col ATT Estimate, row High-skill |
| T1 | C |  | Weekly Submissions | Newcomers |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row Newcomers |
| T1 | T1 | C | Weekly Submissions | Newcomers |  | main | ✓ |  |  |  | 0.00901 |  | 0.488 | Table 2, col ATT Estimate, row Newcomers |
| T1 | C |  | Weekly Submissions | Incumbents |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row Incumbents |
| T1 | T1 | C | Weekly Submissions | Incumbents |  | main | ✓ |  |  |  | -0.08038*** |  | < 0.001 | Table 2, col ATT Estimate, row Incumbents |
| T1 | C |  | Weekly Avg. Difficulty | Newcomers |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row Newcomers |
| T1 | T1 | C | Weekly Avg. Difficulty | Newcomers |  | main | ✓ |  |  |  | 0.00017 |  | 0.406 | Table 2, col ATT Estimate, row Newcomers |
| T1 | C |  | Weekly Avg. Difficulty | Incumbents |  | reference | ✓ |  |  |  |  |  |  | Table 2, col ATT Estimate, row Incumbents |
| T1 | T1 | C | Weekly Avg. Difficulty | Incumbents |  | main | ✓ |  |  |  | 0.00028 |  | 0.533 | Table 2, col ATT Estimate, row Incumbents |
| T1 | C |  | Weekly Submissions | With alternative signaling |  | reference | ✓ |  |  |  |  |  |  | Table 3, col ATT Estimate, row With alternative signaling |
| T1 | T1 | C | Weekly Submissions | With alternative signaling |  | main | ✓ |  |  |  | 0.10026 |  | 0.144 | Table 3, col ATT Estimate, row With alternative signaling |
| T1 | C |  | Weekly Submissions | Without alternative signaling |  | reference | ✓ |  |  |  |  |  |  | Table 3, col ATT Estimate, row Without alternative signaling |
| T1 | T1 | C | Weekly Submissions | Without alternative signaling |  | main | ✓ |  |  |  | -0.02438* |  | 0.08 | Table 3, col ATT Estimate, row Without alternative signaling |
| T1 | C |  | Weekly Avg. Difficulty | With alternative signaling |  | reference | ✓ |  |  |  |  |  |  | Table 3, col ATT Estimate, row With alternative signaling |
| T1 | T1 | C | Weekly Avg. Difficulty | With alternative signaling |  | main | ✓ |  |  |  | 0.00153 |  | 0.185 | Table 3, col ATT Estimate, row With alternative signaling |
| T1 | C |  | Weekly Avg. Difficulty | Without alternative signaling |  | reference | ✓ |  |  |  |  |  |  | Table 3, col ATT Estimate, row Without alternative signaling |
| T1 | T1 | C | Weekly Avg. Difficulty | Without alternative signaling |  | main | ✓ |  |  |  | 0.00032* |  | 0.09 | Table 3, col ATT Estimate, row Without alternative signaling |

### Checks: 0 failing, 36 warnings

- **warn** `estimates[est_E3_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'Low-skill', 'page': 6}
- **warn** `estimates[est_E4_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'High-skill', 'page': 6}
- **warn** `estimates[est_E5_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'Low-skill', 'page': 6}
- **warn** `estimates[est_E6_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'High-skill', 'page': 6}
- **warn** `estimates[est_E7_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'Newcomers', 'page': 6}
- **warn** `estimates[est_E8_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'Incumbents', 'page': 6}
- **warn** `estimates[est_E9_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'Newcomers', 'page': 6}
- **warn** `estimates[est_E10_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'ATT Estimate', 'row': 'Incumbents', 'page': 6}
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Outcome” of Table 3 is never cited although the panel is in use
- **warn** `estimates[est_E1_1]` sign_vs_text: effect -0.00587 but the sentence says it went up: “Following the GAI shock, we observe a significant increase in average task difficulty (ATT Estimate ”
- **info** `estimates[est_E1_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E2_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E3_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E3_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E4_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E4_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E5_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E5_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E6_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E6_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E7_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E7_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E8_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E8_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E9_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E9_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E10_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E10_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E11_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E11_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E12_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E12_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E13_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E13_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E14_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E14_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 2 of 2
- estimands: 14 in both runs, 0 only here, 0 only in r2
- estimates: 14 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 27 agree, 7 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
