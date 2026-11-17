# Split extraction, a trial — Impact of LLM assistance on physician decision-making: a multi-country randomized controlled trial (1637600cacb0)

Four passes run 2026-11-17 23:39 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 99,560 input and 106,377 output tokens, about $1.48. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical Vignettes Assessment | Participants completed 4 clinical vignettes in simulated primary care scenarios, answering in an online environment. Responses were independently graded against evidence-based best practice rubrics. | Resident and attending physicians in Indonesia, Kenya, and the Netherlands | p. 8 ✓ “Participants completed 4 clinical vignettes, designed to simulate patient-physician consultations.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Indonesia - Without Access | Control condition with no LLM access or additional resources | Resident physicians in Indonesia | 40 | p. 21 ✓ “Observations \| 81 \| 40 \| 41” | p. 3 ✓ “We recruited 249 resident physicians: 81 in Indonesia... Participants were randomly assigned to either a control or intervention group” |
| T1 | T1 |  |  | Indonesia - With Access | Access to GPT-4o via an interface | Resident physicians in Indonesia | 41 | p. 21 ✓ “Observations \| 81 \| 40 \| 41” | p. 3 ✓ “Participants were randomly assigned to either a control or intervention group, with the latter receiving access to an LLM (GPT-4o).” |
| C2 | T1 | yes | no_ai_concurrent | Kenya - Without Access | Control condition with no LLM access or additional resources | Resident physicians and medical officers in Kenya | 30 | p. 21 ✓ “Observations \| ... \| 60 \| 30 \| 30” | p. 3 ✓ “We recruited 249 resident physicians: ... 60 in Kenya... Participants were randomly assigned to either a control or intervention group” |
| T2 | T1 |  |  | Kenya - With Access | Access to GPT-4o via an interface | Resident physicians and medical officers in Kenya | 30 | p. 21 ✓ “Observations \| ... \| 60 \| 30 \| 30” | p. 3 ✓ “Participants were randomly assigned to either a control or intervention group, with the latter receiving access to an LLM (GPT-4o).” |
| C3 | T1 | yes | no_ai_concurrent | Netherlands - Without Access | Control condition with no LLM access or additional resources | Family medicine specialists in the Netherlands | 58 | p. 21 ✓ “Observations \| ... \| 108 \| 58 \| 50” | p. 3 ✓ “was 13 in Indonesia, 11.8 in Kenya, and 13.9 in the Netherlands Participants were randomly assigned to either a control or intervention group” |
| T3 | T1 |  |  | Netherlands - With Access | Access to GPT-4o via an interface | Family medicine specialists in the Netherlands | 50 | p. 21 ✓ “Observations \| ... \| 108 \| 58 \| 50” | p. 3 ✓ “Participants were randomly assigned to either a control or intervention group, with the latter receiving access to an LLM (GPT-4o).” |
| C4 | T1 | yes | ai_alone | GPT-4o alone - Indonesia | GPT-4o zero-shot response without a human | LLM output |  |  | p. 4 ✓ “To assess the baseline performance of the LLM alone, we input the vignette cases exactly as they were shown to physicians into GPT-4o exactly once” |
| C5 | T1 | yes | ai_alone | GPT-4o alone - Kenya | GPT-4o zero-shot response without a human | LLM output |  |  | p. 4 ✓ “To assess the baseline performance of the LLM alone, we input the vignette cases exactly as they were shown to physicians into GPT-4o exactly once” |
| C6 | T1 | yes | ai_alone | GPT-4o alone - Netherlands | GPT-4o zero-shot response without a human | LLM output |  |  | p. 4 ✓ “To assess the baseline performance of the LLM alone, we input the vignette cases exactly as they were shown to physicians into GPT-4o exactly once” |
| C7 | T1 | yes | other | Indonesia - Low Usage | GPT-4o access with below-median usage | Resident physicians in Indonesia | 22 | p. 23 ✓ “Indonesia; Observations(%); 22(54%)” | p. 4 ✗ “we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM use detected in each country” |
| T4 | T1 |  |  | Indonesia - High Usage | GPT-4o access with above-median usage | Resident physicians in Indonesia | 19 | p. 23 ✗ “19(46%)” | p. 4 ✓ “To further explore the impact of usage intensity, we classified physicians in the intervention group into High Usage and Low Usage groups” |
| C8 | T1 | yes | other | Kenya - Low Usage | GPT-4o access with below-median usage | Resident physicians and medical officers in Kenya | 15 | p. 23 ✓ “Kenya; Observations(%); 15(50%)” | p. 4 ✗ “we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM use detected in each country” |
| T5 | T1 |  |  | Kenya - High Usage | GPT-4o access with above-median usage | Resident physicians and medical officers in Kenya | 15 | p. 23 ✗ “15(50%)” | p. 4 ✓ “To further explore the impact of usage intensity, we classified physicians in the intervention group into High Usage and Low Usage groups” |
| C9 | T1 | yes | other | Netherlands - Low Usage | GPT-4o access with below-median usage | Family medicine specialists in the Netherlands | 25 | p. 23 ✓ “Netherlands; Observations(%); 25(50%)” | p. 4 ✗ “we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM use detected in each country” |
| T6 | T1 |  |  | Netherlands - High Usage | GPT-4o access with above-median usage | Family medicine specialists in the Netherlands | 25 | p. 23 ✗ “25(50%)” | p. 4 ✓ “To further explore the impact of usage intensity, we classified physicians in the intervention group into High Usage and Low Usage groups” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Average Physician Vignette Score | % | up | performance | pass_rate | productivity_quality | output | percent correct score based on weighted sum of present items evaluated by independent reviewers against rubrics | p. 10 ✓ “The primary outcome was calculated as the weighted sum of present items divided by the weighted sum of total possible items, creating a percent correct score” |
| O2 | Min-Max Difference of Vignette Scores | % | neutral | performance | dispersion | performance_dispersion | worker | difference between the lowest and the highest scorers within the arm | p. 3 ✓ “the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%).” |
| O3 | Vignette Score Distribution | p-value | neutral | performance | dispersion | performance_dispersion | worker | Kolmogorov-Smirnov test comparing the distributions of average physician scores | p. 4 ✓ “Cross-country Kolmogorov-Smirnov tests confirm that the statistical distribution of physician scores were significantly different for each pairwise comparison” |
| O4 | Inter-quartile Range (IQR) of Vignette Scores | % | neutral | performance | dispersion | performance_dispersion | worker | IQR of average vignette scores within the arm | p. 3 ✓ “In Indonesia, we found a larger Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |
| O5 | Standard Deviation (SD) of Vignette Scores | percentage points | neutral | performance | dispersion | performance_dispersion | worker | standard deviation of average vignette scores within the arm | p. 3 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In T1, T_ID versus C_ID on Average Physician Vignette Score, for full sample. | p. 3 ✓ “Table 2 presents linear regression model estimates for the effect of LLM access on physician average vignette scores.” |
| E2 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In T1, T_KE versus C_KE on Average Physician Vignette Score, for full sample. | p. 3 ✓ “Table 2 presents linear regression model estimates for the effect of LLM access on physician average vignette scores.” |
| E3 | T1 | T3 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In T1, T_NL versus C_NL on Average Physician Vignette Score, for full sample. | p. 3 ✓ “Table 2 presents linear regression model estimates for the effect of LLM access on physician average vignette scores.” |
| E4 | T1 | T2 vs C2 | O1 | non-internal medicine resident |  | ai_vs_no_ai |  |  | In T1, T_KE versus C_KE on Average Physician Vignette Score, for non-internal medicine resident. | p. 3 ✓ “We address the effect of the Kenyan non-internal medicine resident subgroup in Supplement 2, which found a larger effect of 20.5%” |
| E5 | T1 | T2 vs C2 | O1 | internal medicine resident |  | ai_vs_no_ai |  |  | In T1, T_KE versus C_KE on Average Physician Vignette Score, for internal medicine resident. | p. 3 ✓ “We found a correspondingly smaller effect of 10.6% (95% CI: 3.4 to 17.9, p=0.006) for the internal medicine residents” |
| E6 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T_ID versus C_ID on Min-Max Difference of Vignette Scores, for full sample. | p. 3 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%).” |
| E7 | T1 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T_KE versus C_KE on Min-Max Difference of Vignette Scores, for full sample. | p. 4 ✓ “we detected a similar difference for those with access (39.9%) compared to those without (37.4” |
| E8 | T1 | T3 vs C3 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T_NL versus C_NL on Min-Max Difference of Vignette Scores, for full sample. | p. 3 ✓ “This was even more pronounced for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4%).” |
| E9 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T_ID versus C_ID on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM access ... Kolmogorov-Smirnov” |
| E10 | T1 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T_KE versus C_KE on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM access ... Kolmogorov-Smirnov” |
| E11 | T1 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T_NL versus C_NL on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores Across Countries With and Without LLM access ... Kolmogorov-Smirnov” |
| E12 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In T1, T_ID versus C_ID on Inter-quartile Range (IQR) of Vignette Scores, for full sample. | p. 3 ✓ “In Indonesia, we found a larger Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |
| E13 | T1 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  |  | In T1, T_KE versus C_KE on Inter-quartile Range (IQR) of Vignette Scores, for full sample. | p. 3 ✓ “In contrast, for the Kenyan samples the IQR was narrower for those with access (9.7%) compared to those the without (16.9%).” |
| E14 | T1 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  |  | In T1, T_NL versus C_NL on Inter-quartile Range (IQR) of Vignette Scores, for full sample. | p. 3 ✓ “In the Netherlands we observed a similar IQR range for those with access (10.8%) to those without (9%).” |
| E15 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In T1, T_ID versus C_ID on Standard Deviation (SD) of Vignette Scores, for full sample. | p. 3 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)” |
| E16 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  |  | In T1, T_KE versus C_KE on Standard Deviation (SD) of Vignette Scores, for full sample. | p. 3 ✓ “Standard deviations were broadly similar in Kenya.” |
| E17 | T1 | T3 vs C3 | O5 | full sample |  | ai_vs_no_ai |  |  | In T1, T_NL versus C_NL on Standard Deviation (SD) of Vignette Scores, for full sample. | p. 3 ✓ “and also for those with access in the Netherlands (10.9) compared to without (6.5).” |
| E18 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, C_KE versus C_ID on Average Physician Vignette Score, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Kenya” |
| E19 | T1 | C3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, C_NL versus C_ID on Average Physician Vignette Score, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Netherlands” |
| E20 | T1 | C3 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, C_NL versus C_KE on Average Physician Vignette Score, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Kenya - Netherlands” |
| E21 | T1 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, C_KE versus C_ID on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Kenya ... Kolmogorov-Smirnov” |
| E22 | T1 | C3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, C_NL versus C_ID on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Netherlands ... Kolmogorov-Smirnov” |
| E23 | T1 | C3 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, C_NL versus C_KE on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Kenya - Netherlands ... Kolmogorov-Smirnov” |
| E24 | T1 | T2 vs T1 | O1 | full sample |  | other |  | Table 2 | In T1, T_KE versus T_ID on Average Physician Vignette Score, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Kenya” |
| E25 | T1 | T3 vs T1 | O1 | full sample |  | other |  | Table 2 | In T1, T_NL versus T_ID on Average Physician Vignette Score, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Netherlands” |
| E26 | T1 | T3 vs T2 | O1 | full sample |  | other |  | Table 2 | In T1, T_NL versus T_KE on Average Physician Vignette Score, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Kenya - Netherlands” |
| E27 | T1 | T2 vs T1 | O3 | full sample |  | other |  | Table 2 | In T1, T_KE versus T_ID on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Kenya ... Kolmogorov-Smirnov” |
| E28 | T1 | T3 vs T1 | O3 | full sample |  | other |  | Table 2 | In T1, T_NL versus T_ID on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Indonesia - Netherlands ... Kolmogorov-Smirnov” |
| E29 | T1 | T3 vs T2 | O3 | full sample |  | other |  | Table 2 | In T1, T_NL versus T_KE on Vignette Score Distribution, for full sample. | p. 22 ✓ “Table 2: Comparison of Average Physician Vignette Scores... Panel B - Cross-National Effects ... Kenya - Netherlands ... Kolmogorov-Smirnov” |
| E30 | T1 | C vs C4 | O1 | highest-scoring physicians |  | human_ai_vs_ai |  |  | In T1, C_ID versus AI_ID on Average Physician Vignette Score, for highest-scoring physicians. | p. 4 ✓ “the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia(LLM=66.7%, Best Physician=59.8%)” |
| E31 | T1 | C2 vs C5 | O1 | highest-scoring physicians |  | human_ai_vs_ai |  |  | In T1, C_KE versus AI_KE on Average Physician Vignette Score, for highest-scoring physicians. | p. 4 ✓ “the model outperformed the highest-scoring physicians who did not have access to an LLM in ... Kenya (LLM=70.2%, Best Physician=64.5%)” |
| E32 | T1 | C3 vs C6 | O1 | highest-scoring physicians |  | human_ai_vs_ai |  |  | In T1, C_NL versus AI_NL on Average Physician Vignette Score, for highest-scoring physicians. | p. 4 ✓ “the model outperformed the highest-scoring physicians who did not have access to an LLM in ... and the Netherlands (LLM=74.2%, Best Physician=64.4%).” |
| E33 | T1 | T1 vs C4 | O1 | full sample |  | human_ai_vs_ai |  | Figure 2 | In T1, T_ID versus AI_ID on Average Physician Vignette Score, for full sample. | p. 4 ✓ “Comparing physicians with access to the LLM, we detect that the LLM outperformed most physicians.” |
| E34 | T1 | T2 vs C5 | O1 | full sample |  | human_ai_vs_ai |  | Figure 2 | In T1, T_KE versus AI_KE on Average Physician Vignette Score, for full sample. | p. 4 ✓ “In Kenya, the LLM scored 70.2%, putting it below the 75th percentile (72.4%).” |
| E35 | T1 | T3 vs C6 | O1 | full sample |  | human_ai_vs_ai |  | Figure 2 | In T1, T_NL versus AI_NL on Average Physician Vignette Score, for full sample. | p. 4 ✓ “While, in the Netherlands the LLM scored 74.2%, putting it above the 90th percentile (72.9%)” |
| E36 | T1 | T4 vs C7 | O1 | full sample |  | dose |  | Table 3, Figure 3 | In T1, T_ID_High versus T_ID_Low on Average Physician Vignette Score, for full sample. | p. 5 ✓ “In Indonesia, we found that the High Usage sub group scored higher than the Low Usage sub group on our vignettes by 16.1%” |
| E37 | T1 | T5 vs C8 | O1 | full sample |  | dose |  | Table 3, Figure 3 | In T1, T_KE_High versus T_KE_Low on Average Physician Vignette Score, for full sample. | p. 5 ✓ “In Kenya, the estimated difference was 8.4% (95% CI: 1.1 to 15.6, p=0.03).” |
| E38 | T1 | T6 vs C9 | O1 | full sample |  | dose |  | Table 3, Figure 3 | In T1, T_NL_High versus T_NL_Low on Average Physician Vignette Score, for full sample. | p. 5 ✓ “In the Netherlands, the difference was 7.5% (95% CI: 1.6 to 13.3, p=0.01).” |
| E39 | T1 | T2 vs C2 | O1 | Kenya vs Indonesia |  | interaction |  | Table 2 | In T1, T_KE versus C_KE on Average Physician Vignette Score, for Kenya vs Indonesia. | p. 4 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% (95% CI: -9.6 to 2.5, p=0.25) and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3% (95% CI: 0.1 to 14.5, p=0.05).” |
| E40 | T1 | T3 vs C3 | O1 | Netherlands vs Indonesia |  | interaction |  | Table 2 | In T1, T_NL versus C_NL on Average Physician Vignette Score, for Netherlands vs Indonesia. | p. 4 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% (95% CI: -9.6 to 2.5, p=0.25) and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3% (95% CI: 0.1 to 14.5, p=0.05).” |
| E41 | T1 | T3 vs C3 | O1 | Netherlands vs Kenya |  | interaction |  | Table 2 | In T1, T_NL versus C_NL on Average Physician Vignette Score, for Netherlands vs Kenya. | p. 4 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples,-10.8% (95% CI: -17 to -4.6, p<0.001).” |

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
- p. 4 ✓ “we detected a similar difference for those with access (39.9%) compared to those without (37.4” — Range of scores in Kenya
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

### E1 — In T1, T_ID versus C_ID on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) | Difference of means | 40 | 39.2 | 9.5 | 41 | 49.9 | 12.9 |  | 10.7(5.7-15.7), p<0.001 | 10.7 | mean_difference | percent |  | [5.7, 15.7] |  | p<0.001 |  |  | p. 22 ✓ “Mean(SD) \| 39.2(9.5) \| 49.9(12.9) \| 10.7(5.7-15.7), p<0.001” | p. 3 ✓ “followed by Indonesia 10.7% (95% CI: 5.7 to 15.7, p <0.001)” |

*Why est_1 is the main estimate:* Main result for the effect of LLM access in Indonesia, reported in the main text and Table 2.

### E2 — In T1, T_KE versus C_KE on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) | Difference of means | 30 | 47.0 | 10.0 | 30 | 65.0 | 10.4 |  | 18(12.7-23.2), p<0.001 | 18.0 | mean_difference | percent |  | [12.7, 23.2] |  | p<0.001 |  |  | p. 22 ✓ “Mean(SD) \| 47(10) \| 65(10.4) \| 18(12.7-23.2), p<0.001” | p. 3 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18% (95% CI: 12.7 to 23.2, p<0.001)” |

*Why est_2 is the main estimate:* Main result for the effect of LLM access in Kenya, reported in the main text and Table 2.

### E3 — In T1, T_NL versus C_NL on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) | Difference of means | 58 | 54.2 | 6.5 | 50 | 61.4 | 10.9 |  | 7.2(3.7-10.7), p<0.001 | 7.2 | mean_difference | percent |  | [3.7, 10.7] |  | p<0.001 |  |  | p. 22 ✓ “Mean(SD) \| 54.2(6.5) \| 61.4(10.9) \| 7.2(3.7-10.7), p<0.001” | p. 3 ✓ “and the Netherlands 7.2% (95% CI: 3.7 to 10.7, p<0.001).” |

*Why est_3 is the main estimate:* Main result for the effect of LLM access in the Netherlands, reported in the main text and Table 2.

### E4 — In T1, T_KE versus C_KE on Average Physician Vignette Score, for non-internal medicine resident.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Subgroup: non-internal medicine resident |  |  |  |  |  |  |  | 20.5% (95% CI: 13.5 to 27.5, p<0.001) | 20.5 | mean_difference | percent |  | [13.5, 27.5] |  | p<0.001 |  |  | p. 3 ✓ “We address the effect of the Kenyan non-internal medicine resident subgroup in Supplement 2, which found a larger effect of 20.5% (95% CI: 13.5 to 27.5, p<0.001) for the non-internal medicine subgroup.” |  |

*Why est_4 is the main estimate:* Subgroup analysis reported as supplemental check in the text.

### E5 — In T1, T_KE versus C_KE on Average Physician Vignette Score, for internal medicine resident.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Subgroup: internal medicine resident |  |  |  |  |  |  |  | 10.6% (95% CI: 3.4 to 17.9, p=0.006) | 10.6 | mean_difference | percent |  | [3.4, 17.9] |  | p=0.006 |  |  | p. 3 ✓ “We found a correspondingly smaller effect of 10.6% (95% CI: 3.4 to 17.9, p=0.006) for the internal medicine residents” |  |

*Why est_5 is the main estimate:* Subgroup analysis reported as supplemental check in the text.

### E6 — In T1, T_ID versus C_ID on Min-Max Difference of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) | Descriptive Min-Max Difference |  | 42.2 |  |  | 49.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Min-Max Difference (Min-Max) \| 42.2(17.6-59.8) \| 49.5(27.1-76.6) \|” | p. 3 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%).” |

*Why est_6 is the main estimate:* Descriptive distributional outcome included in main text table.

### E7 — In T1, T_KE versus C_KE on Min-Max Difference of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) | Descriptive Min-Max Difference |  | 37.4 |  |  | 39.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Min-Max Difference (Min-Max) \| 37.4(27.1-64.5) \| 39.9(41-80.9) \|” | p. 4 ✓ “we detected a similar difference for those with access (39.9%) compared to those without (37.4” |

*Why est_7 is the main estimate:* Descriptive distributional outcome included in main text table.

### E8 — In T1, T_NL versus C_NL on Min-Max Difference of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) | Descriptive Min-Max Difference |  | 25.4 |  |  | 55.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Min-Max Difference (Min-Max) \| 25.4(39-64.4) \| 55.9(24.4-80.3) \|” | p. 3 ✓ “This was even more pronounced for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4%).” |

*Why est_8 is the main estimate:* Descriptive distributional outcome included in main text table.

### E9 — In T1, T_ID versus C_ID on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p<0.001 |  | other |  |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001 \| \|” |  |

*Why est_9 is the main estimate:* Distributional test supplementing mean difference results.

### E10 — In T1, T_KE versus C_KE on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p<0.001 |  | other |  |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001 \| \|” |  |

*Why est_10 is the main estimate:* Distributional test supplementing mean difference results.

### E11 — In T1, T_NL versus C_NL on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p<0.001 |  | other |  |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001 \| \|” |  |

*Why est_11 is the main estimate:* Distributional test supplementing mean difference results.

### E12 — In T1, T_ID versus C_ID on Inter-quartile Range (IQR) of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | text | Inter-quartile Range (IQR) |  | 10.1 |  |  | 17.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “In Indonesia, we found a larger Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |  |

*Why est_12 is the main estimate:* Reported in text to describe distributional effects.

### E13 — In T1, T_KE versus C_KE on Inter-quartile Range (IQR) of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | text | Inter-quartile Range (IQR) |  | 16.9 |  |  | 9.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “In contrast, for the Kenyan samples the IQR was narrower for those with access (9.7%) compared to those the without (16.9%).” |  |

*Why est_13 is the main estimate:* Reported in text to describe distributional effects.

### E14 — In T1, T_NL versus C_NL on Inter-quartile Range (IQR) of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | text | Inter-quartile Range (IQR) |  | 9.0 |  |  | 10.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “In the Netherlands we observed a similar IQR range for those with access (10.8%) to those without (9%).” |  |

*Why est_14 is the main estimate:* Reported in text to describe distributional effects.

### E15 — In T1, T_ID versus C_ID on Standard Deviation (SD) of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | text | Standard Deviation |  | 9.5 |  |  | 12.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)” |  |

*Why est_15 is the main estimate:* Reported in text to describe distributional effects.

### E16 — In T1, T_KE versus C_KE on Standard Deviation (SD) of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 2, panel Panel A-Within Country Effects, row Mean(SD) | Standard Deviation |  | 10.0 |  |  | 10.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 22 ✓ “Mean(SD) \| 47(10) \| 65(10.4) \| 18(12.7-23.2), p<0.001” |  |

*Why est_16 is the main estimate:* Descriptive outcome extracted from main text table as text does not print exact numbers.

### E17 — In T1, T_NL versus C_NL on Standard Deviation (SD) of Vignette Scores, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | text | Standard Deviation |  | 6.5 |  |  | 10.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “and also for those with access in the Netherlands (10.9) compared to without (6.5).” |  |

*Why est_17 is the main estimate:* Reported in text to describe distributional effects.

### E18 — In T1, C_KE versus C_ID on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Mean (95% CI) | Cross-country mean difference |  |  |  |  |  |  |  | 7.8(3.1-12.5),p=0.001 | 7.8 | mean_difference | percent |  | [3.1, 12.5] |  | p=0.001 |  |  | p. 22 ✓ “Mean (95% CI) \| 7.8(3.1-12.5),p=0.001 \| 15.1(9.6-20.6),p<0.001 \| 7.3(0.1-14.5),p=0.05” |  |

*Why est_18 is the main estimate:* Cross-national difference analysis in main text table.

### E19 — In T1, C_NL versus C_ID on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Mean (95% CI) | Cross-country mean difference |  |  |  |  |  |  |  | 15(11.6-18.4),p<0.001 | 15.0 | mean_difference | percent |  | [11.6, 18.4] |  | p<0.001 |  |  | p. 22 ✓ “Mean (95% CI) \| 15(11.6-18.4),p<0.001 \| 11.5(6.4-16.5),p<0.001 \| -3.5(-9.6-2.5),p=0.25” |  |

*Why est_19 is the main estimate:* Cross-national difference analysis in main text table.

### E20 — In T1, C_NL versus C_KE on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Mean (95% CI) | Cross-country mean difference |  |  |  |  |  |  |  | 7.2(3.2-11.1),p<0.001 | 7.2 | mean_difference | percent |  | [3.2, 11.1] |  | p<0.001 |  |  | p. 22 ✓ “Mean (95% CI) \| 7.2(3.2-11.1),p<0.001 \| -3.6(-8.5-1.3),p=0.14 \| -10.8(-17- -4.6),p <0.001” |  |

*Why est_20 is the main estimate:* Cross-national difference analysis in main text table.

### E21 — In T1, C_KE versus C_ID on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p=0.010 |  | other |  |  |  |  | p=0.010 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p=0.010 \| p<0.001 \|” |  |

*Why est_21 is the main estimate:* Cross-national distributional difference analysis in main text table.

### E22 — In T1, C_NL versus C_ID on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p<0.001 |  | other |  |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001 \| p<0.001 \|” |  |

*Why est_22 is the main estimate:* Cross-national distributional difference analysis in main text table.

### E23 — In T1, C_NL versus C_KE on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p=0.002 |  | other |  |  |  |  | p=0.002 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p=0.002 \| p=0.04 \|” |  |

*Why est_23 is the main estimate:* Cross-national distributional difference analysis in main text table.

### E24 — In T1, T_KE versus T_ID on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) | Cross-country mean difference |  |  |  |  |  |  |  | 15.1(9.6-20.6),p<0.001 | 15.1 | mean_difference | percent |  | [9.6, 20.6] |  | p<0.001 |  |  | p. 22 ✓ “Mean (95% CI) \| 7.8(3.1-12.5),p=0.001 \| 15.1(9.6-20.6),p<0.001 \| 7.3(0.1-14.5),p=0.05” |  |

*Why est_24 is the main estimate:* Cross-national difference analysis in main text table.

### E25 — In T1, T_NL versus T_ID on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) | Cross-country mean difference |  |  |  |  |  |  |  | 11.5(6.4-16.5),p<0.001 | 11.5 | mean_difference | percent |  | [6.4, 16.5] |  | p<0.001 |  |  | p. 22 ✓ “Mean (95% CI) \| 15(11.6-18.4),p<0.001 \| 11.5(6.4-16.5),p<0.001 \| -3.5(-9.6-2.5),p=0.25” |  |

*Why est_25 is the main estimate:* Cross-national difference analysis in main text table.

### E26 — In T1, T_NL versus T_KE on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) | Cross-country mean difference |  |  |  |  |  |  |  | -3.6(-8.5-1.3),p=0.14 | -3.6 | mean_difference | percent |  | [-8.5, 1.3] |  | p=0.14 |  |  | p. 22 ✓ “Mean (95% CI) \| 7.2(3.2-11.1),p<0.001 \| -3.6(-8.5-1.3),p=0.14 \| -10.8(-17- -4.6),p <0.001” |  |

*Why est_26 is the main estimate:* Cross-national difference analysis in main text table.

### E27 — In T1, T_KE versus T_ID on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p<0.001 |  | other |  |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p=0.010 \| p<0.001 \|” |  |

*Why est_27 is the main estimate:* Cross-national distributional difference analysis in main text table.

### E28 — In T1, T_NL versus T_ID on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p<0.001 |  | other |  |  |  |  | p<0.001 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p<0.001 \| p<0.001 \|” |  |

*Why est_28 is the main estimate:* Cross-national distributional difference analysis in main text table.

### E29 — In T1, T_NL versus T_KE on Vignette Score Distribution, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov | Kolmogorov-Smirnov test |  |  |  |  |  |  |  | p=0.04 |  | other |  |  |  |  | p=0.04 |  |  | p. 22 ✓ “Kolmogorov-Smirnov \| p=0.002 \| p=0.04 \|” |  |

*Why est_29 is the main estimate:* Cross-national distributional difference analysis in main text table.

### E30 — In T1, C_ID versus AI_ID on Average Physician Vignette Score, for highest-scoring physicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | text | Descriptive comparison of highest score to AI score |  | 66.7 |  |  | 59.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “As shown in Figure 2, the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia(LLM=66.7%, Best Physician=59.8%)” |  |

*Why est_30 is the main estimate:* Comparison to AI baseline reported in the text.

### E31 — In T1, C_KE versus AI_KE on Average Physician Vignette Score, for highest-scoring physicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | text | Descriptive comparison of highest score to AI score |  | 70.2 |  |  | 64.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Kenya (LLM=70.2%, Best Physician=64.5%)” |  |

*Why est_31 is the main estimate:* Comparison to AI baseline reported in the text.

### E32 — In T1, C_NL versus AI_NL on Average Physician Vignette Score, for highest-scoring physicians.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | text | Descriptive comparison of highest score to AI score |  | 74.2 |  |  | 64.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “and the Netherlands (LLM=74.2%, Best Physician=64.4%).” |  |

*Why est_32 is the main estimate:* Comparison to AI baseline reported in the text.

### E33 — In T1, T_ID versus AI_ID on Average Physician Vignette Score, for full sample.

*No estimate mapped.*

### E34 — In T1, T_KE versus AI_KE on Average Physician Vignette Score, for full sample.

*No estimate mapped.*

### E35 — In T1, T_NL versus AI_NL on Average Physician Vignette Score, for full sample.

*No estimate mapped.*

### E36 — In T1, T_ID_High versus T_ID_Low on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 3, panel Indonesia, col Mean Differences (CI 95%), row Mean(SD) | Difference in means by usage tier | 22 | 42.4 | 10.0 | 19 | 58.5 | 10.4 |  | 16.1(9.6-22.5), p<0.001 | 16.1 | mean_difference | percent |  | [9.6, 22.5] |  | p<0.001 |  |  | p. 23 ✓ “Mean(SD) \| 42.4(10) \| 58.5(10.4) \| 16.1(9.6-22.5), p<0.001” | p. 5 ✓ “In Indonesia, we found that the High Usage sub group scored higher than the Low Usage sub group on our vignettes by 16.1% (95% CI: 9.6 to 22.5, p<0.001).” |

*Why est_36 is the main estimate:* Usage intensity analysis reported in Table 3.

### E37 — In T1, T_KE_High versus T_KE_Low on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 3, panel Kenya, col Mean Differences (CI 95%), row Mean(SD) | Difference in means by usage tier | 15 | 60.8 | 11.7 | 15 | 69.2 | 7.2 |  | 8.4(1.1-15.6), p0.03 | 8.4 | mean_difference | percent |  | [1.1, 15.6] |  | p0.03 |  |  | p. 23 ✓ “Mean(SD) \| 60.8(11.7) \| 69.2(7.2) \| 8.4(1.1-15.6), p0.03” | p. 5 ✓ “In Kenya, the estimated difference was 8.4% (95% CI: 1.1 to 15.6, p=0.03).” |

*Why est_37 is the main estimate:* Usage intensity analysis reported in Table 3.

### E38 — In T1, T_NL_High versus T_NL_Low on Average Physician Vignette Score, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 3, panel Netherlands, col Mean Differences (CI 95%), row Mean(SD) | Difference in means by usage tier | 25 | 57.6 | 10.3 | 25 | 65.1 | 10.3 |  | 7.5(1.6-13.3), p0.01 | 7.5 | mean_difference | percent |  | [1.6, 13.3] |  | p0.01 |  |  | p. 23 ✓ “Mean(SD) \| 57.6(10.3) \| 65.1(10.3) \| 7.5(1.6-13.3), p0.01” | p. 5 ✓ “In the Netherlands, the difference was 7.5% (95% CI: 1.6 to 13.3, p=0.01).” |

*Why est_38 is the main estimate:* Usage intensity analysis reported in Table 3.

### E39 — In T1, T_KE versus C_KE on Average Physician Vignette Score, for Kenya vs Indonesia.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) | Difference-in-differences across countries |  |  |  |  |  |  |  | 7.3(0.1-14.5),p=0.05 | 7.3 | difference_in_differences | percent |  | [0.1, 14.5] |  | p=0.05 |  |  | p. 22 ✓ “Mean (95% CI) \| 7.8(3.1-12.5),p=0.001 \| 15.1(9.6-20.6),p<0.001 \| 7.3(0.1-14.5),p=0.05” | p. 4 ✓ “and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3% (95% CI: 0.1 to 14.5, p=0.05).” |

*Why est_39 is the main estimate:* Cross-national difference in differences reported in Table 2.

### E40 — In T1, T_NL versus C_NL on Average Physician Vignette Score, for Netherlands vs Indonesia.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) | Difference-in-differences across countries |  |  |  |  |  |  |  | -3.5(-9.6-2.5),p=0.25 | -3.5 | difference_in_differences | percent |  | [-9.6, 2.5] |  | p=0.25 |  |  | p. 22 ✓ “Mean (95% CI) \| 15(11.6-18.4),p<0.001 \| 11.5(6.4-16.5),p<0.001 \| -3.5(-9.6-2.5),p=0.25” | p. 4 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% (95% CI: -9.6 to 2.5, p=0.25)” |

*Why est_40 is the main estimate:* Cross-national difference in differences reported in Table 2.

### E41 — In T1, T_NL versus C_NL on Average Physician Vignette Score, for Netherlands vs Kenya.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) | Difference-in-differences across countries |  |  |  |  |  |  |  | -10.8(-17- -4.6),p <0.001 | -10.8 | difference_in_differences | percent |  | [-17.0, -4.6] |  | p <0.001 |  |  | p. 22 ✓ “Mean (95% CI) \| 7.2(3.2-11.1),p<0.001 \| -3.6(-8.5-1.3),p=0.14 \| -10.8(-17- -4.6),p <0.001” | p. 4 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples,-10.8% (95% CI: -17 to -4.6, p<0.001).” |

*Why est_41 is the main estimate:* Cross-national difference in differences reported in Table 2.

### Estimands without a number

- E33: Figure 2 presents cumulative distribution functions indicating comparisons between humans with AI and the AI alone, but prints no exact numbers for the effect or exact means.
- E34: Figure 2 presents cumulative distribution functions indicating comparisons between humans with AI and the AI alone, but prints no exact numbers for the effect or exact means.
- E35: Figure 2 presents cumulative distribution functions indicating comparisons between humans with AI and the AI alone, but prints no exact numbers for the effect or exact means.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Panel A, Median(IQR) rows: Median vignette score and interquartile range for each arm
- Table 3, Median(IQR) rows: Median vignette score and interquartile range for high and low usage arms

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2024 (p. 3 ✓) |
| period_start_month | 8 |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | 1 |
| sample_size | 249 (p. 3 ✓) |
| preregistered | "yes" (p. 8 ✓) |
| incentivized | "no" (p. 8 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Clinical Vignettes Assessment" |
| task_label | "advising_recommending" (p. 2 ✓) |
| soc_major_group | "29" (p. 9 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Clinical vignette assessment tasks simulating primary care cases." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Indonesia - Without Access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "resident physicians in Indonesia" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Indonesia"] (p. 3 ✓) |
| n_arm | 40 (p. 21 ✓) |
| arm_description | "Control condition with no LLM access or additional resources" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Indonesia - With Access" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "resident physicians in Indonesia" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Indonesia"] (p. 3 ✓) |
| n_arm | 41 (p. 21 ✓) |
| arm_description | "Access to GPT-4o via an interface" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Kenya - Without Access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "resident physicians and medical officers in Kenya" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Kenya"] (p. 3 ✓) |
| n_arm | 30 (p. 21 ✓) |
| arm_description | "Control condition with no LLM access or additional resources" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Kenya - With Access" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "resident physicians and medical officers in Kenya" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Kenya"] (p. 3 ✓) |
| n_arm | 30 (p. 21 ✓) |
| arm_description | "Access to GPT-4o via an interface" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Netherlands - Without Access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "family medicine specialists in the Netherlands" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Netherlands"] (p. 3 ✓) |
| n_arm | 58 (p. 21 ✓) |
| arm_description | "Control condition with no LLM access or additional resources" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Netherlands - With Access" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "family medicine specialists in the Netherlands" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Netherlands"] (p. 3 ✓) |
| n_arm | 50 (p. 21 ✓) |
| arm_description | "Access to GPT-4o via an interface" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "GPT-4o alone - Indonesia" |
| is_baseline | true |
| control_type | "ai_alone" (p. 4 ✓) |
| sample_population | "LLM output" (p. 4 ✓) |
| sample_population_type | "other" [proposed: LLM output] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "GPT-4o zero-shot response without a human" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "GPT-4o alone - Kenya" |
| is_baseline | true |
| control_type | "ai_alone" (p. 4 ✓) |
| sample_population | "LLM output" (p. 4 ✓) |
| sample_population_type | "other" [proposed: LLM output] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "GPT-4o zero-shot response without a human" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "GPT-4o alone - Netherlands" |
| is_baseline | true |
| control_type | "ai_alone" (p. 4 ✓) |
| sample_population | "LLM output" (p. 4 ✓) |
| sample_population_type | "other" [proposed: LLM output] (p. 4 ✓) |
| sample_expertise | "not_applicable" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "GPT-4o zero-shot response without a human" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 4 ✓) |
| ai_role | "ai_only" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Indonesia - Low Usage" |
| is_baseline | true |
| control_type | "other" (p. 4 ✗) |
| sample_population | "Low Usage sub group" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 5 ✓) |
| n_arm | 22 (p. 23 ✓) |
| arm_description | "GPT-4o access with below-median usage" (p. 4 ✗) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Indonesia - High Usage" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "High Usage sub group" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Indonesia"] (p. 5 ✓) |
| n_arm | 19 (p. 23 ✓) |
| arm_description | "GPT-4o access with above-median usage" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Kenya - Low Usage" |
| is_baseline | true |
| control_type | "other" (p. 4 ✗) |
| sample_population | "Low Usage sub group" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 5 ✓) |
| n_arm | 15 (p. 23 ✓) |
| arm_description | "GPT-4o access with below-median usage" (p. 4 ✗) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Kenya - High Usage" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "High Usage sub group" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Kenya"] (p. 5 ✓) |
| n_arm | 15 (p. 23 ✓) |
| arm_description | "GPT-4o access with above-median usage" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Netherlands - Low Usage" |
| is_baseline | true |
| control_type | "other" (p. 4 ✗) |
| sample_population | "Low Usage sub group" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 5 ✓) |
| n_arm | 25 (p. 23 ✓) |
| arm_description | "GPT-4o access with below-median usage" (p. 4 ✗) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Netherlands - High Usage" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "High Usage sub group" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "mixed" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["Netherlands"] (p. 5 ✓) |
| n_arm | 25 (p. 23 ✓) |
| arm_description | "GPT-4o access with above-median usage" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 8 ✗) |
| is_agentic | false (p. 8 ✗) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

