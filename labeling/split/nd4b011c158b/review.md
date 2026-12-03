# Split extraction, a trial — Human–AI Collaboration in Accounting: A Quantitative Analysis of Generative AI's Effects on Professional Judgement, Decision-Making, and Financial Reporting Quality (nd4b011c158b)

Four passes run 2026-12-03 05:31 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 104,412 input and 112,785 output tokens, about $1.56. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Survey of Accounting Professionals | Cross-sectional survey of external and internal accountants assessing GenAI usage, automation bias, collaboration mode, professional scepticism, and decision-making and professional judgement quality via a scenario-based instrument. | 277 professional accountants | p. 8 ✓ “The participants were presented with three accounting scenarios involving judgment under uncertainty: the revenue recognition, the impairment assessment, and the lease classification problem and they were asked to recommend a treatment and to report their level of confidence in the recommendation.” |
| T2 | Firm-Level Archival Analysis | Analysis of transaction-level data from small and mid-sized businesses using AI-powered accounting software to assess financial reporting quality. | 79 small and mid-sized businesses | p. 7 ✓ “We partnered with a technology firm with AI-powered accounting software and sourced transaction-level data from 79 small and mid-sized businesses with 1,896 firm-month observations for the field-level analysis.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Lower GenAI usage | Lower or no use of GenAI for accounting tasks | Surveyed accountants |  |  | p. 8 ✓ “Reponses were taken on a scale of 1 to 5 (1 = never to 5 = daily).” |
| T1 | T1 |  |  | Higher GenAI usage | Higher frequency and integration of GenAI use in workflows | Surveyed accountants | 277 | p. 7 ✓ “A final sample for the survey consisted of 277 respondents” | p. 7 ✓ “The items that were captured were related to frequency of use, number of ways they were used in accounting” |
| T2 | T1 |  |  | Augmentation-oriented GenAI collaboration | Use of GenAI to create alternative ideas and assess them with professional judgment | Surveyed accountants |  |  | p. 8 ✓ “Alternative response: 'I use GenAI to create alternative ideas, then assess them in light of my professional judgment.'” |
| T3 | T1 |  |  | Substitution-oriented GenAI collaboration | Trusting GenAI to make decisions that would otherwise be made by the accountant | Surveyed accountants |  |  | p. 8 ✓ “Substitution sample item: 'I trust GenAI to make decisions for me which I would make otherwise.'” |
| C2 | T2 | yes | no_ai_prior | Firm-months without GenAI | Standard accounting software without GenAI features enabled | Small and mid-sized businesses |  |  | p. 7 ✓ “In 60% of firm-months, accountants used the GenAI platform.” |
| T4 | T2 |  |  | Firm-months with GenAI | Use of GenAI platform for accounting processes | Small and mid-sized businesses | 1896 | p. 7 ✓ “sourced transaction-level data from 79 small and mid-sized businesses with 1,896 firm-month observations” | p. 9 ✓ “PostAIinFR_{f,t} is a dummy that equals one if the firm f employs GenAI at time t” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| professional_judgement_quality | Professional Judgement Quality | 0-100 scale | up | performance | rating | productivity_quality | output | scenario-based instrument assessing treatment recommendation, confidence, and calibration | p. 8 ✓ “The quality of judgments was rated on a scale of 0–100, reflecting adherence to professional standards and the appropriateness of the level of confidence and calibration.” |
| professional_scepticism | Professional Scepticism | 5-point Likert scale | up | subjective |  | secondary_outcome | worker | six-item self-report scale | p. 8 ✓ “Professional scepticism was assessed using a six item scale based on previous auditing studies (Hurtt, 2010).” |
| decision_making_quality | Decision-Making Quality | Scale | up | subjective |  | productivity_quality | worker | four-item self-report measure | p. 8 ✓ “The measures of decision-making quality included a four item self-report measure assessing how accurately, timely, and defensibly decisions are made with the help of GenAI.” |
| general_ledger_granularity | General Ledger Granularity | number of unique accounts | up | performance | other | productivity_quality | output | archival count of unique accounts in the general ledger | p. 8 ✓ “level of detail and disaggregation of financial reporting that a client has in the general ledger.” |
| reporting_timeliness | Reporting Timeliness | days | down | performance | duration | productivity_time | output | archival delay between transaction date and recording date | p. 8 ✓ “The delay (in days) between a transaction date and the time when it is recorded in the ledger.” |
| augmentation_mode | Augmentation Mode Collaboration | Scale | up | behaviour |  | adoption_usage | worker | four-item self-report scale | p. 8 ✓ “Collaboration mode was operationalised by a four-item scale for each mode developed for this study” |
| substitution_mode | Substitution Mode Collaboration | Scale | neutral | behaviour |  | adoption_usage | worker | four-item self-report scale | p. 8 ✓ “Substitution sample item: 'I trust GenAI to make decisions for me which I would make otherwise.'” |
| automation_bias | Automation Bias | 5-point Likert scale | down | behaviour |  | secondary_outcome | worker | five-item self-report scale | p. 8 ✓ “To assess automation bias, a five-item scale modified from Mosier et al. (2013) was used. Items reflected the tendency to accept AI-generated outputs without checking them” |
| financial_reporting_quality_survey | Financial Reporting Quality (Survey Measure) | Scale | up | subjective |  | productivity_quality | worker | self-report scale | p. 11 ✓ “8. Financial Reporting Quality” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | professional_judgement_quality | full sample |  | association |  | Table 6, Table 11 | In Task_1, T1 versus C1 on professional_judgement_quality. | p. 12 ✓ “Table 6: Moderated Regression Analysis... GenAI Usage” |
| E2 | T1 | T1 vs C | professional_judgement_quality | low automation bias |  | association |  | Figure 2 | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias. | p. 12 ✓ “at low automation bias, the slope is positive and significant.” |
| E3 | T1 | T1 vs C | professional_judgement_quality | high automation bias |  | association |  | Figure 2 | In Task_1, T1 versus C1 on professional_judgement_quality, for high automation bias. | p. 12 ✓ “At high automation bias, the slope is non-significant” |
| E4 | T1 | T1 vs C | professional_judgement_quality | low automation bias vs high automation bias |  | interaction |  | Table 6 | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias. | p. 12 ✓ “The interaction between GenAI use and automation bias was significant and negative” |
| E5 | T1 | T2 vs C | decision_making_quality | full sample |  | association |  | Table 7 | In Task_1, T2 versus C1 on decision_making_quality. | p. 13 ✓ “Augmentation → Decision-Making Quality” |
| E6 | T1 | T3 vs C | decision_making_quality | full sample |  | association |  | Table 7 | In Task_1, T3 versus C1 on decision_making_quality. | p. 13 ✓ “Substitution → Decision-Making Quality” |
| E7 | T1 | T1 vs C | professional_scepticism | full sample |  | association |  | Table 11 | In Task_1, T1 versus C1 on professional_scepticism. | p. 14 ✓ “GenAI → Scepticism” |
| E8 | T1 | T1 vs C | augmentation_mode | full sample |  | association |  | Table 7 | In Task_1, T1 versus C1 on augmentation_mode. | p. 13 ✓ “GenAI Usage → Augmentation” |
| E9 | T1 | T1 vs C | substitution_mode | full sample |  | association |  | Table 7 | In Task_1, T1 versus C1 on substitution_mode. | p. 13 ✓ “GenAI Usage → Substitution” |
| E10 | T2 | T4 vs C2 | general_ledger_granularity | full sample |  | ai_vs_no_ai |  | Table 5, Table 9, Table 10 | In Task_2, T4 versus C2 on general_ledger_granularity. | p. 11 ✓ “GenAI Adoption 0.912**” |
| E11 | T2 | T4 vs C2 | reporting_timeliness | full sample |  | ai_vs_no_ai |  | Table 5, Table 9, Table 10 | In Task_2, T4 versus C2 on reporting_timeliness. | p. 11 ✓ “GenAI Adoption ... −7.52***” |
| E12 | T2 | T4 vs C2 | general_ledger_granularity | higher augmentation mode vs lower augmentation mode |  | interaction |  | Table 8, Figure 3 | In Task_2, T4 versus C2 on general_ledger_granularity, for higher augmentation mode vs lower augmentation mode. | p. 13 ✓ “The GenAI × Augmentation interaction was significant for general ledger granularity” |
| E13 | T2 | T4 vs C2 | reporting_timeliness | higher augmentation mode vs lower augmentation mode |  | interaction |  | Table 8 | In Task_2, T4 versus C2 on reporting_timeliness, for higher augmentation mode vs lower augmentation mode. | p. 13 ✓ “marginally significant for reporting timeliness (β = −2.14, SE = 1.21, p = .078).” |
| E14 | T2 | T4 vs C2 | general_ledger_granularity | higher substitution mode vs lower substitution mode |  | interaction |  | Table 8 | In Task_2, T4 versus C2 on general_ledger_granularity, for higher substitution mode vs lower substitution mode. | p. 13 ✓ “GenAI × Substitution” |
| E15 | T2 | T4 vs C2 | reporting_timeliness | higher substitution mode vs lower substitution mode |  | interaction |  | Table 8 | In Task_2, T4 versus C2 on reporting_timeliness, for higher substitution mode vs lower substitution mode. | p. 13 ✓ “The GenAI × Substitution interaction was non-significant for both outcomes.” |
| E16 | T2 | T4 vs C2 | general_ledger_granularity | Big Four |  | ai_vs_no_ai |  | Table 12 | In Task_2, T4 versus C2 on general_ledger_granularity, for Big Four. | p. 15 ✓ “Big Four (n = 89) 1.14**” |
| E17 | T2 | T4 vs C2 | general_ledger_granularity | Non-Big Four |  | ai_vs_no_ai |  | Table 12 | In Task_2, T4 versus C2 on general_ledger_granularity, for Non-Big Four. | p. 15 ✓ “Non-Big Four (n = 188) 0.62*” |
| E18 | T2 | T4 vs C2 | general_ledger_granularity | Big Four vs Non-Big Four |  | interaction |  | Table 12 | In Task_2, T4 versus C2 on general_ledger_granularity, for Big Four vs Non-Big Four. | p. 15 ✓ “Chow test F = 4.87, p = .028” |
| E19 | T1 | T1 vs C | professional_judgement_quality | low automation bias vs high automation bias (Big Four) |  | interaction |  | Table 12 | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Big Four). | p. 15 ✓ “Automation Bias Moderation” |
| E20 | T1 | T1 vs C | professional_judgement_quality | low automation bias vs high automation bias (Non-Big Four) |  | interaction |  | Table 12 | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Non-Big Four). | p. 15 ✓ “Automation Bias Moderation” |
| E21 | T1 | T1 vs C | professional_judgement_quality | low automation bias vs high automation bias (Experienced) |  | interaction |  | Table 12 | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Experienced). | p. 15 ✓ “Experienced (≥ 10 years; n = 148) ... -0.19” |
| E22 | T1 | T1 vs C | professional_judgement_quality | low automation bias vs high automation bias (Less experienced) |  | interaction |  | Table 12 | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Less experienced). | p. 15 ✓ “Less experienced (< 10 years; n = 129) ... -0.41**” |
| E23 | T1 | T1 vs C | professional_judgement_quality | low automation bias vs high automation bias (Less experienced vs Experienced) |  | interaction |  | Table 12 | In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Less experienced vs Experienced). | p. 15 ✓ “Chow test ... F = 5.12, p = .024” |
| E24 | T1 | T1 vs C | automation_bias | full sample |  | association |  | Table 4 | In Task_1, T1 versus C1 on automation_bias. | p. 11 ✓ “1. GenAI Usage ... .22**” |
| E25 | T1 | T1 vs C | financial_reporting_quality_survey | full sample |  | association |  | Table 4 | In Task_1, T1 versus C1 on financial_reporting_quality_survey. | p. 11 ✓ “8. Financial Reporting Quality ... .34**” |

