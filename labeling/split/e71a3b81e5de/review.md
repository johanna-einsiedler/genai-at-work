# Split extraction, a trial — Construction and application of an intelligent tutoring system for resident physicians’ medical record writing based on large language models (e71a3b81e5de)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 53,104 input and 73,822 output tokens, about $0.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Medical record writing | Resident physicians wrote inpatient medical records based on real historical cases, evaluated via a standardized scoring system and an LLM-based intelligent tutoring system. | Resident physicians | p. 2 ✓ “The system is based on real historical cases and the case studies that residents are expected to learn and master... providing a structured medical record writing interface.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Standard education alone without the intelligent tutoring system. | Resident physicians | 120 | p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” | p. 2 ✓ “while the control cohort received standard education alone.” |
| C2 | T1 | yes | no_ai_prior | Intelligent tutoring system group (before intervention) | Baseline state before receiving the 6-month educational intervention with the intelligent tutoring system. | Resident physicians | 120 | p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” | p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points” |
| C3 | T1 | yes | none | No comparison | A dummy reference arm for descriptive survey outcomes with no comparison group. | Resident physicians |  |  | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system “helpful” or “very helpful”” |
| T1 | T1 |  |  | Intelligent tutoring system group | Used the LLM medical record writing intelligent tutoring system in addition to standard education. | Resident physicians | 120 | p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” | p. 2 ✓ “The intervention cohort used the LLM medical record writing intelligent tutoring system in addition to standard education” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total medical record writing score | points | up | performance | rating | productivity_quality | output | Routine teaching records and standardized scores based on the evaluation framework. | p. 2 ✓ “The primary outcome was the total medical record writing score.” |
| O2 | Score improvement | points | up | performance | rating | productivity_quality | output | Calculated as the post-intervention score minus the pre-intervention baseline score. | p. 2 ✓ “between-cohort differences in change scores were reported as mean differences with 95% confidence intervals” |
| O3 | Completeness of medical history collection | points | up | performance | rating | productivity_quality | output | Standardized evaluation of the domain-specific documentation score. | p. 3 ✓ “After the intervention, the intelligent tutoring system group scored significantly higher on several core dimensions of medical record writing compared with the control group, including completeness of medical history collection” |
| O4 | Records of physical examination and auxiliary examinations | points | up | performance | rating | productivity_quality | output | Standardized evaluation of the domain-specific documentation score. | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| O5 | Diagnostic analysis and differential diagnosis | points | up | performance | rating | productivity_quality | output | Standardized evaluation of the domain-specific documentation score. | p. 5 ✓ “The largest gains occurred in documentation domains related to diagnostic analysis, differential diagnosis, and reasonableness of diagnostic and treatment plans.” |
| O6 | Reasonableness of the treatment plan | points | up | performance | rating | productivity_quality | output | Standardized evaluation of the domain-specific documentation score. | p. 5 ✓ “The largest gains occurred in documentation domains related to diagnostic analysis, differential diagnosis, and reasonableness of diagnostic and treatment plans.” |
| O7 | Standardization of medical record format | points | up | performance | rating | productivity_quality | output | Standardized evaluation of the domain-specific documentation score. | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| O8 | Missing key medical history elements | share | down | performance | error_count | productivity_quality | output | Documentation error audits recording the incidence of the error. | p. 4 ✓ “After the intervention, the incidence of missing key historical elements in the intelligent tutoring system group decreased from 32.1% to 10.7%” |
| O9 | Insufficient diagnostic evidence | share | down | performance | error_count | productivity_quality | output | Documentation error audits recording the incidence of the error. | p. 4 ✓ “the incidence of insufficient diagnostic basis decreased from 41.1% to 14.3%” |
| O10 | Incomplete differential diagnosis | share | down | performance | error_count | productivity_quality | output | Documentation error audits recording the incidence of the error. | p. 4 ✓ “and the incidence of incomplete differential diagnosis decreased from 46.4% to 16.1%” |
| O11 | Average time for writing medical records | min | down | performance | duration | productivity_time | worker | Writing-time records measuring the average duration to write a complete record. | p. 5 ✓ “The intervention cohort showed significantly reduced medical record writing time (from 48.3 min to 39.7 min, P < 0.01) while documentation quality improved.” |
| O12 | Considered the system helpful or very helpful | share | up | subjective |  | secondary_outcome | worker | Post-intervention resident satisfaction survey. | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system “helpful” or “very helpful”” |
| O13 | Considered feedback timely and targeted | share | up | subjective |  | secondary_outcome | worker | Post-intervention resident satisfaction survey. | p. 5 ✓ “90.2% believed the feedback was timely and targeted” |
| O14 | Willing to continue using the system | share | up | subjective |  | secondary_outcome | worker | Post-intervention resident satisfaction survey. | p. 5 ✓ “and 87.5% were willing to continue using the system in future clinical learning” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Before intervention | ai_vs_no_ai |  | Table 1, Table 2 | In T1, T versus C on Total medical record writing score, at Before intervention | p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points, with no statistically significant difference (P = 0.68).” |
| E2 | T1 | T1 vs C | O1 | full sample | After intervention | ai_vs_no_ai |  | Table 2 | In T1, T versus C on Total medical record writing score, at After intervention | p. 3 ✓ “After the intervention, total scores also differed significantly between cohorts (P < 0.001) (see Table 2).” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 7 | In T1, T versus C on Score improvement | p. 1 ✓ “The between-cohort mean difference in change scores was 9.0 points (95% CI, 7.5–10.5), corresponding to a large standardized effect size (Cohen’s d = 1.56).” |
| E4 | T1 | T1 vs C | O3 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T versus C on Completeness of medical history collection, at After intervention | p. 3 ✓ “completeness of medical history collection [(14.8 ± 1.6) points vs. (12.9 ± 1.8) points, P < 0.001]” |
| E5 | T1 | T1 vs C2 | O3 | PGY1 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Completeness of medical history collection, for PGY1 | p. 4 ✓ “PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E6 | T1 | T1 vs C2 | O3 | PGY2 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Completeness of medical history collection, for PGY2 | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E7 | T1 | T1 vs C2 | O3 | PGY3 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Completeness of medical history collection, for PGY3 | p. 4 ✓ “PGY3(n = 32)” |
| E8 | T1 | T1 vs C | O4 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T versus C on Records of physical examination and auxiliary examinations, at After intervention | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| E9 | T1 | T1 vs C | O5 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T versus C on Diagnostic analysis and differential diagnosis, at After intervention | p. 3 ✓ “diagnostic analysis and differential diagnosis [(17.2 ± 1.9) points vs. (14.3 ± 2.1) points, P < 0.001]” |
| E10 | T1 | T1 vs C2 | O5 | PGY1 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY1 | p. 4 ✓ “PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E11 | T1 | T1 vs C2 | O5 | PGY2 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY2 | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E12 | T1 | T1 vs C2 | O5 | PGY3 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY3 | p. 4 ✓ “PGY3(n = 32)” |
| E13 | T1 | T1 vs C2 | O5 | PGY3 vs junior residents |  | interaction |  | Table 5 | In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY3 vs junior residents | p. 4 ✓ “with PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05)” |
| E14 | T1 | T1 vs C | O6 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T versus C on Reasonableness of the treatment plan, at After intervention | p. 3 ✓ “reasonableness of treatment plans [(16.9 ± 1.7) points vs. (14.8 ± 1.9) points, P < 0.001]” |
| E15 | T1 | T1 vs C2 | O6 | PGY1 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Reasonableness of the treatment plan, for PGY1 | p. 4 ✓ “PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E16 | T1 | T1 vs C2 | O6 | PGY2 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Reasonableness of the treatment plan, for PGY2 | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E17 | T1 | T1 vs C2 | O6 | PGY3 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Reasonableness of the treatment plan, for PGY3 | p. 4 ✓ “PGY3(n = 32)” |
| E18 | T1 | T1 vs C | O7 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T versus C on Standardization of medical record format, at After intervention | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| E19 | T1 | T1 vs C2 | O7 | PGY1 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Standardization of medical record format, for PGY1 | p. 4 ✓ “PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E20 | T1 | T1 vs C2 | O7 | PGY2 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Standardization of medical record format, for PGY2 | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E21 | T1 | T1 vs C2 | O7 | PGY3 |  | pre_vs_post |  | Table 5 | In T1, T versus C_prior on Standardization of medical record format, for PGY3 | p. 4 ✓ “PGY3(n = 32)” |
| E22 | T1 | T1 vs C | O8 | full sample | Before intervention | ai_vs_no_ai |  |  | In T1, T versus C on Missing key medical history elements, at Before intervention | p. 4 ✓ “Before the intervention, there was no statistically significant difference in the incidence of common medical record writing errors between the two groups.” |
| E23 | T1 | T1 vs C2 | O8 | full sample |  | pre_vs_post |  | Table 4 | In T1, T versus C_prior on Missing key medical history elements | p. 4 ✓ “After the intervention, the incidence of missing key historical elements in the intelligent tutoring system group decreased from 32.1% to 10.7%” |
| E24 | T1 | T1 vs C | O9 | full sample | Before intervention | ai_vs_no_ai |  |  | In T1, T versus C on Insufficient diagnostic evidence, at Before intervention | p. 4 ✓ “Before the intervention, there was no statistically significant difference in the incidence of common medical record writing errors between the two groups.” |
| E25 | T1 | T1 vs C2 | O9 | full sample |  | pre_vs_post |  | Table 4 | In T1, T versus C_prior on Insufficient diagnostic evidence | p. 4 ✓ “the incidence of insufficient diagnostic basis decreased from 41.1% to 14.3%” |
| E26 | T1 | T1 vs C | O10 | full sample | Before intervention | ai_vs_no_ai |  |  | In T1, T versus C on Incomplete differential diagnosis, at Before intervention | p. 4 ✓ “Before the intervention, there was no statistically significant difference in the incidence of common medical record writing errors between the two groups.” |
| E27 | T1 | T1 vs C2 | O10 | full sample |  | pre_vs_post |  | Table 4 | In T1, T versus C_prior on Incomplete differential diagnosis | p. 4 ✓ “and the incidence of incomplete differential diagnosis decreased from 46.4% to 16.1%” |
| E28 | T1 | T1 vs C2 | O11 | full sample |  | pre_vs_post |  | Table 6 | In T1, T versus C_prior on Average time for writing medical records | p. 5 ✓ “The intervention cohort showed significantly reduced medical record writing time (from 48.3 min to 39.7 min, P < 0.01) while documentation quality improved.” |
| E29 | T1 | T1 vs C3 | O12 | full sample |  | other |  | Table 6 | In T1, T versus None_Ref on Considered the system helpful or very helpful | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system “helpful” or “very helpful”” |
| E30 | T1 | T1 vs C3 | O13 | full sample |  | other |  | Table 6 | In T1, T versus None_Ref on Considered feedback timely and targeted | p. 5 ✓ “90.2% believed the feedback was timely and targeted” |
| E31 | T1 | T1 vs C3 | O14 | full sample |  | other |  | Table 6 | In T1, T versus None_Ref on Willing to continue using the system | p. 5 ✓ “and 87.5% were willing to continue using the system in future clinical learning” |

