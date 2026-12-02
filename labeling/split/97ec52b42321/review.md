# Split extraction, a trial — Generative AI as a Global Productivity Equalizer: Evidence from Cross-Country Experiments (97ec52b42321)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 58,504 input and 82,285 output tokens, about $1.10. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1 tasks | Participants completed a client communication task, a creative development task, and a data analysis task, scored individually and as a composite. | English-speaking adults from the US and South Africa | p. 7 ✓ “In Experiment 1, participants completed three sequential tasks representing core components of professional knowledge work” |
| T2 | Experiment 2 tasks | Participants completed a regulatory interpretation task and a cultural communication task to assess cross-border comprehension. | English-speaking adults from the US and South Africa | p. 8 ✓ “Participants analyzed an excerpt from Belgian financial regulations and answered specific questions about compliance requirements.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Control | Standard office productivity tools without AI | Participants assigned to the control group |  |  | p. 8 ✓ “Control group participants completed tasks without technological assistance but had access to standard office productivity tools” |
| T1 | T1, T2 |  |  | GenAI | Access to a generative AI language model via public web interfaces | Participants assigned to the treatment group |  |  | p. 8 ✓ “Treatment group participants received access to an LLM of their choice (GPT-4, Claude, Gemini, or DeepSeek) via public web interfaces.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Composite score | 0-100 scale | up | performance | rating | productivity_quality | output | Human evaluators and a calibrated NLP model scored responses using standardized rubrics | p. 8 ✓ “They used standardized rubrics assessing content accuracy, structural coherence, and task fulfillment on a 0–100 scale.” |
| O2 | Email task score | 0-100 scale | up | performance | rating | productivity_quality | output | Evaluated using standardized rubrics for quality | p. 7 ✓ “Client Communication Task: Participants composed a response to a client inquiry about product specifications, requiring clear explanation of technical details.” |
| O3 | Creative task score | 0-100 scale | up | performance | rating | productivity_quality | output | Evaluated using standardized rubrics for quality | p. 7 ✓ “Creative Development Task: Participants generated a marketing concept for a new product launch, emphasizing originality and market relevance.” |
| O4 | Data analysis score | 0-100 scale | up | performance | rating | productivity_quality | output | Evaluated using standardized rubrics for quality | p. 7 ✓ “Data Analysis Task: Participants interpreted sales performance data and provided recommendations, testing quantitative reasoning.” |
| O5 | Task completion time | minutes | down | performance | duration | productivity_time | worker | Time taken to complete the task | p. 11 ✓ “Beyond quality improvements, GenAI substantially reduced task completion time, from 13.1 minutes in the control condition to 7.8 minutes” |
| O6 | Confidence rating | 1-7 scale | up | subjective |  | secondary_outcome | worker | Self-reported assessment by the worker | p. 11 ✓ “Self-reported confidence ratings (4.9 vs. 4.7 on a 7-point scale, p = 0.30)” |
| O7 | Perceived difficulty | 1-7 scale | down | subjective |  | secondary_outcome | worker | Self-reported assessment by the worker | p. 11 ✓ “perceived difficulty (4.4 vs. 4.5, p = 0.45) remained statistically unchanged between treatment and control conditions.” |
| O8 | Quality per Dollar Index (QDI) | index | up | performance | other | other | output | Quality improvements normalized by wage costs | p. 3 ✓ “When analyzing quality improvements normalized by wage costs, GenAI-assisted South African labor achieves a quality-per-dollar index 50% higher” |
| O9 | Administrative task – Correct | % | up | performance | pass_rate | productivity_quality | output | Share of fully correct answers | p. 13 ✓ “In the regulatory comprehension task, 44.0% of GenAI-assisted participants provided fully correct answers, compared to 23.0% of control participants” |
| O10 | Administrative task – Partially | % | up | performance | pass_rate | productivity_quality | output | Share of partially correct answers | p. 6 ✓ “The second experiment (n = 393) tested AI’s effect on cultural and administrative comprehension.” |
| O11 | Administrative task – Incorrect | % | down | performance | error_count | productivity_quality | output | Share of incorrect answers | p. 13 ✓ “The proportion of entirely incorrect responses fell from 36.0% to 17.0% (p < 0.001).” |
| O12 | Cultural task – High comprehension | % | up | performance | pass_rate | productivity_quality | output | Share of responses showing high comprehension | p. 13 ✓ “In the cultural interpretation task, high comprehension increased from 2.8% to 11.5%” |
| O13 | Cultural task – Moderate | % | up | performance | pass_rate | productivity_quality | output | Share of responses showing moderate comprehension | p. 6 ✓ “Both experiments employed a 2 × 2 factorial design crossing country of origin (US vs. South Africa) with AI access” |
| O14 | Cultural task – Low comprehension | % | down | performance | error_count | productivity_quality | output | Share of responses showing low comprehension | p. 8 ✓ “Tasks were designed to capture realistic professional demands while remaining accessible to participants without specialized domain knowledge.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 1 tasks, GenAI versus Control on Composite score, for full sample | p. 10 ✓ “The composite score increased by 14.6 points (95% CI: [11.9, 17.4]; p < 0.001) from a control mean of 66.9 to a treatment mean of 81.5 on our 0–100 scale.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 1 tasks, GenAI versus Control on Email task score, for full sample | p. 10 ✗ “The largest gains appeared in the creative development task... followed by client communication (+14.5 points, 95% CI: [11.3, 17.7]; p < 0.001)” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 1 tasks, GenAI versus Control on Creative task score, for full sample | p. 10 ✓ “The largest gains appeared in the creative development task (+20.6 points, 95% CI: [17.2, 24.0]; p < 0.001)” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 1 tasks, GenAI versus Control on Data analysis score, for full sample | p. 11 ✓ “and data analysis (+8.7 points, 95% CI: [5.0, 12.4]; p < 0.001).” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 1 | In Experiment 1 tasks, GenAI versus Control on Task completion time, for full sample | p. 11 ✓ “Beyond quality improvements, GenAI substantially reduced task completion time, from 13.1 minutes in the control condition to 7.8 minutes” |
| E6 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 7 | In Experiment 1 tasks, GenAI versus Control on Confidence rating, for full sample | p. 11 ✓ “Self-reported confidence ratings (4.9 vs. 4.7 on a 7-point scale, p = 0.30)” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 7 | In Experiment 1 tasks, GenAI versus Control on Perceived difficulty, for full sample | p. 11 ✓ “perceived difficulty (4.4 vs. 4.5, p = 0.45) remained statistically unchanged between treatment and control conditions.” |
| E8 | T1 | T1 vs C | O1 | US Participants |  | ai_vs_no_ai |  | Table 3, Figure 2 | In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country. In the control condition, U.S. participants outperformed South African participants across all tasks.” |
| E9 | T1 | T1 vs C | O1 | SA Participants |  | ai_vs_no_ai |  | Table 3, Figure 2 | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants | p. 12 ✓ “With GenAI access, scores improved for both groups but disproportionately for South African participants. Their mean rose to 78.6” |
| E10 | T1 | T1 vs C | O1 | SA vs US Participants |  | interaction |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA vs US Participants | p. 12 ✓ “The differential treatment effect for South African participants was 5.5 points (95% CI: [1.2, 9.8]; p = 0.012), indicating significant convergence in output quality.” |
| E11 | T1 | T1 vs C | O2 | US Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Email task score, for US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E12 | T1 | T1 vs C | O2 | SA Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Email task score, for SA Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E13 | T1 | T1 vs C | O2 | SA vs US Participants |  | interaction |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Email task score, for SA vs US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E14 | T1 | T1 vs C | O3 | US Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Creative task score, for US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E15 | T1 | T1 vs C | O3 | SA Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Creative task score, for SA Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E16 | T1 | T1 vs C | O3 | SA vs US Participants |  | interaction |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Creative task score, for SA vs US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E17 | T1 | T1 vs C | O4 | US Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Data analysis score, for US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E18 | T1 | T1 vs C | O4 | SA Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Data analysis score, for SA Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E19 | T1 | T1 vs C | O4 | SA vs US Participants |  | interaction |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Data analysis score, for SA vs US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E20 | T1 | T1 vs C | O5 | US Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Task completion time, for US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E21 | T1 | T1 vs C | O5 | SA Participants |  | ai_vs_no_ai |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Task completion time, for SA Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E22 | T1 | T1 vs C | O5 | SA vs US Participants |  | interaction |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Task completion time, for SA vs US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E23 | T1 | T1 vs C | O8 | US Participants |  | ai_vs_no_ai |  | Table 3, Figure 3 | In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E24 | T1 | T1 vs C | O8 | SA Participants |  | ai_vs_no_ai |  | Table 3, Figure 3 | In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for SA Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E25 | T1 | T1 vs C | O8 | SA vs US Participants |  | interaction |  | Table 3 | In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for SA vs US Participants | p. 11 ✓ “Table 3 reports heterogeneous treatment effects by country.” |
| E26 | T1 | T1 vs C | O1 | Q1 (Lowest) |  | ai_vs_no_ai |  | Figure 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for Q1 (Lowest) | p. 14 ✓ “Figure 4: GenAI Effect Size by Performance Quartile” |
| E27 | T1 | T1 vs C | O1 | Q2 |  | ai_vs_no_ai |  | Figure 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for Q2 | p. 14 ✓ “Figure 4: GenAI Effect Size by Performance Quartile” |
| E28 | T1 | T1 vs C | O1 | Q3 |  | ai_vs_no_ai |  | Figure 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for Q3 | p. 14 ✓ “Figure 4: GenAI Effect Size by Performance Quartile” |
| E29 | T1 | T1 vs C | O1 | Q4 (Highest) |  | ai_vs_no_ai |  | Figure 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for Q4 (Highest) | p. 14 ✓ “Figure 4: GenAI Effect Size by Performance Quartile” |
| E30 | T1 | T1 vs C | O1 | US Participants Q1 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q1 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E31 | T1 | T1 vs C | O1 | SA Participants Q1 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q1 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E32 | T1 | T1 vs C | O1 | US Participants Q2 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q2 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E33 | T1 | T1 vs C | O1 | SA Participants Q2 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q2 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E34 | T1 | T1 vs C | O1 | US Participants Q3 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q3 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E35 | T1 | T1 vs C | O1 | SA Participants Q3 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q3 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E36 | T1 | T1 vs C | O1 | US Participants Q4 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q4 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E37 | T1 | T1 vs C | O1 | SA Participants Q4 |  | ai_vs_no_ai |  | Table 4 | In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q4 | p. 12 ✓ “Table 4 presents treatment effects by baseline performance quartile, defined using control group performance distribution.” |
| E38 | T1 | T1 vs C | O6 | SA Participants |  | ai_vs_no_ai |  |  | In Experiment 1 tasks, GenAI versus Control on Confidence rating, for SA Participants | p. 15 ✓ “The metacognitive disconnect was particularly pronounced for South African participants... (∆ = +0.3, p = 0.27)” |
| E39 | T2 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 5, Figure 5 | In Experiment 2 tasks, GenAI versus Control on Administrative task – Correct, for full sample | p. 13 ✓ “In the regulatory comprehension task, 44.0% of GenAI-assisted participants provided fully correct answers, compared to 23.0% of control participants” |
| E40 | T2 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 5 | In Experiment 2 tasks, GenAI versus Control on Administrative task – Partially, for full sample | p. 13 ✓ “Table 5 presents results from our second experiment testing GenAI’s impact on cross-border coordination frictions.” |
| E41 | T2 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table 5 | In Experiment 2 tasks, GenAI versus Control on Administrative task – Incorrect, for full sample | p. 13 ✓ “Table 5 presents results from our second experiment testing GenAI’s impact on cross-border coordination frictions.” |
| E42 | T2 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 5, Figure 6 | In Experiment 2 tasks, GenAI versus Control on Cultural task – High comprehension, for full sample | p. 13 ✓ “Table 5 presents results from our second experiment testing GenAI’s impact on cross-border coordination frictions.” |
| E43 | T2 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 5 | In Experiment 2 tasks, GenAI versus Control on Cultural task – Moderate, for full sample | p. 13 ✓ “Table 5 presents results from our second experiment testing GenAI’s impact on cross-border coordination frictions.” |
| E44 | T2 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table 5 | In Experiment 2 tasks, GenAI versus Control on Cultural task – Low comprehension, for full sample | p. 13 ✓ “Table 5 presents results from our second experiment testing GenAI’s impact on cross-border coordination frictions.” |
| E45 | T2 | T1 vs C | O9 | SA vs US Participants |  | interaction |  | Table 5 | In Experiment 2 tasks, GenAI versus Control on Administrative task – Correct, for SA vs US Participants | p. 14 ✓ “These improvements were consistent across participants from both countries, with no significant interaction between country and treatment (p = 0.31)” |
| E46 | T2 | T1 vs C | O12 | SA vs US Participants |  | interaction |  | Table 5 | In Experiment 2 tasks, GenAI versus Control on Cultural task – High comprehension, for SA vs US Participants | p. 14 ✓ “These improvements were consistent across participants from both countries, with no significant interaction between country and treatment (p = 0.31)” |

