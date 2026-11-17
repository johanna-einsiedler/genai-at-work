# Split extraction, a trial — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Four passes run 2026-11-17 05:29 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 141,970 input and 117,717 output tokens, about $1.70. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft Experiment | A randomized controlled trial among Microsoft software developers assessing the impact of GitHub Copilot on productivity and code quality. | Software developers at Microsoft | p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” |
| T2 | Accenture Experiment | A randomized controlled trial among Accenture software developers to evaluate GitHub Copilot. | Software developers at Accenture | p. 6 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” |
| T3 | Anonymous Company Experiment | A randomized staggered rollout experiment among software developers at an anonymous Fortune 100 electronics manufacturing company. | Software developers at Anonymous Company | p. 6 ✓ “The Anonymous Company experiment started in October 2023. It involved 3,054 developers who were all eventually invited to use Copilot.” |
| T4 | Pooled Analysis | An analysis pooling data from the Microsoft, Accenture, and Anonymous Company experiments. | Software developers across Microsoft, Accenture, and Anonymous Company | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T5 | First Accenture Experiment | An earlier experiment at Accenture that was abandoned due to layoffs, analyzed separately. | Software developers in Southeast Asia at Accenture not affected by layoffs | p. 32 ✓ “We do not discuss in detail in the main text another experiment conducted by Accenture in April 2023... subset to the 204 developers who were not let go for our analysis” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Microsoft Control | No initial access to GitHub Copilot (granted later) | Randomly assigned software developers at Microsoft |  |  | p. 5 ✓ “Control group participants did not receive any communication as part of the study, even when they were eventually allowed access.” |
| T1 | T1 |  |  | Microsoft Treatment | Access to and encouragement to use GitHub Copilot | Randomly assigned software developers at Microsoft |  |  | p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” |
| C2 | T2 | yes | no_ai_concurrent | Accenture Control | No access to GitHub Copilot for five months | Randomly assigned software developers at Accenture |  |  | p. 5 ✓ “the other group (the control group) did not have access for eight (Microsoft) or five (Accenture) months.” |
| T2 | T2 |  |  | Accenture Treatment | Access to GitHub Copilot, training, and nudges | Randomly assigned software developers at Accenture |  |  | p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” |
| C3 | T3 | yes | no_ai_concurrent | Anonymous Co Control | Later access to GitHub Copilot in the staggered rollout | Teams of software developers at Anonymous Company assigned to later access |  |  | p. 5 ✓ “access dates were randomized, with some teams gaining access six weeks before others.” |
| T3 | T3 |  |  | Anonymous Co Treatment | Earlier access to GitHub Copilot in the staggered rollout | Teams of software developers at Anonymous Company assigned to earlier access |  |  | p. 5 ✓ “access dates were randomized, with some teams gaining access six weeks before others.” |
| C4 | T4 | yes | no_ai_concurrent | Pooled Control | Control group conditions from all three experiments | Control group software developers across all three experiments |  |  | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T4 | T4 |  |  | Pooled Treatment | Treatment conditions (access to GitHub Copilot) from all three experiments | Treatment group software developers across all three experiments |  |  | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| C5 | T5 | yes | no_ai_concurrent | First Accenture Control | No access to GitHub Copilot (assumed until October 2023) | Randomly assigned software developers at Accenture not laid off |  |  | p. 32 ✓ “we lack adoption data for the control group until October ’23.” |
| T5 | T5 |  |  | First Accenture Treatment | Access to GitHub Copilot | Randomly assigned software developers at Accenture not laid off |  |  | p. 32 ✓ “we can thus subset to the 204 developers who were not let go for our analysis” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_PR | Pull Requests | Count | up | performance | output_count | productivity_time | worker | Observed via GitHub activity | p. 6 ✓ “A main outcome of interest is the number of “pull requests”.” |
| O_CM | Commits | Count | up | performance | output_count | productivity_time | worker | Observed via GitHub activity | p. 6 ✓ “Before submitting a pull request, a developer will work separately on her code, tracking smaller changes through “commits.”” |
| O_BU | Builds | Count | up | performance | output_count | productivity_time | worker | Observed via GitHub activity | p. 6 ✓ “Periodically, the developer will “build” the code they are working on, and we can observe whether it compiled successfully.” |
| O_BSR | Build Success Rate | Rate | up | performance | pass_rate | productivity_quality | worker | Observed via GitHub activity | p. 6 ✓ “Periodically, the developer will “build” the code they are working on, and we can observe whether it compiled successfully.” |
| O_AR | Approval Rate | Rate | up | performance | pass_rate | productivity_quality | output | Observed via GitHub PR reviews | p. 13 ✓ “From this, we construct an approval rate—the fraction of reviewers who approved a given PR” |
| O_AA | Any Approver? | Dummy | up | performance | pass_rate | productivity_quality | output | Observed via GitHub PR reviews | p. 13 ✓ “as well as a binary indicator of whether the PR received at least one approval.” |
| O_CR | # Comments Received | Count | down | performance | error_count | productivity_quality | output | Observed via GitHub PR reviews | p. 13 ✓ “We also observe the total number of comments a PR receives, which may reflect the level of controversy or the extent of revisions needed” |
| O_CF | # Conflicts | Count | down | performance | error_count | productivity_quality | output | Observed via GitHub PR data | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file, as a proxy for code modularity.” |
| O_CFF | # Conflicts Per File | Count | down | performance | error_count | productivity_quality | output | Observed via GitHub PR data | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file, as a proxy for code modularity.” |
| O_HPR | Hours To PR Completion | Hours | down | performance | duration | productivity_time | worker | Observed via GitHub timestamps | p. 13 ✓ “Finally, we measure the time elapsed between a PR’s initial submission and its eventual incorporation into the codebase.” |
| O_AD | Adoption of Copilot | Rate | up | behaviour |  | adoption_usage | worker | Observed usage data | p. 8 ✓ “We define the adoption period as the first time a developer uses GitHub Copilot and consider the developer as having adopted the tool” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_M_BAL_1 | T1 | T1 vs C | O_PR | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_M_BAL_2 | T1 | T1 vs C | O_CM | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_M_BAL_3 | T1 | T1 vs C | O_BU | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_M_BAL_4 | T1 | T1 vs C | O_BSR | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_M_EFF_1 | T1 | T1 vs C | O_PR | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_M_EFF_2 | T1 | T1 vs C | O_CM | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_M_EFF_3 | T1 | T1 vs C | O_BU | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_M_EFF_4 | T1 | T1 vs C | O_BSR | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_M_Q_1 | T1 | T1 vs C | O_AR | Full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Approval Rate, for Full sample | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E_M_Q_2 | T1 | T1 vs C | O_AA | Full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Any Approver?, for Full sample | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E_M_Q_3 | T1 | T1 vs C | O_CR | Full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on # Comments Received, for Full sample | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E_M_Q_4 | T1 | T1 vs C | O_CF | Full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on # Conflicts, for Full sample | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E_M_Q_5 | T1 | T1 vs C | O_CFF | Full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on # Conflicts Per File, for Full sample | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E_M_Q_6 | T1 | T1 vs C | O_HPR | Full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Hours To PR Completion, for Full sample | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E_M_ITT_1 | T1 | T1 vs C | O_PR | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_M_ITT_2 | T1 | T1 vs C | O_CM | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_M_ITT_3 | T1 | T1 vs C | O_BU | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_M_ITT_4 | T1 | T1 vs C | O_BSR | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_M_DYN_1 | T1 | T1 vs C | O_PR | Full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at Short Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_DYN_2 | T1 | T1 vs C | O_CM | Full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at Short Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_DYN_3 | T1 | T1 vs C | O_BU | Full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at Short Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_DYN_4 | T1 | T1 vs C | O_BSR | Full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at Short Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_DYN_5 | T1 | T1 vs C | O_PR | Full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at Long Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_DYN_6 | T1 | T1 vs C | O_CM | Full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at Long Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_DYN_7 | T1 | T1 vs C | O_BU | Full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at Long Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_DYN_8 | T1 | T1 vs C | O_BSR | Full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at Long Term | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E_M_ADOPT | T1 | T1 vs C | O_AD | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Adoption of Copilot, for Full sample | p. 8 ✓ “Figure 2 presents the cumulative adoption rates for the three experiments.” |
| E_M_SUB_PR_1 | T1 | T1 vs C | O_PR | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Short Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_PR_2 | T1 | T1 vs C | O_PR | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Long Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_PR_3 | T1 | T1 vs C | O_PR | Short vs Long Tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Short vs Long Tenure | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_PR_4 | T1 | T1 vs C | O_PR | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Junior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_PR_5 | T1 | T1 vs C | O_PR | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Senior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_PR_6 | T1 | T1 vs C | O_PR | Junior vs Senior Level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Junior vs Senior Level | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_PR_7 | T1 | T1 vs C | O_PR | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Low Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_PR_8 | T1 | T1 vs C | O_PR | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for High Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_PR_9 | T1 | T1 vs C | O_PR | Low vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Low vs High Pre-Productivity | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_PR_10 | T1 | T1 vs C | O_PR | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_PR_11 | T1 | T1 vs C | O_PR | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_PR_12 | T1 | T1 vs C | O_PR | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_PR_13 | T1 | T1 vs C | O_PR | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_PR_14 | T1 | T1 vs C | O_PR | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_PR_15 | T1 | T1 vs C | O_PR | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_PR_16 | T1 | T1 vs C | O_PR | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_PR_17 | T1 | T1 vs C | O_PR | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_1 | T1 | T1 vs C | O_CM | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Short Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_CM_2 | T1 | T1 vs C | O_CM | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Long Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_CM_3 | T1 | T1 vs C | O_CM | Short vs Long Tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Short vs Long Tenure | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_CM_4 | T1 | T1 vs C | O_CM | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Junior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_CM_5 | T1 | T1 vs C | O_CM | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Senior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_CM_6 | T1 | T1 vs C | O_CM | Junior vs Senior Level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Junior vs Senior Level | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_CM_7 | T1 | T1 vs C | O_CM | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Low Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_CM_8 | T1 | T1 vs C | O_CM | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for High Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_CM_9 | T1 | T1 vs C | O_CM | Low vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Low vs High Pre-Productivity | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_CM_10 | T1 | T1 vs C | O_CM | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_11 | T1 | T1 vs C | O_CM | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_12 | T1 | T1 vs C | O_CM | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_13 | T1 | T1 vs C | O_CM | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_14 | T1 | T1 vs C | O_CM | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_15 | T1 | T1 vs C | O_CM | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_16 | T1 | T1 vs C | O_CM | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_CM_17 | T1 | T1 vs C | O_CM | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_1 | T1 | T1 vs C | O_BU | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Short Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BU_2 | T1 | T1 vs C | O_BU | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Long Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BU_3 | T1 | T1 vs C | O_BU | Short vs Long Tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Short vs Long Tenure | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_BU_4 | T1 | T1 vs C | O_BU | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Junior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BU_5 | T1 | T1 vs C | O_BU | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Senior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BU_6 | T1 | T1 vs C | O_BU | Junior vs Senior Level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Junior vs Senior Level | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_BU_7 | T1 | T1 vs C | O_BU | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Low Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BU_8 | T1 | T1 vs C | O_BU | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for High Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BU_9 | T1 | T1 vs C | O_BU | Low vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Low vs High Pre-Productivity | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_BU_10 | T1 | T1 vs C | O_BU | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_11 | T1 | T1 vs C | O_BU | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_12 | T1 | T1 vs C | O_BU | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_13 | T1 | T1 vs C | O_BU | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_14 | T1 | T1 vs C | O_BU | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_15 | T1 | T1 vs C | O_BU | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_16 | T1 | T1 vs C | O_BU | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BU_17 | T1 | T1 vs C | O_BU | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_1 | T1 | T1 vs C | O_BSR | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Short Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BSR_2 | T1 | T1 vs C | O_BSR | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Long Tenure | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BSR_3 | T1 | T1 vs C | O_BSR | Short vs Long Tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Short vs Long Tenure | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_BSR_4 | T1 | T1 vs C | O_BSR | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Junior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BSR_5 | T1 | T1 vs C | O_BSR | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Senior Level | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BSR_6 | T1 | T1 vs C | O_BSR | Junior vs Senior Level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Junior vs Senior Level | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_BSR_7 | T1 | T1 vs C | O_BSR | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Low Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BSR_8 | T1 | T1 vs C | O_BSR | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for High Pre-Productivity | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E_M_SUB_BSR_9 | T1 | T1 vs C | O_BSR | Low vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Low vs High Pre-Productivity | p. 18 ✓ “the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E_M_SUB_BSR_10 | T1 | T1 vs C | O_BSR | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_11 | T1 | T1 vs C | O_BSR | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_12 | T1 | T1 vs C | O_BSR | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_13 | T1 | T1 vs C | O_BSR | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_14 | T1 | T1 vs C | O_BSR | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q1 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_15 | T1 | T1 vs C | O_BSR | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q2 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_16 | T1 | T1 vs C | O_BSR | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q3 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_M_SUB_BSR_17 | T1 | T1 vs C | O_BSR | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q4 | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12 in the Appendix.” |
| E_A_BAL_1 | T2 | T2 vs C2 | O_PR | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Pull Requests, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_A_BAL_2 | T2 | T2 vs C2 | O_CM | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Commits, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_A_BAL_3 | T2 | T2 vs C2 | O_BU | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Builds, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_A_BAL_4 | T2 | T2 vs C2 | O_BSR | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Build Success Rate, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_A_EFF_1 | T2 | T2 vs C2 | O_PR | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Pull Requests, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_A_EFF_2 | T2 | T2 vs C2 | O_CM | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Commits, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_A_EFF_3 | T2 | T2 vs C2 | O_BU | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Builds, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_A_EFF_4 | T2 | T2 vs C2 | O_BSR | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Build Success Rate, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_A_ITT_1 | T2 | T2 vs C2 | O_PR | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Pull Requests, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_A_ITT_2 | T2 | T2 vs C2 | O_CM | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Commits, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_A_ITT_3 | T2 | T2 vs C2 | O_BU | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Builds, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_A_ITT_4 | T2 | T2 vs C2 | O_BSR | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Build Success Rate, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_A_ADOPT | T2 | T2 vs C2 | O_AD | Full sample |  | ai_vs_no_ai |  | Figure 2 | In Accenture Experiment, Accenture Treatment versus Accenture Control on Adoption of Copilot, for Full sample | p. 8 ✓ “Figure 2 presents the cumulative adoption rates for the three experiments.” |
| E_AN_BAL_1 | T3 | T3 vs C3 | O_PR | Full sample | pre-treatment | ai_vs_no_ai |  | Table 2 | In Anonymous Company Experiment, Anonymous Co Treatment versus Anonymous Co Control on Pull Requests, for Full sample, at pre-treatment | p. 8 ✓ “Table 2 shows summary statistics for the treatment and control groups across all three experiments, as well as balance tests for the key outcome variables.” |
| E_AN_EFF_1 | T3 | T3 vs C3 | O_PR | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Anonymous Company Experiment, Anonymous Co Treatment versus Anonymous Co Control on Pull Requests, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_P_EFF_1 | T4 | T4 vs C4 | O_PR | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_P_EFF_2 | T4 | T4 vs C4 | O_CM | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_P_EFF_3 | T4 | T4 vs C4 | O_BU | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_P_EFF_4 | T4 | T4 vs C4 | O_BSR | Full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Build Success Rate, for Full sample | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E_P_ITT_1 | T4 | T4 vs C4 | O_PR | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_P_ITT_2 | T4 | T4 vs C4 | O_CM | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_P_ITT_3 | T4 | T4 vs C4 | O_BU | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_P_ITT_4 | T4 | T4 vs C4 | O_BSR | Full sample | early phase | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Build Success Rate, for Full sample, at early phase | p. 25 ✓ “We restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment. We report the effects... in Table 5.” |
| E_A1_BAL_1 | T5 | T5 vs C5 | O_PR | Full sample | pre-treatment | ai_vs_no_ai |  | Table 7 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Pull Requests, for Full sample, at pre-treatment | p. 32 ✓ “Table 7 confirms that after this subsetting, treatment and control are still balanced.” |
| E_A1_BAL_2 | T5 | T5 vs C5 | O_CM | Full sample | pre-treatment | ai_vs_no_ai |  | Table 7 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Commits, for Full sample, at pre-treatment | p. 32 ✓ “Table 7 confirms that after this subsetting, treatment and control are still balanced.” |
| E_A1_BAL_3 | T5 | T5 vs C5 | O_BU | Full sample | pre-treatment | ai_vs_no_ai |  | Table 7 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Builds, for Full sample, at pre-treatment | p. 32 ✓ “Table 7 confirms that after this subsetting, treatment and control are still balanced.” |
| E_A1_BAL_4 | T5 | T5 vs C5 | O_BSR | Full sample | pre-treatment | ai_vs_no_ai |  | Table 7 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Build Success Rate, for Full sample, at pre-treatment | p. 32 ✓ “Table 7 confirms that after this subsetting, treatment and control are still balanced.” |
| E_A1_EFF_1 | T5 | T5 vs C5 | O_PR | Full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Pull Requests, for Full sample | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E_A1_EFF_2 | T5 | T5 vs C5 | O_CM | Full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Commits, for Full sample | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E_A1_EFF_3 | T5 | T5 vs C5 | O_BU | Full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Builds, for Full sample | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E_A1_EFF_4 | T5 | T5 vs C5 | O_BSR | Full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Build Success Rate, for Full sample | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E_A1_ADOPT | T5 | T5 vs C5 | O_AD | Full sample |  | ai_vs_no_ai |  | Figure 8 | In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Adoption of Copilot, for Full sample | p. 32 ✓ “nobody in the Control group adopts Copilot until October ’23, yielding the adoption path in Figure 8.” |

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

