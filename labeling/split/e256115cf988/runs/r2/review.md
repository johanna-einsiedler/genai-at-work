# Split extraction, a trial — Promotion or substitution? The effect of AI assistants on physician performance in online healthcare platforms (e256115cf988)

Four passes run 2026-11-17 06:19 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 142,270 input and 74,882 output tokens, about $1.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Online consultations (Main sample) | Physicians providing online consultations on a leading online healthcare platform in China, focusing on cardiology, cerebrovascular diseases, and malignant tumors. | 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors | p. 8 ✓ “We collected data from 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors.” |
| T2 | Online consultations (Expanded sample) | Physicians providing online consultations on a leading online healthcare platform in China, focusing on an expanded set of disease specialties. | 4,810 physicians across three high-risk specialties and three low-risk specialties | p. 11 ✓ “Specifically, we collected data from 4,810 physicians across three high-risk specialties (cardiology, cerebrovascular diseases, and leukemia) and three low-risk specialties” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (Main sample) | Physicians providing online consultations without an AI assistant on their profile. | Physicians in the main sample without AI assistants | 2926 | p. 5 ✓ “we collected 11 months of longitudinal data on 2,926 physicians in the control group (without AI assistants) and 742 physicians in the treatment group (with AI assistants).” | p. 5 ✓ “we collected 11 months of longitudinal data on 2,926 physicians in the control group (without AI assistants) and 742 physicians in the treatment group (with AI assistants).” |
| T1 | T1 |  |  | Treatment group (Main sample) | Physicians equipped with physician-specific AI assistants trained on their historical data to answer patient inquiries. | Physicians in the main sample with AI assistants | 742 | p. 5 ✓ “we collected 11 months of longitudinal data on 2,926 physicians in the control group (without AI assistants) and 742 physicians in the treatment group (with AI assistants).” | p. 5 ✓ “we collected 11 months of longitudinal data on 2,926 physicians in the control group (without AI assistants) and 742 physicians in the treatment group (with AI assistants).” |
| C2 | T2 | yes | no_ai_concurrent | Control group (Expanded sample) | Physicians providing online consultations without an AI assistant on their profile. | Physicians in the expanded sample without AI assistants | 3034 | p. 11 ✓ “Specifically, we collected data from 4,810 physicians across three high-risk specialties (cardiology, cerebrovascular diseases, and leukemia) and three low-risk specialties... Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” |
| T2 | T2 |  |  | Treatment group (Expanded sample) | Physicians equipped with physician-specific AI assistants trained on their historical data to answer patient inquiries. | Physicians in the expanded sample with AI assistants | 1776 | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_ConVol | Consultation volume | log-transformed monthly consultation orders | up | performance | output_count | productivity_time | worker | Extracted from platform records of online consultation orders received per physician per month. | p. 8 ✓ “The dependent variable Con Vol i;t represents the monthly consultation volume of a physician” |
| O_RevVol | Review volume | log-transformed monthly patient reviews | up | performance | output_count | productivity_time | worker | Extracted from platform records of patient reviews received per physician per month. | p. 13 ✓ “Fourth, we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_ConVol | Full sample |  | ai_vs_no_ai |  | Table 2, Table 4, Figure 4 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Full sample. | p. 10 ✓ “As shown in Model 1, the coefficient of the interaction term is positive and statistically significant, indicating that introducing AI assistants leads to an increase in consultation volume” |
| E2 | T1 | T1 vs C | O_ConVol | Matched sample (PSM) |  | ai_vs_no_ai |  | Table 2 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Matched sample (PSM). | p. 10 ✓ “Model 2 presents the results of the PSM-DID model, which is consistent with the previous results.” |
| E3 | T1 | T1 vs C | O_ConVol | Look-ahead PSM (LA-PSM) matched sample |  | ai_vs_no_ai |  | Table 4 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Look-ahead PSM (LA-PSM) matched sample. | p. 12 ✓ “First, to address potential self-selection arising from both the platform’s assignment criteria and physicians’ consent, we conducted a look-ahead PSM (LA-PSM) analysis.” |
| E4 | T1 | T1 vs C | O_ConVol | One-to-one matched sample |  | ai_vs_no_ai |  | Table 4 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for One-to-one matched sample. | p. 13 ✓ “Second, to verify that the results are not driven by a specific matching strategy, we re-estimated the model using one-to-one nearest neighbor PSM matching.” |
| E5 | T1 | T1 vs C | O_ConVol | Coarsened exact matching (CEM) sample |  | ai_vs_no_ai |  | Table 4 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Coarsened exact matching (CEM) sample. | p. 13 ✓ “Third, we used the coarsened exact matching (CEM) method to match physician samples and re-estimated the treatment effect.” |
| E6 | T1 | T1 vs C | O_ConVol | reputation interaction |  | interaction |  | Table 5 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for reputation interaction. | p. 13 ✓ “Model 1 in Table 5 examines the moderating effect of physician reputation. The coefficient for Treat 3 Post 3 Reputation is significantly negative” |
| E7 | T1 | T1 vs C | O_ConVol | knowledge breadth interaction |  | interaction |  | Table 5 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for knowledge breadth interaction. | p. 13 ✓ “Model 2 in Table 5 adds the moderating effect of physician knowledge breadth. The coefficient for the interaction term Treat 3 Post 3 KnowBreadth is significantly negative” |
| E8 | T1 | T1 vs C | O_ConVol | male physicians |  | ai_vs_no_ai |  | Table 6 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for male physicians. | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians, the interaction term between the introduction of AI assistants and gender is statistically insignificant” |
| E9 | T1 | T1 vs C | O_ConVol | female physicians |  | ai_vs_no_ai |  | Table 6 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for female physicians. | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians, the interaction term between the introduction of AI assistants and gender is statistically insignificant” |
| E10 | T1 | T1 vs C | O_ConVol | gender interaction |  | interaction |  | Table 6 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for gender interaction. | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians, the interaction term between the introduction of AI assistants and gender is statistically insignificant” |
| E11 | T1 | T1 vs C | O_ConVol | physicians in first-tier cities |  | ai_vs_no_ai |  | Table 6 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for physicians in first-tier cities. | p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities (β 5 0.073, p < 0.05) but not for those in first-tier cities.” |
| E12 | T1 | T1 vs C | O_ConVol | physicians in non-first-tier cities |  | ai_vs_no_ai |  | Table 6 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for physicians in non-first-tier cities. | p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities (β 5 0.073, p < 0.05) but not for those in first-tier cities.” |
| E13 | T1 | T1 vs C | O_ConVol | city tier interaction |  | interaction |  | Table 6 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for city tier interaction. | p. 13 ✓ “The statistically significant interaction term (β 5  0.076, p < 0.1) further confirms that the positive effect of AI assistants on consultation volume is concentrated among physicians practicing in non-first-tier cities.” |
| E14 | T1 | T1 vs C | O_RevVol | Full sample |  | ai_vs_no_ai |  | Table 4 | In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Review volume, for Full sample. | p. 13 ✓ “Fourth, we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |
| E15 | T2 | T2 vs C2 | O_ConVol | Full sample |  | ai_vs_no_ai |  | Table 3 | In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Full sample. | p. 12 ✓ “The results in Table 3 consistently indicate that introducing AI assistants has a robust positive effect on consultation volume.” |
| E16 | T2 | T2 vs C2 | O_ConVol | Matched sample |  | ai_vs_no_ai |  | Table 3 | In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Matched sample. | p. 12 ✓ “The results in Table 3 consistently indicate that introducing AI assistants has a robust positive effect on consultation volume.” |
| E17 | T2 | T2 vs C2 | O_ConVol | High-risk full sample |  | ai_vs_no_ai |  | Table 3 | In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for High-risk full sample. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E18 | T2 | T2 vs C2 | O_ConVol | High-risk matched sample |  | ai_vs_no_ai |  | Table 3 | In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for High-risk matched sample. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E19 | T2 | T2 vs C2 | O_ConVol | Low-risk full sample |  | ai_vs_no_ai |  | Table 3 | In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Low-risk full sample. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E20 | T2 | T2 vs C2 | O_ConVol | Low-risk matched sample |  | ai_vs_no_ai |  | Table 3 | In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Low-risk matched sample. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |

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

