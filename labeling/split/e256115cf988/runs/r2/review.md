# Split extraction, a trial — Promotion or substitution? The effect of AI assistants on physician performance in online healthcare platforms (e256115cf988)

Four passes run 2026-11-02 06:35 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 146,694 input and 84,285 output tokens, about $1.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Providing online medical consultations (Primary sample) | Physicians on an online healthcare platform providing medical consultations in cardiology, cerebrovascular diseases, and malignant tumors. | 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors | p. 8 ✓ “We collected data from 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors.” |
| T2 | Providing online medical consultations (Expanded sample) | Physicians on an online healthcare platform providing medical consultations across three high-risk and three low-risk specialties. | 4,810 physicians across three high-risk specialties and three low-risk specialties | p. 11 ✓ “we collected data from 4,810 physicians across three high-risk specialties (cardiology, cerebrovascular diseases, and leukemia) and three low-risk specialties” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (Primary sample) | Without AI assistants | Physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors without AI assistants | 2926 | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” |
| T1 | T1 |  |  | Treatment group (Primary sample) | Equipped with AI assistants trained on the physician's historical data | Physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors equipped with AI assistants | 742 | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” | p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” |
| T2 | T2 | yes | no_ai_concurrent | Control group (Expanded sample) | Without AI assistants | Physicians across three high-risk and three low-risk specialties without AI assistants |  |  | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” |
| T3 | T2 |  |  | Treatment group (Expanded sample) | Equipped with AI assistants | Physicians across three high-risk and three low-risk specialties equipped with AI assistants |  |  | p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Monthly consultation volume | Log-transformed number of online consultation orders | up | performance | output_count | productivity_time | worker | Platform records | p. 8 ✓ “The dependent variable Con Vol i;t represents the monthly consultation volume of a physician (Ren et al., 2024).” |
| O2 | Monthly review volume | Log-transformed number of reviews | up | performance | output_count | productivity_time | worker | Platform records | p. 13 ✓ “Fourth, we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample | Post-introduction | ai_vs_no_ai | itt | Table 2, Table 4 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at Post-introduction. | p. 10 ✓ “Table 2 presents estimation results examining the effect of the introduction of AI assistants on physician consultation volume.” |
| E2 | T1 | T1 vs C | O1 | Matched samples | Post-introduction | ai_vs_no_ai | itt | Table 2 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the matched samples, at Post-introduction. | p. 10 ✓ “Model 2 presents the results of the PSM-DID model, which is consistent with the previous results.” |
| E3 | T2 | T3 vs T2 | O1 | Full expanded sample | Post-introduction | ai_vs_no_ai | itt | Table 3 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the full expanded sample, at Post-introduction. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E4 | T2 | T3 vs T2 | O1 | Matched expanded sample | Post-introduction | ai_vs_no_ai | itt | Table 3 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the matched expanded sample, at Post-introduction. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E5 | T2 | T3 vs T2 | O1 | High-risk full samples | Post-introduction | ai_vs_no_ai | itt | Table 3 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the high-risk full samples, at Post-introduction. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E6 | T2 | T3 vs T2 | O1 | High-risk matched samples | Post-introduction | ai_vs_no_ai | itt | Table 3 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the high-risk matched samples, at Post-introduction. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E7 | T2 | T3 vs T2 | O1 | Low-risk full samples | Post-introduction | ai_vs_no_ai | itt | Table 3 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the low-risk full samples, at Post-introduction. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E8 | T2 | T3 vs T2 | O1 | Low-risk matched samples | Post-introduction | ai_vs_no_ai | itt | Table 3 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the low-risk matched samples, at Post-introduction. | p. 11 ✓ “We re-estimated the DID and PSM-DID models using the full expanded sample as well as subsamples grouped by disease risk.” |
| E9 | T1 | T1 vs C | O1 | Look-ahead PSM matched sample | Post-introduction | ai_vs_no_ai | itt | Table 4 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Look-ahead PSM matched sample, at Post-introduction. | p. 12 ✓ “First, to address potential self-selection arising from both the platform’s assignment criteria and physicians’ consent, we conducted a look-ahead PSM (LA-PSM) analysis.” |
| E10 | T1 | T1 vs C | O2 | Full sample | Post-introduction | ai_vs_no_ai | itt | Table 4 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly review volume, for the full sample, at Post-introduction. | p. 13 ✓ “Fourth, we used the monthly review volume of physicians (RevVol) as an alternative measure of performance.” |
| E11 | T1 | T1 vs C | O1 | One-to-one matched sample | Post-introduction | ai_vs_no_ai | itt | Table 4 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the One-to-one matched sample, at Post-introduction. | p. 13 ✓ “Second, to verify that the results are not driven by a specific matching strategy, we re-estimated the model using one-to-one nearest neighbor PSM matching.” |
| E12 | T1 | T1 vs C | O1 | CEM matched sample | Post-introduction | ai_vs_no_ai | itt | Table 4 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the CEM matched sample, at Post-introduction. | p. 13 ✓ “Third, we used the coarsened exact matching (CEM) method to match physician samples and re-estimated the treatment effect.” |
| E13 | T1 | T1 vs C | O1 | Full sample (Reputation interaction) | Post-introduction | interaction | itt | Table 5 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (Reputation interaction), at Post-introduction. | p. 13 ✓ “Model 1 in Table 5 examines the moderating effect of physician reputation.” |
| E14 | T1 | T1 vs C | O1 | Full sample (Knowledge Breadth interaction) | Post-introduction | interaction | itt | Table 5 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (Knowledge Breadth interaction), at Post-introduction. | p. 13 ✓ “Model 2 in Table 5 adds the moderating effect of physician knowledge breadth.” |
| E15 | T1 | T1 vs C | O1 | Male physicians | Post-introduction | ai_vs_no_ai | itt | Table 6 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for male physicians, at Post-introduction. | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians” |
| E16 | T1 | T1 vs C | O1 | Female physicians | Post-introduction | ai_vs_no_ai | itt | Table 6 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for female physicians, at Post-introduction. | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians” |
| E17 | T1 | T1 vs C | O1 | Full sample (Gender interaction) | Post-introduction | interaction | itt | Table 6 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (Gender interaction), at Post-introduction. | p. 13 ✓ “the interaction term between the introduction of AI assistants and gender is statistically insignificant” |
| E18 | T1 | T1 vs C | O1 | Physicians in first-tier cities | Post-introduction | ai_vs_no_ai | itt | Table 6 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for physicians in first-tier cities, at Post-introduction. | p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities” |
| E19 | T1 | T1 vs C | O1 | Physicians in non-first-tier cities | Post-introduction | ai_vs_no_ai | itt | Table 6 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for physicians in non-first-tier cities, at Post-introduction. | p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities” |
| E20 | T1 | T1 vs C | O1 | Full sample (City interaction) | Post-introduction | interaction | itt | Table 6 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (City interaction), at Post-introduction. | p. 13 ✓ “The statistically significant interaction term (β 5 � 0.076, p < 0.1) further confirms that the positive effect of AI assistants on consultation volume is concentrated among physicians practicing in non-first-tier cities” |
| E21 | T1 | T1 vs C | O1 | Control group (fake treatment assignment) | Post-introduction | ai_vs_no_ai | itt | Table A7 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Control group (fake treatment assignment), at Post-introduction. | p. 12 ✓ “First, to examine whether the results were driven by treatment group assignment, we randomly assigned half of the control physicians to a fake treatment group and re-estimated the DID model” |
| E22 | T1 | T1 vs C | O1 | Full sample | September (placebo period) | ai_vs_no_ai | itt | Table A7 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at September (placebo period). | p. 12 ✓ “Second, to rule out spurious time trends, we defined three fake treatment periods before the actual introduction of the AI assistant feature and repeated the analysis” |
| E23 | T1 | T1 vs C | O1 | Full sample | October (placebo period) | ai_vs_no_ai | itt | Table A7 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at October (placebo period). | p. 12 ✓ “Second, to rule out spurious time trends, we defined three fake treatment periods before the actual introduction of the AI assistant feature and repeated the analysis” |
| E24 | T1 | T1 vs C | O1 | Full sample | November (placebo period) | ai_vs_no_ai | itt | Table A7 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at November (placebo period). | p. 12 ✓ “Second, to rule out spurious time trends, we defined three fake treatment periods before the actual introduction of the AI assistant feature and repeated the analysis” |
| E25 | T1 | T1 vs C | O1 | Full sample | Relative to introduction (event study) | ai_vs_no_ai | itt | Figure 4 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at Relative to introduction (event study). | p. 11 ✓ “The results of the parallel trend test are shown in Figure 4(a) and 4(b).” |
| E26 | T1 | T1 vs C | O1 | Matched samples | Relative to introduction (event study) | ai_vs_no_ai | itt | Figure 4 | In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the matched samples, at Relative to introduction (event study). | p. 11 ✓ “The results of the parallel trend test are shown in Figure 4(a) and 4(b).” |
| E27 | T2 | T3 vs T2 | O1 | Matched expanded sample | Relative to introduction (event study) | ai_vs_no_ai | itt | Figure A1 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the matched expanded sample, at Relative to introduction (event study). | p. 20 ✓ “The results of the parallel trend test, shown in Figure A1, indicate that there was no significant difference in the number of online consultations between the treatment and control groups before the introduction of AI assistants.” |
| E28 | T2 | T3 vs T2 | O1 | High-risk matched samples | Relative to introduction (event study) | ai_vs_no_ai | itt | Figure A2 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the high-risk matched samples, at Relative to introduction (event study). | p. 21 ✓ “As shown in Figure A2, the samples from both subgroups passed the parallel trend test.” |
| E29 | T2 | T3 vs T2 | O1 | Low-risk matched samples | Relative to introduction (event study) | ai_vs_no_ai | itt | Figure A2 | In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the low-risk matched samples, at Relative to introduction (event study). | p. 21 ✓ “As shown in Figure A2, the samples from both subgroups passed the parallel trend test.” |

