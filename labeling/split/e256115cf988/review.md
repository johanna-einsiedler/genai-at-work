# Split extraction, a trial — Promotion or substitution? The effect of AI assistants on physician performance in online healthcare platforms (e256115cf988)

Four passes run 2026-11-17 04:59 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 142,843 input and 79,945 output tokens, about $1.25. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Primary sample analysis | Evaluating the impact of AI assistants on physician consultation volume in cardiology, cerebrovascular diseases, and malignant tumors over an 11-month period. | 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors | p. 8 ✓ “We collected data from 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors.” |
| T2 | Expanded sample analysis | Evaluating the impact of AI assistants on consultation volume among a broader range of specialties, including high-risk and low-risk diseases, over a 16-week period. | 4,810 physicians across three high-risk and three low-risk specialties | p. 11 ✓ “we re-estimated the models using an expanded sample covering a broader range of specialties. Specifically, we collected data from 4,810 physicians” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (Primary sample) | Did not receive an AI assistant | Physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors without AI assistants | 2926 | p. 8 ✓ “while 2,926 physicians were not.” | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” |
| T1 | T1 |  |  | Treatment group (Primary sample) | Equipped with AI assistants trained on the individual physician's historical medical data and embedded in their profile | Physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors with AI assistants | 742 | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants” | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” |
| C2 | T2 | yes | no_ai_concurrent | Control group (Expanded sample) | Did not receive an AI assistant | Physicians across three high-risk and three low-risk specialties without AI assistants | 3034 | p. 11 ✓ “4,810 physicians ... Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature” | p. 11 ✓ “Specifically, we collected data from 4,810 physicians across three high-risk specialties ... and three low-risk specialties ... Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature” |
| T2 | T2 |  |  | Treatment group (Expanded sample) | Received the AI assistant feature | Physicians across three high-risk and three low-risk specialties with AI assistants | 1776 | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature” | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Monthly consultation volume | Log-transformed count | up | performance | output_count | productivity_time | worker | Log-transformed number of online consultation orders the physician received per month. | p. 8 ✓ “The dependent variable ConVol i,t represents the monthly consultation volume of a physician” |
| O2 | Monthly review volume | Log-transformed count | up | performance | output_count | productivity_time | worker | Log-transformed number of patient reviews the physician received per month. | p. 13 ✓ “Fourth, we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample | Post-introduction | ai_vs_no_ai |  | Table 2, Table 4 | In Task1, T1 versus C1 on Monthly consultation volume, for Full sample, at Post-introduction | p. 10 ✓ “Table 2 presents estimation results examining the effect of the introduction of AI assistants on physician consultation volume.” |
| E2 | T1 | T1 vs C | O1 | Matched samples | Post-introduction | ai_vs_no_ai |  | Table 2 | In Task1, T1 versus C1 on Monthly consultation volume, for Matched samples, at Post-introduction | p. 10 ✓ “Model 2 presents the results of the PSM-DID model, which is consistent with the previous results.” |
| E3 | T1 | T1 vs C | O1 | LA-PSM | Post-introduction | ai_vs_no_ai |  | Table 4 | In Task1, T1 versus C1 on Monthly consultation volume, for LA-PSM, at Post-introduction | p. 12 ✓ “First, to address potential self-selection arising from both the platform’s assignment criteria and physicians’ consent, we conducted a look-ahead PSM (LA-PSM) analysis.” |
| E4 | T1 | T1 vs C | O1 | One-to-one matching | Post-introduction | ai_vs_no_ai |  | Table 4 | In Task1, T1 versus C1 on Monthly consultation volume, for One-to-one matching, at Post-introduction | p. 13 ✓ “Second, to verify that the results are not driven by a specific matching strategy, we re-estimated the model using one-to-one nearest neighbor PSM matching.” |
| E5 | T1 | T1 vs C | O1 | CEM | Post-introduction | ai_vs_no_ai |  | Table 4 | In Task1, T1 versus C1 on Monthly consultation volume, for CEM, at Post-introduction | p. 13 ✓ “Third, we used the coarsened exact matching (CEM) method to match physician samples and re-estimated the treatment effect.” |
| E6 | T1 | T1 vs C | O1 | Hospital-time FE | Post-introduction | ai_vs_no_ai |  | Table 4 | In Task1, T1 versus C1 on Monthly consultation volume, for Hospital-time FE, at Post-introduction | p. 13 ✓ “We added hospital and time interactive fixed effects (Hospital-Time FE) to the model to absorb changes at the hospital level.” |
| E7 | T1 | T1 vs C | O1 | Difference by Reputation | Post-introduction | interaction |  | Table 5 | In Task1, T1 versus C1 on Monthly consultation volume, for Difference by Reputation, at Post-introduction | p. 13 ✓ “Model 1 in Table 5 examines the moderating effect of physician reputation.” |
| E8 | T1 | T1 vs C | O1 | Difference by KnowBreadth | Post-introduction | interaction |  | Table 5 | In Task1, T1 versus C1 on Monthly consultation volume, for Difference by KnowBreadth, at Post-introduction | p. 13 ✓ “Model 2 in Table 5 adds the moderating effect of physician knowledge breadth.” |
| E9 | T1 | T1 vs C | O1 | Male | Post-introduction | ai_vs_no_ai |  | Table 6 | In Task1, T1 versus C1 on Monthly consultation volume, for Male, at Post-introduction | p. 13 ✓ “We defined a dummy variable, Gender, which equals 1 if the physician is male and 0 otherwise.” |
| E10 | T1 | T1 vs C | O1 | Female | Post-introduction | ai_vs_no_ai |  | Table 6 | In Task1, T1 versus C1 on Monthly consultation volume, for Female, at Post-introduction | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians” |
| E11 | T1 | T1 vs C | O1 | Difference by Gender | Post-introduction | interaction |  | Table 6 | In Task1, T1 versus C1 on Monthly consultation volume, for Difference by Gender, at Post-introduction | p. 13 ✓ “the interaction term between the introduction of AI assistants and gender is statistically insignificant” |
| E12 | T1 | T1 vs C | O1 | First-tier city | Post-introduction | ai_vs_no_ai |  | Table 6 | In Task1, T1 versus C1 on Monthly consultation volume, for First-tier city, at Post-introduction | p. 13 ✓ “We therefore defined a dummy variable, City, which equals 1 if the physician practices in a first-tier city and 0 otherwise.” |
| E13 | T1 | T1 vs C | O1 | Non-first-tier city | Post-introduction | ai_vs_no_ai |  | Table 6 | In Task1, T1 versus C1 on Monthly consultation volume, for Non-first-tier city, at Post-introduction | p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities” |
| E14 | T1 | T1 vs C | O1 | Difference by City | Post-introduction | interaction |  | Table 6 | In Task1, T1 versus C1 on Monthly consultation volume, for Difference by City, at Post-introduction | p. 13 ✓ “The statistically significant interaction term ... further confirms that the positive effect of AI assistants on consultation volume is concentrated among physicians practicing in non-first-tier cities.” |
| E15 | T1 | T1 vs C | O2 | Full sample | Post-introduction | ai_vs_no_ai |  | Table 4 | In Task1, T1 versus C1 on Monthly review volume, for Full sample, at Post-introduction | p. 13 ✓ “Fourth, we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |
| E16 | T2 | T2 vs C2 | O1 | Full sample | Post-introduction | ai_vs_no_ai |  | Table 3 | In Task2, T2 versus C2 on Monthly consultation volume, for Full sample, at Post-introduction | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E17 | T2 | T2 vs C2 | O1 | Matched samples | Post-introduction | ai_vs_no_ai |  | Table 3 | In Task2, T2 versus C2 on Monthly consultation volume, for Matched samples, at Post-introduction | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E18 | T2 | T2 vs C2 | O1 | High-risk full samples | Post-introduction | ai_vs_no_ai |  | Table 3 | In Task2, T2 versus C2 on Monthly consultation volume, for High-risk full samples, at Post-introduction | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E19 | T2 | T2 vs C2 | O1 | High-risk matched samples | Post-introduction | ai_vs_no_ai |  | Table 3 | In Task2, T2 versus C2 on Monthly consultation volume, for High-risk matched samples, at Post-introduction | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E20 | T2 | T2 vs C2 | O1 | Low-risk full samples | Post-introduction | ai_vs_no_ai |  | Table 3 | In Task2, T2 versus C2 on Monthly consultation volume, for Low-risk full samples, at Post-introduction | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E21 | T2 | T2 vs C2 | O1 | Low-risk matched samples | Post-introduction | ai_vs_no_ai |  | Table 3 | In Task2, T2 versus C2 on Monthly consultation volume, for Low-risk matched samples, at Post-introduction | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E22 | T1 | T1 vs C | O1 | Full sample | Pre- and post-treatment periods | ai_vs_no_ai |  | Figure 4 | In Task1, T1 versus C1 on Monthly consultation volume, for Full sample, at Pre- and post-treatment periods | p. 11 ✓ “The results of the parallel trend test are shown in Figure 4(a) and 4(b).” |
| E23 | T1 | T1 vs C | O1 | Matched samples | Pre- and post-treatment periods | ai_vs_no_ai |  | Figure 4 | In Task1, T1 versus C1 on Monthly consultation volume, for Matched samples, at Pre- and post-treatment periods | p. 11 ✓ “There is no significant difference in the trends between the treatment and control groups during the pretreatment period, either before or after matching.” |
| E24 | T2 | T2 vs C2 | O1 | Matched samples | Pre- and post-treatment periods | ai_vs_no_ai |  | Figure A1 | In Task2, T2 versus C2 on Monthly consultation volume, for Matched samples, at Pre- and post-treatment periods | p. 20 ✓ “The results of the parallel trend test, shown in Figure A1, indicate that there was no significant difference in the number of online consultations” |
| E25 | T2 | T2 vs C2 | O1 | High-risk matched samples | Pre- and post-treatment periods | ai_vs_no_ai |  | Figure A2 | In Task2, T2 versus C2 on Monthly consultation volume, for High-risk matched samples, at Pre- and post-treatment periods | p. 21 ✓ “As shown in Figure A2, the samples from both subgroups passed the parallel trend test.” |
| E26 | T2 | T2 vs C2 | O1 | Low-risk matched samples | Pre- and post-treatment periods | ai_vs_no_ai |  | Figure A2 | In Task2, T2 versus C2 on Monthly consultation volume, for Low-risk matched samples, at Pre- and post-treatment periods | p. 21 ✓ “As shown in Figure A2, the samples from both subgroups passed the parallel trend test.” |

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
- p. 13 ✓ “AI assistants after June 2025 as the new control group (1,524 physicians) and matched them to the original treatment group using PSM to re-estimate the treatment effect” — Size of the look-ahead PSM control group.
- p. 20 ✓ “We performed PSM on all physicians, obtaining a matched sample of 622 physicians (303 in the treatment group and 319 in the control group).” — Matched sample size of the expanded sample.
- p. 21 ✓ “Next, we estimated the effects on 2,156 physicians specializing in high-risk diseases and 2,654 physicians specializing in low-risk diseases, respectively.” — Subgroup sizes for the expanded sample.
- p. 21 ✓ “After PSM, the high-risk group retained 301 physicians (155 in the treatment group and 146 in the control group), and the low-risk group retained 362 physicians (171 in the treatment group and 191 in the control group).” — Matched sample sizes for high-risk and low-risk subgroups.

