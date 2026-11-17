# Split extraction, a trial — How AI assistance enhances work adaptability in the public sector: A mixed-methods study from Southwest China (499174a73572)

Four passes run 2026-11-17 23:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 144,406 input and 82,836 output tokens, about $1.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Traffic management task | Participants completed either a simple task (processing traffic violations) or a complex task (adjudicating traffic accidents), with or without AI assistance, within a fixed time frame. A subset of 20 participants also completed semi-structured interviews. | 408 frontline employees from the traffic management division of a municipal public security bureau in southwestern China | p. 5 ✓ “A total of 408 employees from the same traffic management bureau were recruited for the study. To ensure heterogeneity and representativeness in employee capabilities, participants were stratified” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-AI-assisted | Employees completed all tasks manually without any system support. | Frontline employees in the traffic management division |  |  | p. 5 ✓ “In the non-AI-assisted condition, employees completed all tasks manually without any system support. All participants were instructed to complete the tasks independently within a fixed time frame.” |
| T1 | T1 |  |  | AI-assisted | Access to an intelligent case-handling system that provided tailored functionality based on task type. | Frontline employees in the traffic management division |  |  | p. 5 ✓ “AI assistance was operationalized by providing access to an intelligent case-handling system in the treatment condition, while withholding it in the control condition” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Work adaptability | 5-point Likert scale | up | subjective |  | other | worker | Self-assessment survey measured using four items adapted from established scales. | p. 5 ✓ “The main dependent variable, work adaptability, refers to an employee’s capacity to adjust behaviorally, cognitively, and emotionally in response to dynamic or ambiguous task demands.” |
| O2 | Employee creativity | 5-point Likert scale | up | subjective |  | other | worker | Self-assessment survey assessed using three items. | p. 5 ✓ “The mediating variable, employee creativity, was assessed using three items derived from Amabile’s (1996) Componential Theory of Creativity, which emphasizes the importance of domain-relevant knowledge” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | ai_vs_no_ai |  | Table 3, Table 4, Table 5, Fig. 2, Fig. 7 | In T1, T1 versus C on O1, for Full sample | p. 6 ✓ “Across both task conditions, employees in the AI-assisted group reported significantly higher levels of adaptability ( M_AI = 4.065) than those in the non-assisted group ( M_noAI = 3.172)” |
| E2 | T1 | T1 vs C | O1 | Simple Task |  | ai_vs_no_ai |  | Table 3, Table 4, Table 5, Fig. 3, Fig. 7 | In T1, T1 versus C on O1, for Simple Task | p. 8 ✓ “We further conducted subgroup regressions to estimate the effect of AI separately within simple and complex tasks. As shown in Table 3 (Models 5 and 6), AI significantly enhanced adaptability in both contexts” |
| E3 | T1 | T1 vs C | O1 | Complex Task |  | ai_vs_no_ai |  | Table 3, Table 4, Table 5, Fig. 3, Fig. 7 | In T1, T1 versus C on O1, for Complex Task | p. 8 ✓ “We further conducted subgroup regressions to estimate the effect of AI separately within simple and complex tasks. As shown in Table 3 (Models 5 and 6), AI significantly enhanced adaptability in both contexts” |
| E4 | T1 | T1 vs C | O1 | Complex vs Simple Task |  | interaction |  | Table 3, Fig. 4 | In T1, T1 versus C on O1, for Complex vs Simple Task | p. 7 ✓ “To statistically test this moderation effect, we added an interaction term between AI assistance and task complexity in Model 4 of Table 3.” |
| E5 | T1 | T1 vs C | O2 | Full sample |  | ai_vs_no_ai |  | Table 4, Fig. 5, Fig. 7 | In T1, T1 versus C on O2, for Full sample | p. 8 ✓ “Results show that employees in the AI-assisted group reported significantly higher levels of creativity (M = 3.993) compared to those in the non-assisted group (M = 3.354), with a mean difference of 0.639” |
| E6 | T1 | T1 vs C | O2 | Simple Task |  | ai_vs_no_ai |  | Table 4, Fig. 6, Fig. 7 | In T1, T1 versus C on O2, for Simple Task | p. 8 ✓ “To assess whether the strength of the mediation path varies by task complexity, we repeated the analysis within each task condition. In simple tasks (Models 8 and 11), AI positively affected creativity” |
| E7 | T1 | T1 vs C | O2 | Complex Task |  | ai_vs_no_ai |  | Table 4, Fig. 6, Fig. 7 | In T1, T1 versus C on O2, for Complex Task | p. 8 ✓ “The mediation effect was even stronger under complex task conditions: AI significantly enhanced creativity ( β = 0.799, p < 0.01), which then exerted a larger effect on adaptability” |
| E8 | T1 | T1 vs C | O1 | Low Skill |  | ai_vs_no_ai |  | Table 6, Fig. 8 | In T1, T1 versus C on O1, for Low Skill | p. 8 ✓ “Accordingly, we re-estimated the main effect and interaction models (Models 13 – 16) within these two subgroups. The results remained consistent with our primary hypotheses” |
| E9 | T1 | T1 vs C | O1 | High Skill |  | ai_vs_no_ai |  | Table 6, Fig. 8 | In T1, T1 versus C on O1, for High Skill | p. 8 ✓ “Accordingly, we re-estimated the main effect and interaction models (Models 13 – 16) within these two subgroups. The results remained consistent with our primary hypotheses” |
| E10 | T1 | T1 vs C | O1 | Low Skill, Complex vs Simple Task |  | interaction |  | Table 6 | In T1, T1 versus C on O1, for Low Skill, Complex vs Simple Task | p. 9 ✓ “The interaction term between AI assistance and task complexity was significantly positive in both groups, but was larger in the low-skill group” |
| E11 | T1 | T1 vs C | O1 | High Skill, Complex vs Simple Task |  | interaction |  | Table 6 | In T1, T1 versus C on O1, for High Skill, Complex vs Simple Task | p. 9 ✓ “The interaction term between AI assistance and task complexity was significantly positive in both groups, but was larger in the low-skill group” |

## b. The exhibits as printed

### Table 1 (p. 6) — The descriptive statistics of samples.

Cells found on the page: 60/60 (table_cells).