*Notes:* Notes: This table contrasts the three field experiments on timing, scale, encouragement methods, assignment structure, and overall experimental design. Sample periods are longer than experiment periods as we continue to observe outcomes after everyone gains access to Copilot.

### Table 2 (p. 7) — Balance Table

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Microsoft**

**Panel A: Microsoft**
|  | Mean | SD | Mean | SD | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.86 | 1.49 | 0.87 | 1.50 | 0.01 | 0.88 |
| Commits | 9.43 | 14.86 | 9.36 | 14.80 | -0.07 | 0.94 |
| Builds | 7.76 | 12.99 | 7.67 | 12.73 | -0.09 | 0.91 |
| Build Success Rate | 0.72 | 0.30 | 0.75 | 0.29 | 0.02 | 0.33 |
| Short Tenure | 0.48 | 0.50 | 0.52 | 0.50 | 0.04 | 0.23 |
| Junior Level | 0.55 | 0.50 | 0.61 | 0.49 | 0.06 | 0.03** |

**Panel Panel B: Accenture**

**Panel B: Accenture**
|  | Mean | SD | Mean | SD | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.13 | 0.47 | 0.14 | 0.47 | 0.00 | 0.85 |
| Commits | 2.56 | 6.00 | 3.64 | 7.25 | 1.08 | 0.01** |
| Builds | 0.96 | 2.54 | 1.10 | 2.68 | 0.14 | 0.38 |
| Build Success Rate | 0.51 | 0.37 | 0.54 | 0.38 | 0.03 | 0.40 |