*Notes:* Note(s): a Natural logarithmic transformation applied. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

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

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

### Table 4 (p. 14) — Table 4. Regression results of robustness tests

Cells found on the page: 44/44 (table_cells).

| Variables | Model 1 | Model 2 | Model 3 | Model 4 | Model 5 | Model 6 |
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
| Wald χ 2 | – | – | – | – | – | 1.0e+07 |
| Observations | 8,294 | 8,668 | 14,366 | 40,348 | 36,157 | 40,348 |

*Notes:* Note(s): a Natural logarithmic transformation applied, b Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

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

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

### Table 6 (p. 16) — Table 6. Regression results of heterogeneity analysis

Cells found on the page: 60/60 (table_cells).

| Variables | Gender 5 1 Model 1 | Gender 5 0 Model 2 | Model 3 | City 5 1 Model 4 | City 5 0 Model 5 | Model 6 |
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

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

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

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A2 (p. 20) — Table A2. Summary statistics of treatment and control groups before and after PSM

Cells found on the page: 60/60 (table_cells).

| Variables | Matched | Treated Mean | Control Mean | % Bias | t-test t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.736 | 0.698 | 8.4 | 2.03 | 0.043 |
| Gender | M | 0.737 | 0.734 | 0.5 | 0.09 | 0.926 |
| Reputation | U | 4.341 | 3.813 | 109 | 28.03 | 0.000 |
| Reputation | M | 4.292 | 4.329 | 7.6 | 1.30 | 0.194 |
| HosLevel | U | 0.933 | 0.959 | 11.7 | 3.06 | 0.002 |
| HosLevel | M | 0.945 | 0.948 | 1.4 | 0.26 | 0.793 |
| CliTitle | U | 3.476 | 3.321 | 21.3 | 5.01 | 0.000 |
| CliTitle | M | 3.470 | 3.506 | 4.9 | 0.96 | 0.335 |
| AcaTitle | U | 1.895 | 1.539 | 20.6 | 5.02 | 0.000 |
| AcaTitle | M | 1.859 | 1.888 | 1.7 | 0.31 | 0.756 |
| CumCon a | U | 8.874 | 7.587 | 106.7 | 24.63 | 0.000 |
| CumCon a | M | 8.775 | 8.683 | 7.6 | 1.68 | 0.093 |
| CumRev a | U | 5.877 | 4.115 | 103.4 | 23.37 | 0.000 |
| CumRev a | M | 5.771 | 5.680 | 5.3 | 1.08 | 0.279 |
| CumArt a | U | 4.122 | 2.026 | 128.8 | 31.76 | 0.000 |
| CumArt a | M | 3.886 | 3.839 | 2.9 | 0.59 | 0.553 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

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

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A4 (p. 21) — Table A4. Summary statistics of treatment and control groups before and after PSM