|  | Obs | Mean | Std | Min | Max |
|---|---|---|---|---|---|
| Age | 408 | 33.87 | 8.33 | 21 | 59 |
| Education | 408 | 2.57 | 0.75 | 1 | 4 |
| Gender | 408 | 1.30 | 0.46 | 1 | 2 |
| Tenure | 408 | 9.87 | 8.53 | 0 | 38 |
| Work Adaptability | 408 | 3.62 | 1.03 | 1 | 5 |
| AI Assistance | 408 | 0.50 | 0.50 | 0 | 1 |
| Task Complexity | 408 | 0.50 | 0.50 | 0 | 1 |
| Creativity | 408 | 3.67 | 0.92 | 1 | 5 |

**Panel Work Adaptability**

**Work Adaptability**
|  | Obs | Mean | Std | Min | Max |
|---|---|---|---|---|---|
| non-AI-assisted simple task group | 102 | 3.42 | 1.00 | 1 | 5 |
| AI-assisted simple task group | 102 | 3.88 | 0.79 | 2 | 5 |
| non-AI-assisted complex task group | 102 | 2.92 | 1.05 | 1 | 5 |
| AI-assisted complex task group | 102 | 4.25 | 0.71 | 2.25 | 5 |

**Panel Creativity**

**Creativity**
|  | Obs | Mean | Std | Min | Max |
|---|---|---|---|---|---|
| non-AI-assisted simple task group | 102 | 3.48 | 1.02 | 1 | 5 |
| AI-assisted simple task group | 102 | 3.96 | 0.74 | 2.33 | 5 |
| non-AI-assisted complex task group | 102 | 3.23 | 0.92 | 1 | 5 |
| AI-assisted complex task group | 102 | 4.03 | 0.74 | 2.33 | 5 |

### Table 2 (p. 7) — Results of correlation analysis of variables.

Cells found on the page: 44/44 (table_cells).

|  | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1.Age | 1.000 |  |  |  |  |  |  |  |
| 2.Education | 0.140*** | 1.000 |  |  |  |  |  |  |
| 3.Gender | 0.009 | 0.216*** | 1.000 |  |  |  |  |  |
| 4. Tenure | 0.904*** | 0.167*** | 0.005 | 1.000 |  |  |  |  |
| 5. Job Adaptability | 0.040 | 0.297*** | 0.041 | 0.015 | 1.000 |  |  |  |
| 6.AI Assistance | 0.012 | 0.007 | 0.069 | 0.014 | 0.436*** | 1.000 |  |  |
| 7.Task Complexity | 0.004 | 0.066 | 0.037 | 0.020 | 0.032 | 0.000 | 1.000 |  |
| 8.Creativity | 0.044 | 0.172*** | 0.031 | 0.005 | 0.417*** | 0.347*** | 0.051 | 1.000 |

*Notes:* Note: * p < 0.1,** p < 0.05,*** p < 0.01.

### Table 3 (p. 7) — Regression results on job adaptability.

Cells found on the page: 60/60 (table_cells).

|  | Model 1 All | Model 2 All | Model 3 All | Model 4 All | Model 5 Simple Task | Model 6 Complex Task |
|---|---|---|---|---|---|---|
| Age | 0.039*** | 0.032*** | 0.033*** | 0.030*** | 0.044** | 0.019 |
| Age (SE) | (0.013) | (0.011) | (0.011) | (0.011) | (0.018) | (0.014) |
| Education | 0.440*** | 0.442*** | 0.447*** | 0.458*** | 0.459*** | 0.456*** |
| Education (SE) | (0.068) | (0.059) | (0.058) | (0.055) | (0.089) | (0.072) |
| Gender | 0.072 | 0.138 | 0.135 | 0.141 | 0.138 | 0.146 |
| Gender (SE) | (0.108) | (0.094) | (0.094) | (0.091) | (0.140) | (0.120) |
| Tenure | 0.043*** | 0.036*** | 0.037*** | 0.035*** | 0.044** | 0.028** |
| Tenure (SE) | (0.013) | (0.011) | (0.011) | (0.011) | (0.018) | (0.014) |
| AI Assistance |  | 0.883*** | 0.882*** | 0.437*** | 0.436*** | 1.337*** |
| AI Assistance (SE) |  | (0.087) | (0.086) | (0.118) | (0.119) | (0.118) |
| Task Complexity |  |  | 0.114 | 0.561*** |  |  |
| Task Complexity (SE) |  |  | (0.086) | (0.132) |  |  |
| AI Assistance * Task Complexity |  |  |  | 0.892*** |  |  |
| AI Assistance * Task Complexity (SE) |  |  |  | (0.166) |  |  |
| Constant | 3.483*** | 2.954*** | 3.007*** | 3.150*** | 3.521*** | 2.274*** |
| Constant (SE) | (0.395) | (0.355) | (0.353) | (0.342) | (0.516) | (0.468) |
| Observations | 408 | 408 | 408 | 408 | 204 | 204 |
| R2 | 0.1117 | 0.2955 | 0.2986 | 0.3458 | 0.2009 | 0.4498 |

*Notes:* Note: Huber-White robust standard errors in parentheses;* p < 0.1,** p < 0.05,*** p < 0.01.

### Table 4 (p. 9) — Regression results of the mediating effect of creativity.

Cells found on the page: 60/60 (table_cells).

**Panel Creativity**

**Creativity**
|  | Model 7 All | Model 8 Simple Task | Model 9 Complex Task |
|---|---|---|---|
| Age | 0.020 | 0.006 | 0.032** |
| Age (SE) | (0.013) | (0.021) | (0.015) |
| Education | 0.243*** | 0.276*** | 0.271*** |
| Education (SE) | (0.055) | (0.091) | (0.068) |
| Gender | 0.200** | 0.162 | 0.223** |
| Gender (SE) | (0.094) | (0.154) | (0.113) |
| Tenure | 0.021 | 0.003 | 0.043*** |
| Tenure (SE) | (0.013) | (0.021) | (0.015) |
| AI Assistance | 0.641*** | 0.476*** | 0.799*** |
| AI Assistance (SE) | (0.084) | (0.123) | (0.114) |
| Constant | 3.479*** | 3.238*** | 3.470*** |
| Constant (SE) | (0.358) | (0.574) | (0.442) |
| N | 408 | 204 | 204 |
| R2 | 0.1646 | 0.1181 | 0.2591 |

**Panel Work Adaptability**