## b. The exhibits as printed

### Table 1 (p. 7) — Descriptive Statistics by Country and Treatment Condition

Cells found on the page: 25/25 (table_cells).

| Characteristic | US Control | US GenAI | SA Control | SA GenAI |
|---|---|---|---|---|
| Sample size ( n) | 96 | 100 | 94 | 100 |
| Male (%) | 49.8 | 53.4 | 56.0 | 54.1 |
| Age (years) | 29.3 (6.7) | 30.1 (7.2) | 28.4 (6.1) | 28.7 (6.4) |
| Post-secondary Education (%) | 72.0 | 73.0 | 63.8 | 65.6 |
| Self-rated computer proficiency (1–10) | 7.5 (1.4) | 7.7 (1.3) | 7.2 (1.6) | 7.1 (1.5) |
| Baseline task time (min) | 13.2 (3.4) | 7.7 (2.8) | 13.3 (3.6) | 7.9 (3.0) |

### Table 2 (p. 12) — Main Treatment Effects of GenAI on Task Performance

Cells found on the page: 45/45 (table_cells).

| Outcome | Control Mean | GenAI Mean | Diff. | SE | p-value | 95% CI |
|---|---|---|---|---|---|---|
| Composite score (0–100) | 66.9 | 81.5 | +14.6 | 1.45 | <0.001 | [11.9, 17.4] |
| Email task score | 65.3 | 79.8 | +14.5 | 1.65 | <0.001 | [11.3, 17.7] |
| Creative task score | 62.8 | 83.4 | +20.6 | 1.88 | <0.001 | [17.2, 24.0] |
| Data analysis score | 72.5 | 81.2 | +8.7 | 2.03 | <0.001 | [5.0, 12.4] |
| Task time (min) | 13.1 | 7.8 | -5.3 | 0.68 | <0.001 | [-6.5, -4.1] |
| Confidence rating (1–7) | 4.7 | 4.9 | +0.2 | 0.27 | 0.30 | [-0.3, 0.7] |
| Perceived difficulty (1–7) | 4.5 | 4.4 | -0.1 | 0.26 | 0.45 | [-0.6, 0.4] |

### Table 3 (p. 12) — Heterogeneous Treatment Effects by Country

Cells found on the page: 18/18 (table_cells).

| Outcome | US Participants | SA Participants | Diff-in-Diff |
|---|---|---|---|
| Composite score | +11.9*** (1.9) | +17.4*** (2.0) | +5.5* (2.3) |
| Email task score | +11.6*** (2.2) | +16.4*** (2.4) | +4.8* (3.0) |
| Creative task score | +17.9*** (2.5) | +22.8*** (2.6) | +4.9 (3.3) |
| Data analysis score | +6.2* (2.5) | +13.1*** (2.7) | +6.9* (3.4) |
| Task completion time (min) | -5.6*** (0.9) | -5.2*** (1.0) | +0.4 (1.2) |
| QDI (quality per dollar) | +0.21*** (0.04) | +0.62*** (0.06) | +0.41*** (0.07) |

### Table 4 (p. 13) — Heterogeneous Treatment Effects by Baseline Performance Quartile

Cells found on the page: 14/14 (table_cells).

| Quartile | US Participants | SA Participants |
|---|---|---|
| Q1 (Lowest) | +15.3*** (3.2) | +21.7*** (2.8) |
| Q2 | +12.8*** (2.7) | +18.1*** (2.7) |
| Q3 | +10.1*** (2.5) | +14.7*** (2.6) |
| Q4 (Highest) | +6.8* (3.1) | +9.6** (3.4) |
| F-test for trend | p = 0.008 | p < 0.001 |

### Table 5 (p. 14) — Friction Reduction Effects of GenAI

Cells found on the page: 25/25 (table_cells).

| Outcome | Control | GenAI | Diff. | p-value |
|---|---|---|---|---|
| Administrative task – Correct (%) | 23.0 | 44.0 | +21.0 | <0.001 |
| Administrative task – Partially (%) | 41.0 | 39.0 | -2.0 | 0.67 |
| Administrative task – Incorrect (%) | 36.0 | 17.0 | -19.0 | <0.001 |
| Cultural task – High comprehension (%) | 2.8 | 11.5 | +8.7 | <0.001 |
| Cultural task – Moderate (%) | 17.2 | 24.0 | +6.8 | 0.04 |
| Cultural task – Low comprehension (%) | 80.0 | 64.5 | -15.5 | <0.001 |
| Interaction (Country × Treatment) | — | — | — | p = 0.31 |

