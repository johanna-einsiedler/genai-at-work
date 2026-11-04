# Split extraction, a trial — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Four passes run 2026-11-04 01:07 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 45,722 input and 15,981 output tokens, about $0.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft | Software dev at Microsoft. | 1,746 devs. | p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022” |
| T2 | Accenture | Client software dev at Accenture. | 320 devs. | p. 6 ✓ “The Accenture experiment started in the last week of July 2023” |
| T3 | Anonymous Co | Dev work at a manufacturing firm. | 3,054 devs. | p. 6 ✓ “The Anonymous Company experiment started in October 2023” |
| T4 | Accenture First | Abandoned first experiment. | 204 devs. | p. 32 ✓ “subset to the 204 developers who were not let go for our analysis” |
| T5 | Pooled | Combined estimates across companies. | All devs. | p. 12 ✓ “we combine estimates across experiments in the final column” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | MS Control | No access initially. | MS devs |  |  | p. 5 ✓ “the control group did not have access for eight” |
| T1 | T1 |  |  | MS Treatment | Copilot access. | MS devs |  |  | p. 5 ✓ “randomly selected to receive access to GitHub Copilot” |
| T2 | T2 | yes | no_ai_concurrent | Acc Control | No access initially. | Acc devs |  |  | p. 5 ✓ “the control group did not have access for eight (Microsoft) or five (Accenture) months.” |
| T3 | T2 |  |  | Acc Treatment | Copilot access. | Acc devs |  |  | p. 6 ✓ “assigned to the treatment group.” |
| T4 | T3 | yes | no_ai_concurrent | Ano Control | Later access. | Ano devs |  |  | p. 6 ✓ “invitation dates were randomized” |
| T5 | T3 |  |  | Ano Treatment | Early access. | Ano devs |  |  | p. 6 ✓ “some teams gaining access six weeks before others.” |
| T6 | T4 | yes | no_ai_concurrent | Acc1 Control | No access. | Acc1 devs |  |  | p. 32 ✓ “we lack adoption data for the control group until October 23” |
| T7 | T4 |  |  | Acc1 Treatment | Access. | Acc1 devs |  |  | p. 32 ✓ “treatment and control are still balanced.” |
| T8 | T5 | yes | no_ai_concurrent | Pooled Control | Control access. | All devs |  |  | p. 12 ✓ “taking the precision-weighted average across the three separate estimates” |
| T9 | T5 |  |  | Pooled Treatment | Treatment access. | All devs |  |  | p. 12 ✓ “taking the precision-weighted average across the three separate estimates” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_pr | Pull Requests | count | up | performance | output_count | productivity_time | worker | GitHub logs | p. 6 ✓ “the number of completed pull requests.” |
| o_co | Commits | count | up | performance | output_count | productivity_time | worker | GitHub logs | p. 6 ✓ “tracking smaller changes through commits.” |
| o_bu | Builds | count | up | performance | output_count | productivity_time | worker | GitHub logs | p. 6 ✓ “periodically the developer will build the code they are working on” |
| o_bsr | Build Success Rate | rate | up | performance | pass_rate | productivity_quality | output | GitHub logs | p. 6 ✓ “we can observe whether it compiled successfully.” |
| o_ar | Approval Rate | rate | up | performance | pass_rate | productivity_quality | output | GitHub logs | p. 13 ✓ “the fraction of reviewers who approved a given PR” |
| o_aa | Any Approver | indicator | up | performance | pass_rate | productivity_quality | output | GitHub logs | p. 13 ✓ “a binary indicator of whether the PR received at least one approval.” |
| o_cr | Comments Received | count | down | performance | error_count | productivity_quality | output | GitHub logs | p. 13 ✓ “total number of comments a PR receives” |
| o_cf | Conflicts | count | down | performance | error_count | productivity_quality | output | GitHub logs | p. 13 ✓ “the number of merge conflicts, either per PR or per file” |
| o_cpf | Conflicts Per File | count | down | performance | error_count | productivity_quality | output | GitHub logs | p. 14 ✓ “divides by the number of files touched to correct for a potential change” |
| o_hrs | Hours To PR Completion | hours | down | performance | duration | productivity_time | output | GitHub logs | p. 13 ✓ “time elapsed between a PRs initial submission and its eventual incorporation” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o_pr | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | MS T vs C on PR. | p. 12 ✓ “difference-in-difference estimates” |
| e2 | T1 | T1 vs C | o_co | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | MS T vs C on Commits. | p. 12 ✓ “difference-in-difference estimates” |
| e3 | T1 | T1 vs C | o_bu | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | MS T vs C on Builds. | p. 12 ✓ “difference-in-difference estimates” |
| e4 | T1 | T1 vs C | o_bsr | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | MS T vs C on BSR. | p. 12 ✓ “difference-in-difference estimates” |
| e5 | T1 | T1 vs C | o_pr | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | MS T vs C on PR. | p. 12 ✓ “weighted IV estimates” |
| e6 | T1 | T1 vs C | o_co | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | MS T vs C on Commits. | p. 12 ✓ “weighted IV estimates” |
| e7 | T1 | T1 vs C | o_bu | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | MS T vs C on Builds. | p. 12 ✓ “weighted IV estimates” |
| e8 | T1 | T1 vs C | o_bsr | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | MS T vs C on BSR. | p. 12 ✓ “weighted IV estimates” |
| e9 | T2 | T3 vs T2 | o_pr | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Acc T vs C on PR. | p. 12 ✓ “difference-in-difference estimates” |
| e10 | T2 | T3 vs T2 | o_co | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Acc T vs C on Commits. | p. 12 ✓ “difference-in-difference estimates” |
| e11 | T2 | T3 vs T2 | o_bu | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Acc T vs C on Builds. | p. 12 ✓ “difference-in-difference estimates” |
| e12 | T2 | T3 vs T2 | o_bsr | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Acc T vs C on BSR. | p. 12 ✓ “difference-in-difference estimates” |
| e13 | T2 | T3 vs T2 | o_pr | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Acc T vs C on PR. | p. 12 ✓ “weighted IV estimates” |
| e14 | T2 | T3 vs T2 | o_co | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Acc T vs C on Commits. | p. 12 ✓ “weighted IV estimates” |
| e15 | T2 | T3 vs T2 | o_bu | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Acc T vs C on Builds. | p. 12 ✓ “weighted IV estimates” |
| e16 | T2 | T3 vs T2 | o_bsr | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Acc T vs C on BSR. | p. 12 ✓ “weighted IV estimates” |
| e17 | T3 | T5 vs T4 | o_pr | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Ano T vs C on PR. | p. 12 ✓ “difference-in-difference estimates” |
| e18 | T3 | T5 vs T4 | o_pr | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Ano T vs C on PR. | p. 12 ✓ “weighted IV estimates” |
| e19 | T5 | T9 vs T8 | o_pr | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Pol T vs C on PR. | p. 12 ✓ “difference-in-difference estimates” |
| e20 | T5 | T9 vs T8 | o_co | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Pol T vs C on Commits. | p. 12 ✓ “difference-in-difference estimates” |
| e21 | T5 | T9 vs T8 | o_bu | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Pol T vs C on Builds. | p. 12 ✓ “difference-in-difference estimates” |
| e22 | T5 | T9 vs T8 | o_bsr | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | Pol T vs C on BSR. | p. 12 ✓ “difference-in-difference estimates” |
| e23 | T5 | T9 vs T8 | o_pr | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Pol T vs C on PR. | p. 12 ✓ “weighted IV estimates” |
| e24 | T5 | T9 vs T8 | o_co | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Pol T vs C on Commits. | p. 12 ✓ “weighted IV estimates” |
| e25 | T5 | T9 vs T8 | o_bu | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Pol T vs C on Builds. | p. 12 ✓ “weighted IV estimates” |
| e26 | T5 | T9 vs T8 | o_bsr | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | Pol T vs C on BSR. | p. 12 ✓ “weighted IV estimates” |
| e27 | T1 | T1 vs C | o_ar | Full sample |  | ai_vs_no_ai | itt | Table 4 | MS T vs C on AR ITT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e28 | T1 | T1 vs C | o_ar | Full sample |  | ai_vs_no_ai | tot | Table 4 | MS T vs C on AR TOT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e29 | T1 | T1 vs C | o_aa | Full sample |  | ai_vs_no_ai | itt | Table 4 | MS T vs C on Any Approver ITT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e30 | T1 | T1 vs C | o_aa | Full sample |  | ai_vs_no_ai | tot | Table 4 | MS T vs C on Any Approver TOT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e31 | T1 | T1 vs C | o_cr | Full sample |  | ai_vs_no_ai | itt | Table 4 | MS T vs C on Comments ITT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e32 | T1 | T1 vs C | o_cr | Full sample |  | ai_vs_no_ai | tot | Table 4 | MS T vs C on Comments TOT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e33 | T1 | T1 vs C | o_cf | Full sample |  | ai_vs_no_ai | itt | Table 4 | MS T vs C on Conflicts ITT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e34 | T1 | T1 vs C | o_cf | Full sample |  | ai_vs_no_ai | tot | Table 4 | MS T vs C on Conflicts TOT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e35 | T1 | T1 vs C | o_cpf | Full sample |  | ai_vs_no_ai | itt | Table 4 | MS T vs C on CPF ITT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e36 | T1 | T1 vs C | o_cpf | Full sample |  | ai_vs_no_ai | tot | Table 4 | MS T vs C on CPF TOT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e37 | T1 | T1 vs C | o_hrs | Full sample |  | ai_vs_no_ai | itt | Table 4 | MS T vs C on Hrs ITT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e38 | T1 | T1 vs C | o_hrs | Full sample |  | ai_vs_no_ai | tot | Table 4 | MS T vs C on Hrs TOT. | p. 14 ✓ “effects of GitHub Copilot adoption on various measures of code quality” |
| e39 | T1 | T1 vs C | o_pr | Full sample | First 29 weeks | ai_vs_no_ai | itt | Table 5 | MS ITT PR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e40 | T1 | T1 vs C | o_co | Full sample | First 29 weeks | ai_vs_no_ai | itt | Table 5 | MS ITT Commits. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e41 | T1 | T1 vs C | o_bu | Full sample | First 29 weeks | ai_vs_no_ai | itt | Table 5 | MS ITT Builds. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e42 | T1 | T1 vs C | o_bsr | Full sample | First 29 weeks | ai_vs_no_ai | itt | Table 5 | MS ITT BSR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e43 | T1 | T1 vs C | o_pr | Full sample | First 29 weeks | ai_vs_no_ai | tot | Table 5 | MS IV PR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e44 | T1 | T1 vs C | o_co | Full sample | First 29 weeks | ai_vs_no_ai | tot | Table 5 | MS IV Commits. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e45 | T1 | T1 vs C | o_bu | Full sample | First 29 weeks | ai_vs_no_ai | tot | Table 5 | MS IV Builds. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e46 | T1 | T1 vs C | o_bsr | Full sample | First 29 weeks | ai_vs_no_ai | tot | Table 5 | MS IV BSR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e47 | T2 | T3 vs T2 | o_pr | Full sample | First 21 weeks | ai_vs_no_ai | itt | Table 5 | Acc ITT PR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e48 | T2 | T3 vs T2 | o_co | Full sample | First 21 weeks | ai_vs_no_ai | itt | Table 5 | Acc ITT Commits. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e49 | T2 | T3 vs T2 | o_bu | Full sample | First 21 weeks | ai_vs_no_ai | itt | Table 5 | Acc ITT Builds. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e50 | T2 | T3 vs T2 | o_bsr | Full sample | First 21 weeks | ai_vs_no_ai | itt | Table 5 | Acc ITT BSR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e51 | T2 | T3 vs T2 | o_pr | Full sample | First 21 weeks | ai_vs_no_ai | tot | Table 5 | Acc IV PR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e52 | T2 | T3 vs T2 | o_co | Full sample | First 21 weeks | ai_vs_no_ai | tot | Table 5 | Acc IV Commits. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e53 | T2 | T3 vs T2 | o_bu | Full sample | First 21 weeks | ai_vs_no_ai | tot | Table 5 | Acc IV Builds. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e54 | T2 | T3 vs T2 | o_bsr | Full sample | First 21 weeks | ai_vs_no_ai | tot | Table 5 | Acc IV BSR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e55 | T5 | T9 vs T8 | o_pr | Full sample | Initial Phase | ai_vs_no_ai | itt | Table 5 | Pol ITT PR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e56 | T5 | T9 vs T8 | o_pr | Full sample | Initial Phase | ai_vs_no_ai | tot | Table 5 | Pol IV PR. | p. 25 ✓ “ITT Estimates of Effect of Copilot.” |
| e57 | T1 | T1 vs C | o_pr | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | MS Short Term DiD. | p. 27 ✓ “Dynamic Treatment Effects” |
| e58 | T1 | T1 vs C | o_pr | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | MS Short Term WIV. | p. 27 ✓ “Dynamic Treatment Effects” |
| e59 | T1 | T1 vs C | o_pr | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | MS Long Term DiD. | p. 27 ✓ “Dynamic Treatment Effects” |
| e60 | T1 | T1 vs C | o_pr | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | MS Long Term WIV. | p. 27 ✓ “Dynamic Treatment Effects” |
| e61 | T4 | T7 vs T6 | o_pr | Full sample |  | ai_vs_no_ai | tot | Table 8 | Acc1 PR WIV. | p. 33 ✓ “Weighted IV Results for First Accenture Experiment” |
| e62 | T1 | T1 vs C | o_pr | Short tenure |  | ai_vs_no_ai | tot | Figure 6 | MS WIV PR Short Tenure. | p. 18 ✓ “provides weighted IV estimates of the effect of adopting Copilot” |
| e63 | T1 | T1 vs C | o_pr | Long tenure |  | ai_vs_no_ai | tot | Figure 6 | MS WIV PR Long Tenure. | p. 18 ✓ “provides weighted IV estimates of the effect of adopting Copilot” |
| e64 | T1 | T1 vs C | o_pr | Junior level |  | ai_vs_no_ai | tot | Figure 6 | MS WIV PR Junior. | p. 18 ✓ “provides weighted IV estimates of the effect of adopting Copilot” |
| e65 | T1 | T1 vs C | o_pr | Senior level |  | ai_vs_no_ai | tot | Figure 6 | MS WIV PR Senior. | p. 18 ✓ “provides weighted IV estimates of the effect of adopting Copilot” |
| e66 | T1 | T1 vs C | o_pr | Low pre-productivity |  | ai_vs_no_ai | tot | Figure 6 | MS WIV PR Low PreProd. | p. 18 ✓ “provides weighted IV estimates of the effect of adopting Copilot” |
| e67 | T1 | T1 vs C | o_pr | High pre-productivity |  | ai_vs_no_ai | tot | Figure 6 | MS WIV PR High PreProd. | p. 18 ✓ “provides weighted IV estimates of the effect of adopting Copilot” |
| e68 | T1 | T1 vs C | o_pr | Short tenure |  | ai_vs_no_ai | itt | Figure 7 | MS ITT PR Short Tenure. | p. 26 ✓ “provides ITT estimates of the effect of adopting Copilot” |
| e69 | T1 | T1 vs C | o_pr | Long tenure |  | ai_vs_no_ai | itt | Figure 7 | MS ITT PR Long Tenure. | p. 26 ✓ “provides ITT estimates of the effect of adopting Copilot” |
| e70 | T1 | T1 vs C | o_pr | Short tenure |  | ai_vs_no_ai | tot | Figure 10 | MS IV PR Short Tenure. | p. 36 ✓ “provides unweighted IV estimates of the effect of adopting Copilot” |