## b. The exhibits as printed

### Table 1 (p. 4) — Baseline characteristics

Cells found on the page: 39/39 (table_cells).

| Index | Intelligent tutoring system group | Control group | Statistical measures | P value |
|---|---|---|---|---|
| Sample size | 120 | 120 | - | - |
| Age (years) - x ±s | 26.3 ± 2.1 | 26.5 ± 2.3 | t = 0.73 | 0.47 |
| Gender (male/female, n) | 68/52 | 65/55 | χ²=0.31 | 0.58 |
| Education (n, %) |  |  |  |  |
| Undergraduate | 45 (37.5) | 48 (40.0) |  |  |
| Master | 62 (51.7) | 59 (49.2) | χ²=0.42 | 0.81 |
| Doctorate | 13 (10.8) | 13 (10.8) |  |  |
| Training year (n, %) |  |  |  |  |
| PGY1 | 42 (35.0) | 40 (33.3) |  |  |
| PGY2 | 46 (38.3) | 48 (40.0) | χ²=0.21 | 0.90 |
| PGY3 | 32 (26.7) | 32 (26.7) |  |  |
| Professional composition (n, %) |  |  |  |  |
| Internal Medicine | 71 (59.2) | 69 (57.5) | χ²=0.08 | 0.78 |
| Surgery | 49 (40.8) | 51 (42.5) |  |  |
| Medical record writing score | 68.4 ± 6.7 | 67.9 ± 7.1 | t = 0.41 | 0.68 |

### Table 2 (p. 4) — Total score changes

Cells found on the page: 14/14 (table_cells).

| Group | Sample size | Before intervention | After intervention | Score improvement |
|---|---|---|---|---|
| Intelligent tutoring system group | 120 | 68.4 ± 6.7 | 82.6 ± 5.9 | 14.2 ± 6.1 |
| Control group | 120 | 67.9 ± 7.1 | 73.1 ± 6.8 | 5.2 ± 5.4 |
| T value | - | 0.41 | 10.52 | 7.89 |
| P value | - | 0.68 | < 0.001 | < 0.001 |