**Panel Panel C: Anonymous**

**Panel C: Anonymous**
|  | Mean | SD | Mean | SD | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.73 | 1.23 | 0.73 | 1.19 | -0.00 | 0.99 |

*Notes:* Notes: This table presents a comparison of pre-experimental outcomes in control and treatment groups across experiments. For each measure, we present its mean and standard deviation in the control group and in the treatment group. We also show the mean difference across these groups and the p-value associated with an underlying test of a difference in means. We do not present other outcome measures in Panel C because we do not have access to these data. The p-values for the differences are calculated using standard errors clustered at the level of treatment assignment, which varies across experiments (Microsoft: mixed team-level and individual assignment; Accenture: individual assignment; Anonymous Company: team-level assignment.) *10%, **5%, ***1%

### Table 3 (p. 12) — Experiment-by-Experiment Results

Cells found on the page: 52/52 (table_cells).

| Outcome | DiD | W-IV | DiD | W-IV | DiD | W-IV | DiD | W-IV |
|---|---|---|---|---|---|---|---|---|
| Pull Requests | 7.63*** | 27.38** | 52.65*** | 17.94 | 1.70 | 54.03 | 6.24*** | 26.08** |
| Pull Requests (SE) | (2.49) | (12.88) | (9.46) | (18.72) | (2.47) | (42.63) | (1.72) | (10.3) |
| Commits | 7.03*** | 18.32 | 12.85 | -4.48 | - | - | 7.25*** | 13.55 |
| Commits (SE) | (2.32) | (11.25) | (11.62) | (21.88) | - | - | (2.28) | (10.0) |
| Builds | 7.11*** | 23.19 | 39.66*** | 92.40*** | - | - | 8.23*** | 38.38*** |
| Builds (SE) | (2.65) | (14.20) | (14.03) | (26.78) | - | - | (2.6) | (12.55) |
| Build Success Rate | -0.65 | -1.34 | -20.72*** | -17.40** | - | - | -1.13 | -5.53 |
| Build Success Rate (SE) | (0.79) | (4.23) | (5.06) | (7.12) | - | - | (0.78) | (3.64) |

*Notes:* Notes: This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures. Each entry corresponds to an estimate of β in Equation (1) expressed as a percentage of the control mean. DiD estimates instrument adoption Dit with itself. W-IV estimates instrument Dit with experimental assignment Zit and weight by differences in adoption status across treatment and control (see main text). Standard errors are clustered at the level of treatment assignment, which varies across experiments (Microsoft: mixed team-level and individual assignment; Accenture: individual assignment; Anonymous Company: team-level assignment.) “Pooled” is the precision-weighted average of the other three estimates. We combine the estimates in this way instead of running a pooled regression because of the different experiment designs – the staggered rollout at Anonymous Company cannot be easily combined with the treatment/control split at the other two. *10%, **5%, ***1%

### Table 4 (p. 14) — Impact on Quality Measures at Microsoft.

Cells found on the page: 48/48 (table_cells).

| Outcome | Mean Dep | ITT | IV | Weighted IV |
|---|---|---|---|---|
| Approval Rate | 0.60 | 3.78*** | 24.02** | 9.88*** |
| Approval Rate (SE) | (0.17) | (1.16) | (11.54) | (3.28) |
| Any Approver? | 0.37 | 4.01** | 17.83 | 6.87* |
| Any Approver? (SE) | (0.48) | (1.92) | (13.70) | (4.08) |
| # Comments Received | 0.92 | 11.98 | 120.34 | 22.65 |
| # Comments Received (SE) | (2.13) | (9.93) | (73.55) | (28.07) |
| # Conflicts | 0.02 | -3.05 | -126.81 | 7.52 |
| # Conflicts (SE) | (0.07) | (15.66) | (110.03) | (50.16) |
| # Conflicts Per File | 0.01 | 1.65 | -31.40 | -9.50 |
| # Conflicts Per File (SE) | (0.04) | (6.80) | (44.92) | (23.92) |
| Hours To PR Completion | 21.84 | 8.74 | 58.77 | -7.02 |
| Hours To PR Completion (SE) | (48.55) | (8.05) | (55.03) | (25.27) |

*Notes:* Notes: This table investigates the effects of GitHub Copilot adoption on various measures of code quality . All quality measures are first computed PR-by-PR, and then averaged across all PRs in a developer-week; if there are no PRs in a given week, the outcome is set to missing. Approval Rate refers to the total number of approvers divided by the total number of reviewers for a pull request. Any Approver? is a dummy that is one if and only if there was at least one approver for a pull request. The # Comments Received refers to the total number of comments that a PR received. The # Conflicts refers to the number of merge conflicts, and # Conflicts Per File divides by the number of files touched to correct for a potential change in the scope of PRs. Hours to PR Completion measures how long it takes between a PR being posted and it being merged to the code base. All effects come from linear regressions, but are expressed as % of the pre-treatment mean. *10%, **5%, ***1%

### Table 5 (p. 25) — ITT Estimates of Effect of Copilot.

Cells found on the page: 48/48 (table_cells).

| Outcome | ITT | IV | ITT | IV | ITT | IV |
|---|---|---|---|---|---|---|
| Pull Requests | 3.91 | 22.19 | 9.41 | 18.65 | 4.66 | 20.16 |
| Pull Requests (SE) | (3.83) | (22.02) | (9.65) | (18.96) | (3.56) | (14.37) |
| Commits | 3.20 | 18.19 | 1.65 | 3.28 | 3.08 | 11.93 |
| Commits (SE) | (3.40) | (19.45) | (11.54) | (22.86) | (3.26) | (14.81) |
| Builds | 5.09 | 28.89 | 56.45*** | 111.90*** | 9.49** | 64.84*** |
| Builds (SE) | (4.22) | (24.27) | (13.79) | (27.77) | (4.04) | (18.27) |
| Build Success Rate | 0.33 | 1.81 | -9.73* | -17.24* | -0.22 | -5.14 |
| Build Success Rate (SE) | (1.38) | (7.65) | (5.73) | (10.09) | (1.34) | (6.1) |

*Notes:* Notes: We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments, cutting the sample just before the Control group adopts Copilot. With the exception of builds at Accenture, we find no statistically significant effect of being assigned to the treatment group on outcomes. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

### Table 6 (p. 27) — Dynamic Treatment Effects

Cells found on the page: 32/32 (table_cells).

| Outcome | Short Term | Long Term | Short Term | Long Term |
|---|---|---|---|---|
| Pull Requests | 2.16 | 10.55*** | 32.39* | 31.51 |
| Pull Requests (SE) | (2.45) | (3.35) | (18.39) | (22.17) |
| Commits | 4.24* | 7.13** | 29.33 | 14.83 |
| Commits (SE) | (2.37) | (3.24) | (18.41) | (19.41) |
| Builds | 4.43* | 7.46** | 36.21 | 19.55 |
| Builds (SE) | (2.57) | (3.62) | (22.21) | (23.58) |
| Build Success Rate | -1.17 | -1.52 | -5.47 | 1.39 |
| Build Success Rate (SE) | (0.81) | (0.97) | (7.73) | (6.57) |

*Notes:* Notes: We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months (“Short Term”) or has used GitHub Copilot for at least three months already (“Long Term”). While DiD estimates suggest the treatment effect may be growing over time, our experimental (weighted IV) estimates are underpowered to confirm this using experimental variation. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

### Table 7 (p. 32) — Balance Table for First Accenture Experiment

Cells found on the page: 24/24 (table_cells).

|  | Mean | Std. Dev | Mean | Std. Dev | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.08 | 0.26 | 0.09 | 0.29 | 0.02 | 0.38 |
| Commits | 6.28 | 11.24 | 5.28 | 10.09 | -1.00 | 0.30 |
| Builds | 5.32 | 10.32 | 5.23 | 10.52 | -0.09 | 0.93 |
| Build Success Rate | 0.49 | 0.33 | 0.50 | 0.33 | 0.01 | 0.60 |