## c. The estimates mapped to the estimands

### E1 — In Task1, T1 versus C1 on Monthly consultation volume, for Full sample, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_T2_M1 | main | Table 2, col Full samples Model 1, row Treat 3 Post | Baseline DID with physician and time FEs and controls |  |  |  |  |  |  | 40348 | 0.036** | 0.036 | difference_in_differences |  | 0.018 |  |  | **p < 0.05 |  |  | p. 11 ✓ “\| Treat 3 Post \| 0.036** \| 0.138** \|” | p. 10 ✓ “Specifically, physicians with AI assistants experience a 3.6% increase in consultation volume compared to those without one after the feature was introduced.” |
| est_E1_T4_M6 | robustness | Table 4, col ConVol Negative binomial regression Model 6, row Treat 3 Post | Negative binomial regression |  |  |  |  |  |  | 40348 | 0.026* | 0.026 | difference_in_differences |  | 0.016 |  |  | *p < 0.1 |  |  | p. 14 ✓ “\| Treat 3 Post \| 0.098** \| 0.121* \| 0.054* \| 0.183*** \| 0.035* \| 0.026* \|” |  |

*Why est_E1_T2_M1 is the main estimate:* It is the main baseline DID estimation for the full sample, leading the results section.

### E2 — In Task1, T1 versus C1 on Monthly consultation volume, for Matched samples, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_T2_M2 | main | Table 2, col Matched samples Model 2, row Treat 3 Post | PSM-DID matched sample estimation |  |  |  |  |  |  | 17105 | 0.138** | 0.138 | difference_in_differences |  | 0.056 |  |  | **p < 0.05 |  |  | p. 11 ✓ “\| Treat 3 Post \| 0.036** \| 0.138** \|” | p. 10 ✓ “The estimated effect remains significantly positive with a larger magnitude (β 5 0.138, p < 0.05).” |