### Table 3 (p. 4) — Quality of each dimension

Cells found on the page: 25/25 (table_cells).

| Index | Intelligent tutoring system group | Control group | T value | P value |
|---|---|---|---|---|
| Completeness of medical history collection (20 points) | 14.8 ± 1.6 | 12.9 ± 1.8 | 7.58 | < 0.001 |
| Records of physical examination and auxiliary examinations (15 points) | 11.2 ± 1.3 | 10.4 ± 1.5 | 4.02 | < 0.001 |
| Diagnostic analysis and differential diagnosis (25 points) | 17.2 ± 1.9 | 14.3 ± 2.1 | 9.82 | < 0.001 |
| Reasonableness of the treatment plan (25 points) | 16.9 ± 1.7 | 14.8 ± 1.9 | 7.94 | < 0.001 |
| Standardization of medical record format (15 points) | 12.5 ± 1.2 | 11.7 ± 1.4 | 4.25 | < 0.001 |

### Table 4 (p. 4) — Error occurrence situations

Cells found on the page: 18/18 (table_cells).

| Error types | Group | Before intervention | After intervention |
|---|---|---|---|
| Missing key medical history elements | Intelligent tutoring system group | 39 (32.5) | 13 (10.8) |
|  | Control group | 38 (31.7) | 31 (25.8) |
|  | P value | 0.89 | < 0.01 |
| Insufficient diagnostic evidence | Intelligent tutoring system group | 49 (40.8) | 17 (14.2) |
|  | Control group | 50 (41.7) | 42 (35.0) |
|  | P value | 0.89 | < 0.001 |
| Incomplete differential diagnosis | Intelligent tutoring system group | 56 (46.7) | 19 (15.8) |
|  | Control group | 55 (45.8) | 48 (40.0) |
|  | P value | 0.91 | < 0.001 |

### Table 5 (p. 4) — Subgroup analysis by training year

Cells found on the page: 23/23 (table_cells).

| Training year | Medical record standardization | History taking | Documented diagnostic analysis | Treatment planning |
|---|---|---|---|---|
| PGY1(n = 42) | 5.1 ± 2.3 | 4.8 ± 2.0 | 4.2 ± 2.2 | 3.9 ± 2.0 |
| PGY2(n = 46) | 3.8 ± 2.1 | 3.9 ± 1.8 | 5.3 ± 2.4 | 4.7 ± 2.1 |
| PGY3(n = 32) | 3.2 ± 1.9 | 3.5 ± 1.7 | 5.6 ± 2.4 | 5.1 ± 2.2 |
| F value | 8.64 | 5.42 | 3.87 | 3.25 |
| P value | < 0.001 | < 0.01 | < 0.05 | < 0.05 |

### Table 6 (p. 5) — Satisfaction survey

Cells found on the page: 9/9 (table_cells).

| Index | Result | P value |
|---|---|---|
| Average time for writing medical records (min, x̄±s) |  |  |
| Intelligent tutoring system group (before intervention) | 48.3 ± 9.6 | < 0.001 |
| Intelligent tutoring system group (after intervention) | 39.7 ± 8.4 |  |
| Control group (pre-intervention) | 47.5 ± 10.1 | 0.21 |
| Control group (post-intervention) | 45.9 ± 9.8 |  |
| Satisfaction evaluation (intelligent tutoring system group) |  |  |
| Considered the system helpful or very helpful | 111/120 (92.5) |  |
| Considered feedback timely and targeted | 108/120 (90.0) |  |
| Willing to continue using the system | 105/120 (87.5) |  |

### Table 7 (p. 5) — Multifactor regression

Cells found on the page: 39/39 (table_cells).

| Index (β) | Standard error | Standardized coefficient | T value | 95% CI | P value |
|---|---|---|---|---|---|
| Use of intelligent tutoring system (Yes vs. No) | 0.48 | 0.09 | 0.52 | 5.33 | 0.31 ~ 0.65 | < 0.001 |
| Baseline score (per 1-point increase) | -0.29 | 0.10 | -0.28 | -2.90 | -0.49~-0.09 | 0.004 |
| Training year (PGY2 vs. PGY1) | 0.12 | 0.14 | 0.09 | 0.86 | -0.16 ~ 0.40 | 0.39 |
| Training year (PGY3 vs. PGY1) | 0.15 | 0.16 | 0.11 | 0.94 | -0.17 ~ 0.47 | 0.35 |
| Educational level (Master’s vs. Bachelor’s) | 0.08 | 0.13 | 0.06 | 0.62 | -0.18 ~ 0.34 | 0.54 |
| Educational level (Doctoral vs. Bachelor’s) | 0.11 | 0.21 | 0.05 | 0.52 | -0.30 ~ 0.52 | 0.60 |

### Fig. 1 (p. 3) — System architecture diagram

Flowchart showing system architecture without explicit data points estimating an effect or describing an arm.

### Numbers stated in the text