*Notes:* Notes: This table presents a comparison of pre-experimental outcomes in control and treatment groups in the first Accenture experiment. For each measure, we present its mean and standard deviation in the control group and in the treatment group. We also show the mean difference across these groups and the p-value associated with an underlying test of differences in means. The p-values for the differences are calculated using standard errors clustered at the level of treatment assignment.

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

*Notes:* Notes: This table provides estimates of the effect of GitHub Copilot adoption on the number of Pull Requests, Commits, Builds, and Build Success Rates in the first Accenture experiment. Standard errors are clustered at the developer level. The estimates presented in this table are potentially conservative because they require imputing that nobody in the Control group adopts Copilot until October 2023.)

### Table 9 (p. 35) — Alternative Specifications for Experimental Results

Cells found on the page: 60/60 (table_cells).

| Outcome | DiD | DiD-P | IV | W-IV | DiD | DiD-P | IV | W-IV | DiD | DiD-P | IV | WIV | DiD | DiD-P | IV | W-IV |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pull Requests | 7.63*** | 6.81*** | 10.53 | 27.38** | 52.65*** | 22.54** | 15.97 | 17.94 | 1.70 | 2.77 | 54.03 | 54.03 | 6.24*** | 5.23*** | 18.73 | 26.08** |
| Pull Requests (SE) | (2.49) | (2.52) | (24.82) | (12.88) | (9.46) | (9.35) | (21.26) | (18.72) | (2.47) | (2.35) | (42.63) | (42.63) | (1.72) | (1.69) | (15.1) | (10.3) |
| Commits | 7.03*** | 6.42*** | 5.54 | 18.32 | 12.85 | -8.67 | -3.60 | -4.48 | - | - | - | - | 7.25*** | 5.82** | 0.97 | 13.55 |
| Commits (SE) | (2.32) | (2.46) | (22.20) | (11.25) | (11.62) | (12.08) | (22.19) | (21.88) | - | - | - | - | (2.28) | (2.41) | (15.69) | (10.0) |
| Builds | 7.11*** | 7.25*** | 5.87 | 23.19 | 39.66*** | 13.70 | 96.05*** | 92.40*** | - | - | - | - | 8.23*** | 7.56*** | 49.66** | 38.38*** |
| Builds (SE) | (2.65) | (2.74) | (27.25) | (14.20) | (14.03) | (12.10) | (28.05) | (26.78) | - | - | - | - | (2.6) | (2.67) | (19.55) | (12.55) |
| Build Success Rate | -0.65 | -0.66 | 3.92 | -1.34 | -20.72*** | -19.59*** | -18.10* | -17.40** | - | - | - | - | -1.13 | -1.05 | -5.39 | -5.53 |
| Build Success Rate (SE) | (0.79) | (0.78) | (8.17) | (4.23) | (5.06) | (5.36) | (9.55) | (7.12) | - | - | - | - | (0.78) | (0.77) | (6.21) | (3.64) |

*Notes:* Notes:This table builds on Table 3 by reporting the results of additional specifications. Each entry can be interpreted as an estimate of the percentage effect of adoption of GitHub Copilot. DiD is like in Table 3, DiD-P is like DiD but runs a Poisson model and then reports 100*(exp(b) 1)), IV is like W-IV in Table 3 but without weighting the regression by adoption differences, W-IV is like in Table 3.

### Figure 1 (p. 7) — Distribution of Pull Requests (Conditional on Above Zero)

Bar charts depicting the distribution of pull requests in the three experiments, with percentages indicating proportion above zero.

| label | value |
|---|---|
| Microsoft | 37.09% > 0 |
| Accenture | 12.90% > 0 |
| Anonymous | 34.01% > 0 |

Numbers found on the page: 3/3.

### Figure 2 (p. 9) — Cumulative Adoption Rates

Line graphs displaying cumulative adoption rates over time for treatment and control groups across the three experiments.

### Figure 3 (p. 16) — Heterogeneity of Adoption of Copilot

Line graphs exploring heterogeneous adoption patterns across developer tenure, level, and pre-period productivity.

### Figure 4 (p. 17) — Heterogeneity of Usage of Copilot

Event studies detailing the extensive margin of continued Copilot usage months after adoption, split by tenure, level, and pre-productivity.

### Figure 5 (p. 17) — Heterogeneity of Fraction of Suggestions Accepted

Bar chart comparing the fraction of Copilot suggestions accepted based on tenure, level, and pre-productivity.

### Figure 6 (p. 18) — Heterogeneity of Copilot Effect (Weighted IV)

Dot-and-whisker plots showing weighted IV estimates of Copilot's effect on productivity broken down by tenure, level, and pre-productivity.

### Figure 7 (p. 26) — Heterogeneity of Copilot Effect (ITT)

Dot-and-whisker plots providing ITT estimates of Copilot's effect on productivity broken out by tenure, level, and pre-productivity.

### Figure 8 (p. 33) — Cumulative Adoption Rates for First Accenture Experiment

Line graph showing the cumulative adoption over time in the first Accenture experiment, assuming control group does not adopt until October.

### Figure 9 (p. 34) — E-mail Sent to Participants in the Microsoft Experiment

Screenshot of an email sent to participants; no printed numbers estimating an effect.

### Figure 10 (p. 36) — Heterogeneity of Effect of Copilot (Unweighted IV)

Dot-and-whisker plots of unweighted IV estimates of Copilot's effect split by tenure, level, and pre-experiment productivity.

### Figure 11 (p. 37) — Regression Weights

Line graphs displaying the weights used in the W-IV estimates over time.

### Figure 12 (p. 38) — Heterogeneity of Copilot Effect based on Quantiles

Dot-and-whisker plots of weighted IV estimates of Copilot's effect, grouping developers into quartiles of tenure and pre-productivity.

### Numbers stated in the text