**Work Adaptability**
|  | Model 10 All | Model 11 Simple Task | Model 12 Complex Task |
|---|---|---|---|
| Age | 0.027** | 0.043** | 0.009 |
| Age (SE) | (0.011) | (0.018) | (0.014) |
| Education | 0.377*** | 0.407*** | 0.373*** |
| Education (SE) | (0.059) | (0.088) | (0.076) |
| Gender | 0.084 | 0.108 | 0.078 |
| Gender (SE) | (0.092) | (0.140) | (0.119) |
| Tenure | 0.030*** | 0.044** | 0.015 |
| Tenure (SE) | (0.011) | (0.018) | (0.014) |
| AI Assistance | 0.711*** | 0.346*** | 1.091*** |
| AI Assistance (SE) | (0.086) | (0.117) | (0.125) |
| Creativity | 0.268*** | 0.189** | 0.307*** |
| Creativity (SE) | (0.055) | (0.074) | (0.078) |
| Constant | 2.022*** | 2.907*** | 1.209** |
| Constant (SE) | (0.415) | (0.560) | (0.560) |
| N | 408 | 204 | 204 |
| R2 | 0.3438 | 0.2319 | 0.4977 |

*Notes:* Note: Huber-White robust standard errors in parentheses; * p < 0.1,** p < 0.05,*** p < 0.01.

### Table 5 (p. 10) — Results of bootstrap analysis.

Cells found on the page: 60/60 (table_cells).

|  | Obs. Coeff. | Boot SE | Bias-corrected 95 % CI Lower | Bias-corrected 95 % CI Upper | Percentile 95 % Lower | Percentile 95 % Upper | Bootstrapping Effect Ratio |
|---|---|---|---|---|---|---|---|
| Total Effect | 0.883 | 0.088 | 0.719 | 1.064 | 0.711 | 1.054 | 100 % |
| Indirect effects | 0.171 | 0.042 | 0.096 | 0.256 | 0.092 | 0.252 | 19.43 % |
| Direct Effect | 0.711 | 0.087 | 0.543 | 0.885 | 0.540 | 0.884 | 80.57 % |

**Panel Simple Task**

**Simple Task**
|  | Obs. Coeff. | Boot SE | Bias-corrected 95 % CI Lower | Bias-corrected 95 % CI Upper | Percentile 95 % Lower | Percentile 95 % Upper | Bootstrapping Effect Ratio |
|---|---|---|---|---|---|---|---|
| Total Effect | 0.436 | 0.113 | 0.225 | 0.671 | 0.210 | 0.661 | 100 % |
| Indirect effects | 0.090 | 0.041 | 0.026 | 0.185 | 0.018 | 0.176 | 20.65 % |
| Direct Effect | 0.346 | 0.117 | 0.128 | 0.587 | 0.114 | 0.582 | 79.35 |

**Panel Complex Task**

**Complex Task**
|  | Obs. Coeff. | Boot SE | Bias-corrected 95 % CI Lower | Bias-corrected 95 % CI Upper | Percentile 95 % Lower | Percentile 95 % Upper | Bootstrapping Effect Ratio |
|---|---|---|---|---|---|---|---|
| Total Effect | 1.337 | 0.117 | 1.133 | 1.589 | 1.117 | 1.575 | 100 % |
| Indirect effects | 0.245 | 0.075 | 0.104 | 0.400 | 0.104 | 0.401 | 18.36 % |
| Direct Effect | 1.091 | 0.124 | 0.841 | 1.325 | 0.842 | 1.326 | 81.64 % |

### Table 6 (p. 12) — Regression results on job adaptability in different skill groups.

Cells found on the page: 60/60 (table_cells).

|  | Model 13 Low Skill | Model 14 Low Skill | Model 15 High Skill | Model 16 High Skill |
|---|---|---|---|---|
| Age | 0.022 | 0.020 | 0.031* | 0.029 |
| Age (SE) | (0.015) | (0.015) | (0.018) | (0.018) |
| Education | 0.498*** | 0.506*** | 0.358*** | 0.371*** |
| Education (SE) | (0.079) | (0.075) | (0.086) | (0.083) |
| Gender | 0.138 | 0.160 | 0.159 | 0.151 |
| Gender (SE) | (0.135) | (0.125) | (0.125) | (0.124) |
| Tenure | 0.026* | 0.024 | 0.030* | 0.028 |
| Tenure (SE) | (0.015) | (0.016) | (0.018) | (0.017) |
| AI Assistance | 1.158*** | 0.660*** | 0.603*** | 0.220 |
| AI Assistance (SE) | (0.127) | (0.163) | (0.115) | (0.170) |
| Task Complexity | 0.302** | 0.803*** | 0.083 | 0.303* |
| Task Complexity (SE) | (0.120) | (0.181) | (0.115) | (0.179) |
| AI Assistance* Task Complexity |  | 1.005*** |  | 0.769*** |
| AI Assistance* Task Complexity (SE) |  | (0.232) |  | (0.223) |
| Constant | 2.408*** | 2.623*** | 3.492*** | 3.565*** |
| Constant (SE) | (0.484) | (0.474) | (0.490) | (0.467) |
| Observations | 204 | 204 | 204 | 204 |
| R2 | 0.4109 | 0.4621 | 0.1996 | 0.2456 |

*Notes:* Note: Huber-White robust standard errors in parentheses; p < 0.1,** p < 0.05,*** p < 0.01.

### Table 7 (p. 12) — One-way analysis of variance on employee’s demographic characteristics.

Cells found on the page: 28/28 (table_cells).

|  | N | Age | Education | Gender | Tenure |
|---|---|---|---|---|---|
| Simple Task without AI | 102 | 33.77 | 2.49 | 1.25 | 9.55 |
| Complex Task without AI | 102 | 34.16 | 2.64 | 1.28 | 9.95 |
| Simple Task with AI | 102 | 33.90 | 2.55 | 1.31 | 9.86 |
| Complex Task with AI | 102 | 33.64 | 2.60 | 1.35 | 10.13 |
| Prob > F |  | 0.98 | 0.53 | 0.47 | 0.97 |
| Prob > Chi Square |  | 0.64 | 0.08 | 0.82 | 0.90 |

### Fig. 1 (p. 3) — Fig. 1. The research framework.

Shows the theoretical framework mapping AI assistance to work adaptability.

### Fig. 2 (p. 7) — Fig. 2. Comparison of work adaptability between AI-Assisted and Non-AI-Assisted groups of employees.

Bar chart comparing work adaptability by AI assistance status.

### Fig. 3 (p. 8) — Fig. 3. Comparison of work adaptability among employees in four experimental groups.

Interaction plot for work adaptability across task complexity and AI conditions.

### Fig. 4 (p. 8) — Fig. 4. Marginal effect plot of task complexity.

Marginal effect plot of task complexity on work adaptability with 95% confidence intervals.

### Fig. 5 (p. 9) — Fig. 5. Creativity comparison: AI-Assisted versus Non-AI-Assisted employees.