Cells found on the page: 60/60 (table_cells).

| Variables | Matched | Treated | Control | % Bias | t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.580 | 0.520 | 12.1 | 4.05 | 0.000 |
| Gender | M | 0.541 | 0.552 | 2.2 | 0.29 | 0.772 |
| Reputation | U | 3.731 | 3.506 | 57.2 | 20.09 | 0.000 |
| Reputation | M | 3.690 | 3.672 | 4.5 | 0.59 | 0.558 |
| HosLevel | U | 0.935 | 0.933 | 0.9 | 0.29 | 0.772 |
| HosLevel | M | 0.954 | 0.937 | 6.8 | 0.99 | 0.323 |
| CliTitle | U | 3.433 | 3.220 | 27.2 | 8.97 | 0.000 |
| CliTitle | M | 3.388 | 3.451 | 8.1 | 1.14 | 0.254 |
| AcaTitle | U | 1.669 | 1.153 | 30.4 | 10.27 | 0.000 |
| AcaTitle | M | 1.579 | 1.567 | 0.7 | 0.09 | 0.930 |
| CumCon a | U | 8.379 | 6.425 | 196.4 | 62.09 | 0.000 |
| CumCon a | M | 7.757 | 7.819 | 6.2 | 1.53 | 0.126 |
| CumRev a | U | 4.660 | 2.877 | 108.4 | 36.63 | 0.000 |
| CumRev a | M | 4.155 | 4.247 | 5.6 | 0.83 | 0.406 |
| CumArt a | U | 2.434 | 1.344 | 74.0 | 25.35 | 0.000 |
| CumArt a | M | 1.969 | 2.128 | 10.8 | 1.43 | 0.154 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A5 (p. 22) — Table A5. Summary statistics of treatment and control groups before and after PSM (high-risk)

Cells found on the page: 60/60 (table_cells).

| Variables | Matched | Treated | Control | % Bias | t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.756 | 0.678 | 17.5 | 3.72 | 0.000 |
| Gender | M | 0.723 | 0.671 | 11.5 | 1.01 | 0.311 |
| Reputation | U | 3.797 | 3.542 | 64.5 | 15.10 | 0.000 |
| Reputation | M | 3.760 | 3.712 | 12.2 | 1.02 | 0.310 |
| HosLevel | U | 0.964 | 0.953 | 9.8 | 2.03 | 0.042 |
| HosLevel | M | 0.984 | 0.979 | 2.0 | 0.29 | 0.775 |
| CliTitle | U | 3.536 | 3.309 | 30.2 | 6.39 | 0.000 |
| CliTitle | M | 3.527 | 3.521 | 0.9 | 0.09 | 0.930 |
| AcaTitle | U | 1.988 | 1.375 | 35.3 | 7.69 | 0.000 |
| AcaTitle | M | 1.875 | 1.890 | 0.9 | 0.08 | 0.938 |
| CumCon a | U | 8.275 | 6.392 | 190.1 | 37.73 | 0.000 |
| CumCon a | M | 7.723 | 7.801 | 7.9 | 1.43 | 0.152 |
| CumRev a | U | 4.900 | 3.061 | 114.2 | 24.96 | 0.000 |
| CumRev a | M | 4.382 | 4.511 | 8.0 | 0.80 | 0.426 |
| CumArt a | U | 2.550 | 1.480 | 72.1 | 15.98 | 0.000 |
| CumArt a | M | 2.280 | 2.092 | 12.7 | 1.13 | 0.259 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A6 (p. 22) — Table A6. Summary statistics of treatment and control groups before and after PSM (low-risk)

