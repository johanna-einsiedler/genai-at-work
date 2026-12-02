# Split extraction, a trial — How and for whom using generative AI affects creativity: A field experiment. (6df65e1380c5)

Four passes run 2026-11-30 23:29 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 41,750 input and 7,671 output tokens, about $0.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Regular consulting work | Employees performed their regular consulting tasks over a week. Outcomes include supervisor ratings of creativity, self-reported cognitive job resources, and ChatGPT usage. | Nonmanagerial employees at a technology consulting firm in China. | p. 4 ✓ “Creativity is highly valued in consulting wherein employees need to generate original ideas and develop customized solutions for diverse clients” |
| T2 | Privacy protection suggestions | Employees provided detailed written responses of at least 70 Chinese characters with suggestions on how to protect employee privacy in the digital workplace, which were externally rated for novelty and usefulness. | Nonmanagerial employees at a technology consulting firm in China. | p. 5 ✓ “employees were asked to respond to the following: "In today’s era of widespread digitalization, companies use numerous digital devices.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Control condition | No LLM assistance. | Nonmanagerial employees at a technology consulting firm. |  |  | p. 5 ✓ “while none in the control group reported any usage” |
| T1 | T1, T2 |  |  | LLM assistance condition | Received ChatGPT accounts with usage examples and were instructed that the accounts were for personal use only. | Nonmanagerial employees at a technology consulting firm. |  |  | p. 5 ✓ “Employees in the treatment group received ChatGPT accounts with usage examples and were instructed that the accounts were for personal use only and not to be shared or discussed with others.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_CJR | Cognitive job resources | 5-point scale | up | subjective |  | secondary_outcome | worker | Self-reported using a multi-item scale. | p. 5 ✓ “We measured cognitive job resources using the scale from de Jonge et al. (2012).” |
| O_CREAT | Creativity | 5-point scale | up | performance | rating | productivity_quality | worker | Rated by employees' direct supervisors using a creativity scale. | p. 5 ✓ “employees’ direct supervisors rated their general creative performance over the week using Zhou and George’s (2001) creativity scale.” |
| O_NOV | Novelty | 5-point scale | up | performance | rating | productivity_quality | output | Independently evaluated by two external raters. | p. 5 ✓ “two external raters independently evaluated employees’ responses to a question on privacy protection in the digital workplace.” |
| O_USE | Usefulness | 5-point scale | up | performance | rating | productivity_quality | output | Independently evaluated by two external raters. | p. 5 ✓ “Following the consensual assessment technique (Amabile, 1982), the raters independently evaluated the novelty and usefulness of each response (1 = least, 5 = most; Lu et al., 2017).” |
| O_USE_BIN | ChatGPT usage | indicator | neutral | behaviour |  | adoption_usage | worker | Self-reported binary indicator. | p. 5 ✓ “we collected self-reported data on ChatGPT usage (0 = no, 1 = yes) and usage frequency” |
| O_USE_FREQ | ChatGPT usage frequency | 5-point scale | neutral | behaviour |  | adoption_usage | worker | Self-reported frequency score. | p. 5 ✓ “usage frequency (1 = never, 5 = very often).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_CJR_FULL | T1 | T1 vs C | O_CJR | full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources. | p. 5 ✓ “In support of H1, LLM assistance increased cognitive job resources” |
| E_CREAT_FULL | T1 | T1 vs C | O_CREAT | full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In Regular consulting work, LLM assistance condition versus Control condition on Creativity. | p. 5 ✓ “In support of H2, LLM assistance increased creativity” |
| E_NOV_FULL | T2 | T1 vs C | O_NOV | full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty. | p. 5 ✓ “and novelty (Table 3 Model 3: γ = 0.25, SE = 0.13, p = .049).” |
| E_USE_FULL | T2 | T1 vs C | O_USE | full sample |  | ai_vs_no_ai |  | Table 1, Table 2, Table 3, Figure 2 | In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness. | p. 5 ✓ “Although the effect on usefulness was not significant with controls” |
| E_CJR_LOW | T1 | T1 vs C | O_CJR | low metacognitive strategies |  | ai_vs_no_ai |  | Figure 3 | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for low metacognitive strategies. | p. 6 ✓ “when metacognitive strategies were low, LLM use did not significantly increase cognitive job resources” |
| E_CJR_HIGH | T1 | T1 vs C | O_CJR | high metacognitive strategies |  | ai_vs_no_ai |  | Figure 3 | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for high metacognitive strategies. | p. 6 ✓ “however, when metacognitive strategies were high, this relationship became significant” |
| E_CJR_INT | T1 | T1 vs C | O_CJR | high vs low metacognitive strategies |  | interaction |  | Table 3, Figure 4 | In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for high vs low metacognitive strategies. | p. 6 ✓ “we found a significant interaction between LLM assistance and metacognitive strategies on cognitive job resources” |
| E_CREAT_LOW | T1 | T1 vs C | O_CREAT | low metacognitive strategies |  | ai_vs_no_ai |  |  | In Regular consulting work, LLM assistance condition versus Control condition on Creativity, for low metacognitive strategies. | p. 6 ✓ “When metacognitive strategies were low, the effects were nonsignificant: creativity (0.06, 95% CI [−0.005, 0.142]), novelty (0.04, 95% CI [−0.006, 0.118]), and usefulness (0.06, 95% CI [−0.005, 0.142]).” |
| E_CREAT_HIGH | T1 | T1 vs C | O_CREAT | high metacognitive strategies |  | ai_vs_no_ai |  |  | In Regular consulting work, LLM assistance condition versus Control condition on Creativity, for high metacognitive strategies. | p. 6 ✓ “When metacognitive strategies were high, the indirect effects were significant for creativity (0.23, 95% CI [0.099, 0.375]), novelty (0.16, 95% CI [0.008, 0.328]), and usefulness (0.22, 95% CI [0.083, 0.376]).” |
| E_CREAT_INT | T1 | T1 vs C | O_CREAT | high vs low metacognitive strategies |  | interaction |  |  | In Regular consulting work, LLM assistance condition versus Control condition on Creativity, for high vs low metacognitive strategies. | p. 6 ✓ “In all cases, the difference between the conditional indirect effects at high versus low levels of metacognitive strategies was statistically significant: creativity (Δ = 0.17, 95% CI [0.057, 0.315]), novelty (Δ = 0.12, 95% CI [0.005, 0.267]), and usefulness (Δ = 0.16, 95% CI [0.050, 0.314]).” |
| E_NOV_LOW | T2 | T1 vs C | O_NOV | low metacognitive strategies |  | ai_vs_no_ai |  |  | In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty, for low metacognitive strategies. | p. 6 ✓ “When metacognitive strategies were low, the effects were nonsignificant: creativity (0.06, 95% CI [−0.005, 0.142]), novelty (0.04, 95% CI [−0.006, 0.118]), and usefulness (0.06, 95% CI [−0.005, 0.142]).” |
| E_NOV_HIGH | T2 | T1 vs C | O_NOV | high metacognitive strategies |  | ai_vs_no_ai |  |  | In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty, for high metacognitive strategies. | p. 6 ✓ “When metacognitive strategies were high, the indirect effects were significant for creativity (0.23, 95% CI [0.099, 0.375]), novelty (0.16, 95% CI [0.008, 0.328]), and usefulness (0.22, 95% CI [0.083, 0.376]).” |
| E_NOV_INT | T2 | T1 vs C | O_NOV | high vs low metacognitive strategies |  | interaction |  |  | In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty, for high vs low metacognitive strategies. | p. 6 ✓ “In all cases, the difference between the conditional indirect effects at high versus low levels of metacognitive strategies was statistically significant: creativity (Δ = 0.17, 95% CI [0.057, 0.315]), novelty (Δ = 0.12, 95% CI [0.005, 0.267]), and usefulness (Δ = 0.16, 95% CI [0.050, 0.314]).” |
| E_USE_LOW | T2 | T1 vs C | O_USE | low metacognitive strategies |  | ai_vs_no_ai |  |  | In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness, for low metacognitive strategies. | p. 6 ✓ “When metacognitive strategies were low, the effects were nonsignificant: creativity (0.06, 95% CI [−0.005, 0.142]), novelty (0.04, 95% CI [−0.006, 0.118]), and usefulness (0.06, 95% CI [−0.005, 0.142]).” |
| E_USE_HIGH | T2 | T1 vs C | O_USE | high metacognitive strategies |  | ai_vs_no_ai |  |  | In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness, for high metacognitive strategies. | p. 6 ✓ “When metacognitive strategies were high, the indirect effects were significant for creativity (0.23, 95% CI [0.099, 0.375]), novelty (0.16, 95% CI [0.008, 0.328]), and usefulness (0.22, 95% CI [0.083, 0.376]).” |
| E_USE_INT | T2 | T1 vs C | O_USE | high vs low metacognitive strategies |  | interaction |  |  | In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness, for high vs low metacognitive strategies. | p. 6 ✓ “In all cases, the difference between the conditional indirect effects at high versus low levels of metacognitive strategies was statistically significant: creativity (Δ = 0.17, 95% CI [0.057, 0.315]), novelty (Δ = 0.12, 95% CI [0.005, 0.267]), and usefulness (Δ = 0.16, 95% CI [0.050, 0.314]).” |
| E_USE_BIN | T1 | T1 vs C | O_USE_BIN | full sample |  | ai_vs_no_ai |  |  | In Regular consulting work, LLM assistance condition versus Control condition on ChatGPT usage. | p. 5 ✓ “All participants in the experimental group reported usage (Mfrequency = 4.14, SD = 0.81), while none in the control group reported any usage (Mfrequency = 1, SD = 0).” |
| E_USE_FREQ | T1 | T1 vs C | O_USE_FREQ | full sample |  | ai_vs_no_ai |  |  | In Regular consulting work, LLM assistance condition versus Control condition on ChatGPT usage frequency. | p. 5 ✓ “All participants in the experimental group reported usage (Mfrequency = 4.14, SD = 0.81), while none in the control group reported any usage (Mfrequency = 1, SD = 0).” |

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