## b. The exhibits as printed

### Table 1 (p. 10) — Descriptive Statistics of Survey Respondents (N = 277)

Cells found on the page: 36/36 (table_cells).

| Variable | n | % | M | SD | Skewness | Kurtosis |
|---|---|---|---|---|---|---|
| Age (years) | 277 | 100.0 | 38.40 | 9.20 | 0.42 | −0.31 |
| Gender |  |  |  |  |  |  |
| Male | 150 | 54.2 |  |  |  |  |
| Female | 127 | 45.8 |  |  |  |  |
| Experience (years) | 277 | 100.0 | 12.60 | 7.80 | 0.68 | 0.12 |
| Firm Size |  |  |  |  |  |  |
| Big Four | 89 | 32.1 |  |  |  |  |
| Mid-tier | 78 | 28.2 |  |  |  |  |
| Small/Sole | 110 | 39.7 |  |  |  |  |
| Sector |  |  |  |  |  |  |
| Public Practice | 142 | 51.3 |  |  |  |  |
| Industry | 98 | 35.4 |  |  |  |  |
| Government | 37 | 13.4 |  |  |  |  |
| Prior AI Exposure |  |  |  |  |  |  |
| None | 45 | 16.2 |  |  |  |  |
| Basic | 112 | 40.4 |  |  |  |  |
| Intermediate | 87 | 31.4 |  |  |  |  |
| Advanced | 33 | 11.9 |  |  |  |  |

*Notes:* Note. Percentages may not sum to 100 due to rounding.

### Table 2 (p. 10) — Reliability and Validity of Measurement Scales

Cells found on the page: 42/42 (table_cells).

| Construct | Items | Cronbach's α | CR | AVE | MSV | ASV |
|---|---|---|---|---|---|---|
| GenAI Usage | 6 | .89 | .91 | .63 | .21 | .14 |
| Automation Bias | 5 | .82 | .85 | .58 | .18 | .11 |
| Augmentation Mode | 4 | .86 | .88 | .65 | .24 | .15 |
| Substitution Mode | 4 | .84 | .87 | .62 | .19 | .12 |
| Professional Scepticism | 6 | .84 | .86 | .59 | .22 | .13 |
| Professional Judgement Quality | 3 | .79 | .83 | .56 | .17 | .10 |
| Decision-Making Quality | 4 | .81 | .84 | .57 | .20 | .12 |

*Notes:* Note. CR = composite reliability; A VE = average variance extracted; MSV = maximum shared variance; ASV = average shared variance.

### Table 3 (p. 10) — HTMT Ratios for Discriminant V alidity

Cells found on the page: 28/28 (table_cells).

| Construct | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 1. GenAI Usage | — |  |  |  |  |  |  |
| 2. Automation Bias | .24 | — |  |  |  |  |  |
| 3. Augmentation Mode | .51 | .13 | — |  |  |  |  |
| 4. Substitution Mode | .35 | .42 | .16 | — |  |  |  |
| 5. Professional Scepticism | .21 | −.36 | .32 | −.11 | — |  |  |
| 6. Professional Judgement Quality | .20 | −.35 | .31 | −.10 | .72 | — |  |
| 7. Decision-Making Quality | .31 | −.16 | .46 | .08 | .68 | .66 | — |

*Notes:* Note. All HTMT values < .85, confirming discriminant validity.

### Table 4 (p. 11) — Means, Standard Deviations, and Correlations Among Study V ariables (N = 277)

Cells found on the page: 59/59 (table_cells).

| Variable | M | SD | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|
| 1. GenAI Usage | 3.42 | 0.89 | .79 |  |  |  |  |  |  |
| 2. Automation Bias | 2.87 | 0.94 | .22** | .76 |  |  |  |  |  |
| 3. Augmentation Mode | 3.68 | 0.81 | .45** | .11 | .81 |  |  |  |  |
| 4. Substitution Mode | 2.54 | 0.92 | .31** | .38** | .14 | .79 |  |  |  |
| 5. Professional Scepticism | 3.74 | 0.79 | .19** | −.34** | .28** | −.10 | .77 |  |  |
| 6. Professional Judgement Quality | 3.91 | 0.76 | .18* | −.31** | .29** | −.09 | .62** | .75 |  |
| 7. Decision-Making Quality | 3.85 | 0.82 | .28** | −.14 | .41** | .07 | .58** | .55** | .75 |
| 8. Financial Reporting Quality | 4.12 | 0.71 | .34** | −.08 | .36** | .03 | .27** | .24** | .31** |

*Notes:* Note. Diagonal values (bold) are square roots of A VE. * p < .05. ** p < .01 (two-tailed).

### Table 5 (p. 11) — OLS Regression Results for GenAI Adoption and Financial Reporting Quality

Cells found on the page: 18/18 (table_cells).

| Predictor | β | SE | Β | SE |
|---|---|---|---|---|
| GenAI Adoption | 0.912** | 0.287 | −7.52*** | 2.14 |
| Firm Size | 0.145 | 0.098 | −1.21 | 0.87 |
| Industry FE | Yes |  | Yes |  |
| Firm FE | Yes |  | Yes |  |
| Time FE | Yes |  | Yes |  |
| R² | .42 |  | .38 |  |
| Adjusted R² | .39 |  | .35 |  |
| Cohen's f² | .18 |  | .22 |  |
| Breusch–Pagan χ² | 3.24 |  | 2.87 |  |
| N (firm-months) | 1,896 |  | 1,896 |  |

*Notes:* Note. FE = fixed effects. Stand ard errors clustered at the firm level. Max VIF = 2.14. ** p < .01. *** p < .001.

### Table 6 (p. 12) — Moderated Regression Analysis: GenAI Use × Automation Bias on Professional Judgement Quality

Cells found on the page: 39/39 (table_cells).

