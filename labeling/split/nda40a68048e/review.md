# Split extraction, a trial — How and when organizational AI adoption improves employee innovation performance (nda40a68048e)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 188,758 input and 128,410 output tokens, about $1.92. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Study 1 Field Survey | A three-wave field survey evaluating the impact of organizational AI adoption on employee innovation performance among employees in technology, manufacturing, advertising, and media industries. | 516 employees in IT, manufacturing, advertising, and media industries | p. 12 ✓ “The data for this study were collected by delivering questionnaires to enterprises adopting AI, supported by the companies’ HR departments.” |
| T2 | Study 2 Field Survey | A three-wave field survey evaluating the impact of organizational AI adoption on employee innovation performance among service industry employees. | 354 employees from the service industry | p. 20 ✓ “Study 2 recruited employees from the service industry through the Chinese Credamo platform (www.Credamo.com).” |
| T3 | Study 3 Scenario Experiment | A scenario-based experiment manipulating organizational AI adoption and AI trust to evaluate their impact on employee innovation performance. | 210 service industry employees | p. 25 ✓ “We recruited service industry employees through the authors’ alumni network for a scenario-based experiment.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | Lower organizational AI adoption | Lower levels of organizational AI adoption | Employees in IT, manufacturing, advertising, and media industries |  |  | p. 12 ✓ “At Time 1, employees evaluated the organizational AI adoption, AI trust, and demographic information.” |
| T1 | T1 |  |  | Higher organizational AI adoption | Higher levels of organizational AI adoption | Employees in IT, manufacturing, advertising, and media industries |  |  | p. 13 ✓ “Organizational AI adoption was measured with a three-item scale adapted from Wang et al. (2016).” |
| C2 | T2 | yes | other | Lower organizational AI adoption | Lower levels of organizational AI adoption | Employees from the service industry |  |  | p. 20 ✓ “At Time 1, employees evaluated the organizational AI adoption, AI trust, and control variables.” |
| T2 | T2 |  |  | Higher organizational AI adoption | Higher levels of organizational AI adoption | Employees from the service industry |  |  | p. 20 ✓ “We measured organizational AI adoption (α = 0.855), perceived AI support (α = 0.903), perceived AI replacement (α = 0.890), employee innovation performance (α = 0.946), and AI trust (α = 0.925) using the same scales as in Study 1.” |
| C3 | T3 | yes | other_ai | Low organizational AI adoption condition | Low organizational AI adoption scenario vignette with occasional AI use | Service industry employees |  |  | p. 39 ✓ “Suppose you work as a frontline server at a chain restaurant. At the restaurant where you work, AI machines have been introduced.” |
| T3 | T3 |  |  | High organizational AI adoption condition | High organizational AI adoption scenario vignette with frequent AI use | Service industry employees |  |  | p. 39 ✓ “Suppose you work as a frontline server at a chain restaurant. At the restaurant where you work, many AI machines have been introduced.” |
| C4 | T3 | yes | other | Low AI trust condition | Low AI trust scenario vignette with opaque decision processes | Service industry employees |  |  | p. 40 ✓ “The AI machines you interact with in your daily work are highly capable and play an important role in service decisions, but their decision processes are often opaque” |
| T4 | T3 |  |  | High AI trust condition | High AI trust scenario vignette with reliable AI performance | Service industry employees |  |  | p. 40 ✓ “The AI machines you interact with in your daily work perform reliably and consistently. They accurately analyze customer needs, follow service procedures” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_PAS | Perceived AI support | scale | up | subjective |  | secondary_outcome | worker | Self-reported using a six-item scale | p. 13 ✓ “Perceived AI support was measured with a six-item scale developed by Kong et al. (2024).” |
| O_PAR | Perceived AI replacement | scale | down | subjective |  | secondary_outcome | worker | Self-reported using a four-item scale | p. 13 ✓ “Perceived AI replacement was measured with a four-item scale developed by Brougham and Haar (2018).” |
| O_EIP | Employee innovation performance | scale | up | subjective |  | other | worker | Self-reported using a nine-item scale | p. 13 ✓ “Employee innovation performance was measured using a nine-item scale developed by Zhou and George (2001)” |
| O_OAI | Organizational AI adoption manipulation check | scale | up | subjective |  | adoption_usage | worker | Self-reported using a survey scale for manipulation check | p. 26 ✓ “They also assessed organizational AI adoption and AI trust to conduct manipulation tests.” |
| O_AT | AI trust manipulation check | scale | up | subjective |  | secondary_outcome | worker | Self-reported using an eleven-item scale for manipulation check | p. 13 ✓ “AI trust was measured with an eleven-item scale developed by Chowdhury et al. (2022).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_EIP_Main | T1 | T1 vs C | O_EIP | full sample |  | dose |  | Table 4, Table 5 | In T1, T1_T1 versus T1_C on O_EIP | p. 16 ✓ “The results of Model 2 indicate that organizational AI adoption was associated with employee innovation performance” |
| E_T1_PAS_Main | T1 | T1 vs C | O_PAS | full sample |  | dose |  | Table 4, Table 5, Table 6 | In T1, T1_T1 versus T1_C on O_PAS | p. 16 ✓ “The results of Model 8 indicated that organizational AI adoption was positively associated with perceived AI support” |
| E_T1_PAR_Main | T1 | T1 vs C | O_PAR | full sample |  | dose |  | Table 4, Table 5, Table 6 | In T1, T1_T1 versus T1_C on O_PAR | p. 16 ✓ “The results of Model 10 indicated that organizational AI adoption was positively associated with perceived AI replacement” |
| E_T1_PAS_Int | T1 | T1 vs C | O_PAS | high level vs low level of AI trust |  | interaction |  | Table 7 | In T1, T1_T1 versus T1_C on O_PAS, for high level vs low level of AI trust | p. 16 ✓ “The results show that the interaction term had a significant positive effect on perceived AI support” |
| E_T1_PAS_High | T1 | T1 vs C | O_PAS | high level of AI trust |  | dose |  | Figure 2 | In T1, T1_T1 versus T1_C on O_PAS, for high level of AI trust | p. 18 ✓ “The positive relationship between organizational AI adoption and perceived AI support was stronger at a high level of AI trust” |
| E_T1_PAS_Low | T1 | T1 vs C | O_PAS | low level of AI trust |  | dose |  | Figure 2 | In T1, T1_T1 versus T1_C on O_PAS, for low level of AI trust | p. 18 ✓ “but not at a low level of AI trust (b = 0.028, t = 0.7627, p > 0.05).” |
| E_T1_PAR_Int | T1 | T1 vs C | O_PAR | high level vs low level of AI trust |  | interaction |  | Table 7 | In T1, T1_T1 versus T1_C on O_PAR, for high level vs low level of AI trust | p. 18 ✓ “The results show that the interaction term had a significant negative effect on perceived AI replacement” |
| E_T1_PAR_High | T1 | T1 vs C | O_PAR | high level of AI trust |  | dose |  | Figure 3 | In T1, T1_T1 versus T1_C on O_PAR, for high level of AI trust | p. 18 ✓ “than at a high level of AI trust (b = 0.270, t = 8.2806, p < 0.001).” |
| E_T1_PAR_Low | T1 | T1 vs C | O_PAR | low level of AI trust |  | dose |  | Figure 3 | In T1, T1_T1 versus T1_C on O_PAR, for low level of AI trust | p. 18 ✓ “The positive relationship between organizational AI adoption and perceived AI replacement was stronger at a low level of AI trust” |
| E_T1_EIP_PAS_Int | T1 | T1 vs C | O_EIP | high level vs low level of AI trust |  | interaction |  | Table 8 | In T1, T1_T1 versus T1_C on O_EIP, for high level vs low level of AI trust | p. 18 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI support at high versus low levels of AI trust was not significant” |
| E_T1_EIP_PAS_High | T1 | T1 vs C | O_EIP | high level of AI trust |  | dose |  | Table 8 | In T1, T1_T1 versus T1_C on O_EIP, for high level of AI trust | p. 18 ✓ “Table 8. Results of mediation effect tests with moderation in Study 1.” |
| E_T1_EIP_PAS_Low | T1 | T1 vs C | O_EIP | low level of AI trust |  | dose |  | Table 8 | In T1, T1_T1 versus T1_C on O_EIP, for low level of AI trust | p. 18 ✓ “Table 8. Results of mediation effect tests with moderation in Study 1.” |
| E_T1_EIP_PAR_Int | T1 | T1 vs C | O_EIP | high level vs low level of AI trust |  | interaction |  | Table 8 | In T1, T1_T1 versus T1_C on O_EIP, for high level vs low level of AI trust | p. 19 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI replacement at high versus low levels of AI trust was significant” |
| E_T1_EIP_PAR_High | T1 | T1 vs C | O_EIP | high level of AI trust |  | dose |  | Table 8 | In T1, T1_T1 versus T1_C on O_EIP, for high level of AI trust | p. 19 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI replacement at high versus low levels of AI trust was significant” |
| E_T1_EIP_PAR_Low | T1 | T1 vs C | O_EIP | low level of AI trust |  | dose |  | Table 8 | In T1, T1_T1 versus T1_C on O_EIP, for low level of AI trust | p. 19 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI replacement at high versus low levels of AI trust was significant” |
| E_T2_EIP_Main | T2 | T2 vs C2 | O_EIP | full sample |  | dose |  | Table 12, Table 13 | In T2, T2_T1 versus T2_C on O_EIP | p. 22 ✓ “Our results revealed that organizational AI adoption was positively associated with employee innovation performance” |
| E_T2_PAS_Main | T2 | T2 vs C2 | O_PAS | full sample |  | dose |  | Table 12, Table 13 | In T2, T2_T1 versus T2_C on O_PAS | p. 22 ✓ “Organizational AI adoption was positively associated with both perceived AI support (β = 0.250, p < 0.001) and perceived AI replacement (β = 0.180, p < 0.01).” |
| E_T2_PAR_Main | T2 | T2 vs C2 | O_PAR | full sample |  | dose |  | Table 12, Table 13 | In T2, T2_T1 versus T2_C on O_PAR | p. 22 ✓ “Organizational AI adoption was positively associated with both perceived AI support (β = 0.250, p < 0.001) and perceived AI replacement (β = 0.180, p < 0.01).” |
| E_T2_PAS_Int | T2 | T2 vs C2 | O_PAS | higher levels vs lower levels of AI trust |  | interaction |  | Table 13 | In T2, T2_T1 versus T2_C on O_PAS, for higher levels vs lower levels of AI trust | p. 22 ✓ “Our results revealed that the interaction term between organizational AI adoption and AI trust significantly affected perceived AI support” |
| E_T2_PAS_High | T2 | T2 vs C2 | O_PAS | higher levels of AI trust |  | dose |  | Figure 4 | In T2, T2_T1 versus T2_C on O_PAS, for higher levels of AI trust | p. 22 ✓ “We drew simple slope tests and plotted interactions in Figures 4 and 5.” |
| E_T2_PAS_Low | T2 | T2 vs C2 | O_PAS | lower levels of AI trust |  | dose |  | Figure 4 | In T2, T2_T1 versus T2_C on O_PAS, for lower levels of AI trust | p. 22 ✓ “We drew simple slope tests and plotted interactions in Figures 4 and 5.” |
| E_T2_PAR_Int | T2 | T2 vs C2 | O_PAR | higher levels vs lower levels of AI trust |  | interaction |  | Table 13 | In T2, T2_T1 versus T2_C on O_PAR, for higher levels vs lower levels of AI trust | p. 22 ✓ “and perceived AI replacement (β = −0.366, p < 0.05). We drew simple slope tests and plotted interactions” |
| E_T2_PAR_High | T2 | T2 vs C2 | O_PAR | higher levels of AI trust |  | dose |  | Figure 5 | In T2, T2_T1 versus T2_C on O_PAR, for higher levels of AI trust | p. 22 ✓ “We drew simple slope tests and plotted interactions in Figures 4 and 5.” |
| E_T2_PAR_Low | T2 | T2 vs C2 | O_PAR | lower levels of AI trust |  | dose |  | Figure 5 | In T2, T2_T1 versus T2_C on O_PAR, for lower levels of AI trust | p. 22 ✓ “We drew simple slope tests and plotted interactions in Figures 4 and 5.” |
| E_T2_EIP_PAS_Int | T2 | T2 vs C2 | O_EIP | higher levels vs lower levels of AI trust |  | interaction |  | Table 14 | In T2, T2_T1 versus T2_C on O_EIP, for higher levels vs lower levels of AI trust | p. 22 ✓ “with significant differences (index = 0.115, 95% CI [0.027, 0.254]).” |
| E_T2_EIP_PAS_High | T2 | T2 vs C2 | O_EIP | higher levels of AI trust |  | dose |  | Table 14 | In T2, T2_T1 versus T2_C on O_EIP, for higher levels of AI trust | p. 22 ✓ “organizational AI adoption had significant indirect effect on employee innovation performance via perceived AI support at higher levels of AI trust” |
| E_T2_EIP_PAS_Low | T2 | T2 vs C2 | O_EIP | lower levels of AI trust |  | dose |  | Table 14 | In T2, T2_T1 versus T2_C on O_EIP, for lower levels of AI trust | p. 22 ✓ “but not at lower levels (indirect effect = 0.034, 95% CI [−0.023, 0.117])” |
| E_T2_EIP_PAR_Int | T2 | T2 vs C2 | O_EIP | higher levels vs lower levels of AI trust |  | interaction |  | Table 14 | In T2, T2_T1 versus T2_C on O_EIP, for higher levels vs lower levels of AI trust | p. 22 ✓ “with significant differences (index = 0.145, 95% CI [0.038, 0.270]).” |
| E_T2_EIP_PAR_High | T2 | T2 vs C2 | O_EIP | higher levels of AI trust |  | dose |  | Table 14 | In T2, T2_T1 versus T2_C on O_EIP, for higher levels of AI trust | p. 22 ✓ “but not at higher levels (indirect effect = 0.014, 95% CI [−0.071, 0.087])” |
| E_T2_EIP_PAR_Low | T2 | T2 vs C2 | O_EIP | lower levels of AI trust |  | dose |  | Table 14 | In T2, T2_T1 versus T2_C on O_EIP, for lower levels of AI trust | p. 22 ✓ “Similarly, organizational AI adoption had significant indirect effect on employee innovation performance via perceived AI replacement at lower levels of AI trust” |
| E_T3_EIP_Main | T3 | T3 vs C3 | O_EIP | full sample |  | dose |  | Table 15 | In T3, T3_T1 versus T3_C on O_EIP | p. 26 ✓ “According to Table 13, organizational AI adoption manipulation is positively related to employee innovation performance” |
| E_T3_PAS_Main | T3 | T3 vs C3 | O_PAS | full sample |  | dose |  | Table 15 | In T3, T3_T1 versus T3_C on O_PAS | p. 26 ✓ “We employed path analysis utilizing Mplus 8.3 software to evaluate the hypotheses, with the comprehensive results displayed in Table 15.” |
| E_T3_PAR_Main | T3 | T3 vs C3 | O_PAR | full sample |  | dose |  | Table 15 | In T3, T3_T1 versus T3_C on O_PAR | p. 26 ✓ “We employed path analysis utilizing Mplus 8.3 software to evaluate the hypotheses, with the comprehensive results displayed in Table 15.” |
| E_T3_PAS_Int | T3 | T3 vs C3 | O_PAS | high AI trust condition vs low AI trust condition |  | interaction |  | Table 15 | In T3, T3_T1 versus T3_C on O_PAS, for high AI trust condition vs low AI trust condition | p. 26 ✓ “The interaction between organizational AI adoption manipulation and AI trust manipulation had a significant positive effect on perceived AI support” |
| E_T3_PAS_High | T3 | T3 vs C3 | O_PAS | high AI trust condition |  | dose |  | Figure 6 | In T3, T3_T1 versus T3_C on O_PAS, for high AI trust condition | p. 26 ✓ “under the high AI trust condition, the average level of perceived AI support in the high organizational AI adoption condition” |
| E_T3_PAS_Low | T3 | T3 vs C3 | O_PAS | low AI trust condition |  | dose |  | Figure 6 | In T3, T3_T1 versus T3_C on O_PAS, for low AI trust condition | p. 26 ✓ “Under the low AI trust condition, the average level of perceived AI support in the high organizational AI adoption condition” |
| E_T3_PAR_Int | T3 | T3 vs C3 | O_PAR | high AI trust condition vs low AI trust condition |  | interaction |  | Table 15 | In T3, T3_T1 versus T3_C on O_PAR, for high AI trust condition vs low AI trust condition | p. 26 ✓ “The interaction between organizational AI adoption manipulation and AI trust manipulation had a significant negative effect on perceived AI replacement” |
| E_T3_PAR_High | T3 | T3 vs C3 | O_PAR | high AI trust condition |  | dose |  | Figure 7 | In T3, T3_T1 versus T3_C on O_PAR, for high AI trust condition | p. 26 ✓ “Under the high AI trust condition, although the average level of perceived AI replacement in the high organizational AI adoption condition” |
| E_T3_PAR_Low | T3 | T3 vs C3 | O_PAR | low AI trust condition |  | dose |  | Figure 7 | In T3, T3_T1 versus T3_C on O_PAR, for low AI trust condition | p. 26 ✓ “under the low AI trust condition, the average level of perceived AI replacement in the high organizational AI adoption condition” |
| E_T3_EIP_PAS_Int | T3 | T3 vs C3 | O_EIP | high AI trust condition vs low AI trust condition |  | interaction |  |  | In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition vs low AI trust condition | p. 28 ✓ “The indirect effect of organizational AI adoption manipulation on employee innovation performance via perceived AI support was stronger at high levels of AI trust” |
| E_T3_EIP_PAS_High | T3 | T3 vs C3 | O_EIP | high AI trust condition |  | dose |  |  | In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition | p. 28 ✓ “than at low levels (indirect effect = 0.004, 95% CI [−0.041, 0.065]), with significant differences (diff = 0.219, 95% CI [0.065, 0.424]).” |
| E_T3_EIP_PAS_Low | T3 | T3 vs C3 | O_EIP | low AI trust condition |  | dose |  |  | In T3, T3_T1 versus T3_C on O_EIP, for low AI trust condition | p. 28 ✓ “than at low levels (indirect effect = 0.004, 95% CI [−0.041, 0.065]), with significant differences (diff = 0.219, 95% CI [0.065, 0.424]).” |
| E_T3_EIP_PAR_Int | T3 | T3 vs C3 | O_EIP | high AI trust condition vs low AI trust condition |  | interaction |  |  | In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition vs low AI trust condition | p. 28 ✓ “The indirect effect of organizational AI adoption on employee innovation performance via perceived AI replacement was stronger at low levels of AI trust” |
| E_T3_EIP_PAR_Low | T3 | T3 vs C3 | O_EIP | low AI trust condition |  | dose |  |  | In T3, T3_T1 versus T3_C on O_EIP, for low AI trust condition | p. 28 ✓ “than at high levels (indirect effect = −0.390, 95% CI [−0.619, −0.211]), with significant differences (diff = 0.457, 95% CI [0.215, 0.720]).” |
| E_T3_EIP_PAR_High | T3 | T3 vs C3 | O_EIP | high AI trust condition |  | dose |  |  | In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition | p. 28 ✓ “than at high levels (indirect effect = −0.390, 95% CI [−0.619, −0.211]), with significant differences (diff = 0.457, 95% CI [0.215, 0.720]).” |
| E_T3_OAI_ManCheck | T3 | T3 vs C3 | O_OAI | full sample |  | dose |  |  | In T3, T3_T1 versus T3_C on O_OAI | p. 26 ✓ “participants in the high organizational AI adoption condition (M = 4.245, SD = 0.597) rated organizational AI adoption significantly higher than those in the low organizational AI adoption condition” |
| E_T3_AT_ManCheck | T3 | T4 vs C4 | O_AT | full sample |  | other |  |  | In T3, T3_T2 versus T3_C2 on O_AT | p. 26 ✓ “Similarly, participants in the high AI trust condition (M = 3.924, SD = 0.617) rated AI trust significantly higher than those in the low AI trust condition” |