## b. The exhibits as printed

### Table 1 (p. 9) — Variable description and descriptive statistics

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

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table 2 (p. 11) — Regression results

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

### Table 3 (p. 12) — Regression results of expanded sample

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

### Table 4 (p. 14) — Regression results of robustness tests

Cells found on the page: 44/44 (table_cells).

| Variables | ConVol a LA-PSM Model 1 | RevVol a Alternative dependent variable Model 2 | ConVol a One-to-one matching Model 3 | ConVol a CEM Model 4 | ConVol a Hospital-time FE Model 5 | Negative binomial regression Model 6 |
|---|---|---|---|---|---|---|
| Treat 3 Post | 0.098** | 0.121* | 0.054* | 0.183*** | 0.035* | 0.026* |
| Treat 3 Post (SE) | (0.044) | (0.062) | (0.029) | (0.015) | (0.020) | (0.016) |
| Constant | 2.757** | 3.238*** | 1.377 | 1.757*** | 2.541*** | 4.608*** |
| Constant (SE) | (1.231) | (1.245) | (1.669) | (0.228) | (0.516) | (0.512) |
| Control Variables b | Yes | Yes | Yes | Yes | Yes | Yes |
| Physician FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes | Yes | Yes | Yes |
| Hospital-Time FE | No | No | No | No | Yes | No |
| R-squared | 0.856 | 0.873 | 0.846 | 0.513 | 0.859 |  |
| F | 3.11 | 1.65 | 1.61 | 42.89 | 4.10 |  |
| Wald χ 2 |  |  |  |  |  | 1.0e+07 |
| Observations | 8,294 | 8,668 | 14,366 | 40,348 | 36,157 | 40,348 |

*Notes:* Note(s): a Natural logarithmic transformation applied, b Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

### Table 5 (p. 15) — Regression results of moderating effects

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

### Table 6 (p. 16) — Regression results of heterogeneity analysis

Cells found on the page: 60/60 (table_cells).

| Variables | Gender = 1 model 1 | Gender = 0 Model 2 | Model 3 | City = 1 Model 4 | City = 0 Model 5 | Model 6 |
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

### Table A1 (p. 19) — Correlation matrix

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

### Table A2 (p. 20) — Summary statistics of treatment and control groups before and after PSM

Cells found on the page: 60/60 (table_cells).