Cells found on the page: 60/60 (table_cells).

| Variables | Matched | Treated | Control | % Bias | t | p > t |
|---|---|---|---|---|---|---|
| Gender | U | 0.469 | 0.371 | 20.0 | 5.08 | 0.000 |
| Gender | M | 0.404 | 0.377 | 5.5 | 0.57 | 0.567 |
| Reputation | U | 3.690 | 3.472 | 55.8 | 14.55 | 0.000 |
| Reputation | M | 3.637 | 3.652 | 3.8 | 0.37 | 0.710 |
| HosLevel | U | 0.918 | 0.924 | 2.4 | 0.60 | 0.550 |
| HosLevel | M | 0.938 | 0.916 | 7.9 | 0.85 | 0.397 |
| CliTitle | U | 3.369 | 3.135 | 29.0 | 7.28 | 0.000 |
| CliTitle | M | 3.371 | 3.346 | 3.1 | 0.34 | 0.735 |
| AcaTitle | U | 1.468 | 0.945 | 32.1 | 8.21 | 0.000 |
| AcaTitle | M | 1.313 | 1.251 | 3.8 | 0.37 | 0.709 |
| CumCon a | U | 8.444 | 6.456 | 200.5 | 48.95 | 0.000 |
| CumCon a | M | 7.761 | 7.830 | 6.9 | 1.34 | 0.181 |
| CumRev a | U | 4.509 | 2.705 | 109.2 | 27.90 | 0.000 |
| CumRev a | M | 3.940 | 4.101 | 9.7 | 1.18 | 0.240 |
| CumArt a | U | 2.361 | 1.216 | 78.9 | 20.39 | 0.000 |
| CumArt a | M | 1.921 | 2.021 | 6.9 | 0.70 | 0.485 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A7 (p. 24) — Table A7. Regression results of placebo treatment tests

Cells found on the page: 30/30 (table_cells).

| Variables | "Fake" treatment group Model 1 | September Model 2 | October Model 3 | November Model 4 |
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

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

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

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

### Figure 1 (p. 6) — Figure 1. Research framework

Research framework

### Figure 2 (p. 7) — Figure 2. Research context

UI screenshot

### Figure 3 (p. 8) — Figure 3. AI assistant service case

UI screenshot of AI interaction

### Figure 4 (p. 12) — Figure 4. Results of parallel trends test

Parallel trends graph

### Figure A1 (p. 21) — Figure A1. Results of parallel trends test

Parallel trends graph

### Figure A2 (p. 23) — Figure A2. Results of parallel trends test

Parallel trends graph

### Numbers stated in the text

- p. 1 ✓ “The global AI healthcare market is projected to reach US$868 billion by 2030 (PwC, 2025).” — market size
- p. 3 ✓ “For instance, physicians assisted by AI outscored unassisted peers by 6.5% in complex reasoning tasks (Goh et al., 2025); AI-based clinical decision support systems reduced diagnostic errors by 16% and treatment errors by 13% (Korom et al., 2025).” — prior effects
- p. 3 ✓ “...we collected 11 months of longitudinal data on 2,926 physicians in the control group (without AI assistants) and 742 physicians in the treatment group (with AI assistants).” — sample size
- p. 6 ✓ “By the end of 2024, more than 280,000 physicians from public hospitals had registered on the platform and served more than 91 million patients.” — platform size
- p. 8 ✓ “We collected data from 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors.” — sample size
- p. 8 ✓ “...with cardiovascular and cerebrovascular patients numbering 330 million, and more than 4.5 million new cancer cases recorded annually in recent years (Han et al., 2024).” — patient stats
- p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” — group sizes
- p. 8 ✓ “We constructed a panel dataset with 40,348 samples to depict the status of physicians in each month.” — dataset size
- p. 9 ✓ “The average log-transformed monthly online consultation orders per physician was 3.864.” — DV stat
- p. 9 ✓ “The treatment indicator shows that about 20.2% of physicians belonged to the treatment group.” — summary stat
- p. 9 ✓ “Physicians’ average recommendation score was 3.919, and the average knowledge breadth was 1.669.” — summary stats
- p. 10 ✓ “After matching, 587 treatment physicians and 968 control physicians remained.” — sample size after matching
- p. 10 ✓ “Specifically, physicians with AI assistants experience a 3.6% increase in consultation volume compared to those without one after the feature was introduced.” — main effect
- p. 11 ✓ “Specifically, we collected data from 4,810 physicians across three high-risk specialties (cardiology, cerebrovascular diseases, and leukemia) and three low-risk specialties (gynecological diseases, anemia, and tuberculosis), comprising 2,156 and 2,654 physicians, respectively.” — expanded sample size
- p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” — expanded sample treatment size
- p. 11 ✓ “Our new study period spanned 16 weeks, including 8 weeks before the introduction of AI assistants and 8 weeks after (with the introduction week included).” — study period
- p. 13 ✓ “AI assistants after June 2025 as the new control group (1,524 physicians) and matched them to the original treatment group using PSM to re-estimate the treatment effect” — robustness check group
- p. 20 ✓ “We performed PSM on all physicians, obtaining a matched sample of 622 physicians (303 in the treatment group and 319 in the control group).” — matched sample size
- p. 21 ✓ “Next, we estimated the effects on 2,156 physicians specializing in high-risk diseases and 2,654 physicians specializing in low-risk diseases, respectively.” — sample size
- p. 21 ✓ “After PSM, the high-risk group retained 301 physicians (155 in the treatment group and 146 in the control group), and the low-risk group retained 362 physicians (171 in the treatment group and 191 in the control group).” — matched sample sizes