### Figure 1 (p. 10) — Task Completion Time by Condition

Task completion time by condition

### Figure 2 (p. 11) — Task Performance by Country and AI Condition

Task performance by country and AI condition

### Figure 3 (p. 13) — Quality per Dollar Index by Country and Condition

Quality per dollar index by country and condition

### Figure 4 (p. 14) — GenAI Effect Size by Performance Quartile

GenAI effect size by performance quartile

### Figure 5 (p. 15) — Response Accuracy in Regulatory Task

Response accuracy in regulatory task

### Figure 6 (p. 16) — Response Accuracy in Cultural Comprehension Task

Response accuracy in cultural comprehension task

### Figure 7 (p. 17) — Self-Reported Confidence and Perceived Difficulty

Self-reported confidence and perceived difficulty

### Numbers stated in the text

- p. 2 ✓ “We implement two randomized experiments involving 783 English-speaking participants from the United States and South Africa.” — Total participants in randomized experiments
- p. 2 ✓ “Without AI assistance, South African workers score 11.3 points below their U.S. counterparts on a 100-point quality scale.” — Baseline performance gap between SA and US workers
- p. 2 ✓ “With GenAI access, this gap narrows to just 5.8 points and becomes statistically indistinguishable in blinded evaluations.” — Performance gap with AI assistance
- p. 2 ✓ “Participants in the lowest baseline performance quartile gain 18.5 points from AI assistance, compared to only 8.2 points for those in the highest quartile.” — Performance gains by baseline quartile
- p. 3 ✓ “When analyzing quality improvements normalized by wage costs, GenAI-assisted South African labor achieves a quality-per-dollar index 50% higher than GenAI-assisted U.S. labor and nearly double that of unassisted U.S. labor.” — Quality-per-dollar index comparison
- p. 6 ✓ “We conducted two randomized experiments with a combined sample of 783 participants to test how generative AI affects cross-country productivity differences.” — Total participants in both experiments
- p. 6 ✓ “The first experiment (n = 390) measured the impact of GenAI on performance gaps between U.S. and South African workers across professional tasks.” — Sample size for the first experiment
- p. 6 ✓ “The second experiment ( n = 393) tested AI’s effect on cultural and administrative comprehension.” — Sample size for the second experiment
- p. 7 ✓ “6/hour for U.S.; $4/hour for South Africa) to reflect local labor market conditions while maintaining incentive compatibility” — Participant compensation rates
- p. 8 ✓ “Time limits (15 minutes per task) ensured comparable effort across conditions.” — Time limit per task
- p. 8 ✓ “This process identified 17 suspicious submissions that were excluded from analysis.” — Number of excluded suspicious submissions
- p. 8 ✓ “First, a representative sample of 150 responses (20% of total) was independently scored by three human evaluators with relevant professional experience.” — Sample size for human evaluation
- p. 8 ✓ “Inter-rater reliability was high (κ = 0.84), indicating strong agreement.” — Inter-rater reliability score
- p. 9 ✓ “and validated against the remaining 30 human-rated responses, achieving a correlation ofr = 0.92 with human judgments” — Training, validation sample sizes and correlation for NLP model
- p. 9 ✓ “We conducted extensive validation checks, including double-blind comparisons between human and machine ratings on a separate subset of 50 randomly selected responses, confirming high consistency (r = 0.90).” — Double-blind validation check sample size and correlation
- p. 10 ✓ “The composite score increased by 14.6 points (95% CI: [11.9, 17.4]; p < 0.001) from a control mean of 66.9 to a treatment mean of 81.5 on our 0–100 scale.” — Effect of GenAI on composite score
- p. 11 ✓ “Beyond quality improvements, GenAI substantially reduced task completion time, from 13.1 minutes in the control condition to 7.8 minutes with GenAI assistance, a 40.5% reduction (p < 0.001).” — Task completion time reduction with AI
- p. 11 ✓ “Self-reported confidence ratings (4.9 vs. 4.7 on a 7-point scale, p = 0 .30) and perceived difficulty (4.4 vs. 4.5, p = 0 .45) remained statistically unchanged between treatment and control conditions.” — Self-reported confidence and perceived difficulty ratings
- p. 12 ✓ “Their mean rose to 78.6 (SD = 8.9), a 17.4-point gain (95% CI: [13.6, 21.1]; p < 0.001), while U.S. scores increased to 84.4 (SD = 7.5), an 11.9-point gain (95% CI: [8.4, 15.4]; p < 0.001).” — Post-treatment score improvements by country
- p. 12 ✓ “The differential treatment effect for South African participants was 5.5 points (95% CI: [1.2, 9.8]; p = 0.012), indicating significant convergence in output quality.” — Differential treatment effect on quality convergence
- p. 13 ✓ “In the regulatory comprehension task, 44.0% of GenAI-assisted participants provided fully correct answers, compared to 23.0% of control participants, a relative risk of 1.91 (95% CI: [1.41, 2.56]; p < 0.001).” — Improvement in correct answers in regulatory comprehension task
- p. 13 ✓ “The proportion of entirely incorrect responses fell from 36.0% to 17.0% ( p < 0.001).” — Reduction in incorrect responses in regulatory task
- p. 14 ✓ “These improvements were consistent across participants from both countries, with no significant interaction between country and treatment (p = 0.31), suggesting GenAI provides similar friction reduction benefits regardless of worker origin.” — Interaction between country and treatment in task performance
- p. 15 ✓ “Mean confidence ratings (1–7 scale) were 4.9 (SD = 1.2) in the GenAI group versus 4.7 (SD = 1.3) in the control group (95% CI on difference: [-0.2, 0.6]; p = 0 .30).” — Mean self-reported confidence ratings by group
- p. 15 ✓ “Perceived difficulty showed similarly non-significant differences (95% CI: [-0.4, 0.3]; p = 0.45).” — Perceived difficulty difference between groups
- p. 15 ✓ “The correlation between objective performance and self-assessed confidence was r = 0.41 in the control condition but fell to r = 0 .22 in the treatment condition ( p = 0 .016), further evidence of metacognitive miscalibration with AI assistance.” — Correlation between objective performance and self-assessed confidence
- p. 15 ✓ “The metacognitive disconnect was particularly pronounced for South African participants, who showed the largest objective gains but reported confidence ratings nearly identical to control participants (∆ = +0 .3, p = 0.27).” — Difference in confidence ratings for South African participants
- p. 17 ✓ “The reduction in output variance (standard deviations falling from 11.3 to 8.9 for South African participants) and the inability of evaluators to distinguish output origins in the treatment condition suggest GenAI functions as an information-equalizing technology by standardizing observable output characteristics.” — Reduction in output variance for SA participants
- p. 17 ✓ “The disproportionate improvement for lower-performing participants implies α ≈ 0.47, indicating GenAI closes approximately half the gap between individual and benchmark performance.” — Skill augmentation effect parameter
- p. 17 ✓ “The improvements in cultural and administrative task comprehension suggest β ≈ 0.29, representing the fraction of coordination costs mitigated by AI.” — Friction reduction effect parameter
- p. 17 ✓ “The lack of significant change in confidence despite performance improvements estimatesγ ≈ 0.14, quantifying the divergence between objective and subjective productivity.” — Metacognitive disconnect parameter estimate
- p. 18 ✓ “The metacognitive parameter ( γ) in our theoretical framework quantifies this disconnect, with our estimates suggesting γ ≈ 0.14.” — Metacognitive parameter theoretical value
- p. 20 ✓ “First, GenAI substantially reduces cross-country productivity gaps, with South African workers closing 51% of the initial performance differential relative to U.S. workers.” — Reduction of the initial cross-country performance differential

## c. The estimates mapped to the estimands

### E1 — In Experiment 1 tasks, GenAI versus Control on Composite score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 2, col Diff., row Composite score (0–100) | Difference in means |  | 66.9 |  |  | 81.5 |  |  | +14.6 | 14.6 | mean_difference | points | 1.45 | [11.9, 17.4] | 0.001 | <0.001 |  |  | p. 12 ✓ “Composite score (0–100) \| 66.9 \| 81.5 \| +14.6 \| 1.45 \| <0.001 \| [11.9, 17.4]” | p. 10 ✓ “The composite score increased by 14.6 points (95% CI: [11.9, 17.4]; p < 0.001) from a control mean of 66.9 to a treatment mean of 81.5 on our 0–100 scale.” |