## b. The exhibits as printed

### Table 1 (p. 13) — Table 1. Sample normal distribution test in Study 1.

Cells found on the page: 35/35 (table_cells).

| Variable | Minimum value | Maximum value | Skewness | Kurtosis | VIF | CR | AVE |
|---|---|---|---|---|---|---|---|
| OAI | 1.640 | 4.912 | −0.913 | 0.954 | 2.224 | 0.948 | 0.602 |
| AT | 1.020 | 4.798 | −1.066 | 0.022 | 1.023 | 0.903 | 0.610 |
| PAS | 1.440 | 4.563 | −1.055 | 0.236 | 3.653 | 0.841 | 0.544 |
| PAR | 1.472 | 4.771 | −1.032 | 0.244 | 2.431 | 0.847 | 0.566 |
| EIP | 1.241 | 4.452 | −1.032 | 0.232 | 2.586 | 0.845 | 0.562 |

*Notes:* Note: N = 516; OAI stands for organizational AI adoption; AT stands for AI trust; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance.

### Table 2 (p. 14) — Table 2. HTMT results for discriminant validity in Study 1.

Cells found on the page: 10/10 (table_cells).

| Variables | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| OAI |  |  |  |  |  |
| PAS | 0.513 |  |  |  |  |
| PAR | 0.352 | −0.127 |  |  |  |
| EIP | 0.527 | 0.565 | −0.298 |  |  |
| AT | 0.584 | 0.736 | −0.183 | 0.577 |  |

*Notes:* Note: N = 516. OAI stands for organizational AI adoption; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance; AT stands for AI trust.

### Table 3 (p. 14) — Table 3. The results of confirmatory factor analysis in Study 1.

Cells found on the page: 35/35 (table_cells).

| Model | Factor structure | χ2/df | IFI | TLI | CFI | PNFI | AGFI | RMSEA |
|---|---|---|---|---|---|---|---|---|
| Five-factor | OIA, AT, PAS, PAR, EIP | 3.131 | 0.952 | 0.944 | 0.952 | 0.802 | 0.866 | 0.066 |
| Four-factor | OIA, AT + PAS, PAR, EIP | 5.173 | 0.905 | 0.891 | 0.904 | 0.777 | 0.77 | 0.092 |
| Three-factor | X, AT + PAS + PAR, EIP | 10.303 | 0.784 | 0.757 | 0.784 | 0.684 | 0.593 | 0.138 |
| Two-factor | X + AT + PAS + PAR, EIP | 13.776 | 0.701 | 0.667 | 0.700 | 0.617 | 0.493 | 0.161 |
| One-factor | X + AT + PAS + PAR + EIP | 21.357 | 0.521 | 0.469 | 0.520 | 0.460 | 0.279 | 0.203 |

*Notes:* Note, N = 516; OAI stands for organizational AI adoption; AT stands for AI trust; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance.

### Table 4 (p. 15) — Table 4. Mean, standard deviation, and correlation coefficient analysis of variables in Study 1

Cells found on the page: 60/60 (table_cells).

|  | M | SD | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.Age | 1.31 | 0.464 | 1 |  |  |  |  |  |  |  |  |  |  |
| 2.Gender | 2.30 | 0.747 | 0.001 | 1 |  |  |  |  |  |  |  |  |  |
| 3.Education | 2.10 | 0.683 | 0.032 | 0.002 | 1 |  |  |  |  |  |  |  |  |
| 4.Years of experience | 1.70 | 0.957 | 0.123** | 0.141** | 0.086 | 1 |  |  |  |  |  |  |  |
| 5.Size | 1.77 | 1.035 | −0.028 | −0.328** | 0.207** | 0.003 | 1 |  |  |  |  |  |  |
| 6.Industry | 5.90 | 4.408 | −0.020 | 0.113* | −0.105* | 0.022 | −0.165** | 1 |  |  |  |  |  |
| 7. OAI | 3.16 | 0.840 | 0.076 | 0.049 | 0.087 | 0.062 | −0.038 | −0.068 | 1 |  |  |  |  |
| 8. AT | 3.51 | 0.782 | 0.067 | 0.044 | 0.056 | 0.102* | −0.005 | −0.055 | 0.528*** | 1 |  |  |  |
| 9. PAS | 3.79 | 0.638 | −0.004 | 0.037 | 0.063 | 0.016 | 0.023 | −0.004 | 0.471*** | 0.692*** | 1 |  |  |
| 10.PAR | 2.79 | 0.509 | 0.042 | −0.032 | −0.016 | −0.021 | −0.020 | −0.076 | 0.302*** | −0.165** | −0.104* | 1 |  |
| 11.EIP | 3.52 | 0.731 | 0.043 | 0.057 | 0.103* | 0.023 | 0.004 | 0.019 | 0.480*** | 0.479*** | 0.518*** | −0.272*** | 1 |

*Notes:* Note: N = 516. OAI stands for organizational AI adoption; AT stands for AI trust; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance. *p < 0.05, **p < 0.01, ***p < 0.001.

### Table 5 (p. 17) — Table 5. Results of regression analysis of main and mediating effects in Study 1.

Cells found on the page: 60/60 (table_cells).

| Variables | Employee innovation performance M1 | Employee innovation performance M2 | Employee innovation performance M3 | Employee innovation performance M4 | Employee innovation performance M5 | Employee innovation performance M6 | Perceived AI support M7 | Perceived AI support M8 | Perceived AI replacement M9 | Perceived AI replacement M10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Age | 0.040 | 0.010 | 0.043 | 0.023 | 0.052 | 0.020 | −0.006 | −0.036 | 0.042 | 0.023 |
| Gender | 0.056 | 0.040 | 0.033 | 0.030 | 0.047 | 0.020 | 0.044 | 0.029 | −0.033 | −0.043 |
| Education | 0.102* | 0.062 | 0.073 | 0.056 | 0.098* | 0.043* | 0.058 | 0.017 | −0.016 | −0.042 |
| Years of experience | 0.001 | −0.020 | −0.002 | −0.014 | −0.004 | −0.034 | 0.006 | −0.015 | −0.018 | −0.032 |
| Corporate size | 0.006 | 0.033 | −0.007 | 0.014 | −0.004 | 0.022 | 0.025 | 0.052 | −0.039 | −0.023 |
| Industry | 0.026 | 0.060 | 0.025 | 0.047 | 0.004 | 0.034 | 0.001 | 0.035 | −0.079 | −0.058 |
| OAI |  | 0.479*** |  | 0.302*** |  | 0.617*** |  | 0.476*** |  | 0.303*** |
| PAS |  |  | 0.512*** | 0.371*** |  |  |  |  |  |  |
| PAR |  |  |  |  | −0.271*** | −0.455*** |  |  |  |  |
| R2 | 0.016 | 0.240 | 0.277 | 0.346 | 0.089 | 0.426 | 0.006 | 0.227 | 0.010 | 0.100 |
| ΔR2 | 0.016 | 0.224 | 0.261 | 0.106 | 0.073 | 0.186 | 0.006 | 0.221 | 0.010 | 0.090 |
| F | 1.314 | 21.858*** | 26.515*** | 32.035*** | 6.733*** | 44.96*** | 0.483 | 20.333*** | 0.843 | 7.693*** |

*Notes:* Note: *p < 0.05, **p < 0.01, ***p < 0.001. (two-tailed test). The results in the table are standardized coefficients.

### Table 6 (p. 18) — Table 6. Results of the mediation effect test in Study 1.

Cells found on the page: 24/24 (table_cells).

| Variables | Effect | Boot SE | Boot LLCI | Boot ULCI |
|---|---|---|---|---|
| Perceived AI support Total effect | 0.4168 | 0.0392 | 0.3403 | 0.4938 |
| Perceived AI support Direct effect | 0.2632 | 0.0360 | 0.1937 | 0.3343 |
| Perceived AI support Indirect effect | 0.1536 | 0.0253 | 0.1062 | 0.2053 |
| Perceived AI replacement Total effect | 0.4168 | 0.0392 | 0.3403 | 0.4938 |
| Perceived AI replacement Direct effect | 0.5368 | 0.0401 | 0.4581 | 0.6149 |
| Perceived AI replacement Indirect effect | −0.1201 | 0.0204 | −0.1618 | −0.0825 |

### Table 7 (p. 18) — Table 7. Moderated effects regression results in Study 1.

Cells found on the page: 60/60 (table_cells).

| Variables | Perceived AI support M11 | Perceived AI support M12 | Perceived AI support M13 | Perceived AI replacement M14 | Perceived AI replacement M15 | Perceived AI replacement M16 |
|---|---|---|---|---|---|---|
| Age | −0.006 | −0.048 | −0.047 | 0.042 | 0.031 | 0.030 |
| Gender | 0.044 | 0.018 | 0.018 | −0.033 | −0.035 | −0.036 |
| Education | 0.058 | 0.018 | 0.013 | −0.016 | −0.042 | −0.036 |
| Years of experience | 0.006 | −0.056 | −0.051 | −0.018 | −0.002 | −0.007 |
| Corporate size | 0.025 | 0.040 | 0.049 | −0.039 | −0.014 | −0.024 |
| Industry | 0.001 | 0.047 | 0.042 | −0.079 | −0.066 | −0.060 |
| Organizational AI adoption |  | 0.152*** | 0.135*** |  | 0.538*** | 0.556*** |
| AI trust |  | 0.622*** | 0.659*** |  | −0.450*** | −0.492*** |
| Organizational AI adoption × AI trust |  |  | 0.122*** |  |  | −0.137*** |
| R2 | 0.006 | 0.504 | 0.517 | 0.010 | 0.245 | 0.262 |
| ΔR2 | 0.006 | 0.498 | 0.014 | 0.010 | 0.235 | 0.017 |
| F | 0.483 | 61.392*** | 57.519*** | 0.843 | 19.633*** | 19.087*** |

*Notes:* Note: *p < 0.05, **p < 0.01, ***p < 0.001. (two-tailed test). The results in the table are standardized coefficients.

### Table 8 (p. 20) — Table 8. Results of mediation effect tests with moderation in Study 1.

Cells found on the page: 36/36 (table_cells).