### E_CJR_FULL — In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_CJR_FULL_1 | supporting | Table 2, col Cognitive job resources: Control condition, row Cohen’s d | Independent-samples t-test standardized mean difference. |  | 3.38 | 1.03 |  | 4.15 | 0.56 | 250 | 0.92 | 0.92 | standardized_difference | sd_units |  |  | 0.0 | .000 |  |  | p. 7 ✓ “0.92” |  |
| E_CJR_FULL_2 | main | Table 3, col Model 1: Cognitive job resources, row LLM assistance condition | Multilevel regression with controls. |  | 3.38 |  |  |  |  | 250 | 0.66*** | 0.66 | regression_coefficient | outcome_units | 0.1 |  |  | *** |  |  | p. 9 ✓ “0.66*** (0.10)” | p. 5 ✓ “In support of H1, LLM assistance increased cognitive job resources (Table 3 Model 1: γ = 0.66, SE = 0.10, p < .001).” |
| E_CJR_FULL_3 | supporting | Table 3, col Model 8: Cognitive job resources, row LLM assistance condition | Multilevel regression with interaction, moderator mean-centered. |  | 3.38 |  |  |  |  | 250 | 0.63 *** | 0.63 | regression_coefficient | outcome_units | 0.1 |  |  | *** |  |  | p. 9 ✓ “0.63 *** (0.10)” |  |