*Why E1_main is the main estimate:* Main results table for overall task performance.

### E2 — In Experiment 1 tasks, GenAI versus Control on Email task score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 2, col Diff., row Email task score | Difference in means |  | 65.3 |  |  | 79.8 |  |  | +14.5 | 14.5 | mean_difference | points | 1.65 | [11.3, 17.7] | 0.001 | <0.001 |  |  | p. 12 ✓ “Email task score \| 65.3 \| 79.8 \| +14.5 \| 1.65 \| <0.001 \| [11.3, 17.7]” |  |

*Why E2_main is the main estimate:* Main results table.

### E3 — In Experiment 1 tasks, GenAI versus Control on Creative task score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 2, col Diff., row Creative task score | Difference in means |  | 62.8 |  |  | 83.4 |  |  | +20.6 | 20.6 | mean_difference | points | 1.88 | [17.2, 24.0] | 0.001 | <0.001 |  |  | p. 12 ✓ “Creative task score \| 62.8 \| 83.4 \| +20.6 \| 1.88 \| <0.001 \| [17.2, 24.0]” |  |

*Why E3_main is the main estimate:* Main results table.

### E4 — In Experiment 1 tasks, GenAI versus Control on Data analysis score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 2, col Diff., row Data analysis score | Difference in means |  | 72.5 |  |  | 81.2 |  |  | +8.7 | 8.7 | mean_difference | points | 2.03 | [5.0, 12.4] | 0.001 | <0.001 |  |  | p. 12 ✓ “Data analysis score \| 72.5 \| 81.2 \| +8.7 \| 2.03 \| <0.001 \| [5.0, 12.4]” |  |

*Why E4_main is the main estimate:* Main results table.

### E5 — In Experiment 1 tasks, GenAI versus Control on Task completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 2, col Diff., row Task time (min) | Difference in means |  | 13.1 |  |  | 7.8 |  |  | -5.3 | -5.3 | mean_difference | minutes | 0.68 | [-6.5, -4.1] | 0.001 | <0.001 |  |  | p. 12 ✓ “Task time (min) \| 13.1 \| 7.8 \| -5.3 \| 0.68 \| <0.001 \| [-6.5, -4.1]” | p. 11 ✓ “Beyond quality improvements, GenAI substantially reduced task completion time, from 13.1 minutes in the control condition to 7.8 minutes with GenAI assistance, a 40.5% reduction (p < 0.001).” |
| E5_percent | supporting | text | Percentage change |  | 13.1 |  |  | 7.8 |  |  | 40.5% | 40.5 | percent_change | percent |  |  | 0.001 | <0.001 |  |  | p. 11 ✓ “Beyond quality improvements, GenAI substantially reduced task completion time, from 13.1 minutes in the control condition to 7.8 minutes with GenAI assistance, a 40.5% reduction (p < 0.001).” |  |

*Why E5_main is the main estimate:* Main results table.

### E6 — In Experiment 1 tasks, GenAI versus Control on Confidence rating, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 2, col Diff., row Confidence rating (1–7) | Difference in means |  | 4.7 |  |  | 4.9 |  |  | +0.2 | 0.2 | mean_difference | points | 0.27 | [-0.3, 0.7] | 0.3 | 0.30 |  |  | p. 12 ✓ “Confidence rating (1–7) \| 4.7 \| 4.9 \| +0.2 \| 0.27 \| 0.30 \| [-0.3, 0.7]” | p. 11 ✓ “Self-reported confidence ratings (4.9 vs. 4.7 on a 7-point scale, p = 0 .30) and perceived difficulty (4.4 vs. 4.5, p = 0 .45) remained statistically unchanged between treatment and control conditions.” |
| E6_text | supporting | text | Difference in means |  | 4.7 | 1.3 |  | 4.9 | 1.2 |  |  | 0.2 | mean_difference | points |  | [-0.2, 0.6] | 0.3 | 0.30 |  |  | p. 15 ✓ “Mean confidence ratings (1–7 scale) were 4.9 (SD = 1.2) in the GenAI group versus 4.7 (SD = 1.3) in the control group (95% CI on difference: [-0.2, 0.6]; p = 0 .30).” |  |

*Why E6_main is the main estimate:* Main results table.

### E7 — In Experiment 1 tasks, GenAI versus Control on Perceived difficulty, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 2, col Diff., row Perceived difficulty (1–7) | Difference in means |  | 4.5 |  |  | 4.4 |  |  | -0.1 | -0.1 | mean_difference | points | 0.26 | [-0.6, 0.4] | 0.45 | 0.45 |  |  | p. 12 ✓ “Perceived difficulty (1–7) \| 4.5 \| 4.4 \| -0.1 \| 0.26 \| 0.45 \| [-0.6, 0.4]” | p. 11 ✓ “and perceived difficulty (4.4 vs. 4.5, p = 0 .45) remained statistically unchanged between treatment and control conditions.” |

*Why E7_main is the main estimate:* Main results table.

### E8 — In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 3, col US Participants, row Composite score | Difference in means |  | 72.5 | 10.6 |  | 84.4 | 7.5 |  | +11.9*** | 11.9 | mean_difference | points | 1.9 | [8.4, 15.4] | 0.001 | <0.001 |  |  | p. 12 ✓ “Composite score \| +11.9*** (1.9) \| +17.4*** (2.0) \| +5.5* (2.3)” | p. 12 ✓ “while U.S. scores increased to 84.4 (SD = 7.5), an 11.9-point gain (95% CI: [8.4, 15.4]; p < 0.001).” |

*Why E8_main is the main estimate:* Heterogeneous effects by country main table.

### E9 — In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 3, col SA Participants, row Composite score | Difference in means |  | 61.2 | 11.3 |  | 78.6 | 8.9 |  | +17.4*** | 17.4 | mean_difference | points | 2.0 | [13.6, 21.1] | 0.001 | <0.001 |  |  | p. 12 ✓ “Composite score \| +11.9*** (1.9) \| +17.4*** (2.0) \| +5.5* (2.3)” | p. 12 ✓ “Their mean rose to 78.6 (SD = 8.9), a 17.4-point gain (95% CI: [13.6, 21.1]; p < 0.001)” |

*Why E9_main is the main estimate:* Heterogeneous effects by country main table.

### E10 — In Experiment 1 tasks, GenAI versus Control on Composite score, for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 3, col Diff-in-Diff, row Composite score | Difference-in-differences |  |  |  |  |  |  |  | +5.5* | 5.5 | difference_in_differences | points | 2.3 | [1.2, 9.8] | 0.012 | 0.012 |  |  | p. 12 ✓ “Composite score \| +11.9*** (1.9) \| +17.4*** (2.0) \| +5.5* (2.3)” | p. 12 ✓ “The differential treatment effect for South African participants was 5.5 points (95% CI: [1.2, 9.8]; p = 0.012), indicating significant convergence in output quality.” |

*Why E10_main is the main estimate:* Diff-in-diff showing heterogeneous effect by country.

### E11 — In Experiment 1 tasks, GenAI versus Control on Email task score, for US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 3, col US Participants, row Email task score | Difference in means |  |  |  |  |  |  |  | +11.6*** | 11.6 | mean_difference | points | 2.2 |  |  |  |  |  | p. 12 ✓ “Email task score \| +11.6*** (2.2) \| +16.4*** (2.4) \| +4.8* (3.0)” |  |

*Why E11_main is the main estimate:* Heterogeneous effects main table.

### E12 — In Experiment 1 tasks, GenAI versus Control on Email task score, for SA Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 3, col SA Participants, row Email task score | Difference in means |  |  |  |  |  |  |  | +16.4*** | 16.4 | mean_difference | points | 2.4 |  |  |  |  |  | p. 12 ✓ “Email task score \| +11.6*** (2.2) \| +16.4*** (2.4) \| +4.8* (3.0)” |  |

*Why E12_main is the main estimate:* Heterogeneous effects main table.

### E13 — In Experiment 1 tasks, GenAI versus Control on Email task score, for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 3, col Diff-in-Diff, row Email task score | Difference-in-differences |  |  |  |  |  |  |  | +4.8* | 4.8 | difference_in_differences | points | 3.0 |  |  |  |  |  | p. 12 ✓ “Email task score \| +11.6*** (2.2) \| +16.4*** (2.4) \| +4.8* (3.0)” |  |

*Why E13_main is the main estimate:* Heterogeneous effects main table.

### E14 — In Experiment 1 tasks, GenAI versus Control on Creative task score, for US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 3, col US Participants, row Creative task score | Difference in means |  |  |  |  |  |  |  | +17.9*** | 17.9 | mean_difference | points | 2.5 |  |  |  |  |  | p. 12 ✓ “Creative task score \| +17.9*** (2.5) \| +22.8*** (2.6) \| +4.9 (3.3)” |  |