- p. 1 ✓ “Though each experiment is noisy and results vary across experiments, when data is combined (SE: 10.3%) in completed tasks among developers using the AI tool.” — Productivity increase in completed tasks
- p. 2 ✓ “Eloundou et al. (2024) estimate that generative AI can perform tasks associated with over 80% of U.S. jobs, with particularly high task coverage in occupations requiring advanced degrees.” — Potential impact of generative AI on jobs
- p. 2 ✓ “These experiments randomly assigned access to Copilot, a coding assistant developed by GitHub in collaboration with OpenAI, to just under five thousand software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company (henceforth Anonymous Company).” — Sample size and setting of the experiments
- p. 2 ✓ “These experiments lasted two to eight months, after which all groups were granted access to Copilot.” — Duration of the experiments
- p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” — Effect of coding assistant on completed tasks
- p. 2 ✓ “When we look at outcomes of secondary interest, our results support this interpretation, with a 13.55% (SE: 10.0%) increase in the number of code updates (commits) and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” — Effect on commits and compiled code
- p. 3 ✓ “In a lab-in-the-field experiment on consultants employed by Boston Consulting Group, Dell’Acqua et al. (2023) finds that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12%–25%.” — Productivity increase in consulting tasks from generative AI
- p. 3 ✓ “For instance, Brynjolfsson, Li, and Raymond (2025) finds that an AI-based conversational assistant increases the productivity of customer chat support agents by 14%.” — Productivity increase for customer chat support agents
- p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” — Sample size and start date for the Microsoft experiment
- p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” — Treatment assignment rate in the Microsoft experiment
- p. 5 ✓ “In particular, 616 developers were randomized individually , and 1,130 developers were randomized at the team level, with an average team size of 6.2.” — Randomization levels and team size in the Microsoft experiment
- p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” — Randomization level, sample size, and treatment assignment rate at Accenture
- p. 6 ✓ “It involved 3,054 developers who were all eventually invited to use Copilot.” — Sample size for the Anonymous Company experiment
- p. 8 ✓ “In Panel (a), we observe that during the first two weeks of the Microsoft experiment, only 8.5 % of the treated group signed up for GitHub Copilot.” — Initial adoption rate in the Microsoft experiment
- p. 8 ✓ “These additional emails increased the take-up rate to 42.5% within two weeks.” — Adoption rate increase after reminder emails
- p. 8 ✓ “As discussed before, the initial compliance in the control group was not perfect because a few control group developers (0.5%) required access to Copilot to work on related products.” — Control group compliance in the Microsoft experiment
- p. 8 ✓ “However, even in January 2024, adoption in the control group (64.0%) still remained below that in the treated group (75.6%), thus providing (limited) long-run variation in adoption generated by the experiment.” — Long-run adoption rates in control and treatment groups
- p. 9 ✓ “By April 2024, the treated group’s adoption rate was 69.4%, while the control group’s adoption rate was 24.4%.” — Adoption rates in Accenture treated and control groups by April 2024
- p. 10 ✓ “rate is signiﬁcantly below 100% in all three experiments, with around 30-40% of the developers not even trying the product” — Non-adoption rate across the three experiments
- p. 12 ✓ “While standard errors are consistently large and the effect sizes differ across the three different companies, we find evidence of productivity-enhancing effects of GitHub Copilot: on average, the number of weekly pull requests made by developers increases by 26.08% (SE: 10.3%), the number of weekly commits increases by 13.55% (SE: 10.0%), and” — Effect of Copilot on pull requests and commits
- p. 13 ✓ “the number of weekly builds increases by 38.38% (SE: 12.55%).” — Effect of Copilot on weekly builds
- p. 13 ✓ “We also discuss an additional experiment run at Accenture that was abandoned due to a large layoff affecting 42% of participants, resulting in a lack of data on Copilot usage and hence adoption status.” — Layoff impact on the abandoned Accenture experiment
- p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we find a negative and statistically insignificant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” — Effect on pull requests in the abandoned Accenture experiment
- p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically significant.” — Effect on commits and builds in the abandoned Accenture experiment
- p. 13 ✓ “The preferred combined estimate does not change much when we include this second Accenture experiment: the number of pull requests made by developers increases by 21.34% (SE: 9.92%), the number of commits increases by 15.39% (SE: 9.69%), and the number of builds increases by 37.03% (SE: 12.22%).” — Combined estimates including the abandoned Accenture experiment
- p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%, suggesting that the code produced after adoption of Copilot is more likely to be merged into the main codebase, a positive signal of quality .” — Effect on approval rate of pull requests
- p. 19 ✓ “likely to adopt Copilot by the end of our sample period (81.6% vs 72.1%), consistent with prior research suggesting that younger workers (who naturally have lower tenure on average) are more likely to adopt new technologies (Meyer 2011).” — Adoption rate by short-tenure versus long-tenure developers
- p. 19 ✓ “The same effect is at play for junior developers, who are 4.7pp (SE: 2.2pp) more likely to adopt (79.2% vs. 74.4%), though the adoption difference is slightly smaller in this dimension.” — Adoption rate for junior developers
- p. 19 ✓ “Finally , Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” — Suggestion acceptance rate for higher-tenure developers
- p. 19 ✓ “When comparing junior to senior developers, this difference in acceptance rates is much smaller at 1.8% (or 0.5pp), though it goes in the same direction as senior developers being less likely to accept AI suggestions.” — Difference in suggestion acceptance between junior and senior developers
- p. 19 ✓ “While our estimates are noisy and not statistically significant at conventional levels, the pattern persists across all three main outcome measures: short-tenure developers increase their output by 27% to 39% while long-tenure developers experience smaller gains of 8% to 13%.” — Productivity increase by tenure
- p. 19 ✓ “Still, there is no difference in usage conditional on adoption between junior and senior developers in Figure 4(b), and we see in Figure 6(b) that junior developers increase their output by 21% to 40% while senior developers have more marginal gains of 7% to 16%.” — Productivity increase by developer seniority
- p. 20 ✓ “To summarize, we find that usage of a generative AI code suggestion tool increases software developer productivity by 26.08% (SE: 10.3%).” — Overall effect of generative AI on productivity
- p. 20 ✓ “We note that this estimate is substantially smaller than the 58% decrease Peng et al. (2023) find for the time to complete a software engineering task in the lab.” — Comparison to lab experiment results
- p. 24 ✓ “In the original sample of the dataset, we have 1,746 individuals.” — Initial sample size for Microsoft experiment
- p. 24 ✓ “We kept only software developers, which leaves us with 1,538, and we dropped people who switched organizations, leaving us 1,522.” — Data cleaning sample sizes for Microsoft experiment
- p. 24 ✓ “Finally , we dropped one individual who adopted Copilot before the experiment started, with a final sample of 1,521.” — Final sample size for Microsoft experiment
- p. 24 ✓ “We start with the original dataset containing 369 individuals.” — Initial sample size for Accenture experiment
- p. 24 ✓ “After dropping individuals with no outcome measures, we are left with 320.” — Intermediate sample size for Accenture experiment
- p. 24 ✓ “After further dropping individuals who left the company , we are left with a final sample of 316.” — Final sample size for Accenture experiment
- p. 24 ✓ “The original sample has 3,054 individuals.” — Initial sample size for Anonymous Company experiment
- p. 24 ✓ “We drop individuals who have shown/adopted before they were given access, and are left with a final sample of 3,030 individuals.” — Final sample size for Anonymous Company experiment
- p. 25 ✓ “In particular, we restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment.” — Timeframes for ITT analysis
- p. 25 ✓ “at Microsoft, only 44.2% of developers adopted Copilot in the first 29 weeks (and this is with adoption significantly accelerating towards the end of this period).” — Adoption rate in the Microsoft ITT sample
- p. 25 ✓ “At Accenture, adoption was only slightly higher at 61.7% by the end of the initial phase.” — Adoption rate in the Accenture ITT sample
- p. 32 ✓ “This experiment was abandoned by the company after Accenture laid off 19,000 employees that same month (cnn.com), including 42% of the developers participating in this experiment.” — Layoffs affecting the first Accenture experiment
- p. 32 ✓ “Still, this attrition was balanced across treatment and control, and we can thus subset to the 204 developers who were not let go for our analysis; indeed, Table 7 confirms that after this subsetting, treatment and control are still balanced.” — Sample size after layoffs in first Accenture experiment
- p. 32 ✓ “We find a negative point estimate of -39.18% (SE: 36.78%) on the number of tasks completed.” — Effect on completed tasks in first Accenture experiment
- p. 32 ✓ “Still, this estimate has a high degree of statistical uncertainty , and we note that the estimates for the number of commits 43.04% (SE: 43.04%) and builds 12.33% (SE: 53.60%) are both positive, although not statistically significant.” — Effect on commits and builds in first Accenture experiment

## c. The estimates mapped to the estimands

### E_M_BAL_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_bal_1 | main | Table 2, panel Panel A: Microsoft, col Difference, row Pull Requests | Difference in means |  | 0.86 | 1.49 |  | 0.87 | 1.5 |  | 0.01 | 0.01 | mean_difference |  |  |  | 0.88 | 0.88 |  | treatment assignment | p. 7 ✓ “Pull Requests \| 0.86 \| 1.49 \| 0.87 \| 1.50 \| 0.01 \| 0.88” |  |

*Why est_m_bal_1 is the main estimate:* Main balance table specification.

### E_M_BAL_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_bal_2 | main | Table 2, panel Panel A: Microsoft, col Difference, row Commits | Difference in means |  | 9.43 | 14.86 |  | 9.36 | 14.8 |  | -0.07 | -0.07 | mean_difference |  |  |  | 0.94 | 0.94 |  | treatment assignment | p. 7 ✓ “Commits \| 9.43 \| 14.86 \| 9.36 \| 14.80 \| -0.07 \| 0.94” |  |

*Why est_m_bal_2 is the main estimate:* Main balance table specification.

### E_M_BAL_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_bal_3 | main | Table 2, panel Panel A: Microsoft, col Difference, row Builds | Difference in means |  | 7.76 | 12.99 |  | 7.67 | 12.73 |  | -0.09 | -0.09 | mean_difference |  |  |  | 0.91 | 0.91 |  | treatment assignment | p. 7 ✓ “Builds \| 7.76 \| 12.99 \| 7.67 \| 12.73 \| -0.09 \| 0.91” |  |

*Why est_m_bal_3 is the main estimate:* Main balance table specification.

### E_M_BAL_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_bal_4 | main | Table 2, panel Panel A: Microsoft, col Difference, row Build Success Rate | Difference in means |  | 0.72 | 0.3 |  | 0.75 | 0.29 |  | 0.02 | 0.02 | mean_difference |  |  |  | 0.33 | 0.33 |  | treatment assignment | p. 7 ✓ “Build Success Rate \| 0.72 \| 0.30 \| 0.75 \| 0.29 \| 0.02 \| 0.33” |  |

*Why est_m_bal_4 is the main estimate:* Main balance table specification.

### E_M_EFF_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_eff_1_main | main | Table 3, col Microsoft W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 27.38** | 27.38 | percent_change | percent | 12.88 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38**” |  |
| est_m_eff_1_did | supporting | Table 3, col Microsoft DiD, row Pull Requests | DiD |  |  |  |  |  |  |  | 7.63*** | 7.63 | percent_change | percent | 2.49 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38**” |  |
| est_m_eff_1_didp | robustness | Table 9, col Microsoft DiD-P, row Pull Requests | DiD-P Poisson |  |  |  |  |  |  |  | 6.81*** | 6.81 | percent_change | percent | 2.52 |  |  |  |  | treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38**” |  |
| est_m_eff_1_iv | robustness | Table 9, col Microsoft IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 10.53 | 10.53 | percent_change | percent | 24.82 |  |  |  |  | treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38**” |  |

*Why est_m_eff_1_main is the main estimate:* Weighted IV is the authors' preferred specification.

### E_M_EFF_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_eff_2_main | main | Table 3, col Microsoft W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | 18.32 | 18.32 | percent_change | percent | 11.25 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32” |  |
| est_m_eff_2_did | supporting | Table 3, col Microsoft DiD, row Commits | DiD |  |  |  |  |  |  |  | 7.03*** | 7.03 | percent_change | percent | 2.32 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32” |  |

*Why est_m_eff_2_main is the main estimate:* Weighted IV is the authors' preferred specification.

### E_M_EFF_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_eff_3_main | main | Table 3, col Microsoft W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 23.19 | 23.19 | percent_change | percent | 14.2 |  |  |  |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19” |  |
| est_m_eff_3_did | supporting | Table 3, col Microsoft DiD, row Builds | DiD |  |  |  |  |  |  |  | 7.11*** | 7.11 | percent_change | percent | 2.65 |  |  |  |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19” |  |