Bar chart comparing creativity levels by AI assistance status.

### Fig. 6 (p. 10) — Fig. 6. Comparison of creativity among employees in four experimental groups.

Interaction plot for creativity scores across task complexity and AI conditions.

### Fig. 7 (p. 11) — Fig. 7. Summary of causal mediation analysis results.

Diagram illustrating mediation paths among AI assistance, creativity, and work adaptability.

### Fig. 8 (p. 11) — Fig. 8. The role of AI assistance in Work Adaptability within High-Skill and Low-Skill Employee.

Bar chart illustrating heterogeneity of AI impact across employee skill levels and task complexity.

### Fig. 9 (p. 13) — Fig. 9. Illustrative evidences for four core concepts.

Diagram detailing qualitative coding themes for core conceptual dimensions.

### Fig. 10 (p. 13) — Fig. 10. Illustrative evidences for additional concepts.

Diagram describing coding structure for additional qualitative themes.

### Fig. 11 (p. 14) — Fig. 11. AI’s influence on work adaptability model.

Theoretical diagram modeling the mechanisms by which AI influences work adaptability.

### Numbers stated in the text

- p. 4 ✓ “A total of 408 employees from the same traffic management bureau were recruited for the study.” — sample size
- p. 4 ✓ “A total of 204 employees were selected from the top 50 % and 204 from the bottom 50 %,forming the high- and low-skill groups.” — arm sizes based on skill levels
- p. 5 ✓ “The scale demonstrated high internal consistency, with a Cronbach’s alpha of 0.869.” — reliability score for work adaptability scale
- p. 5 ✓ “The scale yielded a Cronbach’s alpha of 0.813, indicating robust internal consistency and reliable measurement of creative behavior in the task environment.” — reliability score for employee creativity scale
- p. 5 ✓ “Except for job tenure (VIF = 5.60) and age (VIF = 5.54), all other predictors had VIF values below 3.5, with a mean VIF of 2.72.” — multicollinearity statistics for predictor variables
- p. 6 ✓ “The average age of participants was 33.87 years (SD = 8.33), with an average tenure of 9.87 years (SD = 8.53).” — demographics of the participant sample
- p. 6 ✓ “Regarding the key dependent variables, the average self-rated score for work adaptability was 3.62 (SD = 1.03), and the average creativity score was 3.67 (SD = 0.92), suggesting that participants demonstrated moderately high levels of adaptability and creative behavior during the experimental tasks.” — descriptive statistics for dependent variables
- p. 6 ✓ “AI assistance was significantly and positively correlated with both employee creativity ( r = 0.347, p < 0.01) and work adaptability ( r = 0.436, p < 0.01).” — correlation between AI assistance and outcomes
- p. 6 ✓ “Moreover, creativity and work adaptability were also positively correlated ( r = 0.417, p < 0.01).” — correlation between creativity and work adaptability
- p. 6 ✓ “Across both task conditions, employees in the AI-assisted group reported significantly higher levels of adaptability ( M_AI = 4.065) than those in the non-assisted group ( M_noAI = 3.172), with a mean difference of 0.893 that was statistically significant at the 1 % level ( p < 0.01).” — main effect of AI assistance on work adaptability
- p. 7 ✓ “after accounting for individual characteristics, the effect of AI assistance on work adaptability remained significant ( β = 0.883, p < 0.01), and the effect size was highly consistent with the observed mean difference” — regression coefficient for AI assistance on work adaptability
- p. 7 ✓ “However, when AI assistance was provided, adaptability scores increased across both conditions-with a notably greater improvement in the complex task condition ( Δ 3 = 1.324) compared to the simple task condition ( Δ 2 = 0.463).” — improvement scores across task complexity conditions
- p. 7 ✓ “The coefficient of the interaction term was positive and significant ( β = 0.892, p < 0.01), indicating that the effect of AI becomes stronger as task complexity increases.” — interaction effect of AI assistance and task complexity
- p. 7 ✓ “The results indicated a power of 0.9997, suggesting that the current sample size is sufficient to reliably detect the moder ating role of task complexity in the relationship between AI assistance Table 2 Results of correlation” — statistical power for detecting moderation effect
- p. 8 ✓ “As shown in Table 3 (Models 5 and 6), AI significantly enhanced adaptability in both contexts, but the effect was substantially larger in the complex task condition ( β = 1.337, p < 0.01) than in the simple task condition ( β = 0.436, p < 0.01).” — subgroup regression effects by task complexity
- p. 8 ✓ “Results show that employees in the AI-assisted group reported significantly higher levels of creativity (M = 3.993) compared to those in the non-assisted group (M = 3.354), with a mean difference of 0.639 ( p < 0.01).” — main effect of AI assistance on employee creativity
- p. 8 ✓ “In Model 2 of Table 3 , AI assistance was found to have a significant direct effect on work adaptability ( β = 0.883, p < 0.01).” — direct effect of AI assistance on adaptability
- p. 8 ✓ “As shown in Model 7 of Table 4 , AI assistance also significantly enhanced employee creativity ( β = 0.641, p < 0.01).” — effect of AI assistance on creativity mediator
- p. 8 ✓ “When creativity was added to the model predicting adaptability (Model 10), the coefficient for AI assistance decreased to β = 0.711 ( p < 0.01), indicating partial mediation and supporting Hypothesis 3.” — mediated effect coefficient with creativity added
- p. 8 ✓ “The results showed a statistical power of 0.9941, indicating that the current sample size provides high power to detect the mediating role of creativity, thereby supporting the robustness of this effect.” — statistical power for the indirect mediation effect
- p. 8 ✓ “In simple tasks (Models 8 and 11), AI positively affected creativity ( β = 0.476, p < 0.01), and creativity in turn significantly predicted adaptability ( β = 0.189, p < 0.01).” — mediation paths in simple task conditions
- p. 8 ✓ “The mediation effect was even stronger under complex task conditions: AI significantly enhanced creativity ( β = 0.799, p < 0.01), which then exerted a larger effect on adaptability ( β = 0.307, p < 0.01).” — mediation paths in complex task conditions
- p. 8 ✓ “The total effect of AI on work adaptability was 0.883, with the direct effect accounting for 80.57 % (0.711) and the indirect effect via creativity contributing 19.43 % (0.171).” — decomposition of total effect into direct and indirect effects
- p. 8 ✓ “As shown in Fig. 8 , AI assistance had a more pronounced effect on the work adaptability of low-skill employees, particularly under complex task conditions ( Δ 9 = 1.681 for low-skill vs. Δ 7 = 0.966 for high-skill).” — heterogeneity of AI impact by baseline skill level
- p. 9 ✓ “The interaction term between AI assistance and task complexity was significantly positive in both groups, but was larger in the low-skill group (Low skill: β = 1.005, p < 0.01; High skill: β = 0.769, p < 0.01).” — interaction effect differences across skill level subgroups
- p. 9 ✓ “Additionally, a post hoc power analysis showed that the current design had a statistical power of 99.23 % for the low-skill group and 93.95 % for the high-skill group, indicating strong capability to detect the hypothesized effects.” — statistical power achieved in subgroup analyses
- p. 9 ✓ “A total of 20 employees were randomly selected, with five participants drawn from each of the four experimental groups.” — sample size and arm assignment for qualitative interviews

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on O1, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_raw | supporting | text | Raw difference of means |  | 3.172 |  |  | 4.065 |  |  | 0.893 | 0.893 | mean_difference | points |  |  |  | p < 0.01 |  |  | p. 6 ✓ “Across both task conditions, employees in the AI-assisted group reported significantly higher levels of adaptability ( M_AI = 4.065) than those in the non-assisted group ( M_noAI = 3.172), with a mean difference of 0.893 that was statistically significant at the 1 % level ( p < 0.01).” |  |
| est_1_ols_m2 | main | Table 3, col Model 2 All, row AI Assistance | OLS regression with controls |  |  |  |  |  |  | 408 | 0.883*** | 0.883 | regression_coefficient | points | 0.087 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 7 ✗ “0.883***” | p. 7 ✓ “after accounting for individual characteristics, the effect of AI assistance on work adaptability remained significant ( β = 0.883, p < 0.01)” |
| est_1_ols_m3 | robustness | Table 3, col Model 3 All, row AI Assistance | OLS regression with controls and task complexity |  |  |  |  |  |  | 408 | 0.882*** | 0.882 | regression_coefficient | points | 0.086 |  |  |  |  | Huber-White robust standard errors | p. 7 ✗ “0.882***” |  |
| est_1_ols_m10 | robustness | Table 4, panel Work Adaptability, col Model 10 All, row AI Assistance | OLS regression with controls and mediator |  |  |  |  |  |  | 408 | 0.711*** | 0.711 | regression_coefficient | points | 0.086 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 9 ✗ “0.711***” | p. 8 ✓ “When creativity was added to the model predicting adaptability (Model 10), the coefficient for AI assistance decreased to β = 0.711 ( p < 0.01)” |
| est_1_boot_total | robustness | Table 5, col Obs. Coeff., row Total Effect | Bootstrap analysis for total effect |  |  |  |  |  |  |  | 0.883 | 0.883 | regression_coefficient | points | 0.088 | [0.719, 1.064] |  |  |  |  | p. 10 ✗ “0.883” | p. 8 ✓ “The total effect of AI on work adaptability was 0.883” |
| est_1_boot_indirect | robustness | Table 5, col Obs. Coeff., row Indirect effects | Bootstrap analysis for indirect effect |  |  |  |  |  |  |  | 0.171 | 0.171 | regression_coefficient | points | 0.042 | [0.096, 0.256] |  |  |  |  | p. 10 ✗ “0.171” | p. 8 ✓ “and the indirect effect via creativity contributing 19.43 % (0.171).” |
| est_1_boot_direct | robustness | Table 5, col Obs. Coeff., row Direct Effect | Bootstrap analysis for direct effect |  |  |  |  |  |  |  | 0.711 | 0.711 | regression_coefficient | points | 0.087 | [0.543, 0.885] |  |  |  |  | p. 10 ✗ “0.711” | p. 8 ✓ “with the direct effect accounting for 80.57 % (0.711)” |