| Variables | Mean Treated | Mean Control | % Bias | t-test t | t-test p > t |
|---|---|---|---|---|---|
| Gender U | 0.736 | 0.698 | 8.4 | 2.03 | 0.043 |
| Gender M | 0.737 | 0.734 | 0.5 | 0.09 | 0.926 |
| Reputation U | 4.341 | 3.813 | 109 | 28.03 | 0.000 |
| Reputation M | 4.292 | 4.329 | 7.6 | 1.30 | 0.194 |
| HosLevel U | 0.933 | 0.959 | 11.7 | 3.06 | 0.002 |
| HosLevel M | 0.945 | 0.948 | 1.4 | 0.26 | 0.793 |
| CliTitle U | 3.476 | 3.321 | 21.3 | 5.01 | 0.000 |
| CliTitle M | 3.470 | 3.506 | 4.9 | 0.96 | 0.335 |
| AcaTitle U | 1.895 | 1.539 | 20.6 | 5.02 | 0.000 |
| AcaTitle M | 1.859 | 1.888 | 1.7 | 0.31 | 0.756 |
| CumCon a U | 8.874 | 7.587 | 106.7 | 24.63 | 0.000 |
| CumCon a M | 8.775 | 8.683 | 7.6 | 1.68 | 0.093 |
| CumRev a U | 5.877 | 4.115 | 103.4 | 23.37 | 0.000 |
| CumRev a M | 5.771 | 5.680 | 5.3 | 1.08 | 0.279 |
| CumArt a U | 4.122 | 2.026 | 128.8 | 31.76 | 0.000 |
| CumArt a M | 3.886 | 3.839 | 2.9 | 0.59 | 0.553 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A3 (p. 20) — Variable descriptive statistics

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

### Table A4 (p. 21) — Summary statistics of treatment and control groups before and after PSM

Cells found on the page: 60/60 (table_cells).

| Variables | Mean Treated | Mean Control | % Bias | t-test t | t-test p > t |
|---|---|---|---|---|---|
| Gender U | 0.580 | 0.520 | 12.1 | 4.05 | 0.000 |
| Gender M | 0.541 | 0.552 | 2.2 | 0.29 | 0.772 |
| Reputation U | 3.731 | 3.506 | 57.2 | 20.09 | 0.000 |
| Reputation M | 3.690 | 3.672 | 4.5 | 0.59 | 0.558 |
| HosLevel U | 0.935 | 0.933 | 0.9 | 0.29 | 0.772 |
| HosLevel M | 0.954 | 0.937 | 6.8 | 0.99 | 0.323 |
| CliTitle U | 3.433 | 3.220 | 27.2 | 8.97 | 0.000 |
| CliTitle M | 3.388 | 3.451 | 8.1 | 1.14 | 0.254 |
| AcaTitle U | 1.669 | 1.153 | 30.4 | 10.27 | 0.000 |
| AcaTitle M | 1.579 | 1.567 | 0.7 | 0.09 | 0.930 |
| CumCon a U | 8.379 | 6.425 | 196.4 | 62.09 | 0.000 |
| CumCon a M | 7.757 | 7.819 | 6.2 | 1.53 | 0.126 |
| CumRev a U | 4.660 | 2.877 | 108.4 | 36.63 | 0.000 |
| CumRev a M | 4.155 | 4.247 | 5.6 | 0.83 | 0.406 |
| CumArt a U | 2.434 | 1.344 | 74.0 | 25.35 | 0.000 |
| CumArt a M | 1.969 | 2.128 | 10.8 | 1.43 | 0.154 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A5 (p. 22) — Summary statistics of treatment and control groups before and after PSM (high-risk)

Cells found on the page: 60/60 (table_cells).

| Variables | Mean Treated | Mean Control | % Bias | t-test t | t-test p > t |
|---|---|---|---|---|---|
| Gender U | 0.756 | 0.678 | 17.5 | 3.72 | 0.000 |
| Gender M | 0.723 | 0.671 | 11.5 | 1.01 | 0.311 |
| Reputation U | 3.797 | 3.542 | 64.5 | 15.10 | 0.000 |
| Reputation M | 3.760 | 3.712 | 12.2 | 1.02 | 0.310 |
| HosLevel U | 0.964 | 0.953 | 9.8 | 2.03 | 0.042 |
| HosLevel M | 0.984 | 0.979 | 2.0 | 0.29 | 0.775 |
| CliTitle U | 3.536 | 3.309 | 30.2 | 6.39 | 0.000 |
| CliTitle M | 3.527 | 3.521 | 0.9 | 0.09 | 0.930 |
| AcaTitle U | 1.988 | 1.375 | 35.3 | 7.69 | 0.000 |
| AcaTitle M | 1.875 | 1.890 | 0.9 | 0.08 | 0.938 |
| CumCon a U | 8.275 | 6.392 | 190.1 | 37.73 | 0.000 |
| CumCon a M | 7.723 | 7.801 | 7.9 | 1.43 | 0.152 |
| CumRev a U | 4.900 | 3.061 | 114.2 | 24.96 | 0.000 |
| CumRev a M | 4.382 | 4.511 | 8.0 | 0.80 | 0.426 |
| CumArt a U | 2.550 | 1.480 | 72.1 | 15.98 | 0.000 |
| CumArt a M | 2.280 | 2.092 | 12.7 | 1.13 | 0.259 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A6 (p. 22) — Summary statistics of treatment and control groups before and after PSM (low-risk)

Cells found on the page: 60/60 (table_cells).