*Why est_m_eff_3_main is the main estimate:* Weighted IV is the authors' preferred specification.

### E_M_EFF_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_eff_4_main | main | Table 3, col Microsoft W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -1.34 | -1.34 | percent_change | percent | 4.23 |  |  |  |  | treatment assignment | p. 12 ✓ “build success rate” |  |
| est_m_eff_4_did | supporting | Table 3, col Microsoft DiD, row Build Success Rate | DiD |  |  |  |  |  |  |  | -0.65 | -0.65 | percent_change | percent | 0.79 |  |  |  |  | treatment assignment | p. 12 ✓ “build success rate” |  |

*Why est_m_eff_4_main is the main estimate:* Weighted IV is the authors' preferred specification.

### E_M_Q_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Approval Rate, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_q_1_main | main | Table 4, col Weighted IV, row Approval Rate | Weighted IV |  | 0.6 |  |  |  |  |  | 9.88*** | 9.88 | percent_change | percent | 3.28 |  |  |  |  |  | p. 14 ✓ “Approval Rate \| 0.60 \| 3.78*** \| 24.02** \| 9.88***” | p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%” |
| est_m_q_1_itt | supporting | Table 4, col ITT, row Approval Rate | ITT |  | 0.6 |  |  |  |  |  | 3.78*** | 3.78 | percent_change | percent | 1.16 |  |  |  |  |  | p. 14 ✓ “Approval Rate \| 0.60 \| 3.78*** \| 24.02** \| 9.88***” |  |

*Why est_m_q_1_main is the main estimate:* Weighted IV is the preferred specification stated in text.

### E_M_Q_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Any Approver?, for Full sample

*No estimate mapped.*

### E_M_Q_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on # Comments Received, for Full sample

*No estimate mapped.*

### E_M_Q_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on # Conflicts, for Full sample

*No estimate mapped.*

### E_M_Q_5 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on # Conflicts Per File, for Full sample

*No estimate mapped.*

### E_M_Q_6 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Hours To PR Completion, for Full sample

*No estimate mapped.*

### E_M_ITT_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at early phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_itt_1_main | main | Table 5, col Microsoft ITT, row Pull Requests | ITT early phase |  |  |  |  |  |  |  | 3.91 | 3.91 | percent_change | percent | 3.83 |  |  |  |  |  | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19” |  |

*Why est_m_itt_1_main is the main estimate:* Table estimates ITT effects.

### E_M_ITT_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at early phase

*No estimate mapped.*

### E_M_ITT_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at early phase

*No estimate mapped.*

### E_M_ITT_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at early phase

*No estimate mapped.*

### E_M_DYN_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at Short Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_m_dyn_1_main | main | Table 6, col Short Term WIV, row Pull Requests | Weighted IV Short Term |  |  |  |  |  |  |  | 32.39* | 32.39 | percent_change | percent | 18.39 |  |  |  |  |  | p. 27 ✓ “Pull Requests \| 2.16 \| 10.55*** \| 32.39* \| 31.51” |  |

*Why est_m_dyn_1_main is the main estimate:* WIV is the preferred experimental specification.

### E_M_DYN_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at Short Term

*No estimate mapped.*

### E_M_DYN_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at Short Term

*No estimate mapped.*

### E_M_DYN_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at Short Term

*No estimate mapped.*

### E_M_DYN_5 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Full sample, at Long Term

*No estimate mapped.*

### E_M_DYN_6 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Full sample, at Long Term

*No estimate mapped.*

### E_M_DYN_7 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Full sample, at Long Term

*No estimate mapped.*

### E_M_DYN_8 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Full sample, at Long Term

*No estimate mapped.*

### E_M_ADOPT — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Adoption of Copilot, for Full sample

*No estimate mapped.*

### E_M_SUB_PR_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Short Tenure

*No estimate mapped.*

### E_M_SUB_PR_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Long Tenure

*No estimate mapped.*

### E_M_SUB_PR_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Short vs Long Tenure

*No estimate mapped.*

### E_M_SUB_PR_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Junior Level

*No estimate mapped.*

### E_M_SUB_PR_5 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Senior Level

*No estimate mapped.*

### E_M_SUB_PR_6 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Junior vs Senior Level

*No estimate mapped.*

### E_M_SUB_PR_7 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Low Pre-Productivity

*No estimate mapped.*

### E_M_SUB_PR_8 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_PR_9 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Low vs High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_PR_10 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q1

*No estimate mapped.*

### E_M_SUB_PR_11 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q2

*No estimate mapped.*

### E_M_SUB_PR_12 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q3

*No estimate mapped.*

### E_M_SUB_PR_13 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Tenure Q4

*No estimate mapped.*

### E_M_SUB_PR_14 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q1

*No estimate mapped.*

### E_M_SUB_PR_15 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q2

*No estimate mapped.*

### E_M_SUB_PR_16 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q3

*No estimate mapped.*

### E_M_SUB_PR_17 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Pull Requests, for Pre-Productivity Q4

*No estimate mapped.*

### E_M_SUB_CM_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Short Tenure

*No estimate mapped.*

### E_M_SUB_CM_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Long Tenure

*No estimate mapped.*

### E_M_SUB_CM_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Short vs Long Tenure

*No estimate mapped.*

### E_M_SUB_CM_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Junior Level

*No estimate mapped.*

### E_M_SUB_CM_5 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Senior Level

*No estimate mapped.*

### E_M_SUB_CM_6 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Junior vs Senior Level

*No estimate mapped.*

### E_M_SUB_CM_7 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Low Pre-Productivity

*No estimate mapped.*

### E_M_SUB_CM_8 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_CM_9 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Low vs High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_CM_10 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q1

*No estimate mapped.*

### E_M_SUB_CM_11 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q2

*No estimate mapped.*

### E_M_SUB_CM_12 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q3

*No estimate mapped.*

### E_M_SUB_CM_13 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Tenure Q4

*No estimate mapped.*

### E_M_SUB_CM_14 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q1

*No estimate mapped.*

### E_M_SUB_CM_15 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q2

*No estimate mapped.*

### E_M_SUB_CM_16 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q3

*No estimate mapped.*

### E_M_SUB_CM_17 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Commits, for Pre-Productivity Q4

*No estimate mapped.*

### E_M_SUB_BU_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Short Tenure

*No estimate mapped.*

### E_M_SUB_BU_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Long Tenure

*No estimate mapped.*

### E_M_SUB_BU_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Short vs Long Tenure

*No estimate mapped.*

### E_M_SUB_BU_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Junior Level

*No estimate mapped.*

### E_M_SUB_BU_5 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Senior Level

*No estimate mapped.*

### E_M_SUB_BU_6 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Junior vs Senior Level

*No estimate mapped.*

### E_M_SUB_BU_7 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Low Pre-Productivity

*No estimate mapped.*

### E_M_SUB_BU_8 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_BU_9 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Low vs High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_BU_10 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q1

*No estimate mapped.*

### E_M_SUB_BU_11 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q2

*No estimate mapped.*

### E_M_SUB_BU_12 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q3

*No estimate mapped.*

### E_M_SUB_BU_13 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Tenure Q4

*No estimate mapped.*

### E_M_SUB_BU_14 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q1

*No estimate mapped.*

### E_M_SUB_BU_15 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q2

*No estimate mapped.*

### E_M_SUB_BU_16 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q3

*No estimate mapped.*

### E_M_SUB_BU_17 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Builds, for Pre-Productivity Q4

*No estimate mapped.*

### E_M_SUB_BSR_1 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Short Tenure

*No estimate mapped.*

### E_M_SUB_BSR_2 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Long Tenure

*No estimate mapped.*

### E_M_SUB_BSR_3 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Short vs Long Tenure

*No estimate mapped.*

### E_M_SUB_BSR_4 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Junior Level

*No estimate mapped.*

### E_M_SUB_BSR_5 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Senior Level

*No estimate mapped.*

### E_M_SUB_BSR_6 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Junior vs Senior Level

*No estimate mapped.*

### E_M_SUB_BSR_7 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Low Pre-Productivity

*No estimate mapped.*

### E_M_SUB_BSR_8 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_BSR_9 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Low vs High Pre-Productivity

*No estimate mapped.*

### E_M_SUB_BSR_10 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q1

*No estimate mapped.*

### E_M_SUB_BSR_11 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q2

*No estimate mapped.*

### E_M_SUB_BSR_12 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q3

*No estimate mapped.*

### E_M_SUB_BSR_13 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Tenure Q4

*No estimate mapped.*

### E_M_SUB_BSR_14 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q1

*No estimate mapped.*

### E_M_SUB_BSR_15 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q2

*No estimate mapped.*

### E_M_SUB_BSR_16 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q3

*No estimate mapped.*

### E_M_SUB_BSR_17 — In Microsoft Experiment, Microsoft Treatment versus Microsoft Control on Build Success Rate, for Pre-Productivity Q4

*No estimate mapped.*