- p. 2 ✓ “A total of 247 resident physicians were enrolled, with 7 participants withdrawing during follow-up, resulting in 240 individuals being included in the analysis.” — total study sample size
- p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” — sample sizes of the two study arms
- p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points, with no statistically significant difference (P = 0.68).” — baseline total medical record writing scores
- p. 2 ✓ “After the 6-month educational intervention, the total score for the intelligent tutoring system cohort increased to (82.6 ± 5.9) points, representing an improvement of (14.2 ± 6.1) points from baseline.” — intervention group outcome and score improvement
- p. 2 ✓ “The control cohort’s score increased to (73.1 ± 6.8) points, representing an improvement of (5.2 ± 5.4) points from baseline.” — control group outcome and score improvement
- p. 1 ✓ “The between-cohort mean difference in change scores was 9.0 points (95% CI, 7.5–10.5), corresponding to a large standardized effect size (Cohen’s d = 1.56).” — difference in improvement between cohorts
- p. 3 ✓ “The difference in improvement between cohorts was statistically significant (t = 7.89, P < 0.001).” — statistical significance of difference in improvement
- p. 3 ✓ “After the intervention, the intelligent tutoring system group scored significantly higher on several core dimensions of medical record writing compared with the control group, including completeness of medical history collection [(14.8 ± 1.6) points vs. (12.9 ± 1.8) points, P < 0.001], diagnostic analysis and differential diagnosis [(17.2 ± 1.9) points vs. (14.3 ± 2.1) points, P < 0.001], and the reasonableness of treatment plans [(16.9 ± 1.7) points vs. (14.8 ± 1.9) points, P < 0.001].” — domain-specific documentation scores after intervention
- p. 4 ✓ “After the intervention, the incidence of missing key historical elements in the intelligent tutoring system group decreased from 32.1% to 10.7%, the incidence of insufficient diagnostic basis decreased from 41.1% to 14.3%, and the incidence of incomplete differential diagnosis decreased from 46.4% to 16.1%, all of which were statistically significant ( P < 0.01).” — decrease in documentation errors in the intervention group
- p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions [improvements were (5.1 ± 2.3) points and (4.8 ± 2.0) points, respectively]; PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality, with PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05) (see Table 5).” — score improvement by training year subgroups
- p. 5 ✓ “Compared with the control group, the average time required by residents in the intelligent tutoring system group to write a complete inpatient medical record was shortened from (48.3 ± 9.6) min to (39.7 ± 8.4) min, while the control group showed no significant change [(47.5 ± 10.1) min to (45.9 ± 9.8) min, P = 0.21].” — writing time differences between groups
- p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system “helpful” or “very helpful” , 90.2% believed the feedback was timely and targeted, and 87.5% were willing to continue using the system in future clinical learning (see Table 6).” — resident satisfaction and acceptance
- p. 5 ✓ “The results showed that using the intelligent tutoring system was an independent factor associated with improvement in medical record writing performance (β = 0.48, 95% CI: 0.31–0.65, P < 0.001), and the baseline score was negatively correlated with the magnitude of improvement (β = -0.29, P = 0.004).” — multifactor regression analysis of score improvement
- p. 5 ✓ “The intervention cohort showed significantly greater improvement in total medical record writing scores (14.2 points vs. 5.2 points, P < 0.001) compared with the control cohort.” — total score improvement comparison
- p. 5 ✓ “The intervention cohort showed significantly reduced medical record writing time (from 48.3 min to 39.7 min, P < 0.01) while documentation quality improved.” — reduction in medical record writing time
- p. 6 ✓ “Satisfaction surveys showed that 92.9% of trainees considered the system helpful, and 90.2% recognized the timeliness and relevance of feedback, indicating good user acceptance and potential as an autonomous learning tool [13, 15].” — resident satisfaction outcomes

## c. The estimates mapped to the estimands

### E1 — In T1, T versus C on Total medical record writing score, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 1, col Intelligent tutoring system group, row Medical record writing score | Raw baseline means | 120 | 67.9 | 7.1 | 120 | 68.4 | 6.7 | 240 |  |  |  |  |  |  |  | 0.68 | 0.41 |  | p. 4 ✓ “68.4 ± 6.7” | p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points, with no statistically significant difference (P = 0.68).” |

*Why est_E1 is the main estimate:* Baseline comparison in main characteristics table

### E2 — In T1, T versus C on Total medical record writing score, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 2, col After intervention, row Intelligent tutoring system group | Raw post-intervention means | 120 | 73.1 | 6.8 | 120 | 82.6 | 5.9 | 240 |  |  |  |  |  |  |  | < 0.001 | 10.52 |  | p. 4 ✓ “82.6 ± 5.9” | p. 2 ✓ “After the 6-month educational intervention, the total score for the intelligent tutoring system cohort increased to (82.6 ± 5.9) points” |

*Why est_E2 is the main estimate:* Main results table for post-intervention outcomes

### E3 — In T1, T versus C on Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 2, col Score improvement, row Intelligent tutoring system group | Raw difference in change scores | 120 | 5.2 | 5.4 | 120 | 14.2 | 6.1 | 240 | 9.0 | 9.0 | mean_difference | points |  | [7.5, 10.5] |  | < 0.001 | 7.89 |  | p. 4 ✓ “14.2 ± 6.1” | p. 1 ✓ “(between-group mean difference in change, 9.0 points; 95% CI, 7.5–10.5” |
| est_E3_2 | supporting | text | Standardized effect size (Cohen's d) |  |  |  |  |  |  | 240 | 1.56 | 1.56 | standardized_difference | SDs |  |  |  |  |  |  | p. 3 ✓ “corresponding to a large standardized effect size (Cohen’s d = 1.56).” |  |
| est_E3_3 | robustness | Table 7, col Index (β), row Use of intelligent tutoring system (Yes vs. No) | Multiple linear regression |  |  |  |  |  |  | 240 | 0.48 | 0.48 | regression_coefficient | points | 0.09 | [0.31, 0.65] |  | < 0.001 | 5.33 |  | p. 5 ✓ “0.48” | p. 5 ✓ “using the intelligent tutoring system was an independent factor associated with improvement in medical record writing performance (β = 0.48, 95% CI: 0.31–0.65, P < 0.001)” |

*Why est_E3_1 is the main estimate:* Primary result for the main outcome measure reported as a difference between groups

### E4 — In T1, T versus C on Completeness of medical history collection, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 3, col Intelligent tutoring system group, row Completeness of medical history collection (20 points) | Raw post-intervention means |  | 12.9 | 1.8 |  | 14.8 | 1.6 |  |  |  |  |  |  |  |  | < 0.001 | 7.58 |  | p. 4 ✓ “14.8 ± 1.6” |  |

*Why est_E4 is the main estimate:* Domain-specific quality dimensions main results

### E5 — In T1, T versus C_prior on Completeness of medical history collection, for PGY1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 5, col History taking, row PGY1(n = 42) | Pre-post change in the treated arm |  |  |  | 42 |  |  |  | 4.8 | 4.8 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “4.8 ± 2.0” | p. 4 ✓ “PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions [improvements were (5.1 ± 2.3) points and (4.8 ± 2.0) points, respectively]” |

*Why est_E5 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E6 — In T1, T versus C_prior on Completeness of medical history collection, for PGY2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 5, col History taking, row PGY2(n = 46) | Pre-post change in the treated arm |  |  |  | 46 |  |  |  | 3.9 | 3.9 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “3.9 ± 1.8” |  |

*Why est_E6 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E7 — In T1, T versus C_prior on Completeness of medical history collection, for PGY3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 5, col History taking, row PGY3(n = 32) | Pre-post change in the treated arm |  |  |  | 32 |  |  |  | 3.5 | 3.5 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “3.5 ± 1.7” |  |

*Why est_E7 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E8 — In T1, T versus C on Records of physical examination and auxiliary examinations, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 3, col Intelligent tutoring system group, row Records of physical examination and auxiliary examinations (15 points) | Raw post-intervention means |  | 10.4 | 1.5 |  | 11.2 | 1.3 |  |  |  |  |  |  |  |  | < 0.001 | 4.02 |  | p. 4 ✓ “11.2 ± 1.3” |  |

*Why est_E8 is the main estimate:* Domain-specific quality dimensions main results

### E9 — In T1, T versus C on Diagnostic analysis and differential diagnosis, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table 3, col Intelligent tutoring system group, row Diagnostic analysis and differential diagnosis (25 points) | Raw post-intervention means |  | 14.3 | 2.1 |  | 17.2 | 1.9 |  |  |  |  |  |  |  |  | < 0.001 | 9.82 |  | p. 4 ✓ “17.2 ± 1.9” |  |

*Why est_E9 is the main estimate:* Domain-specific quality dimensions main results

### E10 — In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 5, col Documented diagnostic analysis, row PGY1(n = 42) | Pre-post change in the treated arm |  |  |  | 42 |  |  |  | 4.2 | 4.2 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “4.2 ± 2.2” |  |

*Why est_E10 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E11 — In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table 5, col Documented diagnostic analysis, row PGY2(n = 46) | Pre-post change in the treated arm |  |  |  | 46 |  |  |  | 5.3 | 5.3 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “5.3 ± 2.4” |  |

*Why est_E11 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E12 — In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 5, col Documented diagnostic analysis, row PGY3(n = 32) | Pre-post change in the treated arm |  |  |  | 32 |  |  |  | 5.6 | 5.6 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “5.6 ± 2.4” |  |

*Why est_E12 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E13 — In T1, T versus C_prior on Diagnostic analysis and differential diagnosis, for PGY3 vs junior residents

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Subgroup interaction on change scores |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.05 |  |  | p. 4 ✓ “with PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05)” |  |