| Variables | Mean Treated | Mean Control | % Bias | t-test t | t-test p > t |
|---|---|---|---|---|---|
| Gender U | 0.469 | 0.371 | 20.0 | 5.08 | 0.000 |
| Gender M | 0.404 | 0.377 | 5.5 | 0.57 | 0.567 |
| Reputation U | 3.690 | 3.472 | 55.8 | 14.55 | 0.000 |
| Reputation M | 3.637 | 3.652 | 3.8 | 0.37 | 0.710 |
| HosLevel U | 0.918 | 0.924 | 2.4 | 0.60 | 0.550 |
| HosLevel M | 0.938 | 0.916 | 7.9 | 0.85 | 0.397 |
| CliTitle U | 3.369 | 3.135 | 29.0 | 7.28 | 0.000 |
| CliTitle M | 3.371 | 3.346 | 3.1 | 0.34 | 0.735 |
| AcaTitle U | 1.468 | 0.945 | 32.1 | 8.21 | 0.000 |
| AcaTitle M | 1.313 | 1.251 | 3.8 | 0.37 | 0.709 |
| CumCon a U | 8.444 | 6.456 | 200.5 | 48.95 | 0.000 |
| CumCon a M | 7.761 | 7.830 | 6.9 | 1.34 | 0.181 |
| CumRev a U | 4.509 | 2.705 | 109.2 | 27.90 | 0.000 |
| CumRev a M | 3.940 | 4.101 | 9.7 | 1.18 | 0.240 |
| CumArt a U | 2.361 | 1.216 | 78.9 | 20.39 | 0.000 |
| CumArt a M | 1.921 | 2.021 | 6.9 | 0.70 | 0.485 |

*Notes:* Note(s): a Natural logarithmic transformation applied Source(s): Authors’ own work

### Table A7 (p. 24) — Regression results of placebo treatment tests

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

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

### Table A8 (p. 24) — Regression results of alternative explanation for service capacity

Cells found on the page: 21/21 (table_cells).

| Variables | Model 1 |
|---|---|
| Reputation_dummy 3 D t = -5 | 0.018 |
| Reputation_dummy 3 D t = -5 (SE) | (0.029) |
| Reputation_dummy 3 D t = -4 | 0.013 |
| Reputation_dummy 3 D t = -4 (SE) | (0.026) |
| Reputation_dummy 3 D t = -3 | 0.035 |
| Reputation_dummy 3 D t = -3 (SE) | (0.025) |
| Reputation_dummy 3 D t = -2 | 0.018 |
| Reputation_dummy 3 D t = -2 (SE) | (0.022) |
| Constant | 3.926*** |
| Constant (SE) | (0.847) |
| Control Variables a | Yes |
| Physician FE | Yes |
| Time FE | Yes |
| R-squared | 0.874 |
| F | 2.57 |
| Observations | 18,340 |

*Notes:* Note(s): a Control variables include HosLevel, CliTitle, AcaTitle, CumCon, CumRev, and CumArt. Robust standard errors in parentheses. ***p < 0.01, **p < 0.05, *p < 0.1 Source(s): Authors’ own work

### Figure 1 (p. 6) — Research framework

Flowchart with no numbers indicating empirical effect or arm sizes.

### Figure 2 (p. 7) — Research context

A figure showing platform interface, missing empirical result numbers.

### Figure 3 (p. 8) — AI assistant service case

A diagram describing the generation and synthesis process without numerical outcome values.

### Figure 4 (p. 12) — Results of parallel trends test

A figure representing parallel trends, but numerical estimates are not explicitly extracted in the available text layer for transcription.

### Figure A1 (p. 21) — Results of parallel trends test

A figure showing parallel trends test results with empty numeric transcripts.

### Figure A2 (p. 23) — Results of parallel trends test

A figure showing parallel trends test results with empty numeric transcripts.

### Numbers stated in the text

- p. 1 ✓ “The global AI healthcare market is projected to reach US$868 billion by 2030 (PwC, 2025).” — market forecast
- p. 3 ✓ “For instance, physicians assisted by AI outscored unassisted peers by 6.5% in complex reasoning tasks (Goh et al., 2025)...” — AI effect on reasoning
- p. 3 ✓ “...AI-based clinical decision support systems reduced diagnostic errors by 16% and treatment errors by 13% (Korom et al., 2025).” — AI effect on errors
- p. 6 ✓ “By the end of 2024, more than 280,000 physicians from public hospitals had registered on the platform and served more than 91 million patients.” — Platform size
- p. 8 ✓ “We collected data from 3,668 physicians specializing in cardiology, cerebrovascular diseases, and malignant tumors.” — Study sample size
- p. 8 ✓ “...cardiovascular and cerebrovascular patients numbering 330 million, and more than 4.5 million new cancer cases recorded annually in recent years (Han et al., 2024).” — Disease prevalence
- p. 8 ✓ “Among these physicians, 742 were equipped with AI assistants following the introduction of the feature, while 2,926 physicians were not.” — Treatment and control group sizes
- p. 8 ✓ “We constructed a panel dataset with 40,348 samples to depict the status of physicians in each month.” — Dataset size
- p. 9 ✓ “The average log-transformed monthly online consultation orders per physician was 3.864.” — Outcome baseline
- p. 9 ✓ “The treatment indicator shows that about 20.2% of physicians belonged to the treatment group.” — Treatment group proportion
- p. 9 ✓ “Physicians’ average recommendation score was 3.919, and the average knowledge breadth was 1.669.” — Sample characteristics
- p. 10 ✓ “After matching, 587 treatment physicians and 968 control physicians remained.” — Matched sample sizes
- p. 10 ✓ “As shown in Model 1, the coefficient of the interaction term is positive and statistically significant, indicating that introducing AI assistants leads to an increase in consultation volume (β 5 0.036, p < 0.05).” — Effect of AI
- p. 10 ✓ “Specifically, physicians with AI assistants experience a 3.6% increase in consultation volume compared to those without one after the feature was introduced.” — Main effect of AI
- p. 10 ✓ “The estimated effect remains significantly positive with a larger magnitude (β 5 0.138, p < 0.05).” — Effect of AI
- p. 11 ✓ “Specifically, we collected data from 4,810 physicians across three high-risk specialties (cardiology, cerebrovascular diseases, and leukemia) and three low-risk specialties (gynecological diseases, anemia, and tuberculosis), comprising 2,156 and 2,654 physicians, respectively.” — Expanded sample size
- p. 11 ✓ “Within our sample, 685 high-risk physicians and 1,091 low-risk physicians received the AI assistant feature and constituted the treatment group.” — Expanded sample arms
- p. 13 ✓ “AI assistants after June 2025 as the new control group (1,524 physicians) and matched them to the original treatment group using PSM to re-estimate the treatment effect” — LA-PSM sample
- p. 13 ✓ “The coefficient for Treat 3 Post 3 Reputation is significantly negative (β 5  0.072, p < 0.1), indicating that the positive effect of AI assistants on consultation volume is attenuated for physicians with higher reputation.” — Moderation effect of reputation
- p. 13 ✓ “The coefficient for the interaction term Treat 3 Post 3 KnowBreadth is significantly negative (β 5  0.053, p < 0.05), indicating that the positive impact weakens as physician knowledge breadth increases.” — Moderation effect of knowledge breadth
- p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians, the interaction term between the introduction of AI assistants and gender is statistically insignificant (β 5 0.005, p > 0.1).” — Interaction effect of gender
- p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities (β 5 0.073, p < 0.05) but not for those in first-tier cities.” — Subsample effect on city tier
- p. 13 ✓ “The statistically significant interaction term (β 5  0.076, p < 0.1) further confirms that the positive effect of AI assistants on consultation volume is concentrated among physicians practicing in non-first-tier cities.” — Interaction effect of city tier
- p. 20 ✓ “We performed PSM on all physicians, obtaining a matched sample of 622 physicians (303 in the treatment group and 319 in the control group).” — Matched expanded sample size
- p. 21 ✓ “Next, we estimated the effects on 2,156 physicians specializing in high-risk diseases and 2,654 physicians specializing in low-risk diseases, respectively.” — Subgroup sizes
- p. 21 ✓ “After PSM, the high-risk group retained 301 physicians (155 in the treatment group and 146 in the control group), and the low-risk group retained 362 physicians (171 in the treatment group and 191 in the control group).” — Matched subgroup sizes