*Why E14_main is the main estimate:* Heterogeneous effects main table.

### E15 — In Experiment 1 tasks, GenAI versus Control on Creative task score, for SA Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 3, col SA Participants, row Creative task score | Difference in means |  |  |  |  |  |  |  | +22.8*** | 22.8 | mean_difference | points | 2.6 |  |  |  |  |  | p. 12 ✓ “Creative task score \| +17.9*** (2.5) \| +22.8*** (2.6) \| +4.9 (3.3)” |  |

*Why E15_main is the main estimate:* Heterogeneous effects main table.

### E16 — In Experiment 1 tasks, GenAI versus Control on Creative task score, for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 3, col Diff-in-Diff, row Creative task score | Difference-in-differences |  |  |  |  |  |  |  | +4.9 | 4.9 | difference_in_differences | points | 3.3 |  |  |  |  |  | p. 12 ✓ “Creative task score \| +17.9*** (2.5) \| +22.8*** (2.6) \| +4.9 (3.3)” |  |

*Why E16_main is the main estimate:* Heterogeneous effects main table.

### E17 — In Experiment 1 tasks, GenAI versus Control on Data analysis score, for US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 3, col US Participants, row Data analysis score | Difference in means |  |  |  |  |  |  |  | +6.2* | 6.2 | mean_difference | points | 2.5 |  |  |  |  |  | p. 12 ✓ “Data analysis score \| +6.2* (2.5) \| +13.1*** (2.7) \| +6.9* (3.4)” |  |

*Why E17_main is the main estimate:* Heterogeneous effects main table.

### E18 — In Experiment 1 tasks, GenAI versus Control on Data analysis score, for SA Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 3, col SA Participants, row Data analysis score | Difference in means |  |  |  |  |  |  |  | +13.1*** | 13.1 | mean_difference | points | 2.7 |  |  |  |  |  | p. 12 ✓ “Data analysis score \| +6.2* (2.5) \| +13.1*** (2.7) \| +6.9* (3.4)” |  |

*Why E18_main is the main estimate:* Heterogeneous effects main table.

### E19 — In Experiment 1 tasks, GenAI versus Control on Data analysis score, for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 3, col Diff-in-Diff, row Data analysis score | Difference-in-differences |  |  |  |  |  |  |  | +6.9* | 6.9 | difference_in_differences | points | 3.4 |  |  |  |  |  | p. 12 ✓ “Data analysis score \| +6.2* (2.5) \| +13.1*** (2.7) \| +6.9* (3.4)” |  |

*Why E19_main is the main estimate:* Heterogeneous effects main table.

### E20 — In Experiment 1 tasks, GenAI versus Control on Task completion time, for US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 3, col US Participants, row Task completion time (min) | Difference in means |  |  |  |  |  |  |  | -5.6*** | -5.6 | mean_difference | minutes | 0.9 |  |  |  |  |  | p. 12 ✓ “Task completion time (min) \| -5.6*** (0.9) \| -5.2*** (1.0) \| +0.4 (1.2)” |  |

*Why E20_main is the main estimate:* Heterogeneous effects main table.

### E21 — In Experiment 1 tasks, GenAI versus Control on Task completion time, for SA Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 3, col SA Participants, row Task completion time (min) | Difference in means |  |  |  |  |  |  |  | -5.2*** | -5.2 | mean_difference | minutes | 1.0 |  |  |  |  |  | p. 12 ✓ “Task completion time (min) \| -5.2*** (1.0) \| +0.4 (1.2)” |  |

*Why E21_main is the main estimate:* Heterogeneous effects main table.

### E22 — In Experiment 1 tasks, GenAI versus Control on Task completion time, for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 3, col Diff-in-Diff, row Task completion time (min) | Difference-in-differences |  |  |  |  |  |  |  | +0.4 | 0.4 | difference_in_differences | minutes | 1.2 |  |  |  |  |  | p. 12 ✓ “Task completion time (min) \| -5.6*** (0.9) \| -5.2*** (1.0) \| +0.4 (1.2)” |  |

*Why E22_main is the main estimate:* Heterogeneous effects main table.

### E23 — In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 3, col US Participants, row QDI (quality per dollar) | Difference in means |  |  |  |  |  |  |  | +0.21*** | 0.21 | mean_difference | index points | 0.04 |  |  |  |  |  | p. 12 ✓ “QDI (quality per dollar) \| +0.21*** (0.04) \| +0.62*** (0.06) \| +0.41*** (0.07)” |  |

*Why E23_main is the main estimate:* Heterogeneous effects main table.

### E24 — In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for SA Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 3, col SA Participants, row QDI (quality per dollar) | Difference in means |  |  |  |  |  |  |  | +0.62*** | 0.62 | mean_difference | index points | 0.06 |  |  |  |  |  | p. 12 ✓ “QDI (quality per dollar) \| +0.21*** (0.04) \| +0.62*** (0.06) \| +0.41*** (0.07)” |  |

*Why E24_main is the main estimate:* Heterogeneous effects main table.

### E25 — In Experiment 1 tasks, GenAI versus Control on Quality per Dollar Index (QDI), for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table 3, col Diff-in-Diff, row QDI (quality per dollar) | Difference-in-differences |  |  |  |  |  |  |  | +0.41*** | 0.41 | difference_in_differences | index points | 0.07 |  |  |  |  |  | p. 12 ✓ “QDI (quality per dollar) \| +0.21*** (0.04) \| +0.62*** (0.06) \| +0.41*** (0.07)” |  |

*Why E25_main is the main estimate:* Heterogeneous effects main table.

### E26 — In Experiment 1 tasks, GenAI versus Control on Composite score, for Q1 (Lowest)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_text | main | text | Difference in means for subgroup |  |  |  |  |  |  |  | 18.5 | 18.5 | mean_difference | points |  |  |  |  |  |  | p. 2 ✓ “Participants in the lowest baseline performance quartile gain 18.5 points from AI assistance, compared to only 8.2 points for those in the highest quartile.” |  |

*Why E26_text is the main estimate:* Text states the effect for Q1.

### E27 — In Experiment 1 tasks, GenAI versus Control on Composite score, for Q2

*No estimate mapped.*

### E28 — In Experiment 1 tasks, GenAI versus Control on Composite score, for Q3

*No estimate mapped.*

### E29 — In Experiment 1 tasks, GenAI versus Control on Composite score, for Q4 (Highest)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_text | main | text | Difference in means for subgroup |  |  |  |  |  |  |  | 8.2 | 8.2 | mean_difference | points |  |  |  |  |  |  | p. 2 ✓ “Participants in the lowest baseline performance quartile gain 18.5 points from AI assistance, compared to only 8.2 points for those in the highest quartile.” |  |

*Why E29_text is the main estimate:* Text states the effect for Q4.

### E30 — In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table 4, col US Participants, row Q1 (Lowest) | Difference in means for subgroup |  |  |  |  |  |  |  | +15.3*** | 15.3 | mean_difference | points | 3.2 |  |  |  |  |  | p. 13 ✓ “Q1 (Lowest) \| +15.3*** (3.2) \| +21.7*** (2.8)” |  |

*Why E30_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E31 — In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table 4, col SA Participants, row Q1 (Lowest) | Difference in means for subgroup |  |  |  |  |  |  |  | +21.7*** | 21.7 | mean_difference | points | 2.8 |  |  |  |  |  | p. 13 ✓ “Q1 (Lowest) \| +15.3*** (3.2) \| +21.7*** (2.8)” |  |

*Why E31_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E32 — In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table 4, col US Participants, row Q2 | Difference in means for subgroup |  |  |  |  |  |  |  | +12.8*** | 12.8 | mean_difference | points | 2.7 |  |  |  |  |  | p. 13 ✓ “Q2 \| +12.8*** (2.7) \| +18.1*** (2.7)” |  |

*Why E32_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E33 — In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table 4, col SA Participants, row Q2 | Difference in means for subgroup |  |  |  |  |  |  |  | +18.1*** | 18.1 | mean_difference | points | 2.7 |  |  |  |  |  | p. 13 ✓ “Q2 \| +12.8*** (2.7) \| +18.1*** (2.7)” |  |

*Why E33_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E34 — In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table 4, col US Participants, row Q3 | Difference in means for subgroup |  |  |  |  |  |  |  | +10.1*** | 10.1 | mean_difference | points | 2.5 |  |  |  |  |  | p. 13 ✓ “Q3 \| +10.1*** (2.5) \| +14.7*** (2.6)” |  |