*Why est_E2_T2_M2 is the main estimate:* It is the main PSM-DID estimation, explicitly mentioned as mitigating selection bias for the matched samples.

### E3 — In Task1, T1 versus C1 on Monthly consultation volume, for LA-PSM, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_T4_M1 | main | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post | Look-ahead PSM matching estimation |  |  |  |  |  |  | 8294 | 0.098** | 0.098 | difference_in_differences |  | 0.044 |  |  | **p < 0.05 |  |  | p. 14 ✓ “\| Treat 3 Post \| 0.098** \| 0.121* \| 0.054* \| 0.183*** \| 0.035* \| 0.026* \|” |  |

*Why est_E3_T4_M1 is the main estimate:* The main estimate for this particular subgroup/method (LA-PSM).

### E4 — In Task1, T1 versus C1 on Monthly consultation volume, for One-to-one matching, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_T4_M3 | main | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post | One-to-one nearest neighbor PSM matching |  |  |  |  |  |  | 14366 | 0.054* | 0.054 | difference_in_differences |  | 0.029 |  |  | *p < 0.1 |  |  | p. 14 ✓ “\| Treat 3 Post \| 0.098** \| 0.121* \| 0.054* \| 0.183*** \| 0.035* \| 0.026* \|” |  |

*Why est_E4_T4_M3 is the main estimate:* The main estimate for this specific matching strategy.