*Why est_1_ols_m2 is the main estimate:* Main regression model with preferred controls quoted in the text.

### E2 — In T1, T1 versus C on O1, for Simple Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_desc | supporting | Table 1, panel Work Adaptability, row Simple Task | Descriptive statistics | 102 | 3.42 | 1.0 | 102 | 3.88 | 0.79 | 204 |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “non-AI-assisted simple task group 102 3.42 1.00” |  |
| est_2_raw | supporting | text | Raw difference |  |  |  |  |  |  |  | 0.463 | 0.463 | mean_difference | points |  |  |  |  |  |  | p. 7 ✓ “with a notably greater improvement in the complex task condition ( Δ 3 = 1.324) compared to the simple task condition ( Δ 2 = 0.463).” |  |
| est_2_ols_m5 | main | Table 3, col Model 5 Simple Task, row AI Assistance | OLS regression with controls (Simple Task) |  |  |  |  |  |  | 204 | 0.436*** | 0.436 | regression_coefficient | points | 0.119 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 7 ✗ “0.436***” | p. 8 ✓ “than in the simple task condition ( β = 0.436, p < 0.01)” |
| est_2_ols_m4 | robustness | Table 3, col Model 4 All, row AI Assistance | OLS regression with interaction term (main effect of AI when Task Complexity=0) |  |  |  |  |  |  | 408 | 0.437*** | 0.437 | regression_coefficient | points | 0.118 |  |  |  |  | Huber-White robust standard errors | p. 7 ✗ “0.437***” |  |
| est_2_ols_m11 | robustness | Table 4, panel Work Adaptability, col Model 11 Simple Task, row AI Assistance | OLS regression with controls and creativity mediator (Simple Task) |  |  |  |  |  |  | 204 | 0.346*** | 0.346 | regression_coefficient | points | 0.117 |  |  |  |  | Huber-White robust standard errors | p. 9 ✗ “0.346***” |  |
| est_2_boot_total | robustness | Table 5, panel Simple Task, col Obs. Coeff., row Total Effect | Bootstrap analysis for total effect |  |  |  |  |  |  |  | 0.436 | 0.436 | regression_coefficient | points | 0.113 | [0.225, 0.671] |  |  |  |  | p. 10 ✗ “0.436” |  |
| est_2_boot_indirect | robustness | Table 5, panel Simple Task, col Obs. Coeff., row Indirect effects | Bootstrap analysis for indirect effect |  |  |  |  |  |  |  | 0.090 | 0.09 | regression_coefficient | points | 0.041 | [0.026, 0.185] |  |  |  |  | p. 10 ✗ “0.090” |  |
| est_2_boot_direct | robustness | Table 5, panel Simple Task, col Obs. Coeff., row Direct Effect | Bootstrap analysis for direct effect |  |  |  |  |  |  |  | 0.346 | 0.346 | regression_coefficient | points | 0.117 | [0.128, 0.587] |  |  |  |  | p. 10 ✗ “0.346” |  |