*Why E34_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E35 — In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table 4, col SA Participants, row Q3 | Difference in means for subgroup |  |  |  |  |  |  |  | +14.7*** | 14.7 | mean_difference | points | 2.6 |  |  |  |  |  | p. 13 ✓ “Q3 \| +10.1*** (2.5) \| +14.7*** (2.6)” |  |

*Why E35_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E36 — In Experiment 1 tasks, GenAI versus Control on Composite score, for US Participants Q4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table 4, col US Participants, row Q4 (Highest) | Difference in means for subgroup |  |  |  |  |  |  |  | +6.8* | 6.8 | mean_difference | points | 3.1 |  |  |  |  |  | p. 13 ✓ “Q4 (Highest) \| +6.8* (3.1) \| +9.6** (3.4)” |  |

*Why E36_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E37 — In Experiment 1 tasks, GenAI versus Control on Composite score, for SA Participants Q4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table 4, col SA Participants, row Q4 (Highest) | Difference in means for subgroup |  |  |  |  |  |  |  | +9.6** | 9.6 | mean_difference | points | 3.4 |  |  |  |  |  | p. 13 ✓ “Q4 (Highest) \| +6.8* (3.1) \| +9.6** (3.4)” |  |

*Why E37_main is the main estimate:* Table 4 is the main table for heterogeneous effects by baseline quartile.

### E38 — In Experiment 1 tasks, GenAI versus Control on Confidence rating, for SA Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_text | main | text | Difference in means for SA subgroup |  |  |  |  |  |  |  | +0 .3 | 0.3 | mean_difference | points |  |  | 0.27 | p = 0.27 |  |  | p. 15 ✓ “The metacognitive disconnect was particularly pronounced for South African participants, who showed the largest objective gains but reported confidence ratings nearly identical to control participants (∆ = +0 .3, p = 0.27).” |  |

*Why E38_text is the main estimate:* Reported only in the text.

### E39 — In Experiment 2 tasks, GenAI versus Control on Administrative task – Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table 5, col Diff., row Administrative task – Correct (%) | Difference in means |  | 23.0 |  |  | 44.0 |  |  | +21.0 | 21.0 | mean_difference | percentage points |  |  | 0.001 | <0.001 |  |  | p. 14 ✓ “Administrative task – Correct (%) \| 23.0 \| 44.0 \| +21.0 \| <0.001” | p. 13 ✓ “In the regulatory comprehension task, 44.0% of GenAI-assisted participants provided fully correct answers, compared to 23.0% of control participants...” |
| E39_rr | supporting | text | Relative risk |  | 23.0 |  |  | 44.0 |  |  | 1.91 | 1.91 | ratio | relative risk |  | [1.41, 2.56] | 0.001 | <0.001 |  |  | p. 13 ✓ “In the regulatory comprehension task, 44.0% of GenAI-assisted participants provided fully correct answers, compared to 23.0% of control participants, a relative risk of 1.91 (95% CI: [1.41, 2.56]; p < 0.001).” |  |

*Why E39_main is the main estimate:* Main table for friction reduction effects.

### E40 — In Experiment 2 tasks, GenAI versus Control on Administrative task – Partially, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table 5, col Diff., row Administrative task – Partially (%) | Difference in means |  | 41.0 |  |  | 39.0 |  |  | -2.0 | -2.0 | mean_difference | percentage points |  |  | 0.67 | 0.67 |  |  | p. 14 ✓ “Administrative task – Partially (%) \| 41.0 \| 39.0 \| -2.0 \| 0.67” |  |

*Why E40_main is the main estimate:* Main table for friction reduction effects.

### E41 — In Experiment 2 tasks, GenAI versus Control on Administrative task – Incorrect, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table 5, col Diff., row Administrative task – Incorrect (%) | Difference in means |  | 36.0 |  |  | 17.0 |  |  | -19.0 | -19.0 | mean_difference | percentage points |  |  | 0.001 | <0.001 |  |  | p. 14 ✓ “Administrative task – Incorrect (%) \| 36.0 \| 17.0 \| -19.0 \| <0.001” | p. 13 ✓ “The proportion of entirely incorrect responses fell from 36.0% to 17.0% ( p < 0.001).” |

*Why E41_main is the main estimate:* Main table for friction reduction effects.

### E42 — In Experiment 2 tasks, GenAI versus Control on Cultural task – High comprehension, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table 5, col Diff., row Cultural task – High comprehension (%) | Difference in means |  | 2.8 |  |  | 11.5 |  |  | +8.7 | 8.7 | mean_difference | percentage points |  |  | 0.001 | <0.001 |  |  | p. 14 ✓ “Cultural task – High comprehension (%) \| 2.8 \| 11.5 \| +8.7 \| <0.001” | p. 13 ✓ “In the cultural interpretation task, high comprehension increased from 2.8% to 11.5% (∆ = +8 .7 percentage points; 95% CI: [3.9, 13.4]; p < 0.001)...” |

*Why E42_main is the main estimate:* Main table for friction reduction effects.

### E43 — In Experiment 2 tasks, GenAI versus Control on Cultural task – Moderate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Table 5, col Diff., row Cultural task – Moderate (%) | Difference in means |  | 17.2 |  |  | 24.0 |  |  | +6.8 | 6.8 | mean_difference | percentage points |  |  | 0.04 | 0.04 |  |  | p. 14 ✓ “Cultural task – Moderate (%) \| 17.2 \| 24.0 \| +6.8 \| 0.04” |  |

*Why E43_main is the main estimate:* Main table for friction reduction effects.

### E44 — In Experiment 2 tasks, GenAI versus Control on Cultural task – Low comprehension, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_main | main | Table 5, col Diff., row Cultural task – Low comprehension (%) | Difference in means |  | 80.0 |  |  | 64.5 |  |  | -15.5 | -15.5 | mean_difference | percentage points |  |  | 0.001 | <0.001 |  |  | p. 14 ✓ “Cultural task – Low comprehension (%) \| 80.0 \| 64.5 \| -15.5 \| <0.001” | p. 14 ✗ “...while low or incorrect interpretations fell from 80.0% to 64.5% ( p < 0.001).” |

*Why E44_main is the main estimate:* Main table for friction reduction effects.

### E45 — In Experiment 2 tasks, GenAI versus Control on Administrative task – Correct, for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Table 5, col p-value, row Interaction (Country × Treatment) | Interaction significance test |  |  |  |  |  |  |  |  |  | difference_in_differences | percentage points |  |  | 0.31 | p = 0.31 |  |  | p. 14 ✓ “Interaction (Country × Treatment) \| — \| — \| — \| p = 0.31” | p. 14 ✓ “These improvements were consistent across participants from both countries, with no significant interaction between country and treatment (p = 0.31)” |

*Why E45_main is the main estimate:* Table 5 reports a single p-value for the interaction.

### E46 — In Experiment 2 tasks, GenAI versus Control on Cultural task – High comprehension, for SA vs US Participants

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_main | main | Table 5, col p-value, row Interaction (Country × Treatment) | Interaction significance test |  |  |  |  |  |  |  |  |  | difference_in_differences | percentage points |  |  | 0.31 | p = 0.31 |  |  | p. 14 ✓ “Interaction (Country × Treatment) \| — \| — \| — \| p = 0.31” | p. 14 ✓ “These improvements were consistent across participants from both countries, with no significant interaction between country and treatment (p = 0.31)” |

*Why E46_main is the main estimate:* Table 5 reports a single p-value for the interaction.

### Estimands without a number