### E5 — In Task1, T1 versus C1 on Monthly consultation volume, for CEM, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_T4_M4 | main | Table 4, col ConVol a CEM Model 4, row Treat 3 Post | Coarsened exact matching (CEM) |  |  |  |  |  |  | 40348 | 0.183*** | 0.183 | difference_in_differences |  | 0.015 |  |  | ***p < 0.01 |  |  | p. 14 ✓ “\| Treat 3 Post \| 0.098** \| 0.121* \| 0.054* \| 0.183*** \| 0.035* \| 0.026* \|” |  |

*Why est_E5_T4_M4 is the main estimate:* The main estimate for the CEM matching approach.

### E6 — In Task1, T1 versus C1 on Monthly consultation volume, for Hospital-time FE, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_T4_M5 | main | Table 4, col ConVol a Hospital-time FE Model 5, row Treat 3 Post | Hospital and time interactive fixed effects |  |  |  |  |  |  | 36157 | 0.035* | 0.035 | difference_in_differences |  | 0.02 |  |  | *p < 0.1 |  |  | p. 14 ✓ “\| Treat 3 Post \| 0.098** \| 0.121* \| 0.054* \| 0.183*** \| 0.035* \| 0.026* \|” |  |

*Why est_E6_T4_M5 is the main estimate:* The main estimate adding hospital-time fixed effects.

### E7 — In Task1, T1 versus C1 on Monthly consultation volume, for Difference by Reputation, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_T5_M1 | main | Table 5, col Model 1, row Treat 3 Post 3 Reputation | Interaction with reputation |  |  |  |  |  |  | 40348 | 0.072* | 0.072 | interaction |  | 0.039 |  |  | *p < 0.1 |  |  | p. 15 ✓ “\| Treat 3 Post 3 Reputation \| 0.072* \|  \|” |  |

*Why est_E7_T5_M1 is the main estimate:* The main estimate for the interaction of treatment with reputation.

### E8 — In Task1, T1 versus C1 on Monthly consultation volume, for Difference by KnowBreadth, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_T5_M2 | main | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth | Interaction with knowledge breadth |  |  |  |  |  |  | 40348 | 0.053** | 0.053 | interaction |  | 0.026 |  |  | **p < 0.05 |  |  | p. 15 ✓ “\| Treat 3 Post 3 KnowBreadth \|  \| 0.053** \|” |  |

*Why est_E8_T5_M2 is the main estimate:* The main estimate for the interaction of treatment with knowledge breadth.

### E9 — In Task1, T1 versus C1 on Monthly consultation volume, for Male, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_T6_M1 | main | Table 6, col Gender 5 1 model 1, row Treat 3 Post | Subsample regression for male physicians |  |  |  |  |  |  | 28468 | 0.036* | 0.036 | difference_in_differences |  | 0.02 |  |  | *p < 0.1 |  |  | p. 16 ✓ “\| Treat 3 Post \| 0.036* \| 0.033 \| 0.031 \| 0.006 \| 0.073** \| 0.076** \|” |  |

*Why est_E9_T6_M1 is the main estimate:* The main estimate for the male subgroup regression.