*Why est_2_ols_m5 is the main estimate:* Subgroup regression model for Simple Task quoted in the text.

### E3 — In T1, T1 versus C on O1, for Complex Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_desc | supporting | Table 1, panel Work Adaptability, row Complex Task | Descriptive statistics | 102 | 2.92 | 1.05 | 102 | 4.25 | 0.71 | 204 |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “non-AI-assisted complex task group 102 2.92 1.05” |  |
| est_3_raw | supporting | text | Raw difference |  |  |  |  |  |  |  | 1.324 | 1.324 | mean_difference | points |  |  |  |  |  |  | p. 7 ✓ “in the complex task condition ( Δ 3 = 1.324)” |  |
| est_3_ols_m6 | main | Table 3, col Model 6 Complex Task, row AI Assistance | OLS regression with controls (Complex Task) |  |  |  |  |  |  | 204 | 1.337*** | 1.337 | regression_coefficient | points | 0.118 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 7 ✗ “1.337***” | p. 8 ✓ “effect was substantially larger in the complex task condition ( β = 1.337, p < 0.01)” |
| est_3_ols_m12 | robustness | Table 4, panel Work Adaptability, col Model 12 Complex Task, row AI Assistance | OLS regression with controls and creativity mediator (Complex Task) |  |  |  |  |  |  | 204 | 1.091*** | 1.091 | regression_coefficient | points | 0.125 |  |  |  |  | Huber-White robust standard errors | p. 9 ✗ “1.091***” |  |
| est_3_boot_total | robustness | Table 5, panel Complex Task, col Obs. Coeff., row Total Effect | Bootstrap analysis for total effect |  |  |  |  |  |  |  | 1.337 | 1.337 | regression_coefficient | points | 0.117 | [1.133, 1.589] |  |  |  |  | p. 10 ✗ “1.337” |  |
| est_3_boot_indirect | robustness | Table 5, panel Complex Task, col Obs. Coeff., row Indirect effects | Bootstrap analysis for indirect effect |  |  |  |  |  |  |  | 0.245 | 0.245 | regression_coefficient | points | 0.075 | [0.104, 0.4] |  |  |  |  | p. 10 ✗ “0.245” |  |
| est_3_boot_direct | robustness | Table 5, panel Complex Task, col Obs. Coeff., row Direct Effect | Bootstrap analysis for direct effect |  |  |  |  |  |  |  | 1.091 | 1.091 | regression_coefficient | points | 0.124 | [0.841, 1.325] |  |  |  |  | p. 10 ✗ “1.091” |  |

*Why est_3_ols_m6 is the main estimate:* Subgroup regression model for Complex Task quoted in the text.

### E4 — In T1, T1 versus C on O1, for Complex vs Simple Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_ols_m4 | main | Table 3, col Model 4 All, row AI Assistance * Task Complexity | OLS regression interaction term |  |  |  |  |  |  | 408 | 0.892*** | 0.892 | interaction | points | 0.166 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 7 ✗ “0.892***” | p. 7 ✓ “The coefficient of the interaction term was positive and significant ( β = 0.892, p < 0.01), indicating that the effect of AI becomes stronger as task complexity increases.” |

*Why est_4_ols_m4 is the main estimate:* Main interaction regression model quoted in the text.

### E5 — In T1, T1 versus C on O2, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_raw | supporting | text | Raw difference of means |  | 3.354 |  |  | 3.993 |  |  | 0.639 | 0.639 | mean_difference | points |  |  |  | p < 0.01 |  |  | p. 8 ✓ “Results show that employees in the AI-assisted group reported significantly higher levels of creativity (M = 3.993) compared to those in the non-assisted group (M = 3.354), with a mean difference of 0.639 ( p < 0.01).” |  |
| est_5_ols_m7 | main | Table 4, panel Creativity, col Model 7 All, row AI Assistance | OLS regression with controls |  |  |  |  |  |  | 408 | 0.641*** | 0.641 | regression_coefficient | points | 0.084 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 9 ✗ “0.641***” | p. 8 ✓ “As shown in Model 7 of Table 4 , AI assistance also significantly enhanced employee creativity ( β = 0.641, p < 0.01).” |

*Why est_5_ols_m7 is the main estimate:* Main regression model with controls quoted in the text.

### E6 — In T1, T1 versus C on O2, for Simple Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_desc | supporting | Table 1, panel Creativity, row Simple Task | Descriptive statistics | 102 | 3.48 | 1.02 | 102 | 3.96 | 0.74 | 204 |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “non-AI-assisted simple task group 102 3.48 1.02” |  |
| est_6_ols_m8 | main | Table 4, panel Creativity, col Model 8 Simple Task, row AI Assistance | OLS regression with controls (Simple Task) |  |  |  |  |  |  | 204 | 0.476*** | 0.476 | regression_coefficient | points | 0.123 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 9 ✗ “0.476***” | p. 8 ✓ “In simple tasks (Models 8 and 11), AI positively affected creativity ( β = 0.476, p < 0.01)” |

*Why est_6_ols_m8 is the main estimate:* Subgroup regression model quoted in the text.

### E7 — In T1, T1 versus C on O2, for Complex Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_desc | supporting | Table 1, panel Creativity, row Complex Task | Descriptive statistics | 102 | 3.23 | 0.92 | 102 | 4.03 | 0.74 | 204 |  |  | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “non-AI-assisted complex task group 102 3.23 0.92” |  |
| est_7_ols_m9 | main | Table 4, panel Creativity, col Model 9 Complex Task, row AI Assistance | OLS regression with controls (Complex Task) |  |  |  |  |  |  | 204 | 0.799*** | 0.799 | regression_coefficient | points | 0.114 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 9 ✗ “0.799***” | p. 8 ✓ “AI significantly enhanced creativity ( β = 0.799, p < 0.01)” |

*Why est_7_ols_m9 is the main estimate:* Subgroup regression model quoted in the text.

### E8 — In T1, T1 versus C on O1, for Low Skill

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_ols_m13 | main | Table 6, col Model 13 Low Skill, row AI Assistance | OLS regression with controls (Low Skill) |  |  |  |  |  |  | 204 | 1.158*** | 1.158 | regression_coefficient | points | 0.127 |  |  |  |  | Huber-White robust standard errors | p. 12 ✗ “1.158***” |  |
| est_8_ols_m14 | robustness | Table 6, col Model 14 Low Skill, row AI Assistance | OLS regression with interaction term (Low Skill) |  |  |  |  |  |  | 204 | 0.660*** | 0.66 | regression_coefficient | points | 0.163 |  |  |  |  | Huber-White robust standard errors | p. 12 ✗ “0.660***” |  |

