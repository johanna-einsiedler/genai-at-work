# Split extraction, a trial — Impact of LLM assistance on physician decision-making: a multi-country randomized controlled trial (1637600cacb0)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 85,113 input and 76,463 output tokens, about $1.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical vignettes | Participants were administered 4 clinical vignettes designed to simulate primary care patient-physician consultations and their recommended diagnostic and management actions were evaluated against evidence-based rubrics. | 249 resident and attending physicians in family and internal medicine in Indonesia, Kenya, and the Netherlands | p. 2 ✓ “We administered clinical vignettes[47] in simulated primary care scenarios across three economically and geographically diverse countries: Indonesia, Kenya, and the Netherlands.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Without Access | No access to a large language model and no access to internet search or other traditional resources. | Physicians randomized to the control group. |  |  | p. 9 ✓ “Control group participants were not provided with any specific technology or additional resources and were asked not to use internet search.” |
| T1 | T1 |  |  | With Access | Access to GPT-4o through an integrated interface, with optional usage and provided prompting instructions. | Physicians randomized to the intervention group. |  |  | p. 8 ✓ “Intervention group participants were given access to an LLM (GPT-4o) via the OpenAI API through an interface developed by Maastricht University.” |
| C2 | T1 | yes | ai_alone | GPT-4o benchmark | Vignettes evaluated directly by GPT-4o using zero-shot prompting with no human intervention. | LLM model (GPT-4o) |  |  | p. 4 ✓ “To assess the baseline performance of the LLM alone, we input the vignette cases exactly as they were shown to physicians into GPT-4o exactly once” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Average Physician Vignette Score | % | up | performance | pass_rate | productivity_quality | output | Graded by independent reviewers against context-specific, evidence-based best practice rubrics where each item was assessed as present or absent and weighted by clinical significance. | p. 10 ✓ “The primary outcome was calculated as the weighted sum of present items divided by the weighted sum of total possible items, creating a percent correct score per vignette.” |
| O2 | Interquartile Range (IQR) of Vignette Scores | % | neutral | performance | dispersion | performance_dispersion | output | The spread of average vignette scores between the 25th and 75th percentiles. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM access... Median(IQR)” |
| O3 | Standard Deviation (SD) of Vignette Scores | % | neutral | performance | dispersion | performance_dispersion | output | The standard deviation calculated from the average vignette scores. | p. 22 ✓ “T able 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM access Without Access” |
| O4 | Min-Max Difference of Vignette Scores | % | neutral | performance | dispersion | performance_dispersion | output | The range calculated as the difference between the lowest and highest average vignette scores within the group. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM access... Min-Max Difference (Min-Max)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Indonesia |  | ai_vs_no_ai |  | Table 2, Figure 2 | In T1, T1 versus C1 on O1, for Indonesia | p. 3 ✓ “followed by Indonesia 10.7% (95% CI: 5.7 to 15.7, p <0.001)” |
| E2 | T1 | T1 vs C | O1 | Kenya |  | ai_vs_no_ai |  | Table 2, Figure 2 | In T1, T1 versus C1 on O1, for Kenya | p. 3 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%” |
| E3 | T1 | T1 vs C | O1 | Netherlands |  | ai_vs_no_ai |  | Table 2, Figure 2 | In T1, T1 versus C1 on O1, for Netherlands | p. 3 ✓ “and the Netherlands 7.2% (95% CI: 3.7 to 10.7, p<0.001).” |
| E4 | T1 | T1 vs C | O1 | internal medicine |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O1, for internal medicine | p. 3 ✓ “We found a correspondingly smaller effect of 10.6% (95% CI: 3.4 to 17.9, p=0.006) for the internal medicine residents” |
| E5 | T1 | T1 vs C | O1 | non-internal medicine |  | ai_vs_no_ai |  |  | In T1, T1 versus C1 on O1, for non-internal medicine | p. 3 ✓ “which found a larger effect of 20.5% (95% CI: 13.5 to 27.5, p<0.001) for the non-internal medicine subgroup.” |
| E6 | T1 | T1 vs C | O1 | Indonesia vs Kenya |  | interaction |  | Table 2 | In T1, T1 versus C1 on O1, for Indonesia vs Kenya | p. 4 ✓ “and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3% (95% CI: 0.1 to 14.5, p=0.05).” |
| E7 | T1 | T1 vs C | O1 | Indonesia vs Netherlands |  | interaction |  | Table 2 | In T1, T1 versus C1 on O1, for Indonesia vs Netherlands | p. 4 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5%” |
| E8 | T1 | T1 vs C | O1 | Kenya vs Netherlands |  | interaction |  | Table 2 | In T1, T1 versus C1 on O1, for Kenya vs Netherlands | p. 4 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples” |
| E9 | T1 | T1 vs C | O1 | High Usage vs Low Usage in Indonesia |  | ai_vs_no_ai |  | Table 3, Figure 3 | In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Indonesia | p. 5 ✓ “In Indonesia, we found that the High Usage sub group scored higher than the Low Usage sub group on our vignettes by 16.1%” |
| E10 | T1 | T1 vs C | O1 | High Usage vs Low Usage in Kenya |  | ai_vs_no_ai |  | Table 3, Figure 3 | In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Kenya | p. 5 ✓ “In Kenya, the estimated difference was 8.4% (95% CI: 1.1 to 15.6, p=0.03).” |
| E11 | T1 | T1 vs C | O1 | High Usage vs Low Usage in Netherlands |  | ai_vs_no_ai |  | Table 3, Figure 3 | In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Netherlands | p. 5 ✓ “In the Netherlands, the difference was 7.5% (95% CI: 1.6 to 13.3, p=0.01).” |
| E12 | T1 | T1 vs C | O2 | Indonesia |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O2, for Indonesia | p. 3 ✓ “In Indonesia, we found a larger Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |
| E13 | T1 | T1 vs C | O2 | Kenya |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O2, for Kenya | p. 3 ✓ “In contrast, for the Kenyan samples the IQR was narrower for those with access (9.7%) compared to those the without (16.9%).” |
| E14 | T1 | T1 vs C | O2 | Netherlands |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O2, for Netherlands | p. 3 ✓ “In the Netherlands we observed a similar IQR range for those with access (10.8%) to those without (9%).” |
| E15 | T1 | T1 vs C | O3 | Indonesia |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O3, for Indonesia | p. 3 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)” |
| E16 | T1 | T1 vs C | O3 | Kenya |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O3, for Kenya | p. 3 ✓ “Standard deviations were broadly similar in Kenya.” |
| E17 | T1 | T1 vs C | O3 | Netherlands |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O3, for Netherlands | p. 3 ✓ “and also for those with access in the Netherlands (10.9) compared to without (6.5).” |
| E18 | T1 | T1 vs C | O4 | Indonesia |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O4, for Indonesia | p. 3 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%).” |
| E19 | T1 | T1 vs C | O4 | Kenya |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O4, for Kenya | p. 4 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” |
| E20 | T1 | T1 vs C | O4 | Netherlands |  | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C1 on O4, for Netherlands | p. 3 ✓ “This was even more pronounced for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4%).” |
| E21 | T1 | C2 vs C | O1 | Indonesia |  | ai_vs_no_ai |  | Figure 2 | In T1, A1 versus C1 on O1, for Indonesia | p. 4 ✓ “the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia(LLM=66.7%, Best Physician=59.8%)” |
| E22 | T1 | C2 vs C | O1 | Kenya |  | ai_vs_no_ai |  | Figure 2 | In T1, A1 versus C1 on O1, for Kenya | p. 4 ✓ “As shown in Figure 2, the model outperformed the highest-scoring physicians” |
| E23 | T1 | C2 vs C | O1 | Netherlands |  | ai_vs_no_ai |  | Figure 2 | In T1, A1 versus C1 on O1, for Netherlands | p. 19 ✓ “The GPT-4o benchmark score is included in both the With and Without access groups as a reference.” |
| E24 | T1 | T1 vs C2 | O1 | Indonesia |  | human_ai_vs_ai |  | Figure 2 | In T1, T1 versus A1 on O1, for Indonesia | p. 4 ✓ “In Indonesia, the LLM scored 66.7%, putting it below the 90th percentile (69.4%).” |
| E25 | T1 | T1 vs C2 | O1 | Kenya |  | human_ai_vs_ai |  | Figure 2 | In T1, T1 versus A1 on O1, for Kenya | p. 4 ✓ “In Kenya, the LLM scored 70.2%, putting it below the 75th percentile (72.4%).” |
| E26 | T1 | T1 vs C2 | O1 | Netherlands |  | human_ai_vs_ai |  | Figure 2 | In T1, T1 versus A1 on O1, for Netherlands | p. 4 ✓ “While, in the Netherlands the LLM scored 74.2%, putting it above the 90th percentile (72.9%), but below the 95th percentile (77.4%).” |