*Why E_CJR_FULL_2 is the main estimate:* Main regression model with controls testing the primary hypothesis for this outcome.

### E_CREAT_FULL — In Regular consulting work, LLM assistance condition versus Control condition on Creativity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_CREAT_FULL_1 | supporting | Table 2, col Creativity (supervisor rating): Control condition, row Cohen’s d | Independent-samples t-test standardized mean difference. |  | 3.05 | 1.09 |  | 4.14 | 0.58 | 250 | 1.25 | 1.25 | standardized_difference | sd_units |  |  | 0.0 | .000 |  |  | p. 7 ✓ “1.25” |  |
| E_CREAT_FULL_2 | main | Table 3, col Model 2: Creativity (supervisor rating), row LLM assistance condition | Multilevel regression with controls. |  | 3.05 |  |  |  |  | 250 | 0.84 *** | 0.84 | regression_coefficient | outcome_units | 0.1 |  |  | *** |  |  | p. 9 ✓ “0.84 *** (0.10)” | p. 5 ✓ “In support of H2, LLM assistance increased creativity (Table 3 Model 2: γ = 0.84, SE = 0.10, p < .001)” |
| E_CREAT_FULL_3 | supporting | Table 3, col Model 9: Creativity (supervisor rating), row LLM assistance condition | Multilevel regression with interaction, moderator mean-centered. |  | 3.05 |  |  |  |  | 250 | 0.70 *** | 0.7 | regression_coefficient | outcome_units | 0.11 |  |  | *** |  |  | p. 9 ✓ “0.70 *** (0.11)” |  |

