# Split extraction, a trial — Promotion or substitution? The effect of AI assistants on physician performance in online healthcare platforms (e256115cf988)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 120,921 input and 64,979 output tokens, about $1.02. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Medical consultations on OHP | Regular medical consultation services on the OHP by physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors. | physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors | p. 8 ✓ “We collected data from 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors.” |
| T2 | Medical consultations on OHP (expanded sample) | Regular medical consultation services on the OHP by physicians specializing in an expanded set of diseases (high-risk and low-risk). | physicians across three high-risk specialties and three low-risk specialties | p. 11 ✓ “Specifically, we collected data from 4,810 physicians across three high-risk specialties (cardiology, cerebrovascular diseases, and leukemia) and three low-risk specialties (gynecological diseases, anemia, and tuberculosis)” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | without AI assistants | physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors | 2926 | p. 8 ✓ “2,926 physicians in the control group (without AI assistants)” | p. 8 ✓ “2,926 physicians in the control group (without AI assistants)” |
| T1 | T1 |  |  | Treatment group | AI assistants trained on each physician’s historical data | physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors | 742 | p. 8 ✓ “742 physicians in the treatment group (with AI assistants).” | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature” |
| C2 | T2 | yes | no_ai_concurrent | Control group (expanded sample) | without AI assistants | physicians across three high-risk specialties and three low-risk specialties | 3034 |  | p. 11 ✓ “In the first week of November 2025, the platform implemented a large-scale rollout of AI assistants” |
| T2 | T2 |  |  | Treatment group (expanded sample) | received the AI assistant feature | physicians across three high-risk specialties and three low-risk specialties | 1776 | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” |
| C3 | T1 | yes | no_ai_concurrent | LA-PSM Control group | physicians who had AI assistants after June 2025 as the new control group | physicians who had AI assistants after June 2025 | 1524 | p. 13 ✓ “AI assistants after June 2025 as the new control group (1,524 physicians” | p. 13 ✓ “AI assistants after June 2025 as the new control group (1,524 physicians” |
| T3 | T1 |  |  | Fake treatment group | assigned to a fake treatment group | half of the control physicians |  |  | p. 12 ✓ “we randomly assigned half of the control physicians to a fake treatment group” |
| C4 | T1 | yes | no_ai_concurrent | Fake control group | not assigned to fake treatment | the other half of the control physicians |  |  | p. 12 ✓ “randomly assigned half of the control physicians to a fake treatment group and re-estimated the DID model” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_ConVol | monthly consultation volume | log | up | performance | output_count | productivity_time | worker | the number of online consultation orders the physician received per month | p. 8 ✓ “The dependent variable ConVol i,t represents the monthly consultation volume of a physician” |
| O_RevVol | monthly review volume | log | up | performance | output_count | productivity_time | worker | the monthly review volume of physicians | p. 13 ✓ “we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_ConVol | full sample |  | ai_vs_no_ai |  | Table 2, Table 4 | In Task 1, Treatment group versus Control group on monthly consultation volume. | p. 10 ✓ “Table 2 presents estimation results examining the effect of the introduction of AI assistants on physician consultation volume.” |
| E2 | T1 | T1 vs C | O_ConVol | Matched samples |  | ai_vs_no_ai |  | Table 2 | In Task 1, Treatment group versus Control group on monthly consultation volume, for Matched samples. | p. 10 ✓ “Model 2 presents the results of the PSM-DID model, which is consistent with the previous results.” |
| E3 | T2 | T2 vs C2 | O_ConVol | full sample |  | ai_vs_no_ai |  | Table 3 | In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume. | p. 12 ✓ “The results in Table 3 consistently indicate that introducing AI assistants has a robust positive effect on consultation volume.” |
| E4 | T2 | T2 vs C2 | O_ConVol | Matched samples |  | ai_vs_no_ai |  | Table 3 | In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for Matched samples. | p. 11 ✓ “Table 3. Regression results of expanded sample ... Matched samples Model 2” |
| E5 | T2 | T2 vs C2 | O_ConVol | High-risk full samples |  | ai_vs_no_ai |  | Table 3 | In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for High-risk full samples. | p. 12 ✓ “Table 3. Regression results of expanded sample Variables Full samples Matched” |
| E6 | T2 | T2 vs C2 | O_ConVol | High-risk matched samples |  | ai_vs_no_ai |  | Table 3 | In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for High-risk matched samples. | p. 11 ✓ “Table 3. Regression results of expanded sample ... High-risk matched samples Model 4” |
| E7 | T2 | T2 vs C2 | O_ConVol | Low-risk full samples |  | ai_vs_no_ai |  | Table 3 | In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for Low-risk full samples. | p. 12 ✓ “Table 3. Regression results of expanded sample Variables Full samples Matched” |
| E8 | T2 | T2 vs C2 | O_ConVol | Low-risk matched samples |  | ai_vs_no_ai |  | Table 3 | In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for Low-risk matched samples. | p. 11 ✓ “Table 3. Regression results of expanded sample ... Low-risk matched samples Model 6” |
| E9 | T1 | T1 vs C3 | O_ConVol | LA-PSM matched sample |  | ai_vs_no_ai |  | Table 4 | In Task 1, Treatment group versus LA-PSM Control group on monthly consultation volume, for LA-PSM matched sample. | p. 13 ✓ “matched them to the original treatment group using PSM to re-estimate the treatment effect.” |
| E10 | T1 | T1 vs C | O_RevVol | full sample |  | ai_vs_no_ai |  | Table 4 | In Task 1, Treatment group versus Control group on monthly review volume. | p. 13 ✓ “Fourth, we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |
| E11 | T1 | T1 vs C | O_ConVol | One-to-one matched sample |  | ai_vs_no_ai |  | Table 4 | In Task 1, Treatment group versus Control group on monthly consultation volume, for One-to-one matched sample. | p. 13 ✓ “we re-estimated the model using one-to-one nearest neighbor PSM matching.” |
| E12 | T1 | T1 vs C | O_ConVol | CEM matched sample |  | ai_vs_no_ai |  | Table 4 | In Task 1, Treatment group versus Control group on monthly consultation volume, for CEM matched sample. | p. 13 ✓ “we used the coarsened exact matching (CEM) method to match physician samples and re-estimated the treatment effect.” |
| E13 | T1 | T1 vs C | O_ConVol | higher reputation vs lower reputation |  | interaction |  | Table 5 | In Task 1, Treatment group versus Control group on monthly consultation volume, for higher reputation vs lower reputation. | p. 13 ✓ “Model 1 in Table 5 examines the moderating effect of physician reputation.” |
| E14 | T1 | T1 vs C | O_ConVol | broader knowledge breadth vs narrower knowledge breadth |  | interaction |  | Table 5 | In Task 1, Treatment group versus Control group on monthly consultation volume, for broader knowledge breadth vs narrower knowledge breadth. | p. 13 ✓ “Model 2 in Table 5 adds the moderating effect of physician knowledge breadth.” |
| E15 | T1 | T1 vs C | O_ConVol | Male |  | ai_vs_no_ai |  | Table 6 | In Task 1, Treatment group versus Control group on monthly consultation volume, for Male. | p. 16 ✓ “Table 6. Regression results of heterogeneity analysis ... Gender 5 1 model 1” |
| E16 | T1 | T1 vs C | O_ConVol | Female |  | ai_vs_no_ai |  | Table 6 | In Task 1, Treatment group versus Control group on monthly consultation volume, for Female. | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians” |
| E17 | T1 | T1 vs C | O_ConVol | Male vs Female |  | interaction |  | Table 6 | In Task 1, Treatment group versus Control group on monthly consultation volume, for Male vs Female. | p. 13 ✓ “the interaction term between the introduction of AI assistants and gender is statistically insignificant” |
| E18 | T1 | T1 vs C | O_ConVol | First-tier city |  | ai_vs_no_ai |  | Table 6 | In Task 1, Treatment group versus Control group on monthly consultation volume, for First-tier city. | p. 16 ✓ “Table 6. Regression results of heterogeneity analysis Variables Gender 5 1” |
| E19 | T1 | T1 vs C | O_ConVol | Non-first-tier city |  | ai_vs_no_ai |  | Table 6 | In Task 1, Treatment group versus Control group on monthly consultation volume, for Non-first-tier city. | p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities” |
| E20 | T1 | T1 vs C | O_ConVol | First-tier city vs Non-first-tier city |  | interaction |  | Table 6 | In Task 1, Treatment group versus Control group on monthly consultation volume, for First-tier city vs Non-first-tier city. | p. 13 ✓ “The statistically significant interaction term ... confirms that the positive effect of AI assistants on consultation volume is concentrated among physicians practicing in non-first-tier cities.” |
| E21 | T1 | T3 vs C4 | O_ConVol | full sample |  | ai_vs_no_ai |  | Table A7 | In Task 1, Fake treatment group versus Fake control group on monthly consultation volume. | p. 24 ✓ “Table A7. Regression results of placebo treatment tests Variables “Fake” treatment group September” |
| E22 | T1 | T1 vs C | O_ConVol | full sample | September | ai_vs_no_ai |  | Table A7 | In Task 1, Treatment group versus Control group on monthly consultation volume, at September. | p. 24 ✓ “Table A7. Regression results of placebo treatment tests Variables “Fake” treatment” |
| E23 | T1 | T1 vs C | O_ConVol | full sample | October | ai_vs_no_ai |  | Table A7 | In Task 1, Treatment group versus Control group on monthly consultation volume, at October. | p. 24 ✓ “Table A7. Regression results of placebo treatment tests ... October Model 3” |
| E24 | T1 | T1 vs C | O_ConVol | full sample | November | ai_vs_no_ai |  | Table A7 | In Task 1, Treatment group versus Control group on monthly consultation volume, at November. | p. 24 ✓ “Table A7. Regression results of placebo treatment tests ... November Model 4” |

## b. The exhibits as printed

### Table 1 (p. 9) — Table 1. Variable description and descriptive statistics

Cells found on the page: 49/49 (table_cells).

| Variables | Description | Mean | S.D. | Min | Max |
|---|---|---|---|---|---|
| Dependent variable |  |  |  |  |  |
| ConVol a | The number of online consultation orders the physician received per month | 3.864 | 1.376 | 0 | 8.147 |
| Independent variables |  |  |  |  |  |
| Post | 1 if after the AI assistant feature is launched; 0 otherwise | 0.545 | 0.498 | 0 | 1 |
| Treat | 1 if the physician has an AI assistant; 0 otherwise | 0.202 | 0.402 | 0 | 1 |
| Moderating variables |  |  |  |  |  |
| Reputation | The average patient satisfaction score | 3.919 | 0.506 | 2.400 | 5 |
| KnowBreadth | The diversity of disease types treated by the physician | 1.669 | 0.743 | 0 | 4.105 |
| Control variables |  |  |  |  |  |
| HosLevel | 1 if the physician works in a Grade A tertiary-level hospital; 0 otherwise | 0.954 | 0.211 | 0 | 1 |
| CliTitle | 4 for chief physician; 3 for deputy chief physician; 2 for attending physician; 1 for resident physician; 0 otherwise | 3.360 | 0.750 | 0 | 4 |
| AcaTitle | 4 for professor; 3 for associate professor; 2 for lecturer; 1 for teaching assistant; 0 otherwise | 1.614 | 1.732 | 0 | 4 |
| CumCon a | The cumulative numbers of consultations | 7.865 | 1.390 | 0 | 11.865 |
| CumRev a | The cumulative numbers of reviews | 4.479 | 1.962 | 0 | 8.496 |
| CumArt a | The cumulative numbers of articles | 2.456 | 1.816 | 0 | 9.170 |

*Notes:* Note(s): a Natural logarithmic transformation applied
Source(s): Authors’ own work

### Table 2 (p. 11) — Table 2. Regression results

Cells found on the page: 40/40 (table_cells).

| Variables | Full samples Model 1 | Matched samples Model 2 |
|---|---|---|
| Treat 3 Post | 0.036** | 0.138** |
| Treat 3 Post (SE) | (0.018) | (0.056) |
| HosLevel | 0.097 | 0.193 |
| HosLevel (SE) | (0.220) | (0.525) |
| CliTitle | 0.114*** | 0.076 |
| CliTitle (SE) | (0.038) | (0.136) |
| AcaTitle | 0.033 | 0.143** |
| AcaTitle (SE) | (0.035) | (0.066) |
| CumCon a | 0.033 | 0.091 |
| CumCon a (SE) | (0.044) | (0.119) |
| CumRev a | 0.029 | 0.029 |
| CumRev a (SE) | (0.094) | (0.252) |
| CumArt a | 0.180*** | 0.097 |
| CumArt a (SE) | (0.046) | (0.106) |
| Constant | 3.133*** | 3.223*** |
| Constant (SE) | (0.448) | (1.035) |
| Physician FE | Yes | Yes |
| Time FE | Yes | Yes |
| R-squared | 0.833 | 0.862 |
| F | 4.58 | 2.45 |
| Observations | 40,348 | 17,105 |

*Notes:* Note(s): a Natural logarithmic transformation applied. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1
Source(s): Authors’ own work

### Table 3 (p. 12) — Table 3. Regression results of expanded sample

Cells found on the page: 44/44 (table_cells).

| Variables | Full samples Model 1 | Matched samples Model 2 | High-risk full samples Model 3 | High-risk matched samples Model 4 | Low-risk full samples Model 5 | Low-risk matched samples Model 6 |
|---|---|---|---|---|---|---|
| Treat 3 Post | 0.054*** | 0.071** | 0.046** | 0.100* | 0.061*** | 0.083* |
| Treat 3 Post (SE) | (0.013) | (0.035) | (0.019) | (0.051) | (0.017) | (0.044) |
| Constant | 0.861 | 1.661 | 0.981 | 6.267 | 0.528 | 5.288** |
| Constant (SE) | (1.172) | (4.098) | (1.716) | (4.981) | (1.704) | (2.591) |
| Control Variables a | Yes | Yes | Yes | Yes | Yes | Yes |
| Physician FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes | Yes | Yes | Yes |
| R-squared | 0.837 | 0.820 | 0.823 | 0.815 | 0.845 | 0.823 |
| F | 6.25 | 18.82 | 2.51 | 38.46 | 3.93 | 8.93 |
| Observations | 76,960 | 9,952 | 34,496 | 4,816 | 42,464 | 5,792 |

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1
Source(s): Authors’ own work

### Table 4 (p. 14) — Table 4. Regression results of robustness tests

Cells found on the page: 44/44 (table_cells).

| Variables | ConVol a LA-PSM Model 1 | RevVol a Alternative dependent variable Model 2 | ConVol a One-to-one matching Model 3 | ConVol a CEM Model 4 | ConVol a Hospital-time FE Model 5 | ConVol Negative binomial regression Model 6 |
|---|---|---|---|---|---|---|
| Treat 3 Post | 0.098** | 0.121* | 0.054* | 0.183*** | 0.035* | 0.026* |
| Treat 3 Post (SE) | (0.044) | (0.062) | (0.029) | (0.015) | (0.020) | (0.016) |
| Constant | 2.757** | 3.238*** | 1.377 | 1.757*** | 2.541*** | 4.608*** |
| Constant (SE) | (1.231) | (1.245) | (1.669) | (0.228) | (0.516) | (0.512) |
| Control Variables b | Yes | Yes | Yes | Yes | Yes | Yes |
| Physician FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Hospital-Time FE | No | No | No | No | Yes | No |
| R-squared | 0.856 | 0.873 | 0.846 | 0.513 | 0.859 | – |
| F | 3.11 | 1.65 | 1.61 | 42.89 | 4.10 | – |
| Wald χ 2 | – | – | – | – | – | 1.0eþ07 |
| Observations | 8,294 | 8,668 | 14,366 | 40,348 | 36,157 | 40,348 |

*Notes:* Note(s): a Natural logarithmic transformation applied, b Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1
Source(s): Authors’ own work

### Table 5 (p. 15) — Table 5. Regression results of moderating effects

Cells found on the page: 44/44 (table_cells).

| Variables | Model 1 | Model 2 |
|---|---|---|
| Treat 3 Post | 0.300* | 0.111** |
| Treat 3 Post (SE) | (0.166) | (0.048) |
| Treat 3 Post 3 Reputation | 0.072* |  |
| Treat 3 Post 3 Reputation (SE) | (0.039) |  |
| Treat 3 Reputation | 0.032 |  |
| Treat 3 Reputation (SE) | (0.168) |  |
| Post 3 Reputation | 0.083*** |  |
| Post 3 Reputation (SE) | (0.024) |  |
| Reputation | 0.623*** |  |
| Reputation (SE) | (0.110) |  |
| Treat 3 Post 3 KnowBreadth |  | 0.053** |
| Treat 3 Post 3 KnowBreadth (SE) |  | (0.026) |
| Treat 3 KnowBreadth |  | 0.686** |
| Treat 3 KnowBreadth (SE) |  | (0.310) |
| Post 3 KnowBreadth |  | 0.010 |
| Post 3 KnowBreadth (SE) |  | (0.015) |
| KnowBreadth |  | 0.234** |
| KnowBreadth (SE) |  | (0.104) |
| Constant | 0.816 | 2.909*** |
| Constant (SE) | (0.510) | (0.434) |
| Control Variables a | Yes | Yes |
| Physician FE | Yes | Yes |
| Time FE | Yes | Yes |
| R-squared | 0.834 | 0.833 |
| F | 9.17 | 5.06 |
| Observations | 40,348 | 40,348 |

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1
Source(s): Authors’ own work

### Table 6 (p. 16) — Table 6. Regression results of heterogeneity analysis

Cells found on the page: 60/60 (table_cells).

| Variables | Gender 5 1 model 1 | Gender 5 0 Model 2 | Model 3 | City 5 1 Model 4 | City 5 0 Model 5 | Model 6 |
|---|---|---|---|---|---|---|
| Treat 3 Post | 0.036* | 0.033 | 0.031 | 0.006 | 0.073** | 0.076** |
| Treat 3 Post (SE) | (0.020) | (0.038) | (0.039) | (0.021) | (0.033) | (0.033) |
| Treat 3 Post 3 Gender |  |  | 0.005 |  |  |  |
| Treat 3 Post 3 Gender (SE) |  |  | (0.044) |  |  |  |
| Treat 3 Post 3 City |  |  |  |  |  | 0.076* |
| Treat 3 Post 3 City (SE) |  |  |  |  |  | (0.039) |
| Post 3 Gender |  |  | 0.046** |  |  |  |
| Post 3 Gender (SE) |  |  | (0.023) |  |  |  |
| Post 3 City |  |  |  |  |  | 0.112*** |
| Post 3 City (SE) |  |  |  |  |  | (0.021) |
| Constant | 2.972*** | 3.449*** | 3.105*** | 0.869 | 4.952*** | 3.042*** |
| Constant (SE) | (0.549) | (0.836) | (0.447) | (0.713) | (0.605) | (0.441) |
| Control Variables a | Yes | Yes | Yes | Yes | Yes | Yes |
| Physician FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes | Yes | Yes | Yes |
| R-squared | 0.836 | 0.825 | 0.833 | 0.845 | 0.820 | 0.833 |
| F | 3.85 | 1.05 | 4.48 | 5.99 | 3.57 | 6.30 |
| Observations | 28,468 | 11,880 | 40,348 | 23,540 | 16,808 | 40,348 |

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1
Source(s): Authors’ own work

### Table A1 (p. 19) — Table A1. Correlation matrix

Cells found on the page: 60/60 (table_cells).

| Variables | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) | (10) | (11) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| (1) ConVol a | 1 |  |  |  |  |  |  |  |  |  |  |
| (2) Post | 0.008 | 1 |  |  |  |  |  |  |  |  |  |
| (3) Treat | 0.335 | 0 | 1 |  |  |  |  |  |  |  |  |
| (4) Reputation | 0.384 | 0.009 | 0.420 | 1 |  |  |  |  |  |  |  |
| (5) KnowBreadth | 0.079 | 0.013 | 0.033 | 0.046 | 1 |  |  |  |  |  |  |
| (6) HosLevel | 0.008 | 0.010 | 0.053 | 0.081 | 0.008 | 1 |  |  |  |  |  |
| (7) CliTitle | 0.011 | 0.024 | 0.083 | 0.239 | 0.090 | 0.012 | 1 |  |  |  |  |
| (8) AcaTitle | 0.001 | 0.006 | 0.083 | 0.210 | 0.105 | 0.036 | 0.462 | 1 |  |  |  |
| (9) CumCon a | 0.600 | 0.073 | 0.373 | 0.432 | 0.236 | 0.028 | 0.213 | 0.213 | 1 |  |  |
| (10) CumRev a | 0.367 | 0.010 | 0.360 | 0.738 | 0.157 | 0.034 | 0.336 | 0.308 | 0.656 | 1 |  |
| (11) CumArt a | 0.200 | 0.011 | 0.467 | 0.386 | 0.104 | 0.096 | 0.189 | 0.195 | 0.470 | 0.510 | 1 |

*Notes:* Note(s): a Natural logarithmic transformation applied
Source(s): Authors’ own work

### Table A2 (p. 20) — Table A2. Summary statistics of treatment and control groups before and after PSM

Cells found on the page: 60/60 (table_cells).

| Variables |  | Mean Treated | Mean Control | % Bias | t-test t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.736 | 0.698 | 8.4 | 2.03 | 0.043 |
| Gender (M) | M | 0.737 | 0.734 | 0.5 | 0.09 | 0.926 |
| Reputation | U | 4.341 | 3.813 | 109 | 28.03 | 0.000 |
| Reputation (M) | M | 4.292 | 4.329 | 7.6 | 1.30 | 0.194 |
| HosLevel | U | 0.933 | 0.959 | 11.7 | 3.06 | 0.002 |
| HosLevel (M) | M | 0.945 | 0.948 | 1.4 | 0.26 | 0.793 |
| CliTitle | U | 3.476 | 3.321 | 21.3 | 5.01 | 0.000 |
| CliTitle (M) | M | 3.470 | 3.506 | 4.9 | 0.96 | 0.335 |
| AcaTitle | U | 1.895 | 1.539 | 20.6 | 5.02 | 0.000 |
| AcaTitle (M) | M | 1.859 | 1.888 | 1.7 | 0.31 | 0.756 |
| CumCon a | U | 8.874 | 7.587 | 106.7 | 24.63 | 0.000 |
| CumCon a (M) | M | 8.775 | 8.683 | 7.6 | 1.68 | 0.093 |
| CumRev a | U | 5.877 | 4.115 | 103.4 | 23.37 | 0.000 |
| CumRev a (M) | M | 5.771 | 5.680 | 5.3 | 1.08 | 0.279 |
| CumArt a | U | 4.122 | 2.026 | 128.8 | 31.76 | 0.000 |
| CumArt a (M) | M | 3.886 | 3.839 | 2.9 | 0.59 | 0.553 |

*Notes:* Note(s): a Natural logarithmic transformation applied
Source(s): Authors’ own work

### Table A3 (p. 20) — Table A3. Variable descriptive statistics

Cells found on the page: 40/40 (table_cells).

| Variables | Mean | S.D. | Min | Max |
|---|---|---|---|---|
| ConVol a | 1.073 | 1.204 | 0 | 6.043 |
| Post | 0.500 | 0.500 | 0 | 1 |
| Treat | 0.369 | 0.483 | 0 | 1 |
| Reputation | 3.589 | 0.390 | 2.4 | 5 |
| HosLevel | 0.934 | 0.249 | 0 | 1 |
| CliTitle | 3.300 | 0.802 | 0 | 4 |
| AcaTitle | 1.345 | 1.699 | 0 | 4 |
| CumCon a | 7.148 | 1.414 | 1.099 | 11.057 |
| CumRev a | 3.536 | 1.841 | 0 | 8.514 |
| CumArt a | 1.749 | 1.533 | 0 | 6.947 |

*Notes:* Note(s): a Natural logarithmic transformation applied
Source(s): Authors’ own work

### Table A4 (p. 21) — Table A4. Summary statistics of treatment and control groups before and after PSM

Cells found on the page: 60/60 (table_cells).

| Variables |  | Mean Treated | Mean Control | % Bias | t-test t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.580 | 0.520 | 12.1 | 4.05 | 0.000 |
| Gender (M) | M | 0.541 | 0.552 | 2.2 | 0.29 | 0.772 |
| Reputation | U | 3.731 | 3.506 | 57.2 | 20.09 | 0.000 |
| Reputation (M) | M | 3.690 | 3.672 | 4.5 | 0.59 | 0.558 |
| HosLevel | U | 0.935 | 0.933 | 0.9 | 0.29 | 0.772 |
| HosLevel (M) | M | 0.954 | 0.937 | 6.8 | 0.99 | 0.323 |
| CliTitle | U | 3.433 | 3.220 | 27.2 | 8.97 | 0.000 |
| CliTitle (M) | M | 3.388 | 3.451 | 8.1 | 1.14 | 0.254 |
| AcaTitle | U | 1.669 | 1.153 | 30.4 | 10.27 | 0.000 |
| AcaTitle (M) | M | 1.579 | 1.567 | 0.7 | 0.09 | 0.930 |
| CumCon a | U | 8.379 | 6.425 | 196.4 | 62.09 | 0.000 |
| CumCon a (M) | M | 7.757 | 7.819 | 6.2 | 1.53 | 0.126 |
| CumRev a | U | 4.660 | 2.877 | 108.4 | 36.63 | 0.000 |
| CumRev a (M) | M | 4.155 | 4.247 | 5.6 | 0.83 | 0.406 |
| CumArt a | U | 2.434 | 1.344 | 74.0 | 25.35 | 0.000 |
| CumArt a (M) | M | 1.969 | 2.128 | 10.8 | 1.43 | 0.154 |

*Notes:* Note(s): a Natural logarithmic transformation applied
Source(s): Authors’ own work

### Table A5 (p. 22) — Table A5. Summary statistics of treatment and control groups before and after PSM (high-risk)

Cells found on the page: 60/60 (table_cells).

| Variables |  | Mean Treated | Mean Control | % Bias | t-test t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.756 | 0.678 | 17.5 | 3.72 | 0.000 |
| Gender (M) | M | 0.723 | 0.671 | 11.5 | 1.01 | 0.311 |
| Reputation | U | 3.797 | 3.542 | 64.5 | 15.10 | 0.000 |
| Reputation (M) | M | 3.760 | 3.712 | 12.2 | 1.02 | 0.310 |
| HosLevel | U | 0.964 | 0.953 | 9.8 | 2.03 | 0.042 |
| HosLevel (M) | M | 0.984 | 0.979 | 2.0 | 0.29 | 0.775 |
| CliTitle | U | 3.536 | 3.309 | 30.2 | 6.39 | 0.000 |
| CliTitle (M) | M | 3.527 | 3.521 | 0.9 | 0.09 | 0.930 |
| AcaTitle | U | 1.988 | 1.375 | 35.3 | 7.69 | 0.000 |
| AcaTitle (M) | M | 1.875 | 1.890 | 0.9 | 0.08 | 0.938 |
| CumCon a | U | 8.275 | 6.392 | 190.1 | 37.73 | 0.000 |
| CumCon a (M) | M | 7.723 | 7.801 | 7.9 | 1.43 | 0.152 |
| CumRev a | U | 4.900 | 3.061 | 114.2 | 24.96 | 0.000 |
| CumRev a (M) | M | 4.382 | 4.511 | 8.0 | 0.80 | 0.426 |
| CumArt a | U | 2.550 | 1.480 | 72.1 | 15.98 | 0.000 |
| CumArt a (M) | M | 2.280 | 2.092 | 12.7 | 1.13 | 0.259 |

*Notes:* Note(s): a Natural logarithmic transformation applied
Source(s): Authors’ own work

### Table A6 (p. 22) — Table A6. Summary statistics of treatment and control groups before and after PSM (low-risk)

Cells found on the page: 60/60 (table_cells).

| Variables |  | Mean Treated | Mean Control | % Bias | t-test t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.469 | 0.371 | 20.0 | 5.08 | 0.000 |
| Gender (M) | M | 0.404 | 0.377 | 5.5 | 0.57 | 0.567 |
| Reputation | U | 3.690 | 3.472 | 55.8 | 14.55 | 0.000 |
| Reputation (M) | M | 3.637 | 3.652 | 3.8 | 0.37 | 0.710 |
| HosLevel | U | 0.918 | 0.924 | 2.4 | 0.60 | 0.550 |
| HosLevel (M) | M | 0.938 | 0.916 | 7.9 | 0.85 | 0.397 |
| CliTitle | U | 3.369 | 3.135 | 29.0 | 7.28 | 0.000 |
| CliTitle (M) | M | 3.371 | 3.346 | 3.1 | 0.34 | 0.735 |
| AcaTitle | U | 1.468 | 0.945 | 32.1 | 8.21 | 0.000 |
| AcaTitle (M) | M | 1.313 | 1.251 | 3.8 | 0.37 | 0.709 |
| CumCon a | U | 8.444 | 6.456 | 200.5 | 48.95 | 0.000 |
| CumCon a (M) | M | 7.761 | 7.830 | 6.9 | 1.34 | 0.181 |
| CumRev a | U | 4.509 | 2.705 | 109.2 | 27.90 | 0.000 |
| CumRev a (M) | M | 3.940 | 4.101 | 9.7 | 1.18 | 0.240 |
| CumArt a | U | 2.361 | 1.216 | 78.9 | 20.39 | 0.000 |
| CumArt a (M) | M | 1.921 | 2.021 | 6.9 | 0.70 | 0.485 |

*Notes:* Note(s): a Natural logarithmic transformation applied
Source(s): Authors’ own work

### Table A7 (p. 24) — Table A7. Regression results of placebo treatment tests

Cells found on the page: 30/30 (table_cells).

| Variables | “Fake” treatment group Model 1 | September Model 2 | October Model 3 | November Model 4 |
|---|---|---|---|---|
| Treat 3 Post | 0.047 | 0.068 | 0.062 | 0.008 |
| Treat 3 Post (SE) | (0.058) | (0.089) | (0.081) | (0.079) |
| Constant | 3.077 | 3.508** | 3.538** | 3.493** |
| Constant (SE) | (2.966) | (1.400) | (1.411) | (1.413) |
| Control Variables a | Yes | Yes | Yes | Yes |
| Physician FE | Yes | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes | Yes |
| R-squared | 0.836 | 0.894 | 0.894 | 0.894 |
| F | 1.51 | 1.44 | 1.45 | 1.32 |
| Observations | 10,648 | 7,775 | 7,775 | 7,775 |

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1
Source(s): Authors’ own work

### Table A8 (p. 24) — Table A8. Regression results of alternative explanation for service capacity

Cells found on the page: 21/21 (table_cells).

| Variables | Model 1 |
|---|---|
| Reputation_dummy 3 D t 5 -5 | 0.018 |
| Reputation_dummy 3 D t 5 -5 (SE) | (0.029) |
| Reputation_dummy 3 D t 5 -4 | 0.013 |
| Reputation_dummy 3 D t 5 -4 (SE) | (0.026) |
| Reputation_dummy 3 D t 5 -3 | 0.035 |
| Reputation_dummy 3 D t 5 -3 (SE) | (0.025) |
| Reputation_dummy 3 D t 5 -2 | 0.018 |
| Reputation_dummy 3 D t 5 -2 (SE) | (0.022) |
| Constant | 3.926*** |
| Constant (SE) | (0.847) |
| Control Variables a | Yes |
| Physician FE | Yes |
| Time FE | Yes |
| R-squared | 0.874 |
| F | 2.57 |
| Observations | 18,340 |

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1
Source(s): Authors’ own work

### Figure 1 (p. 6) — Figure 1. Research framework

A diagram illustrating the theoretical research framework without estimating any specific effects or sample numbers.

### Figure 2 (p. 7) — Figure 2. Research context

Screenshots illustrating the physician profile and AI assistant interface in the research context, no numbers describing an arm or effect.

### Figure 3 (p. 8) — Figure 3. AI assistant service case

A flowchart detailing the service case process of the AI assistant without any specific numbers reporting an effect or sample size.

### Figure 4 (p. 12) — Figure 4. Results of parallel trends test

Charts displaying the results of the parallel trends test. No printed numbers in text layer to extract.

### Figure A1 (p. 21) — Figure A1. Results of parallel trends test

Charts displaying the results of the parallel trends test. No printed numbers in text layer to extract.

### Figure A2 (p. 23) — Figure A2. Results of parallel trends test

Charts displaying the results of the parallel trends test. No printed numbers in text layer to extract.

### Numbers stated in the text

- p. 3 ✓ “To address these questions, we leveraged the introduction of physician-specific AI assistants on a leading OHP and we collected 11 months of longitudinal data on 2,926 physicians in the control group (without AI assistants) and 742 physicians in the treatment group (with AI assistants).” — Sample size of treatment and control groups.
- p. 8 ✓ “We collected data from 3,668 physicians specializing in cardiology , cerebrovascular diseases, and malignant tumors.” — Total sample size of physicians.
- p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” — Number of treated and control physicians.
- p. 8 ✓ “We constructed a panel dataset with 40,348 samples to depict the status of physicians in each month.” — Total number of samples in the panel dataset.
- p. 9 ✓ “The average log-transformed monthly online consultation orders per physician was 3.864.” — Mean of the dependent variable.
- p. 9 ✓ “The treatment indicator shows that about 20.2% of physicians belonged to the treatment group.” — Proportion of physicians in the treatment group.
- p. 9 ✓ “Physicians’ average recommendation score was 3.919, and the average knowledge breadth was 1.669.” — Means of the moderating variables.
- p. 10 ✓ “After matching, 587 treatment physicians and 968 control physicians remained.” — Sample size after propensity score matching.
- p. 10 ✓ “Specifically, physicians with AI assistants experience a 3.6% increase in consultation volume compared to those without one after the feature was introduced.” — Effect of AI assistants on consultation volume.
- p. 11 ✓ “Specifically, we collected data from 4,810 physicians across three high-risk specialties (cardiology, cerebrovascular diseases, and leukemia) and three low-risk specialties (gynecological diseases, anemia, and tuberculosis), comprising 2,156 and 2,654 physicians, respectively.” — Sample size of expanded sample and its subgroups.
- p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” — Number of treated physicians in high-risk and low-risk subgroups.
- p. 12 ✓ “We used physicians who had AI assistants after June 2025 as the new control group (1,524 physicians) and matched them to the original treatment group using PSM to re-estimate the treatment effect.” — Size of the look-ahead PSM control group.
- p. 20 ✓ “We performed PSM on all physicians, obtaining a matched sample of 622 physicians (303 in the treatment group and 319 in the control group).” — Matched sample size of the expanded sample.
- p. 21 ✓ “Next, we estimated the effects on 2,156 physicians specializing in high-risk diseases and 2,654 physicians specializing in low-risk diseases, respectively.” — Subgroup sizes for the expanded sample.
- p. 21 ✓ “After PSM, the high-risk group retained 301 physicians (155 in the treatment group and 146 in the control group), and the low-risk group retained 362 physicians (171 in the treatment group and 191 in the control group).” — Matched sample sizes for high-risk and low-risk subgroups.

## c. The estimates mapped to the estimands

### E1 — In Task 1, Treatment group versus Control group on monthly consultation volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 2, col Full samples Model 1, row Treat 3 Post | Difference-in-differences on the full sample |  | 3.864 |  |  |  |  | 40348 | 0.036** | 0.036 | difference_in_differences | log points | 0.018 |  |  | ** |  | robust | p. 11 ✓ “0.036**” | p. 10 ✓ “Specifically, physicians with AI assistants experience a 3.6% increase in consultation volume compared to those without one after the feature was introduced.” |
| est_E1_2 | robustness | Table 4, col ConVol a Hospital-time FE Model 5, row Treat 3 Post | Difference-in-differences with hospital-time FE |  | 3.864 |  |  |  |  | 36157 | 0.035* | 0.035 | difference_in_differences | log points | 0.02 |  |  | * |  | robust | p. 14 ✓ “0.035*” |  |
| est_E1_3 | robustness | Table 4, col ConVol Negative binomial regression Model 6, row Treat 3 Post | Negative binomial regression |  | 3.864 |  |  |  |  | 40348 | 0.026* | 0.026 | difference_in_differences | log points | 0.016 |  |  | * |  | robust | p. 14 ✓ “0.026*” |  |

*Why est_E1_1 is the main estimate:* The first column of the main-text table and quoted in the text as the primary result.

### E2 — In Task 1, Treatment group versus Control group on monthly consultation volume, for Matched samples.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 2, col Matched samples Model 2, row Treat 3 Post | Difference-in-differences on PSM matched sample |  | 3.864 |  |  |  |  | 17105 | 0.138** | 0.138 | difference_in_differences | log points | 0.056 |  |  | ** |  | robust | p. 11 ✓ “0.138**” |  |

*Why est_E2_1 is the main estimate:* Check with matched samples.

### E3 — In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 3, col Full samples Model 1, row Treat 3 Post | Difference-in-differences on expanded sample |  | 1.073 |  |  |  |  | 76960 | 0.054*** | 0.054 | difference_in_differences | log points | 0.013 |  |  | *** |  | robust | p. 12 ✓ “0.054***” |  |

*Why est_E3_1 is the main estimate:* First column of the expanded sample table.

### E4 — In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for Matched samples.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 3, col Matched samples Model 2, row Treat 3 Post | Difference-in-differences on matched expanded sample |  | 1.073 |  |  |  |  | 9952 | 0.071** | 0.071 | difference_in_differences | log points | 0.035 |  |  | ** |  | robust | p. 12 ✓ “0.071**” |  |

*Why est_E4_1 is the main estimate:* PSM robustness check for the expanded sample.

### E5 — In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for High-risk full samples.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 3, col High-risk full samples Model 3, row Treat 3 Post | Difference-in-differences on high-risk full samples |  | 1.073 |  |  |  |  | 34496 | 0.046** | 0.046 | difference_in_differences | log points | 0.019 |  |  | ** |  | robust | p. 12 ✓ “0.046**” |  |

*Why est_E5_1 is the main estimate:* Primary estimate for the high-risk subgroup.

### E6 — In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for High-risk matched samples.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | Table 3, col High-risk matched samples Model 4, row Treat 3 Post | Difference-in-differences on high-risk matched samples |  | 1.073 |  |  |  |  | 4816 | 0.100* | 0.1 | difference_in_differences | log points | 0.051 |  |  | * |  | robust | p. 12 ✓ “0.100*” |  |

*Why est_E6_1 is the main estimate:* Matched robustness check for high-risk subgroup.

### E7 — In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for Low-risk full samples.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_1 | main | Table 3, col Low-risk full samples Model 5, row Treat 3 Post | Difference-in-differences on low-risk full samples |  | 1.073 |  |  |  |  | 42464 | 0.061*** | 0.061 | difference_in_differences | log points | 0.017 |  |  | *** |  | robust | p. 12 ✓ “0.061***” |  |

*Why est_E7_1 is the main estimate:* Primary estimate for the low-risk subgroup.

### E8 — In Task 2, Treatment group (expanded sample) versus Control group (expanded sample) on monthly consultation volume, for Low-risk matched samples.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_1 | main | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post | Difference-in-differences on low-risk matched samples |  | 1.073 |  |  |  |  | 5792 | 0.083* | 0.083 | difference_in_differences | log points | 0.044 |  |  | * |  | robust | p. 12 ✓ “0.083*” |  |

*Why est_E8_1 is the main estimate:* Matched robustness check for low-risk subgroup.

### E9 — In Task 1, Treatment group versus LA-PSM Control group on monthly consultation volume, for LA-PSM matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_1 | main | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post | Look-ahead PSM matching strategy |  | 3.864 |  |  |  |  | 8294 | 0.098** | 0.098 | difference_in_differences | log points | 0.044 |  |  | ** |  | robust | p. 14 ✓ “0.098**” |  |

*Why est_E9_1 is the main estimate:* Look-ahead PSM check with future treated users as control.

### E10 — In Task 1, Treatment group versus Control group on monthly review volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post | Difference-in-differences on alternative dependent variable |  |  |  |  |  |  | 8668 | 0.121* | 0.121 | difference_in_differences | log points | 0.062 |  |  | * |  | robust | p. 14 ✓ “0.121*” |  |

*Why est_E10_1 is the main estimate:* Alternative dependent variable check.

### E11 — In Task 1, Treatment group versus Control group on monthly consultation volume, for One-to-one matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post | One-to-one matching |  | 3.864 |  |  |  |  | 14366 | 0.054* | 0.054 | difference_in_differences | log points | 0.029 |  |  | * |  | robust | p. 14 ✓ “0.054*” |  |

*Why est_E11_1 is the main estimate:* Alternative matching strategy check.

### E12 — In Task 1, Treatment group versus Control group on monthly consultation volume, for CEM matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 4, col ConVol a CEM Model 4, row Treat 3 Post | Coarsened Exact Matching (CEM) |  | 3.864 |  |  |  |  | 40348 | 0.183*** | 0.183 | difference_in_differences | log points | 0.015 |  |  | *** |  | robust | p. 14 ✓ “0.183***” |  |

*Why est_E12_1 is the main estimate:* Alternative matching strategy check.

### E13 — In Task 1, Treatment group versus Control group on monthly consultation volume, for higher reputation vs lower reputation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_1 | main | Table 5, col Model 1, row Treat 3 Post 3 Reputation | Difference-in-differences with reputation moderation |  | 3.864 |  |  |  |  | 40348 | 0.072* | 0.072 | interaction | log points | 0.039 |  |  | * |  | robust | p. 15 ✓ “0.072*” |  |

*Why est_E13_1 is the main estimate:* The primary interaction estimate testing H2.

### E14 — In Task 1, Treatment group versus Control group on monthly consultation volume, for broader knowledge breadth vs narrower knowledge breadth.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_1 | main | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth | Difference-in-differences with knowledge breadth moderation |  | 3.864 |  |  |  |  | 40348 | 0.053** | 0.053 | interaction | log points | 0.026 |  |  | ** |  | robust | p. 15 ✓ “0.053**” |  |

*Why est_E14_1 is the main estimate:* The primary interaction estimate testing H3.

### E15 — In Task 1, Treatment group versus Control group on monthly consultation volume, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_1 | main | Table 6, col Gender 5 1 model 1, row Treat 3 Post | Subsample difference-in-differences on Male physicians |  | 3.864 |  |  |  |  | 28468 | 0.036* | 0.036 | difference_in_differences | log points | 0.02 |  |  | * |  | robust | p. 16 ✓ “0.036*” |  |

*Why est_E15_1 is the main estimate:* Subsample effect for Male.

### E16 — In Task 1, Treatment group versus Control group on monthly consultation volume, for Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | Table 6, col Gender 5 0 Model 2, row Treat 3 Post | Subsample difference-in-differences on Female physicians |  | 3.864 |  |  |  |  | 11880 | 0.033 | 0.033 | difference_in_differences | log points | 0.038 |  |  |  |  | robust | p. 16 ✓ “0.033” |  |
| est_E16_2 | supporting | Table 6, col Model 3, row Treat 3 Post | Main effect term in Gender interaction model |  | 3.864 |  |  |  |  | 40348 | 0.031 | 0.031 | difference_in_differences | log points | 0.039 |  |  |  |  | robust | p. 16 ✓ “0.031” |  |

*Why est_E16_1 is the main estimate:* Subsample effect for Female.

### E17 — In Task 1, Treatment group versus Control group on monthly consultation volume, for Male vs Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 6, col Model 3, row Treat 3 Post 3 Gender | Difference-in-differences with gender moderation |  | 3.864 |  |  |  |  | 40348 | 0.005 | 0.005 | interaction | log points | 0.044 |  |  |  |  | robust | p. 16 ✓ “0.005” |  |

*Why est_E17_1 is the main estimate:* The primary interaction estimate testing for gender differences.

### E18 — In Task 1, Treatment group versus Control group on monthly consultation volume, for First-tier city.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 6, col City 5 1 Model 4, row Treat 3 Post | Subsample difference-in-differences on First-tier city |  | 3.864 |  |  |  |  | 23540 | 0.006 | 0.006 | difference_in_differences | log points | 0.021 |  |  |  |  | robust | p. 16 ✓ “0.006” |  |

*Why est_E18_1 is the main estimate:* Subsample effect for first-tier city.

### E19 — In Task 1, Treatment group versus Control group on monthly consultation volume, for Non-first-tier city.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | Table 6, col City 5 0 Model 5, row Treat 3 Post | Subsample difference-in-differences on Non-first-tier city |  | 3.864 |  |  |  |  | 16808 | 0.073** | 0.073 | difference_in_differences | log points | 0.033 |  |  | ** |  | robust | p. 16 ✓ “0.073**” |  |
| est_E19_2 | supporting | Table 6, col Model 6, row Treat 3 Post | Main effect term in City interaction model |  | 3.864 |  |  |  |  | 40348 | 0.076** | 0.076 | difference_in_differences | log points | 0.033 |  |  | ** |  | robust | p. 16 ✓ “0.076**” |  |

*Why est_E19_1 is the main estimate:* Subsample effect for non-first-tier city.

### E20 — In Task 1, Treatment group versus Control group on monthly consultation volume, for First-tier city vs Non-first-tier city.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | Table 6, col Model 6, row Treat 3 Post 3 City | Difference-in-differences with city moderation |  | 3.864 |  |  |  |  | 40348 | 0.076* | 0.076 | interaction | log points | 0.039 |  |  | * |  | robust | p. 16 ✓ “0.076*” |  |

*Why est_E20_1 is the main estimate:* The primary interaction estimate testing for geographical differences.

### E21 — In Task 1, Fake treatment group versus Fake control group on monthly consultation volume.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | Table A7, col “Fake” treatment group Model 1, row Treat 3 Post | Placebo test with fake treatment group assignment |  | 3.864 |  |  |  |  | 10648 | 0.047 | 0.047 | difference_in_differences | log points | 0.058 |  |  |  |  | robust | p. 24 ✓ “0.047” |  |

*Why est_E21_1 is the main estimate:* Placebo test using a fake treatment group.

### E22 — In Task 1, Treatment group versus Control group on monthly consultation volume, at September.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table A7, col September Model 2, row Treat 3 Post | Placebo test with fake treatment period in September |  | 3.864 |  |  |  |  | 7775 | 0.068 | 0.068 | difference_in_differences | log points | 0.089 |  |  |  |  | robust | p. 24 ✓ “0.068” |  |

*Why est_E22_1 is the main estimate:* Placebo test using a fake treatment period.

### E23 — In Task 1, Treatment group versus Control group on monthly consultation volume, at October.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | Table A7, col October Model 3, row Treat 3 Post | Placebo test with fake treatment period in October |  | 3.864 |  |  |  |  | 7775 | 0.062 | 0.062 | difference_in_differences | log points | 0.081 |  |  |  |  | robust | p. 24 ✓ “0.062” |  |

*Why est_E23_1 is the main estimate:* Placebo test using a fake treatment period.

### E24 — In Task 1, Treatment group versus Control group on monthly consultation volume, at November.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | Table A7, col November Model 4, row Treat 3 Post | Placebo test with fake treatment period in November |  | 3.864 |  |  |  |  | 7775 | 0.008 | 0.008 | difference_in_differences | log points | 0.079 |  |  |  |  | robust | p. 24 ✓ “0.008” |  |

*Why est_E24_1 is the main estimate:* Placebo test using a fake treatment period.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Model 1, row Treat 3 Post: The treatment effect for the extrapolated case where Reputation equals zero.
- Table 5, Model 2, row Treat 3 Post: The treatment effect for the case where KnowBreadth equals zero.
- Table A8, Model 1, rows Reputation_dummy 3 D t: Differences in pre-treatment trends in consultation volume for physicians with high versus low reputation.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 10 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["online_platform_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 6 |
| sample_size | 4810 (p. 11 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "providing medical consultation services on an online healthcare platform" |
| task_label | "analytical_problem_solving" (p. 2 ✓) |
| soc_major_group | "29" (p. 8 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 2926 (p. 8 ✓) |
| arm_description | "without AI assistants" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 742 (p. 8 ✓) |
| arm_description | "AI assistants trained on each physician’s historical data" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "LLM-based architecture" (p. 6 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "LA-PSM Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "physicians who had AI assistants after June 2025" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 1524 (p. 13 ✓) |
| arm_description | "physicians who had AI assistants after June 2025 as the new control group" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Fake treatment group" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "half of the control physicians" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "assigned to a fake treatment group" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Fake control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "half of the control physicians" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "not assigned to fake treatment" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "providing medical consultation services for an expanded set of diseases" |
| task_label | "analytical_problem_solving" (p. 2 ✓) |
| soc_major_group | "29" (p. 11 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group (expanded sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "physicians across three high-risk specialties and three low-risk specialties" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 3034 (p. 11 ✓) |
| arm_description | "without AI assistants" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treatment group (expanded sample)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "physicians across three high-risk specialties and three low-risk specialties" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 1776 (p. 11 ✓) |
| arm_description | "received the AI assistant feature" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "LLM-based architecture" (p. 6 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

## The assembled record and its checks

2 task(s), 7 arm(s), 52 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 176/176.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | monthly consultation volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | full sample |  | main | ✓ |  |  |  | 0.036** | 0.018 | ** | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | full sample |  | robustness |  |  |  |  | 0.035* | 0.02 | * | Table 4, col ConVol a Hospital-time FE Model 5, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | full sample |  | robustness |  |  |  |  | 0.026* | 0.016 | * | Table 4, col ConVol Negative binomial regression Model 6, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | Matched samples |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | Matched samples |  | main | ✓ |  |  |  | 0.138** | 0.056 | ** | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | C3 |  | monthly consultation volume | LA-PSM matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post |
| T1 | T1 | C3 | monthly consultation volume | LA-PSM matched sample |  | main | ✓ |  |  |  | 0.098** | 0.044 | ** | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post |
| T1 | C |  | monthly review volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post |
| T1 | T1 | C | monthly review volume | full sample |  | main | ✓ |  |  |  | 0.121* | 0.062 | * | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | One-to-one matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | One-to-one matched sample |  | main | ✓ |  |  |  | 0.054* | 0.029 | * | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | CEM matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a CEM Model 4, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | CEM matched sample |  | main | ✓ |  |  |  | 0.183*** | 0.015 | *** | Table 4, col ConVol a CEM Model 4, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | higher reputation vs lower reputation |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | T1 | C | monthly consultation volume | higher reputation vs lower reputation |  | main | ✓ |  |  |  | 0.072* | 0.039 | * | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | C |  | monthly consultation volume | broader knowledge breadth vs narrower knowledge breadth |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | T1 | C | monthly consultation volume | broader knowledge breadth vs narrower knowledge breadth |  | main | ✓ |  |  |  | 0.053** | 0.026 | ** | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | C |  | monthly consultation volume | Male |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender 5 1 model 1, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | Male |  | main | ✓ |  |  |  | 0.036* | 0.02 | * | Table 6, col Gender 5 1 model 1, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | Female |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender 5 0 Model 2, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | Female |  | main | ✓ |  |  |  | 0.033 | 0.038 |  | Table 6, col Gender 5 0 Model 2, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | Female |  | supporting |  |  |  |  | 0.031 | 0.039 |  | Table 6, col Model 3, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | Male vs Female |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | T1 | C | monthly consultation volume | Male vs Female |  | main | ✓ |  |  |  | 0.005 | 0.044 |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | C |  | monthly consultation volume | First-tier city |  | reference | ✓ |  |  |  |  |  |  | Table 6, col City 5 1 Model 4, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | First-tier city |  | main | ✓ |  |  |  | 0.006 | 0.021 |  | Table 6, col City 5 1 Model 4, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | Non-first-tier city |  | reference | ✓ |  |  |  |  |  |  | Table 6, col City 5 0 Model 5, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | Non-first-tier city |  | main | ✓ |  |  |  | 0.073** | 0.033 | ** | Table 6, col City 5 0 Model 5, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | Non-first-tier city |  | supporting |  |  |  |  | 0.076** | 0.033 | ** | Table 6, col Model 6, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | First-tier city vs Non-first-tier city |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 6, row Treat 3 Post 3 City |
| T1 | T1 | C | monthly consultation volume | First-tier city vs Non-first-tier city |  | main | ✓ |  |  |  | 0.076* | 0.039 | * | Table 6, col Model 6, row Treat 3 Post 3 City |
| T1 | C4 |  | monthly consultation volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A7, col “Fake” treatment group Model 1, row Treat 3 Post |
| T1 | T3 | C4 | monthly consultation volume | full sample |  | main | ✓ |  |  |  | 0.047 | 0.058 |  | Table A7, col “Fake” treatment group Model 1, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | full sample | September | reference | ✓ |  |  |  |  |  |  | Table A7, col September Model 2, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | full sample | September | main | ✓ |  |  |  | 0.068 | 0.089 |  | Table A7, col September Model 2, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | full sample | October | reference | ✓ |  |  |  |  |  |  | Table A7, col October Model 3, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | full sample | October | main | ✓ |  |  |  | 0.062 | 0.081 |  | Table A7, col October Model 3, row Treat 3 Post |
| T1 | C |  | monthly consultation volume | full sample | November | reference | ✓ |  |  |  |  |  |  | Table A7, col November Model 4, row Treat 3 Post |
| T1 | T1 | C | monthly consultation volume | full sample | November | main | ✓ |  |  |  | 0.008 | 0.079 |  | Table A7, col November Model 4, row Treat 3 Post |
| T2 | C2 |  | monthly consultation volume | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | T2 | C2 | monthly consultation volume | full sample |  | main | ✓ |  |  |  | 0.054*** | 0.013 | *** | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | C2 |  | monthly consultation volume | Matched samples |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | T2 | C2 | monthly consultation volume | Matched samples |  | main | ✓ |  |  |  | 0.071** | 0.035 | ** | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | C2 |  | monthly consultation volume | High-risk full samples |  | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | T2 | C2 | monthly consultation volume | High-risk full samples |  | main | ✓ |  |  |  | 0.046** | 0.019 | ** | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | C2 |  | monthly consultation volume | High-risk matched samples |  | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | T2 | C2 | monthly consultation volume | High-risk matched samples |  | main | ✓ |  |  |  | 0.100* | 0.051 | * | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | C2 |  | monthly consultation volume | Low-risk full samples |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | T2 | C2 | monthly consultation volume | Low-risk full samples |  | main | ✓ |  |  |  | 0.061*** | 0.017 | *** | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | C2 |  | monthly consultation volume | Low-risk matched samples |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |
| T2 | T2 | C2 | monthly consultation volume | Low-risk matched samples |  | main | ✓ |  |  |  | 0.083* | 0.044 | * | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |

### Checks: 2 failing, 143 warnings

- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 3034 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 1776 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 36157 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 17105 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.056 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 8294 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 8668 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 14366 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.029 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 28468 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 11880 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 23540 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 16808 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 10648 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 7775 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 7775 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 7775 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 76960 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 9952 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 34496 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 4816 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.051 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 42464 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 5792 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `estimates[est_E1_1]` number_not_in_source_row: mean_ref = 3.864 is not in the cited row “Treat 3 Post” nor its SE row
- **warn** `estimates[est_E1_2]` number_not_in_source_row: mean_ref = 3.864 is not in the cited row “Treat 3 Post” nor its SE row
- **warn** `estimates[est_E1_3]` number_not_in_source_row: mean_ref = 3.864 is not in the cited row “Treat 3 Post” nor its SE row
- **warn** `estimates[est_E2_1]` number_not_in_source_row: mean_ref = 3.864 is not in the cited row “Treat 3 Post” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 7 of 7; outcomes 2 of 2
- estimands: 24 in both runs, 0 only here, 0 only in r2
- estimates: 28 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 8/8, arms 54/56
- design cells over 0 runs and the primary: 72 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'natural_experiment' by 2 of 3 readings; also quasi_experiment (1)
- `study.sample_size`: 3668 by 2 of 3 readings; also 4810 (1)
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