*Why est_8_ols_m13 is the main estimate:* Subgroup regression model for Low Skill.

### E9 — In T1, T1 versus C on O1, for High Skill

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_ols_m15 | main | Table 6, col Model 15 High Skill, row AI Assistance | OLS regression with controls (High Skill) |  |  |  |  |  |  | 204 | 0.603*** | 0.603 | regression_coefficient | points | 0.115 |  |  |  |  | Huber-White robust standard errors | p. 12 ✗ “0.603***” |  |
| est_9_ols_m16 | robustness | Table 6, col Model 16 High Skill, row AI Assistance | OLS regression with interaction term (High Skill) |  |  |  |  |  |  | 204 | 0.220 | 0.22 | regression_coefficient | points | 0.17 |  |  |  |  | Huber-White robust standard errors | p. 12 ✗ “0.220” |  |

*Why est_9_ols_m15 is the main estimate:* Subgroup regression model for High Skill.

### E10 — In T1, T1 versus C on O1, for Low Skill, Complex vs Simple Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_ols_m14 | main | Table 6, col Model 14 Low Skill, row AI Assistance* Task Complexity | OLS regression interaction term (Low Skill) |  |  |  |  |  |  | 204 | 1.005*** | 1.005 | interaction | points | 0.232 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 12 ✗ “1.005***” | p. 9 ✓ “The interaction term between AI assistance and task complexity was significantly positive in both groups, but was larger in the low-skill group (Low skill: β = 1.005, p < 0.01” |

*Why est_10_ols_m14 is the main estimate:* Interaction regression model for Low Skill quoted in the text.

### E11 — In T1, T1 versus C on O1, for High Skill, Complex vs Simple Task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_ols_m16 | main | Table 6, col Model 16 High Skill, row AI Assistance* Task Complexity | OLS regression interaction term (High Skill) |  |  |  |  |  |  | 204 | 0.769*** | 0.769 | interaction | points | 0.223 |  |  | p < 0.01 |  | Huber-White robust standard errors | p. 12 ✗ “0.769***” | p. 9 ✓ “High skill: β = 0.769, p < 0.01).” |

*Why est_11_ols_m16 is the main estimate:* Interaction regression model for High Skill quoted in the text.

### Effect estimates in the exhibits that belong to no estimand