*Why E_CREAT_FULL_2 is the main estimate:* Main regression model with controls testing the primary hypothesis for this outcome.

### E_NOV_FULL — In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_NOV_FULL_1 | supporting | Table 2, col Novelty (external raters’ rating): Control condition, row Cohen’s d | Independent-samples t-test standardized mean difference. |  | 2.78 | 0.96 |  | 3.11 | 0.95 | 250 | 0.35 | 0.35 | standardized_difference | sd_units |  |  | 0.006 | .006 |  |  | p. 7 ✓ “0.35” |  |
| E_NOV_FULL_2 | main | Table 3, col Model 3: Novelty (external raters’ rating), row LLM assistance condition | Multilevel regression with controls. |  | 2.78 |  |  |  |  | 250 | 0.25 * | 0.25 | regression_coefficient | outcome_units | 0.13 |  |  | * |  |  | p. 9 ✓ “0.25 * (0.13)” | p. 5 ✓ “novelty (Table 3 Model 3: γ = 0.25, SE = 0.13, p = .049).” |
| E_NOV_FULL_3 | supporting | Table 3, col Model 10: Novelty (external raters’ rating), row LLM assistance condition | Multilevel regression with interaction, moderator mean-centered. |  | 2.78 |  |  |  |  | 250 | 0.13 | 0.13 | regression_coefficient | outcome_units | 0.13 |  |  |  |  |  | p. 9 ✓ “0.13 (0.13)” |  |

*Why E_NOV_FULL_2 is the main estimate:* Main regression model with controls testing the primary hypothesis for this outcome.

### E_USE_FULL — In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_USE_FULL_1 | supporting | Table 2, col Usefulness (external raters’ rating): Control condition, row Cohen’s d | Independent-samples t-test standardized mean difference. |  | 2.87 | 0.82 |  | 3.15 | 0.89 | 250 | 0.33 | 0.33 | standardized_difference | sd_units |  |  | 0.01 | .010 |  |  | p. 7 ✓ “0.33” |  |
| E_USE_FULL_2 | main | Table 3, col Model 4: Usefulness (external raters’ rating), row LLM assistance condition | Multilevel regression with controls. |  | 2.87 |  |  |  |  | 250 | 0.17 | 0.17 | regression_coefficient | outcome_units | 0.11 |  |  |  |  |  | p. 9 ✓ “0.17 (0.11)” | p. 5 ✓ “Although the effect on usefulness was not significant with controls (Table 3 Model 4: γ = 0.17, SE = 0.11, p = .136)” |
| E_USE_FULL_3 | supporting | Table 3, col Model 11: Usefulness (external raters’ rating), row LLM assistance condition | Multilevel regression with interaction, moderator mean-centered. |  | 2.87 |  |  |  |  | 250 | 0.02 | 0.02 | regression_coefficient | outcome_units | 0.12 |  |  |  |  |  | p. 9 ✓ “0.02 (0.12)” |  |
| E_USE_FULL_4 | robustness | text | Multilevel analyses without control variables. |  | 2.87 |  |  |  |  | 250 | 0.28 | 0.28 | regression_coefficient | outcome_units | 0.11 |  | 0.009 | .009 |  |  | p. 5 ✓ “it was significant without controls (Supplemental Table S5 Model 4: γ = 0.28, SE = 0.11, p = .009).” |  |

*Why E_USE_FULL_2 is the main estimate:* Main regression model with controls testing the primary hypothesis for this outcome.

### E_CJR_LOW — In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for low metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_CJR_LOW_1 | main | Figure 3, row Low Metacognitive Strategies r: 0.26 | Simple slope. |  |  |  |  |  |  | 250 | 0.26 | 0.26 | regression_coefficient | outcome_units | 0.14 |  | 0.067 | .067 |  |  | p. 10 ✓ “Low Metacognitive Strategies r: 0.26” | p. 6 ✓ “when metacognitive strategies were low, LLM use did not significantly increase cognitive job resources (γ = 0.26, SE = 0.14, p = .067)” |

*Why E_CJR_LOW_1 is the main estimate:* Simple slope for the low metacognitive strategies subgroup probing the interaction.