### E10 — In Task1, T1 versus C1 on Monthly consultation volume, for Female, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_T6_M2 | main | Table 6, col Gender 5 0 Model 2, row Treat 3 Post | Subsample regression for female physicians |  |  |  |  |  |  | 11880 | 0.033 | 0.033 | difference_in_differences |  | 0.038 |  |  |  |  |  | p. 16 ✓ “\| Treat 3 Post \| 0.036* \| 0.033 \| 0.031 \| 0.006 \| 0.073** \| 0.076** \|” |  |

*Why est_E10_T6_M2 is the main estimate:* The main estimate for the female subgroup regression.

### E11 — In Task1, T1 versus C1 on Monthly consultation volume, for Difference by Gender, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_T6_M3 | main | Table 6, col Model 3, row Treat 3 Post 3 Gender | Interaction with gender |  |  |  |  |  |  | 40348 | 0.005 | 0.005 | interaction |  | 0.044 |  |  |  |  |  | p. 16 ✓ “\| Treat 3 Post 3 Gender \|  \|  \| 0.005 \|  \|  \|  \|” |  |

*Why est_E11_T6_M3 is the main estimate:* The main estimate for the interaction test by gender.

### E12 — In Task1, T1 versus C1 on Monthly consultation volume, for First-tier city, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_T6_M4 | main | Table 6, col City 5 1 Model 4, row Treat 3 Post | Subsample regression for first-tier cities |  |  |  |  |  |  | 23540 | 0.006 | 0.006 | difference_in_differences |  | 0.021 |  |  |  |  |  | p. 16 ✓ “\| Treat 3 Post \| 0.036* \| 0.033 \| 0.031 \| 0.006 \| 0.073** \| 0.076** \|” |  |

*Why est_E12_T6_M4 is the main estimate:* The main estimate for the first-tier city subgroup.

### E13 — In Task1, T1 versus C1 on Monthly consultation volume, for Non-first-tier city, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_T6_M5 | main | Table 6, col City 5 0 Model 5, row Treat 3 Post | Subsample regression for non-first-tier cities |  |  |  |  |  |  | 16808 | 0.073** | 0.073 | difference_in_differences |  | 0.033 |  |  | **p < 0.05 |  |  | p. 16 ✓ “\| Treat 3 Post \| 0.036* \| 0.033 \| 0.031 \| 0.006 \| 0.073** \| 0.076** \|” |  |

*Why est_E13_T6_M5 is the main estimate:* The main estimate for the non-first-tier city subgroup.

### E14 — In Task1, T1 versus C1 on Monthly consultation volume, for Difference by City, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_T6_M6 | main | Table 6, col Model 6, row Treat 3 Post 3 City | Interaction with city tier |  |  |  |  |  |  | 40348 | 0.076* | 0.076 | interaction |  | 0.039 |  |  | *p < 0.1 |  |  | p. 16 ✓ “\| Treat 3 Post 3 City \|  \|  \|  \|  \|  \| 0.076* \|” |  |

*Why est_E14_T6_M6 is the main estimate:* The main estimate for the interaction test by city tier.

### E15 — In Task1, T1 versus C1 on Monthly review volume, for Full sample, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15_T4_M2 | main | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post | DID for alternative dependent variable (review volume) |  |  |  |  |  |  | 8668 | 0.121* | 0.121 | difference_in_differences |  | 0.062 |  |  | *p < 0.1 |  |  | p. 14 ✓ “\| Treat 3 Post \| 0.098** \| 0.121* \| 0.054* \| 0.183*** \| 0.035* \| 0.026* \|” |  |

*Why est_E15_T4_M2 is the main estimate:* The main estimate for this alternative dependent variable.

### E16 — In Task2, T2 versus C2 on Monthly consultation volume, for Full sample, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_T3_M1 | main | Table 3, col Full samples Model 1, row Treat 3 Post | Expanded full sample DID |  |  |  |  |  |  | 76960 | 0.054*** | 0.054 | difference_in_differences |  | 0.013 |  |  | ***p < 0.01 |  |  | p. 12 ✓ “\| Treat 3 Post \| 0.054*** \| 0.071** \| 0.046** \| 0.100* \| 0.061*** \| 0.083* \|” |  |

*Why est_E16_T3_M1 is the main estimate:* The main DID estimate for the full expanded sample.

### E17 — In Task2, T2 versus C2 on Monthly consultation volume, for Matched samples, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_T3_M2 | main | Table 3, col Matched samples Model 2, row Treat 3 Post | Expanded matched sample PSM-DID |  |  |  |  |  |  | 9952 | 0.071** | 0.071 | difference_in_differences |  | 0.035 |  |  | **p < 0.05 |  |  | p. 12 ✓ “\| Treat 3 Post \| 0.054*** \| 0.071** \| 0.046** \| 0.100* \| 0.061*** \| 0.083* \|” |  |