1 task(s), 15 arm(s), 68 result row(s) (30 reference-arm rows, 68 marked main). Quotes found: 275/299.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average Physician Vignette Score | full sample |  | reference | ✓ | 40 | 39.2 | 9.5 |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T1 | C | Average Physician Vignette Score | full sample |  | main | ✓ | 41 | 49.9 | 12.9 | 10.7(5.7-15.7), p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | C2 |  | Average Physician Vignette Score | full sample |  | reference | ✓ | 30 | 47.0 | 10.0 |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T2 | C2 | Average Physician Vignette Score | full sample |  | main | ✓ | 30 | 65.0 | 10.4 | 18(12.7-23.2), p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | C3 |  | Average Physician Vignette Score | full sample |  | reference | ✓ | 58 | 54.2 | 6.5 |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T3 | C3 | Average Physician Vignette Score | full sample |  | main | ✓ | 50 | 61.4 | 10.9 | 7.2(3.7-10.7), p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | C2 |  | Average Physician Vignette Score | non-internal medicine resident |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Average Physician Vignette Score | non-internal medicine resident |  | main | ✓ |  |  |  | 20.5% (95% CI: 13.5 to 27.5, p<0.001) |  | p<0.001 | text |
| T1 | C2 |  | Average Physician Vignette Score | internal medicine resident |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Average Physician Vignette Score | internal medicine resident |  | main | ✓ |  |  |  | 10.6% (95% CI: 3.4 to 17.9, p=0.006) |  | p=0.006 | text |
| T1 | C |  | Min-Max Difference of Vignette Scores | full sample |  | reference | ✓ |  | 42.2 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) |
| T1 | T1 | C | Min-Max Difference of Vignette Scores | full sample |  | main | ✓ |  | 49.5 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) |
| T1 | C2 |  | Min-Max Difference of Vignette Scores | full sample |  | reference | ✓ |  | 37.4 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) |
| T1 | T2 | C2 | Min-Max Difference of Vignette Scores | full sample |  | main | ✓ |  | 39.9 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) |
| T1 | C3 |  | Min-Max Difference of Vignette Scores | full sample |  | reference | ✓ |  | 25.4 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) |
| T1 | T3 | C3 | Min-Max Difference of Vignette Scores | full sample |  | main | ✓ |  | 55.9 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Min-Max Difference (Min-Max) |
| T1 | C |  | Vignette Score Distribution | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov |
| T1 | T1 | C | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov |
| T1 | C2 |  | Vignette Score Distribution | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov |
| T1 | T2 | C2 | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov |
| T1 | C3 |  | Vignette Score Distribution | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov |
| T1 | T3 | C3 | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p<0.001 |  | p<0.001 | Table 2, panel Panel A-Within Country Effects, col Mean Differences (CI 95%), row Kolmogorov-Smirnov |
| T1 | C |  | Inter-quartile Range (IQR) of Vignette Scores | full sample |  | reference | ✓ |  | 10.1 |  |  |  |  | text |
| T1 | T1 | C | Inter-quartile Range (IQR) of Vignette Scores | full sample |  | main | ✓ |  | 17.7 |  |  |  |  | text |
| T1 | C2 |  | Inter-quartile Range (IQR) of Vignette Scores | full sample |  | reference | ✓ |  | 16.9 |  |  |  |  | text |
| T1 | T2 | C2 | Inter-quartile Range (IQR) of Vignette Scores | full sample |  | main | ✓ |  | 9.7 |  |  |  |  | text |
| T1 | C3 |  | Inter-quartile Range (IQR) of Vignette Scores | full sample |  | reference | ✓ |  | 9.0 |  |  |  |  | text |
| T1 | T3 | C3 | Inter-quartile Range (IQR) of Vignette Scores | full sample |  | main | ✓ |  | 10.8 |  |  |  |  | text |
| T1 | C |  | Standard Deviation (SD) of Vignette Scores | full sample |  | reference | ✓ |  | 9.5 |  |  |  |  | text |
| T1 | T1 | C | Standard Deviation (SD) of Vignette Scores | full sample |  | main | ✓ |  | 12.9 |  |  |  |  | text |
| T1 | C2 |  | Standard Deviation (SD) of Vignette Scores | full sample |  | reference | ✓ |  | 10.0 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Mean(SD) |
| T1 | T2 | C2 | Standard Deviation (SD) of Vignette Scores | full sample |  | main | ✓ |  | 10.4 |  |  |  |  | Table 2, panel Panel A-Within Country Effects, row Mean(SD) |
| T1 | C3 |  | Standard Deviation (SD) of Vignette Scores | full sample |  | reference | ✓ |  | 6.5 |  |  |  |  | text |
| T1 | T3 | C3 | Standard Deviation (SD) of Vignette Scores | full sample |  | main | ✓ |  | 10.9 |  |  |  |  | text |
| T1 | C2 | C | Average Physician Vignette Score | full sample |  | main | ✓ |  |  |  | 7.8(3.1-12.5),p=0.001 |  | p=0.001 | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Mean (95% CI) |
| T1 | C3 | C | Average Physician Vignette Score | full sample |  | main | ✓ |  |  |  | 15(11.6-18.4),p<0.001 |  | p<0.001 | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Mean (95% CI) |
| T1 | C3 | C2 | Average Physician Vignette Score | full sample |  | main | ✓ |  |  |  | 7.2(3.2-11.1),p<0.001 |  | p<0.001 | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Mean (95% CI) |
| T1 | C2 | C | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p=0.010 |  | p=0.010 | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Kolmogorov-Smirnov |
| T1 | C3 | C | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p<0.001 |  | p<0.001 | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Kolmogorov-Smirnov |
| T1 | C3 | C2 | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p=0.002 |  | p=0.002 | Table 2, panel Panel B - Cross-National Effects, col Without Access, row Kolmogorov-Smirnov |
| T1 | T1 |  | Average Physician Vignette Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) |
| T1 | T2 | T1 | Average Physician Vignette Score | full sample |  | main | ✓ |  |  |  | 15.1(9.6-20.6),p<0.001 |  | p<0.001 | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) |
| T1 | T3 | T1 | Average Physician Vignette Score | full sample |  | main | ✓ |  |  |  | 11.5(6.4-16.5),p<0.001 |  | p<0.001 | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) |
| T1 | T2 |  | Average Physician Vignette Score | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) |
| T1 | T3 | T2 | Average Physician Vignette Score | full sample |  | main | ✓ |  |  |  | -3.6(-8.5-1.3),p=0.14 |  | p=0.14 | Table 2, panel Panel B - Cross-National Effects, col With Access, row Mean (95% CI) |
| T1 | T1 |  | Vignette Score Distribution | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov |
| T1 | T2 | T1 | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p<0.001 |  | p<0.001 | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov |
| T1 | T3 | T1 | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p<0.001 |  | p<0.001 | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov |
| T1 | T2 |  | Vignette Score Distribution | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov |
| T1 | T3 | T2 | Vignette Score Distribution | full sample |  | main | ✓ |  |  |  | p=0.04 |  | p=0.04 | Table 2, panel Panel B - Cross-National Effects, col With Access, row Kolmogorov-Smirnov |
| T1 | C4 |  | Average Physician Vignette Score | highest-scoring physicians |  | reference | ✓ |  | 66.7 |  |  |  |  | text |
| T1 | C | C4 | Average Physician Vignette Score | highest-scoring physicians |  | main | ✓ |  | 59.8 |  |  |  |  | text |
| T1 | C5 |  | Average Physician Vignette Score | highest-scoring physicians |  | reference | ✓ |  | 70.2 |  |  |  |  | text |
| T1 | C2 | C5 | Average Physician Vignette Score | highest-scoring physicians |  | main | ✓ |  | 64.5 |  |  |  |  | text |
| T1 | C6 |  | Average Physician Vignette Score | highest-scoring physicians |  | reference | ✓ |  | 74.2 |  |  |  |  | text |
| T1 | C3 | C6 | Average Physician Vignette Score | highest-scoring physicians |  | main | ✓ |  | 64.4 |  |  |  |  | text |
| T1 | C7 |  | Average Physician Vignette Score | full sample |  | reference | ✓ | 22 | 42.4 | 10.0 |  |  |  | Table 3, panel Indonesia, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T4 | C7 | Average Physician Vignette Score | full sample |  | main | ✓ | 19 | 58.5 | 10.4 | 16.1(9.6-22.5), p<0.001 |  | p<0.001 | Table 3, panel Indonesia, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | C8 |  | Average Physician Vignette Score | full sample |  | reference | ✓ | 15 | 60.8 | 11.7 |  |  |  | Table 3, panel Kenya, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T5 | C8 | Average Physician Vignette Score | full sample |  | main | ✓ | 15 | 69.2 | 7.2 | 8.4(1.1-15.6), p0.03 |  | p0.03 | Table 3, panel Kenya, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | C9 |  | Average Physician Vignette Score | full sample |  | reference | ✓ | 25 | 57.6 | 10.3 |  |  |  | Table 3, panel Netherlands, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | T6 | C9 | Average Physician Vignette Score | full sample |  | main | ✓ | 25 | 65.1 | 10.3 | 7.5(1.6-13.3), p0.01 |  | p0.01 | Table 3, panel Netherlands, col Mean Differences (CI 95%), row Mean(SD) |
| T1 | C2 |  | Average Physician Vignette Score | Kenya vs Indonesia |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | T2 | C2 | Average Physician Vignette Score | Kenya vs Indonesia |  | main | ✓ |  |  |  | 7.3(0.1-14.5),p=0.05 |  | p=0.05 | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | C3 |  | Average Physician Vignette Score | Netherlands vs Indonesia |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | T3 | C3 | Average Physician Vignette Score | Netherlands vs Indonesia |  | main | ✓ |  |  |  | -3.5(-9.6-2.5),p=0.25 |  | p=0.25 | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | C3 |  | Average Physician Vignette Score | Netherlands vs Kenya |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |
| T1 | T3 | C3 | Average Physician Vignette Score | Netherlands vs Kenya |  | main | ✓ |  |  |  | -10.8(-17- -4.6),p <0.001 |  | p <0.001 | Table 2, panel Panel B - Cross-National Effects, col Mean Differences (CI 95%), row Mean (95% CI) |