## c. The estimates mapped to the estimands

### E1 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, col Full samples Model 1, row Treat 3 Post | Difference-in-differences with control variables, physician FE, and time FE |  |  |  |  |  |  | 40348 | 0.036** | 0.036 | difference_in_differences |  | 0.018 |  |  | ** |  |  | p. 11 ✗ “0.036**” | p. 10 ✓ “As shown in Model 1, the coefficient of the interaction term is positive and statistically significant, indicating that introducing AI assistants leads to an increase in consultation volume (β 5 0.036, p < 0.05” |
| est_2 | robustness | Table 4, col ConVol a Hospital-time FE Model 5, row Treat 3 Post | Difference-in-differences with hospital-time fixed effects |  |  |  |  |  |  | 36157 | 0.035* | 0.035 | difference_in_differences |  | 0.02 |  |  | * |  |  | p. 14 ✗ “0.035*” |  |
| est_3 | robustness | Table 4, col Negative binomial regression Model 6, row Treat 3 Post | Negative binomial regression |  |  |  |  |  |  | 40348 | 0.026* | 0.026 | difference_in_differences |  | 0.016 |  |  | * |  |  | p. 14 ✗ “0.026*” |  |

*Why est_1 is the main estimate:* Primary baseline finding highlighted in the text to demonstrate the overall impact of AI assistants.

### E2 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the matched samples, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 2, col Matched samples Model 2, row Treat 3 Post | Difference-in-differences on PSM matched samples |  |  |  |  |  |  | 17105 | 0.138** | 0.138 | difference_in_differences |  | 0.056 |  |  | ** |  |  | p. 11 ✗ “0.138**” | p. 10 ✓ “The estimated effect remains significantly positive with a larger magnitude (β 5 0.138, p < 0.05” |

*Why est_4 is the main estimate:* Primary estimate of the treatment effect on the main matched sample to address selection bias.

### E3 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the full expanded sample, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, col Full samples Model 1, row Treat 3 Post | Difference-in-differences on full expanded samples |  |  |  |  |  |  | 76960 | 0.054*** | 0.054 | difference_in_differences |  | 0.013 |  |  | *** |  |  | p. 12 ✗ “0.054***” |  |

*Why est_5 is the main estimate:* Primary estimate to test generalizability using the full expanded sample across low- and high-risk specialties.

### E4 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the matched expanded sample, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, col Matched samples Model 2, row Treat 3 Post | Difference-in-differences on matched expanded samples |  |  |  |  |  |  | 9952 | 0.071** | 0.071 | difference_in_differences |  | 0.035 |  |  | ** |  |  | p. 12 ✗ “0.071**” |  |

*Why est_6 is the main estimate:* Primary estimate of the effect on the matched expanded sample.

### E5 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the high-risk full samples, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, col High-risk full samples Model 3, row Treat 3 Post | Difference-in-differences on high-risk full samples |  |  |  |  |  |  | 34496 | 0.046** | 0.046 | difference_in_differences |  | 0.019 |  |  | ** |  |  | p. 12 ✗ “0.046**” |  |

*Why est_7 is the main estimate:* Primary estimate of the effect on the high-risk subgroup of the expanded full sample.

### E6 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the high-risk matched samples, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, col High-risk matched samples Model 4, row Treat 3 Post | Difference-in-differences on high-risk matched samples |  |  |  |  |  |  | 4816 | 0.100* | 0.1 | difference_in_differences |  | 0.051 |  |  | * |  |  | p. 12 ✗ “0.100*” |  |

*Why est_8 is the main estimate:* Primary estimate of the effect on the high-risk matched subgroup of the expanded sample.

### E7 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the low-risk full samples, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 3, col Low-risk full samples Model 5, row Treat 3 Post | Difference-in-differences on low-risk full samples |  |  |  |  |  |  | 42464 | 0.061*** | 0.061 | difference_in_differences |  | 0.017 |  |  | *** |  |  | p. 12 ✗ “0.061***” |  |

*Why est_9 is the main estimate:* Primary estimate of the effect on the low-risk subgroup of the expanded full sample.

### E8 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the low-risk matched samples, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post | Difference-in-differences on low-risk matched samples |  |  |  |  |  |  | 5792 | 0.083* | 0.083 | difference_in_differences |  | 0.044 |  |  | * |  |  | p. 12 ✗ “0.083*” |  |

*Why est_10 is the main estimate:* Primary estimate of the effect on the low-risk matched subgroup of the expanded sample.

### E9 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Look-ahead PSM matched sample, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post | Difference-in-differences with Look-ahead PSM matching |  |  |  |  |  |  | 8294 | 0.098** | 0.098 | difference_in_differences |  | 0.044 |  |  | ** |  |  | p. 14 ✗ “0.098**” |  |