## c. The estimates mapped to the estimands

### E1 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 2, col Full samples Model 1, row Treat 3 Post | Difference-in-differences on full sample with FE |  |  |  |  |  |  | 40348 | 0.036** | 0.036 | difference_in_differences | log points | 0.018 |  |  | ** |  | Robust | p. 11 ✗ “0.036**” | p. 10 ✓ “Specifically, physicians with AI assistants experience a 3.6% increase in consultation volume compared to those without one after the feature was introduced.” |
| E1_rob1 | robustness | Table 4, col Model 5, row Treat 3 Post | Difference-in-differences with hospital-time fixed effects |  |  |  |  |  |  | 36157 | 0.035* | 0.035 | difference_in_differences | log points | 0.02 |  |  | * |  | Robust | p. 14 ✗ “0.035*” |  |
| E1_rob2 | robustness | Table 4, col Model 6, row Treat 3 Post | Negative binomial regression |  |  |  |  |  |  | 40348 | 0.026* | 0.026 | difference_in_differences | log points | 0.016 |  |  | * |  | Robust | p. 14 ✗ “0.026*” |  |

*Why E1_main is the main estimate:* Primary DID specification for the full sample in the main text.

### E2 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Matched sample (PSM).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 2, col Matched samples Model 2, row Treat 3 Post | Difference-in-differences on PSM matched sample |  |  |  |  |  |  | 17105 | 0.138** | 0.138 | difference_in_differences | log points | 0.056 |  |  | ** |  | Robust | p. 11 ✗ “0.138**” | p. 10 ✓ “The estimated effect remains significantly positive with a larger magnitude (β 5 0.138, p < 0.05).” |

*Why E2_main is the main estimate:* Primary estimate for the matched sample in the main table.

### E3 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Look-ahead PSM (LA-PSM) matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 4, col Model 1, row Treat 3 Post | Difference-in-differences using Look-ahead PSM |  |  |  |  |  |  | 8294 | 0.098** | 0.098 | difference_in_differences | log points | 0.044 |  |  | ** |  | Robust | p. 14 ✗ “0.098**” |  |

*Why E3_main is the main estimate:* Only estimate for Look-ahead PSM sample.

### E4 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for One-to-one matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 4, col Model 2, row Treat 3 Post | Difference-in-differences using one-to-one matched sample |  |  |  |  |  |  | 8668 | 0.121* | 0.121 | difference_in_differences | log points | 0.062 |  |  | * |  | Robust | p. 14 ✗ “0.121*” |  |

*Why E4_main is the main estimate:* Only estimate for One-to-one matched sample.

### E5 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for Coarsened exact matching (CEM) sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 4, col Model 3, row Treat 3 Post | Difference-in-differences using Coarsened exact matching |  |  |  |  |  |  | 14366 | 0.054* | 0.054 | difference_in_differences | log points | 0.029 |  |  | * |  | Robust | p. 14 ✗ “0.054*” |  |

*Why E5_main is the main estimate:* Only estimate for CEM sample.

### E6 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for reputation interaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 5, col Model 1, row Treat 3 Post 3 Reputation | Difference-in-differences with reputation interaction |  |  |  |  |  |  | 40348 | 0.072* | 0.072 | interaction |  | 0.039 |  |  | * |  | Robust | p. 15 ✗ “0.072*” |  |