## b. The exhibits as printed

### Table 1 (p. 21) — Table 1: Baseline Characteristics

Cells found on the page: 60/60 (table_cells).

|  | Overall | Without Access | With Access | Overall | Without Access | With Access | Overall | Without Access | With Access |
|---|---|---|---|---|---|---|---|---|---|
| Observations | 81 | 40 | 41 | 60 | 30 | 30 | 108 | 58 | 50 |
| Career Stage |  |  |  |  |  |  |  |  |  |
| Attending | 0(0%) | 0(0%) | 0(0%) | 0(0%) | 0(0%) | 0(0%) | 17(16%) | 9(16%) | 8(16%) |
| Resident | 81(100%) | 40(100%) | 41(100%) | 60(100%) | 30(100%) | 30(100%) | 91(84%) | 49(84%) | 42(84%) |
| Medical Specialty |  |  |  |  |  |  |  |  |  |
| Internal/Family Medicine | 81(100%) | 40(100%) | 41(100%) | 27(45%) | 9(30%) | 18(60%) | 108(100%) | 58(100%) | 50(100%) |
| Non-Internal Medicine | 0(0%) | 0(0%) | 0(0%) | 33(55%) | 21(70%) | 12(40%) | 0(0%) | 0(0%) | 0(0%) |
| Years Since Start of Medical Education |  |  |  |  |  |  |  |  |  |
| Mean | 13(3.2) | 13(3.5) | 12.9(3) | 11.8(3.5) | 11.8(3.9) | 11.8(3) | 13.9(8.4) | 13.3(8) | 14.6(8.8) |
| Median | 13(12-15) | 13(11.5-14) | 13(12-15) | 11(10-13) | 11(9-13) | 11(10-13) | 11(9-14) | 11(9-13) | 11(9-15) |
| Previous GenAI Use |  |  |  |  |  |  |  |  |  |
| Daily | 18(22%) | 10(25%) | 8(20%) | 12(20%) | 6(20%) | 6(20%) | 2(2%) | 1(2%) | 1(2%) |
| Weekly | 29(36%) | 16(40%) | 13(32%) | 27(45%) | 10(33%) | 17(57%) | 12(11%) | 7(12%) | 5(10%) |
| Monthly | 14(17%) | 5(13%) | 9(22%) | 13(22%) | 9(30%) | 4(13%) | 13(12%) | 9(16%) | 4(8%) |
| Rarely | 12(15%) | 5(13%) | 7(17%) | 4(7%) | 3(10%) | 1(3%) | 40(37%) | 17(29%) | 23(46%) |
| Never | 8(10%) | 4(10%) | 4(10%) | 4(7%) | 2(7%) | 2(7%) | 41(38%) | 24(41%) | 17(34%) |

### Table 2 (p. 22) — Table 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM access

Cells found on the page: 48/48 (table_cells).

**Panel Panel A-Within Country Effects**

**Panel A-Within Country Effects**
|  | Without Access | With Access | Mean Differences (CI 95%) |
|---|---|---|---|
| Indonesia |  |  |  |
| Observations | 40 | 41 |  |
| Mean(SD) | 39.2(9.5) | 49.9(12.9) | 10.7(5.7-15.7), p<0.001 |
| Median(IQR) | 38.9(34.4-44.5) | 49(39.7-57.4) |  |
| Min-Max Difference (Min-Max) | 42.2(17.6-59.8) | 49.5(27.1-76.6) |  |
| Kolmogorov-Smirnov | p<0.001 |  |  |
| Kenya |  |  |  |
| Observations | 30 | 30 |  |
| Mean(SD) | 47(10) | 65(10.4) | 18(12.7-23.2), p<0.001 |
| Median(IQR) | 48.1(37.8-54.7) | 66.8(62.7-72.4) |  |
| Min-Max Difference (Min-Max) | 37.4(27.1-64.5) | 39.9(41-80.9) |  |
| Kolmogorov-Smirnov | p<0.001 |  |  |
| Netherlands |  |  |  |
| Observations | 58 | 50 |  |
| Mean(SD) | 54.2(6.5) | 61.4(10.9) | 7.2(3.7-10.7), p<0.001 |
| Median(IQR) | 55.5(50.6-59.6) | 61.9(57.9-68.7) |  |
| Min-Max Difference (Min-Max) | 25.4(39-64.4) | 55.9(24.4-80.3) |  |
| Kolmogorov-Smirnov | p<0.001 |  |  |