### E_CJR_HIGH — In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for high metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_CJR_HIGH_1 | main | Figure 3, row High Metacognitive Strategies r: 1.01 | Simple slope. |  |  |  |  |  |  | 250 | 1.01 | 1.01 | regression_coefficient | outcome_units | 0.14 |  | 0.0 |  |  |  | p. 10 ✓ “High Metacognitive Strategies r: 1.01” | p. 6 ✓ “when metacognitive strategies were high, this relationship became significant (γ = 1.01, SE = 0.14, p < .001).” |

*Why E_CJR_HIGH_1 is the main estimate:* Simple slope for the high metacognitive strategies subgroup probing the interaction.

### E_CJR_INT — In Regular consulting work, LLM assistance condition versus Control condition on Cognitive job resources, for high vs low metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_CJR_INT_1 | main | Table 3, col Model 8: Cognitive job resources, row LLM Assistance Condition × Metacognitive Strategies | Multilevel regression with interaction. |  |  |  |  |  |  | 250 | 0.62*** | 0.62 | interaction | outcome_units | 0.16 |  |  | *** |  |  | p. 9 ✓ “0.62*** (0.16)” | p. 6 ✓ “we found a significant interaction between LLM assistance and metacognitive strategies on cognitive job resources (Table 3 Model 8: γ= 0.62, SE = 0.16, p < .001).” |

*Why E_CJR_INT_1 is the main estimate:* Main interaction effect reported in Table 3 testing moderation.

### E_CREAT_LOW — In Regular consulting work, LLM assistance condition versus Control condition on Creativity, for low metacognitive strategies.

*No estimate mapped.*

### E_CREAT_HIGH — In Regular consulting work, LLM assistance condition versus Control condition on Creativity, for high metacognitive strategies.

*No estimate mapped.*

### E_CREAT_INT — In Regular consulting work, LLM assistance condition versus Control condition on Creativity, for high vs low metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_CREAT_INT_1 | main | Table 3, col Model 9: Creativity (supervisor rating), row LLM Assistance Condition × Metacognitive Strategies | Multilevel regression with interaction. |  |  |  |  |  |  | 250 | −0.17 | -0.17 | interaction | outcome_units | 0.17 |  |  |  |  |  | p. 9 ✓ “−0.17 (0.17)” |  |

*Why E_CREAT_INT_1 is the main estimate:* Main interaction effect reported in Table 3.

### E_NOV_LOW — In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty, for low metacognitive strategies.

*No estimate mapped.*

### E_NOV_HIGH — In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty, for high metacognitive strategies.

*No estimate mapped.*

### E_NOV_INT — In Privacy protection suggestions, LLM assistance condition versus Control condition on Novelty, for high vs low metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_NOV_INT_1 | main | Table 3, col Model 10: Novelty (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies | Multilevel regression with interaction. |  |  |  |  |  |  | 250 | 0.45 * | 0.45 | interaction | outcome_units | 0.21 |  |  | * |  |  | p. 9 ✓ “0.45 * (0.21)” |  |

*Why E_NOV_INT_1 is the main estimate:* Main interaction effect reported in Table 3.

### E_USE_LOW — In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness, for low metacognitive strategies.

*No estimate mapped.*

### E_USE_HIGH — In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness, for high metacognitive strategies.

*No estimate mapped.*

### E_USE_INT — In Privacy protection suggestions, LLM assistance condition versus Control condition on Usefulness, for high vs low metacognitive strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_USE_INT_1 | main | Table 3, col Model 11: Usefulness (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies | Multilevel regression with interaction. |  |  |  |  |  |  | 250 | 0.32 | 0.32 | interaction | outcome_units | 0.18 |  |  |  |  |  | p. 9 ✓ “0.32 (0.18)” |  |

*Why E_USE_INT_1 is the main estimate:* Main interaction effect reported in Table 3.

### E_USE_BIN — In Regular consulting work, LLM assistance condition versus Control condition on ChatGPT usage.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_USE_BIN_1 | main | text | Descriptive means per arm. |  | 0.0 |  |  | 1.0 |  | 250 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “All participants in the experimental group reported usage (Mfrequency = 4.14, SD = 0.81), while none in the control group reported any usage (Mfrequency = 1, SD = 0).” |  |

*Why E_USE_BIN_1 is the main estimate:* Descriptive statistics presented in the text.

### E_USE_FREQ — In Regular consulting work, LLM assistance condition versus Control condition on ChatGPT usage frequency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_USE_FREQ_1 | main | text | Descriptive means per arm. |  | 1.0 | 0.0 |  | 4.14 | 0.81 | 250 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “All participants in the experimental group reported usage (Mfrequency = 4.14, SD = 0.81), while none in the control group reported any usage (Mfrequency = 1, SD = 0).” |  |