*Why E6_main is the main estimate:* Primary estimate for reputation interaction.

### E7 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for knowledge breadth interaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth | Difference-in-differences with knowledge breadth interaction |  |  |  |  |  |  | 40348 | 0.053** | 0.053 | interaction |  | 0.026 |  |  | ** |  | Robust | p. 15 ✗ “0.053**” |  |

*Why E7_main is the main estimate:* Primary estimate for knowledge breadth interaction.

### E8 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for male physicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 6, col Gender 5 1 Model 1, row Treat 3 Post | Difference-in-differences on male physicians subset |  |  |  |  |  |  | 28468 | 0.036* | 0.036 | difference_in_differences | log points | 0.02 |  |  | * |  | Robust | p. 16 ✗ “0.036*” |  |

*Why E8_main is the main estimate:* Only estimate for male physicians.

### E9 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for female physicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 6, col Gender 5 0 Model 2, row Treat 3 Post | Difference-in-differences on female physicians subset |  |  |  |  |  |  | 11880 | 0.033 | 0.033 | difference_in_differences | log points | 0.038 |  |  |  |  | Robust | p. 16 ✗ “0.033” |  |

*Why E9_main is the main estimate:* Only estimate for female physicians.

### E10 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for gender interaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 6, col Model 3, row Treat 3 Post 3 Gender | Difference-in-differences with gender interaction |  |  |  |  |  |  | 40348 | 0.005 | 0.005 | interaction |  | 0.044 |  |  |  |  | Robust | p. 16 ✗ “0.005” |  |

*Why E10_main is the main estimate:* Primary estimate for gender interaction.

### E11 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for physicians in first-tier cities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 6, col City 5 1 Model 4, row Treat 3 Post | Difference-in-differences on first-tier cities subset |  |  |  |  |  |  | 23540 | 0.006 | 0.006 | difference_in_differences | log points | 0.021 |  |  |  |  | Robust | p. 16 ✗ “0.006” |  |

*Why E11_main is the main estimate:* Only estimate for physicians in first-tier cities.

### E12 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for physicians in non-first-tier cities.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 6, col City 5 0 Model 5, row Treat 3 Post | Difference-in-differences on non-first-tier cities subset |  |  |  |  |  |  | 16808 | 0.073** | 0.073 | difference_in_differences | log points | 0.033 |  |  | ** |  | Robust | p. 16 ✗ “0.073**” |  |

*Why E12_main is the main estimate:* Only estimate for physicians in non-first-tier cities.

### E13 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Consultation volume, for city tier interaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 6, col Model 6, row Treat 3 Post 3 City | Difference-in-differences with city tier interaction |  |  |  |  |  |  | 40348 | 0.076* | 0.076 | interaction |  | 0.039 |  |  | * |  | Robust | p. 16 ✗ “0.076*” |  |

*Why E13_main is the main estimate:* Primary estimate for city tier interaction.

### E14 — In Online consultations (Main sample), Treatment group (Main sample) versus Control group (Main sample) on Review volume, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 4, col Model 4, row Treat 3 Post | Difference-in-differences for Review volume |  |  |  |  |  |  | 40348 | 0.183*** | 0.183 | difference_in_differences | log points | 0.015 |  |  | *** |  | Robust | p. 14 ✗ “0.183***” |  |

*Why E14_main is the main estimate:* Only estimate for Review volume outcome.

### E15 — In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 3, col Full samples Model 1, row Treat 3 Post | Difference-in-differences on expanded sample |  |  |  |  |  |  | 76960 | 0.054*** | 0.054 | difference_in_differences | log points | 0.013 |  |  | *** |  | Robust | p. 12 ✗ “0.054***” |  |

*Why E15_main is the main estimate:* Primary estimate for expanded sample (full).

### E16 — In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 3, col Matched samples Model 2, row Treat 3 Post | Difference-in-differences on matched expanded sample |  |  |  |  |  |  | 9952 | 0.071** | 0.071 | difference_in_differences | log points | 0.035 |  |  | ** |  | Robust | p. 12 ✗ “0.071**” |  |

*Why E16_main is the main estimate:* Primary estimate for expanded sample (matched).

### E17 — In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for High-risk full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 3, col High-risk full samples Model 3, row Treat 3 Post | Difference-in-differences on high-risk full sample |  |  |  |  |  |  | 34496 | 0.046** | 0.046 | difference_in_differences | log points | 0.019 |  |  | ** |  | Robust | p. 12 ✗ “0.046**” |  |

*Why E17_main is the main estimate:* Primary estimate for high-risk full sample.