## b. The exhibits as printed

### Table 1 (p. 5) — Comparison of Key Experiment Design Features

Cells found on the page: 9/9 (table_cells).

|  | Microsoft | Accenture | Anonymous Co. |
|---|---|---|---|
| Experiment Period | Sept 2022–Apr 2023 | Jul 2023–Dec 2023 | Sept 2023–Oct 2023 |
| Sample Period | Jan 2022–Apr 2024 | Jul 2022–Mar 2024 | Jun 2023–Feb 2024 |
| Sample Size | 1,746 developers | 320 developers | 3,054 developers |
| Encouragement | Yes (Email) | Yes (Email, training, and nudges) | No |
| Assignment Level | Individual & team-level | Individual-level | Team-level |
| Design | Treatment-control randomization | Treatment-control randomization | Randomized staggered rollout |

*Notes:* This table contrasts the three ﬁeld experiments on timing, scale, encouragement methods, assignment structure, and overall experimental design. Sample periods are longer than experiment periods as we continue to observe outcomes after everyone gains access to Copilot.

### Table 2 (p. 7) — Balance Table

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Microsoft**

**Panel A: Microsoft**
|  | Control Mean | Control SD | Treatment Mean | Treatment SD | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.86 | 1.49 | 0.87 | 1.50 | 0.01 | 0.88 |
| Commits | 9.43 | 14.86 | 9.36 | 14.80 | -0.07 | 0.94 |
| Builds | 7.76 | 12.99 | 7.67 | 12.73 | -0.09 | 0.91 |
| Build Success Rate | 0.72 | 0.30 | 0.75 | 0.29 | 0.02 | 0.33 |
| Short Tenure | 0.48 | 0.50 | 0.52 | 0.50 | 0.04 | 0.23 |
| Junior Level | 0.55 | 0.50 | 0.61 | 0.49 | 0.06 | 0.03** |

**Panel Panel B: Accenture**

**Panel B: Accenture**
|  | Control Mean | Control SD | Treatment Mean | Treatment SD | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.13 | 0.47 | 0.14 | 0.47 | 0.00 | 0.85 |
| Commits | 2.56 | 6.00 | 3.64 | 7.25 | 1.08 | 0.01** |
| Builds | 0.96 | 2.54 | 1.10 | 2.68 | 0.14 | 0.38 |
| Build Success Rate | 0.51 | 0.37 | 0.54 | 0.38 | 0.03 | 0.40 |

**Panel Panel C: Anonymous**

**Panel C: Anonymous**
|  | Control Mean | Control SD | Treatment Mean | Treatment SD | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.73 | 1.23 | 0.73 | 1.19 | -0.00 | 0.99 |

*Notes:* This table presents a comparison of pre-experimental outcomes in control and treatment groups across experiments. For each measure, we present its mean and standard deviation in the control group and in the treatment group. We also show the mean difference across these groups and the p-value associated with an underlying test of a difference in means. We do not present other outcome measures in Panel C because we do not have access to these data. The p-values for the differences are calculated using standard errors clustered at the level of treatment assignment, which varies across experiments (Microsoft: mixed team-level and individual assignment; Accenture: individual assignment; Anonymous Company: team-level assignment.) *10%, **5%, ***1%

### Table 3 (p. 12) — Experiment-by-Experiment Results

Cells found on the page: 52/52 (table_cells).

| Outcome | Microsoft DiD | Microsoft W-IV | Accenture DiD | Accenture W-IV | Anon. Comp. DiD | Anon. Comp. W-IV | Pooled DiD | Pooled W-IV |
|---|---|---|---|---|---|---|---|---|
| Pull Requests | 7.63*** | 27.38** | 52.65*** | 17.94 | 1.70 | 54.03 | 6.24*** | 26.08** |
| Pull Requests (SE) | (2.49) | (12.88) | (9.46) | (18.72) | (2.47) | (42.63) | (1.72) | (10.3) |
| Commits | 7.03*** | 18.32 | 12.85 | -4.48 | - | - | 7.25*** | 13.55 |
| Commits (SE) | (2.32) | (11.25) | (11.62) | (21.88) | - | - | (2.28) | (10.0) |
| Builds | 7.11*** | 23.19 | 39.66*** | 92.40*** | - | - | 8.23*** | 38.38*** |
| Builds (SE) | (2.65) | (14.20) | (14.03) | (26.78) | - | - | (2.6) | (12.55) |
| Build Success Rate | -0.65 | -1.34 | -20.72*** | -17.40** | - | - | -1.13 | -5.53 |
| Build Success Rate (SE) | (0.79) | (4.23) | (5.06) | (7.12) | - | - | (0.78) | (3.64) |

*Notes:* This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures. Each entry corresponds to an estimate of b in Equation (1) expressed as a percentage of the control mean. DiD estimates instrument adoption Dit with itself. W-IV estimates instrument Dit with experimental assignment Zit and weight by differences in adoption status across treatment and control (see main text). Standard errors are clustered at the level of treatment assignment, which varies across experiments (Microsoft: mixed team-level and individual assignment; Accenture: individual assignment; Anonymous Company: team-level assignment.) “Pooled” is the precision-weighted average of the other three estimates. We combine the estimates in this way instead of running a pooled regression because of the different experiment designs – the staggered rollout at Anonymous Company cannot be easily combined with the treatment/control split at the other two. *10%, **5%, ***1%

### Table 4 (p. 14) — Impact on Quality Measures at Microsoft.

Cells found on the page: 48/48 (table_cells).

| Outcome | Mean | Dep ITT | IV | Weighted IV |
|---|---|---|---|---|
| Approval Rate | 0.60 | 3.78*** | 24.02** | 9.88*** |
| Approval Rate (SE) | (0.17) | (1.16) | (11.54) | (3.28) |
| Any Approver? | 0.37 | 4.01** | 17.83 | 6.87* |
| Any Approver? (SE) | (0.48) | (1.92) | (13.70) | (4.08) |
| # Comments Received | 0.92 | 11.98 | 120.34 | 22.65 |
| # Comments Received (SE) | (2.13) | (9.93) | (73.55) | (28.07) |
| # Conﬂicts | 0.02 | -3.05 | -126.81 | 7.52 |
| # Conﬂicts (SE) | (0.07) | (15.66) | (110.03) | (50.16) |
| # Conﬂicts Per File | 0.01 | 1.65 | -31.40 | -9.50 |
| # Conﬂicts Per File (SE) | (0.04) | (6.80) | (44.92) | (23.92) |
| Hours To PR Completion | 21.84 | 8.74 | 58.77 | -7.02 |
| Hours To PR Completion (SE) | (48.55) | (8.05) | (55.03) | (25.27) |

*Notes:* This table investigates the effects of GitHub Copilot adoption on various measures of code quality . All quality measures are ﬁrst computed PR-by-PR, and then averaged across all PRs in a developer-week; if there are no PRs in a given week, the outcome is set to missing. Approval Rate refers to the total number of approvers divided by the total number of reviewers for a pull request. Any Approver? is a dummy that is one if and only if there was at least one approver for a pull request. The # Comments Received refers to the total number of comments that a PR received. The # Conﬂicts refers to the number of merge conﬂicts, and # Conﬂicts Per File divides by the number of ﬁles touched to correct for a potential change in the scope of PRs. Hours to PR Completion measures how long it takes between a PR being posted and it being merged to the code base. All effects come from linear regressions, but are expressed as % of the pre-treatment mean. *10%, **5%, ***1%

### Table 5 (p. 25) — ITT Estimates of Effect of Copilot.

Cells found on the page: 48/48 (table_cells).

| Outcome | Microsoft ITT | Microsoft IV | Accenture ITT | Accenture IV | Pooled ITT | Pooled IV |
|---|---|---|---|---|---|---|
| Pull Requests | 3.91 | 22.19 | 9.41 | 18.65 | 4.66 | 20.16 |
| Pull Requests (SE) | (3.83) | (22.02) | (9.65) | (18.96) | (3.56) | (14.37) |
| Commits | 3.20 | 18.19 | 1.65 | 3.28 | 3.08 | 11.93 |
| Commits (SE) | (3.40) | (19.45) | (11.54) | (22.86) | (3.26) | (14.81) |
| Builds | 5.09 | 28.89 | 56.45*** | 111.90*** | 9.49** | 64.84*** |
| Builds (SE) | (4.22) | (24.27) | (13.79) | (27.77) | (4.04) | (18.27) |
| Build Success Rate | 0.33 | 1.81 | -9.73* | -17.24* | -0.22 | -5.14 |
| Build Success Rate (SE) | (1.38) | (7.65) | (5.73) | (10.09) | (1.34) | (6.1) |

*Notes:* We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments, cutting the sample just before the Control group adopts Copilot. With the exception of builds at Accenture, we ﬁnd no statistically signiﬁcant effect of being assigned to the treatment group on outcomes. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