### E_A_BAL_1 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Pull Requests, for Full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_a_bal_1 | main | Table 2, panel Panel B: Accenture, col Difference, row Pull Requests | Difference in means |  | 0.13 | 0.47 |  | 0.14 | 0.47 |  | 0.00 | 0.0 | mean_difference |  |  |  | 0.85 | 0.85 |  | treatment assignment | p. 7 ✓ “Pull Requests \| 0.13 \| 0.47 \| 0.14 \| 0.47 \| 0.00 \| 0.85” |  |

*Why est_a_bal_1 is the main estimate:* Main balance table specification.

### E_A_BAL_2 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Commits, for Full sample, at pre-treatment

*No estimate mapped.*

### E_A_BAL_3 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Builds, for Full sample, at pre-treatment

*No estimate mapped.*

### E_A_BAL_4 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Build Success Rate, for Full sample, at pre-treatment

*No estimate mapped.*

### E_A_EFF_1 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Pull Requests, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_a_eff_1_main | main | Table 3, col Accenture W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 17.94 | 17.94 | percent_change | percent | 18.72 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94” |  |

*Why est_a_eff_1_main is the main estimate:* Weighted IV is preferred.

### E_A_EFF_2 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Commits, for Full sample

*No estimate mapped.*

### E_A_EFF_3 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Builds, for Full sample

*No estimate mapped.*

### E_A_EFF_4 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Build Success Rate, for Full sample

*No estimate mapped.*

### E_A_ITT_1 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Pull Requests, for Full sample, at early phase

*No estimate mapped.*

### E_A_ITT_2 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Commits, for Full sample, at early phase

*No estimate mapped.*

### E_A_ITT_3 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Builds, for Full sample, at early phase

*No estimate mapped.*

### E_A_ITT_4 — In Accenture Experiment, Accenture Treatment versus Accenture Control on Build Success Rate, for Full sample, at early phase

*No estimate mapped.*

### E_A_ADOPT — In Accenture Experiment, Accenture Treatment versus Accenture Control on Adoption of Copilot, for Full sample

*No estimate mapped.*

### E_AN_BAL_1 — In Anonymous Company Experiment, Anonymous Co Treatment versus Anonymous Co Control on Pull Requests, for Full sample, at pre-treatment

*No estimate mapped.*

### E_AN_EFF_1 — In Anonymous Company Experiment, Anonymous Co Treatment versus Anonymous Co Control on Pull Requests, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_an_eff_1_main | main | Table 3, col Anon. Comp. W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 54.03 | 54.03 | percent_change | percent | 42.63 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| ... \| 1.70 \| 54.03” |  |

*Why est_an_eff_1_main is the main estimate:* Weighted IV is preferred.

### E_P_EFF_1 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_p_eff_1_main | main | Table 3, col Pooled W-IV, row Pull Requests | Precision-weighted average of W-IV |  |  |  |  |  |  |  | 26.08** | 26.08 | percent_change | percent | 10.3 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| ... \| 6.24*** \| 26.08**” | p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” |

*Why est_p_eff_1_main is the main estimate:* Pooled W-IV is the headline estimate quoted as preferred in text.

### E_P_EFF_2 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for Full sample

*No estimate mapped.*

### E_P_EFF_3 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for Full sample

*No estimate mapped.*

### E_P_EFF_4 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Build Success Rate, for Full sample

*No estimate mapped.*

### E_P_ITT_1 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for Full sample, at early phase

*No estimate mapped.*

### E_P_ITT_2 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for Full sample, at early phase

*No estimate mapped.*

### E_P_ITT_3 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for Full sample, at early phase

*No estimate mapped.*

### E_P_ITT_4 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Build Success Rate, for Full sample, at early phase

*No estimate mapped.*

### E_A1_BAL_1 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Pull Requests, for Full sample, at pre-treatment

*No estimate mapped.*

### E_A1_BAL_2 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Commits, for Full sample, at pre-treatment

*No estimate mapped.*

### E_A1_BAL_3 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Builds, for Full sample, at pre-treatment

*No estimate mapped.*

### E_A1_BAL_4 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Build Success Rate, for Full sample, at pre-treatment

*No estimate mapped.*

### E_A1_EFF_1 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Pull Requests, for Full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_a1_eff_1_main | main | Table 8, col Accenture #1, row Pull Requests | Weighted IV (Imputed Control Adoption) |  |  |  |  |  |  | 204 | -39.18 | -39.18 | percent_change | percent | 36.78 |  |  |  |  | developer | p. 33 ✓ “Pull Requests \| -39.18” | p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we find a negative and statistically insignificant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” |

*Why est_a1_eff_1_main is the main estimate:* Only main specification given.

### E_A1_EFF_2 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Commits, for Full sample

*No estimate mapped.*

### E_A1_EFF_3 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Builds, for Full sample

*No estimate mapped.*

### E_A1_EFF_4 — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Build Success Rate, for Full sample

*No estimate mapped.*

### E_A1_ADOPT — In First Accenture Experiment, First Accenture Treatment versus First Accenture Control on Adoption of Copilot, for Full sample

*No estimate mapped.*

### Estimands without a number