**Panel Panel B - Cross-National Effects**

**Panel B - Cross-National Effects**
|  | Without Access | With Access | Mean Differences (CI 95%) |
|---|---|---|---|
| Indonesia - Kenya |  |  |  |
| Mean (95% CI) | 7.8(3.1-12.5),p=0.001 | 15.1(9.6-20.6),p<0.001 | 7.3(0.1-14.5),p=0.05 |
| Kolmogorov-Smirnov | p=0.010 | p<0.001 |  |
| Indonesia - Netherlands |  |  |  |
| Mean (95% CI) | 15(11.6-18.4),p<0.001 | 11.5(6.4-16.5),p<0.001 | -3.5(-9.6-2.5),p=0.25 |
| Kolmogorov-Smirnov | p<0.001 | p<0.001 |  |
| Kenya - Netherlands |  |  |  |
| Mean (95% CI) | 7.2(3.2-11.1),p<0.001 | -3.6(-8.5-1.3),p=0.14 | -10.8(-17- -4.6),p <0.001 |
| Kolmogorov-Smirnov | p=0.002 | p=0.04 |  |

### Table 3 (p. 23) — Table 3: Comparison of Average Physician Vignette Scores Across Countries with High and Low Usage

Cells found on the page: 21/21 (table_cells).

|  | Low Usage | High Usage | Mean Differences (CI 95%) |
|---|---|---|---|
| Indonesia |  |  |  |
| Observations(%) | 22(54%) | 19(46%) |  |
| Mean(SD) | 42.4(10) | 58.5(10.4) | 16.1(9.6-22.5), p<0.001 |
| Median(IQR) | 40.6(32.6-49) | 56.1(51.6-69.4) |  |
| Kenya |  |  |  |
| Observations(%) | 15(50%) | 15(50%) |  |
| Mean(SD) | 60.8(11.7) | 69.2(7.2) | 8.4(1.1-15.6), p0.03 |
| Median(IQR) | 65.1(51.7-70.6) | 69.4(64.9-73.5) |  |
| Netherlands |  |  |  |
| Observations(%) | 25(50%) | 25(50%) |  |
| Mean(SD) | 57.6(10.3) | 65.1(10.3) | 7.5(1.6-13.3), p0.01 |
| Median(IQR) | 58.3(56-65) | 64(61.8-70.3) |  |

### Figure 1 (p. 18) — Figure 1: Participant Flow Diagrams by Country

Flow diagram showing the number of participants assessed, randomized, allocated, and analyzed per arm and per country.

| label | value |
|---|---|
| Indonesia - Assessed for eligibility | n = 81 |
| Indonesia - Randomized | n = 81 |
| Indonesia - Allocated to Treatment | n = 41 |
| Indonesia - Analyzed (Treatment) | n = 41 |
| Indonesia - Allocated to Control | n = 40 |
| Indonesia - Analyzed (Control) | n = 40 |
| Kenya - Assessed for eligibility | n = 60 |
| Kenya - Randomized | n = 60 |
| Kenya - Allocated to Treatment | n = 30 |
| Kenya - Analyzed (Treatment) | n = 30 |
| Kenya - Allocated to Control | n = 30 |
| Kenya - Analyzed (Control) | n = 30 |
| The Netherlands - Assessed for eligibility | n = 108 |
| The Netherlands - Randomized | n = 108 |
| The Netherlands - Allocated to Treatment | n = 50 |
| The Netherlands - Analyzed (Treatment) | n = 50 |
| The Netherlands - Allocated to Control | n = 58 |
| The Netherlands - Analyzed (Control) | n = 58 |

Numbers found on the page: 18/18.

### Figure 2 (p. 19) — Figure 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM Access

Boxplots and CDFs of average physician scores by country and arm.

### Figure 3 (p. 20) — Figure 3: Comparison of Average Physician Vignette Scores Across Countries for High and Low within experiment LLM Usage

Boxplots and CDFs of average physician scores for high and low LLM usage.

### Numbers stated in the text