*Why est_E13 is the main estimate:* Interaction contrast directly mentioned in text

### E14 — In T1, T versus C on Reasonableness of the treatment plan, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 3, col Intelligent tutoring system group, row Reasonableness of the treatment plan (25 points) | Raw post-intervention means |  | 14.8 | 1.9 |  | 16.9 | 1.7 |  |  |  |  |  |  |  |  | < 0.001 | 7.94 |  | p. 4 ✓ “16.9 ± 1.7” |  |

*Why est_E14 is the main estimate:* Domain-specific quality dimensions main results

### E15 — In T1, T versus C_prior on Reasonableness of the treatment plan, for PGY1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 5, col Treatment planning, row PGY1(n = 42) | Pre-post change in the treated arm |  |  |  | 42 |  |  |  | 3.9 | 3.9 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “3.9 ± 2.0” |  |

*Why est_E15 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E16 — In T1, T versus C_prior on Reasonableness of the treatment plan, for PGY2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 5, col Treatment planning, row PGY2(n = 46) | Pre-post change in the treated arm |  |  |  | 46 |  |  |  | 4.7 | 4.7 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “4.7 ± 2.1” |  |

*Why est_E16 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E17 — In T1, T versus C_prior on Reasonableness of the treatment plan, for PGY3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 5, col Treatment planning, row PGY3(n = 32) | Pre-post change in the treated arm |  |  |  | 32 |  |  |  | 5.1 | 5.1 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “5.1 ± 2.2” |  |

*Why est_E17 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E18 — In T1, T versus C on Standardization of medical record format, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 3, col Intelligent tutoring system group, row Standardization of medical record format (15 points) | Raw post-intervention means |  | 11.7 | 1.4 |  | 12.5 | 1.2 |  |  |  |  |  |  |  |  | < 0.001 | 4.25 |  | p. 4 ✓ “12.5 ± 1.2” |  |

*Why est_E18 is the main estimate:* Domain-specific quality dimensions main results

### E19 — In T1, T versus C_prior on Standardization of medical record format, for PGY1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 5, col Medical record standardization, row PGY1(n = 42) | Pre-post change in the treated arm |  |  |  | 42 |  |  |  | 5.1 | 5.1 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “5.1 ± 2.3” |  |

*Why est_E19 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E20 — In T1, T versus C_prior on Standardization of medical record format, for PGY2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table 5, col Medical record standardization, row PGY2(n = 46) | Pre-post change in the treated arm |  |  |  | 46 |  |  |  | 3.8 | 3.8 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “3.8 ± 2.1” |  |

*Why est_E20 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E21 — In T1, T versus C_prior on Standardization of medical record format, for PGY3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table 5, col Medical record standardization, row PGY3(n = 32) | Pre-post change in the treated arm |  |  |  | 32 |  |  |  | 3.2 | 3.2 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “3.2 ± 1.9” |  |

*Why est_E21 is the main estimate:* Subgroup analysis reported as pre-post improvements

### E22 — In T1, T versus C on Missing key medical history elements, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Table 4, col Before intervention, row Missing key medical history elements | Raw difference between groups at baseline |  | 31.7 |  |  | 32.5 |  |  |  |  |  |  |  |  |  | 0.89 |  |  | p. 4 ✓ “39 (32.5)” |  |

*Why est_E22 is the main estimate:* Baseline check of documentation errors

### E23 — In T1, T versus C_prior on Missing key medical history elements

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Table 4, col After intervention, row Intelligent tutoring system group | Pre-post change in the treated arm |  | 32.5 |  |  | 10.8 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “13 (10.8)” | p. 4 ✓ “After the intervention, the incidence of missing key historical elements in the intelligent tutoring system group decreased from 32.1% to 10.7% ... all of which were statistically significant ( P < 0.01).” |

*Why est_E23 is the main estimate:* Pre-post changes in common errors

### E24 — In T1, T versus C on Insufficient diagnostic evidence, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Table 4, col Before intervention, row Insufficient diagnostic evidence | Raw difference between groups at baseline |  | 41.7 |  |  | 40.8 |  |  |  |  |  |  |  |  |  | 0.89 |  |  | p. 4 ✓ “49 (40.8)” |  |

*Why est_E24 is the main estimate:* Baseline check of documentation errors

### E25 — In T1, T versus C_prior on Insufficient diagnostic evidence

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Table 4, col After intervention, row Intelligent tutoring system group | Pre-post change in the treated arm |  | 40.8 |  |  | 14.2 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “17 (14.2)” |  |

*Why est_E25 is the main estimate:* Pre-post changes in common errors

### E26 — In T1, T versus C on Incomplete differential diagnosis, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | Table 4, col Before intervention, row Incomplete differential diagnosis | Raw difference between groups at baseline |  | 45.8 |  |  | 46.7 |  |  |  |  |  |  |  |  |  | 0.91 |  |  | p. 4 ✓ “56 (46.7)” |  |

*Why est_E26 is the main estimate:* Baseline check of documentation errors