### E18 — In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for High-risk matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 3, col High-risk matched samples Model 4, row Treat 3 Post | Difference-in-differences on high-risk matched sample |  |  |  |  |  |  | 4816 | 0.100* | 0.1 | difference_in_differences | log points | 0.051 |  |  | * |  | Robust | p. 12 ✗ “0.100*” |  |

*Why E18_main is the main estimate:* Primary estimate for high-risk matched sample.

### E19 — In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Low-risk full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 3, col Low-risk full samples Model 5, row Treat 3 Post | Difference-in-differences on low-risk full sample |  |  |  |  |  |  | 42464 | 0.061*** | 0.061 | difference_in_differences | log points | 0.017 |  |  | *** |  | Robust | p. 12 ✗ “0.061***” |  |

*Why E19_main is the main estimate:* Primary estimate for low-risk full sample.

### E20 — In Online consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Consultation volume, for Low-risk matched sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post | Difference-in-differences on low-risk matched sample |  |  |  |  |  |  | 5792 | 0.083* | 0.083 | difference_in_differences | log points | 0.044 |  |  | * |  | Robust | p. 12 ✗ “0.083*” |  |

*Why E20_main is the main estimate:* Primary estimate for low-risk matched sample.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Model 1, row Treat 3 Post: Main effect of AI in reputation interaction model
- Table 5, Model 2, row Treat 3 Post: Main effect of AI in knowledge breadth interaction model
- Table 6, Model 3, row Treat 3 Post: Main effect of AI in gender interaction model
- Table 6, Model 6, row Treat 3 Post: Main effect of AI in city tier interaction model
- Table A7, Model 1, row Treat 3 Post: Placebo test using a fake treatment group
- Table A7, Model 2, row Treat 3 Post: Placebo test using September as introduction month
- Table A7, Model 3, row Treat 3 Post: Placebo test using October as introduction month
- Table A7, Model 4, row Treat 3 Post: Placebo test using November as introduction month

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 10 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | 6 |
| sample_size | 4810 (p. 11 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "substitute_complement" (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply", "demand"] (p. 2 ✓) |
| study_notes | "The study analyzes a natural rollout of AI assistants on an online healthcare platform. The primary outcome is consultation volume, reflecting patient demand for physician formal services." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Online consultations (Main sample)" |
| task_label | "advising_recommending" (p. 2 ✓) |
| soc_major_group | "29" (p. 8 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 1 ✗) |
| task_notes | "Physicians providing healthcare advice online, while AI assistants serve as autonomous preliminary agents to interact with patients on their behalf." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Main sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "physicians in the control group (without AI assistants)" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 2926 (p. 5 ✓) |
| arm_description | "Physicians providing online consultations without an AI assistant on their profile." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group (Main sample)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "physicians in the treatment group (with AI assistants)" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 742 (p. 5 ✓) |
| arm_description | "Physicians equipped with physician-specific AI assistants trained on their historical data to answer patient inquiries." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "physician-specific AI assistants" (p. 6 ✓) |
| ai_role | "other" [proposed: autonomous agent interacting with patients] (p. 2 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 10 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Online consultations (Expanded sample)" |
| task_label | "advising_recommending" (p. 2 ✓) |
| soc_major_group | "29" (p. 11 ✗) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 1 ✗) |
| task_notes | "Robustness check involving an expanded disease specialty sample." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group (Expanded sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "Physicians without AI assistants in the expanded sample" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✗) |
| sample_expertise | "expert" (p. 11 ✗) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 3034 (p. 11 ✓) |
| arm_description | "Physicians providing online consultations without an AI assistant on their profile." (p. 11 ✓) |
| arm_notes | null |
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
| sample_population | "Physicians with AI assistants in the expanded sample" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 1776 (p. 11 ✓) |
| arm_description | "Physicians equipped with physician-specific AI assistants trained on their historical data to answer patient inquiries." (p. 11 ✓) |
| arm_notes | null |
| ai_model | "physician-specific AI assistants" (p. 6 ✓) |
| ai_role | "other" [proposed: autonomous agent interacting with patients] (p. 2 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 42 result row(s) (20 reference-arm rows, 40 marked main). Quotes found: 137/142.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Consultation volume | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | Full sample |  | main | ✓ |  |  |  | 0.036** | 0.018 | ** | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | Full sample |  | robustness |  |  |  |  | 0.035* | 0.02 | * | Table 4, col Model 5, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | Full sample |  | robustness |  |  |  |  | 0.026* | 0.016 | * | Table 4, col Model 6, row Treat 3 Post |
| T1 | C |  | Consultation volume | Matched sample (PSM) |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | Matched sample (PSM) |  | main | ✓ |  |  |  | 0.138** | 0.056 | ** | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | C |  | Consultation volume | Look-ahead PSM (LA-PSM) matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Model 1, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | Look-ahead PSM (LA-PSM) matched sample |  | main | ✓ |  |  |  | 0.098** | 0.044 | ** | Table 4, col Model 1, row Treat 3 Post |
| T1 | C |  | Consultation volume | One-to-one matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Model 2, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | One-to-one matched sample |  | main | ✓ |  |  |  | 0.121* | 0.062 | * | Table 4, col Model 2, row Treat 3 Post |
| T1 | C |  | Consultation volume | Coarsened exact matching (CEM) sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Model 3, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | Coarsened exact matching (CEM) sample |  | main | ✓ |  |  |  | 0.054* | 0.029 | * | Table 4, col Model 3, row Treat 3 Post |
| T1 | C |  | Consultation volume | reputation interaction |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | T1 | C | Consultation volume | reputation interaction |  | main | ✓ |  |  |  | 0.072* | 0.039 | * | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | C |  | Consultation volume | knowledge breadth interaction |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | T1 | C | Consultation volume | knowledge breadth interaction |  | main | ✓ |  |  |  | 0.053** | 0.026 | ** | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | C |  | Consultation volume | male physicians |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender 5 1 Model 1, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | male physicians |  | main | ✓ |  |  |  | 0.036* | 0.02 | * | Table 6, col Gender 5 1 Model 1, row Treat 3 Post |
| T1 | C |  | Consultation volume | female physicians |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender 5 0 Model 2, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | female physicians |  | main | ✓ |  |  |  | 0.033 | 0.038 |  | Table 6, col Gender 5 0 Model 2, row Treat 3 Post |
| T1 | C |  | Consultation volume | gender interaction |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | T1 | C | Consultation volume | gender interaction |  | main | ✓ |  |  |  | 0.005 | 0.044 |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | C |  | Consultation volume | physicians in first-tier cities |  | reference | ✓ |  |  |  |  |  |  | Table 6, col City 5 1 Model 4, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | physicians in first-tier cities |  | main | ✓ |  |  |  | 0.006 | 0.021 |  | Table 6, col City 5 1 Model 4, row Treat 3 Post |
| T1 | C |  | Consultation volume | physicians in non-first-tier cities |  | reference | ✓ |  |  |  |  |  |  | Table 6, col City 5 0 Model 5, row Treat 3 Post |
| T1 | T1 | C | Consultation volume | physicians in non-first-tier cities |  | main | ✓ |  |  |  | 0.073** | 0.033 | ** | Table 6, col City 5 0 Model 5, row Treat 3 Post |
| T1 | C |  | Consultation volume | city tier interaction |  | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 6, row Treat 3 Post 3 City |
| T1 | T1 | C | Consultation volume | city tier interaction |  | main | ✓ |  |  |  | 0.076* | 0.039 | * | Table 6, col Model 6, row Treat 3 Post 3 City |
| T1 | C |  | Review volume | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Model 4, row Treat 3 Post |
| T1 | T1 | C | Review volume | Full sample |  | main | ✓ |  |  |  | 0.183*** | 0.015 | *** | Table 4, col Model 4, row Treat 3 Post |
| T2 | C2 |  | Consultation volume | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | T2 | C2 | Consultation volume | Full sample |  | main | ✓ |  |  |  | 0.054*** | 0.013 | *** | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | C2 |  | Consultation volume | Matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | T2 | C2 | Consultation volume | Matched sample |  | main | ✓ |  |  |  | 0.071** | 0.035 | ** | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | C2 |  | Consultation volume | High-risk full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | T2 | C2 | Consultation volume | High-risk full sample |  | main | ✓ |  |  |  | 0.046** | 0.019 | ** | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | C2 |  | Consultation volume | High-risk matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | T2 | C2 | Consultation volume | High-risk matched sample |  | main | ✓ |  |  |  | 0.100* | 0.051 | * | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | C2 |  | Consultation volume | Low-risk full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | T2 | C2 | Consultation volume | Low-risk full sample |  | main | ✓ |  |  |  | 0.061*** | 0.017 | *** | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | C2 |  | Consultation volume | Low-risk matched sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |
| T2 | T2 | C2 | Consultation volume | Low-risk matched sample |  | main | ✓ |  |  |  | 0.083* | 0.044 | * | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |

### Checks: 7 failing, 64 warnings

- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 1): "Physicians providing online consultations on a leading online healthcare platform in China"
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 11): "physicians across three high-risk specialties and three low-risk specialties"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 1): "Physicians providing online consultations on a leading online healthcare platform in China"
- **fail** `tasks[1].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 11): "physicians across three high-risk specialties and three low-risk specialties"
- **fail** `tasks[1].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 11): "physicians across three high-risk specialties and three low-risk specialties"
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
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 28468 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 11880 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 23540 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 16808 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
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
- …