| Predictor | β | SE | t | P | 95% CI |
|---|---|---|---|---|---|
| GenAI Usage | 0.21* | 0.09 | 2.33 | .020 | [0.03, 0.39] |
| Automation Bias | −0.29** | 0.10 | −2.90 | .004 | [−0.49, −0.09] |
| GenAI × Automation Bias | −0.34** | 0.11 | −3.09 | .002 | [−0.56, −0.12] |
| Age | 0.04 | 0.03 | 1.33 | .184 | [−0.02, 0.10] |
| Experience | 0.11* | 0.05 | 2.20 | .028 | [0.01, 0.21] |
| Firm Size | 0.08 | 0.06 | 1.33 | .184 | [−0.04, 0.20] |
| Gender | 0.05 | 0.07 | 0.71 | .478 | [−0.09, 0.19] |
| R² | .36 |  |  |  |  |
| Adjusted R² | .34 |  |  |  |  |
| ΔR² (interaction) | .07** |  |  |  |  |
| Cohen's f² | .12 |  |  |  |  |

*Notes:* Note. N = 277. CI = confidence interval. * p < .05. ** p < .01.

### Table 7 (p. 13) — Structural Equation Modelling Results for Collaboration Mode and Decision-Making Quality

Cells found on the page: 21/21 (table_cells).

| Path | β | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| Augmentation → Decision-Making Quality | 0.41*** | 0.09 | 4.56 | < .001 | [0.23, 0.59] |
| Substitution → Decision-Making Quality | 0.07 | 0.10 | 0.70 | .484 | [−0.13, 0.27] |
| GenAI Usage → Augmentation | 0.45*** | 0.08 | 5.63 | < .001 | [0.29, 0.61] |
| GenAI Usage → Substitution | 0.31** | 0.10 | 3.10 | .002 | [0.11, 0.51] |
| Model fit: χ²(84) = 142.36, p < .001; CFI = .95; TLI = .94; RMSEA = .05; SRMR = .04 |  |  |  |  |  |

*Notes:* Note. N = 277. CI = confidence interval. ** p < .01. *** p < .001.

### Table 8 (p. 13) — Interaction Effects of GenAI Adoption and Collaboration Mode on Financial Reporting Quality

Cells found on the page: 22/22 (table_cells).

| Predictor | Β | SE | β | SE |
|---|---|---|---|---|
| GenAI Adoption | 0.78** | 0.26 | −6.34** | 1.98 |
| Augmentation Mode | 0.34** | 0.12 | −2.87* | 1.14 |
| GenAI × Augmentation | 0.29** | 0.11 | −2.14† | 1.21 |
| GenAI × Substitution | 0.04 | 0.09 | 0.87 | 0.92 |
| Controls | Yes |  | Yes |  |
| Firm FE | Yes |  | Yes |  |
| Time FE | Yes |  | Yes |  |
| R² | .47 |  | .41 |  |
| Adjusted R² | .44 |  | .38 |  |
| N (firm-months) | 1,896 |  | 1,896 |  |

*Notes:* Note. FE = fixed effects. Standard errors clustered at the firm level. † p < .10. * p < .05. ** p < .01.

### Table 9 (p. 14) — Propensity Score Matching Results

Cells found on the page: 10/10 (table_cells).

| Outcome | ATT | SE | t | p | 95% CI |
|---|---|---|---|---|---|
| General Ledger Granularity | 0.84** | 0.31 | 2.71 | .007 | [0.23, 1.45] |
| Reporting Timeliness | −6.87** | 2.31 | −2.97 | .003 | [−11.40, −2.34] |

*Notes:* Note. ATT = average treatment effect on the treated. Nearest-neighbour matching with caliper = 0.05. ** p < .01.

### Table 10 (p. 14) — Instrumental Variable (2SLS) Regression Results

Cells found on the page: 10/10 (table_cells).

| Predictor | Β | SE | β | SE |
|---|---|---|---|---|
| GenAI Adoption (instrumented) | 1.24** | 0.41 | −8.91** | 3.02 |
| Controls | Yes |  | Yes |  |
| Firm FE | Yes |  | Yes |  |
| Time FE | Yes |  | Yes |  |
| First-stage F-statistic | 24.6*** |  | 24.6*** |  |
| Hansen J (overid) | 1.24 |  | 0.98 |  |
| N (firm-months) | 1,896 |  | 1,896 |  |

*Notes:* Note. Instrument: peer firms' GenAI adoption rate. ** p < .01. *** p < .001.

### Table 11 (p. 14) — Mediation Analysis: Professional Scepticism as Mediator

Cells found on the page: 19/19 (table_cells).

| Effect | β | SE | 95% CI | p |
|---|---|---|---|---|
| Total effect (GenAI → PJQ) | 0.21* | 0.09 | [0.03, 0.39] | .020 |
| Direct effect (GenAI → PJQ) | 0.13* | 0.06 | [0.01, 0.25] | .038 |
| Indirect effect (via Scepticism) | 0.08* | 0.03 | [0.03, 0.14] | — |
| GenAI → Scepticism | 0.24** | 0.08 | [0.08, 0.40] | .003 |
| Scepticism → PJQ | 0.34*** | 0.07 | [0.20, 0.48] | < .001 |

*Notes:* Note. PJQ = professional  judgement quality. Bootstrapped 5,000 resamples with bias -corrected CIs. * p < .05. ** p < .01. *** p < .001.

### Table 12 (p. 15) — Subgroup Analysis: Firm Size and Experience

Cells found on the page: 12/12 (table_cells).

| Subgroup | General Ledger Granularity (β) | Automation Bias Moderation (β) |
|---|---|---|
| Big Four (n = 89) | 1.14** | −0.28* |
| Non-Big Four (n = 188) | 0.62* | −0.37** |
| Chow test F = 4.87, p = .028 | — |  |
| Experienced (≥ 10 years; n = 148) | — | −0.19 |
| Less experienced (< 10 years; n = 129) | — | −0.41** |
| Chow test | — | F = 5.12, p = .024 |

*Notes:* Note. * p < .05. ** p < .01.

### Table 13 (p. 15) — Summary of Hypotheses Testing Results

Cells found on the page: 21/21 (table_cells).

| Hypothesis | Path/Relationship | β | p | Effect Size | Result |
|---|---|---|---|---|---|
| H1a | GenAI → GL Granularity | 0.912 | < .01 | f² = .18 | Supported |
| H1b | GenAI → Reporting Timeliness | −7.52 | < .001 | f² = .22 | Supported |
| H2 | GenAI × AutoBias → PJQ | −0.34 | < .01 | f² = .12 | Supported |
| H3a | Augmentation → DMQ | 0.41 | < .001 | — | Supported |
| H3b | Substitution → DMQ | 0.07 | .484 | — | Supported (null) |
| H4 | GenAI × Augmentation → Reporting Quality | 0.29 | < .01 | — | Partially supported |

*Notes:* Note. GL = general ledger; PJQ = professional judgement quality; DMQ = decision-making quality.

### Figure 1 (p. 7) — Figure 1: Conceptual Model of Human–AI Collaboration in Accounting

Note. Solid lines represent hypothesised direct effects. The dashed line represents the moderating effect. H2 predicts a negative interaction; H4 predicts a positive interaction for augmentation mode.

### Figure 2 (p. 12) — Figure 2: Interaction Plot: GenAI Use × Automation Bias on Professional Judgement Quality

Note. At high automation bias, the slope is non -significant; at low automation bias, the slope is positive and significant.

### Figure 3 (p. 13) — Figure 3: Interaction Plot: GenAI Adoption × Collaboration Mode on General Ledger Granularity



### Numbers stated in the text