### E27 — In T1, T versus C_prior on Incomplete differential diagnosis

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | Table 4, col After intervention, row Intelligent tutoring system group | Pre-post change in the treated arm |  | 46.7 |  |  | 15.8 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “19 (15.8)” |  |

*Why est_E27 is the main estimate:* Pre-post changes in common errors

### E28 — In T1, T versus C_prior on Average time for writing medical records

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Table 6, col Result, row Intelligent tutoring system group (after intervention) | Pre-post change in the treated arm |  | 48.3 | 9.6 |  | 39.7 | 8.4 |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 5 ✓ “39.7 ± 8.4” |  |

*Why est_E28 is the main estimate:* Impact on writing efficiency pre and post intervention

### E29 — In T1, T versus None_Ref on Considered the system helpful or very helpful

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Considered the system helpful or very helpful | Descriptive percentage |  |  |  | 120 | 92.5 |  | 120 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “111/120 (92.5)” | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system “helpful” or “very helpful”” |

*Why est_E29 is the main estimate:* Descriptive survey outcome

### E30 — In T1, T versus None_Ref on Considered feedback timely and targeted

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Considered feedback timely and targeted | Descriptive percentage |  |  |  | 120 | 90.0 |  | 120 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “108/120 (90.0)” |  |

*Why est_E30 is the main estimate:* Descriptive survey outcome

### E31 — In T1, T versus None_Ref on Willing to continue using the system

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31 | main | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Willing to continue using the system | Descriptive percentage |  |  |  | 120 | 87.5 |  | 120 |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “105/120 (87.5)” |  |

*Why est_E31 is the main estimate:* Descriptive survey outcome

### Effect estimates in the exhibits that belong to no estimand