- E_M_ADOPT: Adoption curve plotted but no effect size coefficient printed.
- E_A_ADOPT: Adoption curve plotted but no effect size coefficient printed.
- E_A1_ADOPT: Adoption curve plotted but no effect size coefficient printed.
- E_M_SUB_PR_1: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_2: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_3: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_4: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_5: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_6: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_7: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_8: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_9: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_10: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_11: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_12: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_13: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_14: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_15: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_16: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_PR_17: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_1: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_2: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_3: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_4: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_5: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_6: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_7: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_8: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_9: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_10: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_11: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_12: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_13: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_14: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_15: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_16: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_CM_17: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_1: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_2: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_3: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_4: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_5: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_6: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_7: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_8: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_9: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_10: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_11: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_12: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_13: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_14: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_15: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_16: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BU_17: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_1: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_2: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_3: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_4: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_5: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_6: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_7: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_8: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_9: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_10: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_11: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_12: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_13: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_14: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_15: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_16: Plotted in dot and whisker plot without printed effect size.
- E_M_SUB_BSR_17: Plotted in dot and whisker plot without printed effect size.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Panel A, row Short Tenure: Baseline balance on Short Tenure indicator
- Table 2, Panel A, row Junior Level: Baseline balance on Junior Level indicator

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 2 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 5 ✓) |
| period_start_month | 1 |
| period_end_year | 2024 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 5120 (p. 5 ✓) |
| preregistered | "no" (p. 28 ✓) |
| incentivized | "not_stated" (p. 1 ✗) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "software development at Microsoft" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Microsoft experiment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Microsoft Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "1,746 developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No initial access to GitHub Copilot (granted later)" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Microsoft Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "1,746 developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to and encouragement to use GitHub Copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "software development at Accenture" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 30 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | "Accenture experiment." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "a number of Accenture offices located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No access to GitHub Copilot for five months" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "a number of Accenture offices located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Access to GitHub Copilot, training, and nudges" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "software development at an anonymous Fortune 100 electronics manufacturing company" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | "Anonymous Company experiment." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Anonymous Co Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "developers at an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Later access to GitHub Copilot in the staggered rollout" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Anonymous Co Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers at an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Earlier access to GitHub Copilot in the staggered rollout" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "software development across the three companies" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "15" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Pooled Analysis." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Pooled Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Control group conditions from all three experiments" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Pooled Treatment" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Treatment conditions (access to GitHub Copilot) from all three experiments" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "software development at Accenture (abandoned experiment)" |
| task_label | "programming" (p. 32 ✓) |
| soc_major_group | "15" (p. 32 ✓) |
| task_structure | "open_ended" (p. 30 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | "First Accenture Experiment." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "First Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 32 ✓) |
| sample_population | "a number of Accenture offices located in Southeast Asia." (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["online, unspecified"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "No access to GitHub Copilot (assumed until October 2023)" (p. 32 ✓) |
| arm_notes | null |
| ai_model | null (p. 32 ✓) |
| ai_role | "none" (p. 32 ✓) |
| is_agentic | null (p. 32 ✓) |
| ai_measure | null (p. 32 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "First Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "a number of Accenture offices located in Southeast Asia." (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["online, unspecified"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "Access to GitHub Copilot" (p. 32 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 32 ✓) |
| is_agentic | false (p. 32 ✓) |
| ai_measure | "experimental_access" (p. 32 ✓) |

## The assembled record and its checks

5 task(s), 10 arm(s), 39 result row(s) (16 reference-arm rows, 32 marked main). Quotes found: 235/236.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Pull Requests | Full sample | pre-treatment | reference | ✓ |  | 0.86 | 1.49 |  |  |  | Table 2, panel Panel A: Microsoft, col Difference, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | pre-treatment | main | ✓ |  | 0.87 | 1.5 | 0.01 |  | 0.88 | Table 2, panel Panel A: Microsoft, col Difference, row Pull Requests |
| T1 | C |  | Commits | Full sample | pre-treatment | reference | ✓ |  | 9.43 | 14.86 |  |  |  | Table 2, panel Panel A: Microsoft, col Difference, row Commits |
| T1 | T1 | C | Commits | Full sample | pre-treatment | main | ✓ |  | 9.36 | 14.8 | -0.07 |  | 0.94 | Table 2, panel Panel A: Microsoft, col Difference, row Commits |
| T1 | C |  | Builds | Full sample | pre-treatment | reference | ✓ |  | 7.76 | 12.99 |  |  |  | Table 2, panel Panel A: Microsoft, col Difference, row Builds |
| T1 | T1 | C | Builds | Full sample | pre-treatment | main | ✓ |  | 7.67 | 12.73 | -0.09 |  | 0.91 | Table 2, panel Panel A: Microsoft, col Difference, row Builds |
| T1 | C |  | Build Success Rate | Full sample | pre-treatment | reference | ✓ |  | 0.72 | 0.3 |  |  |  | Table 2, panel Panel A: Microsoft, col Difference, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample | pre-treatment | main | ✓ |  | 0.75 | 0.29 | 0.02 |  | 0.33 | Table 2, panel Panel A: Microsoft, col Difference, row Build Success Rate |
| T1 | C |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | main | ✓ |  |  |  | 27.38** | 12.88 |  | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | supporting |  |  |  |  | 7.63*** | 2.49 |  | Table 3, col Microsoft DiD, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | robustness |  |  |  |  | 6.81*** | 2.52 |  | Table 9, col Microsoft DiD-P, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | robustness |  |  |  |  | 10.53 | 24.82 |  | Table 9, col Microsoft IV, row Pull Requests |
| T1 | C |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | Commits | Full sample |  | main | ✓ |  |  |  | 18.32 | 11.25 |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | Commits | Full sample |  | supporting |  |  |  |  | 7.03*** | 2.32 |  | Table 3, col Microsoft DiD, row Commits |
| T1 | C |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | T1 | C | Builds | Full sample |  | main | ✓ |  |  |  | 23.19 | 14.2 |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | T1 | C | Builds | Full sample |  | supporting |  |  |  |  | 7.11*** | 2.65 |  | Table 3, col Microsoft DiD, row Builds |
| T1 | C |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -1.34 | 4.23 |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | supporting |  |  |  |  | -0.65 | 0.79 |  | Table 3, col Microsoft DiD, row Build Success Rate |
| T1 | C |  | Approval Rate | Full sample |  | reference | ✓ |  | 0.6 |  |  |  |  | Table 4, col Weighted IV, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  |  |  | 9.88*** | 3.28 |  | Table 4, col Weighted IV, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | supporting |  |  |  |  | 3.78*** | 1.16 |  | Table 4, col ITT, row Approval Rate |
| T1 | C |  | Pull Requests | Full sample | early phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | early phase | main | ✓ |  |  |  | 3.91 | 3.83 |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | C |  | Pull Requests | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col Short Term WIV, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Short Term | main | ✓ |  |  |  | 32.39* | 18.39 |  | Table 6, col Short Term WIV, row Pull Requests |
| T2 | C2 |  | Pull Requests | Full sample | pre-treatment | reference | ✓ |  | 0.13 | 0.47 |  |  |  | Table 2, panel Panel B: Accenture, col Difference, row Pull Requests |
| T2 | T2 | C2 | Pull Requests | Full sample | pre-treatment | main | ✓ |  | 0.14 | 0.47 | 0.00 |  | 0.85 | Table 2, panel Panel B: Accenture, col Difference, row Pull Requests |
| T2 | C2 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T2 | C2 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 17.94 | 18.72 |  | Table 3, col Accenture W-IV, row Pull Requests |
| T3 | C3 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T3 | C3 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 54.03 | 42.63 |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T4 | C4 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Pull Requests |
| T4 | T4 | C4 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 26.08** | 10.3 |  | Table 3, col Pooled W-IV, row Pull Requests |
| T5 | C5 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | T5 | C5 | Pull Requests | Full sample |  | main | ✓ |  |  |  | -39.18 | 36.78 |  | Table 8, col Accenture #1, row Pull Requests |

### Checks: 15 failing, 124 warnings

- **fail** `study.incentivized` quote_not_found: quote not found in the PDF text (p. 1): "not stated"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 5120 does not appear in its quote
- **fail** `tasks[0].results[20].effect:effect_value` number_not_in_quote: effect_value = -1.34 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = -0.65 does not appear in its quote
- **fail** `estimates[est_m_eff_1_didp]` source_cell_mismatch: effect 6.81 is not printed in the cited cell “7.63***” (Table 9, row “Pull Requests”, column “Microsoft DiD-P”)
- **fail** `estimates[est_m_dyn_1_main]` source_cell_mismatch: effect 32.39 is not printed in the cited cell “2.16” (Table 6, row “Pull Requests”, column “Short Term WIV”)
- **fail** `estimates[est_a_eff_1_main]` source_cell_mismatch: effect 17.94 is not printed in the cited cell “27.38**” (Table 3, row “Pull Requests”, column “Accenture W-IV”)
- **fail** `estimates[est_an_eff_1_main]` source_cell_mismatch: effect 54.03 is not printed in the cited cell “27.38**” (Table 3, row “Pull Requests”, column “Anon. Comp. W-IV”)
- **fail** `estimates[est_p_eff_1_main]` source_cell_mismatch: effect 26.08 is not printed in the cited cell “27.38**” (Table 3, row “Pull Requests”, column “Pooled W-IV”)
- **fail** `estimates[est_m_eff_1_main]` duplicate_source_cell: 4 estimates cite the same cell (Table 3, row 0, column 2): est_m_eff_1_main, est_a_eff_1_main, est_an_eff_1_main, est_p_eff_1_main
- **fail** `estimates[est_m_eff_1_didp]` se_differs_from_table: se 2.52 but the table prints “(2.49)”
- **fail** `estimates[est_m_dyn_1_main]` se_differs_from_table: se 18.39 but the table prints “(2.45)”
- **fail** `estimates[est_a_eff_1_main]` se_differs_from_table: se 18.72 but the table prints “(12.88)”
- **fail** `estimates[est_an_eff_1_main]` se_differs_from_table: se 42.63 but the table prints “(12.88)”
- **fail** `estimates[est_p_eff_1_main]` se_differs_from_table: se 10.3 but the table prints “(12.88)”
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 12.88 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 2.49 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 2.52 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 24.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 11.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 2.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 14.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 2.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 4.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 3.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 1.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 3.83 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 18.39 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 18.72 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 42.63 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].effect:n_obs` n_not_in_quote: n_obs = 204 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[est_m_eff_1_iv]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 9', 'panel': None, 'column': 'Microsoft IV', 'row': 'Pull Requests', 'page': 35}
- **info** `exhibits[Table 2].panels[0].rows[4]` exhibit_row_unreferenced: row “Short Tenure” of Table 2 Panel A: Microsoft carries coefficients but no estimate cites it
- **info** `exhibits[Table 2].panels[0].rows[5]` exhibit_row_unreferenced: row “Junior Level” of Table 2 Panel A: Microsoft carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Mean” of Table 2 Panel A: Microsoft is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “SD” of Table 2 Panel A: Microsoft is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “Mean” of Table 2 Panel A: Microsoft is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “SD” of Table 2 Panel A: Microsoft is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].rows[1]` exhibit_row_unreferenced: row “Commits” of Table 2 Panel B: Accenture carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].rows[2]` exhibit_row_unreferenced: row “Builds” of Table 2 Panel B: Accenture carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].rows[3]` exhibit_row_unreferenced: row “Build Success Rate” of Table 2 Panel B: Accenture carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[1].header[1]` exhibit_column_unreferenced: column “Mean” of Table 2 Panel B: Accenture is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[2]` exhibit_column_unreferenced: column “SD” of Table 2 Panel B: Accenture is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[3]` exhibit_column_unreferenced: column “Mean” of Table 2 Panel B: Accenture is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[1].header[4]` exhibit_column_unreferenced: column “SD” of Table 2 Panel B: Accenture is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “DiD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “W-IV” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “DiD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “W-IV” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[7]` exhibit_column_unreferenced: column “DiD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[8]` exhibit_column_unreferenced: column “W-IV” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “Any Approver?” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[4]` exhibit_row_unreferenced: row “# Comments Received” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[6]` exhibit_row_unreferenced: row “# Conflicts” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[8]` exhibit_row_unreferenced: row “# Conflicts Per File” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[10]` exhibit_row_unreferenced: row “Hours To PR Completion” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Mean Dep” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “IV” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “Commits” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[4]` exhibit_row_unreferenced: row “Builds” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[6]` exhibit_row_unreferenced: row “Build Success Rate” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “IV” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[3]` exhibit_column_unreferenced: column “ITT” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[4]` exhibit_column_unreferenced: column “IV” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[5]` exhibit_column_unreferenced: column “ITT” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[6]` exhibit_column_unreferenced: column “IV” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].rows[2]` exhibit_row_unreferenced: row “Commits” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[4]` exhibit_row_unreferenced: row “Builds” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].rows[6]` exhibit_row_unreferenced: row “Build Success Rate” of Table 6 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 6].panels[0].header[2]` exhibit_column_unreferenced: column “Long Term” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[3]` exhibit_column_unreferenced: column “Short Term” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[4]` exhibit_column_unreferenced: column “Long Term” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].rows[2]` exhibit_row_unreferenced: row “Commits” of Table 8 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 8].panels[0].rows[4]` exhibit_row_unreferenced: row “Builds” of Table 8 carries coefficients but no estimate cites it
- …
