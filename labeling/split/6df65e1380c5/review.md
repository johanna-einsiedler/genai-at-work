# Split extraction, a trial — How and for whom using generative AI affects creativity: A field experiment. (6df65e1380c5)

Four passes run 2026-11-17 23:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 119,837 input and 64,360 output tokens, about $1.01. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | General work and creative problem solving task | Employees continued their regular work over a one-week period while their general creativity was rated by supervisors, and at the end of the week they completed a survey question proposing solutions for employee privacy protection, which was evaluated by external raters. | Nonmanagerial employees at a technology consulting firm in China | p. 4 ✓ “All nonmanagerial employees, except those experimenting with ChatGPT API service, were invited to participate, yielding a pool of 286 eligible employees across three departments” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control condition | No LLM assistance | Employees assigned to the control group |  |  | p. 4 ✓ “participants were randomly assigned to either the treatment or control group using a random number This document” |
| T1 | T1 |  |  | LLM assistance condition | ChatGPT accounts with usage examples | Employees assigned to the experimental group |  |  | p. 5 ✓ “Employees in the treatment group received ChatGPT accounts with usage examples and were instructed that the accounts were for personal use only” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Cognitive job resources | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-report survey scale | p. 5 ✓ “We measured cognitive job resources using the scale from de Jonge et al. (2012).” |
| O2 | Creativity (supervisor rating) | 1-5 scale | up | performance | rating | productivity_quality | worker | Supervisor ratings using a survey scale | p. 5 ✓ “employees’ direct supervisors rated their general creative performance over the week using Zhou and George’s (2001) creativity scale.” |
| O3 | Novelty (external raters' rating) | 1-5 scale | up | performance | rating | productivity_quality | output | Evaluation by independent external raters | p. 5 ✓ “the raters independently evaluated the novelty and usefulness of each response” |
| O4 | Usefulness (external raters' rating) | 1-5 scale | up | performance | rating | productivity_quality | output | Evaluation by independent external raters | p. 5 ✓ “the raters independently evaluated the novelty and usefulness of each response” |
| O5 | ChatGPT usage frequency | 1-5 scale | neutral | behaviour |  | adoption_usage | worker | Self-report survey scale | p. 5 ✓ “we collected self-reported data on ChatGPT usage (0 = no, 1 = yes) and usage frequency (1 = never, 5 = very often).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In T1, T1 versus C on Cognitive job resources, for the full sample. | p. 5 ✓ “In support of H1, LLM assistance increased cognitive job resources (Table 3 Model 1: γ = 0.66, SE = 0.10, p < .001).” |
| E2 | T1 | T1 vs C | O1 | Interaction: High vs Low metacognitive strategies |  | interaction |  | Table 3 | In T1, T1 versus C on Cognitive job resources, for the interaction between high and low metacognitive strategies. | p. 6 ✓ “Supporting this, we found a significant interaction between LLM assistance and metacognitive strategies on cognitive job resources (Table 3 Model 8: γ = 0.62, SE = 0.16, p < .001).” |
| E3 | T1 | T1 vs C | O1 | High metacognitive strategies |  | ai_vs_no_ai |  | Figure 3, Figure 4 | In T1, T1 versus C on Cognitive job resources, for employees with high metacognitive strategies. | p. 6 ✓ “however, when metacognitive strategies were high, this relationship became significant (γ = 1.01, SE = 0.14, p < .001).” |
| E4 | T1 | T1 vs C | O1 | Low metacognitive strategies |  | ai_vs_no_ai |  | Figure 3, Figure 4 | In T1, T1 versus C on Cognitive job resources, for employees with low metacognitive strategies. | p. 6 ✓ “As shown in Figure 3, when metacognitive strategies were low, LLM use did not significantly increase cognitive job resources ( γ = 0.26, SE = 0.14, p = .067)” |
| E5 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In T1, T1 versus C on Creativity (supervisor rating), for the full sample. | p. 5 ✓ “In support of H2, LLM assistance increased creativity (Table 3 Model 2: γ = 0.84, SE = 0.10, p < .001)” |
| E6 | T1 | T1 vs C | O3 | Full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In T1, T1 versus C on Novelty (external raters' rating), for the full sample. | p. 5 ✓ “In support of H2, LLM assistance increased creativity (Table 3 Model 2: γ = 0.84, SE = 0.10, p < .001) and novelty (Table 3 Model 3: γ = 0.25, SE = 0.13, p = .049).” |
| E7 | T1 | T1 vs C | O4 | Full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In T1, T1 versus C on Usefulness (external raters' rating), for the full sample. | p. 5 ✓ “Although the effect on usefulness was not significant with controls ( Table 3 Model 4: γ = 0.17, SE = 0.11, p = .136), it was significant without controls” |
| E8 | T1 | T1 vs C | O5 | Full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on ChatGPT usage frequency, for the full sample. | p. 5 ✓ “All participants in the experimental group reported usage (Mfrequency = 4.14, SD = 0.81), while none in the control group reported any usage (Mfrequency = 1, SD = 0).” |

## b. The exhibits as printed

### Table 1 (p. 6) — Descriptive Statistics and Correlations of Main Study Variables

Cells found on the page: 36/36 (table_cells).

| Variable | M | SD | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| 1. LLM assistance condition | 0.50 | 0.50 | — |  |  |  |  |  |
| 2. Cognitive job resources | 3.76 | 0.92 | .42 *** | .91 |  |  |  |  |
| 3. Metacognitive strategies | 4.07 | 0.60 | .08 | .32 *** | .85 |  |  |  |
| 4. Creativity (supervisor rating) | 3.60 | 1.03 | .53 *** | .42*** | .07 | .97 |  |  |
| 5. Novelty (external raters ’ ratings) | 2.94 | 0.97 | .17 ** | .22*** | −.01 | .35 *** | — |  |
| 6. Usefulness (external raters ’ ratings) | 3.01 | 0.86 | .16 * | .27*** | −.03 | .37 *** | .64*** | — |

*Notes:* Note. N = 250. Reliability coefficients (Cronbach’s α) are presented in italics along the diagonal. LLM assistance condition: 0 = control (no LLM assistance), 1 = experimental (with LLM assistance). LLM = large language model.
* p < .05. ** p < .01. *** p < .001.

### Table 2 (p. 7) — Summary Statistics by Conditions

Cells found on the page: 24/24 (table_cells).

| Statistic | Cognitive job resources: Control condition | Cognitive job resources: LLM assistance condition | Creativity (supervisor rating): Control condition | Creativity (supervisor rating): LLM assistance condition | Novelty (external raters’ rating): Control condition | Novelty (external raters’ rating): LLM assistance condition | Usefulness (external raters’ rating): Control condition | Usefulness (external raters’ rating): LLM assistance condition |
|---|---|---|---|---|---|---|---|---|
| M | 3.38 | 4.15 | 3.05 | 4.14 | 2.78 | 3.11 | 2.87 | 3.15 |
| SD | 1.03 | 0.56 | 1.09 | 0.58 | 0.96 | 0.95 | 0.82 | 0.89 |
| p value of t-test | .000 |  | .000 |  | .006 |  | .010 |  |
| Cohen’s d | 0.92 |  | 1.25 |  | 0.35 |  | 0.33 |  |

*Notes:* Note. LLM = large language model.

### Table 3 (p. 9) — Multilevel Regressions for Hypothesis Testing

Cells found on the page: 60/60 (table_cells).

| Variable | Model 1: Cognitive job resources | Model 2: Creativity (supervisor rating) | Model 3: Novelty (external raters’ rating) | Model 4: Usefulness (external raters’ rating) | Model 5: Creativity (supervisor rating) | Model 6: Novelty (external raters’ rating) | Model 7: Usefulness (external raters’ rating) | Model 8: Cognitive job resources | Model 9: Creativity (supervisor rating) | Model 10: Novelty (external raters’ rating) | Model 11: Usefulness (external raters’ rating) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Intercept | 3.43*** (0.07) | 3.17 *** (0.08) | 2.82 *** (0.09) | 2.93 *** (0.08) | 2.47 *** (0.22) | 2.22 *** (0.27) | 2.16 *** (0.24) | 3.43 *** (0.07) | 2.40 *** (0.23) | 2.27 *** (0.28) | 2.17 *** (0.24) |
| LLM assistance condition | 0.66*** (0.10) | 0.84 *** (0.10) | 0.25 * (0.13) | 0.17 (0.11) | 0.71*** (0.11) | 0.13 (0.13) | 0.02 (0.12) | 0.63 *** (0.10) | 0.70 *** (0.11) | 0.13 (0.13) | 0.02 (0.12) |
| Cognitive job resources |  |  |  |  | 0.21** (0.06) | 0.17 * (0.08) | 0.22 ** (0.07) |  | 0.23 *** (0.06) | 0.16 * (0.08) | 0.22 ** (0.07) |
| Metacognitive strategies |  |  |  |  |  |  |  | 0.05 (0.15) | 0.01 (0.15) | −0.51** (0.19) | −0.43** (0.16) |
| LLM Assistance Condition × Metacognitive Strategies |  |  |  |  |  |  |  | 0.62*** (0.16) | −0.17 (0.17) | 0.45 * (0.21) | 0.32 (0.18) |
| Heuristic task characteristics: Unclear means | 0.13 (0.11) | −0.01 (0.11) | −0.01 (0.13) | 0.15 (0.12) | −0.03 (0.10) | −0.04 (0.13) | 0.12 (0.12) | 0.11 (0.11) | −0.03 (0.10) | −0.02 (0.13) | 0.14 (0.11) |
| Heuristic task characteristics: Unclear ends | 0.01 (0.10) | −0.02 (0.10) | 0.01 (0.12) | −0.17 (0.11) | −0.02 (0.10) | 0.01 (0.12) | −0.17 (0.11) | 0.03 (0.10) | −0.02 (0.10) | 0.00 (0.12) | −0.18 (0.11) |
| Past job performance | 0.01 (0.02) | 0.02 (0.02) | 0.02 (0.02) | 0.02 (0.02) | 0.01 (0.01) | 0.02 (0.02) | 0.02 (0.02) | 0.01 (0.01) | 0.01 (0.01) | 0.03 (0.02) | 0.02 (0.02) |
| Job insecurity | −0.02 (0.06) | 0.01 (0.06) | 0.02 (0.07) | 0.04 (0.06) | 0.01 (0.05) | 0.02 (0.07) | 0.05 (0.06) | 0.01 (0.06) | 0.01 (0.06) | −0.00 (0.07) | 0.02 (0.06) |
| Creative self-efficacy | 0.09 (0.06) | 0.50 *** (0.06) | 0.13 (0.08) | 0.16 * (0.07) | 0.48 *** (0.06) | 0.12 (0.08) | 0.14 * (0.07) | 0.11 (0.06) | 0.47 *** (0.06) | 0.13 (0.08) | 0.15 * (0.07) |
| Intrinsic motivation | 0.27*** (0.07) | 0.00 (0.07) | 0.04 (0.09) | 0.02 (0.08) | −0.05 (0.07) | −0.01 (0.09) | −0.04 (0.08) | 0.12 (0.10) | −0.03 (0.10) | 0.20 (0.13) | 0.15 (0.11) |
| Variance (Level 3 intercept) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) | 0.00 (0.00) |
| Variance (Level 2 intercept) | 0.00 (0.02) | 0.04 (0.03) | 0.00 (0.02) | 0.00 (0.00) | 0.03 (0.03) | 0.00 (0.02) | 0.00 (0.00) | 0.01 (0.02) | 0.03 (0.04) | 0.00 (0.00) | 0.00 (0.00) |
| Variance (Level 1 residual) | 0.60 (0.06) | 0.56 (0.05) | 0.88 (0.08) | 0.69 (0.07) | 0.53 (0.05) | 0.87 (0.08) | 0.66 (0.06) | 0.55 (0.05) | 0.53 (0.05) | 0.84 (0.08) | 0.64 (0.06) |
| Pseudo R2 | 0.14 | 0.22 | 0.02 | 0.01 | 0.04 | 0.02 | 0.04 | 0.06 | 0.05 | 0.02 | 0.04 |

*Notes:* Note. N = 250. Standard errors are presented in parentheses. LLM assistance condition: 0 = control (no LLM assistance), 1 = experimental (with LLM assistance). All continuous variables are mean centered. Values in presented in bold are relevant to hypothesis testing. LLM = large language model.
* p < .05. ** p < .01. *** p < .001.

### Figure 1 (p. 2) — Conceptual Model

Shows the conceptual model linking LLM assistance, cognitive job resources, creativity, and metacognitive strategies.

### Figure 2 (p. 8) — Mean Levels of Cognitive Job Resources and Creativity (Rated by Supervisor and External Raters) Across Experimental Conditions

Bar charts showing the mean levels of Cognitive Job Resources, Creativity, Novelty, and Usefulness with and without LLM, with y-axes ranging from 1 to 5.

| label | value |
|---|---|
| Cognitive Job Resources y-axis | 1 |
| Cognitive Job Resources y-axis | 2 |
| Cognitive Job Resources y-axis | 3 |
| Cognitive Job Resources y-axis | 4 |
| Cognitive Job Resources y-axis | 5 |
| Creativity (Supervisor Rating) y-axis | 1 |
| Creativity (Supervisor Rating) y-axis | 2 |
| Creativity (Supervisor Rating) y-axis | 3 |
| Creativity (Supervisor Rating) y-axis | 4 |
| Creativity (Supervisor Rating) y-axis | 5 |
| Novelty (External Evaluator Rating) y-axis | 1 |
| Novelty (External Evaluator Rating) y-axis | 2 |
| Novelty (External Evaluator Rating) y-axis | 3 |
| Novelty (External Evaluator Rating) y-axis | 4 |
| Novelty (External Evaluator Rating) y-axis | 5 |
| Usefulness (External Evaluator Rating) y-axis | 1 |
| Usefulness (External Evaluator Rating) y-axis | 2 |
| Usefulness (External Evaluator Rating) y-axis | 3 |
| Usefulness (External Evaluator Rating) y-axis | 4 |
| Usefulness (External Evaluator Rating) y-axis | 5 |

Numbers found on the page: 20/20.

### Figure 3 (p. 10) — The Moderating Patterns of Metacognitive Strategies: Simple Slopes

Line chart showing simple slopes for low and high metacognitive strategies, plotting cognitive job resources against experimental conditions.

| label | value |
|---|---|
| y-axis | 2 |
| y-axis | 3 |
| y-axis | 4 |
| y-axis | 5 |
| Low Metacognitive Strategies r | 0.26 |
| Low Metacognitive Strategies p | .067 |
| High Metacognitive Strategies r | 1.01 |
| High Metacognitive Strategies p | < .001 |

Numbers found on the page: 8/8.

### Figure 4 (p. 10) — The Moderating Patterns of Metacognitive Strategies: Regions of Significance Using the Johnson–Neyman Technique

Plot of the simple slope of the experimental condition on cognitive job resources across mean-centered metacognitive strategies, with a region of significance boundary at -0.58.

| label | value |
|---|---|
| x-axis | -2.0 |
| x-axis | -1.5 |
| x-axis | -1.0 |
| x-axis | -0.5 |
| x-axis | 0.0 |
| x-axis | 0.5 |
| x-axis | 1.0 |
| y-axis | -1.0 |
| y-axis | -0.5 |
| y-axis | 0.0 |
| y-axis | 0.5 |
| y-axis | 1.0 |
| y-axis | 1.5 |
| Lower bound | -2.23 |
| Upper bound | -0.58 |

Numbers found on the page: 15/15.

### Numbers stated in the text

- p. 1 ✓ “However, a large-scale, nationally representative survey conducted by Gallup found that only 26% of employees using LLM tools report improved creativity (Den Houter, 2024).” — percentage of employees reporting improved creativity
- p. 4 ✓ “All nonmanagerial employees, except those experimenting with ChatGPT API service, were invited to participate, yielding a pool of 286 eligible employees across three departments: technology, sales/consulting, and administration.” — initial eligible employee pool
- p. 4 ✓ “Participants were informed that the study concerned work and work-related behaviors and that they would receive ¥100 as a token of appreciation for completing two surveys.” — compensation for participation
- p. 4 ✓ “Due to business travel and illnesses, 36 employees did not participate, resulting in a final sample of 250 employees.” — final sample size and dropouts
- p. 4 ✓ “Among them, 64.8% were male, with an average age of 29.59 years (SD = 4.37); 66.4% held a bachelor’s degree, 32.4% a master’s degree, and 1.2% a doctoral degree.” — demographics of the sample
- p. 5 ✓ “All participants in the experimental group reported usage (Mfrequency = 4.14, SD = 0.81), while none in the control group reported any usage (Mfrequency = 1, SD = 0).” — ChatGPT usage frequency
- p. 5 ✓ “We also obtained usage logs, which tracked the number of times participants in the experimental group used their ChatGPT accounts (M = 33.72, SD = 8.17) and confirmed that all employees in the experimental group used ChatGPT.” — ChatGPT usage log counts
- p. 5 ✓ “They were instructed to provide detailed responses of at least 70 Chinese characters.” — minimum response length
- p. 5 ✓ “Interrater reliability was good (ICC novelty = .78; ICCusefulness = .69).” — interrater reliability for novelty and usefulness
- p. 5 ✓ “Importantly, supervisor ratings and external rater ratings were significantly correlated (novelty: r = .35, p < .001; usefulness: r = .37, p < .001), reinforcing the validity of our creativity measures.” — correlation between supervisor and external ratings
- p. 5 ✓ “In support of H1, LLM assistance increased cognitive job resources (Table 3 Model 1: γ = 0.66, SE = 0.10, p < .001).” — effect of LLM on cognitive job resources
- p. 5 ✓ “In support of H2, LLM assistance increased creativity (Table 3 Model 2: γ = 0.84, SE = 0.10, p < .001) and novelty (Table 3 Model 3: γ = 0.25, SE = 0.13, p = .049).” — effect of LLM on creativity and novelty
- p. 5 ✓ “Although the effect on usefulness was not significant with controls (Table 3 Model 4: γ = 0.17, SE = 0.11, p = .136), it was significant without controls (Supplemental Table S5 Model 4: γ = 0.28, SE = 0.11, p = .009).” — effect of LLM on usefulness
- p. 5 ✓ “Both the independent-samples t tests (Table 2; p values ranging from .010 to <.001) and the multilevel analyses without control variables (Supplemental Materials S4; p values ranging from .006 to <.001) find a consistent treatment effect across all three creativity measures (i.e., supervisor-rated creativity, external-rater-rated novelty, and external-rater-rated usefulness).” — robustness of treatment effects on creativity measures
- p. 6 ✓ “As depicted in Table 3, LLM assistance increased cognitive job resources (Model 1: γ = 0.66, SE = 0.10, p < .001), which were positively related to creativity (Model 5: γ = 0.21, SE = 0.06, p = .001), novelty (Model 6: γ = 0.17, SE = 0.08, p = .021), and usefulness (Model 7: γ = 0.22, SE = 0.07, p = .001).” — mediation paths
- p. 6 ✓ “Results supported significant mediation effects: for creativity (indirect effect = 0.14, 95% CI [0.052, 0.236]), novelty (indirect effect = 0.12, 95% CI [0.018, 0.228]), and usefulness (indirect effect = 0.15, 95% CI [0.060, 0.252]).” — indirect effects of LLM via cognitive job resources
- p. 6 ✓ “Supporting this, we found a significant interaction between LLM assistance and metacognitive strategies on cognitive job resources (Table 3 Model 8: γ= 0.62, SE = 0.16, p < .001).” — interaction effect on cognitive job resources
- p. 6 ✓ “As shown in Figure 3, when metacognitive strategies were low, LLM use did not significantly increase cognitive job resources (γ = 0.26, SE = 0.14, p = .067); however, when metacognitive strategies were high, this relationship became significant (γ = 1.01, SE = 0.14, p < .001).” — simple slopes for low vs high metacognitive strategies
- p. 6 ✓ “As shown in Figure 4, the simple slopes became significant when mean-centered metacognitive strategies were ≥−0.58, indicating that employees at or above this threshold benefited from LLM use.” — region of significance threshold
- p. 6 ✓ “As hypothesized, metacognitive strategies moderated the relationship between LLM assistance and cognitive job resources (Model 8: γ = 0.62, SE = 0.16, p < .001), which were in turn related to creativity (Model 9: γ = 0.23, SE = 0.06, p < .001), novelty (Model 10: γ = 0.16, SE = 0.08, p = .041), and usefulness (Model 11: γ= 0.22, SE = 0.07, p = .001).” — moderated mediation paths
- p. 6 ✓ “When metacognitive strategies were high, the indirect effects were significant for creativity (0.23, 95% CI [0.099, 0.375]), novelty (0.16, 95% CI [0.008, 0.328]), and usefulness (0.22, 95% CI [0.083, 0.376]).” — conditional indirect effects at high metacognition
- p. 6 ✓ “When metacognitive strategies were low, the effects were nonsignificant: creativity (0.06, 95% CI [−0.005, 0.142]), novelty (0.04, 95% CI [−0.006, 0.118]), and usefulness (0.06, 95% CI [−0.005, 0.142]).” — conditional indirect effects at low metacognition
- p. 6 ✓ “In all cases, the difference between the conditional indirect effects at high versus low levels of metacognitive strategies was statistically significant: creativity (Δ = 0.17, 95% CI [0.057, 0.315]), novelty (Δ = 0.12, 95% CI [0.005, 0.267]), and usefulness (Δ = 0.16, 95% CI [0.050, 0.314]).” — index of moderated mediation
- p. 8 ✓ “For instance, P. Chen et al. (2020) developed a brief online exercise using anecdotes and research findings to enhance metacognitive strategies, while Keith and Frese (2005) showed that a 2.5-hr training combining metacognitive instruction and error management significantly improved these abilities.” — training duration in prior research

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Cognitive job resources, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 3, col Model 1: Cognitive job resources, row LLM assistance condition | Multilevel regression for main effects |  |  |  |  |  |  | 250 | 0.66*** | 0.66 | regression_coefficient |  | 0.1 |  |  | <.001 |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10)” | p. 5 ✓ “In support of H1, LLM assistance increased cognitive job resources (Table 3 Model 1: γ = 0.66, SE = 0.10, p < .001).” |
| est_2 | supporting | Table 2, col Cognitive job resources, row Cohen’s d | Independent-samples t-test |  | 3.38 | 1.03 |  | 4.15 | 0.56 | 250 | 0.92 | 0.92 | standardized_difference |  |  |  | 0.0 | .000 |  |  | p. 7 ✓ “Cohen’s d \| 0.92” |  |
| est_3 | robustness | Table 3, col Model 8: Cognitive job resources, row LLM assistance condition | Multilevel regression with interaction term |  |  |  |  |  |  | 250 | 0.63 *** | 0.63 | regression_coefficient |  | 0.1 |  |  | *** |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10” |  |

*Why est_1 is the main estimate:* Referred to in text as the main test of Hypothesis 1.

### E2 — In T1, T1 versus C on Cognitive job resources, for the interaction between high and low metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, col Model 8: Cognitive job resources, row LLM Assistance Condition × Metacognitive Strategies | Multilevel regression interaction term |  |  |  |  |  |  | 250 | 0.62*** | 0.62 | interaction |  | 0.16 |  |  | < .001 |  |  | p. 9 ✓ “LLM Assistance Condition × Metacognitive Strategies 0.62*** (0.16)” | p. 6 ✓ “Supporting this, we found a significant interaction between LLM assistance and metacognitive strategies on cognitive job resources (Table 3 Model 8: γ= 0.62, SE = 0.16, p < .001).” |

*Why est_4 is the main estimate:* Main test for the interaction hypothesis.

### E3 — In T1, T1 versus C on Cognitive job resources, for employees with high metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Figure 3, row High Metacognitive Strategies | Simple slope at 1 SD above the mean of metacognitive strategies |  |  |  |  |  |  |  | 1.01 | 1.01 | regression_coefficient |  | 0.14 |  |  | < .001 |  |  | p. 10 ✓ “High Metacognitive Strategies r: 1.01 p: < .001” | p. 6 ✓ “however, when metacognitive strategies were high, this relationship became significant (γ = 1.01, SE = 0.14, p < .001).” |

*Why est_5 is the main estimate:* Simple slope analysis for the interaction.

### E4 — In T1, T1 versus C on Cognitive job resources, for employees with low metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Figure 3, row Low Metacognitive Strategies | Simple slope at 1 SD below the mean of metacognitive strategies |  |  |  |  |  |  |  | 0.26 | 0.26 | regression_coefficient |  | 0.14 |  | 0.067 | .067 |  |  | p. 10 ✓ “Low Metacognitive Strategies r: 0.26 p: .067” | p. 6 ✓ “As shown in Figure 3, when metacognitive strategies were low, LLM use did not significantly increase cognitive job resources (γ = 0.26, SE = 0.14, p = .067)” |

*Why est_6 is the main estimate:* Simple slope analysis for the interaction.

### E5 — In T1, T1 versus C on Creativity (supervisor rating), for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, col Model 2: Creativity (supervisor rating), row LLM assistance condition | Multilevel regression for main effects |  |  |  |  |  |  | 250 | 0.84 *** | 0.84 | regression_coefficient |  | 0.1 |  |  | < .001 |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10) 0.84 *** (0.10” | p. 5 ✓ “In support of H2, LLM assistance increased creativity (Table 3 Model 2: γ = 0.84, SE = 0.10, p < .001)” |
| est_8 | supporting | Table 2, col Creativity (supervisor rating), row Cohen’s d | Independent-samples t-test |  | 3.05 | 1.09 |  | 4.14 | 0.58 | 250 | 1.25 | 1.25 | standardized_difference |  |  |  | 0.0 | .000 |  |  | p. 7 ✓ “Cohen’s d \| ... \| 1.25” |  |
| est_9 | robustness | Table 3, col Model 5: Creativity (supervisor rating), row LLM assistance condition | Multilevel regression with mediator |  |  |  |  |  |  | 250 | 0.71*** | 0.71 | regression_coefficient |  | 0.11 |  |  | *** |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10) 0.84 *** (0.10” |  |
| est_10 | robustness | Table 3, col Model 9: Creativity (supervisor rating), row LLM assistance condition | Multilevel regression with mediator and interaction term |  |  |  |  |  |  | 250 | 0.70 *** | 0.7 | regression_coefficient |  | 0.11 |  |  | *** |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10) 0.84 *** (0.10” |  |

*Why est_7 is the main estimate:* Referred to in text as the main test of Hypothesis 2.

### E6 — In T1, T1 versus C on Novelty (external raters' rating), for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 3, col Model 3: Novelty (external raters’ rating), row LLM assistance condition | Multilevel regression for main effects |  |  |  |  |  |  | 250 | 0.25 * | 0.25 | regression_coefficient |  | 0.13 |  | 0.049 | .049 |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10” | p. 5 ✓ “and novelty (Table 3 Model 3: γ = 0.25, SE = 0.13, p = .049).” |
| est_12 | supporting | Table 2, col Novelty (external raters’ rating), row Cohen’s d | Independent-samples t-test |  | 2.78 | 0.96 |  | 3.11 | 0.95 | 250 | 0.35 | 0.35 | standardized_difference |  |  |  | 0.006 | .006 |  |  | p. 7 ✓ “Cohen’s d \| ... \| 0.35” |  |
| est_13 | robustness | Table 3, col Model 6: Novelty (external raters’ rating), row LLM assistance condition | Multilevel regression with mediator |  |  |  |  |  |  | 250 | 0.13 | 0.13 | regression_coefficient |  | 0.13 |  |  |  |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10” |  |
| est_14 | robustness | Table 3, col Model 10: Novelty (external raters’ rating), row LLM assistance condition | Multilevel regression with mediator and interaction term |  |  |  |  |  |  | 250 | 0.13 | 0.13 | regression_coefficient |  | 0.13 |  |  |  |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10” |  |

*Why est_11 is the main estimate:* Referred to in text as testing H2 for novelty.

### E7 — In T1, T1 versus C on Usefulness (external raters' rating), for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 3, col Model 4: Usefulness (external raters’ rating), row LLM assistance condition | Multilevel regression for main effects |  |  |  |  |  |  | 250 | 0.17 | 0.17 | regression_coefficient |  | 0.11 |  | 0.136 | .136 |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10) 0.84 *** (0.10” | p. 5 ✓ “Although the effect on usefulness was not significant with controls (Table 3 Model 4: γ = 0.17, SE = 0.11, p = .136)” |
| est_16 | supporting | Table 2, col Usefulness (external raters’ rating), row Cohen’s d | Independent-samples t-test |  | 2.87 | 0.82 |  | 3.15 | 0.89 | 250 | 0.33 | 0.33 | standardized_difference |  |  |  | 0.01 | .010 |  |  | p. 7 ✓ “Cohen’s d \| ... \| 0.33” |  |
| est_17 | robustness | Table 3, col Model 7: Usefulness (external raters’ rating), row LLM assistance condition | Multilevel regression with mediator |  |  |  |  |  |  | 250 | 0.02 | 0.02 | regression_coefficient |  | 0.12 |  |  |  |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10” |  |
| est_18 | robustness | Table 3, col Model 11: Usefulness (external raters’ rating), row LLM assistance condition | Multilevel regression with mediator and interaction term |  |  |  |  |  |  | 250 | 0.02 | 0.02 | regression_coefficient |  | 0.12 |  |  |  |  |  | p. 9 ✓ “LLM assistance condition 0.66*** (0.10” |  |

*Why est_15 is the main estimate:* Referred to in text as main model testing H2 for usefulness.

### E8 — In T1, T1 versus C on ChatGPT usage frequency, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Means and SDs for ChatGPT usage frequency by condition |  | 1.0 | 0.0 |  | 4.14 | 0.81 |  |  |  | mean_difference | score |  |  |  |  |  |  | p. 5 ✓ “All participants in the experimental group reported usage (Mfrequency = 4.14, SD = 0.81), while none in the control group reported any usage (Mfrequency = 1, SD = 0).” |  |

*Why est_19 is the main estimate:* Only estimate of ChatGPT usage frequency.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Model 9, row 'LLM Assistance Condition × Metacognitive Strategies': Interaction of LLM and Metacognitive Strategies on Creativity
- Table 3, Model 10, row 'LLM Assistance Condition × Metacognitive Strategies': Interaction of LLM and Metacognitive Strategies on Novelty
- Table 3, Model 11, row 'LLM Assistance Condition × Metacognitive Strategies': Interaction of LLM and Metacognitive Strategies on Usefulness

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 8 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 8 |
| sample_size | 250 (p. 4 ✓) |
| preregistered | "no" (p. 4 ✓) |
| incentivized | "no" (p. 4 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "General work and creative problem solving task" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The task includes both the employees' general work over the week evaluated by supervisors and a specific survey question on privacy protection evaluated by external raters." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "control group" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No LLM assistance" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "LLM assistance condition" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "treatment group" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "ChatGPT accounts with usage examples" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 27 result row(s) (8 reference-arm rows, 16 marked main). Quotes found: 88/88.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Cognitive job resources | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 1: Cognitive job resources, row LLM assistance condition |
| T1 | T1 | C | Cognitive job resources | Full sample |  | main | ✓ |  |  |  | 0.66*** | 0.1 | <.001 | Table 3, col Model 1: Cognitive job resources, row LLM assistance condition |
| T1 | T1 | C | Cognitive job resources | Full sample |  | supporting |  |  | 4.15 | 0.56 | 0.92 |  | 0.0 | Table 2, col Cognitive job resources, row Cohen’s d |
| T1 | T1 | C | Cognitive job resources | Full sample |  | robustness |  |  |  |  | 0.63 *** | 0.1 | *** | Table 3, col Model 8: Cognitive job resources, row LLM assistance condition |
| T1 | C |  | Cognitive job resources | Interaction: High vs Low metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 8: Cognitive job resources, row LLM Assistance Condition × Metacognitive Strategies |
| T1 | T1 | C | Cognitive job resources | Interaction: High vs Low metacognitive strategies |  | main | ✓ |  |  |  | 0.62*** | 0.16 | < .001 | Table 3, col Model 8: Cognitive job resources, row LLM Assistance Condition × Metacognitive Strategies |
| T1 | C |  | Cognitive job resources | High metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Figure 3, row High Metacognitive Strategies |
| T1 | T1 | C | Cognitive job resources | High metacognitive strategies |  | main | ✓ |  |  |  | 1.01 | 0.14 | < .001 | Figure 3, row High Metacognitive Strategies |
| T1 | C |  | Cognitive job resources | Low metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Figure 3, row Low Metacognitive Strategies |
| T1 | T1 | C | Cognitive job resources | Low metacognitive strategies |  | main | ✓ |  |  |  | 0.26 | 0.14 | 0.067 | Figure 3, row Low Metacognitive Strategies |
| T1 | C |  | Creativity (supervisor rating) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 2: Creativity (supervisor rating), row LLM assistance condition |
| T1 | T1 | C | Creativity (supervisor rating) | Full sample |  | main | ✓ |  |  |  | 0.84 *** | 0.1 | < .001 | Table 3, col Model 2: Creativity (supervisor rating), row LLM assistance condition |
| T1 | T1 | C | Creativity (supervisor rating) | Full sample |  | supporting |  |  | 4.14 | 0.58 | 1.25 |  | 0.0 | Table 2, col Creativity (supervisor rating), row Cohen’s d |
| T1 | T1 | C | Creativity (supervisor rating) | Full sample |  | robustness |  |  |  |  | 0.71*** | 0.11 | *** | Table 3, col Model 5: Creativity (supervisor rating), row LLM assistance condition |
| T1 | T1 | C | Creativity (supervisor rating) | Full sample |  | robustness |  |  |  |  | 0.70 *** | 0.11 | *** | Table 3, col Model 9: Creativity (supervisor rating), row LLM assistance condition |
| T1 | C |  | Novelty (external raters' rating) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 3: Novelty (external raters’ rating), row LLM assistance condition |
| T1 | T1 | C | Novelty (external raters' rating) | Full sample |  | main | ✓ |  |  |  | 0.25 * | 0.13 | 0.049 | Table 3, col Model 3: Novelty (external raters’ rating), row LLM assistance condition |
| T1 | T1 | C | Novelty (external raters' rating) | Full sample |  | supporting |  |  | 3.11 | 0.95 | 0.35 |  | 0.006 | Table 2, col Novelty (external raters’ rating), row Cohen’s d |
| T1 | T1 | C | Novelty (external raters' rating) | Full sample |  | robustness |  |  |  |  | 0.13 | 0.13 |  | Table 3, col Model 6: Novelty (external raters’ rating), row LLM assistance condition |
| T1 | T1 | C | Novelty (external raters' rating) | Full sample |  | robustness |  |  |  |  | 0.13 | 0.13 |  | Table 3, col Model 10: Novelty (external raters’ rating), row LLM assistance condition |
| T1 | C |  | Usefulness (external raters' rating) | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 4: Usefulness (external raters’ rating), row LLM assistance condition |
| T1 | T1 | C | Usefulness (external raters' rating) | Full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 | 0.136 | Table 3, col Model 4: Usefulness (external raters’ rating), row LLM assistance condition |
| T1 | T1 | C | Usefulness (external raters' rating) | Full sample |  | supporting |  |  | 3.15 | 0.89 | 0.33 |  | 0.01 | Table 2, col Usefulness (external raters’ rating), row Cohen’s d |
| T1 | T1 | C | Usefulness (external raters' rating) | Full sample |  | robustness |  |  |  |  | 0.02 | 0.12 |  | Table 3, col Model 7: Usefulness (external raters’ rating), row LLM assistance condition |
| T1 | T1 | C | Usefulness (external raters' rating) | Full sample |  | robustness |  |  |  |  | 0.02 | 0.12 |  | Table 3, col Model 11: Usefulness (external raters’ rating), row LLM assistance condition |
| T1 | C |  | ChatGPT usage frequency | Full sample |  | reference | ✓ |  | 1.0 | 0.0 |  |  |  | text |
| T1 | T1 | C | ChatGPT usage frequency | Full sample |  | main | ✓ |  | 4.14 | 0.81 |  |  |  | text |

### Checks: 15 failing, 77 warnings

- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 4.15 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 0.56 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.63 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 4.14 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 0.58 does not appear in its quote
- **fail** `tasks[0].results[13].effect:effect_value` number_not_in_quote: effect_value = 0.71 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = 0.7 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 3.11 does not appear in its quote
- **fail** `tasks[0].results[17].stats:sd` number_not_in_quote: sd = 0.95 does not appear in its quote
- **fail** `tasks[0].results[18].effect:effect_value` number_not_in_quote: effect_value = 0.13 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.13 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 3.15 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 0.89 does not appear in its quote
- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = 0.02 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = 0.02 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `estimates[est_2]` number_not_in_source_row: mean_ref = 3.38 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: mean_treat = 4.15 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: sd_ref = 1.03 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: sd_treat = 0.56 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_ref = 3.05 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_treat = 4.14 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: sd_ref = 1.09 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: sd_treat = 0.58 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_11]` number_not_in_source_row: p_value = 0.049 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: p_value = 0.006 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: mean_ref = 2.78 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: mean_treat = 3.11 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: sd_ref = 0.96 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: sd_treat = 0.95 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_15]` number_not_in_source_row: p_value = 0.136 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: mean_ref = 2.87 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: mean_treat = 3.15 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: sd_ref = 0.82 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: sd_treat = 0.89 is not in the cited row “Cohen’s d” nor its SE row
- **info** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “M” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “SD” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “p value of t-test” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Cognitive job resources: LLM assistance condition” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Creativity (supervisor rating): LLM assistance condition” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “Novelty (external raters’ rating): LLM assistance condition” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[8]` exhibit_column_unreferenced: column “Usefulness (external raters’ rating): LLM assistance condition” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Cognitive job resources” of Table 3 carries coefficients but no estimate cites it
- **info** `exhibits[Table 3].panels[0].rows[3]` exhibit_row_unreferenced: row “Metacognitive strategies” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[5]` exhibit_row_unreferenced: row “Heuristic task characteristics: Unclear means” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[6]` exhibit_row_unreferenced: row “Heuristic task characteristics: Unclear ends” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[7]` exhibit_row_unreferenced: row “Past job performance” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[8]` exhibit_row_unreferenced: row “Job insecurity” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[9]` exhibit_row_unreferenced: row “Creative self-efficacy” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[10]` exhibit_row_unreferenced: row “Intrinsic motivation” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[11]` exhibit_row_unreferenced: row “Variance (Level 3 intercept)” of Table 3 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 5 of 5
- estimands: 8 in both runs, 0 only here, 0 only in r2
- estimates: 19 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 3/4, arms 16/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `tasks[0].soc_major_group`: '13' by 2 of 3 readings; also not_applicable (1)