*Why est_11 is the main estimate:* Robustness check utilizing LA-PSM to rule out self-selection bias.

### E10 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly review volume, for the full sample, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post | Difference-in-differences using monthly review volume |  |  |  |  |  |  | 8668 | 0.121* | 0.121 | difference_in_differences |  | 0.062 |  |  | * |  |  | p. 14 ✗ “0.121*” |  |

*Why est_12 is the main estimate:* Robustness check replacing the primary outcome with review volume.

### E11 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the One-to-one matched sample, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post | Difference-in-differences with one-to-one matching |  |  |  |  |  |  | 14366 | 0.054* | 0.054 | difference_in_differences |  | 0.029 |  |  | * |  |  | p. 14 ✗ “0.054*” |  |

*Why est_13 is the main estimate:* Robustness check utilizing one-to-one PSM.

### E12 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the CEM matched sample, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 4, col ConVol a CEM Model 4, row Treat 3 Post | Difference-in-differences with CEM matched sample |  |  |  |  |  |  | 40348 | 0.183*** | 0.183 | difference_in_differences |  | 0.015 |  |  | *** |  |  | p. 14 ✗ “0.183***” |  |

*Why est_14 is the main estimate:* Robustness check substituting PSM with CEM.

### E13 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (Reputation interaction), at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 5, col Model 1, row Treat 3 Post 3 Reputation | Difference-in-differences interaction with Reputation |  |  |  |  |  |  | 40348 | 0.072* | 0.072 | interaction |  | 0.039 |  |  | * |  |  | p. 15 ✗ “0.072*” | p. 13 ✓ “The coefficient for Treat 3 Post 3 Reputation is significantly negative (β 5  0.072, p < 0.1), indicating that the positive effect of AI assistants on consultation volume is attenuated for physicians with higher reputation.” |

*Why est_15 is the main estimate:* Main estimate for the moderating effect of physician reputation.

### E14 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (Knowledge Breadth interaction), at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth | Difference-in-differences interaction with KnowBreadth |  |  |  |  |  |  | 40348 | 0.053** | 0.053 | interaction |  | 0.026 |  |  | ** |  |  | p. 15 ✗ “0.053**” | p. 13 ✓ “The coefficient for the interaction term Treat 3 Post 3 KnowBreadth is significantly negative (β 5  0.053, p < 0.05), indicating that the positive impact weakens as physician knowledge breadth increases.” |

*Why est_16 is the main estimate:* Main estimate for the moderating effect of physician knowledge breadth.

### E15 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for male physicians, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 6, col Gender = 1 model 1, row Treat 3 Post | Difference-in-differences on male physicians |  |  |  |  |  |  | 28468 | 0.036* | 0.036 | difference_in_differences |  | 0.02 |  |  | * |  |  | p. 16 ✗ “0.036*” |  |

*Why est_17 is the main estimate:* Primary estimate of the effect within the male physicians subgroup.

### E16 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for female physicians, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 6, col Gender = 0 Model 2, row Treat 3 Post | Difference-in-differences on female physicians |  |  |  |  |  |  | 11880 | 0.033 | 0.033 | difference_in_differences |  | 0.038 |  |  |  |  |  | p. 16 ✗ “0.033” |  |

*Why est_18 is the main estimate:* Primary estimate of the effect within the female physicians subgroup.

### E17 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (Gender interaction), at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 6, col Model 3, row Treat 3 Post 3 Gender | Difference-in-differences interaction with Gender |  |  |  |  |  |  | 40348 | 0.005 | 0.005 | interaction |  | 0.044 |  |  |  |  |  | p. 16 ✗ “0.005” | p. 13 ✓ “The results of Models 1 to 3 in Table 6 show that while the subsample regressions suggest no significant impact on female physicians, the interaction term between the introduction of AI assistants and gender is statistically insignificant (β 5 0.005, p > 0.1).” |

*Why est_19 is the main estimate:* Estimate establishing the lack of significance for gender differences.

### E18 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for physicians in first-tier cities, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 6, col City = 1 Model 4, row Treat 3 Post | Difference-in-differences on physicians in first-tier cities |  |  |  |  |  |  | 23540 | 0.006 | 0.006 | difference_in_differences |  | 0.021 |  |  |  |  |  | p. 16 ✗ “0.006” |  |

*Why est_20 is the main estimate:* Primary estimate of the effect within first-tier cities.

### E19 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for physicians in non-first-tier cities, at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 6, col City = 0 Model 5, row Treat 3 Post | Difference-in-differences on physicians in non-first-tier cities |  |  |  |  |  |  | 16808 | 0.073** | 0.073 | difference_in_differences |  | 0.033 |  |  | ** |  |  | p. 16 ✗ “0.073**” | p. 13 ✓ “The results of Models 4 to 6 in Table 6 show that the effect of AI assistants is significant for physicians in non-first-tier cities (β 5 0.073, p < 0.05) but not for those in first-tier cities.” |

*Why est_21 is the main estimate:* Primary estimate of the effect within non-first-tier cities.

### E20 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Full sample (City interaction), at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 6, col Model 6, row Treat 3 Post 3 City | Difference-in-differences interaction with City |  |  |  |  |  |  | 40348 | 0.076* | 0.076 | interaction |  | 0.039 |  |  | * |  |  | p. 16 ✗ “0.076*” | p. 13 ✓ “The statistically significant interaction term (β 5  0.076, p < 0.1) further confirms that the positive effect of AI assistants on consultation volume is concentrated among physicians practicing in non-first-tier cities.” |

*Why est_22 is the main estimate:* Estimate demonstrating the interaction difference based on city tier.

### E21 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the Control group (fake treatment assignment), at Post-introduction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table A7, col “Fake” treatment group Model 1, row Treat 3 Post | Placebo group assignment |  |  |  |  |  |  | 10648 | 0.047 | 0.047 | difference_in_differences |  | 0.058 |  |  |  |  |  | p. 24 ✗ “0.047” |  |

*Why est_23 is the main estimate:* Robustness check with a placebo treatment assignment.