- p. 3 ✓ “We recruited 249 resident physicians: 81 in Indonesia, 60 in Kenya, and 108 in the Netherlands.” — Total sample size by country
- p. 3 ✓ “In Kenya, 45% were internal medicine residents, while the remaining 55% were either first-year residents in other specialties (i.e., surgery, anesthesiology, and pediatrics) or post-internship pre-residency medical officers referred to as Senior House Officers in Kenya.” — Composition of the Kenyan participant sample
- p. 3 ✓ “In the Netherlands, all participants were family medicine specialists, 83% were residents and 17% were attending physicians.” — Composition of the Dutch participant sample
- p. 3 ✓ “The mean number of years since beginning medical education was 13 in Indonesia, 11.8 in Kenya, and 13.9 in the Netherlands Participants were randomly assigned to either a control or intervention group, with the latter receiving access to an LLM (GPT-4o).” — Mean number of years since beginning medical education
- p. 3 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18% (95% CI: 12.7 to 23.2, p<0.001), followed by Indonesia 10.7% (95% CI: 5.7 to 15.7, p <0.001) and the Netherlands 7.2% (95% CI: 3.7 to 10.7, p<0.001).” — Difference in mean scores due to LLM access
- p. 3 ✓ “We address the effect of the Kenyan non-internal medicine resident subgroup in Supplement 2, which found a larger effect of 20.5% (95% CI: 13.5 to 27.5, p<0.001) for the non-internal medicine subgroup.” — Effect size for Kenyan non-internal medicine resident subgroup
- p. 3 ✓ “We found a correspondingly smaller effect of 10.6% (95% CI: 3.4 to 17.9, p=0.006) for the internal medicine residents, is similar in magnitude to that found in Indonesia and the Netherlands.” — Effect size for Kenyan internal medicine residents
- p. 3 ✓ “In Indonesia, we found a larger Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” — IQR of scores in Indonesia by access
- p. 3 ✓ “In contrast, for the Kenyan samples the IQR was narrower for those with access (9.7%) compared to those the without (16.9%).” — IQR of scores in Kenya by access
- p. 3 ✓ “In the Netherlands we observed a similar IQR range for those with access (10.8%) to those without (9%).” — IQR of scores in the Netherlands by access
- p. 3 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5) and also for those with access in the Netherlands (10.9) compared to without (6.5).” — Standard deviation of scores in Indonesia and Netherlands
- p. 3 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%).” — Range of scores in Indonesia
- p. 3 ✓ “This was even more pronounced for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4%).” — Range of scores in the Netherlands
- p. 4 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” — Range of scores in Kenya
- p. 4 ✓ “Intriguingly, in the Netherlands, we found the lowest scores in the group with access (24.4%).” — Lowest score found in the Netherlands with access group
- p. 4 ✓ “Investigating cross-country differences, we found that physicians without LLM access had the lowest mean score in Indonesia (39.2%), followed by those in Kenya (47%) and in the Netherlands (54.2%).” — Mean scores without LLM access by country
- p. 4 ✓ “For those with access, we found the lowest mean score in Indonesia (49.9%), followed by the Netherlands (61.4%), and Kenya (65%)” — Mean scores with LLM access by country
- p. 4 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples,-10.8% (95% CI: -17 to -4.6, p<0.001).” — Reduction in score difference between Kenya and the Netherlands
- p. 4 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% (95% CI: -9.6 to 2.5, p=0.25) and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3% (95% CI: 0.1 to 14.5, p=0.05).” — Reduction in score differences between Indonesia and other countries
- p. 4 ✓ “Cross-country Kolmogorov–Smirnov tests confirm that the statistical distribution of physician scores were significantly different for each pairwise comparison: Indonesia–Kenya (p=0.01), Indonesia–Netherlands (p<0.001), and Kenya–Netherlands (p=0.002).” — Statistical significance of score distributions across countries
- p. 4 ✓ “For physicians with access, we found significant differences for the Indonesia–Kenya (p<0.001) and Indonesia–Netherlands (p <0.001) distributions for those with access.” — Statistical significance of score distributions for physicians with access
- p. 4 ✓ “In contrast, only weakly significant differences were found for Kenya–Netherlands (p=0.04).” — Significance of score difference between Kenya and Netherlands with access
- p. 4 ✓ “As shown in Figure 2, the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia(LLM=66.7%, Best Physician=59.8%), Kenya (LLM=70.2%, Best Physician=64.5%), and the Netherlands (LLM=74.2%, Best Physician=64.4%).” — LLM scores compared to best physicians without access
- p. 4 ✓ “In Indonesia, the LLM scored 66.7%, putting it below the 90th percentile (69.4%).” — LLM performance percentile in Indonesia
- p. 4 ✓ “In Kenya, the LLM scored 70.2%, putting it below the 75th percentile (72.4%).” — LLM performance percentile in Kenya
- p. 4 ✓ “While, in the Netherlands the LLM scored 74.2%, putting it above the 90th percentile (72.9%), but below the 95th percentile (77.4%).” — LLM performance percentile in the Netherlands
- p. 5 ✓ “In Indonesia, we found that the High Usage sub group scored higher than the Low Usage sub group on our vignettes by 16.1% (95% CI: 9.6 to 22.5, p<0.001).” — Score difference between high and low usage groups in Indonesia
- p. 5 ✓ “In Kenya, the estimated difference was 8.4% (95% CI: 1.1 to 15.6, p=0.03).” — Score difference between high and low usage groups in Kenya
- p. 5 ✓ “In the Netherlands, the difference was 7.5% (95% CI: 1.6 to 13.3, p=0.01).” — Score difference between high and low usage groups in the Netherlands
- p. 5 ✓ “In three randomized controlled trials conducted in Indonesia, Kenya, and the Netherlands, we found that providing physicians with access to GPT-4o improved their clinical vignette scores by 10.7% in Indonesia, 18% in Kenya, and 7.2% in the Netherlands compared to physicians without access.” — Improvement in clinical vignette scores with LLM access by country
- p. 9 ✓ “Participants across all three countries reported high levels of agreement: 89% in Indonesia, 92% in Kenya, and 94% in the Netherlands.” — Agreement on representativeness of patient cases
- p. 9 ✓ “Graders were recruited through university networks and included recently graduated internal medicine physicians in Indonesia (n=11) and Kenya (n=4), and final-year medical students in the Netherlands (n=8).” — Sample size and background of response graders
- p. 10 ✓ “We calculated Cohen’s kappa for all rubric items, which yielded a value of 0.71 (Indonesia: 0.68; Kenya: 0.67; Netherlands: 0.77 ), indicating substantial agreement.” — Cohen's kappa measuring grader agreement
- p. 10 ✓ “The calculated ICC was 0.96 (95% CI: .957 to .966; p <.001) indicating excellent agreement in composite scores between graders.” — Intraclass correlation coefficient for primary outcome agreement
- p. 10 ✓ “Using vignette parameters derived from the literature [47], including a mean vignette score of 71 and standard deviation of 5.4, a two-means clustered power analysis was implemented using Stata 17.” — Vignette parameters used for power analysis
- p. 10 ✓ “With an assumed intra-cluster correlation of 0.9 and targeting a power of 0.8, the analysis suggested that a minimum of 50 participants would be sufficient to detect a lower-bound effect size of 4.8%, based on literature estimates [9, 28–30].” — Assumptions and minimum sample size output of power analysis

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C1 on O1, for Indonesia

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) | Difference in means | 40 | 39.2 | 9.5 | 41 | 49.9 | 12.9 | 81 | 10.7(5.7-15.7), p<0.001 | 10.7 | mean_difference | percent |  | [5.7, 15.7] |  | p<0.001 |  | participant | p. 22 ✓ “Mean(SD) \| 39.2(9.5) \| 49.9(12.9) \| 10.7(5.7-15.7), p<0.001” | p. 3 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18% (95% CI: 12.7 to 23.2, p<0.001), followed by Indonesia 10.7% (95% CI: 5.7 to 15.7, p <0.001) and the Netherlands 7.2% (95% CI: 3.7 to 10.7, p<0.001).” |
| E1_median | supporting | Table 2, panel Panel A-Within Country Effects, col Without Access, row Median(IQR) | Comparison of medians | 40 | 38.9 |  | 41 | 49.0 |  | 81 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Median(IQR) \| 38.9(34.4-44.5) \| 49(39.7-57.4)” |  |
| E1_ks | supporting | Table 2, panel Panel A-Within Country Effects, col Without Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test | 40 | 39.2 |  | 41 | 49.9 |  | 81 | p<0.001 |  | other | p-value |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001” |  |

