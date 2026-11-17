# Split extraction, a trial — Construction and application of an intelligent tutoring system for resident physicians’ medical record writing based on large language models (e71a3b81e5de)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 55,401 input and 88,582 output tokens, about $1.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Medical record writing | Resident physicians writing inpatient medical records, evaluated based on their documentation quality, errors, and time before and after a 6-month educational intervention. | Resident physicians in standardized training in internal medicine and surgery programs | p. 2 ✓ “The intervention cohort used the LLM medical record writing intelligent tutoring system in addition to standard education, while the control cohort received standard education alone.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Received standard education alone. | Resident physicians in the traditional teaching control group | 120 | p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” | p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” |
| C2 | T1 | yes | no_ai_prior | Intelligent tutoring system group (before intervention) | Standard education before the intervention. | Intelligent tutoring system group before the intervention | 120 | p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points” | p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points” |
| C3 | T1 | yes | none | No comparison | No comparison condition for descriptive survey results. | Intelligent tutoring system group | 120 |  | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system "helpful" or "very helpful"” |
| T1 | T1 |  |  | Intelligent tutoring system group | Used the LLM medical record writing intelligent tutoring system in addition to standard education. | Resident physicians in the intelligent tutoring system group | 120 | p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” | p. 2 ✓ “Among them, 120 were in the intelligent tutoring system group and 120 were in the traditional teaching control group.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total medical record writing score | points | up | performance | rating | productivity_quality | output | Evaluation form for the quality of inpatient medical records | p. 2 ✓ “The primary outcome was the total medical record writing score.” |
| O2 | Completeness of medical history collection | points | up | performance | rating | productivity_quality | output | Evaluation form for the quality of inpatient medical records | p. 3 ✓ “including completeness of medical history collection [(14.8 ± 1.6) points vs. (12.9 ± 1.8) points, P < 0.001]” |
| O3 | Records of physical examination and auxiliary examinations | points | up | performance | rating | productivity_quality | output | Evaluation form for the quality of inpatient medical records | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| O4 | Diagnostic analysis and differential diagnosis | points | up | performance | rating | productivity_quality | output | Evaluation form for the quality of inpatient medical records | p. 3 ✓ “diagnostic analysis and differential diagnosis [(17.2 ± 1.9) points vs. (14.3 ± 2.1) points, P < 0.001]” |
| O5 | Reasonableness of the treatment plan | points | up | performance | rating | productivity_quality | output | Evaluation form for the quality of inpatient medical records | p. 3 ✓ “the reasonableness of treatment plans [(16.9 ± 1.7) points vs. (14.8 ± 1.9) points, P < 0.001].” |
| O6 | Standardization of medical record format | points | up | performance | rating | productivity_quality | output | Evaluation form for the quality of inpatient medical records | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| O7 | Missing key medical history elements | incidence | down | performance | error_count | productivity_quality | output | Documentation error audits | p. 4 ✓ “the incidence of missing key historical elements in the intelligent tutoring system group decreased from 32.1% to 10.7%” |
| O8 | Insufficient diagnostic evidence | incidence | down | performance | error_count | productivity_quality | output | Documentation error audits | p. 4 ✓ “the incidence of insufficient diagnostic basis decreased from 41.1% to 14.3%” |
| O9 | Incomplete differential diagnosis | incidence | down | performance | error_count | productivity_quality | output | Documentation error audits | p. 4 ✓ “the incidence of incomplete differential diagnosis decreased from 46.4% to 16.1%” |
| O10 | Average time for writing medical records | min | down | performance | duration | productivity_time | worker | Writing-time records | p. 5 ✓ “group to write a complete inpatient medical record was shortened from (48.3 ± 9.6) min to (39.7 ± 8.4) min” |
| O11 | Considered the system helpful or very helpful | percentage | up | subjective |  | secondary_outcome | worker | Post-intervention resident satisfaction survey | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system "helpful" or "very helpful"” |
| O12 | Considered feedback timely and targeted | percentage | up | subjective |  | secondary_outcome | worker | Post-intervention resident satisfaction survey | p. 5 ✓ “90.2% believed the feedback was timely and targeted, and 87.5% were willing to continue using the system in future clinical learning” |
| O13 | Willing to continue using the system | percentage | up | subjective |  | secondary_outcome | worker | Post-intervention resident satisfaction survey | p. 5 ✓ “and 87.5% were willing to continue using the system in future clinical learning (see Table 6).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Before intervention | ai_vs_no_ai |  | Table 1, Table 2 | In T1, T1 versus C1 on O1, for full sample, at Before intervention | p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points, with no statistically significant difference” |
| E2 | T1 | T1 vs C | O1 | full sample | After intervention | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O1, for full sample, at After intervention | p. 3 ✓ “After the intervention, total scores also differed significantly between cohorts (P < 0.001) (see Table 2).” |
| E3 | T1 | T1 vs C | O1 | full sample | Score improvement | ai_vs_no_ai |  | Table 2, Table 7 | In T1, T1 versus C1 on O1, for full sample, at Score improvement | p. 3 ✓ “The difference in improvement between cohorts was statistically significant (t = 7.89, P < 0.001).” |
| E4 | T1 | T1 vs C | O2 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O2, for full sample, at After intervention | p. 3 ✓ “After the intervention, the intelligent tutoring system group scored significantly higher on several core dimensions of medical record writing compared with the control group, including completeness of medical history collection” |
| E5 | T1 | T1 vs C | O3 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O3, for full sample, at After intervention | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| E6 | T1 | T1 vs C | O4 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O4, for full sample, at After intervention | p. 3 ✓ “diagnostic analysis and differential diagnosis [(17.2 ± 1.9) points vs. (14.3 ± 2.1) points, P < 0.001]” |
| E7 | T1 | T1 vs C | O5 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O5, for full sample, at After intervention | p. 3 ✓ “the reasonableness of treatment plans [(16.9 ± 1.7) points vs. (14.8 ± 1.9) points, P < 0.001].” |
| E8 | T1 | T1 vs C | O6 | full sample | After intervention | ai_vs_no_ai |  | Table 3 | In T1, T1 versus C1 on O6, for full sample, at After intervention | p. 3 ✓ “Between-group differences in medical record formatting standards, physical examination, and auxiliary examination records were also statistically significant” |
| E9 | T1 | T1 vs C2 | O6 | PGY1 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O6, for PGY1, at Score improvement | p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E10 | T1 | T1 vs C2 | O6 | PGY2 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O6, for PGY2, at Score improvement | p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E11 | T1 | T1 vs C2 | O6 | PGY3 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O6, for PGY3, at Score improvement | p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E12 | T1 | T1 vs C2 | O2 | PGY1 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O2, for PGY1, at Score improvement | p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E13 | T1 | T1 vs C2 | O2 | PGY2 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O2, for PGY2, at Score improvement | p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E14 | T1 | T1 vs C2 | O2 | PGY3 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O2, for PGY3, at Score improvement | p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions” |
| E15 | T1 | T1 vs C2 | O4 | PGY1 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O4, for PGY1, at Score improvement | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E16 | T1 | T1 vs C2 | O4 | PGY2 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O4, for PGY2, at Score improvement | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E17 | T1 | T1 vs C2 | O4 | PGY3 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O4, for PGY3, at Score improvement | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E18 | T1 | T1 vs C2 | O5 | PGY1 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O5, for PGY1, at Score improvement | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E19 | T1 | T1 vs C2 | O5 | PGY2 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O5, for PGY2, at Score improvement | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E20 | T1 | T1 vs C2 | O5 | PGY3 | Score improvement | pre_vs_post |  | Table 5 | In T1, T1 versus C2 on O5, for PGY3, at Score improvement | p. 4 ✓ “PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality” |
| E21 | T1 | T1 vs C2 | O6 | training year subgroups | Score improvement | interaction |  | Table 5 | In T1, T1 versus C2 on O6, for training year subgroups, at Score improvement | p. 4 ✓ “PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05) (see Table 5).” |
| E22 | T1 | T1 vs C2 | O2 | training year subgroups | Score improvement | interaction |  | Table 5 | In T1, T1 versus C2 on O2, for training year subgroups, at Score improvement | p. 4 ✓ “PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05) (see Table 5).” |
| E23 | T1 | T1 vs C2 | O4 | training year subgroups | Score improvement | interaction |  | Table 5 | In T1, T1 versus C2 on O4, for training year subgroups, at Score improvement | p. 4 ✓ “PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05) (see Table 5).” |
| E24 | T1 | T1 vs C2 | O5 | training year subgroups | Score improvement | interaction |  | Table 5 | In T1, T1 versus C2 on O5, for training year subgroups, at Score improvement | p. 4 ✓ “PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05) (see Table 5).” |
| E25 | T1 | T1 vs C | O7 | full sample | Before intervention | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O7, for full sample, at Before intervention | p. 4 ✓ “Before the intervention, there was no statistically significant difference in the incidence of common medical record writing errors between the two groups.” |
| E26 | T1 | T1 vs C | O7 | full sample | After intervention | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O7, for full sample, at After intervention | p. 4 ✓ “Although there was a slight decrease in the incidence of these errors in the control group, the difference was not statistically significant (P > 0.05) (see Table 4).” |
| E27 | T1 | T1 vs C2 | O7 | full sample | After intervention | pre_vs_post |  | Table 4 | In T1, T1 versus C2 on O7, for full sample, at After intervention | p. 4 ✓ “the incidence of missing key historical elements in the intelligent tutoring system group decreased from 32.1% to 10.7%” |
| E28 | T1 | T1 vs C | O8 | full sample | Before intervention | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O8, for full sample, at Before intervention | p. 4 ✓ “Before the intervention, there was no statistically significant difference in the incidence of common medical record writing errors between the two groups.” |
| E29 | T1 | T1 vs C | O8 | full sample | After intervention | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O8, for full sample, at After intervention | p. 4 ✓ “Although there was a slight decrease in the incidence of these errors in the control group, the difference was not statistically significant (P > 0.05) (see Table 4).” |
| E30 | T1 | T1 vs C2 | O8 | full sample | After intervention | pre_vs_post |  | Table 4 | In T1, T1 versus C2 on O8, for full sample, at After intervention | p. 4 ✓ “the incidence of insufficient diagnostic basis decreased from 41.1% to 14.3%” |
| E31 | T1 | T1 vs C | O9 | full sample | Before intervention | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O9, for full sample, at Before intervention | p. 4 ✓ “Before the intervention, there was no statistically significant difference in the incidence of common medical record writing errors between the two groups.” |
| E32 | T1 | T1 vs C | O9 | full sample | After intervention | ai_vs_no_ai |  | Table 4 | In T1, T1 versus C1 on O9, for full sample, at After intervention | p. 4 ✓ “Although there was a slight decrease in the incidence of these errors in the control group, the difference was not statistically significant (P > 0.05) (see Table 4).” |
| E33 | T1 | T1 vs C2 | O9 | full sample | After intervention | pre_vs_post |  | Table 4 | In T1, T1 versus C2 on O9, for full sample, at After intervention | p. 4 ✓ “the incidence of incomplete differential diagnosis decreased from 46.4% to 16.1%” |
| E34 | T1 | T1 vs C2 | O10 | full sample | After intervention | pre_vs_post |  | Table 6 | In T1, T1 versus C2 on O10, for full sample, at After intervention | p. 5 ✓ “group to write a complete inpatient medical record was shortened from (48.3 ± 9.6) min to (39.7 ± 8.4) min” |
| E35 | T1 | T1 vs C | O10 | full sample | After intervention | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C1 on O10, for full sample, at After intervention | p. 5 ✓ “group to write a complete inpatient medical record was shortened from (48.3 ± 9.6) min to (39.7 ± 8.4) min, while the control group showed no significant change” |
| E36 | T1 | T1 vs C3 | O11 | full sample | After intervention | other |  | Table 6 | In T1, T1 versus C3 on O11, for full sample, at After intervention | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system "helpful" or "very helpful"” |
| E37 | T1 | T1 vs C3 | O12 | full sample | After intervention | other |  | Table 6 | In T1, T1 versus C3 on O12, for full sample, at After intervention | p. 5 ✓ “90.2% believed the feedback was timely and targeted, and 87.5% were willing to continue using the system in future clinical learning (see Table 6).” |
| E38 | T1 | T1 vs C3 | O13 | full sample | After intervention | other |  | Table 6 | In T1, T1 versus C3 on O13, for full sample, at After intervention | p. 5 ✓ “and 87.5% were willing to continue using the system in future clinical learning (see Table 6).” |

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
- p. 4 ✓ “intervention, the incidence of missing key historical ele ments in the intelligent tutoring system group decreased from 32.1% to 10.7%, the incidence of insufficient diag nostic basis decreased from 41.1% to 14.3%, and the incidence of incomplete differential diagnosis decreased from 46.4% to 16.1%, all of which were statistically sig nificant ( P < 0.01” — decrease in documentation errors in the intervention group
- p. 4 ✓ “Stratified analysis by training year showed that PGY1 residents had the greatest improvement in medical record writing standardization and history taking dimensions [improvements were (5.1 ± 2.3) points and (4.8 ± 2.0) points, respectively]; PGY2 and PGY3 residents showed greater improvement in documented diagnostic analysis and treatment plan rationality, with PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension, which was higher than that of junior residents (P < 0.05) (see Table 5).” — score improvement by training year subgroups
- p. 5 ✓ “Compared with the control group, the average time required by residents in the intelligent tutoring system group to write a complete inpatient medical record was shortened from (48.3 ± 9.6) min to (39.7 ± 8.4) min, while the control group showed no significant change [(47.5 ± 10.1) min to (45.9 ± 9.8) min, P = 0.21].” — writing time differences between groups
- p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system “helpful” or “very helpful” , 90.2% believed the feedback was timely and targeted, and 87.5% were willing to continue using the system in future clinical learning (see Table 6).” — resident satisfaction and acceptance
- p. 5 ✓ “The results showed that using the intelligent tutoring system was an independent factor associated with improvement in medical record writing performance (β = 0.48, 95% CI: 0.31–0.65, P < 0.001), and the baseline score was negatively correlated with the magnitude of improvement (β = -0.29, P = 0.004).” — multifactor regression analysis of score improvement
- p. 5 ✓ “The intervention cohort showed significantly greater improvement in total medical record writing scores (14.2 points vs. 5.2 points, P < 0.001) compared with the control cohort.” — total score improvement comparison
- p. 5 ✓ “The intervention cohort showed significantly reduced medical record writing time (from 48.3 min to 39.7 min, P < 0.01) while documentation quality improved.” — reduction in medical record writing time
- p. 6 ✓ “Satisfaction surveys showed that 92.9% of trainees considered the system helpful, and 90.2% recognized the timeliness and relevance of feedback, indicating good user acceptance and potential as an autonomous learning tool [13, 15].” — resident satisfaction outcomes

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C1 on O1, for full sample, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, col Before intervention | Comparison of baseline scores | 120 | 67.9 | 7.1 | 120 | 68.4 | 6.7 |  |  |  |  |  |  |  | 0.68 | 0.68 | 0.41 |  | p. 4 ✓ “T value 0.41 P value 0.68” | p. 2 ✓ “Before the intervention, the total medical record writing scores for the two groups of residents were (68.4 ± 6.7) points and (67.9 ± 7.1) points, with no statistically significant difference (P = 0.68).” |

*Why E1_1 is the main estimate:* Baseline total scores compared between groups.

### E2 — In T1, T1 versus C1 on O1, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, col After intervention | Comparison of post-intervention scores | 120 | 73.1 | 6.8 | 120 | 82.6 | 5.9 |  |  |  |  |  |  |  |  | < 0.001 | 10.52 |  | p. 4 ✓ “T value 10.52 P value < 0.001” | p. 3 ✓ “After the intervention, total scores also differed significantly between cohorts (P < 0.001) (see Table 2).” |

*Why E2_1 is the main estimate:* Post-intervention total scores compared between groups.

### E3 — In T1, T1 versus C1 on O1, for full sample, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Difference in change scores between cohorts |  |  |  |  |  |  |  | 9.0 | 9.0 | mean_difference | points |  | [7.5, 10.5] |  | < 0.001 | t = 7.89 |  | p. 3 ✓ “3 of 7 Yang et al. BMC Medical Education (2026) 26:1548 9.0 points (95% CI, 7.5–10.5), corresponding to a large standardized effect size (Cohen’s d = 1.56). The differ ence in improvement between cohorts was statistically significant (t = 7.89, P < 0.001” |  |
| E3_2 | supporting | Table 2, col Score improvement | Group means of score improvement | 120 | 5.2 | 5.4 | 120 | 14.2 | 6.1 |  |  |  |  |  |  |  |  | < 0.001 | 7.89 |  | p. 4 ✓ “T value 7.89 P value < 0.001” | p. 5 ✓ “The intervention cohort showed significantly greater improvement in total medical record writing scores (14.2 points vs. 5.2 points, P < 0.001) compared with the control cohort.” |
| E3_3 | robustness | Table 7, col Index (β), row Use of intelligent tutoring system (Yes vs. No) | Multifactor regression analysis |  |  |  |  |  |  |  | 0.48 | 0.48 | regression_coefficient |  | 0.09 | [0.31, 0.65] |  | < 0.001 | 5.33 |  | p. 5 ✓ “Use of intelligent tutoring system (Yes vs. No) 0.48 0.09 0.52 5.33 0.31 ~ 0.65 < 0.001” | p. 5 ✓ “The results showed that using the intelligent tutoring system was an independent factor associated with improvement in medical record writing performance (β = 0.48, 95% CI: 0.31–0.65, P < 0.001)” |

*Why E3_1 is the main estimate:* Highlighted in the text as the primary mean difference in change scores.

### E4 — In T1, T1 versus C1 on O2, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 3, row Completeness of medical history collection (20 points) | Domain score comparison |  | 12.9 | 1.8 |  | 14.8 | 1.6 |  |  |  |  |  |  |  |  | < 0.001 | 7.58 |  | p. 4 ✓ “Completeness of medical history collection (20 points) 14.8 ± 1.6 12.9 ± 1.8 7.58 < 0.001” | p. 3 ✓ “completeness of medical history collection [(14.8 ± 1.6) points vs. (12.9 ± 1.8) points, P < 0.001]” |

*Why E4_1 is the main estimate:* Main domain-specific comparison between cohorts.

### E5 — In T1, T1 versus C1 on O3, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 3, row Records of physical examination and auxiliary examinations (15 points) | Domain score comparison |  | 10.4 | 1.5 |  | 11.2 | 1.3 |  |  |  |  |  |  |  |  | < 0.001 | 4.02 |  | p. 4 ✓ “Records of physical examination and auxiliary examinations (15 points) 11.2 ± 1.3 10.4 ± 1.5 4.02 < 0.001” |  |

*Why E5_1 is the main estimate:* Main domain-specific comparison between cohorts.

### E6 — In T1, T1 versus C1 on O4, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 3, row Diagnostic analysis and differential diagnosis (25 points) | Domain score comparison |  | 14.3 | 2.1 |  | 17.2 | 1.9 |  |  |  |  |  |  |  |  | < 0.001 | 9.82 |  | p. 4 ✓ “Diagnostic analysis and differential diagnosis (25 points) 17.2 ± 1.9 14.3 ± 2.1 9.82 < 0.001” | p. 3 ✓ “diagnostic analysis and differential diagnosis [(17.2 ± 1.9) points vs. (14.3 ± 2.1) points, P < 0.001]” |

*Why E6_1 is the main estimate:* Main domain-specific comparison between cohorts.

### E7 — In T1, T1 versus C1 on O5, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 3, row Reasonableness of the treatment plan (25 points) | Domain score comparison |  | 14.8 | 1.9 |  | 16.9 | 1.7 |  |  |  |  |  |  |  |  | < 0.001 | 7.94 |  | p. 4 ✓ “Reasonableness of the treatment plan (25 points) 16.9 ± 1.7 14.8 ± 1.9 7.94 < 0.001” | p. 3 ✓ “reasonableness of treatment plans [(16.9 ± 1.7) points vs. (14.8 ± 1.9) points, P < 0.001]” |

*Why E7_1 is the main estimate:* Main domain-specific comparison between cohorts.

### E8 — In T1, T1 versus C1 on O6, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 3, row Standardization of medical record format (15 points) | Domain score comparison |  | 11.7 | 1.4 |  | 12.5 | 1.2 |  |  |  |  |  |  |  |  | < 0.001 | 4.25 |  | p. 4 ✓ “Standardization of medical record format (15 points) 12.5 ± 1.2 11.7 ± 1.4 4.25 < 0.001” |  |

*Why E8_1 is the main estimate:* Main domain-specific comparison between cohorts.

### E9 — In T1, T1 versus C2 on O6, for PGY1, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 5, col Medical record standardization, row PGY1(n = 42) | Subgroup mean score improvement |  |  |  | 42 |  |  |  | 5.1 | 5.1 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY1(n = 42) 5.1 ± 2.3” | p. 4 ✓ “improvements were (5.1 ± 2.3) points” |

*Why E9_1 is the main estimate:* Subgroup score improvement reported in the table.

### E10 — In T1, T1 versus C2 on O6, for PGY2, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 5, col Medical record standardization, row PGY2(n = 46) | Subgroup mean score improvement |  |  |  | 46 |  |  |  | 3.8 | 3.8 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY2(n = 46) 3.8 ± 2.1” |  |

*Why E10_1 is the main estimate:* Subgroup score improvement reported in the table.

### E11 — In T1, T1 versus C2 on O6, for PGY3, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 5, col Medical record standardization, row PGY3(n = 32) | Subgroup mean score improvement |  |  |  | 32 |  |  |  | 3.2 | 3.2 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY3(n = 32) 3.2 ± 1.9” |  |

*Why E11_1 is the main estimate:* Subgroup score improvement reported in the table.

### E12 — In T1, T1 versus C2 on O2, for PGY1, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 5, col History taking, row PGY1(n = 42) | Subgroup mean score improvement |  |  |  | 42 |  |  |  | 4.8 | 4.8 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY1(n = 42) ... 4.8 ± 2.0” | p. 4 ✓ “and (4.8 ± 2.0) points, respectively” |

*Why E12_1 is the main estimate:* Subgroup score improvement reported in the table.

### E13 — In T1, T1 versus C2 on O2, for PGY2, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 5, col History taking, row PGY2(n = 46) | Subgroup mean score improvement |  |  |  | 46 |  |  |  | 3.9 | 3.9 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY2(n = 46) ... 3.9 ± 1.8” |  |

*Why E13_1 is the main estimate:* Subgroup score improvement reported in the table.

### E14 — In T1, T1 versus C2 on O2, for PGY3, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 5, col History taking, row PGY3(n = 32) | Subgroup mean score improvement |  |  |  | 32 |  |  |  | 3.5 | 3.5 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY3(n = 32) ... 3.5 ± 1.7” |  |

*Why E14_1 is the main estimate:* Subgroup score improvement reported in the table.

### E15 — In T1, T1 versus C2 on O4, for PGY1, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 5, col Documented diagnostic analysis, row PGY1(n = 42) | Subgroup mean score improvement |  |  |  | 42 |  |  |  | 4.2 | 4.2 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY1(n = 42) ... 4.2 ± 2.2” |  |

*Why E15_1 is the main estimate:* Subgroup score improvement reported in the table.

### E16 — In T1, T1 versus C2 on O4, for PGY2, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 5, col Documented diagnostic analysis, row PGY2(n = 46) | Subgroup mean score improvement |  |  |  | 46 |  |  |  | 5.3 | 5.3 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY2(n = 46) ... 5.3 ± 2.4” |  |

*Why E16_1 is the main estimate:* Subgroup score improvement reported in the table.

### E17 — In T1, T1 versus C2 on O4, for PGY3, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 5, col Documented diagnostic analysis, row PGY3(n = 32) | Subgroup mean score improvement |  |  |  | 32 |  |  |  | 5.6 | 5.6 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY3(n = 32) ... 5.6 ± 2.4” | p. 4 ✓ “with PGY3 residents showing an improvement of (5.6 ± 2.4) points in the diagnostic analysis dimension” |

*Why E17_1 is the main estimate:* Subgroup score improvement reported in the table.

### E18 — In T1, T1 versus C2 on O5, for PGY1, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 5, col Treatment planning, row PGY1(n = 42) | Subgroup mean score improvement |  |  |  | 42 |  |  |  | 3.9 | 3.9 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY1(n = 42) ... 3.9 ± 2.0” |  |

*Why E18_1 is the main estimate:* Subgroup score improvement reported in the table.

### E19 — In T1, T1 versus C2 on O5, for PGY2, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 5, col Treatment planning, row PGY2(n = 46) | Subgroup mean score improvement |  |  |  | 46 |  |  |  | 4.7 | 4.7 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY2(n = 46) ... 4.7 ± 2.1” |  |

*Why E19_1 is the main estimate:* Subgroup score improvement reported in the table.

### E20 — In T1, T1 versus C2 on O5, for PGY3, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 5, col Treatment planning, row PGY3(n = 32) | Subgroup mean score improvement |  |  |  | 32 |  |  |  | 5.1 | 5.1 | mean_difference | points |  |  |  |  |  |  | p. 4 ✓ “PGY3(n = 32) ... 5.1 ± 2.2” |  |

*Why E20_1 is the main estimate:* Subgroup score improvement reported in the table.

### E21 — In T1, T1 versus C2 on O6, for training year subgroups, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 5, col Medical record standardization, row F value | F-test for subgroup differences |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.001 | 8.64 |  | p. 4 ✓ “F value 8.64 P value < 0.001” |  |

*Why E21_1 is the main estimate:* Interaction significance printed in the subgroup table.

### E22 — In T1, T1 versus C2 on O2, for training year subgroups, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 5, col History taking, row F value | F-test for subgroup differences |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.01 | 5.42 |  | p. 4 ✓ “F value 5.42 P value < 0.01” |  |

*Why E22_1 is the main estimate:* Interaction significance printed in the subgroup table.

### E23 — In T1, T1 versus C2 on O4, for training year subgroups, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 5, col Documented diagnostic analysis, row F value | F-test for subgroup differences |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.05 | 3.87 |  | p. 4 ✓ “F value 3.87 P value < 0.05” | p. 4 ✓ “which was higher than that of junior residents (P < 0.05)” |

*Why E23_1 is the main estimate:* Interaction significance printed in the subgroup table.

### E24 — In T1, T1 versus C2 on O5, for training year subgroups, at Score improvement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 5, col Treatment planning, row F value | F-test for subgroup differences |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < 0.05 | 3.25 |  | p. 4 ✓ “F value 3.25 P value < 0.05” |  |

*Why E24_1 is the main estimate:* Interaction significance printed in the subgroup table.

### E25 — In T1, T1 versus C1 on O7, for full sample, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 4, col Before intervention, row Missing key medical history elements | Baseline comparison of error incidence |  | 31.7 |  |  | 32.5 |  |  |  |  |  |  |  |  | 0.89 | 0.89 |  |  | p. 4 ✓ “Intelligent tutoring system group 39 (32.5) ... Control group 38 (31.7) ... P value 0.89” |  |

*Why E25_1 is the main estimate:* Error incidence compared at baseline.

### E26 — In T1, T1 versus C1 on O7, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 4, col After intervention, row Missing key medical history elements | Post-intervention comparison of error incidence |  | 25.8 |  |  | 10.8 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “Intelligent tutoring system group ... 13 (10.8) ... Control group ... 31 (25.8) ... P value ... < 0.01” |  |

*Why E26_1 is the main estimate:* Error incidence compared after intervention.

### E27 — In T1, T1 versus C2 on O7, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | Table 4, row Intelligent tutoring system group | Within-group comparison of error incidence |  | 32.5 |  |  | 10.8 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “Missing key medical history elements Intelligent tutoring system group 39 (32.5) 13 (10.8)” | p. 4 ✓ “the incidence of missing key historical ele ments in the intelligent tutoring system group decreased from 32.1% to 10.7%... all of which were statistically sig nificant ( P < 0.01)” |

*Why E27_1 is the main estimate:* Within-group decrease in error incidence reported in the text and table.

### E28 — In T1, T1 versus C1 on O8, for full sample, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | Table 4, col Before intervention, row Insufficient diagnostic evidence | Baseline comparison of error incidence |  | 41.7 |  |  | 40.8 |  |  |  |  |  |  |  |  | 0.89 | 0.89 |  |  | p. 4 ✓ “Intelligent tutoring system group 49 (40.8) ... Control group 50 (41.7) ... P value 0.89” |  |

*Why E28_1 is the main estimate:* Error incidence compared at baseline.

### E29 — In T1, T1 versus C1 on O8, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 4, col After intervention, row Insufficient diagnostic evidence | Post-intervention comparison of error incidence |  | 35.0 |  |  | 14.2 |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 4 ✓ “Intelligent tutoring system group ... 17 (14.2) ... Control group ... 42 (35.0) ... P value ... < 0.001” |  |

*Why E29_1 is the main estimate:* Error incidence compared after intervention.

### E30 — In T1, T1 versus C2 on O8, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 4, row Intelligent tutoring system group | Within-group comparison of error incidence |  | 40.8 |  |  | 14.2 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “Insufficient diagnostic evidence Intelligent tutoring system group 49 (40.8) 17 (14.2)” | p. 4 ✓ “the incidence of insufficient diag nostic basis decreased from 41.1% to 14.3% ... all of which were statistically sig nificant ( P < 0.01)” |

*Why E30_1 is the main estimate:* Within-group decrease in error incidence reported in the text and table.

### E31 — In T1, T1 versus C1 on O9, for full sample, at Before intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 4, col Before intervention, row Incomplete differential diagnosis | Baseline comparison of error incidence |  | 45.8 |  |  | 46.7 |  |  |  |  |  |  |  |  | 0.91 | 0.91 |  |  | p. 4 ✓ “Intelligent tutoring system group 56 (46.7) ... Control group 55 (45.8) ... P value 0.91” |  |

*Why E31_1 is the main estimate:* Error incidence compared at baseline.

### E32 — In T1, T1 versus C1 on O9, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 4, col After intervention, row Incomplete differential diagnosis | Post-intervention comparison of error incidence |  | 40.0 |  |  | 15.8 |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 4 ✓ “Intelligent tutoring system group ... 19 (15.8) ... Control group ... 48 (40.0) ... P value ... < 0.001” |  |

*Why E32_1 is the main estimate:* Error incidence compared after intervention.

### E33 — In T1, T1 versus C2 on O9, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 4, row Intelligent tutoring system group | Within-group comparison of error incidence |  | 46.7 |  |  | 15.8 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “Incomplete differential diagnosis Intelligent tutoring system group 56 (46.7) 19 (15.8)” | p. 4 ✓ “and the incidence of incomplete differential diagnosis decreased from 46.4% to 16.1%, all of which were statistically sig nificant ( P < 0.01)” |

*Why E33_1 is the main estimate:* Within-group decrease in error incidence reported in the text and table.

### E34 — In T1, T1 versus C2 on O10, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 6, row Intelligent tutoring system group | Within-group comparison of writing time |  | 48.3 | 9.6 |  | 39.7 | 8.4 |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 5 ✓ “Intelligent tutoring system group (before intervention) 48.3 ± 9.6 < 0.001 Intelligent tutoring system group (after intervention) 39.7 ± 8.4” | p. 5 ✗ “the average time required by residents in the intelligent tutoring system group to write a complete inpatient medical record was shortened from (48.3 ± 9.6) min to (39.7 ± 8.4) min” |

*Why E34_1 is the main estimate:* Writing time reduction within the AI group.

### E35 — In T1, T1 versus C1 on O10, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 6 | Comparison of writing time post-intervention |  | 45.9 | 9.8 |  | 39.7 | 8.4 |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Intelligent tutoring system group (after intervention) 39.7 ± 8.4 ... Control group (post-intervention) 45.9 ± 9.8” | p. 5 ✓ “Compared with the control group, the average time required by residents in the intelligent tutoring system group to write a complete inpatient medical record was shortened from (48.3 ± 9.6) min to (39.7 ± 8.4) min, while the control group showed no significant change [(47.5 ± 10.1) min to (45.9 ± 9.8) min, P = 0.21].” |

*Why E35_1 is the main estimate:* Between-group comparison of writing time post-intervention.

### E36 — In T1, T1 versus C3 on O11, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 6, col Result, row Considered the system helpful or very helpful | Descriptive survey result |  |  |  | 120 | 92.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Considered the system helpful or very helpful 111/120 (92.5)” | p. 5 ✓ “The satisfaction survey showed that 92.9% of residents considered the system “helpful” or “very helpful”” |

*Why E36_1 is the main estimate:* Satisfaction percentage evaluated.

### E37 — In T1, T1 versus C3 on O12, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table 6, col Result, row Considered feedback timely and targeted | Descriptive survey result |  |  |  | 120 | 90.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Considered feedback timely and targeted 108/120 (90.0)” | p. 5 ✓ “90.2% believed the feedback was timely and targeted” |

*Why E37_1 is the main estimate:* Satisfaction percentage evaluated.

### E38 — In T1, T1 versus C3 on O13, for full sample, at After intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | Table 6, col Result, row Willing to continue using the system | Descriptive survey result |  |  |  | 120 | 87.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Willing to continue using the system 105/120 (87.5)” | p. 5 ✓ “and 87.5% were willing to continue using the system in future clinical learning (see Table 6).” |

*Why E38_1 is the main estimate:* Satisfaction percentage evaluated.

### Effect estimates in the exhibits that belong to no estimand

- Table 6, Control group (pre-intervention) vs Control group (post-intervention): Control group before vs after intervention on medical record writing time

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "observational" [proposed: quasi-experimental] (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["private_admin_data"] (p. 2 ✓) |
| period_start_year | 2025 (p. 6 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 6 ✓) |
| period_end_month | 12 |
| sample_size | 240 (p. 2 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Medical record writing" |
| task_label | "writing" (p. 2 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "resident physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 120 (p. 2 ✓) |
| arm_description | "Received standard education alone." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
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
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 120 (p. 2 ✓) |
| arm_description | "Standard education before the intervention." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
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
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 120 (p. 5 ✓) |
| arm_description | "No comparison condition for descriptive survey results." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Intelligent tutoring system group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "resident physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "intermediate" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["China"] (p. 6 ✓) |
| n_arm | 120 (p. 2 ✓) |
| arm_description | "Used the LLM medical record writing intelligent tutoring system in addition to standard education." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "LLM medical record writing intelligent tutoring system" (p. 2 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 78 result row(s) (38 reference-arm rows, 76 marked main). Quotes found: 173/173.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Total medical record writing score | full sample | Before intervention | reference | ✓ | 120 | 67.9 | 7.1 |  |  |  | Table 2, col Before intervention |
| T1 | T1 | C | Total medical record writing score | full sample | Before intervention | main | ✓ | 120 | 68.4 | 6.7 |  |  | 0.68 | Table 2, col Before intervention |
| T1 | C |  | Total medical record writing score | full sample | After intervention | reference | ✓ | 120 | 73.1 | 6.8 |  |  |  | Table 2, col After intervention |
| T1 | T1 | C | Total medical record writing score | full sample | After intervention | main | ✓ | 120 | 82.6 | 5.9 |  |  | < 0.001 | Table 2, col After intervention |
| T1 | C |  | Total medical record writing score | full sample | Score improvement | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total medical record writing score | full sample | Score improvement | main | ✓ |  |  |  | 9.0 |  | < 0.001 | text |
| T1 | T1 | C | Total medical record writing score | full sample | Score improvement | supporting |  | 120 | 14.2 | 6.1 |  |  | < 0.001 | Table 2, col Score improvement |
| T1 | T1 | C | Total medical record writing score | full sample | Score improvement | robustness |  |  |  |  | 0.48 | 0.09 | < 0.001 | Table 7, col Index (β), row Use of intelligent tutoring system (Yes vs. No) |
| T1 | C |  | Completeness of medical history collection | full sample | After intervention | reference | ✓ |  | 12.9 | 1.8 |  |  |  | Table 3, row Completeness of medical history collection (20 points) |
| T1 | T1 | C | Completeness of medical history collection | full sample | After intervention | main | ✓ |  | 14.8 | 1.6 |  |  | < 0.001 | Table 3, row Completeness of medical history collection (20 points) |
| T1 | C |  | Records of physical examination and auxiliary examinations | full sample | After intervention | reference | ✓ |  | 10.4 | 1.5 |  |  |  | Table 3, row Records of physical examination and auxiliary examinations (15 points) |
| T1 | T1 | C | Records of physical examination and auxiliary examinations | full sample | After intervention | main | ✓ |  | 11.2 | 1.3 |  |  | < 0.001 | Table 3, row Records of physical examination and auxiliary examinations (15 points) |
| T1 | C |  | Diagnostic analysis and differential diagnosis | full sample | After intervention | reference | ✓ |  | 14.3 | 2.1 |  |  |  | Table 3, row Diagnostic analysis and differential diagnosis (25 points) |
| T1 | T1 | C | Diagnostic analysis and differential diagnosis | full sample | After intervention | main | ✓ |  | 17.2 | 1.9 |  |  | < 0.001 | Table 3, row Diagnostic analysis and differential diagnosis (25 points) |
| T1 | C |  | Reasonableness of the treatment plan | full sample | After intervention | reference | ✓ |  | 14.8 | 1.9 |  |  |  | Table 3, row Reasonableness of the treatment plan (25 points) |
| T1 | T1 | C | Reasonableness of the treatment plan | full sample | After intervention | main | ✓ |  | 16.9 | 1.7 |  |  | < 0.001 | Table 3, row Reasonableness of the treatment plan (25 points) |
| T1 | C |  | Standardization of medical record format | full sample | After intervention | reference | ✓ |  | 11.7 | 1.4 |  |  |  | Table 3, row Standardization of medical record format (15 points) |
| T1 | T1 | C | Standardization of medical record format | full sample | After intervention | main | ✓ |  | 12.5 | 1.2 |  |  | < 0.001 | Table 3, row Standardization of medical record format (15 points) |
| T1 | C2 |  | Standardization of medical record format | PGY1 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Medical record standardization, row PGY1(n = 42) |
| T1 | T1 | C2 | Standardization of medical record format | PGY1 | Score improvement | main | ✓ | 42 |  |  | 5.1 |  |  | Table 5, col Medical record standardization, row PGY1(n = 42) |
| T1 | C2 |  | Standardization of medical record format | PGY2 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Medical record standardization, row PGY2(n = 46) |
| T1 | T1 | C2 | Standardization of medical record format | PGY2 | Score improvement | main | ✓ | 46 |  |  | 3.8 |  |  | Table 5, col Medical record standardization, row PGY2(n = 46) |
| T1 | C2 |  | Standardization of medical record format | PGY3 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Medical record standardization, row PGY3(n = 32) |
| T1 | T1 | C2 | Standardization of medical record format | PGY3 | Score improvement | main | ✓ | 32 |  |  | 3.2 |  |  | Table 5, col Medical record standardization, row PGY3(n = 32) |
| T1 | C2 |  | Completeness of medical history collection | PGY1 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col History taking, row PGY1(n = 42) |
| T1 | T1 | C2 | Completeness of medical history collection | PGY1 | Score improvement | main | ✓ | 42 |  |  | 4.8 |  |  | Table 5, col History taking, row PGY1(n = 42) |
| T1 | C2 |  | Completeness of medical history collection | PGY2 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col History taking, row PGY2(n = 46) |
| T1 | T1 | C2 | Completeness of medical history collection | PGY2 | Score improvement | main | ✓ | 46 |  |  | 3.9 |  |  | Table 5, col History taking, row PGY2(n = 46) |
| T1 | C2 |  | Completeness of medical history collection | PGY3 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col History taking, row PGY3(n = 32) |
| T1 | T1 | C2 | Completeness of medical history collection | PGY3 | Score improvement | main | ✓ | 32 |  |  | 3.5 |  |  | Table 5, col History taking, row PGY3(n = 32) |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | PGY1 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Documented diagnostic analysis, row PGY1(n = 42) |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | PGY1 | Score improvement | main | ✓ | 42 |  |  | 4.2 |  |  | Table 5, col Documented diagnostic analysis, row PGY1(n = 42) |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | PGY2 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Documented diagnostic analysis, row PGY2(n = 46) |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | PGY2 | Score improvement | main | ✓ | 46 |  |  | 5.3 |  |  | Table 5, col Documented diagnostic analysis, row PGY2(n = 46) |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | PGY3 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Documented diagnostic analysis, row PGY3(n = 32) |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | PGY3 | Score improvement | main | ✓ | 32 |  |  | 5.6 |  |  | Table 5, col Documented diagnostic analysis, row PGY3(n = 32) |
| T1 | C2 |  | Reasonableness of the treatment plan | PGY1 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Treatment planning, row PGY1(n = 42) |
| T1 | T1 | C2 | Reasonableness of the treatment plan | PGY1 | Score improvement | main | ✓ | 42 |  |  | 3.9 |  |  | Table 5, col Treatment planning, row PGY1(n = 42) |
| T1 | C2 |  | Reasonableness of the treatment plan | PGY2 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Treatment planning, row PGY2(n = 46) |
| T1 | T1 | C2 | Reasonableness of the treatment plan | PGY2 | Score improvement | main | ✓ | 46 |  |  | 4.7 |  |  | Table 5, col Treatment planning, row PGY2(n = 46) |
| T1 | C2 |  | Reasonableness of the treatment plan | PGY3 | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Treatment planning, row PGY3(n = 32) |
| T1 | T1 | C2 | Reasonableness of the treatment plan | PGY3 | Score improvement | main | ✓ | 32 |  |  | 5.1 |  |  | Table 5, col Treatment planning, row PGY3(n = 32) |
| T1 | C2 |  | Standardization of medical record format | training year subgroups | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Medical record standardization, row F value |
| T1 | T1 | C2 | Standardization of medical record format | training year subgroups | Score improvement | main | ✓ |  |  |  |  |  | < 0.001 | Table 5, col Medical record standardization, row F value |
| T1 | C2 |  | Completeness of medical history collection | training year subgroups | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col History taking, row F value |
| T1 | T1 | C2 | Completeness of medical history collection | training year subgroups | Score improvement | main | ✓ |  |  |  |  |  | < 0.01 | Table 5, col History taking, row F value |
| T1 | C2 |  | Diagnostic analysis and differential diagnosis | training year subgroups | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Documented diagnostic analysis, row F value |
| T1 | T1 | C2 | Diagnostic analysis and differential diagnosis | training year subgroups | Score improvement | main | ✓ |  |  |  |  |  | < 0.05 | Table 5, col Documented diagnostic analysis, row F value |
| T1 | C2 |  | Reasonableness of the treatment plan | training year subgroups | Score improvement | reference | ✓ |  |  |  |  |  |  | Table 5, col Treatment planning, row F value |
| T1 | T1 | C2 | Reasonableness of the treatment plan | training year subgroups | Score improvement | main | ✓ |  |  |  |  |  | < 0.05 | Table 5, col Treatment planning, row F value |
| T1 | C |  | Missing key medical history elements | full sample | Before intervention | reference | ✓ |  | 31.7 |  |  |  |  | Table 4, col Before intervention, row Missing key medical history elements |
| T1 | T1 | C | Missing key medical history elements | full sample | Before intervention | main | ✓ |  | 32.5 |  |  |  | 0.89 | Table 4, col Before intervention, row Missing key medical history elements |
| T1 | C |  | Missing key medical history elements | full sample | After intervention | reference | ✓ |  | 25.8 |  |  |  |  | Table 4, col After intervention, row Missing key medical history elements |
| T1 | T1 | C | Missing key medical history elements | full sample | After intervention | main | ✓ |  | 10.8 |  |  |  | < 0.01 | Table 4, col After intervention, row Missing key medical history elements |
| T1 | C2 |  | Missing key medical history elements | full sample | After intervention | reference | ✓ |  | 32.5 |  |  |  |  | Table 4, row Intelligent tutoring system group |
| T1 | T1 | C2 | Missing key medical history elements | full sample | After intervention | main | ✓ |  | 10.8 |  |  |  | < 0.01 | Table 4, row Intelligent tutoring system group |
| T1 | C |  | Insufficient diagnostic evidence | full sample | Before intervention | reference | ✓ |  | 41.7 |  |  |  |  | Table 4, col Before intervention, row Insufficient diagnostic evidence |
| T1 | T1 | C | Insufficient diagnostic evidence | full sample | Before intervention | main | ✓ |  | 40.8 |  |  |  | 0.89 | Table 4, col Before intervention, row Insufficient diagnostic evidence |
| T1 | C |  | Insufficient diagnostic evidence | full sample | After intervention | reference | ✓ |  | 35.0 |  |  |  |  | Table 4, col After intervention, row Insufficient diagnostic evidence |
| T1 | T1 | C | Insufficient diagnostic evidence | full sample | After intervention | main | ✓ |  | 14.2 |  |  |  | < 0.001 | Table 4, col After intervention, row Insufficient diagnostic evidence |
| T1 | C2 |  | Insufficient diagnostic evidence | full sample | After intervention | reference | ✓ |  | 40.8 |  |  |  |  | Table 4, row Intelligent tutoring system group |
| T1 | T1 | C2 | Insufficient diagnostic evidence | full sample | After intervention | main | ✓ |  | 14.2 |  |  |  | < 0.01 | Table 4, row Intelligent tutoring system group |
| T1 | C |  | Incomplete differential diagnosis | full sample | Before intervention | reference | ✓ |  | 45.8 |  |  |  |  | Table 4, col Before intervention, row Incomplete differential diagnosis |
| T1 | T1 | C | Incomplete differential diagnosis | full sample | Before intervention | main | ✓ |  | 46.7 |  |  |  | 0.91 | Table 4, col Before intervention, row Incomplete differential diagnosis |
| T1 | C |  | Incomplete differential diagnosis | full sample | After intervention | reference | ✓ |  | 40.0 |  |  |  |  | Table 4, col After intervention, row Incomplete differential diagnosis |
| T1 | T1 | C | Incomplete differential diagnosis | full sample | After intervention | main | ✓ |  | 15.8 |  |  |  | < 0.001 | Table 4, col After intervention, row Incomplete differential diagnosis |
| T1 | C2 |  | Incomplete differential diagnosis | full sample | After intervention | reference | ✓ |  | 46.7 |  |  |  |  | Table 4, row Intelligent tutoring system group |
| T1 | T1 | C2 | Incomplete differential diagnosis | full sample | After intervention | main | ✓ |  | 15.8 |  |  |  | < 0.01 | Table 4, row Intelligent tutoring system group |
| T1 | C2 |  | Average time for writing medical records | full sample | After intervention | reference | ✓ |  | 48.3 | 9.6 |  |  |  | Table 6, row Intelligent tutoring system group |
| T1 | T1 | C2 | Average time for writing medical records | full sample | After intervention | main | ✓ |  | 39.7 | 8.4 |  |  | < 0.001 | Table 6, row Intelligent tutoring system group |
| T1 | C |  | Average time for writing medical records | full sample | After intervention | reference | ✓ |  | 45.9 | 9.8 |  |  |  | Table 6 |
| T1 | T1 | C | Average time for writing medical records | full sample | After intervention | main | ✓ |  | 39.7 | 8.4 |  |  |  | Table 6 |
| T1 | C3 |  | Considered the system helpful or very helpful | full sample | After intervention | reference | ✓ |  |  |  |  |  |  | Table 6, col Result, row Considered the system helpful or very helpful |
| T1 | T1 | C3 | Considered the system helpful or very helpful | full sample | After intervention | main | ✓ | 120 | 92.5 |  |  |  |  | Table 6, col Result, row Considered the system helpful or very helpful |
| T1 | C3 |  | Considered feedback timely and targeted | full sample | After intervention | reference | ✓ |  |  |  |  |  |  | Table 6, col Result, row Considered feedback timely and targeted |
| T1 | T1 | C3 | Considered feedback timely and targeted | full sample | After intervention | main | ✓ | 120 | 90.0 |  |  |  |  | Table 6, col Result, row Considered feedback timely and targeted |
| T1 | C3 |  | Willing to continue using the system | full sample | After intervention | reference | ✓ |  |  |  |  |  |  | Table 6, col Result, row Willing to continue using the system |
| T1 | T1 | C3 | Willing to continue using the system | full sample | After intervention | main | ✓ | 120 | 87.5 |  |  |  |  | Table 6, col Result, row Willing to continue using the system |

### Checks: 9 failing, 52 warnings

- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 120 does not appear in its quote
- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 120 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 73.1 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 6.8 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 82.6 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 5.9 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 6.1 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 480 exceeds sample_size 240
- **fail** `estimates[E3_3]` source_cell_mismatch: effect 0.48 is not printed in the cited cell “Use of intelligent tutoring system (Yes vs. No)” (Table 7, row “Use of intelligent tutoring system (Yes vs. No)”, column “Index (β)”)
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 120 is on the cited page but not in the quote
- **warn** `estimates[E27_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Intelligent tutoring system group', 'page': 4}
- **warn** `estimates[E30_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Intelligent tutoring system group', 'page': 4}
- **warn** `estimates[E33_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': None, 'row': 'Intelligent tutoring system group', 'page': 4}
- **warn** `estimates[E34_1]` number_not_in_source_row: mean_treat = 39.7 is not in the cited row “Intelligent tutoring system group (before intervention)” nor its SE row
- **warn** `estimates[E34_1]` number_not_in_source_row: sd_treat = 8.4 is not in the cited row “Intelligent tutoring system group (before intervention)” nor its SE row
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Intelligent tutoring system group” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Control group” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[5]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[7]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[8]` exhibit_row_unreferenced: row “” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Group” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “P value” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[1]` exhibit_row_unreferenced: row “Baseline score (per 1-point increase)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[2]` exhibit_row_unreferenced: row “Training year (PGY2 vs. PGY1)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[3]` exhibit_row_unreferenced: row “Training year (PGY3 vs. PGY1)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[4]` exhibit_row_unreferenced: row “Educational level (Master’s vs. Bachelor’s)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].rows[5]` exhibit_row_unreferenced: row “Educational level (Doctoral vs. Bachelor’s)” of Table 7 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 7].panels[0].header[2]` exhibit_column_unreferenced: column “Standardized coefficient” of Table 7 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **warn** `estimates[E4_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[E5_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[E6_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[E7_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[E8_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[E34_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[E35_1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[4]` cell_text_mismatch: cell_as_printed '0.48' differs from the transcribed cell 'Use of intelligent tutoring sy'

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 13 of 13
- estimands: 38 in both runs, 0 only here, 0 only in r2
- estimates: 40 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 32/32
- design cells over 0 runs and the primary: 48 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'observational' by 2 of 3 readings; also other (1)