- p. 2 ✓ “Research from the Institute of Chartered Accountants of Scotland (ICAS) suggests that 72% of accounting professionals are concerned about GenAI generating inaccurate results or making incorrect decisions, and 74% believe that GenAI is making tasks quicker to complete (ICAS 2026).” — GenAI concerns and task speed
- p. 4 ✓ “They concluded that the model version and the type of task were the key factors that affect the accuracy of the output, and that ChatGPT is achieving a maximum accuracy of 77% as a digital accounting assistant.” — ChatGPT maximum accuracy
- p. 4 ✓ “Yin and Hu (2026) measured three waves of a longitudinal panel of accounting and auditing professionals (T1: n = 512; T2: “n” = 417; and T3: “n” = 361) and found that affective numbing (2026) was negatively associated with ethical vigilance and professional scepticism, but was not significantly associated with sustained work efficiency.” — Longitudinal panel sample sizes
- p. 5 ✓ “Liu et al. (2025) used a quasi-natural experiment based on ChatGPT's launch to determine that the absolute value of discretionary accruals—a proxy for audit quality—declined by around 8.99% for companies that have subsidiary companies in English-speaking countries following the launch of ChatGPT, indicating that the launch of ChatGPT is negatively related to the absolute value of discretionary accruals, which is indirectly linked to audit quality.” — Discretionary accruals decline after ChatGPT launch
- p. 7 ✓ “A total of 1,240 invitations were distributed via professional networks and online research panels (Prolific and Connect) between March and June 2025.” — Survey invitations distributed
- p. 7 ✓ “Of these, 312 responses were received, resulting in a 25.2% response rate.” — Survey responses and response rate
- p. 7 ✓ “A final sample for the survey consisted of 277 respondents, which comprised 268 external accountants and nine internal accountants, after excluding incomplete responses and failing attention checks; n = 21; nine respondents failed attention checks.” — Final sample size and composition
- p. 7 ✓ “There was no significant difference between any of the groups (p > .10 for all comparisons) indicating that there is no reason to believe non-response bias is an issue.” — Non-response bias test results
- p. 7 ✓ “We partnered with a technology firm with AI-powered accounting software and sourced transaction-level data from 79 small and mid-sized businesses with 1,896 firm-month observations for the field-level analysis.” — Archival sample firms and observations
- p. 7 ✓ “Information technology, financials and industrials were the largest sectors, with the median firm having 10 employees.” — Median firm employees
- p. 7 ✓ “With a priori power analysis performed using GPower 3.1 (Faul et al., 2009), a minimum sample size of 146 respondents was found to achieve 80% power at α = .05 for a regression model with seven predictors for a medium effect size (f² = 0.15).” — Power analysis for sample size
- p. 7 ✓ “The number of subjects in our achieved sample (N = 277) is more than sufficient to achieve a 95% power to detect medium effects and an 80% power to detect small-to-medium effects (f² = 0.08).” — Achieved power with sample size
- p. 8 ✓ “Reponses were taken on a scale of 1 to 5 (1 = never to 5 = daily).” — GenAI usage scale endpoints
- p. 8 ✓ “The scale had a high internal consistency (Cronbach's α = .89).” — GenAI usage scale reliability
- p. 8 ✓ “Answers were taken on a 5-point Likert scale (1 strongly disagree and 5 strongly agree).” — Automation Bias scale format
- p. 8 ✓ “Collaboration mode was operationalised by a four-item scale for each mode developed for this study and validated by confirmatory factor analysis with a CFI of .96 and RMSEA of .05.” — Collaboration mode scale validation
- p. 8 ✓ “The quality of judgments was rated on a scale of 0–100, reflecting adherence to professional standards and the appropriateness of the level of confidence and calibration.” — Judgement quality rating scale
- p. 9 ✓ “Nearest neighbourhood matching (NNH) with a caliper of 0.05 was used to match GenAI adopters with non-adopters on observable characteristics: Firm size, Industry, Prior IT investment (PI) and Accountant experience.” — PSM caliper value
- p. 9 ✓ “The biases observed in the post-matching data were less than 10% for all the covariates.” — Post-matching biases
- p. 9 ✓ “The instrument meets the relevance condition (first-stage F = 24.6, p < .001) and the exclusion restriction (peer adoption only has an indirect impact on focal outcomes via focal adoption).” — Instrument relevance condition
- p. 9 ✓ “The average age for the respondents was 38.4 years (SD = 9.2 years) and the average years of professional experience was 12.6 years (SD = 7.8 years).” — Respondent average age and experience
- p. 9 ✓ “Of all the respondents, 46% were female and 54% were male.” — Respondent gender distribution
- p. 9 ✓ “The respondents were drawn from differing sizes of firms; 32.1% from Big Four firms, 28.2% from mid-tier firms and 39.7% from small or sole practices.” — Respondent firm size distribution
- p. 11 ✓ “Harman's single-factor test revealed that the first factor accounted for 31.4% of variance, below the 50% threshold (Podsakoff et al., 2003).” — Harman's single-factor test results
- p. 11 ✓ “A marker variable (theoretical orientation unrelated to study constructs) showed no significant correlation with any study variable (r < .10, p > .10), suggesting common method bias is unlikely.” — Marker variable correlation
- p. 11 ✓ “GenAI usage was positively correlated with financial reporting quality (r = .34, p < .01) and decision-making quality (r = .28, p < .01).” — GenAI usage correlations
- p. 11 ✓ “Automation bias was negatively correlated with professional judgement quality (r = −.31, p < .01).” — Automation bias correlation
- p. 11 ✓ “Augmentation mode was positively correlated with decision-making quality (r = .41, p < .01), while substitution mode showed no significant correlation (r = .07, p = .24).” — Collaboration mode correlations
- p. 11 ✓ “GenAI adoption was associated with an increase of approximately 0.9 additional unique accounts per firm-month (β = 0.912, SE = 0.287, p < .01), representing a 12% increase relative to the sample mean of 7.4 accounts (Cohen's f² = 0.18, medium effect).” — GenAI adoption and unique accounts
- p. 11 ✓ “Reporting timeliness improved by 7.5 days (β = −7.52, SE = 2.14, p < .001, f² = 0.22).” — Reporting timeliness improvement
- p. 12 ✓ “The interaction between GenAI use and automation bias was significant and negative (β = −0.34, SE = 0.11, p < .01, ΔR² = .07, f² = 0.12).” — Interaction between GenAI use and automation bias
- p. 12 ✓ “Simple slopes analysis (Figure 2) indicated that at low automation bias (−1 SD), GenAI use was positively associated with judgement quality (β = 0.28, t = 2.41, p = .017).” — Simple slopes analysis for low automation bias
- p. 12 ✓ “At high automation bias (+1 SD), the association was non-significant (β = −0.06, t = −0.81, p = .419).” — Simple slopes analysis for high automation bias
- p. 13 ✓ “Augmentation-oriented collaboration was positively associated with decision-making quality (β = 0.41, SE = 0.09, p < .001, 95% CI [0.23, 0.59]).” — Augmentation-oriented collaboration and decision-making
- p. 13 ✓ “Substitution-oriented collaboration showed no significant association (β = 0.07, SE = 0.10, p = .484, 95% CI [−0.13, 0.27]).” — Substitution-oriented collaboration and decision-making
- p. 13 ✓ “The difference between coefficients was significant (χ²(1) = 8.72, p < .01).” — Coefficient difference significance
- p. 13 ✓ “The GenAI × Augmentation interaction was significant for general ledger granularity (β = 0.29, SE = 0.11, p < .01) and marginally significant for reporting timeliness (β = −2.14, SE = 1.21, p = .078).” — GenAI × Augmentation interaction
- p. 14 ✓ “After matching, GenAI adopters showed significantly higher general ledger granularity (ATT = 0.84, SE = 0.31, t = 2.71, p = .007) and shorter reporting timeliness (ATT = −6.87, SE = 2.31, t = −2.97, p = .003).” — PSM results for GenAI adopters
- p. 14 ✓ “The first-stage F-statistic was 24.6 (p < .001), exceeding the Stock–Yogo weak instrument threshold of 10.” — First-stage F-statistic in IV-2SLS
- p. 14 ✓ “The inverse Mills ratio was non-significant in the second stage (p = .31), suggesting that selection on unobservables is not a major concern.” — Heckman selection correction
- p. 14 ✓ “Excluding observations with Cook's D > 1 (n = 18) yielded substantively identical results.” — Outliers excluded
- p. 14 ✓ “A placebo test randomly assigning GenAI adoption produced null results (p > .20), supporting the validity of the main findings.” — Placebo test results
- p. 14 ✓ “Professional scepticism partially mediated the relationship between GenAI usage and professional judgement quality (indirect effect = 0.08, SE = 0.03, 95% CI [0.03, 0.14]).” — Indirect effect of GenAI usage
- p. 14 ✓ “The direct effect remained significant (β = 0.13, p = .038), indicating partial mediation.” — Direct effect of GenAI usage
- p. 15 ✓ “The positive association between GenAI adoption and reporting quality was stronger for Big Four firms (β = 1.14) than for non-Big Four firms (β = 0.62; Chow test F = 4.87, p = .028).” — Subgroup differences by firm size
- p. 15 ✓ “The negative moderation by automation bias was stronger for less experienced professionals (< 10 years; β = −0.41) than for experienced professionals (β = −0.19; Chow test F = 5.12, p = .024).” — Subgroup differences by professional experience

## c. The estimates mapped to the estimands

### E1 — In Task_1, T1 versus C1 on professional_judgement_quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | main | Table 11, col β, row Total effect (GenAI → PJQ) | Total effect in mediation analysis |  |  |  |  |  |  | 277 | 0.21* | 0.21 | regression_coefficient | outcome_units | 0.09 | [0.03, 0.39] | 0.02 |  |  |  | p. 14 ✓ “Total effect (GenAI → PJQ) \| 0.21* \| 0.09 \| [0.03, 0.39] \| .020” |  |
| est_1_2 | supporting | Table 11, col β, row Direct effect (GenAI → PJQ) | Direct effect controlling for mediator |  |  |  |  |  |  | 277 | 0.13* | 0.13 | regression_coefficient | outcome_units | 0.06 | [0.01, 0.25] | 0.038 |  |  |  | p. 14 ✓ “Direct effect (GenAI → PJQ) \| 0.13* \| 0.06 \| [0.01, 0.25] \| .038” | p. 14 ✓ “The direct effect remained significant (β = 0.13, p = .038), indicating partial mediation.” |
| est_1_3 | robustness | Table 6, col β, row GenAI Usage | Moderated regression main effect (with covariates) |  |  |  |  |  |  | 277 | 0.21* | 0.21 | regression_coefficient | outcome_units | 0.09 | [0.03, 0.39] | 0.02 |  | 2.33 |  | p. 12 ✓ “GenAI Usage \| 0.21* \| 0.09 \| 2.33 \| .020 \| [0.03, 0.39]” |  |

*Why est_1_1 is the main estimate:* Primary estimate of the total effect presented in the mediation analysis table.

### E2 — In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | text | Simple slopes analysis at -1 SD of automation bias |  |  |  |  |  |  |  | 0.28 | 0.28 | regression_coefficient | outcome_units |  |  | 0.017 |  | 2.41 |  | p. 12 ✓ “Simple slopes analysis (Figure 2) indicated that at low automation bias (−1 SD), GenAI use was positively associated with judgement quality (β = 0.28, t = 2.41, p = .017).” |  |

*Why est_2_1 is the main estimate:* The only estimate reported for this subgroup.

### E3 — In Task_1, T1 versus C1 on professional_judgement_quality, for high automation bias.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1 | main | text | Simple slopes analysis at +1 SD of automation bias |  |  |  |  |  |  |  | −0.06 | -0.06 | regression_coefficient | outcome_units |  |  | 0.419 |  | −0.81 |  | p. 12 ✓ “At high automation bias (+1 SD), the association was non-significant (β = −0.06, t = −0.81, p = .419).” |  |

*Why est_3_1 is the main estimate:* The only estimate reported for this subgroup.

### E4 — In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1 | main | Table 6, col β, row GenAI × Automation Bias | OLS moderated regression |  |  |  |  |  |  | 277 | −0.34** | -0.34 | interaction | outcome_units | 0.11 | [-0.56, -0.12] | 0.002 |  | −3.09 |  | p. 12 ✓ “GenAI × Automation Bias \| −0.34** \| 0.11 \| −3.09 \| .002 \| [−0.56, −0.12]” | p. 12 ✓ “The interaction between GenAI use and automation bias was significant and negative (β = −0.34, SE = 0.11, p < .01, ΔR² = .07, f² = 0.12).” |

*Why est_4_1 is the main estimate:* Primary estimate of the interaction effect in the regression table.

### E5 — In Task_1, T2 versus C1 on decision_making_quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1 | main | Table 7, col β, row Augmentation → Decision-Making Quality | Structural Equation Modelling (SEM) path |  |  |  |  |  |  | 277 | 0.41*** | 0.41 | regression_coefficient | outcome_units | 0.09 | [0.23, 0.59] |  | < .001 | 4.56 |  | p. 13 ✓ “Augmentation → Decision-Making Quality \| 0.41*** \| 0.09 \| 4.56 \| < .001 \| [0.23, 0.59]” | p. 13 ✓ “Augmentation-oriented collaboration was positively associated with decision-making quality (β = 0.41, SE = 0.09, p < .001, 95% CI [0.23, 0.59]).” |

*Why est_5_1 is the main estimate:* Primary estimate of the structural path in the SEM model.

### E6 — In Task_1, T3 versus C1 on decision_making_quality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1 | main | Table 7, col β, row Substitution → Decision-Making Quality | Structural Equation Modelling (SEM) path |  |  |  |  |  |  | 277 | 0.07 | 0.07 | regression_coefficient | outcome_units | 0.1 | [-0.13, 0.27] | 0.484 |  | 0.70 |  | p. 13 ✓ “Substitution → Decision-Making Quality \| 0.07 \| 0.10 \| 0.70 \| .484 \| [−0.13, 0.27]” | p. 13 ✓ “Substitution-oriented collaboration showed no significant association (β = 0.07, SE = 0.10, p = .484, 95% CI [−0.13, 0.27]).” |

*Why est_6_1 is the main estimate:* Primary estimate of the structural path in the SEM model.

### E7 — In Task_1, T1 versus C1 on professional_scepticism.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table 11, col β, row GenAI → Scepticism | Direct path in mediation analysis |  |  |  |  |  |  | 277 | 0.24** | 0.24 | regression_coefficient | outcome_units | 0.08 | [0.08, 0.4] | 0.003 |  |  |  | p. 14 ✓ “GenAI → Scepticism \| 0.24** \| 0.08 \| [0.08, 0.40] \| .003” |  |

*Why est_7_1 is the main estimate:* Primary estimate of the path to the mediator.

### E8 — In Task_1, T1 versus C1 on augmentation_mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1 | main | Table 7, col β, row GenAI Usage → Augmentation | Structural Equation Modelling (SEM) path |  |  |  |  |  |  | 277 | 0.45*** | 0.45 | regression_coefficient | outcome_units | 0.08 | [0.29, 0.61] |  | < .001 | 5.63 |  | p. 13 ✓ “GenAI Usage → Augmentation \| 0.45*** \| 0.08 \| 5.63 \| < .001 \| [0.29, 0.61]” |  |

*Why est_8_1 is the main estimate:* Primary estimate of the structural path in the SEM model.

### E9 — In Task_1, T1 versus C1 on substitution_mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | Table 7, col β, row GenAI Usage → Substitution | Structural Equation Modelling (SEM) path |  |  |  |  |  |  | 277 | 0.31** | 0.31 | regression_coefficient | outcome_units | 0.1 | [0.11, 0.51] | 0.002 |  | 3.10 |  | p. 13 ✓ “GenAI Usage → Substitution \| 0.31** \| 0.10 \| 3.10 \| .002 \| [0.11, 0.51]” |  |

*Why est_9_1 is the main estimate:* Primary estimate of the structural path in the SEM model.

### E10 — In Task_2, T4 versus C2 on general_ledger_granularity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_1 | main | Table 5, col β, row GenAI Adoption | OLS with firm and time fixed effects |  | 7.4 |  |  |  |  | 1896 | 0.912** | 0.912 | regression_coefficient | outcome_units | 0.287 |  |  | ** |  | firm level | p. 11 ✓ “GenAI Adoption \| 0.912** \| 0.287” | p. 11 ✓ “GenAI adoption was associated with an increase of approximately 0.9 additional unique accounts per firm-month (β = 0.912, SE = 0.287, p < .01), representing a 12% increase relative to the sample mean of 7.4 accounts (Cohen's f² = 0.18, medium effect).” |
| est_10_2 | robustness | Table 9, col ATT, row General Ledger Granularity | Propensity score matching (nearest-neighbour with caliper) |  | 7.4 |  |  |  |  |  | 0.84** | 0.84 | mean_difference | outcome_units | 0.31 | [0.23, 1.45] | 0.007 |  | 2.71 |  | p. 14 ✓ “General Ledger Granularity \| 0.84** \| 0.31 \| 2.71 \| .007 \| [0.23, 1.45]” | p. 14 ✓ “After matching, GenAI adopters showed significantly higher general ledger granularity (ATT = 0.84, SE = 0.31, t = 2.71, p = .007)...” |
| est_10_3 | robustness | Table 10, col Β, row GenAI Adoption (instrumented) | 2SLS instrumental variable regression |  | 7.4 |  |  |  |  | 1896 | 1.24** | 1.24 | regression_coefficient | outcome_units | 0.41 |  |  | ** |  |  | p. 14 ✓ “GenAI Adoption (instrumented) \| 1.24** \| 0.41” |  |

*Why est_10_1 is the main estimate:* Baseline OLS fixed-effects model in the main results table.

### E11 — In Task_2, T4 versus C2 on reporting_timeliness.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_1 | main | Table 5, col Β, row GenAI Adoption | OLS with firm and time fixed effects |  |  |  |  |  |  | 1896 | −7.52*** | -7.52 | regression_coefficient | outcome_units | 2.14 |  |  | *** |  | firm level | p. 11 ✓ “GenAI Adoption \| −7.52*** \| 2.14” | p. 11 ✓ “Reporting timeliness improved by 7.5 days (β = −7.52, SE = 2.14, p < .001, f² = 0.22).” |
| est_11_2 | robustness | Table 9, col ATT, row Reporting Timeliness | Propensity score matching (nearest-neighbour with caliper) |  |  |  |  |  |  |  | −6.87** | -6.87 | mean_difference | outcome_units | 2.31 | [-11.4, -2.34] | 0.003 |  | −2.97 |  | p. 14 ✓ “Reporting Timeliness \| −6.87** \| 2.31 \| −2.97 \| .003 \| [−11.40, −2.34]” | p. 14 ✓ “...and shorter reporting timeliness (ATT = −6.87, SE = 2.31, t = −2.97, p = .003).” |
| est_11_3 | robustness | Table 10, col β, row GenAI Adoption (instrumented) | 2SLS instrumental variable regression |  |  |  |  |  |  | 1896 | −8.91** | -8.91 | regression_coefficient | outcome_units | 3.02 |  |  | ** |  |  | p. 14 ✓ “GenAI Adoption (instrumented) \| −8.91** \| 3.02” |  |

*Why est_11_1 is the main estimate:* Baseline OLS fixed-effects model in the main results table.

### E12 — In Task_2, T4 versus C2 on general_ledger_granularity, for higher augmentation mode vs lower augmentation mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_1 | main | Table 8, col Β, row GenAI × Augmentation | OLS with fixed effects and interaction terms |  |  |  |  |  |  | 1896 | 0.29** | 0.29 | interaction | outcome_units | 0.11 |  |  | ** |  | firm level | p. 13 ✓ “GenAI × Augmentation \| 0.29** \| 0.11” | p. 13 ✓ “The GenAI × Augmentation interaction was significant for general ledger granularity (β = 0.29, SE = 0.11, p < .01)...” |

*Why est_12_1 is the main estimate:* Main estimate of the interaction between GenAI use and augmentation mode.

### E13 — In Task_2, T4 versus C2 on reporting_timeliness, for higher augmentation mode vs lower augmentation mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_1 | main | Table 8, col β, row GenAI × Augmentation | OLS with fixed effects and interaction terms |  |  |  |  |  |  | 1896 | −2.14† | -2.14 | interaction | outcome_units | 1.21 |  |  | † |  | firm level | p. 13 ✓ “GenAI × Augmentation” | p. 13 ✓ “...and marginally significant for reporting timeliness (β = −2.14, SE = 1.21, p = .078).” |

*Why est_13_1 is the main estimate:* Main estimate of the interaction between GenAI use and augmentation mode.

### E14 — In Task_2, T4 versus C2 on general_ledger_granularity, for higher substitution mode vs lower substitution mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | Table 8, col Β, row GenAI × Substitution | OLS with fixed effects and interaction terms |  |  |  |  |  |  | 1896 | 0.04 | 0.04 | interaction | outcome_units | 0.09 |  |  |  |  | firm level | p. 13 ✓ “GenAI × Substitution \| 0.04 \| 0.09” |  |

*Why est_14_1 is the main estimate:* Main estimate of the interaction between GenAI use and substitution mode.

### E15 — In Task_2, T4 versus C2 on reporting_timeliness, for higher substitution mode vs lower substitution mode.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_1 | main | Table 8, col β, row GenAI × Substitution | OLS with fixed effects and interaction terms |  |  |  |  |  |  | 1896 | 0.87 | 0.87 | interaction | outcome_units | 0.92 |  |  |  |  | firm level | p. 13 ✓ “GenAI × Substitution 0.04 0.09 0.87 0.92” |  |

*Why est_15_1 is the main estimate:* Main estimate of the interaction between GenAI use and substitution mode.

### E16 — In Task_2, T4 versus C2 on general_ledger_granularity, for Big Four.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_1 | main | Table 12, col General Ledger Granularity (β), row Big Four (n = 89) | Subgroup analysis |  |  |  |  |  |  | 89 | 1.14** | 1.14 | regression_coefficient | outcome_units |  |  |  | ** |  |  | p. 15 ✓ “Big Four (n = 89) \| 1.14** \| −0.28*” | p. 15 ✓ “The positive association between GenAI adoption and reporting quality was stronger for Big Four firms (β = 1.14)...” |

*Why est_16_1 is the main estimate:* Main estimate for the Big Four subgroup.

### E17 — In Task_2, T4 versus C2 on general_ledger_granularity, for Non-Big Four.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | main | Table 12, col General Ledger Granularity (β), row Non-Big Four (n = 188) | Subgroup analysis |  |  |  |  |  |  | 188 | 0.62* | 0.62 | regression_coefficient | outcome_units |  |  |  | * |  |  | p. 15 ✓ “Non-Big Four (n = 188) \| 0.62* \| −0.37**” | p. 15 ✓ “...than for non-Big Four firms (β = 0.62; Chow test F = 4.87, p = .028).” |

*Why est_17_1 is the main estimate:* Main estimate for the Non-Big Four subgroup.

### E18 — In Task_2, T4 versus C2 on general_ledger_granularity, for Big Four vs Non-Big Four.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | Table 12, col General Ledger Granularity (β), row Chow test F = 4.87, p = .028 | Chow test for difference in coefficients |  |  |  |  |  |  |  |  |  | interaction | outcome_units |  |  | 0.028 |  | 4.87 |  | p. 15 ✓ “Chow test F = 4.87, p = .028” | p. 15 ✓ “The positive association between GenAI adoption and reporting quality was stronger for Big Four firms (β = 1.14) than for non-Big Four firms (β = 0.62; Chow test F = 4.87, p = .028).” |

*Why est_18_1 is the main estimate:* Formal test of difference between subgroups.

### E19 — In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Big Four).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_1 | main | Table 12, col Automation Bias Moderation (β), row Big Four (n = 89) | Subgroup analysis of the interaction term |  |  |  |  |  |  | 89 | −0.28* | -0.28 | interaction | outcome_units |  |  |  | * |  |  | p. 15 ✓ “Big Four (n = 89) \| 1.14** \| −0.28*” |  |

*Why est_19_1 is the main estimate:* Main estimate of the interaction effect for the Big Four subgroup.

### E20 — In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Non-Big Four).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_1 | main | Table 12, col Automation Bias Moderation (β), row Non-Big Four (n = 188) | Subgroup analysis of the interaction term |  |  |  |  |  |  | 188 | −0.37** | -0.37 | interaction | outcome_units |  |  |  | ** |  |  | p. 15 ✓ “Non-Big Four (n = 188) \| 0.62* \| −0.37**” |  |

*Why est_20_1 is the main estimate:* Main estimate of the interaction effect for the Non-Big Four subgroup.

### E21 — In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Experienced).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_1 | main | Table 12, col Automation Bias Moderation (β), row Experienced (≥ 10 years; n = 148) | Subgroup analysis of the interaction term |  |  |  |  |  |  | 148 | −0.19 | -0.19 | interaction | outcome_units |  |  |  |  |  |  | p. 15 ✓ “Experienced (≥ 10 years; n = 148) \| — \| −0.19” |  |

*Why est_21_1 is the main estimate:* Main estimate of the interaction effect for the Experienced subgroup.

### E22 — In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Less experienced).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_1 | main | Table 12, col Automation Bias Moderation (β), row Less experienced (< 10 years; n = 129) | Subgroup analysis of the interaction term |  |  |  |  |  |  | 129 | −0.41** | -0.41 | interaction | outcome_units |  |  |  | ** |  |  | p. 15 ✓ “Less experienced (< 10 years; n = 129) \| — \| −0.41**” | p. 15 ✓ “The negative moderation by automation bias was stronger for less experienced professionals (< 10 years; β = −0.41)...” |

*Why est_22_1 is the main estimate:* Main estimate of the interaction effect for the Less experienced subgroup.

### E23 — In Task_1, T1 versus C1 on professional_judgement_quality, for low automation bias vs high automation bias (Less experienced vs Experienced).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_1 | main | Table 12, col Automation Bias Moderation (β), row Chow test | Chow test for difference in interaction coefficients |  |  |  |  |  |  |  |  |  | interaction | outcome_units |  |  | 0.024 |  | 5.12 |  | p. 15 ✓ “Chow test \| — \| F = 5.12, p = .024” | p. 15 ✓ “The negative moderation by automation bias was stronger for less experienced professionals (< 10 years; β = −0.41) than for experienced professionals (β = −0.19; Chow test F = 5.12, p = .024).” |

*Why est_23_1 is the main estimate:* Formal test of difference between subgroups.

### E24 — In Task_1, T1 versus C1 on automation_bias.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_1 | main | Table 4, col 1, row 2. Automation Bias | Pearson correlation |  |  |  |  |  |  | 277 | .22** | 0.22 | other | correlation |  |  |  | ** |  |  | p. 11 ✓ “2. Automation Bias \| 2.87 \| 0.94 \| .22** \| .76” |  |

*Why est_24_1 is the main estimate:* Only estimate of the simple bivariate correlation.

### E25 — In Task_1, T1 versus C1 on financial_reporting_quality_survey.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_1 | main | Table 4, col 1, row 8. Financial Reporting Quality | Pearson correlation |  |  |  |  |  |  | 277 | .34** | 0.34 | other | correlation |  |  |  | ** |  |  | p. 11 ✓ “8. Financial Reporting Quality \| 4.12 \| 0.71 \| .34**” | p. 11 ✓ “GenAI usage was positively correlated with financial reporting quality (r = .34, p < .01)...” |

*Why est_25_1 is the main estimate:* Only estimate of the simple bivariate correlation.

### Effect estimates in the exhibits that belong to no estimand

- Table 11, Indirect effect (via Scepticism): Indirect effect of GenAI Usage on Professional Judgement Quality via Professional Scepticism
- Table 11, Scepticism → PJQ: Association between Professional Scepticism and Professional Judgement Quality

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 7 ✓) |
| research_design | "observational" (p. 6 ✓) |
| identification_strategy | "regression_adjustment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "other" [proposed: individual and firm] (p. 9 ✓) |
| data_source | ["worker_household_survey", "private_admin_data"] (p. 6 ✓) |
| period_start_year | 2025 (p. 7 ✓) |
| period_start_month | null |
| period_end_year | 2025 (p. 7 ✓) |
| period_end_month | null |
| sample_size | 277 (p. 7 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 7 ✓) |
| focus_topic | "other" [proposed: professional judgement and financial reporting quality] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper uses two samples: a survey of 277 accountants and archival data of 79 firms (1896 firm-months)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Survey of Accounting Professionals" |
| task_label | "analytical_problem_solving" (p. 8 ✓) |
| soc_major_group | "13" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Survey evaluating subjective decision-making behavior and usage modes among professionals." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Lower GenAI usage" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "professional accountants with recognised qualifications (CPA, ACA, ACCA, CIMA)" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Lower or no use of GenAI for accounting tasks" (p. 8 ✓) |
| arm_notes | "Control represents lower levels of GenAI usage within the observational survey sample." |
| ai_model | null (p. 8 ✓) |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null (p. 8 ✓) |
| is_agentic | null (p. 8 ✓) |
| ai_measure | null (p. 8 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Higher GenAI usage" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "professional accountants with recognised qualifications (CPA, ACA, ACCA, CIMA)" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | 277 (p. 7 ✓) |
| arm_description | "Higher frequency and integration of GenAI use in workflows" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT, Gemini, Claude" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "observed_usage" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Augmentation-oriented GenAI collaboration" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "professional accountants with recognised qualifications (CPA, ACA, ACCA, CIMA)" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Use of GenAI to create alternative ideas and assess them with professional judgment" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT, Gemini, Claude" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Substitution-oriented GenAI collaboration" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "professional accountants with recognised qualifications (CPA, ACA, ACCA, CIMA)" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United Kingdom"] (p. 7 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Trusting GenAI to make decisions that would otherwise be made by the accountant" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT, Gemini, Claude" (p. 8 ✓) |
| ai_role | "ai_advice" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Firm-Level Archival Analysis" |
| task_label | "other" [proposed: transaction recording and financial reporting] (p. 9 ✓) |
| soc_major_group | "13" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Archival data tracks ledger granularity and reporting timeliness for small and mid-sized businesses." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Firm-months without GenAI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 7 ✓) |
| sample_population | "small and mid-sized businesses" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Standard accounting software without GenAI features enabled" (p. 7 ✓) |
| arm_notes | "Observations where GenAI was not used." |
| ai_model | null (p. 7 ✓) |
| ai_role | "none" (p. 7 ✓) |
| ai_use_required | null (p. 7 ✓) |
| is_agentic | null (p. 7 ✓) |
| ai_measure | null (p. 7 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Firm-months with GenAI" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "small and mid-sized businesses" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | 1896 (p. 7 ✓) |
| arm_description | "Use of GenAI platform for accounting processes" (p. 9 ✓) |
| arm_notes | "Usage observed over 1,896 firm-months across 79 firms." |
| ai_model | "GenAI platform" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "observed_usage" (p. 7 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 55 result row(s) (24 reference-arm rows, 49 marked main). Quotes found: 192/192.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Professional Judgement Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col β, row Total effect (GenAI → PJQ) |
| T1 | T1 | C | Professional Judgement Quality | full sample |  | main | ✓ |  |  |  | 0.21* | 0.09 | 0.02 | Table 11, col β, row Total effect (GenAI → PJQ) |
| T1 | T1 | C | Professional Judgement Quality | full sample |  | supporting |  |  |  |  | 0.13* | 0.06 | 0.038 | Table 11, col β, row Direct effect (GenAI → PJQ) |
| T1 | T1 | C | Professional Judgement Quality | full sample |  | robustness |  |  |  |  | 0.21* | 0.09 | 0.02 | Table 6, col β, row GenAI Usage |
| T1 | C |  | Professional Judgement Quality | low automation bias |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Professional Judgement Quality | low automation bias |  | main | ✓ |  |  |  | 0.28 |  | 0.017 | text |
| T1 | C |  | Professional Judgement Quality | high automation bias |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Professional Judgement Quality | high automation bias |  | main | ✓ |  |  |  | −0.06 |  | 0.419 | text |
| T1 | C |  | Professional Judgement Quality | low automation bias vs high automation bias |  | reference | ✓ |  |  |  |  |  |  | Table 6, col β, row GenAI × Automation Bias |
| T1 | T1 | C | Professional Judgement Quality | low automation bias vs high automation bias |  | main | ✓ |  |  |  | −0.34** | 0.11 | 0.002 | Table 6, col β, row GenAI × Automation Bias |
| T1 | C |  | Decision-Making Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col β, row Augmentation → Decision-Making Quality |
| T1 | T2 | C | Decision-Making Quality | full sample |  | main | ✓ |  |  |  | 0.41*** | 0.09 | < .001 | Table 7, col β, row Augmentation → Decision-Making Quality |
| T1 | T3 | C | Decision-Making Quality | full sample |  | main | ✓ |  |  |  | 0.07 | 0.1 | 0.484 | Table 7, col β, row Substitution → Decision-Making Quality |
| T1 | C |  | Professional Scepticism | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col β, row GenAI → Scepticism |
| T1 | T1 | C | Professional Scepticism | full sample |  | main | ✓ |  |  |  | 0.24** | 0.08 | 0.003 | Table 11, col β, row GenAI → Scepticism |
| T1 | C |  | Augmentation Mode Collaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col β, row GenAI Usage → Augmentation |
| T1 | T1 | C | Augmentation Mode Collaboration | full sample |  | main | ✓ |  |  |  | 0.45*** | 0.08 | < .001 | Table 7, col β, row GenAI Usage → Augmentation |
| T1 | C |  | Substitution Mode Collaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 7, col β, row GenAI Usage → Substitution |
| T1 | T1 | C | Substitution Mode Collaboration | full sample |  | main | ✓ |  |  |  | 0.31** | 0.1 | 0.002 | Table 7, col β, row GenAI Usage → Substitution |
| T1 | C |  | Professional Judgement Quality | low automation bias vs high automation bias (Big Four) |  | reference | ✓ |  |  |  |  |  |  | Table 12, col Automation Bias Moderation (β), row Big Four (n = 89) |
| T1 | T1 | C | Professional Judgement Quality | low automation bias vs high automation bias (Big Four) |  | main | ✓ |  |  |  | −0.28* |  | * | Table 12, col Automation Bias Moderation (β), row Big Four (n = 89) |
| T1 | C |  | Professional Judgement Quality | low automation bias vs high automation bias (Non-Big Four) |  | reference | ✓ |  |  |  |  |  |  | Table 12, col Automation Bias Moderation (β), row Non-Big Four (n = 188) |
| T1 | T1 | C | Professional Judgement Quality | low automation bias vs high automation bias (Non-Big Four) |  | main | ✓ |  |  |  | −0.37** |  | ** | Table 12, col Automation Bias Moderation (β), row Non-Big Four (n = 188) |
| T1 | C |  | Professional Judgement Quality | low automation bias vs high automation bias (Experienced) |  | reference | ✓ |  |  |  |  |  |  | Table 12, col Automation Bias Moderation (β), row Experienced (≥ 10 years; n = 148) |
| T1 | T1 | C | Professional Judgement Quality | low automation bias vs high automation bias (Experienced) |  | main | ✓ |  |  |  | −0.19 |  |  | Table 12, col Automation Bias Moderation (β), row Experienced (≥ 10 years; n = 148) |
| T1 | C |  | Professional Judgement Quality | low automation bias vs high automation bias (Less experienced) |  | reference | ✓ |  |  |  |  |  |  | Table 12, col Automation Bias Moderation (β), row Less experienced (< 10 years; n = 129) |
| T1 | T1 | C | Professional Judgement Quality | low automation bias vs high automation bias (Less experienced) |  | main | ✓ |  |  |  | −0.41** |  | ** | Table 12, col Automation Bias Moderation (β), row Less experienced (< 10 years; n = 129) |
| T1 | C |  | Professional Judgement Quality | low automation bias vs high automation bias (Less experienced vs Experienced) |  | reference | ✓ |  |  |  |  |  |  | Table 12, col Automation Bias Moderation (β), row Chow test |
| T1 | T1 | C | Professional Judgement Quality | low automation bias vs high automation bias (Less experienced vs Experienced) |  | main | ✓ |  |  |  |  |  | 0.024 | Table 12, col Automation Bias Moderation (β), row Chow test |
| T1 | C |  | Automation Bias | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col 1, row 2. Automation Bias |
| T1 | T1 | C | Automation Bias | full sample |  | main | ✓ |  |  |  | .22** |  | ** | Table 4, col 1, row 2. Automation Bias |
| T1 | C |  | Financial Reporting Quality (Survey Measure) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col 1, row 8. Financial Reporting Quality |
| T1 | T1 | C | Financial Reporting Quality (Survey Measure) | full sample |  | main | ✓ |  |  |  | .34** |  | ** | Table 4, col 1, row 8. Financial Reporting Quality |
| T2 | C2 |  | General Ledger Granularity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col β, row GenAI Adoption |
| T2 | T4 | C2 | General Ledger Granularity | full sample |  | main | ✓ |  |  |  | 0.912** | 0.287 | ** | Table 5, col β, row GenAI Adoption |
| T2 | T4 | C2 | General Ledger Granularity | full sample |  | robustness |  |  |  |  | 0.84** | 0.31 | 0.007 | Table 9, col ATT, row General Ledger Granularity |
| T2 | T4 | C2 | General Ledger Granularity | full sample |  | robustness |  |  |  |  | 1.24** | 0.41 | ** | Table 10, col Β, row GenAI Adoption (instrumented) |
| T2 | C2 |  | Reporting Timeliness | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Β, row GenAI Adoption |
| T2 | T4 | C2 | Reporting Timeliness | full sample |  | main | ✓ |  |  |  | −7.52*** | 2.14 | *** | Table 5, col Β, row GenAI Adoption |
| T2 | T4 | C2 | Reporting Timeliness | full sample |  | robustness |  |  |  |  | −6.87** | 2.31 | 0.003 | Table 9, col ATT, row Reporting Timeliness |
| T2 | T4 | C2 | Reporting Timeliness | full sample |  | robustness |  |  |  |  | −8.91** | 3.02 | ** | Table 10, col β, row GenAI Adoption (instrumented) |
| T2 | C2 |  | General Ledger Granularity | higher augmentation mode vs lower augmentation mode |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Β, row GenAI × Augmentation |
| T2 | T4 | C2 | General Ledger Granularity | higher augmentation mode vs lower augmentation mode |  | main | ✓ |  |  |  | 0.29** | 0.11 | ** | Table 8, col Β, row GenAI × Augmentation |
| T2 | C2 |  | Reporting Timeliness | higher augmentation mode vs lower augmentation mode |  | reference | ✓ |  |  |  |  |  |  | Table 8, col β, row GenAI × Augmentation |
| T2 | T4 | C2 | Reporting Timeliness | higher augmentation mode vs lower augmentation mode |  | main | ✓ |  |  |  | −2.14† | 1.21 | † | Table 8, col β, row GenAI × Augmentation |
| T2 | C2 |  | General Ledger Granularity | higher substitution mode vs lower substitution mode |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Β, row GenAI × Substitution |
| T2 | T4 | C2 | General Ledger Granularity | higher substitution mode vs lower substitution mode |  | main | ✓ |  |  |  | 0.04 | 0.09 |  | Table 8, col Β, row GenAI × Substitution |
| T2 | C2 |  | Reporting Timeliness | higher substitution mode vs lower substitution mode |  | reference | ✓ |  |  |  |  |  |  | Table 8, col β, row GenAI × Substitution |
| T2 | T4 | C2 | Reporting Timeliness | higher substitution mode vs lower substitution mode |  | main | ✓ |  |  |  | 0.87 | 0.92 |  | Table 8, col β, row GenAI × Substitution |
| T2 | C2 |  | General Ledger Granularity | Big Four |  | reference | ✓ |  |  |  |  |  |  | Table 12, col General Ledger Granularity (β), row Big Four (n = 89) |
| T2 | T4 | C2 | General Ledger Granularity | Big Four |  | main | ✓ |  |  |  | 1.14** |  | ** | Table 12, col General Ledger Granularity (β), row Big Four (n = 89) |
| T2 | C2 |  | General Ledger Granularity | Non-Big Four |  | reference | ✓ |  |  |  |  |  |  | Table 12, col General Ledger Granularity (β), row Non-Big Four (n = 188) |
| T2 | T4 | C2 | General Ledger Granularity | Non-Big Four |  | main | ✓ |  |  |  | 0.62* |  | * | Table 12, col General Ledger Granularity (β), row Non-Big Four (n = 188) |
| T2 | C2 |  | General Ledger Granularity | Big Four vs Non-Big Four |  | reference | ✓ |  |  |  |  |  |  | Table 12, col General Ledger Granularity (β), row Chow test F = 4.87, p = .028 |
| T2 | T4 | C2 | General Ledger Granularity | Big Four vs Non-Big Four |  | main | ✓ |  |  |  |  |  | 0.028 | Table 12, col General Ledger Granularity (β), row Chow test F = 4.87, p = .028 |

### Checks: 8 failing, 109 warnings

- **fail** `estimates[est_11_1]` source_cell_mismatch: effect -7.52 is not printed in the cited cell “0.912**” (Table 5, row “GenAI Adoption”, column “Β”)
- **fail** `estimates[est_11_3]` source_cell_mismatch: effect -8.91 is not printed in the cited cell “1.24**” (Table 10, row “GenAI Adoption (instrumented)”, column “β”)
- **fail** `estimates[est_13_1]` source_cell_mismatch: effect -2.14 is not printed in the cited cell “0.29**” (Table 8, row “GenAI × Augmentation”, column “β”)
- **fail** `estimates[est_15_1]` source_cell_mismatch: effect 0.87 is not printed in the cited cell “0.04” (Table 8, row “GenAI × Substitution”, column “β”)
- **fail** `estimates[est_10_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 5, row 0, column 1): est_10_1, est_11_1
- **fail** `estimates[est_10_3]` duplicate_source_cell: 2 estimates cite the same cell (Table 10, row 0, column 1): est_10_3, est_11_3
- **fail** `estimates[est_12_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 2, column 1): est_12_1, est_13_1
- **fail** `estimates[est_14_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 8, row 3, column 1): est_14_1, est_15_1
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 277 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1896 is on the cited page but not in the quote
- **warn** `estimates[est_10_1]` number_not_in_source_row: mean_ref = 7.4 is not in the cited row “GenAI Adoption” nor its SE row
- **warn** `estimates[est_10_2]` number_not_in_source_row: mean_ref = 7.4 is not in the cited row “General Ledger Granularity” nor its SE row
- **warn** `estimates[est_10_3]` number_not_in_source_row: mean_ref = 7.4 is not in the cited row “GenAI Adoption (instrumented)” nor its SE row
- **warn** `estimates[est_18_1]` number_not_in_source_row: p_value = 0.028 is not in the cited row “Chow test F = 4.87, p = .028” nor its SE row
- **warn** `exhibits[Table 4].panels[0].rows[0]` exhibit_row_unreferenced: row “1. GenAI Usage” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “3. Augmentation Mode” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[3]` exhibit_row_unreferenced: row “4. Substitution Mode” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “5. Professional Scepticism” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[5]` exhibit_row_unreferenced: row “6. Professional Judgement Quality” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[6]` exhibit_row_unreferenced: row “7. Decision-Making Quality” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “M” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “SD” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “2” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “3” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[6]` exhibit_column_unreferenced: column “4” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[7]` exhibit_column_unreferenced: column “5” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[8]` exhibit_column_unreferenced: column “6” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[9]` exhibit_column_unreferenced: column “7” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[1]` exhibit_row_unreferenced: row “Firm Size” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[5]` exhibit_row_unreferenced: row “R²” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[6]` exhibit_row_unreferenced: row “Adjusted R²” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[7]` exhibit_row_unreferenced: row “Cohen's f²” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[8]` exhibit_row_unreferenced: row “Breusch–Pagan χ²” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “Β” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].rows[1]` exhibit_row_unreferenced: row “Automation Bias” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[3]` exhibit_row_unreferenced: row “Age” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[4]` exhibit_row_unreferenced: row “Experience” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[5]` exhibit_row_unreferenced: row “Firm Size” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[6]` exhibit_row_unreferenced: row “Gender” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 8].panels[0].rows[0]` exhibit_row_unreferenced: row “GenAI Adoption” of Table 8 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 8].panels[0].rows[1]` exhibit_row_unreferenced: row “Augmentation Mode” of Table 8 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 8].panels[0].rows[7]` exhibit_row_unreferenced: row “R²” of Table 8 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 8].panels[0].rows[8]` exhibit_row_unreferenced: row “Adjusted R²” of Table 8 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 8].panels[0].header[3]` exhibit_column_unreferenced: column “β” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 10].panels[0].rows[4]` exhibit_row_unreferenced: row “First-stage F-statistic” of Table 10 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].rows[5]` exhibit_row_unreferenced: row “Hansen J (overid)” of Table 10 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 10].panels[0].header[3]` exhibit_column_unreferenced: column “β” of Table 10 is never cited although the panel is in use
- **info** `exhibits[Table 11].panels[0].rows[2]` exhibit_row_unreferenced: row “Indirect effect (via Scepticism)” of Table 11 carries coefficients but no estimate cites it
- **info** `exhibits[Table 11].panels[0].rows[4]` exhibit_row_unreferenced: row “Scepticism → PJQ” of Table 11 carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on decision_making_quality
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on automation_bias
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 6 of 6; outcomes 9 of 9
- estimands: 25 in both runs, 0 only here, 0 only in r2
- estimates: 31 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 10/14, tasks 7/8, arms 45/48
- design cells over 0 runs and the primary: 57 agree, 8 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.scale`: 'meso' by 2 of 3 readings; also micro (1)
- `study.experimental_design`: 'across_person' by 2 of 3 readings; also not_applicable (1)
- `study.unit_of_analysis`: 'individual' by 2 of 3 readings; also other (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also substitute_complement (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].arms[3].ai_role`: 3 readings, no majority: ai_advice (1), open_ended_assistance (1), ai_acts_human_oversees (1)
- `tasks[0].arms[3].is_agentic`: False by 2 of 3 readings; also True (1)
- `tasks[1].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[1].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also observed_usage (1)