- text, page 8: Effect of AI vs No AI on work adaptability for low-skill employees in complex tasks (Δ 9 = 1.681) and for high-skill employees in complex tasks (Δ 7 = 0.966).

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 408 (p. 5 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: work adaptability] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study includes a qualitative semi-structured interview component (n=20) which complements the field experiment." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Traffic management task" |
| task_label | "problem_solving_reasoning" (p. 5 ✓) |
| soc_major_group | "33" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The task combines a simple sub-task (processing violations) and a complex sub-task (adjudicating accidents) across the arms." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-AI-assisted" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "employees from the same traffic management bureau" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Employees completed all tasks manually without any system support." (p. 5 ✓) |
| arm_notes | "Aggregates both simple and complex task non-AI groups." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "employees from the same traffic management bureau" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to an intelligent case-handling system that provided tailored functionality based on task type." (p. 5 ✓) |
| arm_notes | "Aggregates both simple and complex task AI groups." |
| ai_model | "intelligent case-handling system" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 46 result row(s) (11 reference-arm rows, 16 marked main). Quotes found: 119/119.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Work adaptability | Full sample |  | reference |  |  | 3.172 |  |  |  |  | text |
| T1 | T1 | C | Work adaptability | Full sample |  | supporting |  |  | 4.065 |  | 0.893 |  | p < 0.01 | text |
| T1 | T1 | C | Work adaptability | Full sample |  | main | ✓ |  |  |  | 0.883*** | 0.087 | p < 0.01 | Table 3, col Model 2 All, row AI Assistance |
| T1 | T1 | C | Work adaptability | Full sample |  | robustness |  |  |  |  | 0.882*** | 0.086 |  | Table 3, col Model 3 All, row AI Assistance |
| T1 | T1 | C | Work adaptability | Full sample |  | robustness |  |  |  |  | 0.711*** | 0.086 | p < 0.01 | Table 4, panel Work Adaptability, col Model 10 All, row AI Assistance |
| T1 | T1 | C | Work adaptability | Full sample |  | robustness |  |  |  |  | 0.883 | 0.088 |  | Table 5, col Obs. Coeff., row Total Effect |
| T1 | T1 | C | Work adaptability | Full sample |  | robustness |  |  |  |  | 0.171 | 0.042 |  | Table 5, col Obs. Coeff., row Indirect effects |
| T1 | T1 | C | Work adaptability | Full sample |  | robustness |  |  |  |  | 0.711 | 0.087 |  | Table 5, col Obs. Coeff., row Direct Effect |
| T1 | C |  | Work adaptability | Simple Task |  | reference |  | 102 | 3.42 | 1.0 |  |  |  | Table 1, panel Work Adaptability, row Simple Task |
| T1 | T1 | C | Work adaptability | Simple Task |  | supporting |  | 102 | 3.88 | 0.79 |  |  |  | Table 1, panel Work Adaptability, row Simple Task |
| T1 | T1 | C | Work adaptability | Simple Task |  | supporting |  |  |  |  | 0.463 |  |  | text |
| T1 | T1 | C | Work adaptability | Simple Task |  | main | ✓ |  |  |  | 0.436*** | 0.119 | p < 0.01 | Table 3, col Model 5 Simple Task, row AI Assistance |
| T1 | T1 | C | Work adaptability | Simple Task |  | robustness |  |  |  |  | 0.437*** | 0.118 |  | Table 3, col Model 4 All, row AI Assistance |
| T1 | T1 | C | Work adaptability | Simple Task |  | robustness |  |  |  |  | 0.346*** | 0.117 |  | Table 4, panel Work Adaptability, col Model 11 Simple Task, row AI Assistance |
| T1 | T1 | C | Work adaptability | Simple Task |  | robustness |  |  |  |  | 0.436 | 0.113 |  | Table 5, panel Simple Task, col Obs. Coeff., row Total Effect |
| T1 | T1 | C | Work adaptability | Simple Task |  | robustness |  |  |  |  | 0.090 | 0.041 |  | Table 5, panel Simple Task, col Obs. Coeff., row Indirect effects |
| T1 | T1 | C | Work adaptability | Simple Task |  | robustness |  |  |  |  | 0.346 | 0.117 |  | Table 5, panel Simple Task, col Obs. Coeff., row Direct Effect |
| T1 | C |  | Work adaptability | Complex Task |  | reference |  | 102 | 2.92 | 1.05 |  |  |  | Table 1, panel Work Adaptability, row Complex Task |
| T1 | T1 | C | Work adaptability | Complex Task |  | supporting |  | 102 | 4.25 | 0.71 |  |  |  | Table 1, panel Work Adaptability, row Complex Task |
| T1 | T1 | C | Work adaptability | Complex Task |  | supporting |  |  |  |  | 1.324 |  |  | text |
| T1 | T1 | C | Work adaptability | Complex Task |  | main | ✓ |  |  |  | 1.337*** | 0.118 | p < 0.01 | Table 3, col Model 6 Complex Task, row AI Assistance |
| T1 | T1 | C | Work adaptability | Complex Task |  | robustness |  |  |  |  | 1.091*** | 0.125 |  | Table 4, panel Work Adaptability, col Model 12 Complex Task, row AI Assistance |
| T1 | T1 | C | Work adaptability | Complex Task |  | robustness |  |  |  |  | 1.337 | 0.117 |  | Table 5, panel Complex Task, col Obs. Coeff., row Total Effect |
| T1 | T1 | C | Work adaptability | Complex Task |  | robustness |  |  |  |  | 0.245 | 0.075 |  | Table 5, panel Complex Task, col Obs. Coeff., row Indirect effects |
| T1 | T1 | C | Work adaptability | Complex Task |  | robustness |  |  |  |  | 1.091 | 0.124 |  | Table 5, panel Complex Task, col Obs. Coeff., row Direct Effect |
| T1 | C |  | Work adaptability | Complex vs Simple Task |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Model 4 All, row AI Assistance * Task Complexity |
| T1 | T1 | C | Work adaptability | Complex vs Simple Task |  | main | ✓ |  |  |  | 0.892*** | 0.166 | p < 0.01 | Table 3, col Model 4 All, row AI Assistance * Task Complexity |
| T1 | C |  | Employee creativity | Full sample |  | reference |  |  | 3.354 |  |  |  |  | text |
| T1 | T1 | C | Employee creativity | Full sample |  | supporting |  |  | 3.993 |  | 0.639 |  | p < 0.01 | text |
| T1 | T1 | C | Employee creativity | Full sample |  | main | ✓ |  |  |  | 0.641*** | 0.084 | p < 0.01 | Table 4, panel Creativity, col Model 7 All, row AI Assistance |
| T1 | C |  | Employee creativity | Simple Task |  | reference |  | 102 | 3.48 | 1.02 |  |  |  | Table 1, panel Creativity, row Simple Task |
| T1 | T1 | C | Employee creativity | Simple Task |  | supporting |  | 102 | 3.96 | 0.74 |  |  |  | Table 1, panel Creativity, row Simple Task |
| T1 | T1 | C | Employee creativity | Simple Task |  | main | ✓ |  |  |  | 0.476*** | 0.123 | p < 0.01 | Table 4, panel Creativity, col Model 8 Simple Task, row AI Assistance |
| T1 | C |  | Employee creativity | Complex Task |  | reference |  | 102 | 3.23 | 0.92 |  |  |  | Table 1, panel Creativity, row Complex Task |
| T1 | T1 | C | Employee creativity | Complex Task |  | supporting |  | 102 | 4.03 | 0.74 |  |  |  | Table 1, panel Creativity, row Complex Task |
| T1 | T1 | C | Employee creativity | Complex Task |  | main | ✓ |  |  |  | 0.799*** | 0.114 | p < 0.01 | Table 4, panel Creativity, col Model 9 Complex Task, row AI Assistance |
| T1 | C |  | Work adaptability | Low Skill |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 13 Low Skill, row AI Assistance |
| T1 | T1 | C | Work adaptability | Low Skill |  | main | ✓ |  |  |  | 1.158*** | 0.127 |  | Table 6, col Model 13 Low Skill, row AI Assistance |
| T1 | T1 | C | Work adaptability | Low Skill |  | robustness |  |  |  |  | 0.660*** | 0.163 |  | Table 6, col Model 14 Low Skill, row AI Assistance |
| T1 | C |  | Work adaptability | High Skill |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 15 High Skill, row AI Assistance |
| T1 | T1 | C | Work adaptability | High Skill |  | main | ✓ |  |  |  | 0.603*** | 0.115 |  | Table 6, col Model 15 High Skill, row AI Assistance |
| T1 | T1 | C | Work adaptability | High Skill |  | robustness |  |  |  |  | 0.220 | 0.17 |  | Table 6, col Model 16 High Skill, row AI Assistance |
| T1 | C |  | Work adaptability | Low Skill, Complex vs Simple Task |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 14 Low Skill, row AI Assistance* Task Complexity |
| T1 | T1 | C | Work adaptability | Low Skill, Complex vs Simple Task |  | main | ✓ |  |  |  | 1.005*** | 0.232 | p < 0.01 | Table 6, col Model 14 Low Skill, row AI Assistance* Task Complexity |
| T1 | C |  | Work adaptability | High Skill, Complex vs Simple Task |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 16 High Skill, row AI Assistance* Task Complexity |
| T1 | T1 | C | Work adaptability | High Skill, Complex vs Simple Task |  | main | ✓ |  |  |  | 0.769*** | 0.223 | p < 0.01 | Table 6, col Model 16 High Skill, row AI Assistance* Task Complexity |

### Checks: 8 failing, 128 warnings

- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 3.88 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 0.79 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 4.25 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 0.71 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 3.96 does not appear in its quote
- **fail** `tasks[0].results[31].stats:sd` number_not_in_quote: sd = 0.74 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 4.03 does not appear in its quote
- **fail** `tasks[0].results[34].stats:sd` number_not_in_quote: sd = 0.74 does not appear in its quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.086 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.086 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.719 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.064 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.042 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.096 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.256 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.087 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.543 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.885 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.119 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.118 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.117 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.113 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.225 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.671 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.185 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.117 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.128 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.587 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.118 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.125 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.117 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:ci_low` number_on_page_not_in_quote: ci_low = 1.133 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.589 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.104 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.4 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.124 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.841 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:ci_high` number_on_page_not_in_quote: ci_high = 1.325 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.166 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 408 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.084 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.123 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.114 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.127 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.163 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 204 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 2 of 2
- estimands: 11 in both runs, 0 only here, 0 only in r2
- estimates: 35 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