| Mediators | Moderator | Effect | Boot SE | Boot LLCI | Boot ULCI |
|---|---|---|---|---|---|
| Perceived AI support | M-1SD | 0.0120 | 0.0281 | −0.0413 | 0.0677 |
|  | M | 0.0437 | 0.0147 | 0.0160 | 0.0738 |
|  | M + 1SD | 0.0754 | 0.0175 | 0.0411 | 0.1107 |
|  | Index | 0.0405 | 0.0232 | −0.0043 | 0.0862 |
| Perceived AI replacement | M-1SD | −0.2642 | 0.0357 | −0.3397 | −0.1987 |
|  | M | −0.2203 | 0.0309 | −0.2845 | −0.1639 |
|  | M + 1SD | −0.1765 | 0.0323 | −0.2443 | −0.1176 |
|  | Index | 0.0560 | 0.0183 | 0.0221 | 0.0948 |

### Table 9 (p. 21) — Table 9. Descriptive statistics of the sample data in Study 2.

Cells found on the page: 56/56 (table_cells).

| Variables | Type | Frequency | Effective percentage |
|---|---|---|---|
| Gender | Male | 180 | 50.85 |
|  | Female | 174 | 49.15 |
| Age | 25 years old and below | 90 | 25.42 |
|  | 26–35 years old | 136 | 38.42 |
|  | 36–45 years old | 118 | 33.33 |
|  | 46 years old and above | 10 | 2.82 |
| Education | specialists and below | 90 | 25.42 |
|  | bachelor’s degrees | 157 | 44.35 |
|  | master’s degrees | 93 | 26.27 |
|  | doctoral degrees and above | 14 | 3.95 |
| Years of experience | under 3 years | 83 | 23.45 |
|  | 3–5 years | 86 | 24.29 |
|  | 6–10 years | 123 | 34.75 |
|  | More than 10 years | 62 | 17.51 |
| Rank | Grassroots employees | 234 | 66.1 |
|  | Middle management | 93 | 26.27 |
|  | Senior management | 27 | 7.63 |
| Industry | Accommodation services | 98 | 27.68 |
|  | Food and Beverage services | 71 | 20.06 |
|  | Education and Training services | 54 | 15.25 |
|  | Financial and Insurance services | 41 | 11.58 |
|  | Healthcare services | 38 | 10.73 |
|  | Transportation services | 28 | 7.91 |
|  | Others | 24 | 6.78 |

*Notes:* Note: N = 354

### Table 10 (p. 22) — Table 10. HTMT results for discriminant validity in Study 2.

Cells found on the page: 10/10 (table_cells).

| Variables | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| OAI |  |  |  |  |  |
| PAS | 0.389 |  |  |  |  |
| PAR | 0.245 | 0.266 |  |  |  |
| EIP | 0.321 | 0.295 | −0.213 |  |  |
| AT | 0.230 | 0.570 | 0.088 | 0.169 |  |

*Notes:* Note: N = 354. OAI stands for organizational AI adoption; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance; AT stands for AI trust.

### Table 11 (p. 22) — Table 11. The results of confirmatory factor analysis in Study 2.

Cells found on the page: 35/35 (table_cells).

| Models | Factor structure | χ2 | df | χ2/df | CFI | TLI | SRMR | RMSEA |
|---|---|---|---|---|---|---|---|---|
| Five-factor | OIA, PAS, PAR, EIP, AT | 1221.726 | 485 | 2.519 | 0.908 | 0.900 | 0.052 | 0.066 |
| Four-factor | OIA + PAS, PAR, EIP, AT | 1647.166 | 489 | 3.368 | 0.855 | 0.844 | 0.070 | 0.082 |
| Three-factor | OIA + PAS + PAR, EIP, AT | 2412.390 | 492 | 4.903 | 0.760 | 0.742 | 0.107 | 0.105 |
| Two-factor | OIA + PAS + PAR + EIP, AT | 3687.554 | 494 | 7.465 | 0.601 | 0.573 | 0.174 | 0.135 |
| One-factor | OIA + PAS + PAR + EIP + AT | 5523.372 | 495 | 11.158 | 0.372 | 0.330 | 0.193 | 0.169 |

*Notes:* Note: N = 354; OAI stands for organizational AI adoption; AT stands for AI trust; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance.

### Table 12 (p. 23) — Table 12. Mean, standard deviation, and correlation coefficient analysis of variables in Study 2.

Cells found on the page: 60/60 (table_cells).

|  | M | SD | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.Gender | 1.492 | 0.501 | 1 |  |  |  |  |  |  |  |  |  |  |  |  |
| 2.Age | 2.136 | 0.827 | 0.058 | 1 |  |  |  |  |  |  |  |  |  |  |  |
| 3.Education | 2.088 | 0.818 | 0.116* | −0.051 | 1 |  |  |  |  |  |  |  |  |  |  |
| 4.Years of experience | 2.463 | 1.035 | 0.111* | 0.539*** | −0.095 | 1 |  |  |  |  |  |  |  |  |  |
| 5.Rank | 1.415 | 0.63 | −0.038 | −0.038 | 0.050 | 0.000 | 1 |  |  |  |  |  |  |  |  |
| 6.Industry | 3.085 | 1.911 | −0.061 | 0.003 | −0.007 | −0.010 | 0.044 | 1 |  |  |  |  |  |  |  |
| 7.PCE | 3.425 | 0.983 | 0.023 | −0.019 | 0.096 | 0.006 | 0.028 | −0.008 | 1 |  |  |  |  |  |  |
| 8.PSQ | 3.146 | 1.255 | 0.037 | 0.035 | 0.068 | 0.043 | −0.002 | −0.035 | 0.068 | 1 |  |  |  |  |  |
| 9. OAI | 3.625 | 0.871 | −0.001 | 0.080 | 0.045 | 0.064 | 0.031 | −0.011 | 0.155** | −0.068 | 1 |  |  |  |  |
| 10. PAS | 3.334 | 0.758 | 0.022 | −0.065 | 0.032 | −0.024 | 0.063 | 0.014 | 0.043 | −0.069 | 0.344*** | 1 |  |  |  |
| 11. PAR | 3.242 | 0.992 | 0.004 | 0.003 | 0.034 | 0.083 | 0.036 | 0.005 | 0.051 | −0.128* | 0.214*** | 0.239*** | 1 |  |  |
| 12.EIP | 3.360 | 0.941 | −0.029 | 0.013 | −0.007 | 0.011 | 0.024 | −0.022 | 0.055 | −0.031 | 0.290*** | 0.273*** | −0.201** | 1 |  |
| 13.AT | 3.393 | 0.616 | −0.006 | −0.061 | 0.006 | −0.038 | 0.102 | 0.007 | 0.073 | −0.066 | 0.202*** | 0.523*** | 0.080 | 0.130* | 1 |

*Notes:* Note: N = 354. PCE stands for perceived customer experience; PSQ stands for perceived service quality; OAI stands for organizational AI adoption; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance; AT stands for AI trust. *p < 0.05, **p < 0.01, ***p < 0.001.

### Table 13 (p. 24) — Table 13. Results of path analysis in Study 2.

Cells found on the page: 60/60 (table_cells).

| Variables | Perceived AI support β | Perceived AI support SE | Perceived AI replacement β | Perceived AI replacement SE | Employee innovation performance β | Employee innovation performance SE |
|---|---|---|---|---|---|---|
| Control variables |  |  |  |  |  |  |
| Gender | 0.038 | 0.064 | −0.001 | 0.103 | −0.067 | 0.094 |
| Age | −0.060 | 0.049 | −0.077 | 0.073 | −0.006 | 0.067 |
| Education | 0.029 | 0.040 | 0.029 | 0.064 | −0.015 | 0.064 |
| Years of experience | 0.018 | 0.039 | 0.098 | 0.059 | 0.028 | 0.051 |
| Rank | 0.012 | 0.047 | 0.026 | 0.074 | 0.019 | 0.067 |
| Industry | 0.009 | 0.017 | −0.003 | 0.026 | −0.013 | 0.022 |
| Perceived customer experience | −0.024 | 0.036 | 0.018 | 0.050 | 0.025 | 0.042 |
| Perceived service quality | −0.016 | 0.027 | −0.088* | 0.040 | −0.030 | 0.036 |
| Independent variable |  |  |  |  |  |  |
| Organizational AI adoption | 0.250*** | 0.048 | 0.180** | 0.066 | 0.277*** | 0.067 |
| Mediating variables |  |  |  |  |  |  |
| Perceived AI support |  |  |  |  | 0.363*** | 0.093 |
| Perceived AI replacement |  |  |  |  | −0.320*** | 0.049 |
| Moderating variable |  |  |  |  |  |  |
| AI trust | 0.495*** | 0.070 | −0.165 | 0.115 | −0.059 | 0.102 |
| Interaction |  |  |  |  |  |  |
| Organizational AI adoption × AI trust | 0.257* | 0.113 | −0.366* | 0.146 | −0.074 | 0.132 |
| R2 | 36% |  | 10% |  | 25% |  |

*Notes:* Note: N = 354. R2 is obtained using standardized commands in Mplus. *p < 0.05, **p < 0.01, **p < 0.01

### Table 14 (p. 25) — Table 14. Results of mediation effect tests with moderation in Study 2.

Cells found on the page: 28/28 (table_cells).

| Mediators | Moderator | Effect | Boot SE | Boot LLCI | Boot ULCI |
|---|---|---|---|---|---|
| Perceived AI support | M-1SD | 0.034 | 0.035 | −0.023 | 0.117 |
|  | M + 1SD | 0.148 | 0.043 | 0.076 | 0.250 |
|  | Index | 0.115 | 0.056 | 0.027 | 0.254 |
| Perceived AI replacement | M-1SD | −0.130 | 0.037 | −0.214 | −0.067 |
|  | M + 1SD | 0.014 | 0.039 | −0.071 | 0.087 |
|  | Index | 0.145 | 0.059 | 0.038 | 0.270 |

### Table 15 (p. 27) — Table 15. Results of path analysis in Study 3.

Cells found on the page: 60/60 (table_cells).

| Variables | Perceived AI support β | Perceived AI support SE | Perceived AI replacement β | Perceived AI replacement SE | Employee innovation performance β | Employee innovation performance SE |
|---|---|---|---|---|---|---|
| Control variables |  |  |  |  |  |  |
| Gender | 0.223* | 0.103 | 0.038 | 0.129 | −0.136 | 0.097 |
| Age | −0.199** | 0.068 | −0.065 | 0.087 | 0.050 | 0.067 |
| Education | −0.015 | 0.066 | 0.083 | 0.079 | 0.143* | 0.065 |
| Years of experience | 0.110 | 0.061 | 0.080 | 0.066 | 0.078 | 0.056 |
| Rank | 0.038 | 0.083 | 0.022 | 0.133 | −0.070 | 0.079 |
| Industry | 0.023 | 0.027 | −0.087* | 0.037 | −0.046 | 0.025 |
| Independent variable |  |  |  |  |  |  |
| Organizational AI adoption manipulationa | 0.596*** | 0.105 | 1.276** | 0.124 | 1.272*** | 0.114 |
| Mediating variables |  |  |  |  |  |  |
| Perceived AI support |  |  |  |  | 0.190** | 0.070 |
| Perceived AI replacement |  |  |  |  | −0.485*** | 0.051 |
| Moderating variable |  |  |  |  |  |  |
| AI trust manipulation | 0.929*** | 0.104 | −0.567*** | 0.128 | 0.041 | 0.116 |
| Interaction |  |  |  |  |  |  |
| Organizational AI adoption × AI trust | 1.149*** | 0.207 | −0.942*** | 0.259 | −0.235 | 0.232 |
| R2 | 45% |  | 42% |  | 50% |  |

*Notes:* Note: N = 210. aHigh organizational AI adoption = 1, low organizational AI adoption = 0. bHigh AI trust = 1, low AI trust = 0. R2 is obtained using standardized commands in Mplus. *p < 0.05, **p < 0.01, **p < 0.01

### Appendix A (p. 39) — Appendix A. Results of convergent validity of core variables in Study 2.

Cells found on the page: 60/60 (table_cells).

| Variables | Item | loading | CR | AVE |
|---|---|---|---|---|
| Organizational AI adoption | OAI1 | 0.811 | 0.856 | 0.665 |
|  | OAI2 | 0.816 |  |  |
|  | OAI3 | 0.819 |  |  |
| Perceived AI support | PAS1 | 0.774 | 0.904 | 0.612 |
|  | PAS2 | 0.746 |  |  |
|  | PAS3 | 0.755 |  |  |
|  | PAS4 | 0.828 |  |  |
|  | PAS5 | 0.800 |  |  |
|  | PAS6 | 0.787 |  |  |
| Perceived AI replacement | PAR1 | 0.824 | 0.890 | 0.669 |
|  | PAR2 | 0.816 |  |  |
|  | PAR3 | 0.840 |  |  |
|  | PAR4 | 0.791 |  |  |
| Employee innovation performance | EIP1 | 0.867 | 0.946 | 0.661 |
|  | EIP2 | 0.836 |  |  |
|  | EIP3 | 0.806 |  |  |
|  | EIP4 | 0.800 |  |  |
|  | EIP5 | 0.774 |  |  |
|  | EIP6 | 0.797 |  |  |
|  | EIP7 | 0.811 |  |  |
|  | EIP8 | 0.825 |  |  |
|  | EIP9 | 0.798 |  |  |
| AI trust | AT1 | 0.686 | 0.926 | 0.536 |
|  | AT2 | 0.777 |  |  |
|  | AT3 | 0.649 |  |  |
|  | AT4 | 0.642 |  |  |
|  | AT5 | 0.605 |  |  |
|  | AT6 | 0.806 |  |  |
|  | AT7 | 0.817 |  |  |
|  | AT8 | 0.826 |  |  |
|  | AT9 | 0.797 |  |  |
|  | AT10 | 0.700 |  |  |
|  | AT11 | 0.706 |  |  |

*Notes:* Note: N = 354. OAI stands for organizational AI adoption; PAS stands for perceived AI support; PAR stands for perceived AI replacement; EIP stands for employee innovation performance; AT stands for AI trust.

### Figure 1 (p. 4) — Figure 1. Conceptual model.

Conceptual model.

### Figure 2 (p. 19) — Figure 2. The moderating effect of AI trust between organizational AI adoption and perceived AI support in Study 1.

Simple slope plot showing moderating effect.

### Figure 3 (p. 19) — Figure 3. The moderating effect of AI trust between organizational AI adoption and perceived AI replacement in Study 1.

Simple slope plot showing moderating effect.

### Figure 4 (p. 24) — Figure 4. The moderating effect of AI trust between organizational AI adoption and perceived AI support in Study 2.

Simple slope plot showing moderating effect.

### Figure 5 (p. 25) — Figure 5. The moderating effect of AI trust between organizational AI adoption and perceived AI replacement in Study 2.

Simple slope plot showing moderating effect.

### Figure 6 (p. 27) — Figure 6. The moderating effect of AI trust between organizational AI adoption and perceived AI support in Study 3.

Interaction plot showing moderating effect.

### Figure 7 (p. 28) — Figure 7. The moderating effect of AI trust between organizational AI adoption and perceived AI replacement in Study 3.

Interaction plot showing moderating effect.

### Numbers stated in the text