### E22 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at September (placebo period).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table A7, col September Model 2, row Treat 3 Post | Placebo test using September as treatment period |  |  |  |  |  |  | 7775 | 0.068 | 0.068 | difference_in_differences |  | 0.089 |  |  |  |  |  | p. 24 ✗ “0.068” |  |

*Why est_24 is the main estimate:* Robustness check with a placebo period assignment.

### E23 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at October (placebo period).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table A7, col October Model 3, row Treat 3 Post | Placebo test using October as treatment period |  |  |  |  |  |  | 7775 | 0.062 | 0.062 | difference_in_differences |  | 0.081 |  |  |  |  |  | p. 24 ✗ “0.062” |  |

*Why est_25 is the main estimate:* Robustness check with a placebo period assignment.

### E24 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at November (placebo period).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table A7, col November Model 4, row Treat 3 Post | Placebo test using November as treatment period |  |  |  |  |  |  | 7775 | 0.008 | 0.008 | difference_in_differences |  | 0.079 |  |  |  |  |  | p. 24 ✗ “0.008” |  |

*Why est_26 is the main estimate:* Robustness check with a placebo period assignment.

### E25 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the full sample, at Relative to introduction (event study).

*No estimate mapped.*

### E26 — In providing online medical consultations (Primary sample), Treatment group (Primary sample) versus Control group (Primary sample) on Monthly consultation volume, for the matched samples, at Relative to introduction (event study).

*No estimate mapped.*

### E27 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the matched expanded sample, at Relative to introduction (event study).

*No estimate mapped.*

### E28 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the high-risk matched samples, at Relative to introduction (event study).

*No estimate mapped.*

### E29 — In providing online medical consultations (Expanded sample), Treatment group (Expanded sample) versus Control group (Expanded sample) on Monthly consultation volume, for the low-risk matched samples, at Relative to introduction (event study).

*No estimate mapped.*

### Estimands without a number