### Checks: 42 failing, 320 warnings

- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[5].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[5].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[9].control_type` quote_not_found: quote not found in the PDF text (p. 4): "we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM us"
- **fail** `tasks[0].arms[9].arm_description` quote_not_found: quote not found in the PDF text (p. 4): "we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM us"
- **fail** `tasks[0].arms[9].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[9].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[10].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[10].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[11].control_type` quote_not_found: quote not found in the PDF text (p. 4): "we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM us"
- **fail** `tasks[0].arms[11].arm_description` quote_not_found: quote not found in the PDF text (p. 4): "we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM us"
- **fail** `tasks[0].arms[11].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[11].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[12].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[12].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[13].control_type` quote_not_found: quote not found in the PDF text (p. 4): "we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM us"
- **fail** `tasks[0].arms[13].arm_description` quote_not_found: quote not found in the PDF text (p. 4): "we classified physicians in the intervention group into High Usage and Low Usage groups, using the median rate of LLM us"
- **fail** `tasks[0].arms[13].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[13].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[14].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `tasks[0].arms[14].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "The intervention group were instructed that they could optionally use the LLM, and were provided with prompting instruct"
- **fail** `estimates[est_2]` source_cell_mismatch: effect 18.0 is not printed in the cited cell “10.7(5.7-15.7), p<0.001” (Table 2, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[est_3]` source_cell_mismatch: effect 7.2 is not printed in the cited cell “10.7(5.7-15.7), p<0.001” (Table 2, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[est_19]` source_cell_mismatch: effect 15.0 is not printed in the cited cell “7.8(3.1-12.5),p=0.001” (Table 2, row “Mean (95% CI)”, column “Without Access”)
- **fail** `estimates[est_20]` source_cell_mismatch: effect 7.2 is not printed in the cited cell “7.8(3.1-12.5),p=0.001” (Table 2, row “Mean (95% CI)”, column “Without Access”)
- **fail** `estimates[est_25]` source_cell_mismatch: effect 11.5 is not printed in the cited cell “15.1(9.6-20.6),p<0.001” (Table 2, row “Mean (95% CI)”, column “With Access”)
- **fail** `estimates[est_26]` source_cell_mismatch: effect -3.6 is not printed in the cited cell “15.1(9.6-20.6),p<0.001” (Table 2, row “Mean (95% CI)”, column “With Access”)
- **fail** `estimates[est_37]` source_cell_mismatch: effect 8.4 is not printed in the cited cell “16.1(9.6-22.5), p<0.001” (Table 3, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[est_38]` source_cell_mismatch: effect 7.5 is not printed in the cited cell “16.1(9.6-22.5), p<0.001” (Table 3, row “Mean(SD)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[est_40]` source_cell_mismatch: effect -3.5 is not printed in the cited cell “7.3(0.1-14.5),p=0.05” (Table 2, row “Mean (95% CI)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[est_41]` source_cell_mismatch: effect -10.8 is not printed in the cited cell “7.3(0.1-14.5),p=0.05” (Table 2, row “Mean (95% CI)”, column “Mean Differences (CI 95%)”)
- **fail** `estimates[est_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 2, column 3): est_1, est_2, est_3
- **fail** `estimates[est_9]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 5, column 3): est_9, est_10, est_11
- **fail** `estimates[est_18]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 1, column 1): est_18, est_19, est_20
- **fail** `estimates[est_21]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 2, column 1): est_21, est_22, est_23
- **fail** `estimates[est_24]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 1, column 2): est_24, est_25, est_26
- **fail** `estimates[est_27]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 2, column 2): est_27, est_28, est_29
- **fail** `estimates[est_36]` duplicate_source_cell: 3 estimates cite the same cell (Table 3, row 2, column 3): est_36, est_37, est_38
- **fail** `estimates[est_39]` duplicate_source_cell: 3 estimates cite the same cell (Table 2, row 1, column 3): est_39, est_40, est_41
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 40 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 41 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 30 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 58 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 50 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 19 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].arms` several_baselines: 9 reference arms and rows compared with a non-reference arm: ['T1', 'T2']
- **warn** `tasks[0].arms[9].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].arms[11].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[0].arms[13].control_type` other_without_term: control_type is other without a proposed term
- **warn** `estimates[est_2]` number_not_in_source_row: ci_low = 12.7 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: ci_high = 23.2 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: mean_ref = 47.0 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: mean_treat = 65.0 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: sd_treat = 10.4 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: ci_low = 3.7 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_ref = 54.2 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_treat = 61.4 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: sd_ref = 6.5 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: sd_treat = 10.9 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_7]` number_not_in_source_row: mean_ref = 37.4 is not in the cited row “Min-Max Difference (Min-Max)” nor its SE row
- **warn** `estimates[est_7]` number_not_in_source_row: mean_treat = 39.9 is not in the cited row “Min-Max Difference (Min-Max)” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_ref = 25.4 is not in the cited row “Min-Max Difference (Min-Max)” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_treat = 55.9 is not in the cited row “Min-Max Difference (Min-Max)” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: mean_treat = 10.4 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_19]` number_not_in_source_row: ci_low = 11.6 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_19]` number_not_in_source_row: ci_high = 18.4 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_20]` number_not_in_source_row: ci_low = 3.2 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_20]` number_not_in_source_row: ci_high = 11.1 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_25]` number_not_in_source_row: ci_low = 6.4 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_25]` number_not_in_source_row: ci_high = 16.5 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_26]` number_not_in_source_row: ci_low = -8.5 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_26]` number_not_in_source_row: ci_high = 1.3 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_37]` number_not_in_source_row: ci_low = 1.1 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_37]` number_not_in_source_row: ci_high = 15.6 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_37]` number_not_in_source_row: mean_ref = 60.8 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_37]` number_not_in_source_row: mean_treat = 69.2 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_37]` number_not_in_source_row: sd_ref = 11.7 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_37]` number_not_in_source_row: sd_treat = 7.2 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_38]` number_not_in_source_row: ci_low = 1.6 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_38]` number_not_in_source_row: ci_high = 13.3 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_38]` number_not_in_source_row: mean_ref = 57.6 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_38]` number_not_in_source_row: mean_treat = 65.1 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_38]` number_not_in_source_row: sd_ref = 10.3 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_38]` number_not_in_source_row: sd_treat = 10.3 is not in the cited row “Mean(SD)” nor its SE row
- **warn** `estimates[est_40]` number_not_in_source_row: ci_high = 2.5 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_41]` number_not_in_source_row: ci_low = -17.0 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `estimates[est_41]` number_not_in_source_row: ci_high = -4.6 is not in the cited row “Mean (95% CI)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[11]` exhibit_row_unreferenced: row “Kolmogorov-Smirnov” of Table 2 Panel A-Within Country Effects carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Without Access” of Table 2 Panel A-Within Country Effects is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “With Access” of Table 2 Panel A-Within Country Effects is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].rows[5]` exhibit_row_unreferenced: row “Kolmogorov-Smirnov” of Table 2 Panel B - Cross-National Effects carries coefficients but no estimate cites it
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 15 of 15; outcomes 5 of 5
- estimands: 41 in both runs, 0 only here, 0 only in r2
- estimates: 38 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 2/4, arms 108/120
- design cells over 0 runs and the primary: 122 agree, 16 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also inequality (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: 'advising_recommending' by 2 of 3 readings; also problem_solving_reasoning (1)
- `tasks[0].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[0].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[2].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[3].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[4].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[5].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[9].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[10].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[11].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[12].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[13].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[14].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