*Why E_USE_FREQ_1 is the main estimate:* Descriptive statistics presented in the text.

### Estimands without a number

- E_CREAT_LOW: The paper estimates the interaction effect, but does not probe or report the simple slopes for these outcomes in subgroups.
- E_CREAT_HIGH: The paper estimates the interaction effect, but does not probe or report the simple slopes for these outcomes in subgroups.
- E_NOV_LOW: The paper estimates the interaction effect, but does not probe or report the simple slopes for these outcomes in subgroups.
- E_NOV_HIGH: The paper estimates the interaction effect, but does not probe or report the simple slopes for these outcomes in subgroups.
- E_USE_LOW: The paper estimates the interaction effect, but does not probe or report the simple slopes for these outcomes in subgroups.
- E_USE_HIGH: The paper estimates the interaction effect, but does not probe or report the simple slopes for these outcomes in subgroups.

### Effect estimates in the exhibits that belong to no estimand

- text, page 6, 'indirect effect = 0.14': Indirect effect of LLM assistance on creativity via cognitive job resources
- text, page 6, 'indirect effect = 0.12': Indirect effect of LLM assistance on novelty via cognitive job resources
- text, page 6, 'indirect effect = 0.15': Indirect effect of LLM assistance on usefulness via cognitive job resources

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 8 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 8 |
| sample_size | 250 (p. 4 ✓) |
| preregistered | "no" (p. 4 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 4 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Regular consulting tasks" |
| task_label | null (p. 1 ✗) |
| soc_major_group | "13" (p. 1 ✗) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✗) |
| task_notes | "This entry represents the employees' general work over the study period, not a single specific task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "Nonmanagerial employees at a technology consulting firm" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No LLM assistance." (p. 5 ✓) |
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
| arm_label | "LLM assistance condition" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Nonmanagerial employees at a technology consulting firm" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Received ChatGPT accounts with usage examples and were instructed that the accounts were for personal use only." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Privacy protection suggestions" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "13" (p. 4 ✗) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "Nonmanagerial employees at a technology consulting firm" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No LLM assistance." (p. 5 ✓) |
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
| arm_label | "LLM assistance condition" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Nonmanagerial employees at a technology consulting firm" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Received ChatGPT accounts with usage examples and were instructed that the accounts were for personal use only." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 33 result row(s) (12 reference-arm rows, 20 marked main). Quotes found: 120/127.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Cognitive job resources | full sample |  | reference |  |  | 3.38 | 1.03 |  |  |  | Table 2, col Cognitive job resources: Control condition, row Cohen’s d |
| T1 | T1 | C | Cognitive job resources | full sample |  | supporting |  |  | 4.15 | 0.56 | 0.92 |  | 0.0 | Table 2, col Cognitive job resources: Control condition, row Cohen’s d |
| T1 | T1 | C | Cognitive job resources | full sample |  | main | ✓ |  |  |  | 0.66*** | 0.1 | *** | Table 3, col Model 1: Cognitive job resources, row LLM assistance condition |
| T1 | T1 | C | Cognitive job resources | full sample |  | supporting |  |  |  |  | 0.63 *** | 0.1 | *** | Table 3, col Model 8: Cognitive job resources, row LLM assistance condition |
| T1 | C |  | Creativity | full sample |  | reference |  |  | 3.05 | 1.09 |  |  |  | Table 2, col Creativity (supervisor rating): Control condition, row Cohen’s d |
| T1 | T1 | C | Creativity | full sample |  | supporting |  |  | 4.14 | 0.58 | 1.25 |  | 0.0 | Table 2, col Creativity (supervisor rating): Control condition, row Cohen’s d |
| T1 | T1 | C | Creativity | full sample |  | main | ✓ |  |  |  | 0.84 *** | 0.1 | *** | Table 3, col Model 2: Creativity (supervisor rating), row LLM assistance condition |
| T1 | T1 | C | Creativity | full sample |  | supporting |  |  |  |  | 0.70 *** | 0.11 | *** | Table 3, col Model 9: Creativity (supervisor rating), row LLM assistance condition |
| T1 | C |  | Cognitive job resources | low metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Figure 3, row Low Metacognitive Strategies r: 0.26 |
| T1 | T1 | C | Cognitive job resources | low metacognitive strategies |  | main | ✓ |  |  |  | 0.26 | 0.14 | 0.067 | Figure 3, row Low Metacognitive Strategies r: 0.26 |
| T1 | C |  | Cognitive job resources | high metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Figure 3, row High Metacognitive Strategies r: 1.01 |
| T1 | T1 | C | Cognitive job resources | high metacognitive strategies |  | main | ✓ |  |  |  | 1.01 | 0.14 | 0.0 | Figure 3, row High Metacognitive Strategies r: 1.01 |
| T1 | C |  | Cognitive job resources | high vs low metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 8: Cognitive job resources, row LLM Assistance Condition × Metacognitive Strategies |
| T1 | T1 | C | Cognitive job resources | high vs low metacognitive strategies |  | main | ✓ |  |  |  | 0.62*** | 0.16 | *** | Table 3, col Model 8: Cognitive job resources, row LLM Assistance Condition × Metacognitive Strategies |
| T1 | C |  | Creativity | high vs low metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 9: Creativity (supervisor rating), row LLM Assistance Condition × Metacognitive Strategies |
| T1 | T1 | C | Creativity | high vs low metacognitive strategies |  | main | ✓ |  |  |  | −0.17 | 0.17 |  | Table 3, col Model 9: Creativity (supervisor rating), row LLM Assistance Condition × Metacognitive Strategies |
| T1 | C |  | ChatGPT usage frequency | full sample |  | reference | ✓ |  | 1.0 | 0.0 |  |  |  | text |
| T1 | T1 | C | ChatGPT usage frequency | full sample |  | main | ✓ |  | 4.14 | 0.81 |  |  |  | text |
| T1 | C |  | ChatGPT usage | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | text |
| T1 | T1 | C | ChatGPT usage | full sample |  | main | ✓ |  | 1.0 |  |  |  |  | text |
| T2 | C |  | Novelty | full sample |  | reference |  |  | 2.78 | 0.96 |  |  |  | Table 2, col Novelty (external raters’ rating): Control condition, row Cohen’s d |
| T2 | T1 | C | Novelty | full sample |  | supporting |  |  | 3.11 | 0.95 | 0.35 |  | 0.006 | Table 2, col Novelty (external raters’ rating): Control condition, row Cohen’s d |
| T2 | T1 | C | Novelty | full sample |  | main | ✓ |  |  |  | 0.25 * | 0.13 | * | Table 3, col Model 3: Novelty (external raters’ rating), row LLM assistance condition |
| T2 | T1 | C | Novelty | full sample |  | supporting |  |  |  |  | 0.13 | 0.13 |  | Table 3, col Model 10: Novelty (external raters’ rating), row LLM assistance condition |
| T2 | C |  | Usefulness | full sample |  | reference |  |  | 2.87 | 0.82 |  |  |  | Table 2, col Usefulness (external raters’ rating): Control condition, row Cohen’s d |
| T2 | T1 | C | Usefulness | full sample |  | supporting |  |  | 3.15 | 0.89 | 0.33 |  | 0.01 | Table 2, col Usefulness (external raters’ rating): Control condition, row Cohen’s d |
| T2 | T1 | C | Usefulness | full sample |  | main | ✓ |  |  |  | 0.17 | 0.11 |  | Table 3, col Model 4: Usefulness (external raters’ rating), row LLM assistance condition |
| T2 | T1 | C | Usefulness | full sample |  | supporting |  |  |  |  | 0.02 | 0.12 |  | Table 3, col Model 11: Usefulness (external raters’ rating), row LLM assistance condition |
| T2 | T1 | C | Usefulness | full sample |  | robustness |  |  |  |  | 0.28 | 0.11 | 0.009 | text |
| T2 | C |  | Novelty | high vs low metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 10: Novelty (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies |
| T2 | T1 | C | Novelty | high vs low metacognitive strategies |  | main | ✓ |  |  |  | 0.45 * | 0.21 | * | Table 3, col Model 10: Novelty (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies |
| T2 | C |  | Usefulness | high vs low metacognitive strategies |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 11: Usefulness (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies |
| T2 | T1 | C | Usefulness | high vs low metacognitive strategies |  | main | ✓ |  |  |  | 0.32 | 0.18 |  | Table 3, col Model 11: Usefulness (external raters’ rating), row LLM Assistance Condition × Metacognitive Strategies |

### Checks: 23 failing, 84 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "Employees performed their regular consulting tasks over a week."
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 1): "Nonmanagerial employees at a technology consulting firm in China."
- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 4): "Nonmanagerial employees at a technology consulting firm"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 4): "Nonmanagerial employees at a technology consulting firm"
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "Employees performed their regular consulting tasks over a week."
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 1): "Employees performed their regular consulting tasks over a week."
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 4): "Nonmanagerial employees at a technology consulting firm"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 3.38 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 1.03 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 4.15 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 0.56 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 3.05 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 1.09 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 4.14 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 0.58 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 2.78 does not appear in its quote
- **fail** `tasks[1].results[0].stats:sd` number_not_in_quote: sd = 0.96 does not appear in its quote
- **fail** `tasks[1].results[1].stats:mean` number_not_in_quote: mean = 3.11 does not appear in its quote
- **fail** `tasks[1].results[1].stats:sd` number_not_in_quote: sd = 0.95 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 2.87 does not appear in its quote
- **fail** `tasks[1].results[4].stats:sd` number_not_in_quote: sd = 0.82 does not appear in its quote
- **fail** `tasks[1].results[5].stats:mean` number_not_in_quote: mean = 3.15 does not appear in its quote
- **fail** `tasks[1].results[5].stats:sd` number_not_in_quote: sd = 0.89 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:p_value` number_on_page_not_in_quote: p_value = 0.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:p_value` number_on_page_not_in_quote: p_value = 0.006 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.01 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 250 is on the cited page but not in the quote
- **warn** `estimates[E_CJR_FULL_1]` number_not_in_source_row: p_value = 0.0 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CJR_FULL_1]` number_not_in_source_row: mean_ref = 3.38 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CJR_FULL_1]` number_not_in_source_row: mean_treat = 4.15 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CJR_FULL_1]` number_not_in_source_row: sd_ref = 1.03 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CJR_FULL_1]` number_not_in_source_row: sd_treat = 0.56 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CJR_FULL_2]` number_not_in_source_row: mean_ref = 3.38 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[E_CJR_FULL_3]` number_not_in_source_row: mean_ref = 3.38 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[E_CREAT_FULL_1]` number_not_in_source_row: p_value = 0.0 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CREAT_FULL_1]` number_not_in_source_row: mean_ref = 3.05 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CREAT_FULL_1]` number_not_in_source_row: mean_treat = 4.14 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CREAT_FULL_1]` number_not_in_source_row: sd_ref = 1.09 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CREAT_FULL_1]` number_not_in_source_row: sd_treat = 0.58 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_CREAT_FULL_2]` number_not_in_source_row: mean_ref = 3.05 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[E_CREAT_FULL_3]` number_not_in_source_row: mean_ref = 3.05 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[E_NOV_FULL_1]` number_not_in_source_row: p_value = 0.006 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_NOV_FULL_1]` number_not_in_source_row: mean_ref = 2.78 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_NOV_FULL_1]` number_not_in_source_row: mean_treat = 3.11 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_NOV_FULL_1]` number_not_in_source_row: sd_ref = 0.96 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_NOV_FULL_1]` number_not_in_source_row: sd_treat = 0.95 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_NOV_FULL_2]` number_not_in_source_row: mean_ref = 2.78 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[E_NOV_FULL_3]` number_not_in_source_row: mean_ref = 2.78 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[E_USE_FULL_1]` number_not_in_source_row: p_value = 0.01 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_USE_FULL_1]` number_not_in_source_row: mean_ref = 2.87 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_USE_FULL_1]` number_not_in_source_row: mean_treat = 3.15 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_USE_FULL_1]` number_not_in_source_row: sd_ref = 0.82 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_USE_FULL_1]` number_not_in_source_row: sd_treat = 0.89 is not in the cited row “Cohen’s d” nor its SE row
- **warn** `estimates[E_USE_FULL_2]` number_not_in_source_row: mean_ref = 2.87 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `estimates[E_USE_FULL_3]` number_not_in_source_row: mean_ref = 2.87 is not in the cited row “LLM assistance condition” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[0]` exhibit_row_unreferenced: row “M” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[1]` exhibit_row_unreferenced: row “SD” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “p value of t-test” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Cognitive job resources: LLM assistance condition” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Creativity (supervisor rating): LLM assistance condition” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “Novelty (external raters’ rating): LLM assistance condition” of Table 2 is never cited although the panel is in use
- …