- E27: Figure 4 shows effect sizes for Q2 but does not print the exact numbers, and the text omits it.
- E28: Figure 4 shows effect sizes for Q3 but does not print the exact numbers, and the text omits it.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, row 'F-test for trend', columns 'US Participants' and 'SA Participants': Trend of treatment effect across baseline performance quartiles

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 6 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 783 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper includes two experiments mapping to two tasks, conducted on the same overall sample framework using Prolific." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Experiment 1 tasks" |
| task_label | null (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Experiment 1 encompasses a bundle of three distinct tasks with a composite score reported." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "English-speaking adults aged 18–65 who self-rated their computer proficiency at 6 or higher" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States", "South Africa"] (p. 2 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Standard office productivity tools without AI" (p. 8 ✓) |
| arm_notes | "Control group for Experiment 1." |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "English-speaking adults aged 18–65 who self-rated their computer proficiency at 6 or higher" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States", "South Africa"] (p. 2 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Access to a generative AI language model via public web interfaces" (p. 8 ✓) |
| arm_notes | "Treatment group for Experiment 1." |
| ai_model | "GPT-4, Claude, Gemini, or DeepSeek via public web interfaces" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Experiment 2 tasks" |
| task_label | null (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Experiment 2 comprises a bundle of two tasks assessing interpretation capabilities." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "English-speaking adults aged 18–65 who self-rated their computer proficiency at 6 or higher" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States", "South Africa"] (p. 2 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Standard office productivity tools without AI" (p. 8 ✓) |
| arm_notes | "Control group for Experiment 2." |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "English-speaking adults aged 18–65 who self-rated their computer proficiency at 6 or higher" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States", "South Africa"] (p. 2 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Access to a generative AI language model via public web interfaces" (p. 8 ✓) |
| arm_notes | "Treatment group for Experiment 2." |
| ai_model | "GPT-4, Claude, Gemini, or DeepSeek via public web interfaces" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 91 result row(s) (44 reference-arm rows, 88 marked main). Quotes found: 207/209.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Composite score | full sample |  | reference | ✓ |  | 66.9 |  |  |  |  | Table 2, col Diff., row Composite score (0–100) |
| T1 | T1 | C | Composite score | full sample |  | main | ✓ |  | 81.5 |  | +14.6 | 1.45 | <0.001 | Table 2, col Diff., row Composite score (0–100) |
| T1 | C |  | Email task score | full sample |  | reference | ✓ |  | 65.3 |  |  |  |  | Table 2, col Diff., row Email task score |
| T1 | T1 | C | Email task score | full sample |  | main | ✓ |  | 79.8 |  | +14.5 | 1.65 | <0.001 | Table 2, col Diff., row Email task score |
| T1 | C |  | Creative task score | full sample |  | reference | ✓ |  | 62.8 |  |  |  |  | Table 2, col Diff., row Creative task score |
| T1 | T1 | C | Creative task score | full sample |  | main | ✓ |  | 83.4 |  | +20.6 | 1.88 | <0.001 | Table 2, col Diff., row Creative task score |
| T1 | C |  | Data analysis score | full sample |  | reference | ✓ |  | 72.5 |  |  |  |  | Table 2, col Diff., row Data analysis score |
| T1 | T1 | C | Data analysis score | full sample |  | main | ✓ |  | 81.2 |  | +8.7 | 2.03 | <0.001 | Table 2, col Diff., row Data analysis score |
| T1 | C |  | Task completion time | full sample |  | reference | ✓ |  | 13.1 |  |  |  |  | Table 2, col Diff., row Task time (min) |
| T1 | T1 | C | Task completion time | full sample |  | main | ✓ |  | 7.8 |  | -5.3 | 0.68 | <0.001 | Table 2, col Diff., row Task time (min) |
| T1 | T1 | C | Task completion time | full sample |  | supporting |  |  | 7.8 |  | 40.5% |  | <0.001 | text |
| T1 | C |  | Confidence rating | full sample |  | reference | ✓ |  | 4.7 |  |  |  |  | Table 2, col Diff., row Confidence rating (1–7) |
| T1 | T1 | C | Confidence rating | full sample |  | main | ✓ |  | 4.9 |  | +0.2 | 0.27 | 0.3 | Table 2, col Diff., row Confidence rating (1–7) |
| T1 | T1 | C | Confidence rating | full sample |  | supporting |  |  | 4.9 | 1.2 |  |  | 0.3 | text |
| T1 | C |  | Perceived difficulty | full sample |  | reference | ✓ |  | 4.5 |  |  |  |  | Table 2, col Diff., row Perceived difficulty (1–7) |
| T1 | T1 | C | Perceived difficulty | full sample |  | main | ✓ |  | 4.4 |  | -0.1 | 0.26 | 0.45 | Table 2, col Diff., row Perceived difficulty (1–7) |
| T1 | C |  | Composite score | US Participants |  | reference | ✓ |  | 72.5 | 10.6 |  |  |  | Table 3, col US Participants, row Composite score |
| T1 | T1 | C | Composite score | US Participants |  | main | ✓ |  | 84.4 | 7.5 | +11.9*** | 1.9 | <0.001 | Table 3, col US Participants, row Composite score |
| T1 | C |  | Composite score | SA Participants |  | reference | ✓ |  | 61.2 | 11.3 |  |  |  | Table 3, col SA Participants, row Composite score |
| T1 | T1 | C | Composite score | SA Participants |  | main | ✓ |  | 78.6 | 8.9 | +17.4*** | 2.0 | <0.001 | Table 3, col SA Participants, row Composite score |
| T1 | C |  | Composite score | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Diff-in-Diff, row Composite score |
| T1 | T1 | C | Composite score | SA vs US Participants |  | main | ✓ |  |  |  | +5.5* | 2.3 | 0.012 | Table 3, col Diff-in-Diff, row Composite score |
| T1 | C |  | Email task score | US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col US Participants, row Email task score |
| T1 | T1 | C | Email task score | US Participants |  | main | ✓ |  |  |  | +11.6*** | 2.2 |  | Table 3, col US Participants, row Email task score |
| T1 | C |  | Email task score | SA Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SA Participants, row Email task score |
| T1 | T1 | C | Email task score | SA Participants |  | main | ✓ |  |  |  | +16.4*** | 2.4 |  | Table 3, col SA Participants, row Email task score |
| T1 | C |  | Email task score | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Diff-in-Diff, row Email task score |
| T1 | T1 | C | Email task score | SA vs US Participants |  | main | ✓ |  |  |  | +4.8* | 3.0 |  | Table 3, col Diff-in-Diff, row Email task score |
| T1 | C |  | Creative task score | US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col US Participants, row Creative task score |
| T1 | T1 | C | Creative task score | US Participants |  | main | ✓ |  |  |  | +17.9*** | 2.5 |  | Table 3, col US Participants, row Creative task score |
| T1 | C |  | Creative task score | SA Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SA Participants, row Creative task score |
| T1 | T1 | C | Creative task score | SA Participants |  | main | ✓ |  |  |  | +22.8*** | 2.6 |  | Table 3, col SA Participants, row Creative task score |
| T1 | C |  | Creative task score | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Diff-in-Diff, row Creative task score |
| T1 | T1 | C | Creative task score | SA vs US Participants |  | main | ✓ |  |  |  | +4.9 | 3.3 |  | Table 3, col Diff-in-Diff, row Creative task score |
| T1 | C |  | Data analysis score | US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col US Participants, row Data analysis score |
| T1 | T1 | C | Data analysis score | US Participants |  | main | ✓ |  |  |  | +6.2* | 2.5 |  | Table 3, col US Participants, row Data analysis score |
| T1 | C |  | Data analysis score | SA Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SA Participants, row Data analysis score |
| T1 | T1 | C | Data analysis score | SA Participants |  | main | ✓ |  |  |  | +13.1*** | 2.7 |  | Table 3, col SA Participants, row Data analysis score |
| T1 | C |  | Data analysis score | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Diff-in-Diff, row Data analysis score |
| T1 | T1 | C | Data analysis score | SA vs US Participants |  | main | ✓ |  |  |  | +6.9* | 3.4 |  | Table 3, col Diff-in-Diff, row Data analysis score |
| T1 | C |  | Task completion time | US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col US Participants, row Task completion time (min) |
| T1 | T1 | C | Task completion time | US Participants |  | main | ✓ |  |  |  | -5.6*** | 0.9 |  | Table 3, col US Participants, row Task completion time (min) |
| T1 | C |  | Task completion time | SA Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SA Participants, row Task completion time (min) |
| T1 | T1 | C | Task completion time | SA Participants |  | main | ✓ |  |  |  | -5.2*** | 1.0 |  | Table 3, col SA Participants, row Task completion time (min) |
| T1 | C |  | Task completion time | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Diff-in-Diff, row Task completion time (min) |
| T1 | T1 | C | Task completion time | SA vs US Participants |  | main | ✓ |  |  |  | +0.4 | 1.2 |  | Table 3, col Diff-in-Diff, row Task completion time (min) |
| T1 | C |  | Quality per Dollar Index (QDI) | US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col US Participants, row QDI (quality per dollar) |
| T1 | T1 | C | Quality per Dollar Index (QDI) | US Participants |  | main | ✓ |  |  |  | +0.21*** | 0.04 |  | Table 3, col US Participants, row QDI (quality per dollar) |
| T1 | C |  | Quality per Dollar Index (QDI) | SA Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SA Participants, row QDI (quality per dollar) |
| T1 | T1 | C | Quality per Dollar Index (QDI) | SA Participants |  | main | ✓ |  |  |  | +0.62*** | 0.06 |  | Table 3, col SA Participants, row QDI (quality per dollar) |
| T1 | C |  | Quality per Dollar Index (QDI) | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Diff-in-Diff, row QDI (quality per dollar) |
| T1 | T1 | C | Quality per Dollar Index (QDI) | SA vs US Participants |  | main | ✓ |  |  |  | +0.41*** | 0.07 |  | Table 3, col Diff-in-Diff, row QDI (quality per dollar) |
| T1 | C |  | Composite score | Q1 (Lowest) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Composite score | Q1 (Lowest) |  | main | ✓ |  |  |  | 18.5 |  |  | text |
| T1 | C |  | Composite score | Q4 (Highest) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Composite score | Q4 (Highest) |  | main | ✓ |  |  |  | 8.2 |  |  | text |
| T1 | C |  | Composite score | US Participants Q1 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col US Participants, row Q1 (Lowest) |
| T1 | T1 | C | Composite score | US Participants Q1 |  | main | ✓ |  |  |  | +15.3*** | 3.2 |  | Table 4, col US Participants, row Q1 (Lowest) |
| T1 | C |  | Composite score | SA Participants Q1 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SA Participants, row Q1 (Lowest) |
| T1 | T1 | C | Composite score | SA Participants Q1 |  | main | ✓ |  |  |  | +21.7*** | 2.8 |  | Table 4, col SA Participants, row Q1 (Lowest) |
| T1 | C |  | Composite score | US Participants Q2 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col US Participants, row Q2 |
| T1 | T1 | C | Composite score | US Participants Q2 |  | main | ✓ |  |  |  | +12.8*** | 2.7 |  | Table 4, col US Participants, row Q2 |
| T1 | C |  | Composite score | SA Participants Q2 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SA Participants, row Q2 |
| T1 | T1 | C | Composite score | SA Participants Q2 |  | main | ✓ |  |  |  | +18.1*** | 2.7 |  | Table 4, col SA Participants, row Q2 |
| T1 | C |  | Composite score | US Participants Q3 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col US Participants, row Q3 |
| T1 | T1 | C | Composite score | US Participants Q3 |  | main | ✓ |  |  |  | +10.1*** | 2.5 |  | Table 4, col US Participants, row Q3 |
| T1 | C |  | Composite score | SA Participants Q3 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SA Participants, row Q3 |
| T1 | T1 | C | Composite score | SA Participants Q3 |  | main | ✓ |  |  |  | +14.7*** | 2.6 |  | Table 4, col SA Participants, row Q3 |
| T1 | C |  | Composite score | US Participants Q4 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col US Participants, row Q4 (Highest) |
| T1 | T1 | C | Composite score | US Participants Q4 |  | main | ✓ |  |  |  | +6.8* | 3.1 |  | Table 4, col US Participants, row Q4 (Highest) |
| T1 | C |  | Composite score | SA Participants Q4 |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SA Participants, row Q4 (Highest) |
| T1 | T1 | C | Composite score | SA Participants Q4 |  | main | ✓ |  |  |  | +9.6** | 3.4 |  | Table 4, col SA Participants, row Q4 (Highest) |
| T1 | C |  | Confidence rating | SA Participants |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Confidence rating | SA Participants |  | main | ✓ |  |  |  | +0 .3 |  | 0.27 | text |
| T2 | C |  | Administrative task – Correct | full sample |  | reference | ✓ |  | 23.0 |  |  |  |  | Table 5, col Diff., row Administrative task – Correct (%) |
| T2 | T1 | C | Administrative task – Correct | full sample |  | main | ✓ |  | 44.0 |  | +21.0 |  | <0.001 | Table 5, col Diff., row Administrative task – Correct (%) |
| T2 | T1 | C | Administrative task – Correct | full sample |  | supporting |  |  | 44.0 |  | 1.91 |  | <0.001 | text |
| T2 | C |  | Administrative task – Partially | full sample |  | reference | ✓ |  | 41.0 |  |  |  |  | Table 5, col Diff., row Administrative task – Partially (%) |
| T2 | T1 | C | Administrative task – Partially | full sample |  | main | ✓ |  | 39.0 |  | -2.0 |  | 0.67 | Table 5, col Diff., row Administrative task – Partially (%) |
| T2 | C |  | Administrative task – Incorrect | full sample |  | reference | ✓ |  | 36.0 |  |  |  |  | Table 5, col Diff., row Administrative task – Incorrect (%) |
| T2 | T1 | C | Administrative task – Incorrect | full sample |  | main | ✓ |  | 17.0 |  | -19.0 |  | <0.001 | Table 5, col Diff., row Administrative task – Incorrect (%) |
| T2 | C |  | Cultural task – High comprehension | full sample |  | reference | ✓ |  | 2.8 |  |  |  |  | Table 5, col Diff., row Cultural task – High comprehension (%) |
| T2 | T1 | C | Cultural task – High comprehension | full sample |  | main | ✓ |  | 11.5 |  | +8.7 |  | <0.001 | Table 5, col Diff., row Cultural task – High comprehension (%) |
| T2 | C |  | Cultural task – Moderate | full sample |  | reference | ✓ |  | 17.2 |  |  |  |  | Table 5, col Diff., row Cultural task – Moderate (%) |
| T2 | T1 | C | Cultural task – Moderate | full sample |  | main | ✓ |  | 24.0 |  | +6.8 |  | 0.04 | Table 5, col Diff., row Cultural task – Moderate (%) |
| T2 | C |  | Cultural task – Low comprehension | full sample |  | reference | ✓ |  | 80.0 |  |  |  |  | Table 5, col Diff., row Cultural task – Low comprehension (%) |
| T2 | T1 | C | Cultural task – Low comprehension | full sample |  | main | ✓ |  | 64.5 |  | -15.5 |  | <0.001 | Table 5, col Diff., row Cultural task – Low comprehension (%) |
| T2 | C |  | Administrative task – Correct | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 5, col p-value, row Interaction (Country × Treatment) |
| T2 | T1 | C | Administrative task – Correct | SA vs US Participants |  | main | ✓ |  |  |  |  |  | 0.31 | Table 5, col p-value, row Interaction (Country × Treatment) |
| T2 | C |  | Cultural task – High comprehension | SA vs US Participants |  | reference | ✓ |  |  |  |  |  |  | Table 5, col p-value, row Interaction (Country × Treatment) |
| T2 | T1 | C | Cultural task – High comprehension | SA vs US Participants |  | main | ✓ |  |  |  |  |  | 0.31 | Table 5, col p-value, row Interaction (Country × Treatment) |

### Checks: 3 failing, 110 warnings

- **fail** `tasks[0].results[16].stats` quote_not_found: quote not found in the PDF text (p. 11): "The average composite score was 72.5 (SD = 10.6) for U.S. workers and 61.2 (SD = 11.3) for South African workers"
- **fail** `tasks[0].results[18].stats` quote_not_found: quote not found in the PDF text (p. 11): "The average composite score was 72.5 (SD = 10.6) for U.S. workers and 61.2 (SD = 11.3) for South African workers"
- **fail** `estimates[E45_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 6, column 4): E45_main, E46_main
- **info** `tasks[0].results[10].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **warn** `estimates[E8_main]` number_not_in_source_row: ci_low = 8.4 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: ci_high = 15.4 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: mean_ref = 72.5 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: mean_treat = 84.4 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: sd_ref = 10.6 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: sd_treat = 7.5 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: ci_low = 13.6 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: ci_high = 21.1 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: mean_ref = 61.2 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: mean_treat = 78.6 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: sd_ref = 11.3 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: sd_treat = 8.9 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E10_main]` number_not_in_source_row: ci_low = 1.2 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E10_main]` number_not_in_source_row: ci_high = 9.8 is not in the cited row “Composite score” nor its SE row
- **warn** `estimates[E10_main]` number_not_in_source_row: p_value = 0.012 is not in the cited row “Composite score” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “GenAI Mean” of Table 2 is never cited although the panel is in use
- **info** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “F-test for trend” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Control” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “GenAI” of Table 5 is never cited although the panel is in use
- **warn** `estimates[E3_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 1.81
- **warn** `estimates[E4_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 1.82
- **warn** `estimates[E5_main]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 1.76
- **info** `estimates[E8_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E10_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E10_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E11_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E11_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E12_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E12_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E13_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E13_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E14_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E14_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E15_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E15_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E16_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E16_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E17_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E17_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E18_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E18_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E19_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E19_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E20_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E20_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E21_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E21_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E22_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E22_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E23_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E23_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E24_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E24_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E25_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E25_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 2 of 2; outcomes 14 of 14
- estimands: 46 in both runs, 0 only here, 0 only in r2
- estimates: 47 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 8/8, arms 30/32
- design cells over 0 runs and the primary: 48 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.sample_size`: 393 by 2 of 3 readings; also 783 (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also yes (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also inequality (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('productivity', 'substitute_complement') (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 13 (1)
- `tasks[1].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 13 (1)