### Table 6 (p. 27) — Dynamic Treatment Effects

Cells found on the page: 32/32 (table_cells).

| Outcome | DiD Short Term | DiD Long Term | WIV Short Term | WIV Long Term |
|---|---|---|---|---|
| Pull Requests | 2.16 | 10.55*** | 32.39* | 31.51 |
| Pull Requests (SE) | (2.45) | (3.35) | (18.39) | (22.17) |
| Commits | 4.24* | 7.13** | 29.33 | 14.83 |
| Commits (SE) | (2.37) | (3.24) | (18.41) | (19.41) |
| Builds | 4.43* | 7.46** | 36.21 | 19.55 |
| Builds (SE) | (2.57) | (3.62) | (22.21) | (23.58) |
| Build Success Rate | -1.17 | -1.52 | -5.47 | 1.39 |
| Build Success Rate (SE) | (0.81) | (0.97) | (7.73) | (6.57) |

*Notes:* We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months (“Short Term”) or has used GitHub Copilot for at least three months already (“Long Term”). While DiD estimates suggest the treatment effect may be growing over time, our experimental (weighted IV) estimates are underpowered to conﬁrm this using experimental variation. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

### Table 7 (p. 32) — Balance Table for First Accenture Experiment

Cells found on the page: 24/24 (table_cells).

|  | Control Mean | Control Std. Dev | Treatment Mean | Treatment Std. Dev | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.08 | 0.26 | 0.09 | 0.29 | 0.02 | 0.38 |
| Commits | 6.28 | 11.24 | 5.28 | 10.09 | -1.00 | 0.30 |
| Builds | 5.32 | 10.32 | 5.23 | 10.52 | -0.09 | 0.93 |
| Build Success Rate | 0.49 | 0.33 | 0.50 | 0.33 | 0.01 | 0.60 |

*Notes:* This table presents a comparison of pre-experimental outcomes in control and treatment groups in the ﬁrst Accenture experiment. For each measure, we present its mean and standard deviation in the control group and in the treatment group. We also show the mean difference across these groups and the p-value associated with an underlying test of differences in means. The p-values for the differences are calculated using standard errors clustered at the level of treatment assignment.

### Table 8 (p. 33) — Weighted IV Results for First Accenture Experiment

Cells found on the page: 10/10 (table_cells).

| Outcome | Accenture #1 |
|---|---|
| Pull Requests | -39.18 |
| Pull Requests (SE) | (36.78) |
| Commits | 43.04 |
| Commits (SE) | (38.80) |
| Builds | 12.33 |
| Builds (SE) | (53.60) |
| Build Success Rate | -0.99 |
| Build Success Rate (SE) | (16.51) |
| N Developers | 204 |
| N Clusters | 204 |

*Notes:* This table provides estimates of the effect of GitHub Copilot adoption on the number of Pull Requests, Commits, Builds, and Build Success Rates in the ﬁrst Accenture experiment. Standard errors are clustered at the developer level. The estimates presented in this table are potentially conservative because they require imputing that nobody in the Control group adopts Copilot until October 2023.)

### Table 9 (p. 35) — Alternative Speciﬁcations for Experimental Results

Cells found on the page: 60/60 (table_cells).

| Outcome | Microsoft DiD | Microsoft DiD-P | Microsoft IV | Microsoft W-IV | Accenture DiD | Accenture DiD-P | Accenture IV | Accenture W-IV | Anon. Comp. DiD | Anon. Comp. DiD-P | Anon. Comp. IV | Anon. Comp. WIV | Pooled DiD | Pooled DiD-P | Pooled IV | Pooled W-IV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pull Requests | 7.63*** | 6.81*** | 10.53 | 27.38** | 52.65*** | 22.54** | 15.97 | 17.94 | 1.70 | 2.77 | 54.03 | 54.03 | 6.24*** | 5.23*** | 18.73 | 26.08** |
| Pull Requests (SE) | (2.49) | (2.52) | (24.82) | (12.88) | (9.46) | (9.35) | (21.26) | (18.72) | (2.47) | (2.35) | (42.63) | (42.63) | (1.72) | (1.69) | (15.1) | (10.3) |
| Commits | 7.03*** | 6.42*** | 5.54 | 18.32 | 12.85 | -8.67 | -3.60 | -4.48 | - | - | - | - | 7.25*** | 5.82** | 0.97 | 13.55 |
| Commits (SE) | (2.32) | (2.46) | (22.20) | (11.25) | (11.62) | (12.08) | (22.19) | (21.88) | - | - | - | - | (2.28) | (2.41) | (15.69) | (10.0) |
| Builds | 7.11*** | 7.25*** | 5.87 | 23.19 | 39.66*** | 13.70 | 96.05*** | 92.40*** | - | - | - | - | 8.23*** | 7.56*** | 49.66** | 38.38*** |
| Builds (SE) | (2.65) | (2.74) | (27.25) | (14.20) | (14.03) | (12.10) | (28.05) | (26.78) | - | - | - | - | (2.6) | (2.67) | (19.55) | (12.55) |
| Build Success Rate | -0.65 | -0.66 | 3.92 | -1.34 | -20.72*** | -19.59*** | -18.10* | -17.40** | - | - | - | - | -1.13 | -1.05 | -5.39 | -5.53 |
| Build Success Rate (SE) | (0.79) | (0.78) | (8.17) | (4.23) | (5.06) | (5.36) | (9.55) | (7.12) | - | - | - | - | (0.78) | (0.77) | (6.21) | (3.64) |

*Notes:* This table builds on Table 3 by reporting the results of additional speciﬁcations. Each entry can be interpreted as an estimate of the percentage effect of adoption of GitHub Copilot. DiD is like in Table 3, DiD-P is like DiD but runs a Poisson model and then reports 100⇤(exp(b) 1)), IV is like W-IV in Table 3 but without weighting the regression by adoption differences, W-IV is like in Table 3.

### Figure 1 (p. 7) — Distribution of Pull Requests (Conditional on Above Zero)

This ﬁgure provides, for each experiment, a bar chart depicting the distribution of our primary outcome variable, the number of completed pull requests. The unit of observation is a developer-week. We plot this number after winsorizing at the 95-th percentile; its unwinsorized maximum is 892 for Microsoft, 70 for Accenture, and 876 for Anonymous. Furthermore, we condition on observations with non-zero collected pull requests.

| label | value |
|---|---|
| (a) Microsoft | 37.09% > 0 |
| (b) Accenture | 12.90% > 0 |
| (c) Anonymous | 34.01% > 0 |

Numbers found on the page: 3/3.

### Figure 2 (p. 9) — Cumulative Adoption Rates

The ﬁrst two graphs show the cumulative rate of adoption over time for software developers in both the treatment and control groups across various experiments. In the Anonymous Company experiment (Panel c), unlike the other experiments, all developers were granted access to Copilot in a staggered fashion, with the order of access randomized among participants. Hence, we show the cumulative fraction of users invited to participate and who adopted Copilot.

### Figure 3 (p. 16) — Heterogeneity of Adoption of Copilot

This ﬁgure explores heterogeneous adoption patterns of Copilot across developer tenure, level, and pre-period productivity . Panel (a) provides the adoption of Copilot over time, broken out by whether a developer’s tenure with Microsoft at the beginning of the experiment was below or above the median; panel (b) does the same for each level. Panel (c) splits out developers with an above- vs. below-median number of pull requests before the start of the experiment.

### Figure 4 (p. 17) — Heterogeneity of Usage of Copilot

This ﬁgure explores heterogeneous usage patterns of Copilot across developer tenure, level, and pre-period productivity . We show event studies that detail the extensive margin, i.e., how likely a developer is to have used Copilot at all a given number of months after adopting Copilot; short-tenure developers are more likely to stick with Copilot.

### Figure 5 (p. 17) — Heterogeneity of Fraction of Suggestions Accepted

This ﬁgure shows the fraction of Copilot suggestions that developers accept; short-tenure developers are slightly and less productive developers are much more likely to accept suggestions.

### Figure 6 (p. 18) — Heterogeneity of Copilot Effect (Weighted IV)

This ﬁgure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) which level a developer was employed at and (c) the productivity of the developer before the start of the experiment. The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% conﬁdence intervals based on standard errors clustered at the level of treatment assignment. For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically signiﬁcant.

### Figure 7 (p. 26) — Heterogeneity of Copilot Effect (ITT)

This ﬁgure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) the level at which a developer was employed and (c) the productivity of the developer before the start of the experiment. The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period as measured by their total number of completed pull requests. The bars provide 95% conﬁdence intervals based on standard errors clustered at the level of treatment assignment. For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers. Note that the ITT effects combine heterogeneity in the amount of uptake with potentially heterogeneous treatment effects on adopters.

### Figure 8 (p. 33) — Cumulative Adoption Rates for First Accenture Experiment

This graph shows the cumulative rate of adoption over time for software developers in both the treatment and control groups in the ﬁrst Accenture experiment. Note that we are assuming that nobody in the Control group adopts Copilot until October 2023.

### Figure 9 (p. 34) — E-mail Sent to Participants in the Microsoft Experiment

This ﬁgure exhibits the copy that was sent to participants in the Microsoft experiment. Only the subset of users in the Control group who explicitly requested access to GitHub Copilot received the second email.

### Figure 10 (p. 36) — Heterogeneity of Effect of Copilot (Unweighted IV)

This ﬁgure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) which level a developer was employed at, and (c) the developer’s pre-experiment productivity . The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% conﬁdence intervals based on standard errors clustered at the level of treatment assignment. For the ﬁrst three outcome measures, the effects on productivity are stronger for short-tenure/more junior/less productive developers. The p-values for differences between individual coefﬁcient estimates are often very small despite substantial overlap in the conﬁdence intervals due to high correlations (exceeding 0.9) between the estimates.

### Figure 11 (p. 37) — Regression Weights

This ﬁgure provides the weights used in the W-IV estimates underlying Tables 3 and 8. Recall that we are weighting the IV estimates to exploit information from periods where the instruments predict uptake. Hence, we use the difference in adoption across the control and treatment groups by a given date as our weight. This matters most for the Microsoft experiment, in which the control group adopted at an elevated rate when its access was granted in March 2023. For this experiment, we put extra weight on the period just before the control group was allowed to adopt Copilot.

### Figure 12 (p. 38) — Heterogeneity of Copilot Effect based on Quantiles

This ﬁgure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate, broken out by (a) the developer’s tenure with Microsoft at the beginning of the experiment, and (b) the developer’s productivity prior to the start of the experiment. In both cases, developers were grouped into four categories based on quartiles of the corresponding variable. The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% conﬁdence intervals based on standard errors clustered at the level of treatment assignment. For the ﬁrst three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically signiﬁcant.

### Numbers stated in the text

