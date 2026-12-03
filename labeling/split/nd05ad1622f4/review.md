# Split extraction, a trial — The Confidence Cage: How Creative Self-Efficacy Hinders Gen AI-Augmented Ideation (nd05ad1622f4)

Four passes run 2026-12-03 05:28 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 79,292 input and 55,886 output tokens, about $0.83. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Guilford Alternative Uses Test | Generating novel and practical uses for a common household object (a frisbee at post-test) within a 5-minute time limit, followed by a self-report questionnaire evaluating the ideation process. | Prolific workers residing in the United States or Canada | p. 4 ✓ “Participants generated creative uses for common household objects within 5-minute time limits. The task was administered at pre-test (fork) and post-test (frisbee) using different objects to avoid practice effects.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Human-Search | a custom, text-only search engine for inspiration | Prolific workers residing in the United States or Canada | 150 | p. 4 ✓ “The final sample included 300 participants, with 150 assigned to each experimental condition.” | p. 4 ✓ “Participants in the Human-Search condition used a custom, text-only search engine to complete the Frisbee task.” |
| T1 | T1 |  |  | Human-AI | a custom AI chatbot powered by OpenAI's GPT-4o API designed to stimulate divergent thinking | Prolific workers residing in the United States or Canada | 150 | p. 4 ✓ “The final sample included 300 participants, with 150 assigned to each experimental condition.” | p. 4 ✓ “The Human-AI condition involved a custom AI chatbot powered by OpenAI's GPT-4o API, which acted as a brainstorming partner rather than an answer provider.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Creativity Rating | composite creativity score | up | performance | rating | productivity_quality | output | Evaluated and scored using a large language model (LLM)-based automated system on novelty, usefulness, and divergence. | p. 4 ✓ “Responses were scored using a large language model (LLM)-based automated system that evaluates novelty, usefulness, and divergence from typical applications” |
| O2 | Ideation | 7-point Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported ratings on a shortened three-item version of the Runco Ideational Behavior Scale. | p. 5 ✓ “Ideation was measured at both pre-test and post-test using a shortened three-item version adapted from the Runco Ideational Behavior Scale” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | post-test | ai_vs_no_ai |  | Table 3, Figure 1 | In Task 1, Human-AI versus Human-Search on Creativity Rating, at post-test. | p. 5 ✓ “After controlling for pre-test creativity and demographic covariates, participants in the Human-AI condition demonstrated significantly higher creativity scores” |
| E2 | T1 | T1 vs C | O2 | full sample | post-test | ai_vs_no_ai |  | Table 3 | In Task 1, Human-AI versus Human-Search on Ideation, at post-test. | p. 6 ✓ “indicating that participants in the Human-AI condition reported higher ideation than those in the Human-Search condition.” |
| E3 | T1 | T1 vs C | O2 | high CSE vs low CSE | post-test | interaction |  | Table 3, Figure 2 | In Task 1, Human-AI versus Human-Search on Ideation, for high CSE vs low CSE, at post-test. | p. 6 ✓ “The interaction between condition and CSE significantly predicted ideation (B = −0.271, SE = 0.075, z = −3.61, p < .001),” |
| E4 | T1 | T1 vs C | O1 | high CSE vs low CSE | post-test | interaction |  | Table 3 | In Task 1, Human-AI versus Human-Search on Creativity Rating, for high CSE vs low CSE, at post-test. | p. 6 ✓ “The index of moderated mediation was also significant (B = −0.008, SE = 0.004, z = −2.05, p = .040), supporting Hypothesis 3.” |
| E5 | T1 | T1 vs C | O1 | At MOD = -1 SD | post-test | ai_vs_no_ai |  | Table 3 | In Task 1, Human-AI versus Human-Search on Creativity Rating, for At MOD = -1 SD, at post-test. | p. 6 ✓ “The indirect effect of AI on creativity through ideation was strongest for participants with low CSE (−1 SD;” |
| E6 | T1 | T1 vs C | O1 | At MOD = Mean | post-test | ai_vs_no_ai |  | Table 3 | In Task 1, Human-AI versus Human-Search on Creativity Rating, for At MOD = Mean, at post-test. | p. 6 ✓ “moderate for those with average CSE (B = 0.031, SE = 0.013, z = 2.38, p = .017, 95% CI [0.010, 0.062]),” |
| E7 | T1 | T1 vs C | O1 | At MOD = +1 SD | post-test | ai_vs_no_ai |  | Table 3 | In Task 1, Human-AI versus Human-Search on Creativity Rating, for At MOD = +1 SD, at post-test. | p. 6 ✓ “and weakest for those with high CSE (+1 SD; B = 0.021, SE = 0.010, z = 2.18, p = .029, 95% CI [0.006, 0.050]).” |

## b. The exhibits as printed

### Table 3 (p. 6) — Table 3. Moderated mediation analysis and conditional indirect effects of AI on creativity through ideation at different levels of CSE

Cells found on the page: 60/60 (table_cells).

**Panel Outcome: Ideation (M2)**

**Outcome: Ideation (M2)**
| Predictor | B | SE | 95% CI |
|---|---|---|---|
| Constant | — | — | — |
| Condition | 1.039 *** | 0.131 | [0.772, 1.298] |
| Creative self -efficacy (MOD) | 0.243 *** | 0.055 | [0.084, 0.420] |
| Condition × MOD | -0.271 *** | 0.075 | [-0.492, -0.025] |
| Baseline ideation (M1) | 0.424 *** | 0.052 | [0.289, 0.567] |
| Age | -0.006 | 0.010 | [-0.023, 0.012] |
| Race | -0.015 | 0.142 | [-0.305, 0.295] |
| Gender | 0.045 | 0.129 | [-0.199, 0.302] |
| Work experience | -0.001 | 0.013 | [-0.027, 0.021] |
| Tenure | 0.016 | 0.012 | [-0.005, 0.038] |
| R² | .338 |  |  |

**Panel Outcome: Creativity Rating (Y2)**

**Outcome: Creativity Rating (Y2)**
| Predictor | B | SE | 95% CI |
|---|---|---|---|
| Constant | — | — | — |
| Condition | 0.169 *** | 0.032 | [0.110, 0.232] |
| Ideation (M2) | 0.030 * | 0.012 | [0.009, 0.055] |
| Creative self -efficacy (MOD) | -0.034 ** | 0.013 | [-0.077, 0.001] |
| Condition × MOD | 0.051 ** | 0.016 | [0.004, 0.104] |
| Baseline creativity (Y1) | 0.240 *** | 0.040 | [0.138, 0.380] |
| Age | -0.002 | 0.002 | [-0.006, 0.001] |
| Race | 0.000 | 0.033 | [-0.076, 0.069] |
| Gender | 0.006 | 0.029 | [-0.050, 0.075] |
| Work experience | 0.005 | 0.003 | [0.000, 0.010] |
| Tenure | -0.001 | 0.003 | [-0.005, 0.004] |
| R² | .298 |  |  |

**Panel Conditional Indirect Effects**

**Conditional Indirect Effects**
| Predictor | B | SE | 95% CI |
|---|---|---|---|
| At MOD = Mean | 0.031 * | 0.013 | [0.010, 0.062] |
| At MOD = -1 SD | 0.040 * | 0.017 | [0.013, 0.080] |
| At MOD = +1 SD | 0.021 * | 0.010 | [0.006, 0.050] |

**Panel Index of Moderated Mediation**

**Index of Moderated Mediation**
| Predictor | B | SE | 95% CI |
|---|---|---|---|
| Index | -0.008 * | 0.004 | [-0.021, -0.001] |
| Difference (High - Low) | -0.019 * | 0.009 | [-0.048, -0.003] |

*Notes:* Note. N = 300. MOD = creative self-efficacy (mean-centered). CI = confidence interval. Condition coded as 0 = control, 1 = AI-assisted. *p < .05. **p < .01. ***p < .001.

### Figure 1 (p. 6) — Figure 1. Box plots of post-test creativity scores by condition

Box plots comparing post-test creativity scores between Human-AI and Human-Search conditions.

### Figure 2 (p. 7) — Figure 2. Interaction between CSE and experimental condition on ideation

Interaction plot showing the effect of CSE and experimental condition on ideation.

### Numbers stated in the text

- p. 1 ✓ “moderated mediation model is supported by the results of a pre - and post-test experiment (N=300), which demonstrate s that AI support enhances creativity through improved ideation.” — sample size of the experiment
- p. 3 ✓ “For example, Doshi and Hauser (2024) demonstrated that writers with access to AI-generated ideas produced stories rated as up to 9% more useful and 8% more novel.” — impact of AI-generated ideas on story novelty and usefulness
- p. 4 ✓ “A total of 327 participants were recruited through Prolific, an online participant recruitment platform widely used in behavioral research.” — total initial participants recruited
- p. 4 ✓ “From the initial sample, 27 participants were excluded from analyses due to copying complete responses verbatim from internet resources ( n = 15), failure to follow task instructions ( n = 8), incomplete task completion ( n = 3), or system error where the chatbot did not work as intended (n = 1).” — participants excluded and reasons for exclusion
- p. 4 ✓ “The final sample included 300 participants, with 150 assigned to each experimental condition.” — final sample size and condition assignment size
- p. 4 ✓ “The final sample was 49% female and 51% male, with a mean age of 37.57 years (SD = 12.49).” — gender distribution and mean age of the final sample
- p. 4 ✓ “In terms of racial composition, 63% of participants identified as White, and 37% as non-White.” — racial composition of the final sample
- p. 4 ✓ “On average, p articipants reported 13.80 years of work experience ( SD = 10.03) and 5.51 years of organizational tenure ( SD = 6.52).” — participants' average work experience and tenure
- p. 5 ✓ “The measure demonstrated strong reliability at both time -points (pre-test α = .93 ; post-test α = .95).” — reliability of the ideation measure
- p. 5 ✓ “The ANCOVA revealed a significant main effect of condition on post -test creativity, F(1, 293) = 58.28, p < .001, η²p = .166, supporting Hypothesis 1.” — main effect of AI condition on post-test creativity
- p. 5 ✓ “After controlling for pre -test creativity and demographic covariates, participants in the Human -AI condition demonstrated significantly higher creativity scores ( M = 3.19, SE = 0.02, 95% CI [3.15, 3.24]) than those in the Human -Search condition ( M = 2.99, SE = 0.02, 95% CI [2.95, 3.04]).” — creativity scores between AI and search conditions
- p. 5 ✓ “The adjusted mean difference of 0.20 po ints represents a medium -to-large effect size (Cohen's d = 0.77), indicating that AI assistance had a substantially greater effect on creative performance than web search.” — effect size of the mean difference in creativity scores
- p. 5 ✓ “The overall model explained 25.1% of the variance in post -test creativity scores ( R² = .251, adjusted R² = .235).” — variance explained by the overall model for creativity scores
- p. 6 ✓ “The analysis revealed a significant indirect effect of condition on post -test creativity through ideation (B = 0.031, SE = 0.013, z = 2.38, p = .017, 95% CI [0.010, 0.062]), supporting Hypothesis 2.” — indirect effect of condition on creativity via ideation
- p. 6 ✓ “The path from condition to ideation was significant and positive ( B = 1.039, SE = 0.131, z = 7.93, p < .001), indicating that participants in the Human -AI condition reported higher ideation than those in the Human -Search condition.” — path coefficient from condition to ideation
- p. 6 ✓ “The path from ideation to creativity was also significant ( B = 0.030, SE = 0.012, z = 2.50, p = .013), showing that greater ideation was associated with better creative performance .” — path coefficient from ideation to creativity
- p. 6 ✓ “The direct effect of condition on creativity remained significant after accounting for ideation (B = 0.169, SE = 0.032, z = 5.25, p < .001), indicating partial rather than full mediation.” — direct effect of condition on creativity
- p. 6 ✓ “The overall model explained 29.8% of the variance in creativity scores.” — variance explained by the model in creativity scores
- p. 6 ✓ “The interaction between condition and CSE significantly predicted ideation (B = −0.271, SE = 0.075, z = −3.61, p < .001), indicating that the first stage of the mediation was moderated.” — interaction effect of condition and CSE on ideation
- p. 6 ✓ “The index of moderated mediation was also significant (B = −0.008, SE = 0.004, z = −2.05, p = .040), supporting Hypothesis 3.” — index of moderated mediation
- p. 6 ✓ “The indirect effect of AI on creativity through ideation was strongest for participants with low CSE (−1 SD; B = 0.040, SE = 0.017, z = 2.40, p = .016, 95% CI [0.013, 0.080]), moderate for those with average CSE (B = 0.031, SE = 0.013, z = 2.38, p = .017, 95% CI [0.010, 0.062]), and weakest for those with high CSE (+1 SD; B = 0.021, SE = 0.010, z = 2.18, p = .029, 95% CI [0.006, 0.050]).” — indirect effect of AI on creativity through ideation at varying CSE levels
- p. 6 ✓ “The difference between high and low CSE conditions was significant ( B = −0.019, SE = 0.009, z = −2.05, p = .041), suggesting that AI assistance enhanced ideation and, in turn, creativity, more effectively among participants with lower CSE.” — difference in effects between high and low CSE conditions

## c. The estimates mapped to the estimands

### E1 — In Task 1, Human-AI versus Human-Search on Creativity Rating, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | text | ANCOVA controlling for pre-test creativity and demographic covariates | 150 | 2.99 |  | 150 | 3.19 |  | 300 | 0.20 | 0.2 | mean_difference | outcome_units |  |  |  |  |  |  | p. 5 ✓ “The adjusted mean difference of 0.20 po ints represents a medium -to-large effect size (Cohen's d = 0.77), indicating that AI assistance had a substantially greater effect on creative performance than web search.” |  |
| E1_est2 | supporting | text | ANCOVA controlling for pre-test creativity and demographic covariates | 150 | 2.99 |  | 150 | 3.19 |  | 300 | 0.77 | 0.77 | standardized_difference | SDs |  |  |  |  |  |  | p. 5 ✓ “The adjusted mean difference of 0.20 po ints represents a medium -to-large effect size (Cohen's d = 0.77), indicating that AI assistance had a substantially greater effect on creative performance than web search.” |  |
| E1_est3 | supporting | Table 3, panel Outcome: Creativity Rating (Y2), col B, row Condition | Regression controlling for ideation, CSE, their interaction, baseline creativity, and demographics |  | 2.99 |  |  |  |  | 300 | 0.169 *** | 0.169 | regression_coefficient | outcome_units | 0.032 | [0.11, 0.232] |  |  | z = 5.25 |  | p. 6 ✓ “Condition \| 0.169 *** \| 0.032 \| [0.110, 0.232]” | p. 6 ✓ “The direct effect of condition on creativity remained significant after accounting for ideation (B = 0.169, SE = 0.032, z = 5.25, p < .001), indicating partial rather than full mediation.” |

*Why E1_est1 is the main estimate:* This is the primary total effect of the condition on post-test creativity reported in the text.

### E2 — In Task 1, Human-AI versus Human-Search on Ideation, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | Table 3, panel Outcome: Ideation (M2), col B, row Condition | Regression controlling for CSE, interaction, baseline ideation, and demographics |  |  |  |  |  |  | 300 | 1.039 *** | 1.039 | regression_coefficient | outcome_units | 0.131 | [0.772, 1.298] |  |  | z = 7.93 |  | p. 6 ✓ “Condition \| 1.039 *** \| 0.131 \| [0.772, 1.298]” | p. 6 ✓ “The path from condition to ideation was significant and positive ( B = 1.039, SE = 0.131, z = 7.93, p < .001), indicating that participants in the Human -AI condition reported higher ideation than those in the Human -Search condition.” |

*Why E2_est1 is the main estimate:* Main effect of condition on the mediator (ideation).

### E3 — In Task 1, Human-AI versus Human-Search on Ideation, for high CSE vs low CSE, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | Table 3, panel Outcome: Ideation (M2), col B, row Condition × MOD | Regression controlling for main effects, baseline ideation, and demographics |  |  |  |  |  |  | 300 | -0.271 *** | -0.271 | interaction | outcome_units | 0.075 | [-0.492, -0.025] |  |  | z = −3.61 |  | p. 6 ✓ “Condition × MOD \| -0.271 *** \| 0.075 \| [-0.492, -0.025]” | p. 6 ✓ “The interaction between condition and CSE significantly predicted ideation (B = −0.271, SE = 0.075, z = −3.61, p < .001), indicating that the first stage of the mediation was moderated.” |

*Why E3_est1 is the main estimate:* Main interaction effect of condition and CSE on the mediator (ideation).

### E4 — In Task 1, Human-AI versus Human-Search on Creativity Rating, for high CSE vs low CSE, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | supporting | Table 3, panel Outcome: Creativity Rating (Y2), col B, row Condition × MOD | Regression controlling for ideation, main effects, baseline creativity, and demographics |  | 2.99 |  |  |  |  | 300 | 0.051 ** | 0.051 | interaction | outcome_units | 0.016 | [0.004, 0.104] |  |  |  |  | p. 6 ✓ “Condition × MOD \| 0.051 ** \| 0.016 \| [0.004, 0.104]” |  |
| E4_est2 | main | Table 3, panel Index of Moderated Mediation, col B, row Index | Index of moderated mediation |  | 2.99 |  |  |  |  | 300 | -0.008 * | -0.008 | interaction | outcome_units | 0.004 | [-0.021, -0.001] |  |  | z = −2.05 |  | p. 6 ✓ “Index \| -0.008 * \| 0.004 \| [-0.021, -0.001]” | p. 6 ✓ “The index of moderated mediation was also significant (B = −0.008, SE = 0.004, z = −2.05, p = .040), supporting Hypothesis 3.” |
| E4_est3 | supporting | Table 3, panel Index of Moderated Mediation, col B, row Difference (High - Low) | Difference between conditional indirect effects at +1 SD and -1 SD |  | 2.99 |  |  |  |  | 300 | -0.019 * | -0.019 | interaction | outcome_units | 0.009 | [-0.048, -0.003] |  |  | z = −2.05 |  | p. 6 ✓ “Difference (High - Low) \| -0.019 * \| 0.009 \| [-0.048, -0.003]” | p. 6 ✓ “The difference between high and low CSE conditions was significant ( B = −0.019, SE = 0.009, z = −2.05, p = .041), suggesting that AI assistance enhanced ideation and, in turn, creativity, more effectively among participants with lower CSE.” |

*Why E4_est2 is the main estimate:* Index directly tests the hypothesis of moderated mediation on the outcome.

### E5 — In Task 1, Human-AI versus Human-Search on Creativity Rating, for At MOD = -1 SD, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | Table 3, panel Conditional Indirect Effects, col B, row At MOD = -1 SD | Conditional indirect effect via ideation at low CSE |  | 2.99 |  |  |  |  | 300 | 0.040 * | 0.04 | regression_coefficient | outcome_units | 0.017 | [0.013, 0.08] |  |  | z = 2.40 |  | p. 6 ✓ “At MOD = -1 SD \| 0.040 * \| 0.017 \| [0.013, 0.080]” | p. 6 ✓ “The indirect effect of AI on creativity through ideation was strongest for participants with low CSE (−1 SD; B = 0.040, SE = 0.017, z = 2.40, p = .016, 95% CI [0.013, 0.080])...” |

*Why E5_est1 is the main estimate:* Conditional indirect effect for low CSE group.

### E6 — In Task 1, Human-AI versus Human-Search on Creativity Rating, for At MOD = Mean, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | Table 3, panel Conditional Indirect Effects, col B, row At MOD = Mean | Conditional indirect effect via ideation at average CSE |  | 2.99 |  |  |  |  | 300 | 0.031 * | 0.031 | regression_coefficient | outcome_units | 0.013 | [0.01, 0.062] |  |  | z = 2.38 |  | p. 6 ✓ “At MOD = Mean \| 0.031 * \| 0.013 \| [0.010, 0.062]” | p. 6 ✓ “...moderate for those with average CSE (B = 0.031, SE = 0.013, z = 2.38, p = .017, 95% CI [0.010, 0.062])...” |

*Why E6_est1 is the main estimate:* Conditional indirect effect for average CSE group.

### E7 — In Task 1, Human-AI versus Human-Search on Creativity Rating, for At MOD = +1 SD, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | Table 3, panel Conditional Indirect Effects, col B, row At MOD = +1 SD | Conditional indirect effect via ideation at high CSE |  | 2.99 |  |  |  |  | 300 | 0.021 * | 0.021 | regression_coefficient | outcome_units | 0.01 | [0.006, 0.05] |  |  | z = 2.18 |  | p. 6 ✓ “At MOD = +1 SD \| 0.021 * \| 0.010 \| [0.006, 0.050]” | p. 6 ✓ “...and weakest for those with high CSE (+1 SD; B = 0.021, SE = 0.010, z = 2.18, p = .029, 95% CI [0.006, 0.050]).” |

*Why E7_est1 is the main estimate:* Conditional indirect effect for high CSE group.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Panel Outcome: Ideation (M2), row Creative self -efficacy (MOD): Effect of CSE on ideation
- Table 3, Panel Outcome: Ideation (M2), row Baseline ideation (M1): Effect of baseline ideation on post-test ideation
- Table 3, Panel Outcome: Creativity Rating (Y2), row Ideation (M2): Effect of ideation mediator on creativity rating
- Table 3, Panel Outcome: Creativity Rating (Y2), row Creative self -efficacy (MOD): Effect of CSE on creativity rating
- Table 3, Panel Outcome: Creativity Rating (Y2), row Baseline creativity (Y1): Effect of baseline creativity on post-test creativity rating

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 300 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: creativity] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Guilford Alternative Uses Test" |
| task_label | "thinking_creatively" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-Search" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 4 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States", "Canada"] (p. 4 ✓) |
| n_arm | 150 (p. 4 ✓) |
| arm_description | "a custom, text-only search engine for inspiration" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Human-AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States", "Canada"] (p. 4 ✓) |
| n_arm | 150 (p. 4 ✓) |
| arm_description | "a custom AI chatbot powered by OpenAI's GPT-4o API designed to stimulate divergent thinking" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4o API" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "not_stated" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 18 result row(s) (7 reference-arm rows, 13 marked main). Quotes found: 68/68.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Creativity Rating | full sample | post-test | reference | ✓ | 150 | 2.99 |  |  |  |  | text |
| T1 | T1 | C | Creativity Rating | full sample | post-test | main | ✓ | 150 | 3.19 |  | 0.20 |  |  | text |
| T1 | T1 | C | Creativity Rating | full sample | post-test | supporting |  | 150 | 3.19 |  | 0.77 |  |  | text |
| T1 | T1 | C | Creativity Rating | full sample | post-test | supporting |  |  |  |  | 0.169 *** | 0.032 |  | Table 3, panel Outcome: Creativity Rating (Y2), col B, row Condition |
| T1 | C |  | Ideation | full sample | post-test | reference | ✓ |  |  |  |  |  |  | Table 3, panel Outcome: Ideation (M2), col B, row Condition |
| T1 | T1 | C | Ideation | full sample | post-test | main | ✓ |  |  |  | 1.039 *** | 0.131 |  | Table 3, panel Outcome: Ideation (M2), col B, row Condition |
| T1 | C |  | Ideation | high CSE vs low CSE | post-test | reference | ✓ |  |  |  |  |  |  | Table 3, panel Outcome: Ideation (M2), col B, row Condition × MOD |
| T1 | T1 | C | Ideation | high CSE vs low CSE | post-test | main | ✓ |  |  |  | -0.271 *** | 0.075 |  | Table 3, panel Outcome: Ideation (M2), col B, row Condition × MOD |
| T1 | C |  | Creativity Rating | high CSE vs low CSE | post-test | reference |  |  | 2.99 |  |  |  |  | Table 3, panel Outcome: Creativity Rating (Y2), col B, row Condition × MOD |
| T1 | T1 | C | Creativity Rating | high CSE vs low CSE | post-test | supporting |  |  |  |  | 0.051 ** | 0.016 |  | Table 3, panel Outcome: Creativity Rating (Y2), col B, row Condition × MOD |
| T1 | T1 | C | Creativity Rating | high CSE vs low CSE | post-test | main | ✓ |  |  |  | -0.008 * | 0.004 |  | Table 3, panel Index of Moderated Mediation, col B, row Index |
| T1 | T1 | C | Creativity Rating | high CSE vs low CSE | post-test | supporting |  |  |  |  | -0.019 * | 0.009 |  | Table 3, panel Index of Moderated Mediation, col B, row Difference (High - Low) |
| T1 | C |  | Creativity Rating | At MOD = -1 SD | post-test | reference | ✓ |  | 2.99 |  |  |  |  | Table 3, panel Conditional Indirect Effects, col B, row At MOD = -1 SD |
| T1 | T1 | C | Creativity Rating | At MOD = -1 SD | post-test | main | ✓ |  |  |  | 0.040 * | 0.017 |  | Table 3, panel Conditional Indirect Effects, col B, row At MOD = -1 SD |
| T1 | C |  | Creativity Rating | At MOD = Mean | post-test | reference | ✓ |  | 2.99 |  |  |  |  | Table 3, panel Conditional Indirect Effects, col B, row At MOD = Mean |
| T1 | T1 | C | Creativity Rating | At MOD = Mean | post-test | main | ✓ |  |  |  | 0.031 * | 0.013 |  | Table 3, panel Conditional Indirect Effects, col B, row At MOD = Mean |
| T1 | C |  | Creativity Rating | At MOD = +1 SD | post-test | reference | ✓ |  | 2.99 |  |  |  |  | Table 3, panel Conditional Indirect Effects, col B, row At MOD = +1 SD |
| T1 | T1 | C | Creativity Rating | At MOD = +1 SD | post-test | main | ✓ |  |  |  | 0.021 * | 0.01 |  | Table 3, panel Conditional Indirect Effects, col B, row At MOD = +1 SD |

### Checks: 2 failing, 44 warnings

- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 3.19 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 3.19 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 150 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 300 is on the cited page but not in the quote
- **warn** `estimates[E1_est3]` number_not_in_source_row: mean_ref = 2.99 is not in the cited row “Condition” nor its SE row
- **warn** `estimates[E4_est1]` number_not_in_source_row: mean_ref = 2.99 is not in the cited row “Condition × MOD” nor its SE row
- **warn** `estimates[E4_est2]` number_not_in_source_row: mean_ref = 2.99 is not in the cited row “Index” nor its SE row
- **warn** `estimates[E4_est3]` number_not_in_source_row: mean_ref = 2.99 is not in the cited row “Difference (High - Low)” nor its SE row
- **warn** `estimates[E5_est1]` number_not_in_source_row: mean_ref = 2.99 is not in the cited row “At MOD = -1 SD” nor its SE row
- **warn** `estimates[E6_est1]` number_not_in_source_row: mean_ref = 2.99 is not in the cited row “At MOD = Mean” nor its SE row
- **warn** `estimates[E7_est1]` number_not_in_source_row: mean_ref = 2.99 is not in the cited row “At MOD = +1 SD” nor its SE row
- **info** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Creative self -efficacy (MOD)” of Table 3 Outcome: Ideation (M2) carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[4]` exhibit_row_unreferenced: row “Baseline ideation (M1)” of Table 3 Outcome: Ideation (M2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[5]` exhibit_row_unreferenced: row “Age” of Table 3 Outcome: Ideation (M2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[6]` exhibit_row_unreferenced: row “Race” of Table 3 Outcome: Ideation (M2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[7]` exhibit_row_unreferenced: row “Gender” of Table 3 Outcome: Ideation (M2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[8]` exhibit_row_unreferenced: row “Work experience” of Table 3 Outcome: Ideation (M2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[9]` exhibit_row_unreferenced: row “Tenure” of Table 3 Outcome: Ideation (M2) carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[1].rows[2]` exhibit_row_unreferenced: row “Ideation (M2)” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[1].rows[3]` exhibit_row_unreferenced: row “Creative self -efficacy (MOD)” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[1].rows[5]` exhibit_row_unreferenced: row “Baseline creativity (Y1)” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[1].rows[6]` exhibit_row_unreferenced: row “Age” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[1].rows[7]` exhibit_row_unreferenced: row “Race” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[1].rows[8]` exhibit_row_unreferenced: row “Gender” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[1].rows[9]` exhibit_row_unreferenced: row “Work experience” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[1].rows[10]` exhibit_row_unreferenced: row “Tenure” of Table 3 Outcome: Creativity Rating (Y2) carries coefficients but no estimate cites it
- **warn** `estimates[E3_est1]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 3.11
- **warn** `estimates[E4_est1]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 3.12
- **warn** `estimates[E4_est3]` ci_se_inconsistent: (ci_high − ci_low)/(2·se) = 2.50
- **info** `estimates[E1_est1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E1_est2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E1_est3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E2_est1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E2_est1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E4_est1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 2 of 2
- estimands: 7 in both runs, 0 only here, 0 only in r2
- estimates: 11 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