- p. 3 ✓ “In retail and healthcare sectors, AI agents now efficiently manage orders, returns, and billing inquiries, resolving nearly half of customer inquiries without human intervention (Cubric, 2020 ).” — AI agents resolving customer inquiries
- p. 12 ✓ “The research collected data from February to May 2024 at three time points with a one-month interval between waves.” — data collection interval
- p. 12 ✓ “This time lag is consistent with methodological standards in organizational behavior and IS research, where intervals of 2–6 weeks are commonly used to reduce common method bias while maintaining participant continuity (Podsakoff et al., 2003 ).” — methodological standards for time intervals
- p. 12 ✓ “620 questionnaires were distributed at Time 1, and 570 valid questionnaires were returned.” — questionnaires at Time 1
- p. 12 ✓ “At Time 2, the 570 valid samples from Time 1 were tracked, and employees were invited to evaluate perceived AI support and perceived AI replacement, and a total of 541 valid questionnaires were returned.” — questionnaires at Time 2
- p. 12 ✓ “At Time 3, the 541 valid samples from Time 2 were tracked employees were invited to evaluate employee innovation performance, and a total of 516 valid questionnaires were returned.” — questionnaires at Time 3
- p. 12 ✓ “The results of the t-test indicated that there was no significant difference between the final sample and the attrition sample in terms of organizational AI adoption (t = 1.124, p > 0.05), perceived AI support (t = 0.892, p > 0.05), perceived AI replacement (t = 0.376, p > 0.05), and AI trust (t = 0.648, p > 0.05).” — t-test for sample attrition
- p. 12 ✓ “Among the survey respondents, 68.8% were male and 31.2% were female; in terms of age, 17.0% were 25 years old and below, 35.7% were 26–35 years old, 47.1% were 36–45 years old, and 0.2% were 46 years old and above; in terms of education, 17.4% were specialists and below, 56.8% had bachelor’s degrees, 24.3% had master’s degrees, and 1.4% had doctoral degrees and above; in terms of the years of experience, 58.2% were under 3 years, 21.3% were 3–5 years, 13.2% were 6–10 years, and 7.3% were more than 10 years; in terms of the size of the corporate, 53.8% were 1–10 employees, 21.3% were 11–30 employees, 9.3% were 31–50 employees, 7.7% were 51–100 employees, and 2.0% were more than 100 employees;” — demographics of study 1
- p. 12 ✓ “In terms of industry, wholesale/retail/trade accounted for 19.1%, education/training/scientific research accounted for 10.3%, advertising/media/culture/sports accounted for 12.6%, biopharmaceuticals/medical care accounted for 2.6%, internet/IT/electronics/communication accounted for 15.0%, manufacturing accounted for 8.3%, transportation/warehousing/logistics accounted for 4.7%, life service accounted for 5.5%, government/nonprofit organization accounted for 1.4%, professional service accounted for 3.0%, and others accounted for 2.0%.” — industries in study 1
- p. 13 ✓ “Organizational AI adoption was measured with a three-item scale adapted from Wang et al. ( 2016 ).” — items for organizational AI adoption
- p. 13 ✓ “A sample item is ‘My company has been involved in the adoption of AI technology’ (α = 0.908).” — Cronbach's alpha for organizational AI adoption
- p. 13 ✓ “Perceived AI support was measured with a six-item scale developed by Kong et al. ( 2024 ).” — items for perceived AI support
- p. 13 ✓ “A sample item is ‘Using AI has increased my productivity’ (α = 0.930).” — Cronbach's alpha for perceived AI support
- p. 13 ✓ “Perceived AI replacement was measured with a four-item scale developed by Brougham and Haar ( 2018 ).” — items for perceived AI replacement
- p. 13 ✓ “A sample item is ‘I am concerned that the work I am currently doing may be replaced by a robot or AI’ (α = 0.862).” — Cronbach's alpha for perceived AI replacement
- p. 13 ✓ “Employee innovation performance was measured using a nine-item scale developed by Zhou and George ( 2001 ), with representative items such as ‘I often come up with new and innovative ideas at work’ (α = 0.945).” — items and alpha for employee innovation performance
- p. 13 ✓ “AI trust was measured with an eleven-item scale developed by Chowdhury et al. ( 2022 ).” — items for AI trust
- p. 13 ✓ “A representative sample item is: ‘I have a positive attitude towards the adoption of AI’ (α = 0.894)” — Cronbach's alpha for AI trust
- p. 13 ✓ “The skewness value of each variable is less than 2, and the kurtosis value is less than 5, indicating that the variables are basically normal distributions.” — skewness and kurtosis checks
- p. 14 ✓ “Since the data were all self-assessed by the employees, in order to avoid the effect of common method bias (Podsakoff et al., 2003 ), the Harman single-factor test found that the unrotated first factor explained 20.15% of the variation, less than 40% (Fuller et al., 2016 ).” — common method bias test
- p. 14 ✓ “Further analysis using the common latent factor method by adding the common method bias factor together with the original five factors showed no significant improvement in the model fit index (Δχ2/df = 0.016, ΔAGFI = −0.001).” — common latent factor test
- p. 14 ✓ “According to Table 3 , it was found that the five-factor model fit better (χ2/df = 3.131, IFI = 0.952, TLI = 0.944, CFI = 0.952, PNFI = 0.802, AGFI = 0.866, and RMSEA = 0.066) than the others, which indicates that the discriminant validity between the core variables in this study was significant.” — CFA model fit indices
- p. 14 ✓ “The CR values for all variables were 0.841-0.948, and AVE values were 0.544-0.610, indicating acceptable convergent validity (Fornell & Larcker, 1981 ).” — CR and AVE values
- p. 16 ✓ “Perceived AI replacement was negatively related to employee innovation performance (r = −0.272, p < 0.001” — correlation PAS and EIP
- p. 16 ✓ “Perceived AI replacement was negatively related to employee innovation performance (r = −0.272, p < 0.001).” — correlation PAR and EIP
- p. 16 ✓ “The results of Model 2 indicate that organizational AI adoption was associated with employee innovation performance (β = 0.479, p < 0.001).” — main effect OAI on EIP
- p. 16 ✓ “The results of Model 8 indicated that organizational AI adoption was positively associated with perceived AI support (β = 0.476, p < 0.001).” — effect OAI on PAS
- p. 16 ✓ “The results of Model 10 indicated that organizational AI adoption was positively associated with perceived AI replacement (β = 0.303, p < 0.001).” — effect OAI on PAR
- p. 16 ✓ “The results of Model 3 indicated that perceived AI support was associated with employee innovation performance (β = 0.512, p < 0.001).” — effect PAS on EIP
- p. 16 ✓ “The results of Model 5 indicated that perceived AI replacement was negatively associated with employee innovation performance (β = −0.271, p < 0.001).” — effect PAR on EIP
- p. 16 ✓ “According to Model 2 and Model 4, when perceived AI support was added to the regression analysis, the coefficient of organizational AI adoption on employee innovation performance decreased from 0.479 ( p < 0.001) to 0.302 ( p < 0.001).” — mediation effect PAS
- p. 16 ✓ “Similarly, according to Model 2 and Model 6, when perceived AI replacement was added to the regression analysis, the coefficient of organizational AI adoption on employee innovation performance increased from 0.479 ( p < 0.001) to 0.617 ( p < 0.001).” — mediation effect PAR
- p. 16 ✓ “The mediation effect of perceived AI support was 0.1536, 95% CI = [0.1062, 0.2053], and the confidence interval did not contain 0.” — indirect effect PAS
- p. 16 ✓ “Similarly, the mediation effect for perceived AI replacement was −0.1201, 95% CI = [−0.1618, −0.0825], with a confidence interval that did not contain 0.” — indirect effect PAR
- p. 16 ✓ “The results show that the interaction term had a significant positive effect on perceived AI support (β = 0.122, p < 0.001).” — moderation effect on PAS
- p. 18 ✓ “The positive relationship between organizational AI adoption and perceived AI support was stronger at a high level of AI trust (b = 0.178, t = 5.3686, p < 0.001) but not at a low level of AI trust (b = 0.028, t = 0.7627, p > 0.05).” — simple slopes for PAS
- p. 18 ✓ “The results show that the interaction term had a significant negative effect on perceived AI replacement (β = −0.137, p < 0.001).” — moderation effect on PAR
- p. 18 ✓ “The positive relationship between organizational AI adoption and perceived AI replacement was stronger at a low level of AI trust (b = 0.404, t = 11.0939, p < 0.001) than at a high level of AI trust (b = 0.270, t = 8.2806, p < 0.001).” — simple slopes for PAR
- p. 19 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI replacement at high versus low levels of AI trust was significant (Index = 0.0560, Boot SE = 0.0183, 95% CI [0.0221, 0.0948” — moderated mediation effect PAS
- p. 19 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI replacement at high versus low levels of AI trust was significant (Index = 0.0560, Boot SE = 0.0183, 95% CI [0.0221, 0.0948]).” — moderated mediation effect PAR
- p. 20 ✓ “500 questionnaires were distributed at Time 1, and 446 valid questionnaires were returned.” — sample size Time 1
- p. 20 ✓ “At Time 2, the 446 valid samples from Time 1 were tracked, and employees were invited to evaluate perceived AI support and perceived AI replacement. A total of 401 valid questionnaires were returned.” — sample size Time 2
- p. 20 ✓ “At Time 3, the 401 valid samples from Time 2 were tracked employees were invited to evaluate employee innovation performance, and a total of 354 valid questionnaires were returned.” — sample size Time 3
- p. 20 ✓ “The results of the t-test indicated that there was no significant difference between the final sample and the attrition sample in terms of organizational AI adoption (t = 0.957, p > 0.05), perceived AI support (t = 1.031, p > 0.05), perceived AI replacement (t = 0.512, p > 0.05), and AI trust (t = 0.284, p > 0.05).” — t-test for attrition study 2
- p. 21 ✓ “We measured organizational AI adoption (α = 0.855), perceived AI support (α = 0.903), perceived AI replacement (α = 0.890), employee innovation performance (α = 0.946), and AI trust (α = 0.925) using the same scales as in Study 1.” — Cronbach's alphas study 2
- p. 21 ✓ “Therefore, we controlled for employees’ perceived customer experience (Lu et al., 2019 ) using a five-item scale (α = 0.884) and perceived service quality (Lee et al., 2012 ) using a three-item scale (α = 0.935) to enhance the robustness of the model.” — control variables alphas
- p. 21 ✓ “The CR values for all variables ranged from 0.856 to 0.946, and the AVE values ranged from 0.536 to 0.669, with all item factor loadings greater than 0.500 (see Appendix A), indicating good convergent validity (Fornell & Larcker, 1981 ).” — CR and AVE ranges study 2
- p. 21 ✓ “Compared with other factor models, the five-factor model had the best fitting degree (χ2 = 1221.726, df = 485, χ2/df = 2.519, CFI = 0.908, TLI = 0.900, SRMR = 0.052, RMSEA = 0.066), indicating good discriminative validity of the research model (see Table 11 ).” — CFA model fit indices study 2
- p. 22 ✓ “Our results revealed that organizational AI adoption was positively associated with employee innovation performance (β = 0.277, p < 0.067).” — direct effect OAI on EIP study 2
- p. 22 ✓ “Moreover, organizational AI adoption was positively associated with both perceived AI support (β = 0.250, p < 0.001) and perceived AI replacement (β = 0.180, p < 0.01).” — effects of OAI on mediators study 2
- p. 22 ✓ “Perceived AI support was positively associated with employee innovation performance (β = 0.363, p < 0.001), whereas perceived AI replacement was negatively associated with employee innovation performance (β = −0.320, p < 0.001).” — effects of mediators on EIP study 2
- p. 22 ✓ “As such, organizational AI adoption had a significant indirect effect on employee innovation performance via perceived AI support (indirect effect = 0.091, 95% CI [0.045, 0.156]), as well as a significant indirect effect on employee innovation performance via perceived AI replacement (indirect effect = −0.058, 95% CI [−0.114, −0.017]).” — indirect effects study 2
- p. 22 ✓ “Our results revealed that the interaction term between organizational AI adoption and AI trust significantly affected perceived AI support (β = 0.257, p < 0.05) and perceived AI replacement (β = −0.366, p < 0.05).” — moderation effects study 2
- p. 22 ✓ “As reported in Table 14 , organizational AI adoption had significant indirect effect on employee innovation performance via perceived AI support at higher levels of AI trust (indirect effect = 0.148, 95% CI [0.076, 0.250]) but not at lower levels (indirect effect = 0.034, 95% CI [−0.023, 0.117]), with significant differences (index = 0.115, 95% CI [0.027, 0.254]).” — moderated mediation PAS study 2
- p. 22 ✓ “Similarly, organizational AI adoption had significant indirect effect on employee innovation performance via perceived AI replacement at lower levels of AI trust (indirect effect = −0.130, 95% CI [−0.214, −0.067]) but not at higher levels (indirect effect = 0.014, 95% CI [−0.071, 0.087]), with significant differences (index = 0.145, 95% CI [0.038, 0.270]).” — moderated mediation PAR study 2
- p. 25 ✓ “Based on the recommendations of Aguinis et al. ( 2021 ), several screening measures were implemented to exclude participants who did not meet the research requirements, ultimately resulting in a valid sample of 210 participants.” — final sample size study 3
- p. 25 ✓ “This study employed a 2 (high organizational AI adoption vs. low organizational AI adoption) × 2 (high AI trust vs. low AI trust) between-group factorial design.” — experimental design study 3
- p. 26 ✓ “In the final sample, 50.224% were male; 70.909% had least a bachelor’s degree; Mage = 32.041, SDage = 8.078; Mtenure = 6.191, SDtenure = 3.546.” — demographics of study 3
- p. 26 ✓ “We measured organizational AI adoption (α = 0.925), perceived AI support (α = 0.947), perceived AI replacement (α = 0.945), employee innovation performance (α = 0.929), and AI trust (α = 0.977) using the same scales as in Studies 1 and 2.” — Cronbach's alphas study 3
- p. 26 ✓ “The independent samples t-test results showed that participants in the high organizational AI adoption condition (M = 4.245, SD = 0.597) rated organizational AI adoption significantly higher than those in the low organizational AI adoption condition (M = 2.427, SD = 0.713, t(218) = 20.515, p < 0.001, Cohen’s d = 2.765).” — manipulation check OAI study 3
- p. 26 ✓ “Similarly, participants in the high AI trust condition (M = 3.924, SD = 0.617) rated AI trust significantly higher than those in the low AI trust condition (M = 2.544, SD = 0.821, t(218) = 14.087, p < 0.001, Cohen’s d = 1.900).” — manipulation check AI trust study 3
- p. 26 ✓ “According to Table 13 , organizational AI adoption manipulation is positively related to employee innovation performance (β = 1.272, p < 0.001), supporting H1.” — main effect OAI manipulation on EIP study 3
- p. 26 ✓ “The interaction between organizational AI adoption manipulation and AI trust manipulation had a significant positive effect on perceived AI support (β = 1.149, p < 0.001).” — moderation effect on PAS study 3
- p. 26 ✓ “As shown in Figure 6 , under the high AI trust condition, the average level of perceived AI support in the high organizational AI adoption condition (M = 4.127, SD = 0.678) was significantly higher than in the low organizational AI adoption condition (M = 2.936, SD = 0.988, t(108) = 7.369, p < 0.001, Cohen’s d = 1.406).” — simple effects on PAS high trust study 3
- p. 26 ✓ “Under the low AI trust condition, the average level of perceived AI support in the high organizational AI adoption condition (M = 2.642, SD = 0.565) was not significantly different from the low organizational AI adoption condition (M = 2.576, SD = 0.731, t(108) = 0.535, p > 0.05, Cohen’s d = 0.101).” — simple effects on PAS low trust study 3
- p. 26 ✓ “The interaction between organizational AI adoption manipulation and AI trust manipulation had a significant negative effect on perceived AI replacement (β = −0.942, p < 0.001).” — moderation effect on PAR study 3
- p. 26 ✓ “As shown in Figure 7 , under the low AI trust condition, the average level of perceived AI replacement in the high organizational AI adoption condition (M = 3.995, SD = 1.074) was significantly higher than in the low organizational AI adoption condition (M = 2.282, SD = 0.616, t(108) = 10.262, p < 0.001, Cohen’s d = 1.957).” — simple effects on PAR low trust study 3
- p. 27 ✗ “Under the high AI trust condition, although the average level of perceived AI replacement in the high organizational AI adoption condition (M = 2.964, SD = 1.210) was significantly different from the mean level of low organizational AI adoption condition (M = 2.164, SD = 0.633, t(108) = 4.345, p < 0.001, Cohen’s d = 0.829), the difference between the two was significantly smaller than the difference observed under low AI trust condition.” — simple effects on PAR high trust study 3
- p. 28 ✗ “Furthermore, the mediating effects were examined in Mplus 8.3 using Bootstrap 5000 replicate samples, and the results showed that organizational AI adoption manipulation had a significant indirect effect on employee innovation performance via perceived AI support (indirect effect = 0.113, 95% CI [0.031, 0.227]).” — indirect effect PAS study 3
- p. 28 ✓ “Organizational AI adoption manipulation had a significant indirect effect on employee innovation performance via perceived AI replacement (indirect effect = −0.618, 95% CI [−0.802, −0.461]).” — indirect effect PAR study 3
- p. 28 ✓ “The indirect effect of organizational AI adoption manipulation on employee innovation performance via perceived AI support was stronger at high levels of AI trust (indirect effect = 0.223, 95% CI [0.064, 0.427]) than at low levels (indirect effect = 0.004, 95% CI [−0.041, 0.065]), with significant differences (diff = 0.219, 95% CI [0.065, 0.424]).” — moderated mediation PAS study 3
- p. 28 ✓ “The indirect effect of organizational AI adoption on employee innovation performance via perceived AI replacement was stronger at low levels of AI trust (indirect effect = −0.847, 95% CI [−1.087, −0.644]) than at high levels (indirect effect = −0.390, 95% CI [−0.619, −0.211]), with significant differences (diff = 0.457, 95% CI [0.215, 0.720]).” — moderated mediation PAR study 3

## c. The estimates mapped to the estimands

### E_T1_EIP_Main — In T1, T1_T1 versus T1_C on O_EIP

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_EIP_Main_1 | main | Table 5, col Employee innovation performance M2, row OAI | Standardized regression with controls |  | 3.52 |  |  |  |  | 516 | 0.479*** | 0.479 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 17 ✓ “0.479***” | p. 16 ✓ “The results of Model 2 indicate that organizational AI adoption was associated with employee innovation performance (β = 0.479, p < 0.001).” |
| Est_T1_EIP_Main_2 | supporting | Table 4, col 7, row 11.EIP | Bivariate correlation |  | 3.52 |  |  |  |  | 516 | 0.480*** | 0.48 | other | correlation |  |  |  | *** |  |  | p. 15 ✓ “0.480***” |  |
| Est_T1_EIP_Main_3 | supporting | Table 5, col Employee innovation performance M4, row OAI | Standardized regression with controls and perceived AI support |  | 3.52 |  |  |  |  | 516 | 0.302*** | 0.302 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 17 ✓ “0.302***” | p. 16 ✓ “According to Model 2 and Model 4, when perceived AI support was added to the regression analysis, the coefficient of organizational AI adoption on employee innovation performance decreased from 0.479 ( p < 0.001) to 0.302 ( p < 0.001).” |
| Est_T1_EIP_Main_4 | supporting | Table 5, col Employee innovation performance M6, row OAI | Standardized regression with controls and perceived AI replacement |  | 3.52 |  |  |  |  | 516 | 0.617*** | 0.617 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 17 ✓ “0.617***” | p. 16 ✓ “Similarly, according to Model 2 and Model 6, when perceived AI replacement was added to the regression analysis, the coefficient of organizational AI adoption on employee innovation performance increased from 0.479 ( p < 0.001) to 0.617 ( p < 0.001).” |
| Est_T1_EIP_Main_5 | robustness | Table 6, col Effect, row Perceived AI support Total effect | PROCESS macro total effect |  | 3.52 |  |  |  |  | 516 | 0.4168 | 0.4168 | regression_coefficient | points | 0.0392 | [0.3403, 0.4938] |  |  |  |  | p. 18 ✓ “0.4168” |  |
| Est_T1_EIP_Main_6 | robustness | Table 6, col Effect, row Perceived AI support Direct effect | PROCESS macro direct effect controlling for perceived AI support |  | 3.52 |  |  |  |  | 516 | 0.2632 | 0.2632 | regression_coefficient | points | 0.036 | [0.1937, 0.3343] |  |  |  |  | p. 18 ✓ “0.2632” |  |
| Est_T1_EIP_Main_7 | robustness | Table 6, col Effect, row Perceived AI replacement Total effect | PROCESS macro total effect |  | 3.52 |  |  |  |  | 516 | 0.4168 | 0.4168 | regression_coefficient | points | 0.0392 | [0.3403, 0.4938] |  |  |  |  | p. 18 ✓ “0.4168” |  |
| Est_T1_EIP_Main_8 | robustness | Table 6, col Effect, row Perceived AI replacement Direct effect | PROCESS macro direct effect controlling for perceived AI replacement |  | 3.52 |  |  |  |  | 516 | 0.5368 | 0.5368 | regression_coefficient | points | 0.0401 | [0.4581, 0.6149] |  |  |  |  | p. 18 ✓ “0.5368” |  |

*Why Est_T1_EIP_Main_1 is the main estimate:* Main regression model estimating the direct effect without mediators.

### E_T1_PAS_Main — In T1, T1_T1 versus T1_C on O_PAS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAS_Main_1 | main | Table 5, col Perceived AI support M8, row OAI | Standardized regression with controls |  | 3.79 |  |  |  |  | 516 | 0.476*** | 0.476 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 17 ✓ “0.476***” | p. 16 ✓ “The results of Model 8 indicated that organizational AI adoption was positively associated with perceived AI support (β = 0.476, p < 0.001).” |
| Est_T1_PAS_Main_2 | supporting | Table 4, col 7, row 9. PAS | Bivariate correlation |  | 3.79 |  |  |  |  | 516 | 0.471*** | 0.471 | other | correlation |  |  |  | *** |  |  | p. 15 ✓ “0.471***” |  |
| Est_T1_PAS_Main_3 | supporting | Table 7, col Perceived AI support M12, row Organizational AI adoption | Standardized regression with controls and AI trust |  | 3.79 |  |  |  |  | 516 | 0.152*** | 0.152 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 18 ✓ “0.152***” |  |

*Why Est_T1_PAS_Main_1 is the main estimate:* Main regression model estimating the effect of OAI on perceived AI support.

### E_T1_PAR_Main — In T1, T1_T1 versus T1_C on O_PAR

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAR_Main_1 | main | Table 5, col Perceived AI replacement M10, row OAI | Standardized regression with controls |  | 2.79 |  |  |  |  | 516 | 0.303*** | 0.303 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 17 ✓ “0.303***” | p. 16 ✓ “The results of Model 10 indicated that organizational AI adoption was positively associated with perceived AI replacement (β = 0.303, p < 0.001).” |
| Est_T1_PAR_Main_2 | supporting | Table 4, col 7, row 10.PAR | Bivariate correlation |  | 2.79 |  |  |  |  | 516 | 0.302*** | 0.302 | other | correlation |  |  |  | *** |  |  | p. 15 ✓ “0.302***” |  |
| Est_T1_PAR_Main_3 | supporting | Table 7, col Perceived AI replacement M15, row Organizational AI adoption | Standardized regression with controls and AI trust |  | 2.79 |  |  |  |  | 516 | 0.538*** | 0.538 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 18 ✓ “0.538***” |  |

*Why Est_T1_PAR_Main_1 is the main estimate:* Main regression model estimating the effect of OAI on perceived AI replacement.

### E_T1_PAS_Int — In T1, T1_T1 versus T1_C on O_PAS, for high level vs low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAS_Int_1 | main | Table 7, col Perceived AI support M13, row Organizational AI adoption × AI trust | Standardized regression with interaction |  |  |  |  |  |  | 516 | 0.122*** | 0.122 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 18 ✓ “0.122***” | p. 16 ✓ “The results show that the interaction term had a significant positive effect on perceived AI support (β = 0.122, p < 0.001).” |

*Why Est_T1_PAS_Int_1 is the main estimate:* Main regression model estimating the interaction effect on perceived AI support.

### E_T1_PAS_High — In T1, T1_T1 versus T1_C on O_PAS, for high level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAS_High_1 | main | text | Simple slope at high AI trust |  |  |  |  |  |  |  | 0.178 | 0.178 | regression_coefficient | points |  |  |  | p < 0.001 | t = 5.3686 |  | p. 18 ✓ “The positive relationship between organizational AI adoption and perceived AI support was stronger at a high level of AI trust (b = 0.178, t = 5.3686, p < 0.001)” |  |

*Why Est_T1_PAS_High_1 is the main estimate:* Simple slope test result reported in text.

### E_T1_PAS_Low — In T1, T1_T1 versus T1_C on O_PAS, for low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAS_Low_1 | main | text | Simple slope at low AI trust |  |  |  |  |  |  |  | 0.028 | 0.028 | regression_coefficient | points |  |  |  | p > 0.05 | t = 0.7627 |  | p. 18 ✓ “but not at a low level of AI trust (b = 0.028, t = 0.7627, p > 0.05).” |  |

*Why Est_T1_PAS_Low_1 is the main estimate:* Simple slope test result reported in text.

### E_T1_PAR_Int — In T1, T1_T1 versus T1_C on O_PAR, for high level vs low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAR_Int_1 | main | Table 7, col Perceived AI replacement M16, row Organizational AI adoption × AI trust | Standardized regression with interaction |  |  |  |  |  |  | 516 | -0.137*** | -0.137 | regression_coefficient | SDs |  |  |  | *** |  |  | p. 18 ✓ “-0.137***” | p. 18 ✓ “The results show that the interaction term had a significant negative effect on perceived AI replacement (β = −0.137, p < 0.001).” |

*Why Est_T1_PAR_Int_1 is the main estimate:* Main regression model estimating the interaction effect on perceived AI replacement.

### E_T1_PAR_High — In T1, T1_T1 versus T1_C on O_PAR, for high level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAR_High_1 | main | text | Simple slope at high AI trust |  |  |  |  |  |  |  | 0.270 | 0.27 | regression_coefficient | points |  |  |  | p < 0.001 | t = 8.2806 |  | p. 18 ✓ “than at a high level of AI trust (b = 0.270, t = 8.2806, p < 0.001).” |  |

*Why Est_T1_PAR_High_1 is the main estimate:* Simple slope test result reported in text.

### E_T1_PAR_Low — In T1, T1_T1 versus T1_C on O_PAR, for low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_PAR_Low_1 | main | text | Simple slope at low AI trust |  |  |  |  |  |  |  | 0.404 | 0.404 | regression_coefficient | points |  |  |  | p < 0.001 | t = 11.0939 |  | p. 18 ✓ “The positive relationship between organizational AI adoption and perceived AI replacement was stronger at a low level of AI trust (b = 0.404, t = 11.0939, p < 0.001)” |  |

*Why Est_T1_PAR_Low_1 is the main estimate:* Simple slope test result reported in text.

### E_T1_EIP_PAS_Int — In T1, T1_T1 versus T1_C on O_EIP, for high level vs low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_EIP_PAS_Int_1 | main | Table 8, col Effect, row Perceived AI support Index | Bootstrap moderated mediation index |  |  |  |  |  |  | 516 | 0.0405 | 0.0405 | other | points | 0.0232 | [-0.0043, 0.0862] |  |  |  |  | p. 20 ✓ “0.0405” | p. 19 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI replacement at high versus low levels of AI trust was significant (Index = 0.0560, Boot SE = 0.0183, 95% CI [0.0221, 0.0948” |

*Why Est_T1_EIP_PAS_Int_1 is the main estimate:* Moderated mediation index from PROCESS.

### E_T1_EIP_PAS_High — In T1, T1_T1 versus T1_C on O_EIP, for high level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_EIP_PAS_High_1 | main | Table 8, col Effect, row Perceived AI support M + 1SD | Indirect effect at high AI trust |  |  |  |  |  |  | 516 | 0.0754 | 0.0754 | regression_coefficient | points | 0.0175 | [0.0411, 0.1107] |  |  |  |  | p. 20 ✓ “0.0754” |  |

*Why Est_T1_EIP_PAS_High_1 is the main estimate:* Conditional indirect effect at high moderator level.

### E_T1_EIP_PAS_Low — In T1, T1_T1 versus T1_C on O_EIP, for low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_EIP_PAS_Low_1 | main | Table 8, col Effect, row Perceived AI support M-1SD | Indirect effect at low AI trust |  |  |  |  |  |  | 516 | 0.0120 | 0.012 | regression_coefficient | points | 0.0281 | [-0.0413, 0.0677] |  |  |  |  | p. 20 ✓ “0.0120” |  |

*Why Est_T1_EIP_PAS_Low_1 is the main estimate:* Conditional indirect effect at low moderator level.

### E_T1_EIP_PAR_Int — In T1, T1_T1 versus T1_C on O_EIP, for high level vs low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_EIP_PAR_Int_1 | main | Table 8, col Effect, row Perceived AI replacement Index | Bootstrap moderated mediation index |  |  |  |  |  |  | 516 | 0.0560 | 0.056 | other | points | 0.0183 | [0.0221, 0.0948] |  |  |  |  | p. 20 ✓ “0.0560” | p. 19 ✓ “The indirect effect of organizational AI adoption on employee innovation performance through perceived AI replacement at high versus low levels of AI trust was significant (Index = 0.0560, Boot SE = 0.0183, 95% CI [0.0221, 0.0948]).” |

*Why Est_T1_EIP_PAR_Int_1 is the main estimate:* Moderated mediation index from PROCESS.

### E_T1_EIP_PAR_High — In T1, T1_T1 versus T1_C on O_EIP, for high level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_EIP_PAR_High_1 | main | Table 8, col Effect, row Perceived AI replacement M + 1SD | Indirect effect at high AI trust |  |  |  |  |  |  | 516 | -0.1765 | -0.1765 | regression_coefficient | points | 0.0323 | [-0.2443, -0.1176] |  |  |  |  | p. 20 ✓ “-0.1765” |  |

*Why Est_T1_EIP_PAR_High_1 is the main estimate:* Conditional indirect effect at high moderator level.

### E_T1_EIP_PAR_Low — In T1, T1_T1 versus T1_C on O_EIP, for low level of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_EIP_PAR_Low_1 | main | Table 8, col Effect, row Perceived AI replacement M-1SD | Indirect effect at low AI trust |  |  |  |  |  |  | 516 | -0.2642 | -0.2642 | regression_coefficient | points | 0.0357 | [-0.3397, -0.1987] |  |  |  |  | p. 20 ✓ “-0.2642” |  |

*Why Est_T1_EIP_PAR_Low_1 is the main estimate:* Conditional indirect effect at low moderator level.

### E_T2_EIP_Main — In T2, T2_T1 versus T2_C on O_EIP

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_EIP_Main_1 | main | Table 13, col Employee innovation performance β, row Organizational AI adoption | Path analysis with standardized coefficients |  | 3.36 |  |  |  |  | 354 | 0.277*** | 0.277 | regression_coefficient | SDs | 0.067 |  |  | *** |  |  | p. 24 ✓ “0.277***” | p. 22 ✓ “Our results revealed that organizational AI adoption was positively associated with employee innovation performance (β = 0.277, p < 0.067).” |
| Est_T2_EIP_Main_2 | supporting | Table 12, col 9, row 12.EIP | Bivariate correlation |  | 3.36 |  |  |  |  | 354 | 0.290*** | 0.29 | other | correlation |  |  |  | *** |  |  | p. 23 ✓ “0.290***” |  |

*Why Est_T2_EIP_Main_1 is the main estimate:* Main path analysis model in Study 2.

### E_T2_PAS_Main — In T2, T2_T1 versus T2_C on O_PAS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_PAS_Main_1 | main | Table 13, col Perceived AI support β, row Organizational AI adoption | Path analysis with standardized coefficients |  | 3.334 |  |  |  |  | 354 | 0.250*** | 0.25 | regression_coefficient | SDs | 0.048 |  |  | *** |  |  | p. 24 ✓ “0.250***” | p. 22 ✓ “Moreover, organizational AI adoption was positively associated with both perceived AI support (β = 0.250, p < 0.001) and perceived AI replacement (β = 0.180, p < 0.01).” |
| Est_T2_PAS_Main_2 | supporting | Table 12, col 9, row 10. PAS | Bivariate correlation |  | 3.334 |  |  |  |  | 354 | 0.344*** | 0.344 | other | correlation |  |  |  | *** |  |  | p. 23 ✓ “0.344***” |  |

*Why Est_T2_PAS_Main_1 is the main estimate:* Main path analysis model in Study 2.

### E_T2_PAR_Main — In T2, T2_T1 versus T2_C on O_PAR

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_PAR_Main_1 | main | Table 13, col Perceived AI replacement β, row Organizational AI adoption | Path analysis with standardized coefficients |  | 3.242 |  |  |  |  | 354 | 0.180** | 0.18 | regression_coefficient | SDs | 0.066 |  |  | ** |  |  | p. 24 ✓ “0.180**” |  |
| Est_T2_PAR_Main_2 | supporting | Table 12, col 9, row 11. PAR | Bivariate correlation |  | 3.242 |  |  |  |  | 354 | 0.214*** | 0.214 | other | correlation |  |  |  | *** |  |  | p. 23 ✓ “0.214***” |  |

*Why Est_T2_PAR_Main_1 is the main estimate:* Main path analysis model in Study 2.

### E_T2_PAS_Int — In T2, T2_T1 versus T2_C on O_PAS, for higher levels vs lower levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_PAS_Int_1 | main | Table 13, col Perceived AI support β, row Organizational AI adoption × AI trust | Path analysis with standardized coefficients |  |  |  |  |  |  | 354 | 0.257* | 0.257 | regression_coefficient | SDs | 0.113 |  |  | * |  |  | p. 24 ✓ “0.257*” | p. 22 ✓ “Our results revealed that the interaction term between organizational AI adoption and AI trust significantly affected perceived AI support (β = 0.257, p < 0.05) and perceived AI replacement (β = −0.366, p < 0.05).” |

*Why Est_T2_PAS_Int_1 is the main estimate:* Main path analysis estimating interaction on PAS in Study 2.

### E_T2_PAS_High — In T2, T2_T1 versus T2_C on O_PAS, for higher levels of AI trust

*No estimate mapped.*

### E_T2_PAS_Low — In T2, T2_T1 versus T2_C on O_PAS, for lower levels of AI trust

*No estimate mapped.*

### E_T2_PAR_Int — In T2, T2_T1 versus T2_C on O_PAR, for higher levels vs lower levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_PAR_Int_1 | main | Table 13, col Perceived AI replacement β, row Organizational AI adoption × AI trust | Path analysis with standardized coefficients |  |  |  |  |  |  | 354 | -0.366* | -0.366 | regression_coefficient | SDs | 0.146 |  |  | * |  |  | p. 24 ✓ “-0.366*” |  |

*Why Est_T2_PAR_Int_1 is the main estimate:* Main path analysis estimating interaction on PAR in Study 2.

### E_T2_PAR_High — In T2, T2_T1 versus T2_C on O_PAR, for higher levels of AI trust

*No estimate mapped.*

### E_T2_PAR_Low — In T2, T2_T1 versus T2_C on O_PAR, for lower levels of AI trust

*No estimate mapped.*

### E_T2_EIP_PAS_Int — In T2, T2_T1 versus T2_C on O_EIP, for higher levels vs lower levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_EIP_PAS_Int_1 | main | Table 14, col Effect, row Perceived AI support Index | Bootstrap moderated mediation index |  |  |  |  |  |  | 354 | 0.115 | 0.115 | other | points | 0.056 | [0.027, 0.254] |  |  |  |  | p. 25 ✓ “0.115” | p. 22 ✓ “with significant differences (index = 0.115, 95% CI [0.027, 0.254]).” |

*Why Est_T2_EIP_PAS_Int_1 is the main estimate:* Moderated mediation index reported in Table 14.

### E_T2_EIP_PAS_High — In T2, T2_T1 versus T2_C on O_EIP, for higher levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_EIP_PAS_High_1 | main | Table 14, col Effect, row Perceived AI support M + 1SD | Indirect effect at high AI trust |  |  |  |  |  |  | 354 | 0.148 | 0.148 | regression_coefficient | points | 0.043 | [0.076, 0.25] |  |  |  |  | p. 25 ✓ “0.148” | p. 22 ✓ “organizational AI adoption had significant indirect effect on employee innovation performance via perceived AI support at higher levels of AI trust (indirect effect = 0.148, 95% CI [0.076, 0.250])” |

*Why Est_T2_EIP_PAS_High_1 is the main estimate:* Conditional indirect effect reported in Table 14.

### E_T2_EIP_PAS_Low — In T2, T2_T1 versus T2_C on O_EIP, for lower levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_EIP_PAS_Low_1 | main | Table 14, col Effect, row Perceived AI support M-1SD | Indirect effect at low AI trust |  |  |  |  |  |  | 354 | 0.034 | 0.034 | regression_coefficient | points | 0.035 | [-0.023, 0.117] |  |  |  |  | p. 25 ✓ “0.034” | p. 22 ✓ “but not at lower levels (indirect effect = 0.034, 95% CI [−0.023, 0.117])” |

*Why Est_T2_EIP_PAS_Low_1 is the main estimate:* Conditional indirect effect reported in Table 14.

### E_T2_EIP_PAR_Int — In T2, T2_T1 versus T2_C on O_EIP, for higher levels vs lower levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_EIP_PAR_Int_1 | main | Table 14, col Effect, row Perceived AI replacement Index | Bootstrap moderated mediation index |  |  |  |  |  |  | 354 | 0.145 | 0.145 | other | points | 0.059 | [0.038, 0.27] |  |  |  |  | p. 25 ✓ “0.145” | p. 22 ✓ “with significant differences (index = 0.145, 95% CI [0.038, 0.270]).” |

*Why Est_T2_EIP_PAR_Int_1 is the main estimate:* Moderated mediation index reported in Table 14.

### E_T2_EIP_PAR_High — In T2, T2_T1 versus T2_C on O_EIP, for higher levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_EIP_PAR_High_1 | main | Table 14, col Effect, row Perceived AI replacement M + 1SD | Indirect effect at high AI trust |  |  |  |  |  |  | 354 | 0.014 | 0.014 | regression_coefficient | points | 0.039 | [-0.071, 0.087] |  |  |  |  | p. 25 ✓ “0.014” | p. 22 ✓ “but not at higher levels (indirect effect = 0.014, 95% CI [−0.071, 0.087])” |

*Why Est_T2_EIP_PAR_High_1 is the main estimate:* Conditional indirect effect reported in Table 14.

### E_T2_EIP_PAR_Low — In T2, T2_T1 versus T2_C on O_EIP, for lower levels of AI trust

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T2_EIP_PAR_Low_1 | main | Table 14, col Effect, row Perceived AI replacement M-1SD | Indirect effect at low AI trust |  |  |  |  |  |  | 354 | -0.130 | -0.13 | regression_coefficient | points | 0.037 | [-0.214, -0.067] |  |  |  |  | p. 25 ✓ “-0.130” | p. 22 ✓ “organizational AI adoption had significant indirect effect on employee innovation performance via perceived AI replacement at lower levels of AI trust (indirect effect = −0.130, 95% CI [−0.214, −0.067])” |

*Why Est_T2_EIP_PAR_Low_1 is the main estimate:* Conditional indirect effect reported in Table 14.

### E_T3_EIP_Main — In T3, T3_T1 versus T3_C on O_EIP

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_EIP_Main_1 | main | Table 15, col Employee innovation performance β, row Organizational AI adoption manipulationa | Path analysis |  |  |  |  |  |  | 210 | 1.272*** | 1.272 | regression_coefficient | points | 0.114 |  |  | *** |  |  | p. 27 ✓ “1.272***” | p. 26 ✓ “According to Table 13 , organizational AI adoption manipulation is positively related to employee innovation performance (β = 1.272, p < 0.001), supporting H1.” |

*Why Est_T3_EIP_Main_1 is the main estimate:* Main path analysis model in Study 3.

### E_T3_PAS_Main — In T3, T3_T1 versus T3_C on O_PAS

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAS_Main_1 | main | Table 15, col Perceived AI support β, row Organizational AI adoption manipulationa | Path analysis |  |  |  |  |  |  | 210 | 0.596*** | 0.596 | regression_coefficient | points | 0.105 |  |  | *** |  |  | p. 27 ✓ “0.596***” |  |

*Why Est_T3_PAS_Main_1 is the main estimate:* Main path analysis model in Study 3 estimating effect on PAS.

### E_T3_PAR_Main — In T3, T3_T1 versus T3_C on O_PAR

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAR_Main_1 | main | Table 15, col Perceived AI replacement β, row Organizational AI adoption manipulationa | Path analysis |  |  |  |  |  |  | 210 | 1.276** | 1.276 | regression_coefficient | points | 0.124 |  |  | ** |  |  | p. 27 ✓ “1.276**” |  |

*Why Est_T3_PAR_Main_1 is the main estimate:* Main path analysis model in Study 3 estimating effect on PAR.

### E_T3_PAS_Int — In T3, T3_T1 versus T3_C on O_PAS, for high AI trust condition vs low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAS_Int_1 | main | Table 15, col Perceived AI support β, row Organizational AI adoption × AI trust | Path analysis |  |  |  |  |  |  | 210 | 1.149*** | 1.149 | regression_coefficient | points | 0.207 |  |  | *** |  |  | p. 27 ✓ “1.149***” | p. 26 ✓ “The interaction between organizational AI adoption manipulation and AI trust manipulation had a significant positive effect on perceived AI support (β = 1.149, p < 0.001).” |

*Why Est_T3_PAS_Int_1 is the main estimate:* Main path analysis estimating interaction in Study 3.

### E_T3_PAS_High — In T3, T3_T1 versus T3_C on O_PAS, for high AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAS_High_1 | main | text | Independent samples t-test |  | 2.936 | 0.988 |  | 4.127 | 0.678 |  | 1.406 | 1.406 | standardized_difference | SDs |  |  |  | p < 0.001 | t(108) = 7.369 |  | p. 26 ✓ “As shown in Figure 6 , under the high AI trust condition, the average level of perceived AI support in the high organizational AI adoption condition (M = 4.127, SD = 0.678) was significantly higher than in the low organizational AI adoption condition (M = 2.936, SD = 0.988, t(108) = 7.369, p < 0.001, Cohen’s d = 1.406).” |  |

*Why Est_T3_PAS_High_1 is the main estimate:* Simple effect comparison at high trust level in text.

### E_T3_PAS_Low — In T3, T3_T1 versus T3_C on O_PAS, for low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAS_Low_1 | main | text | Independent samples t-test |  | 2.576 | 0.731 |  | 2.642 | 0.565 |  | 0.101 | 0.101 | standardized_difference | SDs |  |  |  | p > 0.05 | t(108) = 0.535 |  | p. 26 ✓ “Under the low AI trust condition, the average level of perceived AI support in the high organizational AI adoption condition (M = 2.642, SD = 0.565) was not significantly different from the low organizational AI adoption condition (M = 2.576, SD = 0.731, t(108) = 0.535, p > 0.05, Cohen’s d = 0.101).” |  |

*Why Est_T3_PAS_Low_1 is the main estimate:* Simple effect comparison at low trust level in text.

### E_T3_PAR_Int — In T3, T3_T1 versus T3_C on O_PAR, for high AI trust condition vs low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAR_Int_1 | main | Table 15, col Perceived AI replacement β, row Organizational AI adoption × AI trust | Path analysis |  |  |  |  |  |  | 210 | -0.942*** | -0.942 | regression_coefficient | points | 0.259 |  |  | *** |  |  | p. 27 ✓ “-0.942***” | p. 26 ✓ “The interaction between organizational AI adoption manipulation and AI trust manipulation had a significant negative effect on perceived AI replacement (β = −0.942, p < 0.001).” |

*Why Est_T3_PAR_Int_1 is the main estimate:* Main path analysis estimating interaction on PAR in Study 3.

### E_T3_PAR_High — In T3, T3_T1 versus T3_C on O_PAR, for high AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAR_High_1 | main | text | Independent samples t-test |  | 2.164 | 0.633 |  | 2.964 | 1.21 |  | 0.829 | 0.829 | standardized_difference | SDs |  |  |  | p < 0.001 | t(108) = 4.345 |  | p. 27 ✗ “Under the high AI trust condition, although the average level of perceived AI replacement in the high organizational AI adoption condition (M = 2.964, SD = 1.210) was significantly different from the mean level of low organizational AI adoption condition (M = 2.164, SD = 0.633, t(108) = 4.345, p < 0.001, Cohen’s d = 0.829)” |  |

*Why Est_T3_PAR_High_1 is the main estimate:* Simple effect comparison at high trust level in text.

### E_T3_PAR_Low — In T3, T3_T1 versus T3_C on O_PAR, for low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_PAR_Low_1 | main | text | Independent samples t-test |  | 2.282 | 0.616 |  | 3.995 | 1.074 |  | 1.957 | 1.957 | standardized_difference | SDs |  |  |  | p < 0.001 | t(108) = 10.262 |  | p. 26 ✓ “As shown in Figure 7 , under the low AI trust condition, the average level of perceived AI replacement in the high organizational AI adoption condition (M = 3.995, SD = 1.074) was significantly higher than in the low organizational AI adoption condition (M = 2.282, SD = 0.616, t(108) = 10.262, p < 0.001, Cohen’s d = 1.957).” |  |

*Why Est_T3_PAR_Low_1 is the main estimate:* Simple effect comparison at low trust level in text.

### E_T3_EIP_PAS_Int — In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition vs low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_EIP_PAS_Int_1 | main | text | Bootstrap moderated mediation index difference |  |  |  |  |  |  | 210 | 0.219 | 0.219 | other | points |  | [0.065, 0.424] |  |  |  |  | p. 28 ✓ “with significant differences (diff = 0.219, 95% CI [0.065, 0.424]).” |  |

*Why Est_T3_EIP_PAS_Int_1 is the main estimate:* Moderated mediation index difference reported in text.

### E_T3_EIP_PAS_High — In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_EIP_PAS_High_1 | main | text | Indirect effect at high AI trust |  |  |  |  |  |  | 210 | 0.223 | 0.223 | regression_coefficient | points |  | [0.064, 0.427] |  |  |  |  | p. 28 ✓ “indirect effect = 0.223, 95% CI [0.064, 0.427]” |  |

*Why Est_T3_EIP_PAS_High_1 is the main estimate:* Conditional indirect effect at high trust level in text.

### E_T3_EIP_PAS_Low — In T3, T3_T1 versus T3_C on O_EIP, for low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_EIP_PAS_Low_1 | main | text | Indirect effect at low AI trust |  |  |  |  |  |  | 210 | 0.004 | 0.004 | regression_coefficient | points |  | [-0.041, 0.065] |  |  |  |  | p. 28 ✓ “indirect effect = 0.004, 95% CI [−0.041, 0.065]” |  |

*Why Est_T3_EIP_PAS_Low_1 is the main estimate:* Conditional indirect effect at low trust level in text.

### E_T3_EIP_PAR_Int — In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition vs low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_EIP_PAR_Int_1 | main | text | Bootstrap moderated mediation index difference |  |  |  |  |  |  | 210 | 0.457 | 0.457 | other | points |  | [0.215, 0.72] |  |  |  |  | p. 28 ✓ “with significant differences (diff = 0.457, 95% CI [0.215, 0.720]).” |  |

*Why Est_T3_EIP_PAR_Int_1 is the main estimate:* Moderated mediation index difference reported in text.

### E_T3_EIP_PAR_Low — In T3, T3_T1 versus T3_C on O_EIP, for low AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_EIP_PAR_Low_1 | main | text | Indirect effect at low AI trust |  |  |  |  |  |  | 210 | -0.847 | -0.847 | regression_coefficient | points |  | [-1.087, -0.644] |  |  |  |  | p. 28 ✓ “indirect effect = −0.847, 95% CI [−1.087, −0.644]” |  |

*Why Est_T3_EIP_PAR_Low_1 is the main estimate:* Conditional indirect effect at low trust level in text.

### E_T3_EIP_PAR_High — In T3, T3_T1 versus T3_C on O_EIP, for high AI trust condition

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_EIP_PAR_High_1 | main | text | Indirect effect at high AI trust |  |  |  |  |  |  | 210 | -0.390 | -0.39 | regression_coefficient | points |  | [-0.619, -0.211] |  |  |  |  | p. 28 ✓ “indirect effect = −0.390, 95% CI [−0.619, −0.211]” |  |

*Why Est_T3_EIP_PAR_High_1 is the main estimate:* Conditional indirect effect at high trust level in text.

### E_T3_OAI_ManCheck — In T3, T3_T1 versus T3_C on O_OAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_OAI_ManCheck_1 | main | text | Independent samples t-test |  | 2.427 | 0.713 |  | 4.245 | 0.597 | 210 | 2.765 | 2.765 | standardized_difference | SDs |  |  |  | p < 0.001 | t(218) = 20.515 |  | p. 26 ✓ “participants in the high organizational AI adoption condition (M = 4.245, SD = 0.597) rated organizational AI adoption significantly higher than those in the low organizational AI adoption condition (M = 2.427, SD = 0.713, t(218) = 20.515, p < 0.001, Cohen’s d = 2.765).” |  |

*Why Est_T3_OAI_ManCheck_1 is the main estimate:* Manipulation check estimate reported in text.

### E_T3_AT_ManCheck — In T3, T3_T2 versus T3_C2 on O_AT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_T3_AT_ManCheck_1 | main | text | Independent samples t-test |  | 2.544 | 0.821 |  | 3.924 | 0.617 | 210 | 1.900 | 1.9 | standardized_difference | SDs |  |  |  | p < 0.001 | t(218) = 14.087 |  | p. 26 ✓ “Similarly, participants in the high AI trust condition (M = 3.924, SD = 0.617) rated AI trust significantly higher than those in the low AI trust condition (M = 2.544, SD = 0.821, t(218) = 14.087, p < 0.001, Cohen’s d = 1.900).” |  |

*Why Est_T3_AT_ManCheck_1 is the main estimate:* Manipulation check estimate reported in text.

### Estimands without a number

- E_T2_PAS_High: The text states the interaction is plotted in Figure 4 but no numerical simple slope test results or exact slope numbers are printed for this specific condition.
- E_T2_PAS_Low: The text states the interaction is plotted in Figure 4 but no numerical simple slope test results or exact slope numbers are printed for this specific condition.
- E_T2_PAR_High: The text states the interaction is plotted in Figure 5 but no numerical simple slope test results or exact slope numbers are printed for this specific condition.
- E_T2_PAR_Low: The text states the interaction is plotted in Figure 5 but no numerical simple slope test results or exact slope numbers are printed for this specific condition.

### Effect estimates in the exhibits that belong to no estimand

- Table 6, row Perceived AI support Indirect effect: Indirect effect of organizational AI adoption on employee innovation performance via perceived AI support
- Table 6, row Perceived AI replacement Indirect effect: Indirect effect of organizational AI adoption on employee innovation performance via perceived AI replacement
- Table 8, row Perceived AI support M: Indirect effect of organizational AI adoption on employee innovation performance via perceived AI support at mean level of AI trust
- Table 8, row Perceived AI replacement M: Indirect effect of organizational AI adoption on employee innovation performance via perceived AI replacement at mean level of AI trust
- text, p. 22: Indirect effect of organizational AI adoption on employee innovation performance via perceived AI support in Study 2 (indirect effect = 0.091)
- text, p. 28: Indirect effect of organizational AI adoption manipulation on employee innovation performance via perceived AI support in Study 3 (indirect effect = 0.113)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" (p. 12 ✓) |
| identification_strategy | "regression_adjustment" (p. 16 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["worker_household_survey", "experimental_data"] (p. 12 ✓) |
| period_start_year | 2024 (p. 12 ✓) |
| period_start_month | 2 |
| period_end_year | 2024 (p. 12 ✓) |
| period_end_month | 5 |
| sample_size | 516 (p. 12 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 20 ✓) |
| focus_topic | "substitute_complement" (p. 4 ✓) |
| focus_topic_secondary | ["other"] [proposed: innovation performance] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper includes two multi-wave field surveys (observational) and one scenario experiment." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "General work in technology, manufacturing, advertising, and media industries" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 12 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Survey of general work performance in various industries." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Lower organizational AI adoption" |
| is_baseline | true |
| control_type | "other" (p. 12 ✓) |
| sample_population | "Employees in IT, manufacturing, advertising, and media industries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Lower levels of organizational AI adoption" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: various organizational AI tools] (p. 13 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "adoption" (p. 13 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Higher organizational AI adoption" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Employees in IT, manufacturing, advertising, and media industries" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Higher levels of organizational AI adoption" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: various organizational AI tools] (p. 13 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "adoption" (p. 13 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "General work in the service industry" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 20 ✓) |
| task_structure | "open_ended" (p. 20 ✓) |
| task_embodiment | "co_present" (p. 5 ✓) |
| task_notes | "Survey of service industry employees." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Lower organizational AI adoption" |
| is_baseline | true |
| control_type | "other" (p. 20 ✓) |
| sample_population | "Employees from the service industry" (p. 20 ✓) |
| sample_population_type | "professionals_in_domain" (p. 20 ✓) |
| sample_expertise | "expert" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["China"] (p. 20 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Lower levels of organizational AI adoption" (p. 20 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: various organizational AI tools] (p. 20 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "adoption" (p. 20 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Higher organizational AI adoption" |
| is_baseline | false |
| control_type | null (p. 20 ✓) |
| sample_population | "Employees from the service industry" (p. 20 ✓) |
| sample_population_type | "professionals_in_domain" (p. 20 ✓) |
| sample_expertise | "expert" (p. 20 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["China"] (p. 20 ✓) |
| n_arm | null (p. 20 ✓) |
| arm_description | "Higher levels of organizational AI adoption" (p. 20 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: various organizational AI tools] (p. 20 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "adoption" (p. 20 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Imagined frontline server task in a chain restaurant" |
| task_label | null |
| soc_major_group | "35" (p. 39 ✓) |
| task_structure | "open_ended" (p. 26 ✓) |
| task_embodiment | "co_present" (p. 39 ✓) |
| task_notes | "Scenario-based experiment where participants imagine working as a frontline server." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Low organizational AI adoption condition" |
| is_baseline | true |
| control_type | "other_ai" (p. 39 ✓) |
| sample_population | "service industry employees" (p. 25 ✓) |
| sample_population_type | "professionals_in_domain" (p. 25 ✓) |
| sample_expertise | "expert" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["China"] (p. 25 ✓) |
| n_arm | null (p. 39 ✓) |
| arm_description | "Low organizational AI adoption scenario vignette with occasional AI use" (p. 39 ✓) |
| arm_notes | null |
| ai_model | "AI machines" (p. 39 ✓) |
| ai_role | "ai_advice" (p. 40 ✓) |
| ai_use_required | "optional" (p. 39 ✗) |
| is_agentic | false (p. 40 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "High organizational AI adoption condition" |
| is_baseline | false |
| control_type | null (p. 39 ✓) |
| sample_population | "service industry employees" (p. 25 ✓) |
| sample_population_type | "professionals_in_domain" (p. 25 ✓) |
| sample_expertise | "expert" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["China"] (p. 25 ✓) |
| n_arm | null (p. 39 ✓) |
| arm_description | "High organizational AI adoption scenario vignette with frequent AI use" (p. 39 ✓) |
| arm_notes | null |
| ai_model | "AI machines" (p. 39 ✓) |
| ai_role | "ai_advice" (p. 39 ✓) |
| ai_use_required | "required" (p. 39 ✓) |
| is_agentic | true (p. 39 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Low AI trust condition" |
| is_baseline | true |
| control_type | "other" (p. 40 ✓) |
| sample_population | "service industry employees" (p. 25 ✓) |
| sample_population_type | "professionals_in_domain" (p. 25 ✓) |
| sample_expertise | "expert" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["China"] (p. 25 ✓) |
| n_arm | null (p. 40 ✓) |
| arm_description | "Low AI trust scenario vignette with opaque decision processes" (p. 40 ✓) |
| arm_notes | null |
| ai_model | "AI machines" (p. 40 ✓) |
| ai_role | "ai_advice" (p. 40 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 40 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "High AI trust condition" |
| is_baseline | false |
| control_type | null (p. 40 ✓) |
| sample_population | "service industry employees" (p. 25 ✓) |
| sample_population_type | "professionals_in_domain" (p. 25 ✓) |
| sample_expertise | "expert" (p. 25 ✓) |
| sample_representativeness | "non_representative_sample" (p. 25 ✓) |
| countries | ["China"] (p. 25 ✓) |
| n_arm | null (p. 40 ✓) |
| arm_description | "High AI trust scenario vignette with reliable AI performance" (p. 40 ✓) |
| arm_notes | null |
| ai_model | "AI machines" (p. 40 ✓) |
| ai_role | "ai_advice" (p. 40 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | false (p. 40 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

## The assembled record and its checks

3 task(s), 8 arm(s), 91 result row(s) (34 reference-arm rows, 77 marked main). Quotes found: 269/272.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Employee innovation performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Employee innovation performance M2, row OAI |
| T1 | T1 | C | Employee innovation performance | full sample |  | main | ✓ |  |  |  | 0.479*** |  | *** | Table 5, col Employee innovation performance M2, row OAI |
| T1 | T1 | C | Employee innovation performance | full sample |  | supporting |  |  |  |  | 0.480*** |  | *** | Table 4, col 7, row 11.EIP |
| T1 | T1 | C | Employee innovation performance | full sample |  | supporting |  |  |  |  | 0.302*** |  | *** | Table 5, col Employee innovation performance M4, row OAI |
| T1 | T1 | C | Employee innovation performance | full sample |  | supporting |  |  |  |  | 0.617*** |  | *** | Table 5, col Employee innovation performance M6, row OAI |
| T1 | T1 | C | Employee innovation performance | full sample |  | robustness |  |  |  |  | 0.4168 | 0.0392 |  | Table 6, col Effect, row Perceived AI support Total effect |
| T1 | T1 | C | Employee innovation performance | full sample |  | robustness |  |  |  |  | 0.2632 | 0.036 |  | Table 6, col Effect, row Perceived AI support Direct effect |
| T1 | T1 | C | Employee innovation performance | full sample |  | robustness |  |  |  |  | 0.4168 | 0.0392 |  | Table 6, col Effect, row Perceived AI replacement Total effect |
| T1 | T1 | C | Employee innovation performance | full sample |  | robustness |  |  |  |  | 0.5368 | 0.0401 |  | Table 6, col Effect, row Perceived AI replacement Direct effect |
| T1 | C |  | Perceived AI support | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Perceived AI support M8, row OAI |
| T1 | T1 | C | Perceived AI support | full sample |  | main | ✓ |  |  |  | 0.476*** |  | *** | Table 5, col Perceived AI support M8, row OAI |
| T1 | T1 | C | Perceived AI support | full sample |  | supporting |  |  |  |  | 0.471*** |  | *** | Table 4, col 7, row 9. PAS |
| T1 | T1 | C | Perceived AI support | full sample |  | supporting |  |  |  |  | 0.152*** |  | *** | Table 7, col Perceived AI support M12, row Organizational AI adoption |
| T1 | C |  | Perceived AI replacement | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Perceived AI replacement M10, row OAI |
| T1 | T1 | C | Perceived AI replacement | full sample |  | main | ✓ |  |  |  | 0.303*** |  | *** | Table 5, col Perceived AI replacement M10, row OAI |
| T1 | T1 | C | Perceived AI replacement | full sample |  | supporting |  |  |  |  | 0.302*** |  | *** | Table 4, col 7, row 10.PAR |
| T1 | T1 | C | Perceived AI replacement | full sample |  | supporting |  |  |  |  | 0.538*** |  | *** | Table 7, col Perceived AI replacement M15, row Organizational AI adoption |
| T1 | C |  | Perceived AI support | high level vs low level of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Perceived AI support M13, row Organizational AI adoption × AI trust |
| T1 | T1 | C | Perceived AI support | high level vs low level of AI trust |  | main | ✓ |  |  |  | 0.122*** |  | *** | Table 7, col Perceived AI support M13, row Organizational AI adoption × AI trust |
| T1 | C |  | Perceived AI support | high level of AI trust |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived AI support | high level of AI trust |  | main | ✓ |  |  |  | 0.178 |  | p < 0.001 | text |
| T1 | C |  | Perceived AI support | low level of AI trust |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived AI support | low level of AI trust |  | main | ✓ |  |  |  | 0.028 |  | p > 0.05 | text |
| T1 | C |  | Perceived AI replacement | high level vs low level of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Perceived AI replacement M16, row Organizational AI adoption × AI trust |
| T1 | T1 | C | Perceived AI replacement | high level vs low level of AI trust |  | main | ✓ |  |  |  | -0.137*** |  | *** | Table 7, col Perceived AI replacement M16, row Organizational AI adoption × AI trust |
| T1 | C |  | Perceived AI replacement | high level of AI trust |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived AI replacement | high level of AI trust |  | main | ✓ |  |  |  | 0.270 |  | p < 0.001 | text |
| T1 | C |  | Perceived AI replacement | low level of AI trust |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Perceived AI replacement | low level of AI trust |  | main | ✓ |  |  |  | 0.404 |  | p < 0.001 | text |
| T1 | C |  | Employee innovation performance | high level vs low level of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Effect, row Perceived AI support Index |
| T1 | T1 | C | Employee innovation performance | high level vs low level of AI trust |  | main | ✓ |  |  |  | 0.0405 | 0.0232 |  | Table 8, col Effect, row Perceived AI support Index |
| T1 | C |  | Employee innovation performance | high level of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Effect, row Perceived AI support M + 1SD |
| T1 | T1 | C | Employee innovation performance | high level of AI trust |  | main | ✓ |  |  |  | 0.0754 | 0.0175 |  | Table 8, col Effect, row Perceived AI support M + 1SD |
| T1 | C |  | Employee innovation performance | low level of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Effect, row Perceived AI support M-1SD |
| T1 | T1 | C | Employee innovation performance | low level of AI trust |  | main | ✓ |  |  |  | 0.0120 | 0.0281 |  | Table 8, col Effect, row Perceived AI support M-1SD |
| T1 | T1 | C | Employee innovation performance | high level vs low level of AI trust |  | main | ✓ |  |  |  | 0.0560 | 0.0183 |  | Table 8, col Effect, row Perceived AI replacement Index |
| T1 | T1 | C | Employee innovation performance | high level of AI trust |  | main | ✓ |  |  |  | -0.1765 | 0.0323 |  | Table 8, col Effect, row Perceived AI replacement M + 1SD |
| T1 | T1 | C | Employee innovation performance | low level of AI trust |  | main | ✓ |  |  |  | -0.2642 | 0.0357 |  | Table 8, col Effect, row Perceived AI replacement M-1SD |
| T2 | C2 |  | Employee innovation performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Employee innovation performance β, row Organizational AI adoption |
| T2 | T2 | C2 | Employee innovation performance | full sample |  | main | ✓ |  |  |  | 0.277*** | 0.067 | *** | Table 13, col Employee innovation performance β, row Organizational AI adoption |
| T2 | T2 | C2 | Employee innovation performance | full sample |  | supporting |  |  |  |  | 0.290*** |  | *** | Table 12, col 9, row 12.EIP |
| T2 | C2 |  | Perceived AI support | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Perceived AI support β, row Organizational AI adoption |
| T2 | T2 | C2 | Perceived AI support | full sample |  | main | ✓ |  |  |  | 0.250*** | 0.048 | *** | Table 13, col Perceived AI support β, row Organizational AI adoption |
| T2 | T2 | C2 | Perceived AI support | full sample |  | supporting |  |  |  |  | 0.344*** |  | *** | Table 12, col 9, row 10. PAS |
| T2 | C2 |  | Perceived AI replacement | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Perceived AI replacement β, row Organizational AI adoption |
| T2 | T2 | C2 | Perceived AI replacement | full sample |  | main | ✓ |  |  |  | 0.180** | 0.066 | ** | Table 13, col Perceived AI replacement β, row Organizational AI adoption |
| T2 | T2 | C2 | Perceived AI replacement | full sample |  | supporting |  |  |  |  | 0.214*** |  | *** | Table 12, col 9, row 11. PAR |
| T2 | C2 |  | Perceived AI support | higher levels vs lower levels of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Perceived AI support β, row Organizational AI adoption × AI trust |
| T2 | T2 | C2 | Perceived AI support | higher levels vs lower levels of AI trust |  | main | ✓ |  |  |  | 0.257* | 0.113 | * | Table 13, col Perceived AI support β, row Organizational AI adoption × AI trust |
| T2 | C2 |  | Perceived AI replacement | higher levels vs lower levels of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 13, col Perceived AI replacement β, row Organizational AI adoption × AI trust |
| T2 | T2 | C2 | Perceived AI replacement | higher levels vs lower levels of AI trust |  | main | ✓ |  |  |  | -0.366* | 0.146 | * | Table 13, col Perceived AI replacement β, row Organizational AI adoption × AI trust |
| T2 | C2 |  | Employee innovation performance | higher levels vs lower levels of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 14, col Effect, row Perceived AI support Index |
| T2 | T2 | C2 | Employee innovation performance | higher levels vs lower levels of AI trust |  | main | ✓ |  |  |  | 0.115 | 0.056 |  | Table 14, col Effect, row Perceived AI support Index |
| T2 | C2 |  | Employee innovation performance | higher levels of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 14, col Effect, row Perceived AI support M + 1SD |
| T2 | T2 | C2 | Employee innovation performance | higher levels of AI trust |  | main | ✓ |  |  |  | 0.148 | 0.043 |  | Table 14, col Effect, row Perceived AI support M + 1SD |
| T2 | C2 |  | Employee innovation performance | lower levels of AI trust |  | reference | ✓ |  |  |  |  |  |  | Table 14, col Effect, row Perceived AI support M-1SD |
| T2 | T2 | C2 | Employee innovation performance | lower levels of AI trust |  | main | ✓ |  |  |  | 0.034 | 0.035 |  | Table 14, col Effect, row Perceived AI support M-1SD |
| T2 | T2 | C2 | Employee innovation performance | higher levels vs lower levels of AI trust |  | main | ✓ |  |  |  | 0.145 | 0.059 |  | Table 14, col Effect, row Perceived AI replacement Index |
| T2 | T2 | C2 | Employee innovation performance | higher levels of AI trust |  | main | ✓ |  |  |  | 0.014 | 0.039 |  | Table 14, col Effect, row Perceived AI replacement M + 1SD |
| T2 | T2 | C2 | Employee innovation performance | lower levels of AI trust |  | main | ✓ |  |  |  | -0.130 | 0.037 |  | Table 14, col Effect, row Perceived AI replacement M-1SD |
| T3 | C3 |  | Employee innovation performance | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 15, col Employee innovation performance β, row Organizational AI adoption manipulationa |
| T3 | T3 | C3 | Employee innovation performance | full sample |  | main | ✓ |  |  |  | 1.272*** | 0.114 | *** | Table 15, col Employee innovation performance β, row Organizational AI adoption manipulationa |
| T3 | C3 |  | Perceived AI support | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 15, col Perceived AI support β, row Organizational AI adoption manipulationa |
| T3 | T3 | C3 | Perceived AI support | full sample |  | main | ✓ |  |  |  | 0.596*** | 0.105 | *** | Table 15, col Perceived AI support β, row Organizational AI adoption manipulationa |
| T3 | C3 |  | Perceived AI replacement | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 15, col Perceived AI replacement β, row Organizational AI adoption manipulationa |
| T3 | T3 | C3 | Perceived AI replacement | full sample |  | main | ✓ |  |  |  | 1.276** | 0.124 | ** | Table 15, col Perceived AI replacement β, row Organizational AI adoption manipulationa |
| T3 | C3 |  | Perceived AI support | high AI trust condition vs low AI trust condition |  | reference | ✓ |  |  |  |  |  |  | Table 15, col Perceived AI support β, row Organizational AI adoption × AI trust |
| T3 | T3 | C3 | Perceived AI support | high AI trust condition vs low AI trust condition |  | main | ✓ |  |  |  | 1.149*** | 0.207 | *** | Table 15, col Perceived AI support β, row Organizational AI adoption × AI trust |
| T3 | C3 |  | Perceived AI support | high AI trust condition |  | reference | ✓ |  | 2.936 | 0.988 |  |  |  | text |
| T3 | T3 | C3 | Perceived AI support | high AI trust condition |  | main | ✓ |  | 4.127 | 0.678 | 1.406 |  | p < 0.001 | text |
| T3 | C3 |  | Perceived AI support | low AI trust condition |  | reference | ✓ |  | 2.576 | 0.731 |  |  |  | text |
| T3 | T3 | C3 | Perceived AI support | low AI trust condition |  | main | ✓ |  | 2.642 | 0.565 | 0.101 |  | p > 0.05 | text |
| T3 | C3 |  | Perceived AI replacement | high AI trust condition vs low AI trust condition |  | reference | ✓ |  |  |  |  |  |  | Table 15, col Perceived AI replacement β, row Organizational AI adoption × AI trust |
| T3 | T3 | C3 | Perceived AI replacement | high AI trust condition vs low AI trust condition |  | main | ✓ |  |  |  | -0.942*** | 0.259 | *** | Table 15, col Perceived AI replacement β, row Organizational AI adoption × AI trust |
| T3 | C3 |  | Perceived AI replacement | low AI trust condition |  | reference | ✓ |  | 2.282 | 0.616 |  |  |  | text |
| T3 | T3 | C3 | Perceived AI replacement | low AI trust condition |  | main | ✓ |  | 3.995 | 1.074 | 1.957 |  | p < 0.001 | text |
| T3 | C3 |  | Perceived AI replacement | high AI trust condition |  | reference | ✓ |  | 2.164 | 0.633 |  |  |  | text |
| T3 | T3 | C3 | Perceived AI replacement | high AI trust condition |  | main | ✓ |  | 2.964 | 1.21 | 0.829 |  | p < 0.001 | text |
| T3 | C3 |  | Employee innovation performance | high AI trust condition vs low AI trust condition |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C3 | Employee innovation performance | high AI trust condition vs low AI trust condition |  | main | ✓ |  |  |  | 0.219 |  |  | text |
| T3 | C3 |  | Employee innovation performance | high AI trust condition |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C3 | Employee innovation performance | high AI trust condition |  | main | ✓ |  |  |  | 0.223 |  |  | text |
| T3 | C3 |  | Employee innovation performance | low AI trust condition |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C3 | Employee innovation performance | low AI trust condition |  | main | ✓ |  |  |  | 0.004 |  |  | text |
| T3 | T3 | C3 | Employee innovation performance | high AI trust condition vs low AI trust condition |  | main | ✓ |  |  |  | 0.457 |  |  | text |
| T3 | T3 | C3 | Employee innovation performance | low AI trust condition |  | main | ✓ |  |  |  | -0.847 |  |  | text |
| T3 | T3 | C3 | Employee innovation performance | high AI trust condition |  | main | ✓ |  |  |  | -0.390 |  |  | text |
| T3 | C3 |  | Organizational AI adoption manipulation check | full sample |  | reference | ✓ |  | 2.427 | 0.713 |  |  |  | text |
| T3 | T3 | C3 | Organizational AI adoption manipulation check | full sample |  | main | ✓ |  | 4.245 | 0.597 | 2.765 |  | p < 0.001 | text |
| T3 | C4 |  | AI trust manipulation check | full sample |  | reference | ✓ |  | 2.544 | 0.821 |  |  |  | text |
| T3 | T4 | C4 | AI trust manipulation check | full sample |  | main | ✓ |  | 3.924 | 0.617 | 1.900 |  | p < 0.001 | text |

### Checks: 18 failing, 304 warnings

- **fail** `tasks[2].arms[0].ai_use_required` quote_not_found: quote not found in the PDF text (p. 39): "you occasionally use these machines and interact with them"
- **fail** `tasks[2].results[17].stats` quote_not_found: quote not found in the PDF text (p. 27): "Under the high AI trust condition, although the average level of perceived AI replacement in the high organizational AI "
- **fail** `tasks[2].results[17].effect` quote_not_found: quote not found in the PDF text (p. 27): "Under the high AI trust condition, although the average level of perceived AI replacement in the high organizational AI "
- **fail** `tasks[2].results[8].stats:sd` number_not_in_quote: sd = 0.988 does not appear in its quote
- **fail** `tasks[2].results[10].stats:sd` number_not_in_quote: sd = 0.731 does not appear in its quote
- **fail** `tasks[2].results[14].stats:sd` number_not_in_quote: sd = 0.616 does not appear in its quote
- **fail** `tasks[2].results[16].stats:sd` number_not_in_quote: sd = 0.633 does not appear in its quote
- **fail** `tasks[2].results[27].stats:sd` number_not_in_quote: sd = 0.713 does not appear in its quote
- **fail** `tasks[2].results[29].stats:sd` number_not_in_quote: sd = 0.821 does not appear in its quote
- **fail** `tasks[0].results[35]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[36]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[37]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[19]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[20]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[21]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[24]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[25]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[26]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 516 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.0392 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.3403 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.4938 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.036 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.1937 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.3343 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0392 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.3403 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.4938 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0401 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.4581 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.6149 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 516 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 516 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[24].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.0232 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.0043 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.0862 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.0175 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:ci_low` number_on_page_not_in_quote: ci_low = 0.0411 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.1107 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.0281 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.0413 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.0677 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[36].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.0323 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.2443 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.1176 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 516 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.0357 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:ci_low` number_on_page_not_in_quote: ci_low = -0.3397 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.1987 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 0.048 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.066 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 0.113 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 354 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 8 of 8; outcomes 5 of 5
- estimands: 47 in both runs, 0 only here, 0 only in r2
- estimates: 57 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 5/12, arms 55/64
- design cells over 0 runs and the primary: 58 agree, 26 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('worker_household_survey',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('other',) (1), ('productivity',) (1), ('substitute_complement',) (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[0].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[0].ai_role`: 'other' by 2 of 3 readings; also none (1)
- `tasks[0].arms[0].ai_measure`: 'adoption' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[1].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[1].task_embodiment`: 'co_present' by 2 of 3 readings; also None (1)
- `tasks[1].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[1].arms[0].ai_role`: 'other' by 2 of 3 readings; also none (1)
- `tasks[1].arms[0].ai_measure`: 'adoption' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[2].soc_major_group`: '35' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[2].task_embodiment`: 'co_present' by 2 of 3 readings; also None (1)
- `tasks[2].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[0].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
- `tasks[2].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[1].ai_role`: 3 readings, no majority: ai_advice (1), other (1), ai_acts_human_oversees (1)
- `tasks[2].arms[1].is_agentic`: False by 2 of 3 readings; also True (1)
- `tasks[2].arms[2].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[2].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
- `tasks[2].arms[3].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[3].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