*Why est_E17_T3_M2 is the main estimate:* The main PSM-DID estimate for the expanded matched sample.

### E18 — In Task2, T2 versus C2 on Monthly consultation volume, for High-risk full samples, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_T3_M3 | main | Table 3, col High-risk full samples Model 3, row Treat 3 Post | High-risk full sample DID |  |  |  |  |  |  | 34496 | 0.046** | 0.046 | difference_in_differences |  | 0.019 |  |  | **p < 0.05 |  |  | p. 12 ✓ “\| Treat 3 Post \| 0.054*** \| 0.071** \| 0.046** \| 0.100* \| 0.061*** \| 0.083* \|” |  |

*Why est_E18_T3_M3 is the main estimate:* The main estimate for the high-risk full sample.

### E19 — In Task2, T2 versus C2 on Monthly consultation volume, for High-risk matched samples, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_T3_M4 | main | Table 3, col High-risk matched samples Model 4, row Treat 3 Post | High-risk matched sample PSM-DID |  |  |  |  |  |  | 4816 | 0.100* | 0.1 | difference_in_differences |  | 0.051 |  |  | *p < 0.1 |  |  | p. 12 ✓ “\| Treat 3 Post \| 0.054*** \| 0.071** \| 0.046** \| 0.100* \| 0.061*** \| 0.083* \|” |  |

*Why est_E19_T3_M4 is the main estimate:* The main PSM-DID estimate for the high-risk matched sample.

### E20 — In Task2, T2 versus C2 on Monthly consultation volume, for Low-risk full samples, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_T3_M5 | main | Table 3, col Low-risk full samples Model 5, row Treat 3 Post | Low-risk full sample DID |  |  |  |  |  |  | 42464 | 0.061*** | 0.061 | difference_in_differences |  | 0.017 |  |  | ***p < 0.01 |  |  | p. 12 ✓ “\| Treat 3 Post \| 0.054*** \| 0.071** \| 0.046** \| 0.100* \| 0.061*** \| 0.083* \|” |  |

*Why est_E20_T3_M5 is the main estimate:* The main estimate for the low-risk full sample.

### E21 — In Task2, T2 versus C2 on Monthly consultation volume, for Low-risk matched samples, at Post-introduction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_T3_M6 | main | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post | Low-risk matched sample PSM-DID |  |  |  |  |  |  | 5792 | 0.083* | 0.083 | difference_in_differences |  | 0.044 |  |  | *p < 0.1 |  |  | p. 12 ✓ “\| Treat 3 Post \| 0.054*** \| 0.071** \| 0.046** \| 0.100* \| 0.061*** \| 0.083* \|” |  |

*Why est_E21_T3_M6 is the main estimate:* The main PSM-DID estimate for the low-risk matched sample.

### E22 — In Task1, T1 versus C1 on Monthly consultation volume, for Full sample, at Pre- and post-treatment periods

*No estimate mapped.*

### E23 — In Task1, T1 versus C1 on Monthly consultation volume, for Matched samples, at Pre- and post-treatment periods

*No estimate mapped.*

### E24 — In Task2, T2 versus C2 on Monthly consultation volume, for Matched samples, at Pre- and post-treatment periods

*No estimate mapped.*

### E25 — In Task2, T2 versus C2 on Monthly consultation volume, for High-risk matched samples, at Pre- and post-treatment periods

*No estimate mapped.*

### E26 — In Task2, T2 versus C2 on Monthly consultation volume, for Low-risk matched samples, at Pre- and post-treatment periods

*No estimate mapped.*

### Estimands without a number

- E22: The exhibit is a chart for parallel trends showing no specific point estimates for the treatment effect.
- E23: The exhibit is a chart for parallel trends showing no specific point estimates for the treatment effect.
- E24: The exhibit is a chart for parallel trends showing no specific point estimates for the treatment effect.
- E25: The exhibit is a chart for parallel trends showing no specific point estimates for the treatment effect.
- E26: The exhibit is a chart for parallel trends showing no specific point estimates for the treatment effect.

### Effect estimates in the exhibits that belong to no estimand