*Why E1_main is the main estimate:* Main regression result for this subgroup in the primary results table.

### E2 — In T1, T1 versus C1 on O1, for Kenya

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) | Difference in means | 30 | 47.0 | 10.0 | 30 | 65.0 | 10.4 | 60 | 18(12.7-23.2), p<0.001 | 18.0 | mean_difference | percent |  | [12.7, 23.2] |  | p<0.001 |  | participant | p. 22 ✓ “Mean(SD) \| 47(10) \| 65(10.4) \| 18(12.7-23.2), p<0.001” | p. 3 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18% (95% CI: 12.7 to 23.2, p<0.001), followed by Indonesia 10.7% (95% CI: 5.7 to 15.7, p <0.001) and the Netherlands 7.2% (95% CI: 3.7 to 10.7, p<0.001).” |
| E2_median | supporting | Table 2, panel Panel A-Within Country Effects, col Without Access, row Median(IQR) | Comparison of medians | 30 | 48.1 |  | 30 | 66.8 |  | 60 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Median(IQR) \| 48.1(37.8-54.7) \| 66.8(62.7-72.4)” |  |
| E2_ks | supporting | Table 2, panel Panel A-Within Country Effects, col Without Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test | 30 | 47.0 |  | 30 | 65.0 |  | 60 | p<0.001 |  | other | p-value |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001” |  |

*Why E2_main is the main estimate:* Main regression result for this subgroup in the primary results table.

### E3 — In T1, T1 versus C1 on O1, for Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) | Difference in means | 58 | 54.2 | 6.5 | 50 | 61.4 | 10.9 | 108 | 7.2(3.7-10.7), p<0.001 | 7.2 | mean_difference | percent |  | [3.7, 10.7] |  | p<0.001 |  | participant | p. 22 ✓ “Mean(SD) \| 54.2(6.5) \| 61.4(10.9) \| 7.2(3.7-10.7), p<0.001” | p. 3 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18% (95% CI: 12.7 to 23.2, p<0.001), followed by Indonesia 10.7% (95% CI: 5.7 to 15.7, p <0.001) and the Netherlands 7.2% (95% CI: 3.7 to 10.7, p<0.001).” |
| E3_median | supporting | Table 2, panel Panel A-Within Country Effects, col Without Access, row Median(IQR) | Comparison of medians | 58 | 55.5 |  | 50 | 61.9 |  | 108 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Median(IQR) \| 55.5(50.6-59.6) \| 61.9(57.9-68.7)” |  |
| E3_ks | supporting | Table 2, panel Panel A-Within Country Effects, col Without Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test | 58 | 54.2 |  | 50 | 61.4 |  | 108 | p<0.001 |  | other | p-value |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001” |  |

*Why E3_main is the main estimate:* Main regression result for this subgroup in the primary results table.

### E4 — In T1, T1 versus C1 on O1, for internal medicine

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | text | Difference in means for internal medicine subgroup |  |  |  |  |  |  |  | 10.6% | 10.6 | mean_difference | percent |  | [3.4, 17.9] | 0.006 | p=0.006 |  |  | p. 3 ✓ “We found a correspondingly smaller effect of 10.6% (95% CI: 3.4 to 17.9, p=0.006) for the internal medicine residents” |  |

*Why E4_main is the main estimate:* Subgroup analysis reported in text.

### E5 — In T1, T1 versus C1 on O1, for non-internal medicine

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | text | Difference in means for non-internal medicine subgroup |  |  |  |  |  |  |  | 20.5% | 20.5 | mean_difference | percent |  | [13.5, 27.5] |  | p<0.001 |  |  | p. 3 ✓ “which found a larger effect of 20.5% (95% CI: 13.5 to 27.5, p<0.001) for the non-internal medicine subgroup.” |  |

*Why E5_main is the main estimate:* Subgroup analysis reported in text.

### E6 — In T1, T1 versus C1 on O1, for Indonesia vs Kenya

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) | Difference in differences (interaction of access and country) |  | 7.8 |  |  | 15.1 |  |  | 7.3(0.1-14.5),p=0.05 | 7.3 | interaction | percent |  | [0.1, 14.5] | 0.05 | p=0.05 |  | participant | p. 22 ✓ “Mean (95% CI) \| 7.8(3.1-12.5),p=0.001 \| 15.1(9.6-20.6),p<0.001 \| 7.3(0.1-14.5),p=0.05” | p. 4 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% (95% CI: -9.6 to 2.5, p=0.25) and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3% (95% CI: 0.1 to 14.5, p=0.05).” |

*Why E6_main is the main estimate:* Main cross-national effect reported in Table 2.

### E7 — In T1, T1 versus C1 on O1, for Indonesia vs Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) | Difference in differences (interaction of access and country) |  | 15.0 |  |  | 11.5 |  |  | -3.5(-9.6-2.5),p=0.25 | -3.5 | interaction | percent |  | [-9.6, 2.5] | 0.25 | p=0.25 |  | participant | p. 22 ✓ “Mean (95% CI) \| 15(11.6-18.4),p<0.001 \| 11.5(6.4-16.5),p<0.001 \| -3.5(-9.6-2.5),p=0.25” | p. 4 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% (95% CI: -9.6 to 2.5, p=0.25) and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3% (95% CI: 0.1 to 14.5, p=0.05).” |

*Why E7_main is the main estimate:* Main cross-national effect reported in Table 2.

### E8 — In T1, T1 versus C1 on O1, for Kenya vs Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) | Difference in differences (interaction of access and country) |  | 7.2 |  |  | -3.6 |  |  | -10.8(-17- -4.6),p <0.001 | -10.8 | interaction | percent |  | [-17.0, -4.6] |  | p <0.001 |  | participant | p. 22 ✓ “Mean (95% CI) \| 7.2(3.2-11.1),p<0.001 \| -3.6(-8.5-1.3),p=0.14 \| -10.8(-17- -4.6),p <0.001” | p. 4 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples,-10.8% (95% CI: -17 to -4.6, p<0.001).” |

*Why E8_main is the main estimate:* Main cross-national effect reported in Table 2.