- E25: The event study graph in Figure 4 lacks explicit numerical values in the text layer for extraction.
- E26: The event study graph in Figure 4 lacks explicit numerical values in the text layer for extraction.
- E27: The parallel trends graph in Figure A1 lacks explicit numerical values in the text layer for extraction.
- E28: The event study graph in Figure A2 lacks explicit numerical values in the text layer for extraction.
- E29: The event study graph in Figure A2 lacks explicit numerical values in the text layer for extraction.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Model 1, row 'Treat 3 Post': The main effect of the treatment when reputation equals zero, which falls out of range of the moderation interpretation.
- Table 5, Model 2, row 'Treat 3 Post': The main effect of the treatment when knowledge breadth equals zero.
- Table 6, Model 3, row 'Treat 3 Post': The main effect of the treatment for the baseline group (female physicians) within the gender interaction model.
- Table 6, Model 6, row 'Treat 3 Post': The main effect of the treatment for the baseline group (non-first-tier cities) within the city interaction model.
- Table A8, Model 1, all 'Reputation_dummy 3 D t' rows: The differences in consultation volume growth trends between high-reputation and low-reputation physicians prior to introduction.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 8 ✓) |
| research_design | "observational" [proposed: difference-in-differences] (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["online_platform_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 8 |
| period_end_year | 2026 (p. 11 ✓) |
| period_end_month | 1 |
| sample_size | -1 (p. 8 ✗) |
| preregistered | null |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | ["productivity", "substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The exact total count of distinct human participants is not clearly stated as the expanded sample might partially overlap with the primary sample, so sample size is set to -1." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Providing online medical consultations" |
| task_label | "advising_recommending" (p. 2 ✓) |
| soc_major_group | "29" (p. 1 ✗) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Primary sample of physicians in high-risk specialities. The AI's impact on their performance is measured by their consultation volume." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Primary sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "physicians in the control group (without AI assistants)" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 2926 (p. 8 ✓) |
| arm_description | "Without AI assistants" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group (Primary sample)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "physicians in the treatment group (with AI assistants)" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 742 (p. 8 ✓) |
| arm_description | "Equipped with AI assistants trained on the physician's historical data" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "LLMs" (p. 1 ✓) |
| ai_role | "other" [proposed: AI interacts with patients independently before formal consultation] (p. 2 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Providing online medical consultations" |
| task_label | "advising_recommending" (p. 2 ✓) |
| soc_major_group | "29" (p. 1 ✗) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Expanded sample to test generalizability across high-risk and low-risk specialties." |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Control group (Expanded sample)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "physicians across three high-risk specialties and three low-risk specialties" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Without AI assistants" (p. 11 ✓) |
| arm_notes | "The exact number of control participants is implicit in the sums (4810 total - 1776 treated), but since it is not printed directly it is kept null." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treatment group (Expanded sample)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "physicians who received the AI assistant feature" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "Equipped with AI assistants" (p. 11 ✓) |
| arm_notes | "Sum of two counts gives treated N, not directly stated as a single value." |
| ai_model | "LLMs" (p. 1 ✓) |
| ai_role | "other" [proposed: AI interacts with patients independently before formal consultation] (p. 2 ✓) |
| is_agentic | true (p. 7 ✓) |
| ai_measure | "adoption" (p. 7 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 50 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 139/143.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Monthly consultation volume | Full sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | Post-introduction | main | ✓ |  |  |  | 0.036** | 0.018 | ** | Table 2, col Full samples Model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | Post-introduction | robustness |  |  |  |  | 0.035* | 0.02 | * | Table 4, col ConVol a Hospital-time FE Model 5, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | Post-introduction | robustness |  |  |  |  | 0.026* | 0.016 | * | Table 4, col Negative binomial regression Model 6, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Matched samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Matched samples | Post-introduction | main | ✓ |  |  |  | 0.138** | 0.056 | ** | Table 2, col Matched samples Model 2, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Look-ahead PSM matched sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Look-ahead PSM matched sample | Post-introduction | main | ✓ |  |  |  | 0.098** | 0.044 | ** | Table 4, col ConVol a LA-PSM Model 1, row Treat 3 Post |
| T1 | C |  | Monthly review volume | Full sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post |
| T1 | T1 | C | Monthly review volume | Full sample | Post-introduction | main | ✓ |  |  |  | 0.121* | 0.062 | * | Table 4, col RevVol a Alternative dependent variable Model 2, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | One-to-one matched sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | One-to-one matched sample | Post-introduction | main | ✓ |  |  |  | 0.054* | 0.029 | * | Table 4, col ConVol a One-to-one matching Model 3, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | CEM matched sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 4, col ConVol a CEM Model 4, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | CEM matched sample | Post-introduction | main | ✓ |  |  |  | 0.183*** | 0.015 | *** | Table 4, col ConVol a CEM Model 4, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Full sample (Reputation interaction) | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | T1 | C | Monthly consultation volume | Full sample (Reputation interaction) | Post-introduction | main | ✓ |  |  |  | 0.072* | 0.039 | * | Table 5, col Model 1, row Treat 3 Post 3 Reputation |
| T1 | C |  | Monthly consultation volume | Full sample (Knowledge Breadth interaction) | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | T1 | C | Monthly consultation volume | Full sample (Knowledge Breadth interaction) | Post-introduction | main | ✓ |  |  |  | 0.053** | 0.026 | ** | Table 5, col Model 2, row Treat 3 Post 3 KnowBreadth |
| T1 | C |  | Monthly consultation volume | Male physicians | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender = 1 model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Male physicians | Post-introduction | main | ✓ |  |  |  | 0.036* | 0.02 | * | Table 6, col Gender = 1 model 1, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Female physicians | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Gender = 0 Model 2, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Female physicians | Post-introduction | main | ✓ |  |  |  | 0.033 | 0.038 |  | Table 6, col Gender = 0 Model 2, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Full sample (Gender interaction) | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | T1 | C | Monthly consultation volume | Full sample (Gender interaction) | Post-introduction | main | ✓ |  |  |  | 0.005 | 0.044 |  | Table 6, col Model 3, row Treat 3 Post 3 Gender |
| T1 | C |  | Monthly consultation volume | Physicians in first-tier cities | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col City = 1 Model 4, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Physicians in first-tier cities | Post-introduction | main | ✓ |  |  |  | 0.006 | 0.021 |  | Table 6, col City = 1 Model 4, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Physicians in non-first-tier cities | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col City = 0 Model 5, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Physicians in non-first-tier cities | Post-introduction | main | ✓ |  |  |  | 0.073** | 0.033 | ** | Table 6, col City = 0 Model 5, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Full sample (City interaction) | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 6, col Model 6, row Treat 3 Post 3 City |
| T1 | T1 | C | Monthly consultation volume | Full sample (City interaction) | Post-introduction | main | ✓ |  |  |  | 0.076* | 0.039 | * | Table 6, col Model 6, row Treat 3 Post 3 City |
| T1 | C |  | Monthly consultation volume | Control group (fake treatment assignment) | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table A7, col “Fake” treatment group Model 1, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Control group (fake treatment assignment) | Post-introduction | main | ✓ |  |  |  | 0.047 | 0.058 |  | Table A7, col “Fake” treatment group Model 1, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Full sample | September (placebo period) | reference | ✓ |  |  |  |  |  |  | Table A7, col September Model 2, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | September (placebo period) | main | ✓ |  |  |  | 0.068 | 0.089 |  | Table A7, col September Model 2, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Full sample | October (placebo period) | reference | ✓ |  |  |  |  |  |  | Table A7, col October Model 3, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | October (placebo period) | main | ✓ |  |  |  | 0.062 | 0.081 |  | Table A7, col October Model 3, row Treat 3 Post |
| T1 | C |  | Monthly consultation volume | Full sample | November (placebo period) | reference | ✓ |  |  |  |  |  |  | Table A7, col November Model 4, row Treat 3 Post |
| T1 | T1 | C | Monthly consultation volume | Full sample | November (placebo period) | main | ✓ |  |  |  | 0.008 | 0.079 |  | Table A7, col November Model 4, row Treat 3 Post |
| T2 | T2 |  | Monthly consultation volume | Full expanded sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | T3 | T2 | Monthly consultation volume | Full expanded sample | Post-introduction | main | ✓ |  |  |  | 0.054*** | 0.013 | *** | Table 3, col Full samples Model 1, row Treat 3 Post |
| T2 | T2 |  | Monthly consultation volume | Matched expanded sample | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | T3 | T2 | Monthly consultation volume | Matched expanded sample | Post-introduction | main | ✓ |  |  |  | 0.071** | 0.035 | ** | Table 3, col Matched samples Model 2, row Treat 3 Post |
| T2 | T2 |  | Monthly consultation volume | High-risk full samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | T3 | T2 | Monthly consultation volume | High-risk full samples | Post-introduction | main | ✓ |  |  |  | 0.046** | 0.019 | ** | Table 3, col High-risk full samples Model 3, row Treat 3 Post |
| T2 | T2 |  | Monthly consultation volume | High-risk matched samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | T3 | T2 | Monthly consultation volume | High-risk matched samples | Post-introduction | main | ✓ |  |  |  | 0.100* | 0.051 | * | Table 3, col High-risk matched samples Model 4, row Treat 3 Post |
| T2 | T2 |  | Monthly consultation volume | Low-risk full samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | T3 | T2 | Monthly consultation volume | Low-risk full samples | Post-introduction | main | ✓ |  |  |  | 0.061*** | 0.017 | *** | Table 3, col Low-risk full samples Model 5, row Treat 3 Post |
| T2 | T2 |  | Monthly consultation volume | Low-risk matched samples | Post-introduction | reference | ✓ |  |  |  |  |  |  | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |
| T2 | T3 | T2 | Monthly consultation volume | Low-risk matched samples | Post-introduction | main | ✓ |  |  |  | 0.083* | 0.044 | * | Table 3, col Low-risk matched samples Model 6, row Treat 3 Post |

### Checks: 6 failing, 73 warnings

- **fail** `study.sample_size` quote_not_found: quote not found in the PDF text (p. 8): "We collected data from 3,668 physicians... We further collected data from 4,810 physicians"
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 1): "physicians on an online healthcare platform providing medical consultations"
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 7): "extracting disease information from unstructured text inputs... generating responses"
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 1): "physicians on an online healthcare platform providing medical consultations"
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2026 does not appear in its quote
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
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
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.044 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 23540 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 16808 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.033 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 40348 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 10648 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.058 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 7775 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 7775 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 7775 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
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
- …