- Table A7, Model 1, row Treat 3 Post: Placebo test using a fake treatment group assignment.
- Table A7, Model 2, row Treat 3 Post: Placebo test using an earlier (fake) treatment time (September).
- Table A7, Model 3, row Treat 3 Post: Placebo test using an earlier (fake) treatment time (October).
- Table A7, Model 4, row Treat 3 Post: Placebo test using an earlier (fake) treatment time (November).

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 6 |
| sample_size | 4810 (p. 11 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "substitute_complement" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The research leverages the platform's rollout of the AI feature as a natural experiment using difference-in-differences. Task 1 features the primary sample of 3,668 physicians, whereas Task 2 features the expanded sample of 4,810 physicians." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Providing medical consultations on an online healthcare platform" |
| task_label | "advising_recommending" (p. 2 ✓) |
| soc_major_group | "29" (p. 8 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "The task revolves around generating medical advice and fielding consultations, which the platform's AI assistant aids preemptively." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Primary sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "physicians in the control group (without AI assistants)" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 2926 (p. 8 ✓) |
| arm_description | "Did not receive an AI assistant" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group (Primary sample)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "physicians in the treatment group (with AI assistants)" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 742 (p. 8 ✓) |
| arm_description | "Equipped with AI assistants trained on the individual physician's historical medical data and embedded in their profile" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "Built on an LLM-based architecture" (p. 6 ✓) |
| ai_role | "other" [proposed: autonomous_patient_facing_assistant] (p. 7 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Expanded sample analysis across six specialties" |
| task_label | "advising_recommending" (p. 2 ✓) |
| soc_major_group | "29" (p. 11 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "A larger, expanded rollout encompassing physicians working across a wider array of high-risk and low-risk specialties to examine generalizability." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group (Expanded sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "physicians across three high-risk specialties... and three low-risk specialties" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 3034 (p. 11 ✓) |
| arm_description | "Did not receive an AI assistant" (p. 11 ✓) |
| arm_notes | "n_arm was calculated as 4,810 total - 685 - 1091 = 3,034 control physicians." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treatment group (Expanded sample)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 1776 (p. 11 ✓) |
| arm_description | "Received the AI assistant feature" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "Built on an LLM-based architecture" (p. 6 ✓) |
| ai_role | "other" [proposed: autonomous_patient_facing_assistant] (p. 7 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 43 result row(s) (21 reference-arm rows, 42 marked main). Quotes found: 141/143.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Monthly consultation volume | Full sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | Post-introduction | main | ✓ |  |  |  | 0.036** | 0.018 | **p < 0.05 | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | Post-introduction | robustness |  |  |  |  | 0.026* | 0.016 | *p < 0.1 | Table 4, col ConVol Negative binomial regression Model 6, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Matched samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Matched samples | Post-introduction | main | ✓ |  |  |  | 0.138** | 0.056 | **p < 0.05 | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | LA-PSM | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | LA-PSM | Post-introduction | main | ✓ |  |  |  | 0.098** | 0.044 | **p < 0.05 | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post |
| T1 | C |  | Monthly review volume | Full sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post |
| T1 | T1 | C | Monthly review volume | Full sample | Post-introduction | main | ✓ |  |  |  | 0.121* | 0.062 | *p < 0.1 | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | One-to-one matching | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | One-to-one matching | Post-introduction | main | ✓ |  |  |  | 0.054* | 0.029 | *p < 0.1 | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | CEM | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a CEM Model 4, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | CEM | Post-introduction | main | ✓ |  |  |  | 0.183*** | 0.015 | ***p < 0.01 | Table 4, col ConVol a CEM Model 4, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Hospital-time FE | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a Hospital-time FE Model 5, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Hospital-time FE | Post-introduction | main | ✓ |  |  |  | 0.035* | 0.02 | *p < 0.1 | Table 4, col ConVol a Hospital-time FE Model 5, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Difference by Reputation | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | T1 | C | Monthly consultation volume | Difference by Reputation | Post-introduction | main | ✓ |  |  |  | 0.072* | 0.039 | *p < 0.1 | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | C |  | Monthly consultation volume | Difference by KnowBreadth | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | T1 | C | Monthly consultation volume | Difference by KnowBreadth | Post-introduction | main | ✓ |  |  |  | 0.053** | 0.026 | **p < 0.05 | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | C |  | Monthly consultation volume | Male | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender 5 1 model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Male | Post-introduction | main | ✓ |  |  |  | 0.036* | 0.02 | *p < 0.1 | Table 6, col Gender 5 1 model 1, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Female | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender 5 0 Model 2, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Female | Post-introduction | main | ✓ |  |  |  | 0.033 | 0.038 |  | Table 6, col Gender 5 0 Model 2, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Difference by Gender | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | T1 | C | Monthly consultation volume | Difference by Gender | Post-introduction | main | ✓ |  |  |  | 0.005 | 0.044 |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | C |  | Monthly consultation volume | First-tier city | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col City 5 1 Model 4, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | First-tier city | Post-introduction | main | ✓ |  |  |  | 0.006 | 0.021 |  | Table 6, col City 5 1 Model 4, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Non-first-tier city | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col City 5 0 Model 5, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Non-first-tier city | Post-introduction | main | ✓ |  |  |  | 0.073** | 0.033 | **p < 0.05 | Table 6, col City 5 0 Model 5, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Difference by City | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 6, row Treat 3 Post 3 City |
| T1 | T1 | C | Monthly consultation volume | Difference by City | Post-introduction | main | ✓ |  |  |  | 0.076* | 0.039 | *p < 0.1 | Table 6, col Model 6, row Treat 3 Post 3 City |
| T2 | C2 |  | Monthly consultation volume | Full sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | T2 | C2 | Monthly consultation volume | Full sample | Post-introduction | main | ✓ |  |  |  | 0.054*** | 0.013 | ***p < 0.01 | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | C2 |  | Monthly consultation volume | Matched samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | T2 | C2 | Monthly consultation volume | Matched samples | Post-introduction | main | ✓ |  |  |  | 0.071** | 0.035 | **p < 0.05 | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | C2 |  | Monthly consultation volume | High-risk full samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | T2 | C2 | Monthly consultation volume | High-risk full samples | Post-introduction | main | ✓ |  |  |  | 0.046** | 0.019 | **p < 0.05 | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | C2 |  | Monthly consultation volume | High-risk matched samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | T2 | C2 | Monthly consultation volume | High-risk matched samples | Post-introduction | main | ✓ |  |  |  | 0.100* | 0.051 | *p < 0.1 | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | C2 |  | Monthly consultation volume | Low-risk full samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | T2 | C2 | Monthly consultation volume | Low-risk full samples | Post-introduction | main | ✓ |  |  |  | 0.061*** | 0.017 | ***p < 0.01 | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | C2 |  | Monthly consultation volume | Low-risk matched samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |
| T2 | T2 | C2 | Monthly consultation volume | Low-risk matched samples | Post-introduction | main | ✓ |  |  |  | 0.083* | 0.044 | *p < 0.1 | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |

### Checks: 4 failing, 63 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "analyze patient inquiries... extract disease information... generate responses"
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "analyze patient inquiries... extract disease information... generate responses"
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 3034 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 1776 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.016 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 17105 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.056 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 8294 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 8668 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 14366 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.029 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 36157 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 28468 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 11880 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 23540 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 16808 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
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
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “HosLevel” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[4]` exhibit_row_unreferenced: row “CliTitle” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[6]` exhibit_row_unreferenced: row “AcaTitle” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[8]` exhibit_row_unreferenced: row “CumCon a” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[10]` exhibit_row_unreferenced: row “CumRev a” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[12]` exhibit_row_unreferenced: row “CumArt a” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].rows[14]` exhibit_row_unreferenced: row “Constant” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[2]` exhibit_row_unreferenced: row “Constant” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “Constant” of Table 4 carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[0].rows[0]` exhibit_row_unreferenced: row “Treat 3 Post” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “Treat 3 Reputation” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[6]` exhibit_row_unreferenced: row “Post 3 Reputation” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[8]` exhibit_row_unreferenced: row “Reputation” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[12]` exhibit_row_unreferenced: row “Treat 3 KnowBreadth” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[14]` exhibit_row_unreferenced: row “Post 3 KnowBreadth” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[16]` exhibit_row_unreferenced: row “KnowBreadth” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[18]` exhibit_row_unreferenced: row “Constant” of Table 5 carries coefficients but no estimate cites it
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 2 of 2
- estimands: 16 in both runs, 10 only here, 4 only in r2
- estimates: 18 stable, 3 with a differing field, 1 without a counterpart in r2, 0 extra in r2 (5 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 8/8, arms 30/32
- design cells over 0 runs and the primary: 49 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[8]`: estimate est_E15_T4_M2: run r2 gives n_obs=40348, effect_value=0.183, se=0.015
- `tasks[0].results[10]`: estimate est_E4_T4_M3: run r2 gives n_obs=8668, effect_value=0.121, se=0.062
- `tasks[0].results[14]`: estimate est_E6_T4_M5: run r2 gives role=robustness
- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('substitute_complement',) (1)
- `study.focus_dimension`: ('supply',) by 2 of 3 readings; also ('demand', 'supply') (1)