### E9 — In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Indonesia

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 3, col Mean Differences (CI 95%), row Mean(SD) | Difference in means by usage intensity | 22 | 42.4 | 10.0 | 19 | 58.5 | 10.4 | 41 | 16.1(9.6-22.5), p<0.001 | 16.1 | mean_difference | percent |  | [9.6, 22.5] |  | p<0.001 |  | participant | p. 23 ✓ “Mean(SD) \| 42.4(10) \| 58.5(10.4) \| 16.1(9.6-22.5), p<0.001” | p. 5 ✓ “In Indonesia, we found that the High Usage sub group scored higher than the Low Usage sub group on our vignettes by 16.1% (95% CI: 9.6 to 22.5, p<0.001).” |
| E9_median | supporting | Table 3, col Low Usage, row Median(IQR) | Comparison of medians | 22 | 40.6 |  | 19 | 56.1 |  | 41 |  |  | other | percent |  |  |  |  |  |  | p. 23 ✓ “Median(IQR) \| 40.6(32.6-49) \| 56.1(51.6-69.4)” |  |

*Why E9_main is the main estimate:* Main table for usage effects.

### E10 — In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Kenya

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 3, col Mean Differences (CI 95%), row Mean(SD) | Difference in means by usage intensity | 15 | 60.8 | 11.7 | 15 | 69.2 | 7.2 | 30 | 8.4(1.1-15.6), p0.03 | 8.4 | mean_difference | percent |  | [1.1, 15.6] | 0.03 | p0.03 |  | participant | p. 23 ✓ “Mean(SD) \| 60.8(11.7) \| 69.2(7.2) \| 8.4(1.1-15.6), p0.03” | p. 5 ✓ “In Kenya, the estimated difference was 8.4% (95% CI: 1.1 to 15.6, p=0.03).” |
| E10_median | supporting | Table 3, col Low Usage, row Median(IQR) | Comparison of medians | 15 | 65.1 |  | 15 | 69.4 |  | 30 |  |  | other | percent |  |  |  |  |  |  | p. 23 ✓ “Median(IQR) \| 65.1(51.7-70.6) \| 69.4(64.9-73.5)” |  |

*Why E10_main is the main estimate:* Main table for usage effects.

### E11 — In T1, T1 versus C1 on O1, for High Usage vs Low Usage in Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 3, col Mean Differences (CI 95%), row Mean(SD) | Difference in means by usage intensity | 25 | 57.6 | 10.3 | 25 | 65.1 | 10.3 | 50 | 7.5(1.6-13.3), p0.01 | 7.5 | mean_difference | percent |  | [1.6, 13.3] | 0.01 | p0.01 |  | participant | p. 23 ✓ “Mean(SD) \| 57.6(10.3) \| 65.1(10.3) \| 7.5(1.6-13.3), p0.01” | p. 5 ✓ “In the Netherlands, the difference was 7.5% (95% CI: 1.6 to 13.3, p=0.01).” |
| E11_median | supporting | Table 3, col Low Usage, row Median(IQR) | Comparison of medians | 25 | 58.3 |  | 25 | 64.0 |  | 50 |  |  | other | percent |  |  |  |  |  |  | p. 23 ✓ “Median(IQR) \| 58.3(56-65) \| 64(61.8-70.3)” |  |

*Why E11_main is the main estimate:* Main table for usage effects.

### E12 — In T1, T1 versus C1 on O2, for Indonesia

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_levels | main | text | Comparison of IQR | 40 | 10.1 |  | 41 | 17.7 |  | 81 |  |  | other | percent |  |  |  |  |  |  | p. 3 ✓ “In Indonesia, we found a larger Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |  |

*Why E12_levels is the main estimate:* Level estimates from text.

### E13 — In T1, T1 versus C1 on O2, for Kenya

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_levels | main | text | Comparison of IQR | 30 | 16.9 |  | 30 | 9.7 |  | 60 |  |  | other | percent |  |  |  |  |  |  | p. 3 ✓ “In contrast, for the Kenyan samples the IQR was narrower for those with access (9.7%) compared to those the without (16.9%).” |  |

*Why E13_levels is the main estimate:* Level estimates from text.

### E14 — In T1, T1 versus C1 on O2, for Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_levels | main | text | Comparison of IQR | 58 | 9.0 |  | 50 | 10.8 |  | 108 |  |  | other | percent |  |  |  |  |  |  | p. 3 ✓ “In the Netherlands we observed a similar IQR range for those with access (10.8%) to those without (9%).” |  |

*Why E14_levels is the main estimate:* Level estimates from text.

### E15 — In T1, T1 versus C1 on O3, for Indonesia

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_levels | main | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) | Comparison of SD | 40 | 9.5 |  | 41 | 12.9 |  | 81 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Mean(SD) \| 39.2(9.5) \| 49.9(12.9) \| 10.7(5.7-15.7), p<0.001” | p. 3 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)” |

*Why E15_levels is the main estimate:* Level estimates from Table 2.

### E16 — In T1, T1 versus C1 on O3, for Kenya

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_levels | main | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) | Comparison of SD | 30 | 10.0 |  | 30 | 10.4 |  | 60 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Mean(SD) \| 47(10) \| 65(10.4) \| 18(12.7-23.2), p<0.001” |  |

*Why E16_levels is the main estimate:* Level estimates from Table 2.

### E17 — In T1, T1 versus C1 on O3, for Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_levels | main | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) | Comparison of SD | 58 | 6.5 |  | 50 | 10.9 |  | 108 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Mean(SD) \| 54.2(6.5) \| 61.4(10.9) \| 7.2(3.7-10.7), p<0.001” |  |

*Why E17_levels is the main estimate:* Level estimates from Table 2.

### E18 — In T1, T1 versus C1 on O4, for Indonesia

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_levels | main | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) | Comparison of Min-Max range | 40 | 42.2 |  | 41 | 49.5 |  | 81 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Min-Max Difference (Min-Max) \| 42.2(17.6-59.8) \| 49.5(27.1-76.6)” | p. 3 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%).” |

*Why E18_levels is the main estimate:* Level estimates from Table 2.

### E19 — In T1, T1 versus C1 on O4, for Kenya

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_levels | main | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) | Comparison of Min-Max range | 30 | 37.4 |  | 30 | 39.9 |  | 60 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Min-Max Difference (Min-Max) \| 37.4(27.1-64.5) \| 39.9(41-80.9)” | p. 4 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” |

*Why E19_levels is the main estimate:* Level estimates from Table 2.