- Table 4, row P value, column After intervention for Missing key medical history elements: T vs C on Missing key medical history elements at After intervention
- Table 4, row P value, column After intervention for Insufficient diagnostic evidence: T vs C on Insufficient diagnostic evidence at After intervention
- Table 4, row P value, column After intervention for Incomplete differential diagnosis: T vs C on Incomplete differential diagnosis at After intervention
- Table 5, rows F value and P value: Differences in improvement among training years (PGY1, PGY2, PGY3)
- Table 6, row Control group (post-intervention), column P value: C pre vs post on Average time for writing medical records
- Table 7, rows for covariates (Baseline score, Training year, Educational level): Effects of baseline covariates on score improvement
- text, Although there was a slight decrease in the incidence of these errors in the control group, the difference was not statistically significant ( P > 0.05): C pre vs post on incidence of common medical record writing errors
- Table 2, row Control group, column Score improvement: C pre vs post on Total medical record writing score

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "quasi_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["private_admin_data"] (p. 6 ✓) |
| period_start_year | 2025 (p. 6 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 6 ✓) |
| period_end_month | 12 |
| sample_size | 240 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Quasi-experiment where cohorts were assigned by existing teaching arrangements, evaluating improvements in medical record writing." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Medical record writing" |
| task_label | "analytical_problem_solving" (p. 2 ✓) |
| soc_major_group | "29" (p. 1 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "The primary task was the writing of the clinical notes themselves, which requires significant clinical reasoning (diagnostic and treatment planning)." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "traditional teaching control group" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 120 (p. 2 ✓) |
| arm_description | "Standard education alone without the intelligent tutoring system." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Intelligent tutoring system group (before intervention)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 2 ✓) |
| sample_population | "resident physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 120 (p. 2 ✓) |
| arm_description | "Baseline state before receiving the 6-month educational intervention with the intelligent tutoring system." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "resident physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "A dummy reference arm for descriptive survey outcomes with no comparison group." (p. 5 ✓) |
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
| arm_label | "Intelligent tutoring system group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "intelligent tutoring system group" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 120 (p. 2 ✓) |
| arm_description | "Used the LLM medical record writing intelligent tutoring system in addition to standard education." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "large language models" (p. 1 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| ai_use_required | "required" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 64 result row(s) (31 reference-arm rows, 62 marked main). Quotes found: 156/156.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total medical record writing score | full sample | Before intervention | reference | ✓ | 120 | 67.9 | 7.1 |  |  |  | Table 1, col Intelligent tutoring system group, row Medical record writing score |
| T1 | T1 | C | Total medical record writing score | full sample | Before intervention | main | ✓ | 120 | 68.4 | 6.7 |  |  | 0.68 | Table 1, col Intelligent tutoring system group, row Medical record writing score |
| T1 | C |  | Total medical record writing score | full sample | After intervention | reference | ✓ | 120 | 73.1 | 6.8 |  |  |  | Table 2, col After intervention, row Intelligent tutoring system group |
| T1 | T1 | C | Total medical record writing score | full sample | After intervention | main | ✓ | 120 | 82.6 | 5.9 |  |  | < 0.001 | Table 2, col After intervention, row Intelligent tutoring system group |
| T1 | C |  | Score improvement | full sample |  | reference | ✓ | 120 | 5.2 | 5.4 |  |  |  | Table 2, col Score improvement, row Intelligent tutoring system group |
| T1 | T1 | C | Score improvement | full sample |  | main | ✓ | 120 | 14.2 | 6.1 | 9.0 |  | < 0.001 | Table 2, col Score improvement, row Intelligent tutoring system group |
| T1 | T1 | C | Score improvement | full sample |  | supporting |  |  |  |  | 1.56 |  |  | text |
| T1 | T1 | C | Score improvement | full sample |  | robustness |  |  |  |  | 0.48 | 0.09 | < 0.001 | Table 7, col Index (β), row Use of intelligent tutoring system (Yes vs. No) |
| T1 | C |  | Completeness of medical history collection | full sample | After intervention | reference | ✓ |  | 12.9 | 1.8 |  |  |  | Table 3, col Intelligent tutoring system group, row Completeness of medical history collection (20 points) |
| T1 | T1 | C | Completeness of medical history collection | full sample | After intervention | main | ✓ |  | 14.8 | 1.6 |  |  | < 0.001 | Table 3, col Intelligent tutoring system group, row Completeness of medical history collection (20 points) |
| T1 | C2 |  | Completeness of medical history collection | PGY1 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col History taking, row PGY1(n = 42) |
| T1 | T1 | C2 | Completeness of medical history collection | PGY1 |  | main | ✓ | 42 |  |  | 4.8 |  |  | Table 5, col History taking, row PGY1(n = 42) |
| T1 | C2 |  | Completeness of medical history collection | PGY2 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col History taking, row PGY2(n = 46) |
| T1 | T1 | C2 | Completeness of medical history collection | PGY2 |  | main | ✓ | 46 |  |  | 3.9 |  |  | Table 5, col History taking, row PGY2(n = 46) |
| T1 | C2 |  | Completeness of medical history collection | PGY3 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col History taking, row PGY3(n = 32) |
| T1 | T1 | C2 | Completeness of medical history collection | PGY3 |  | main | ✓ | 32 |  |  | 3.5 |  |  | Table 5, col History taking, row PGY3(n = 32) |
| T1 | C |  | Records of physical examination and auxiliary examinations | full sample | After intervention | reference | ✓ |  | 10.4 | 1.5 |  |  |  | Table 3, col Intelligent tutoring system group, row Records of physical examination and auxiliary examinations (15 points) |
| T1 | T1 | C | Records of physical examination and auxiliary examinations | full sample | After intervention | main | ✓ |  | 11.2 | 1.3 |  |  | < 0.001 | Table 3, col Intelligent tutoring system group, row Records of physical examination and auxiliary examinations (15 points) |
| T1 | C |  | Diagnostic analysis and differential diagnosis | full sample | After intervention | reference | ✓ |  | 14.3 | 2.1 |  |  |  | Table 3, col Intelligent tutoring system group, row Diagnostic analysis and differential diagnosis (25 points) |
| T1 | T1 | C | Diagnostic analysis and differential diagnosis | full sample | After intervention | main | ✓ |  | 17.2 | 1.9 |  |  | < 0.001 | Table 3, col Intelligent tutoring system group, row Diagnostic analysis and differential diagnosis (25 points) |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | PGY1 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Documented diagnostic analysis, row PGY1(n = 42) |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | PGY1 |  | main | ✓ | 42 |  |  | 4.2 |  |  | Table 5, col Documented diagnostic analysis, row PGY1(n = 42) |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | PGY2 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Documented diagnostic analysis, row PGY2(n = 46) |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | PGY2 |  | main | ✓ | 46 |  |  | 5.3 |  |  | Table 5, col Documented diagnostic analysis, row PGY2(n = 46) |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | PGY3 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Documented diagnostic analysis, row PGY3(n = 32) |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | PGY3 |  | main | ✓ | 32 |  |  | 5.6 |  |  | Table 5, col Documented diagnostic analysis, row PGY3(n = 32) |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | PGY3 vs junior residents |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | PGY3 vs junior residents |  | main | ✓ |  |  |  |  |  | < 0.05 | text |
| T1 | C |  | Reasonableness of the treatment plan | full sample | After intervention | reference | ✓ |  | 14.8 | 1.9 |  |  |  | Table 3, col Intelligent tutoring system group, row Reasonableness of the treatment plan (25 points) |
| T1 | T1 | C | Reasonableness of the treatment plan | full sample | After intervention | main | ✓ |  | 16.9 | 1.7 |  |  | < 0.001 | Table 3, col Intelligent tutoring system group, row Reasonableness of the treatment plan (25 points) |
| T1 | C2 |  | Reasonableness of the treatment plan | PGY1 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Treatment planning, row PGY1(n = 42) |
| T1 | T1 | C2 | Reasonableness of the treatment plan | PGY1 |  | main | ✓ | 42 |  |  | 3.9 |  |  | Table 5, col Treatment planning, row PGY1(n = 42) |
| T1 | C2 |  | Reasonableness of the treatment plan | PGY2 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Treatment planning, row PGY2(n = 46) |
| T1 | T1 | C2 | Reasonableness of the treatment plan | PGY2 |  | main | ✓ | 46 |  |  | 4.7 |  |  | Table 5, col Treatment planning, row PGY2(n = 46) |
| T1 | C2 |  | Reasonableness of the treatment plan | PGY3 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Treatment planning, row PGY3(n = 32) |
| T1 | T1 | C2 | Reasonableness of the treatment plan | PGY3 |  | main | ✓ | 32 |  |  | 5.1 |  |  | Table 5, col Treatment planning, row PGY3(n = 32) |
| T1 | C |  | Standardization of medical record format | full sample | After intervention | reference | ✓ |  | 11.7 | 1.4 |  |  |  | Table 3, col Intelligent tutoring system group, row Standardization of medical record format (15 points) |
| T1 | T1 | C | Standardization of medical record format | full sample | After intervention | main | ✓ |  | 12.5 | 1.2 |  |  | < 0.001 | Table 3, col Intelligent tutoring system group, row Standardization of medical record format (15 points) |
| T1 | C2 |  | Standardization of medical record format | PGY1 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Medical record standardization, row PGY1(n = 42) |
| T1 | T1 | C2 | Standardization of medical record format | PGY1 |  | main | ✓ | 42 |  |  | 5.1 |  |  | Table 5, col Medical record standardization, row PGY1(n = 42) |
| T1 | C2 |  | Standardization of medical record format | PGY2 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Medical record standardization, row PGY2(n = 46) |
| T1 | T1 | C2 | Standardization of medical record format | PGY2 |  | main | ✓ | 46 |  |  | 3.8 |  |  | Table 5, col Medical record standardization, row PGY2(n = 46) |
| T1 | C2 |  | Standardization of medical record format | PGY3 |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Medical record standardization, row PGY3(n = 32) |
| T1 | T1 | C2 | Standardization of medical record format | PGY3 |  | main | ✓ | 32 |  |  | 3.2 |  |  | Table 5, col Medical record standardization, row PGY3(n = 32) |
| T1 | C |  | Missing key medical history elements | full sample | Before intervention | reference | ✓ |  | 31.7 |  |  |  |  | Table 4, col Before intervention, row Missing key medical history elements |
| T1 | T1 | C | Missing key medical history elements | full sample | Before intervention | main | ✓ |  | 32.5 |  |  |  | 0.89 | Table 4, col Before intervention, row Missing key medical history elements |
| T1 | C2 |  | Missing key medical history elements | full sample |  | reference | ✓ |  | 32.5 |  |  |  |  | Table 4, col After intervention, row Intelligent tutoring system group |
| T1 | T1 | C2 | Missing key medical history elements | full sample |  | main | ✓ |  | 10.8 |  |  |  | < 0.01 | Table 4, col After intervention, row Intelligent tutoring system group |
| T1 | C |  | Insufficient diagnostic evidence | full sample | Before intervention | reference | ✓ |  | 41.7 |  |  |  |  | Table 4, col Before intervention, row Insufficient diagnostic evidence |
| T1 | T1 | C | Insufficient diagnostic evidence | full sample | Before intervention | main | ✓ |  | 40.8 |  |  |  | 0.89 | Table 4, col Before intervention, row Insufficient diagnostic evidence |
| T1 | C2 |  | Insufficient diagnostic evidence | full sample |  | reference | ✓ |  | 40.8 |  |  |  |  | Table 4, col After intervention, row Intelligent tutoring system group |
| T1 | T1 | C2 | Insufficient diagnostic evidence | full sample |  | main | ✓ |  | 14.2 |  |  |  | < 0.01 | Table 4, col After intervention, row Intelligent tutoring system group |
| T1 | C |  | Incomplete differential diagnosis | full sample | Before intervention | reference | ✓ |  | 45.8 |  |  |  |  | Table 4, col Before intervention, row Incomplete differential diagnosis |
| T1 | T1 | C | Incomplete differential diagnosis | full sample | Before intervention | main | ✓ |  | 46.7 |  |  |  | 0.91 | Table 4, col Before intervention, row Incomplete differential diagnosis |
| T1 | C2 |  | Incomplete differential diagnosis | full sample |  | reference | ✓ |  | 46.7 |  |  |  |  | Table 4, col After intervention, row Intelligent tutoring system group |
| T1 | T1 | C2 | Incomplete differential diagnosis | full sample |  | main | ✓ |  | 15.8 |  |  |  | < 0.01 | Table 4, col After intervention, row Intelligent tutoring system group |
| T1 | C2 |  | Average time for writing medical records | full sample |  | reference | ✓ |  | 48.3 | 9.6 |  |  |  | Table 6, col Result, row Intelligent tutoring system group (after intervention) |
| T1 | T1 | C2 | Average time for writing medical records | full sample |  | main | ✓ |  | 39.7 | 8.4 |  |  | < 0.001 | Table 6, col Result, row Intelligent tutoring system group (after intervention) |
| T1 | C3 |  | Considered the system helpful or very helpful | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Considered the system helpful or very helpful |
| T1 | T1 | C3 | Considered the system helpful or very helpful | full sample |  | main | ✓ | 120 | 92.5 |  |  |  |  | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Considered the system helpful or very helpful |
| T1 | C3 |  | Considered feedback timely and targeted | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Considered feedback timely and targeted |
| T1 | T1 | C3 | Considered feedback timely and targeted | full sample |  | main | ✓ | 120 | 90.0 |  |  |  |  | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Considered feedback timely and targeted |
| T1 | C3 |  | Willing to continue using the system | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Willing to continue using the system |
| T1 | T1 | C3 | Willing to continue using the system | full sample |  | main | ✓ | 120 | 87.5 |  |  |  |  | Table 6, panel Satisfaction evaluation (intelligent tutoring system group), col Result, row Willing to continue using the system |

### Checks: 15 failing, 123 warnings

- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 12.9 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 1.8 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 10.4 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 1.5 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 14.3 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 2.1 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 14.8 does not appear in its quote
- **fail** `tasks[0].results[28].stats:sd` number_not_in_quote: sd = 1.9 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 11.7 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 1.4 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 32.5 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 40.8 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 46.7 does not appear in its quote
- **fail** `estimates[est_E3_1]` source_cell_mismatch: effect 9.0 is not printed in the cited cell “14.2 ± 6.1” (Table 2, row “Intelligent tutoring system group”, column “Score improvement”)
- **fail** `estimates[est_E3_3]` source_cell_mismatch: effect 0.48 is not printed in the cited cell “Use of intelligent tutoring system (Yes vs. No)” (Table 7, row “Use of intelligent tutoring system (Yes vs. No)”, column “Index (β)”)
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 240 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 46 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 32 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 46 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 32 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 46 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 32 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 46 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 32 is on the cited page but not in the quote
- **warn** `estimates[est_E2]` number_not_in_source_row: mean_ref = 73.1 is not in the cited row “Intelligent tutoring system group” nor its SE row
- **warn** `estimates[est_E2]` number_not_in_source_row: sd_ref = 6.8 is not in the cited row “Intelligent tutoring system group” nor its SE row
- **warn** `estimates[est_E3_1]` number_not_in_source_row: ci_low = 7.5 is not in the cited row “Intelligent tutoring system group” nor its SE row
- **warn** `estimates[est_E3_1]` number_not_in_source_row: ci_high = 10.5 is not in the cited row “Intelligent tutoring system group” nor its SE row
- **warn** `estimates[est_E3_1]` number_not_in_source_row: mean_ref = 5.2 is not in the cited row “Intelligent tutoring system group” nor its SE row
- **warn** `estimates[est_E3_1]` number_not_in_source_row: sd_ref = 5.4 is not in the cited row “Intelligent tutoring system group” nor its SE row
- **warn** `estimates[est_E23]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'After intervention', 'row': 'Intelligent tutoring system group', 'page': 4}
- **warn** `estimates[est_E25]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'After intervention', 'row': 'Intelligent tutoring system group', 'page': 4}
- **warn** `estimates[est_E27]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'After intervention', 'row': 'Intelligent tutoring system group', 'page': 4}
- **warn** `estimates[est_E28]` number_not_in_source_row: mean_ref = 48.3 is not in the cited row “Intelligent tutoring system group (after intervention)” nor its SE row
- **warn** `estimates[est_E28]` number_not_in_source_row: sd_ref = 9.6 is not in the cited row “Intelligent tutoring system group (after intervention)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[2]` exhibit_row_unreferenced: row “T value” of Table 2 carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[3]` exhibit_row_unreferenced: row “P value” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Sample size” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Before intervention” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Control group” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[5]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[7]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[8]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Group” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “After intervention” of Table 4 is never cited although the panel is in use
- **info** `exhibits[Table 5].panels[0].rows[3]` exhibit_row_unreferenced: row “F value” of Table 5 carries coefficients but no estimate cites it
- **info** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “P value” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[1]` exhibit_row_unreferenced: row “Baseline score (per 1-point increase)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[2]` exhibit_row_unreferenced: row “Training year (PGY2 vs. PGY1)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[3]` exhibit_row_unreferenced: row “Training year (PGY3 vs. PGY1)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[4]` exhibit_row_unreferenced: row “Educational level (Master’s vs. Bachelor’s)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[5]` exhibit_row_unreferenced: row “Educational level (Doctoral vs. Bachelor’s)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].header[2]` exhibit_column_unreferenced: column “Standardized coefficient” of Table 7 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 14 of 14
- estimands: 31 in both runs, 0 only here, 0 only in r2
- estimates: 33 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 4/4, arms 32/32
- design cells over 0 runs and the primary: 46 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('private_admin_data',) by 2 of 3 readings; also ('experimental_data', 'private_admin_data') (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