- p. 2 ✓ “Eloundou et al. (2024) estimate that generative AI can perform tasks associated with over 80% of U.S. jobs, with particularly high task coverage in occupations requiring advanced degrees.” — Percentage of U.S. jobs with tasks generative AI can perform
- p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” — Productivity increase in completed tasks from coding assistant
- p. 2 ✓ “...our results support this interpretation, with a 13.55% (SE: 10.0%) increase in the number of code updates (commits) and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” — Increase in code commits and compilations
- p. 2 ✓ “...Copilot is used by 1.3 million subscribers and more than 50,000 businesses (Microsoft Corporation 2025).” — Number of subscribers and businesses using Copilot
- p. 3 ✓ “Dell’Acqua et al. (2023) ﬁnds that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12%–25%.” — Productivity increase in consulting tasks from generative AI
- p. 3 ✓ “Brynjolfsson, Li, and Raymond (2025) ﬁnds that an AI-based conversational assistant increases the productivity of customer chat support agents by 14%.” — Productivity increase of chat support agents from conversational AI
- p. 5 ✓ “The experiment at Microsoft started in the ﬁrst week of September 2022, involving 1,746 developers primarily located in the United States.” — Number of developers in the Microsoft experiment
- p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” — Percentage of Microsoft developers assigned to treatment group
- p. 5 ✓ “In particular, 616 developers were randomized individually , and 1,130 developers were randomized at the team level, with an average team size of 6.2.” — Randomization assignment sizes and average team size
- p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” — Randomization level and treatment group proportion in the Accenture experiment
- p. 6 ✓ “It involved 3,054 developers who were all eventually invited to use Copilot.” — Number of developers in the Anonymous Company experiment
- p. 8 ✓ “In Panel (a), we observe that during the ﬁrst two weeks of the Microsoft experiment, only 8.5 % of the treated group signed up for GitHub Copilot.” — Initial uptake rate in the Microsoft treatment group
- p. 8 ✓ “These additional emails increased the take-up rate to 42.5% within two weeks.” — Uptake rate increase after reminder emails
- p. 8 ✓ “As discussed before, the initial compliance in the control group was not perfect because a few control group developers (0.5%) required access to Copilot to work on related products.” — Initial access rate for the control group
- p. 8 ✓ “However, even in January 2024, adoption in the control group (64.0%) still remained below that in the treated group (75.6%), thus providing (limited) long-run variation in adoption generated by the experiment.” — Long-term adoption rates for treatment and control groups
- p. 9 ✓ “By April 2024, the treated group’s adoption rate was 69.4%, while the control group’s adoption rate was 24.4%.” — Adoption rates in April 2024 for Accenture experiment
- p. 10 ✓ “rate is signiﬁcantly below 100% in all three experiments, with around 30-40% of the developers not even trying the product” — Percentage of developers not adopting the product
- p. 12 ✓ “While standard errors are consistently large and the effect sizes differ across the three different companies, we ﬁnd evidence of productivity-enhancing effects of GitHub Copilot: on average, the number of weekly pull requests made by developers increases by 26.08% (SE: 10.3%), the number of weekly commits increases by 13.55% (SE: 10.0%), and” — Overall increases in pull requests and commits
- p. 13 ✓ “the number of weekly builds increases by 38.38% (SE: 12.55%).” — Overall increase in weekly builds
- p. 13 ✓ “We also discuss an additional experiment run at Accenture that was abandoned due to a large layoff affecting 42% of participants, resulting in a lack of data on Copilot usage and hence adoption status.” — Percentage of participants affected by a layoff
- p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we ﬁnd a negative and statistically insigniﬁcant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” — Estimated effect on completed pull requests in abandoned Accenture experiment
- p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically signiﬁcant.” — Estimated effects on commits and builds in abandoned Accenture experiment
- p. 13 ✓ “The preferred combined estimate does not change much when we include this second Accenture experiment: the number of pull requests made by developers increases by 21.34% (SE: 9.92%), the number of commits increases by 15.39% (SE: 9.69%), and the number of builds increases by 37.03% (SE: 12.22%).” — Combined productivity estimates including the abandoned experiment
- p. 13 ✓ “We ﬁnd that the approval rate of pull requests goes up by about 10%, suggesting that the code produced after adoption of Copilot is more likely to be merged into the main codebase, a positive signal of quality .” — Increase in approval rate of pull requests
- p. 19 ✓ “likely to adopt Copilot by the end of our sample period (81.6% vs 72.1%), consistent with prior research suggesting that younger workers (who naturally have lower tenure on average) are more likely to adopt new technologies (Meyer 2011” — Difference in adoption likelihood based on developer tenure
- p. 19 ✓ “The same effect is at play for junior developers, who are 4.7pp (SE: 2.2pp) more likely to adopt (79.2% vs. 74.4%), though the adoption difference is slightly smaller in this dimension.” — Difference in adoption likelihood based on developer seniority level
- p. 19 ✓ “Finally , Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” — Difference in likelihood of higher-tenure developers accepting code suggestions
- p. 19 ✓ “When comparing junior to senior developers, this difference in acceptance rates is much smaller at 1.8% (or 0.5pp), though it goes in the same direction as senior developers being less likely to accept AI suggestions.” — Difference in acceptance rates of suggestions by developer seniority
- p. 19 ✓ “While our estimates are noisy and not statistically signiﬁcant at conventional levels, the pattern persists across all three main outcome measures: short-tenure developers increase their output by 27% to 39% while long-tenure developers experience smaller gains of 8% to 13%.” — Output increases across developers based on tenure length
- p. 19 ✓ “Still, there is no difference in usage conditional on adoption between junior and senior developers in Figure 4(b), and we see in Figure 6(b) that junior developers increase their output by 21% to 40% while senior developers have more marginal gains of 7% to 16%.” — Output increases across developers based on seniority level
- p. 20 ✓ “To summarize, we ﬁnd that usage of a generative AI code suggestion tool increases software developer productivity by 26.08% (SE: 10.3%).” — Overall estimated increase in software developer productivity
- p. 20 ✓ “We note that this estimate is substantially smaller than the 58% decrease Peng et al. (2023) ﬁnd for the time to complete a software engineering task in the lab.” — Contrast with task completion time decrease found in prior lab study
- p. 24 ✓ “In the original sample of the dataset, we have 1,746 individuals.” — Original dataset sample size for the Microsoft experiment
- p. 24 ✓ “We kept only software developers, which leaves us with 1,538, and we dropped people who switched organizations, leaving us 1,522.” — Final participant counts after filtering Microsoft experiment dataset
- p. 24 ✓ “We start with the original dataset containing 369 individuals.” — Original dataset sample size for the Accenture experiment
- p. 24 ✓ “After dropping individuals with no outcome measures, we are left with 320.” — Participant count after initial filtering of Accenture dataset
- p. 24 ✓ “The original sample has 3,054 individuals.” — Original dataset sample size for Anonymous Company experiment
- p. 25 ✓ “At Microsoft, only 44.2% of developers adopted Copilot in the ﬁrst 29 weeks (and this is with adoption signiﬁcantly accelerating towards the end of this period).” — Adoption rate during early phase of the Microsoft experiment
- p. 25 ✓ “At Accenture, adoption was only slightly higher at 61.7% by the end of the initial phase.” — Adoption rate by end of initial phase in Accenture experiment
- p. 30 ✓ “According to Macleod et al. (2018), 36% of Microsoft developers review code multiple times per day .” — Percentage of Microsoft developers who review code multiple times a day

## c. The estimates mapped to the estimands

### e1 — MS T vs C on PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1_1 | supporting | Table 3, col Microsoft DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 7.63*** | 7.63 | percent_change | percent | 2.49 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.63***” |  |
| est_e1_2 | main | Table 3, col Microsoft W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 27.38** | 27.38 | percent_change | percent | 12.88 |  |  | ** |  | treatment assignment | p. 12 ✗ “27.38**” |  |
| est_e1_3 | robustness | Table 9, col Microsoft DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 6.81*** | 6.81 | percent_change | percent | 2.52 |  |  | *** |  | treatment assignment | p. 35 ✗ “6.81***” |  |
| est_e1_4 | robustness | Table 9, col Microsoft IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 10.53 | 10.53 | percent_change | percent | 24.82 |  |  |  |  | treatment assignment | p. 35 ✗ “10.53” |  |

*Why est_e1_2 is the main estimate:* Authors state their preferred estimates use instrumental variables and this is the W-IV model for MS.

### e2 — MS T vs C on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2_1 | supporting | Table 3, col Microsoft DiD, row Commits | Difference-in-differences |  |  |  |  |  |  |  | 7.03*** | 7.03 | percent_change | percent | 2.32 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.03***” |  |
| est_e2_2 | main | Table 3, col Microsoft W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | 18.32 | 18.32 | percent_change | percent | 11.25 |  |  |  |  | treatment assignment | p. 12 ✗ “18.32” |  |
| est_e2_3 | robustness | Table 9, col Microsoft DiD-P, row Commits | Poisson Difference-in-differences |  |  |  |  |  |  |  | 6.42*** | 6.42 | percent_change | percent | 2.46 |  |  | *** |  | treatment assignment | p. 35 ✗ “6.42***” |  |
| est_e2_4 | robustness | Table 9, col Microsoft IV, row Commits | Unweighted IV |  |  |  |  |  |  |  | 5.54 | 5.54 | percent_change | percent | 22.2 |  |  |  |  | treatment assignment | p. 35 ✗ “5.54” |  |

*Why est_e2_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e3 — MS T vs C on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3_1 | supporting | Table 3, col Microsoft DiD, row Builds | Difference-in-differences |  |  |  |  |  |  |  | 7.11*** | 7.11 | percent_change | percent | 2.65 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.11***” |  |
| est_e3_2 | main | Table 3, col Microsoft W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 23.19 | 23.19 | percent_change | percent | 14.2 |  |  |  |  | treatment assignment | p. 12 ✗ “23.19” |  |
| est_e3_3 | robustness | Table 9, col Microsoft DiD-P, row Builds | Poisson Difference-in-differences |  |  |  |  |  |  |  | 7.25*** | 7.25 | percent_change | percent | 2.74 |  |  | *** |  | treatment assignment | p. 35 ✗ “7.25***” |  |
| est_e3_4 | robustness | Table 9, col Microsoft IV, row Builds | Unweighted IV |  |  |  |  |  |  |  | 5.87 | 5.87 | percent_change | percent | 27.25 |  |  |  |  | treatment assignment | p. 35 ✗ “5.87” |  |

*Why est_e3_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e4 — MS T vs C on BSR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4_1 | supporting | Table 3, col Microsoft DiD, row Build Success Rate | Difference-in-differences |  |  |  |  |  |  |  | -0.65 | -0.65 | percent_change | percent | 0.79 |  |  |  |  | treatment assignment | p. 12 ✗ “-0.65” |  |
| est_e4_2 | main | Table 3, col Microsoft W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -1.34 | -1.34 | percent_change | percent | 4.23 |  |  |  |  | treatment assignment | p. 12 ✗ “-1.34” |  |
| est_e4_3 | robustness | Table 9, col Microsoft DiD-P, row Build Success Rate | Poisson Difference-in-differences |  |  |  |  |  |  |  | -0.66 | -0.66 | percent_change | percent | 0.78 |  |  |  |  | treatment assignment | p. 35 ✗ “-0.66” |  |
| est_e4_4 | robustness | Table 9, col Microsoft IV, row Build Success Rate | Unweighted IV |  |  |  |  |  |  |  | 3.92 | 3.92 | percent_change | percent | 8.17 |  |  |  |  | treatment assignment | p. 35 ✗ “3.92” |  |

*Why est_e4_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e5 — MS T vs C on PR.

*No estimate mapped.*

### e6 — MS T vs C on Commits.

*No estimate mapped.*

### e7 — MS T vs C on Builds.

*No estimate mapped.*

### e8 — MS T vs C on BSR.

*No estimate mapped.*

### e9 — Acc T vs C on PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9_1 | supporting | Table 3, col Accenture DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 52.65*** | 52.65 | percent_change | percent | 9.46 |  |  | *** |  | treatment assignment | p. 12 ✗ “52.65***” |  |
| est_e9_2 | main | Table 3, col Accenture W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 17.94 | 17.94 | percent_change | percent | 18.72 |  |  |  |  | treatment assignment | p. 12 ✗ “17.94” |  |
| est_e9_3 | robustness | Table 9, col Accenture DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 22.54** | 22.54 | percent_change | percent | 9.35 |  |  | ** |  | treatment assignment | p. 35 ✗ “22.54**” |  |
| est_e9_4 | robustness | Table 9, col Accenture IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 15.97 | 15.97 | percent_change | percent | 21.26 |  |  |  |  | treatment assignment | p. 35 ✗ “15.97” |  |

*Why est_e9_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e10 — Acc T vs C on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10_1 | supporting | Table 3, col Accenture DiD, row Commits | Difference-in-differences |  |  |  |  |  |  |  | 12.85 | 12.85 | percent_change | percent | 11.62 |  |  |  |  | treatment assignment | p. 12 ✗ “12.85” |  |
| est_e10_2 | main | Table 3, col Accenture W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | -4.48 | -4.48 | percent_change | percent | 21.88 |  |  |  |  | treatment assignment | p. 12 ✗ “-4.48” |  |
| est_e10_3 | robustness | Table 9, col Accenture DiD-P, row Commits | Poisson Difference-in-differences |  |  |  |  |  |  |  | -8.67 | -8.67 | percent_change | percent | 12.08 |  |  |  |  | treatment assignment | p. 35 ✗ “-8.67” |  |
| est_e10_4 | robustness | Table 9, col Accenture IV, row Commits | Unweighted IV |  |  |  |  |  |  |  | -3.60 | -3.6 | percent_change | percent | 22.19 |  |  |  |  | treatment assignment | p. 35 ✗ “-3.60” |  |

*Why est_e10_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e11 — Acc T vs C on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11_1 | supporting | Table 3, col Accenture DiD, row Builds | Difference-in-differences |  |  |  |  |  |  |  | 39.66*** | 39.66 | percent_change | percent | 14.03 |  |  | *** |  | treatment assignment | p. 12 ✗ “39.66***” |  |
| est_e11_2 | main | Table 3, col Accenture W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 92.40*** | 92.4 | percent_change | percent | 26.78 |  |  | *** |  | treatment assignment | p. 12 ✗ “92.40***” |  |
| est_e11_3 | robustness | Table 9, col Accenture DiD-P, row Builds | Poisson Difference-in-differences |  |  |  |  |  |  |  | 13.70 | 13.7 | percent_change | percent | 12.1 |  |  |  |  | treatment assignment | p. 35 ✗ “13.70” |  |
| est_e11_4 | robustness | Table 9, col Accenture IV, row Builds | Unweighted IV |  |  |  |  |  |  |  | 96.05*** | 96.05 | percent_change | percent | 28.05 |  |  | *** |  | treatment assignment | p. 35 ✗ “96.05***” |  |

*Why est_e11_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e12 — Acc T vs C on BSR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12_1 | supporting | Table 3, col Accenture DiD, row Build Success Rate | Difference-in-differences |  |  |  |  |  |  |  | -20.72*** | -20.72 | percent_change | percent | 5.06 |  |  | *** |  | treatment assignment | p. 12 ✗ “-20.72***” |  |
| est_e12_2 | main | Table 3, col Accenture W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -17.40** | -17.4 | percent_change | percent | 7.12 |  |  | ** |  | treatment assignment | p. 12 ✗ “-17.40**” |  |
| est_e12_3 | robustness | Table 9, col Accenture DiD-P, row Build Success Rate | Poisson Difference-in-differences |  |  |  |  |  |  |  | -19.59*** | -19.59 | percent_change | percent | 5.36 |  |  | *** |  | treatment assignment | p. 35 ✗ “-19.59***” |  |
| est_e12_4 | robustness | Table 9, col Accenture IV, row Build Success Rate | Unweighted IV |  |  |  |  |  |  |  | -18.10* | -18.1 | percent_change | percent | 9.55 |  |  | * |  | treatment assignment | p. 35 ✗ “-18.10*” |  |

*Why est_e12_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e13 — Acc T vs C on PR.

*No estimate mapped.*

### e14 — Acc T vs C on Commits.

*No estimate mapped.*

### e15 — Acc T vs C on Builds.

*No estimate mapped.*

### e16 — Acc T vs C on BSR.

*No estimate mapped.*

### e17 — Ano T vs C on PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17_1 | supporting | Table 3, col Anon. Comp. DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 1.70 | 1.7 | percent_change | percent | 2.47 |  |  |  |  | treatment assignment | p. 12 ✗ “1.70” |  |
| est_e17_2 | main | Table 3, col Anon. Comp. W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 54.03 | 54.03 | percent_change | percent | 42.63 |  |  |  |  | treatment assignment | p. 12 ✗ “54.03” |  |
| est_e17_3 | robustness | Table 9, col Anon. Comp. DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 2.77 | 2.77 | percent_change | percent | 2.35 |  |  |  |  | treatment assignment | p. 35 ✗ “2.77” |  |
| est_e17_4 | robustness | Table 9, col Anon. Comp. IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 54.03 | 54.03 | percent_change | percent | 42.63 |  |  |  |  | treatment assignment | p. 35 ✗ “54.03” |  |

*Why est_e17_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e18 — Ano T vs C on PR.

*No estimate mapped.*

### e19 — Pol T vs C on PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19_1 | supporting | Table 3, col Pooled DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 6.24*** | 6.24 | percent_change | percent | 1.72 |  |  | *** |  | treatment assignment | p. 12 ✗ “6.24***” |  |
| est_e19_2 | main | Table 3, col Pooled W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 26.08** | 26.08 | percent_change | percent | 10.3 |  |  | ** |  | treatment assignment | p. 12 ✗ “26.08**” | p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” |
| est_e19_3 | robustness | Table 9, col Pooled DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 5.23*** | 5.23 | percent_change | percent | 1.69 |  |  | *** |  | treatment assignment | p. 35 ✗ “5.23***” |  |
| est_e19_4 | robustness | Table 9, col Pooled IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 18.73 | 18.73 | percent_change | percent | 15.1 |  |  |  |  | treatment assignment | p. 35 ✗ “18.73” |  |

*Why est_e19_2 is the main estimate:* Authors state it is their preferred estimate.

### e20 — Pol T vs C on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e20_1 | supporting | Table 3, col Pooled DiD, row Commits | Difference-in-differences |  |  |  |  |  |  |  | 7.25*** | 7.25 | percent_change | percent | 2.28 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.25***” |  |
| est_e20_2 | main | Table 3, col Pooled W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | 13.55 | 13.55 | percent_change | percent | 10.0 |  |  |  |  | treatment assignment | p. 12 ✗ “13.55” | p. 2 ✓ “...our results support this interpretation, with a 13.55% (SE: 10.0%) increase in the number of code updates (commits)...” |
| est_e20_3 | robustness | Table 9, col Pooled DiD-P, row Commits | Poisson Difference-in-differences |  |  |  |  |  |  |  | 5.82** | 5.82 | percent_change | percent | 2.41 |  |  | ** |  | treatment assignment | p. 35 ✗ “5.82**” |  |
| est_e20_4 | robustness | Table 9, col Pooled IV, row Commits | Unweighted IV |  |  |  |  |  |  |  | 0.97 | 0.97 | percent_change | percent | 15.69 |  |  |  |  | treatment assignment | p. 35 ✗ “0.97” |  |

*Why est_e20_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e21 — Pol T vs C on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e21_1 | supporting | Table 3, col Pooled DiD, row Builds | Difference-in-differences |  |  |  |  |  |  |  | 8.23*** | 8.23 | percent_change | percent | 2.6 |  |  | *** |  | treatment assignment | p. 12 ✗ “8.23***” |  |
| est_e21_2 | main | Table 3, col Pooled W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 38.38*** | 38.38 | percent_change | percent | 12.55 |  |  | *** |  | treatment assignment | p. 12 ✗ “38.38***” | p. 2 ✓ “...and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” |
| est_e21_3 | robustness | Table 9, col Pooled DiD-P, row Builds | Poisson Difference-in-differences |  |  |  |  |  |  |  | 7.56*** | 7.56 | percent_change | percent | 2.67 |  |  | *** |  | treatment assignment | p. 35 ✗ “7.56***” |  |
| est_e21_4 | robustness | Table 9, col Pooled IV, row Builds | Unweighted IV |  |  |  |  |  |  |  | 49.66** | 49.66 | percent_change | percent | 19.55 |  |  | ** |  | treatment assignment | p. 35 ✗ “49.66**” |  |

*Why est_e21_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e22 — Pol T vs C on BSR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e22_1 | supporting | Table 3, col Pooled DiD, row Build Success Rate | Difference-in-differences |  |  |  |  |  |  |  | -1.13 | -1.13 | percent_change | percent | 0.78 |  |  |  |  | treatment assignment | p. 12 ✗ “-1.13” |  |
| est_e22_2 | main | Table 3, col Pooled W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -5.53 | -5.53 | percent_change | percent | 3.64 |  |  |  |  | treatment assignment | p. 12 ✗ “-5.53” |  |
| est_e22_3 | robustness | Table 9, col Pooled DiD-P, row Build Success Rate | Poisson Difference-in-differences |  |  |  |  |  |  |  | -1.05 | -1.05 | percent_change | percent | 0.77 |  |  |  |  | treatment assignment | p. 35 ✗ “-1.05” |  |
| est_e22_4 | robustness | Table 9, col Pooled IV, row Build Success Rate | Unweighted IV |  |  |  |  |  |  |  | -5.39 | -5.39 | percent_change | percent | 6.21 |  |  |  |  | treatment assignment | p. 35 ✗ “-5.39” |  |

*Why est_e22_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e23 — Pol T vs C on PR.

*No estimate mapped.*

### e24 — Pol T vs C on Commits.

*No estimate mapped.*

### e25 — Pol T vs C on Builds.

*No estimate mapped.*

### e26 — Pol T vs C on BSR.

*No estimate mapped.*

### e27 — MS T vs C on AR ITT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e27_1 | main | Table 4, col Dep ITT, row Approval Rate | ITT |  | 0.6 | 0.17 |  |  |  |  | 3.78*** | 3.78 | percent_change | percent | 1.16 |  |  | *** |  |  | p. 14 ✗ “3.78***” |  |

*Why est_e27_1 is the main estimate:* Only ITT estimate provided for this estimand.

### e28 — MS T vs C on AR TOT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e28_1 | robustness | Table 4, col IV, row Approval Rate | Unweighted IV |  | 0.6 | 0.17 |  |  |  |  | 24.02** | 24.02 | percent_change | percent | 11.54 |  |  | ** |  |  | p. 14 ✗ “24.02**” |  |
| est_e28_2 | main | Table 4, col Weighted IV, row Approval Rate | Weighted IV |  | 0.6 | 0.17 |  |  |  |  | 9.88*** | 9.88 | percent_change | percent | 3.28 |  |  | *** |  |  | p. 14 ✗ “9.88***” | p. 13 ✓ “We ﬁnd that the approval rate of pull requests goes up by about 10%...” |

*Why est_e28_2 is the main estimate:* Authors state W-IV is their preferred estimate framework and text highlights this value.

### e29 — MS T vs C on Any Approver ITT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29_1 | main | Table 4, col Dep ITT, row Any Approver? | ITT |  | 0.37 | 0.48 |  |  |  |  | 4.01** | 4.01 | percent_change | percent | 1.92 |  |  | ** |  |  | p. 14 ✗ “4.01**” |  |

*Why est_e29_1 is the main estimate:* Only ITT estimate provided for this estimand.

### e30 — MS T vs C on Any Approver TOT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e30_1 | robustness | Table 4, col IV, row Any Approver? | Unweighted IV |  | 0.37 | 0.48 |  |  |  |  | 17.83 | 17.83 | percent_change | percent | 13.7 |  |  |  |  |  | p. 14 ✗ “17.83” |  |
| est_e30_2 | main | Table 4, col Weighted IV, row Any Approver? | Weighted IV |  | 0.37 | 0.48 |  |  |  |  | 6.87* | 6.87 | percent_change | percent | 4.08 |  |  | * |  |  | p. 14 ✗ “6.87*” |  |

*Why est_e30_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e31 — MS T vs C on Comments ITT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e31_1 | main | Table 4, col Dep ITT, row # Comments Received | ITT |  | 0.92 | 2.13 |  |  |  |  | 11.98 | 11.98 | percent_change | percent | 9.93 |  |  |  |  |  | p. 14 ✗ “11.98” |  |

*Why est_e31_1 is the main estimate:* Only ITT estimate provided for this estimand.

### e32 — MS T vs C on Comments TOT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e32_1 | robustness | Table 4, col IV, row # Comments Received | Unweighted IV |  | 0.92 | 2.13 |  |  |  |  | 120.34 | 120.34 | percent_change | percent | 73.55 |  |  |  |  |  | p. 14 ✗ “120.34” |  |
| est_e32_2 | main | Table 4, col Weighted IV, row # Comments Received | Weighted IV |  | 0.92 | 2.13 |  |  |  |  | 22.65 | 22.65 | percent_change | percent | 28.07 |  |  |  |  |  | p. 14 ✗ “22.65” |  |

*Why est_e32_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e33 — MS T vs C on Conflicts ITT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33_1 | main | Table 4, col Dep ITT, row # Conﬂicts | ITT |  | 0.02 | 0.07 |  |  |  |  | -3.05 | -3.05 | percent_change | percent | 15.66 |  |  |  |  |  | p. 14 ✗ “-3.05” |  |

*Why est_e33_1 is the main estimate:* Only ITT estimate provided for this estimand.

### e34 — MS T vs C on Conflicts TOT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e34_1 | robustness | Table 4, col IV, row # Conﬂicts | Unweighted IV |  | 0.02 | 0.07 |  |  |  |  | -126.81 | -126.81 | percent_change | percent | 110.03 |  |  |  |  |  | p. 14 ✗ “-126.81” |  |
| est_e34_2 | main | Table 4, col Weighted IV, row # Conﬂicts | Weighted IV |  | 0.02 | 0.07 |  |  |  |  | 7.52 | 7.52 | percent_change | percent | 50.16 |  |  |  |  |  | p. 14 ✗ “7.52” |  |

*Why est_e34_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e35 — MS T vs C on CPF ITT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e35_1 | main | Table 4, col Dep ITT, row # Conﬂicts Per File | ITT |  | 0.01 | 0.04 |  |  |  |  | 1.65 | 1.65 | percent_change | percent | 6.8 |  |  |  |  |  | p. 14 ✗ “1.65” |  |

*Why est_e35_1 is the main estimate:* Only ITT estimate provided for this estimand.

### e36 — MS T vs C on CPF TOT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e36_1 | robustness | Table 4, col IV, row # Conﬂicts Per File | Unweighted IV |  | 0.01 | 0.04 |  |  |  |  | -31.40 | -31.4 | percent_change | percent | 44.92 |  |  |  |  |  | p. 14 ✗ “-31.40” |  |
| est_e36_2 | main | Table 4, col Weighted IV, row # Conﬂicts Per File | Weighted IV |  | 0.01 | 0.04 |  |  |  |  | -9.50 | -9.5 | percent_change | percent | 23.92 |  |  |  |  |  | p. 14 ✗ “-9.50” |  |

*Why est_e36_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e37 — MS T vs C on Hrs ITT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e37_1 | main | Table 4, col Dep ITT, row Hours To PR Completion | ITT |  | 21.84 | 48.55 |  |  |  |  | 8.74 | 8.74 | percent_change | percent | 8.05 |  |  |  |  |  | p. 14 ✗ “8.74” |  |

*Why est_e37_1 is the main estimate:* Only ITT estimate provided for this estimand.

### e38 — MS T vs C on Hrs TOT.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e38_1 | robustness | Table 4, col IV, row Hours To PR Completion | Unweighted IV |  | 21.84 | 48.55 |  |  |  |  | 58.77 | 58.77 | percent_change | percent | 55.03 |  |  |  |  |  | p. 14 ✗ “58.77” |  |
| est_e38_2 | main | Table 4, col Weighted IV, row Hours To PR Completion | Weighted IV |  | 21.84 | 48.55 |  |  |  |  | -7.02 | -7.02 | percent_change | percent | 25.27 |  |  |  |  |  | p. 14 ✗ “-7.02” |  |

*Why est_e38_2 is the main estimate:* Authors state W-IV is their preferred estimate.

### e39 — MS ITT PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e39_1 | main | Table 5, col Microsoft ITT, row Pull Requests | ITT restricted to first 29 weeks |  |  |  |  |  |  |  | 3.91 | 3.91 | percent_change | percent | 3.83 |  |  |  |  |  | p. 25 ✗ “3.91” |  |

*Why est_e39_1 is the main estimate:* Only estimate of this estimand provided.

### e40 — MS ITT Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e40_1 | main | Table 5, col Microsoft ITT, row Commits | ITT restricted to first 29 weeks |  |  |  |  |  |  |  | 3.20 | 3.2 | percent_change | percent | 3.4 |  |  |  |  |  | p. 25 ✗ “3.20” |  |

*Why est_e40_1 is the main estimate:* Only estimate of this estimand provided.

### e41 — MS ITT Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e41_1 | main | Table 5, col Microsoft ITT, row Builds | ITT restricted to first 29 weeks |  |  |  |  |  |  |  | 5.09 | 5.09 | percent_change | percent | 4.22 |  |  |  |  |  | p. 25 ✗ “5.09” |  |

*Why est_e41_1 is the main estimate:* Only estimate of this estimand provided.

### e42 — MS ITT BSR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e42_1 | main | Table 5, col Microsoft ITT, row Build Success Rate | ITT restricted to first 29 weeks |  |  |  |  |  |  |  | 0.33 | 0.33 | percent_change | percent | 1.38 |  |  |  |  |  | p. 25 ✗ “0.33” |  |

*Why est_e42_1 is the main estimate:* Only estimate of this estimand provided.

### e43 — MS IV PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e43_1 | main | Table 5, col Microsoft IV, row Pull Requests | IV restricted to first 29 weeks |  |  |  |  |  |  |  | 22.19 | 22.19 | percent_change | percent | 22.02 |  |  |  |  |  | p. 25 ✗ “22.19” |  |

*Why est_e43_1 is the main estimate:* Only estimate of this estimand provided.

### e44 — MS IV Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e44_1 | main | Table 5, col Microsoft IV, row Commits | IV restricted to first 29 weeks |  |  |  |  |  |  |  | 18.19 | 18.19 | percent_change | percent | 19.45 |  |  |  |  |  | p. 25 ✗ “18.19” |  |

*Why est_e44_1 is the main estimate:* Only estimate of this estimand provided.

### e45 — MS IV Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e45_1 | main | Table 5, col Microsoft IV, row Builds | IV restricted to first 29 weeks |  |  |  |  |  |  |  | 28.89 | 28.89 | percent_change | percent | 24.27 |  |  |  |  |  | p. 25 ✗ “28.89” |  |

*Why est_e45_1 is the main estimate:* Only estimate of this estimand provided.

### e46 — MS IV BSR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e46_1 | main | Table 5, col Microsoft IV, row Build Success Rate | IV restricted to first 29 weeks |  |  |  |  |  |  |  | 1.81 | 1.81 | percent_change | percent | 7.65 |  |  |  |  |  | p. 25 ✗ “1.81” |  |

*Why est_e46_1 is the main estimate:* Only estimate of this estimand provided.

### e47 — Acc ITT PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e47_1 | main | Table 5, col Accenture ITT, row Pull Requests | ITT restricted to first 21 weeks |  |  |  |  |  |  |  | 9.41 | 9.41 | percent_change | percent | 9.65 |  |  |  |  |  | p. 25 ✗ “9.41” |  |

*Why est_e47_1 is the main estimate:* Only estimate of this estimand provided.

### e48 — Acc ITT Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e48_1 | main | Table 5, col Accenture ITT, row Commits | ITT restricted to first 21 weeks |  |  |  |  |  |  |  | 1.65 | 1.65 | percent_change | percent | 11.54 |  |  |  |  |  | p. 25 ✗ “1.65” |  |

*Why est_e48_1 is the main estimate:* Only estimate of this estimand provided.

### e49 — Acc ITT Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e49_1 | main | Table 5, col Accenture ITT, row Builds | ITT restricted to first 21 weeks |  |  |  |  |  |  |  | 56.45*** | 56.45 | percent_change | percent | 13.79 |  |  | *** |  |  | p. 25 ✗ “56.45***” |  |

*Why est_e49_1 is the main estimate:* Only estimate of this estimand provided.

### e50 — Acc ITT BSR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e50_1 | main | Table 5, col Accenture ITT, row Build Success Rate | ITT restricted to first 21 weeks |  |  |  |  |  |  |  | -9.73* | -9.73 | percent_change | percent | 5.73 |  |  | * |  |  | p. 25 ✗ “-9.73*” |  |

*Why est_e50_1 is the main estimate:* Only estimate of this estimand provided.

### e51 — Acc IV PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e51_1 | main | Table 5, col Accenture IV, row Pull Requests | IV restricted to first 21 weeks |  |  |  |  |  |  |  | 18.65 | 18.65 | percent_change | percent | 18.96 |  |  |  |  |  | p. 25 ✗ “18.65” |  |

*Why est_e51_1 is the main estimate:* Only estimate of this estimand provided.

### e52 — Acc IV Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e52_1 | main | Table 5, col Accenture IV, row Commits | IV restricted to first 21 weeks |  |  |  |  |  |  |  | 3.28 | 3.28 | percent_change | percent | 22.86 |  |  |  |  |  | p. 25 ✗ “3.28” |  |

*Why est_e52_1 is the main estimate:* Only estimate of this estimand provided.

### e53 — Acc IV Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e53_1 | main | Table 5, col Accenture IV, row Builds | IV restricted to first 21 weeks |  |  |  |  |  |  |  | 111.90*** | 111.9 | percent_change | percent | 27.77 |  |  | *** |  |  | p. 25 ✗ “111.90***” |  |

*Why est_e53_1 is the main estimate:* Only estimate of this estimand provided.

### e54 — Acc IV BSR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e54_1 | main | Table 5, col Accenture IV, row Build Success Rate | IV restricted to first 21 weeks |  |  |  |  |  |  |  | -17.24* | -17.24 | percent_change | percent | 10.09 |  |  | * |  |  | p. 25 ✗ “-17.24*” |  |

*Why est_e54_1 is the main estimate:* Only estimate of this estimand provided.

### e55 — Pol ITT PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e55_1 | main | Table 5, col Pooled ITT, row Pull Requests | Pooled ITT restricted to initial phase |  |  |  |  |  |  |  | 4.66 | 4.66 | percent_change | percent | 3.56 |  |  |  |  |  | p. 25 ✗ “4.66” |  |

*Why est_e55_1 is the main estimate:* Only estimate of this estimand provided.

### e56 — Pol IV PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e56_1 | main | Table 5, col Pooled IV, row Pull Requests | Pooled IV restricted to initial phase |  |  |  |  |  |  |  | 20.16 | 20.16 | percent_change | percent | 14.37 |  |  |  |  |  | p. 25 ✗ “20.16” |  |

*Why est_e56_1 is the main estimate:* Only estimate of this estimand provided.

### e57 — MS Short Term DiD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e57_1 | main | Table 6, col DiD Short Term, row Pull Requests | DiD within first three months |  |  |  |  |  |  |  | 2.16 | 2.16 | percent_change | percent | 2.45 |  |  |  |  |  | p. 27 ✗ “2.16” |  |

*Why est_e57_1 is the main estimate:* Only estimate of this estimand provided for DiD Short Term.

### e58 — MS Short Term WIV.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e58_1 | main | Table 6, col WIV Short Term, row Pull Requests | Weighted IV within first three months |  |  |  |  |  |  |  | 32.39* | 32.39 | percent_change | percent | 18.39 |  |  | * |  |  | p. 27 ✗ “32.39*” |  |

*Why est_e58_1 is the main estimate:* Only estimate of this estimand provided for WIV Short Term.

### e59 — MS Long Term DiD.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e59_1 | main | Table 6, col DiD Long Term, row Pull Requests | DiD after first three months |  |  |  |  |  |  |  | 10.55*** | 10.55 | percent_change | percent | 3.35 |  |  | *** |  |  | p. 27 ✗ “10.55***” |  |

*Why est_e59_1 is the main estimate:* Only estimate of this estimand provided for DiD Long Term.

### e60 — MS Long Term WIV.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e60_1 | main | Table 6, col WIV Long Term, row Pull Requests | Weighted IV after first three months |  |  |  |  |  |  |  | 31.51 | 31.51 | percent_change | percent | 22.17 |  |  |  |  |  | p. 27 ✗ “31.51” |  |

*Why est_e60_1 is the main estimate:* Only estimate of this estimand provided for WIV Long Term.

### e61 — Acc1 PR WIV.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e61_1 | main | Table 8, col Accenture #1, row Pull Requests | Weighted IV imputed conservative controls |  |  |  |  |  |  | 204 | -39.18 | -39.18 | percent_change | percent | 36.78 |  |  |  |  | developer level | p. 33 ✗ “-39.18” | p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we ﬁnd a negative and statistically insigniﬁcant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” |

*Why est_e61_1 is the main estimate:* Only estimate for this abandoned experiment estimand.

### e62 — MS WIV PR Short Tenure.

*No estimate mapped.*

### e63 — MS WIV PR Long Tenure.

*No estimate mapped.*

### e64 — MS WIV PR Junior.

*No estimate mapped.*

### e65 — MS WIV PR Senior.

*No estimate mapped.*

### e66 — MS WIV PR Low PreProd.

*No estimate mapped.*

### e67 — MS WIV PR High PreProd.

*No estimate mapped.*

### e68 — MS ITT PR Short Tenure.

*No estimate mapped.*

### e69 — MS ITT PR Long Tenure.

*No estimate mapped.*

### e70 — MS IV PR Short Tenure.

*No estimate mapped.*

### Estimands without a number

- e5: Exact duplicate of estimand e1 in Pass A.
- e6: Exact duplicate of estimand e2 in Pass A.
- e7: Exact duplicate of estimand e3 in Pass A.
- e8: Exact duplicate of estimand e4 in Pass A.
- e13: Exact duplicate of estimand e9 in Pass A.
- e14: Exact duplicate of estimand e10 in Pass A.
- e15: Exact duplicate of estimand e11 in Pass A.
- e16: Exact duplicate of estimand e12 in Pass A.
- e18: Exact duplicate of estimand e17 in Pass A.
- e23: Exact duplicate of estimand e19 in Pass A.
- e24: Exact duplicate of estimand e20 in Pass A.
- e25: Exact duplicate of estimand e21 in Pass A.
- e26: Exact duplicate of estimand e22 in Pass A.
- e62: The exhibits (Figure 6) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e63: The exhibits (Figure 6) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e64: The exhibits (Figure 6) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e65: The exhibits (Figure 6) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e66: The exhibits (Figure 6) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e67: The exhibits (Figure 6) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e68: The exhibits (Figure 7) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e69: The exhibits (Figure 7) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.
- e70: The exhibits (Figure 10) are charts without exact numerical values, and the text only gives broad ranges across multiple outcomes rather than specific point estimates.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Pooled ITT column, Commits row: Pooled ITT Commits
- Table 5, Pooled ITT column, Builds row: Pooled ITT Builds
- Table 5, Pooled ITT column, Build Success Rate row: Pooled ITT BSR
- Table 5, Pooled IV column, Commits row: Pooled IV Commits
- Table 5, Pooled IV column, Builds row: Pooled IV Builds
- Table 5, Pooled IV column, Build Success Rate row: Pooled IV BSR
- Table 6, DiD Short Term column, Commits row: DiD Short Term Commits
- Table 6, DiD Short Term column, Builds row: DiD Short Term Builds
- Table 6, DiD Short Term column, Build Success Rate row: DiD Short Term BSR
- Table 6, DiD Long Term column, Commits row: DiD Long Term Commits
- Table 6, DiD Long Term column, Builds row: DiD Long Term Builds
- Table 6, DiD Long Term column, Build Success Rate row: DiD Long Term BSR
- Table 6, WIV Short Term column, Commits row: WIV Short Term Commits
- Table 6, WIV Short Term column, Builds row: WIV Short Term Builds
- Table 6, WIV Short Term column, Build Success Rate row: WIV Short Term BSR
- Table 6, WIV Long Term column, Commits row: WIV Long Term Commits
- Table 6, WIV Long Term column, Builds row: WIV Long Term Builds
- Table 6, WIV Long Term column, Build Success Rate row: WIV Long Term BSR
- Table 8, Accenture #1 column, Commits row: Accenture #1 WIV Commits
- Table 8, Accenture #1 column, Builds row: Accenture #1 WIV Builds
- Table 8, Accenture #1 column, Build Success Rate row: Accenture #1 WIV BSR
- text, Page 13: Combined preferred estimate for PR including the abandoned Accenture experiment
- text, Page 13: Combined preferred estimate for Commits including the abandoned Accenture experiment
- text, Page 13: Combined preferred estimate for Builds including the abandoned Accenture experiment

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["private_admin_data", "experimental_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 5 ✓) |
| period_start_month | 1 |
| period_end_year | 2024 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 5120 (p. 5 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Three field experiments at Microsoft, Accenture, and an anonymous company using assignment as an IV to estimate LATE. Evaluates effects on pull requests, commits, and builds." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Microsoft" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Microsoft experiment" |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "MS Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "1,746 developers primarily located in the United States." (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No access initially." (p. 5 ✓) |
| arm_notes | "Control arm for Microsoft" |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "MS Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "1,746 developers primarily located in the United States." (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Copilot access." (p. 5 ✓) |
| arm_notes | "Treatment arm for Microsoft" |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Accenture" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | "Accenture experiment" |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Acc Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "320 developers... Accenture offices located in Southeast Asia." (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 29 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Southeast Asia"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No access initially." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Acc Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "320 developers... Accenture offices located in Southeast Asia." (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 29 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Southeast Asia"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Copilot access." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Anonymous Co" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | "Anonymous Company experiment" |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Ano Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "3,054 developers who were all eventually invited to use Copilot." (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 29 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Later access." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Ano Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "3,054 developers who were all eventually invited to use Copilot." (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 29 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Early access." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Accenture First" |
| task_label | "programming" (p. 32 ✓) |
| soc_major_group | "15" (p. 32 ✓) |
| task_structure | "open_ended" (p. 32 ✓) |
| task_embodiment | "remote" (p. 32 ✓) |
| task_notes | "Abandoned experiment due to layoffs." |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Acc1 Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 32 ✓) |
| sample_population | "204 developers who were not let go for our analysis" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["Southeast Asia"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "No access." (p. 32 ✓) |
| arm_notes | null |
| ai_model | null (p. 33 ✓) |
| ai_role | "none" (p. 33 ✓) |
| is_agentic | null (p. 33 ✓) |
| ai_measure | null (p. 33 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Acc1 Treatment" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "204 developers who were not let go for our analysis" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["Southeast Asia"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "Access." (p. 32 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 32 ✓) |
| is_agentic | false (p. 32 ✓) |
| ai_measure | "experimental_access" (p. 32 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Pooled" |
| task_label | "programming" (p. 1 ✗) |
| soc_major_group | "15" (p. 1 ✗) |
| task_structure | "open_ended" (p. 1 ✗) |
| task_embodiment | "remote" (p. 1 ✗) |
| task_notes | "Precision-weighted average of the three experiments." |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Pooled Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "combine estimates across experiments" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "Southeast Asia"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Control access." (p. 12 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Pooled Treatment" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "combine estimates across experiments" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "Southeast Asia"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Treatment access." (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

5 task(s), 10 arm(s), 124 result row(s) (31 reference-arm rows, 79 marked main). Quotes found: 382/390.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | Pull Requests | Full sample |  | supporting |  |  |  |  | 7.63*** | 2.49 | *** | Table 3, col Microsoft DiD, row Pull Requests |
| T1 | C |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | main | ✓ |  |  |  | 27.38** | 12.88 | ** | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | robustness |  |  |  |  | 6.81*** | 2.52 | *** | Table 9, col Microsoft DiD-P, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | robustness |  |  |  |  | 10.53 | 24.82 |  | Table 9, col Microsoft IV, row Pull Requests |
| T1 | T1 | C | Commits | Full sample |  | supporting |  |  |  |  | 7.03*** | 2.32 | *** | Table 3, col Microsoft DiD, row Commits |
| T1 | C |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | Commits | Full sample |  | main | ✓ |  |  |  | 18.32 | 11.25 |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | Commits | Full sample |  | robustness |  |  |  |  | 6.42*** | 2.46 | *** | Table 9, col Microsoft DiD-P, row Commits |
| T1 | T1 | C | Commits | Full sample |  | robustness |  |  |  |  | 5.54 | 22.2 |  | Table 9, col Microsoft IV, row Commits |
| T1 | T1 | C | Builds | Full sample |  | supporting |  |  |  |  | 7.11*** | 2.65 | *** | Table 3, col Microsoft DiD, row Builds |
| T1 | C |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | T1 | C | Builds | Full sample |  | main | ✓ |  |  |  | 23.19 | 14.2 |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | T1 | C | Builds | Full sample |  | robustness |  |  |  |  | 7.25*** | 2.74 | *** | Table 9, col Microsoft DiD-P, row Builds |
| T1 | T1 | C | Builds | Full sample |  | robustness |  |  |  |  | 5.87 | 27.25 |  | Table 9, col Microsoft IV, row Builds |
| T1 | T1 | C | Build Success Rate | Full sample |  | supporting |  |  |  |  | -0.65 | 0.79 |  | Table 3, col Microsoft DiD, row Build Success Rate |
| T1 | C |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -1.34 | 4.23 |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | robustness |  |  |  |  | -0.66 | 0.78 |  | Table 9, col Microsoft DiD-P, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | robustness |  |  |  |  | 3.92 | 8.17 |  | Table 9, col Microsoft IV, row Build Success Rate |
| T1 | C |  | Approval Rate | Full sample |  | reference | ✓ |  | 0.6 | 0.17 |  |  |  | Table 4, col Dep ITT, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  |  |  | 3.78*** | 1.16 | *** | Table 4, col Dep ITT, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | robustness |  |  |  |  | 24.02** | 11.54 | ** | Table 4, col IV, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  |  |  | 9.88*** | 3.28 | *** | Table 4, col Weighted IV, row Approval Rate |
| T1 | C |  | Any Approver | Full sample |  | reference | ✓ |  | 0.37 | 0.48 |  |  |  | Table 4, col Dep ITT, row Any Approver? |
| T1 | T1 | C | Any Approver | Full sample |  | main | ✓ |  |  |  | 4.01** | 1.92 | ** | Table 4, col Dep ITT, row Any Approver? |
| T1 | T1 | C | Any Approver | Full sample |  | robustness |  |  |  |  | 17.83 | 13.7 |  | Table 4, col IV, row Any Approver? |
| T1 | T1 | C | Any Approver | Full sample |  | main | ✓ |  |  |  | 6.87* | 4.08 | * | Table 4, col Weighted IV, row Any Approver? |
| T1 | C |  | Comments Received | Full sample |  | reference | ✓ |  | 0.92 | 2.13 |  |  |  | Table 4, col Dep ITT, row # Comments Received |
| T1 | T1 | C | Comments Received | Full sample |  | main | ✓ |  |  |  | 11.98 | 9.93 |  | Table 4, col Dep ITT, row # Comments Received |
| T1 | T1 | C | Comments Received | Full sample |  | robustness |  |  |  |  | 120.34 | 73.55 |  | Table 4, col IV, row # Comments Received |
| T1 | T1 | C | Comments Received | Full sample |  | main | ✓ |  |  |  | 22.65 | 28.07 |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | C |  | Conflicts | Full sample |  | reference | ✓ |  | 0.02 | 0.07 |  |  |  | Table 4, col Dep ITT, row # Conﬂicts |
| T1 | T1 | C | Conflicts | Full sample |  | main | ✓ |  |  |  | -3.05 | 15.66 |  | Table 4, col Dep ITT, row # Conﬂicts |
| T1 | T1 | C | Conflicts | Full sample |  | robustness |  |  |  |  | -126.81 | 110.03 |  | Table 4, col IV, row # Conﬂicts |
| T1 | T1 | C | Conflicts | Full sample |  | main | ✓ |  |  |  | 7.52 | 50.16 |  | Table 4, col Weighted IV, row # Conﬂicts |
| T1 | C |  | Conflicts Per File | Full sample |  | reference | ✓ |  | 0.01 | 0.04 |  |  |  | Table 4, col Dep ITT, row # Conﬂicts Per File |
| T1 | T1 | C | Conflicts Per File | Full sample |  | main | ✓ |  |  |  | 1.65 | 6.8 |  | Table 4, col Dep ITT, row # Conﬂicts Per File |
| T1 | T1 | C | Conflicts Per File | Full sample |  | robustness |  |  |  |  | -31.40 | 44.92 |  | Table 4, col IV, row # Conﬂicts Per File |
| T1 | T1 | C | Conflicts Per File | Full sample |  | main | ✓ |  |  |  | -9.50 | 23.92 |  | Table 4, col Weighted IV, row # Conﬂicts Per File |
| T1 | C |  | Hours To PR Completion | Full sample |  | reference | ✓ |  | 21.84 | 48.55 |  |  |  | Table 4, col Dep ITT, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | Full sample |  | main | ✓ |  |  |  | 8.74 | 8.05 |  | Table 4, col Dep ITT, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | Full sample |  | robustness |  |  |  |  | 58.77 | 55.03 |  | Table 4, col IV, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | Full sample |  | main | ✓ |  |  |  | -7.02 | 25.27 |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | C |  | Pull Requests | Full sample | First 29 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | First 29 weeks | main | ✓ |  |  |  | 3.91 | 3.83 |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | C |  | Commits | Full sample | First 29 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Commits |
| T1 | T1 | C | Commits | Full sample | First 29 weeks | main | ✓ |  |  |  | 3.20 | 3.4 |  | Table 5, col Microsoft ITT, row Commits |
| T1 | C |  | Builds | Full sample | First 29 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Builds |
| T1 | T1 | C | Builds | Full sample | First 29 weeks | main | ✓ |  |  |  | 5.09 | 4.22 |  | Table 5, col Microsoft ITT, row Builds |
| T1 | C |  | Build Success Rate | Full sample | First 29 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample | First 29 weeks | main | ✓ |  |  |  | 0.33 | 1.38 |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | T1 | C | Pull Requests | Full sample | First 29 weeks | main | ✓ |  |  |  | 22.19 | 22.02 |  | Table 5, col Microsoft IV, row Pull Requests |
| T1 | T1 | C | Commits | Full sample | First 29 weeks | main | ✓ |  |  |  | 18.19 | 19.45 |  | Table 5, col Microsoft IV, row Commits |
| T1 | T1 | C | Builds | Full sample | First 29 weeks | main | ✓ |  |  |  | 28.89 | 24.27 |  | Table 5, col Microsoft IV, row Builds |
| T1 | T1 | C | Build Success Rate | Full sample | First 29 weeks | main | ✓ |  |  |  | 1.81 | 7.65 |  | Table 5, col Microsoft IV, row Build Success Rate |
| T1 | C |  | Pull Requests | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Short Term, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Short Term | main | ✓ |  |  |  | 2.16 | 2.45 |  | Table 6, col DiD Short Term, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Short Term | main | ✓ |  |  |  | 32.39* | 18.39 | * | Table 6, col WIV Short Term, row Pull Requests |
| T1 | C |  | Pull Requests | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Long Term, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Long Term | main | ✓ |  |  |  | 10.55*** | 3.35 | *** | Table 6, col DiD Long Term, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Long Term | main | ✓ |  |  |  | 31.51 | 22.17 |  | Table 6, col WIV Long Term, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample |  | supporting |  |  |  |  | 52.65*** | 9.46 | *** | Table 3, col Accenture DiD, row Pull Requests |
| T2 | T2 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 17.94 | 18.72 |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample |  | robustness |  |  |  |  | 22.54** | 9.35 | ** | Table 9, col Accenture DiD-P, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample |  | robustness |  |  |  |  | 15.97 | 21.26 |  | Table 9, col Accenture IV, row Pull Requests |
| T2 | T3 | T2 | Commits | Full sample |  | supporting |  |  |  |  | 12.85 | 11.62 |  | Table 3, col Accenture DiD, row Commits |
| T2 | T2 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T3 | T2 | Commits | Full sample |  | main | ✓ |  |  |  | -4.48 | 21.88 |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T3 | T2 | Commits | Full sample |  | robustness |  |  |  |  | -8.67 | 12.08 |  | Table 9, col Accenture DiD-P, row Commits |
| T2 | T3 | T2 | Commits | Full sample |  | robustness |  |  |  |  | -3.60 | 22.19 |  | Table 9, col Accenture IV, row Commits |
| T2 | T3 | T2 | Builds | Full sample |  | supporting |  |  |  |  | 39.66*** | 14.03 | *** | Table 3, col Accenture DiD, row Builds |
| T2 | T2 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Builds |
| T2 | T3 | T2 | Builds | Full sample |  | main | ✓ |  |  |  | 92.40*** | 26.78 | *** | Table 3, col Accenture W-IV, row Builds |
| T2 | T3 | T2 | Builds | Full sample |  | robustness |  |  |  |  | 13.70 | 12.1 |  | Table 9, col Accenture DiD-P, row Builds |
| T2 | T3 | T2 | Builds | Full sample |  | robustness |  |  |  |  | 96.05*** | 28.05 | *** | Table 9, col Accenture IV, row Builds |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | supporting |  |  |  |  | -20.72*** | 5.06 | *** | Table 3, col Accenture DiD, row Build Success Rate |
| T2 | T2 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -17.40** | 7.12 | ** | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | robustness |  |  |  |  | -19.59*** | 5.36 | *** | Table 9, col Accenture DiD-P, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | robustness |  |  |  |  | -18.10* | 9.55 | * | Table 9, col Accenture IV, row Build Success Rate |
| T2 | T2 |  | Pull Requests | Full sample | First 21 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample | First 21 weeks | main | ✓ |  |  |  | 9.41 | 9.65 |  | Table 5, col Accenture ITT, row Pull Requests |
| T2 | T2 |  | Commits | Full sample | First 21 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Commits |
| T2 | T3 | T2 | Commits | Full sample | First 21 weeks | main | ✓ |  |  |  | 1.65 | 11.54 |  | Table 5, col Accenture ITT, row Commits |
| T2 | T2 |  | Builds | Full sample | First 21 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Builds |
| T2 | T3 | T2 | Builds | Full sample | First 21 weeks | main | ✓ |  |  |  | 56.45*** | 13.79 | *** | Table 5, col Accenture ITT, row Builds |
| T2 | T2 |  | Build Success Rate | Full sample | First 21 weeks | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample | First 21 weeks | main | ✓ |  |  |  | -9.73* | 5.73 | * | Table 5, col Accenture ITT, row Build Success Rate |
| T2 | T3 | T2 | Pull Requests | Full sample | First 21 weeks | main | ✓ |  |  |  | 18.65 | 18.96 |  | Table 5, col Accenture IV, row Pull Requests |
| T2 | T3 | T2 | Commits | Full sample | First 21 weeks | main | ✓ |  |  |  | 3.28 | 22.86 |  | Table 5, col Accenture IV, row Commits |
| T2 | T3 | T2 | Builds | Full sample | First 21 weeks | main | ✓ |  |  |  | 111.90*** | 27.77 | *** | Table 5, col Accenture IV, row Builds |
| T2 | T3 | T2 | Build Success Rate | Full sample | First 21 weeks | main | ✓ |  |  |  | -17.24* | 10.09 | * | Table 5, col Accenture IV, row Build Success Rate |
| T3 | T5 | T4 | Pull Requests | Full sample |  | supporting |  |  |  |  | 1.70 | 2.47 |  | Table 3, col Anon. Comp. DiD, row Pull Requests |
| T3 | T4 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T5 | T4 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 54.03 | 42.63 |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T5 | T4 | Pull Requests | Full sample |  | robustness |  |  |  |  | 2.77 | 2.35 |  | Table 9, col Anon. Comp. DiD-P, row Pull Requests |
| T3 | T5 | T4 | Pull Requests | Full sample |  | robustness |  |  |  |  | 54.03 | 42.63 |  | Table 9, col Anon. Comp. IV, row Pull Requests |
| T4 | T6 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample |  | main | ✓ |  |  |  | -39.18 | 36.78 |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | T9 | T8 | Pull Requests | Full sample |  | supporting |  |  |  |  | 6.24*** | 1.72 | *** | Table 3, col Pooled DiD, row Pull Requests |
| T5 | T8 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Pull Requests |
| T5 | T9 | T8 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 26.08** | 10.3 | ** | Table 3, col Pooled W-IV, row Pull Requests |
| T5 | T9 | T8 | Pull Requests | Full sample |  | robustness |  |  |  |  | 5.23*** | 1.69 | *** | Table 9, col Pooled DiD-P, row Pull Requests |
| T5 | T9 | T8 | Pull Requests | Full sample |  | robustness |  |  |  |  | 18.73 | 15.1 |  | Table 9, col Pooled IV, row Pull Requests |
| T5 | T9 | T8 | Commits | Full sample |  | supporting |  |  |  |  | 7.25*** | 2.28 | *** | Table 3, col Pooled DiD, row Commits |
| T5 | T8 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Commits |
| T5 | T9 | T8 | Commits | Full sample |  | main | ✓ |  |  |  | 13.55 | 10.0 |  | Table 3, col Pooled W-IV, row Commits |
| T5 | T9 | T8 | Commits | Full sample |  | robustness |  |  |  |  | 5.82** | 2.41 | ** | Table 9, col Pooled DiD-P, row Commits |
| T5 | T9 | T8 | Commits | Full sample |  | robustness |  |  |  |  | 0.97 | 15.69 |  | Table 9, col Pooled IV, row Commits |
| T5 | T9 | T8 | Builds | Full sample |  | supporting |  |  |  |  | 8.23*** | 2.6 | *** | Table 3, col Pooled DiD, row Builds |
| T5 | T8 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Builds |
| T5 | T9 | T8 | Builds | Full sample |  | main | ✓ |  |  |  | 38.38*** | 12.55 | *** | Table 3, col Pooled W-IV, row Builds |
| T5 | T9 | T8 | Builds | Full sample |  | robustness |  |  |  |  | 7.56*** | 2.67 | *** | Table 9, col Pooled DiD-P, row Builds |
| T5 | T9 | T8 | Builds | Full sample |  | robustness |  |  |  |  | 49.66** | 19.55 | ** | Table 9, col Pooled IV, row Builds |
| T5 | T9 | T8 | Build Success Rate | Full sample |  | supporting |  |  |  |  | -1.13 | 0.78 |  | Table 3, col Pooled DiD, row Build Success Rate |
| T5 | T8 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T5 | T9 | T8 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -5.53 | 3.64 |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T5 | T9 | T8 | Build Success Rate | Full sample |  | robustness |  |  |  |  | -1.05 | 0.77 |  | Table 9, col Pooled DiD-P, row Build Success Rate |
| T5 | T9 | T8 | Build Success Rate | Full sample |  | robustness |  |  |  |  | -5.39 | 6.21 |  | Table 9, col Pooled IV, row Build Success Rate |
| T5 | T8 |  | Pull Requests | Full sample | Initial Phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Pull Requests |
| T5 | T9 | T8 | Pull Requests | Full sample | Initial Phase | main | ✓ |  |  |  | 4.66 | 3.56 |  | Table 5, col Pooled ITT, row Pull Requests |
| T5 | T9 | T8 | Pull Requests | Full sample | Initial Phase | main | ✓ |  |  |  | 20.16 | 14.37 |  | Table 5, col Pooled IV, row Pull Requests |

### Checks: 37 failing, 106 warnings

- **fail** `tasks[4].task_label` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `tasks[4].soc_major_group` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `tasks[4].task_structure` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `tasks[4].task_embodiment` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `tasks[4].knowledge_education` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `tasks[4].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `tasks[4].interdependence` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `tasks[4].resources_context` quote_not_found: quote not found in the PDF text (p. 1): "combined estimates across companies"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 5120 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.6 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 0.17 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.37 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 0.48 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.92 does not appear in its quote
- **fail** `tasks[0].results[28].stats:sd` number_not_in_quote: sd = 2.13 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 0.02 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 0.07 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 0.04 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 21.84 does not appear in its quote
- **fail** `tasks[0].results[40].stats:sd` number_not_in_quote: sd = 48.55 does not appear in its quote
- **fail** `tasks[0].results[23]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[27]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[31]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[35]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[39]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[43]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[52]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[53]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[54]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[55]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[58]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[61]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[28]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[29]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[30]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[31]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[4].results[22]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[0].effect:se` number_on_page_not_in_quote: se = 2.49 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 12.88 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 2.52 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 24.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 2.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 11.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 2.46 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 22.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 2.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 14.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 2.74 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 27.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 4.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.78 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 8.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 1.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 11.54 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 3.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 1.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 13.7 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 4.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 9.93 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 73.55 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 28.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 15.66 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 110.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 50.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 6.8 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 44.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 23.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 8.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 55.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 25.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 3.83 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 3.4 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 4.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 1.38 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 22.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 19.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 24.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 7.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 2.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 18.39 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 3.35 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 22.17 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].effect:se` number_on_page_not_in_quote: se = 9.46 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 18.72 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 9.35 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 21.26 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 11.62 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 21.88 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 12.08 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 22.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 14.03 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 26.78 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 12.1 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 28.05 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 5.06 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = 7.12 is on the cited page but not in the quote
- …