### E20 — In T1, T1 versus C1 on O4, for Netherlands

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_levels | main | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) | Comparison of Min-Max range | 58 | 25.4 |  | 50 | 55.9 |  | 108 |  |  | other | percent |  |  |  |  |  |  | p. 22 ✓ “Min-Max Difference (Min-Max) \| 25.4(39-64.4) \| 55.9(24.4-80.3)” | p. 3 ✓ “This was even more pronounced for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4%).” |

*Why E20_levels is the main estimate:* Level estimates from Table 2.

### E21 — In T1, A1 versus C1 on O1, for Indonesia

*No estimate mapped.*

### E22 — In T1, A1 versus C1 on O1, for Kenya

*No estimate mapped.*

### E23 — In T1, A1 versus C1 on O1, for Netherlands

*No estimate mapped.*

### E24 — In T1, T1 versus A1 on O1, for Indonesia

*No estimate mapped.*

### E25 — In T1, T1 versus A1 on O1, for Kenya

*No estimate mapped.*

### E26 — In T1, T1 versus A1 on O1, for Netherlands

*No estimate mapped.*

### Estimands without a number

- E21: The paper compares the AI's performance to the maximum score of the control group without testing an average difference.
- E22: The paper compares the AI's performance to the maximum score of the control group without testing an average difference.
- E23: The paper compares the AI's performance to the maximum score of the control group without testing an average difference.
- E24: The paper compares the AI's performance to percentiles of the treatment group without testing an average difference.
- E25: The paper compares the AI's performance to percentiles of the treatment group without testing an average difference.
- E26: The paper compares the AI's performance to percentiles of the treatment group without testing an average difference.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Panel B - Cross-National Effects, row Kolmogorov-Smirnov: Differences in score distributions across countries within the With Access or Without Access groups.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 3 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | 1 |
| sample_size | 249 (p. 3 ✓) |
| preregistered | "yes" (p. 8 ✓) |
| preregistration_id | "AEARCTR-0013399" (p. 8 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 8 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The experiment is conducted across three countries (Indonesia, Kenya, Netherlands) with physicians completing 4 clinical vignettes." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical vignettes" |
| task_label | "analytical_problem_solving" (p. 2 ✓) |
| soc_major_group | "29" (p. 3 ✓) |
| task_structure | "closed" (p. 2 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants completed 4 globally prevalent primary care vignettes." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without Access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 9 ✓) |
| sample_population | "Control group participants" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 2 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "No access to a large language model and no access to internet search or other traditional resources." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With Access" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "Intervention group participants" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 2 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Access to GPT-4o through an integrated interface, with optional usage and provided prompting instructions." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✓) |
| ai_use_required | "optional" (p. 8 ✓) |
| is_agentic | false (p. 8 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "GPT-4o benchmark" |
| is_baseline | true |
| control_type | "ai_alone" (p. 4 ✓) |
| sample_population | "LLM alone" (p. 4 ✓) |
| sample_population_type | "ai_alone" (p. 4 ✓) |
| sample_expertise | "not_stated" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Vignettes evaluated directly by GPT-4o using zero-shot prompting with no human intervention." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 49 result row(s) (20 reference-arm rows, 40 marked main). Quotes found: 134/135.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average Physician Vignette Score | Indonesia |  | reference | ✓ | 40 | 39.2 | 9.5 |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | Indonesia |  | main | ✓ | 41 | 49.9 | 12.9 | 10.7(5.7-15.7), p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | Indonesia |  | supporting |  | 41 | 49.0 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Median(IQR) |
| T1 | T1 | C | Average Physician Vignette Score | Indonesia |  | supporting |  | 41 | 49.9 |  | p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Without Access, row Kolmogorov-Smirnov |
| T1 | C |  | Average Physician Vignette Score | Kenya |  | reference | ✓ | 30 | 47.0 | 10.0 |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | Kenya |  | main | ✓ | 30 | 65.0 | 10.4 | 18(12.7-23.2), p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | Kenya |  | supporting |  | 30 | 66.8 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Median(IQR) |
| T1 | T1 | C | Average Physician Vignette Score | Kenya |  | supporting |  | 30 | 65.0 |  | p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Without Access, row Kolmogorov-Smirnov |
| T1 | C |  | Average Physician Vignette Score | Netherlands |  | reference | ✓ | 58 | 54.2 | 6.5 |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | Netherlands |  | main | ✓ | 50 | 61.4 | 10.9 | 7.2(3.7-10.7), p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | Netherlands |  | supporting |  | 50 | 61.9 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Median(IQR) |
| T1 | T1 | C | Average Physician Vignette Score | Netherlands |  | supporting |  | 50 | 61.4 |  | p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Without Access, row Kolmogorov-Smirnov |
| T1 | C |  | Average Physician Vignette Score | internal medicine |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average Physician Vignette Score | internal medicine |  | main | ✓ |  |  |  | 10.6% |  | 0.006 | text |
| T1 | C |  | Average Physician Vignette Score | non-internal medicine |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average Physician Vignette Score | non-internal medicine |  | main | ✓ |  |  |  | 20.5% |  | p<0.001 | text |
| T1 | C |  | Average Physician Vignette Score | Indonesia vs Kenya |  | reference | ✓ |  | 7.8 |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | T1 | C | Average Physician Vignette Score | Indonesia vs Kenya |  | main | ✓ |  | 15.1 |  | 7.3(0.1-14.5),p=0.05 |  | 0.05 | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | C |  | Average Physician Vignette Score | Indonesia vs Netherlands |  | reference | ✓ |  | 15.0 |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | T1 | C | Average Physician Vignette Score | Indonesia vs Netherlands |  | main | ✓ |  | 11.5 |  | -3.5(-9.6-2.5),p=0.25 |  | 0.25 | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | C |  | Average Physician Vignette Score | Kenya vs Netherlands |  | reference | ✓ |  | 7.2 |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | T1 | C | Average Physician Vignette Score | Kenya vs Netherlands |  | main | ✓ |  | -3.6 |  | -10.8(-17- -4.6),p <0.001 |  | p <0.001 | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | C |  | Average Physician Vignette Score | High Usage vs Low Usage in Indonesia |  | reference | ✓ | 22 | 42.4 | 10.0 |  |  |  | Table 3, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | High Usage vs Low Usage in Indonesia |  | main | ✓ | 19 | 58.5 | 10.4 | 16.1(9.6-22.5), p<0.001 |  | p<0.001 | Table 3, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | High Usage vs Low Usage in Indonesia |  | supporting |  | 19 | 56.1 |  |  |  |  | Table 3, col Low Usage, row Median(IQR) |
| T1 | C |  | Average Physician Vignette Score | High Usage vs Low Usage in Kenya |  | reference | ✓ | 15 | 60.8 | 11.7 |  |  |  | Table 3, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | High Usage vs Low Usage in Kenya |  | main | ✓ | 15 | 69.2 | 7.2 | 8.4(1.1-15.6), p0.03 |  | 0.03 | Table 3, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | High Usage vs Low Usage in Kenya |  | supporting |  | 15 | 69.4 |  |  |  |  | Table 3, col Low Usage, row Median(IQR) |
| T1 | C |  | Average Physician Vignette Score | High Usage vs Low Usage in Netherlands |  | reference | ✓ | 25 | 57.6 | 10.3 |  |  |  | Table 3, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | High Usage vs Low Usage in Netherlands |  | main | ✓ | 25 | 65.1 | 10.3 | 7.5(1.6-13.3), p0.01 |  | 0.01 | Table 3, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | High Usage vs Low Usage in Netherlands |  | supporting |  | 25 | 64.0 |  |  |  |  | Table 3, col Low Usage, row Median(IQR) |
| T1 | C |  | Interquartile Range (IQR) of Vignette Scores | Indonesia |  | reference | ✓ | 40 | 10.1 |  |  |  |  | text |
| T1 | T1 | C | Interquartile Range (IQR) of Vignette Scores | Indonesia |  | main | ✓ | 41 | 17.7 |  |  |  |  | text |
| T1 | C |  | Interquartile Range (IQR) of Vignette Scores | Kenya |  | reference | ✓ | 30 | 16.9 |  |  |  |  | text |
| T1 | T1 | C | Interquartile Range (IQR) of Vignette Scores | Kenya |  | main | ✓ | 30 | 9.7 |  |  |  |  | text |
| T1 | C |  | Interquartile Range (IQR) of Vignette Scores | Netherlands |  | reference | ✓ | 58 | 9.0 |  |  |  |  | text |
| T1 | T1 | C | Interquartile Range (IQR) of Vignette Scores | Netherlands |  | main | ✓ | 50 | 10.8 |  |  |  |  | text |
| T1 | C |  | Standard Deviation (SD) of Vignette Scores | Indonesia |  | reference | ✓ | 40 | 9.5 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) |
| T1 | T1 | C | Standard Deviation (SD) of Vignette Scores | Indonesia |  | main | ✓ | 41 | 12.9 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) |
| T1 | C |  | Standard Deviation (SD) of Vignette Scores | Kenya |  | reference | ✓ | 30 | 10.0 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) |
| T1 | T1 | C | Standard Deviation (SD) of Vignette Scores | Kenya |  | main | ✓ | 30 | 10.4 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) |
| T1 | C |  | Standard Deviation (SD) of Vignette Scores | Netherlands |  | reference | ✓ | 58 | 6.5 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) |
| T1 | T1 | C | Standard Deviation (SD) of Vignette Scores | Netherlands |  | main | ✓ | 50 | 10.9 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Mean(SD) |
| T1 | C |  | Min-Max Difference of Vignette Scores | Indonesia |  | reference | ✓ | 40 | 42.2 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) |
| T1 | T1 | C | Min-Max Difference of Vignette Scores | Indonesia |  | main | ✓ | 41 | 49.5 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) |
| T1 | C |  | Min-Max Difference of Vignette Scores | Kenya |  | reference | ✓ | 30 | 37.4 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) |
| T1 | T1 | C | Min-Max Difference of Vignette Scores | Kenya |  | main | ✓ | 30 | 39.9 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) |
| T1 | C |  | Min-Max Difference of Vignette Scores | Netherlands |  | reference | ✓ | 58 | 25.4 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) |
| T1 | T1 | C | Min-Max Difference of Vignette Scores | Netherlands |  | main | ✓ | 50 | 55.9 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Without Access, row Min-Max Difference (Min-Max) |

### Checks: 18 failing, 144 warnings

- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "resident and attending physicians in family and internal medicine"
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 49.9 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 65.0 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 61.4 does not appear in its quote
- **fail** `estimates[E2_main]` source_cell_mismatch: effect 18.0 is not printed in the cited cell “10.7(5.7-15.7), p<0.001” (Table 2, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[E3_main]` source_cell_mismatch: effect 7.2 is not printed in the cited cell “10.7(5.7-15.7), p<0.001” (Table 2, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[E7_main]` source_cell_mismatch: effect -3.5 is not printed in the cited cell “7.3(0.1-14.5),p=0.05” (Table 2, row “Mean (95% CI)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[E8_main]` source_cell_mismatch: effect -10.8 is not printed in the cited cell “7.3(0.1-14.5),p=0.05” (Table 2, row “Mean (95% CI)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[E10_main]` source_cell_mismatch: effect 8.4 is not printed in the cited cell “16.1(9.6-22.5), p<0.001” (Table 3, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[E11_main]` source_cell_mismatch: effect 7.5 is not printed in the cited cell “16.1(9.6-22.5), p<0.001” (Table 3, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[E1_main]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 2, column 3): E1_main, E2_main, E3_main
- **fail** `estimates[E1_median]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 3, column 1): E1_median, E2_median, E3_median
- **fail** `estimates[E1_ks]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 5, column 1): E1_ks, E2_ks, E3_ks
- **fail** `estimates[E6_main]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 1, column 3): E6_main, E7_main, E8_main
- **fail** `estimates[E9_main]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 2, column 3): E9_main, E10_main, E11_main
- **fail** `estimates[E9_median]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 3, column 1): E9_median, E10_median, E11_median
- **fail** `estimates[E15_levels]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 2, column 1): E15_levels, E16_levels, E17_levels
- **fail** `estimates[E18_levels]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 4, column 1): E18_levels, E19_levels, E20_levels
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 81 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 81 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 81 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 108 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 108 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 108 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 22 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 19 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 19 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 15 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` n_not_in_quote: n = 41 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 81 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` n_not_in_quote: n = 30 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].stats:n` n_not_in_quote: n = 30 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 108 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 81 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 108 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` n_not_in_quote: n = 41 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[44].effect:n_obs` number_on_page_not_in_quote: n_obs = 81 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 60 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 4 of 4
- estimands: 26 in both runs, 0 only here, 0 only in r2
- estimates: 29 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 38 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also inequality (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[0].arms[2].sample_expertise`: 'not_applicable' by 2 of 3 readings; also not_stated (1)
