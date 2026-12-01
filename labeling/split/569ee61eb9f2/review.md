# Split extraction, a trial — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 277,595 input and 182,395 output tokens, about $2.74. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft Experiment | Software developers at Microsoft assigned to receive access to GitHub Copilot or remain in the control group. | 1,746 software developers at Microsoft | p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” |
| T2 | Accenture Experiment | Software developers at Accenture assigned to receive access to GitHub Copilot or remain in the control group. | 320 software developers at Accenture | p. 6 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” |
| T3 | Anonymous Company Experiment | Software developers at an anonymous company granted access to GitHub Copilot in a staggered randomized rollout. | 3,054 developers at an anonymous company | p. 6 ✓ “The Anonymous Company experiment started in October 2023. It involved 3,054 developers who were all eventually invited to use Copilot.” |
| T4 | Pooled Analysis | Pooled over T_MS, T_ACC, and T_ANO. Precision-weighted average of estimates across the three experiments. | Software developers across Microsoft, Accenture, and Anonymous Company | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T5 | First Accenture Experiment | An earlier experiment at Accenture that was abandoned due to layoffs, analyzed with imputed control adoption. | 204 software developers at Accenture | p. 32 ✓ “another experiment conducted by Accenture in April 2023, which included a number of Accenture offices located in Southeast Asia. This experiment was abandoned” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Microsoft) | Did not receive initial access or communication about GitHub Copilot. | Software developers assigned to control at Microsoft |  |  | p. 5 ✓ “Control group participants did not receive any communication as part of the study, even when they were eventually allowed access.” |
| T1 | T1 |  |  | Treatment (Microsoft) | Received email informing them of the opportunity to sign up for GitHub Copilot. | Software developers assigned to treatment at Microsoft | 880 | p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” | p. 5 ✓ “Participants in the treated group were informed by email about the opportunity to sign up for GitHub Copilot.” |
| C2 | T2 | yes | no_ai_concurrent | Control (Accenture) | Did not receive access to Copilot until December 2023. | Software developers assigned to control at Accenture |  |  | p. 6 ✓ “The experiment ended in December 2023 when the control group was granted access to Copilot.” |
| T2 | T2 |  |  | Treatment (Accenture) | Informed via email they were eligible for Copilot and participated in a training session. | Software developers assigned to treatment at Accenture | 196 | p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” | p. 6 ✓ “Treatment group participants were informed over email that they were eligible to sign up for GitHub Copilot. They also participated in a training session” |
| C3 | T3 | yes | no_ai_concurrent | Control (Anonymous) | Did not receive access during the earlier waves of the staggered rollout. | Software developers randomly assigned to later access dates |  |  | p. 6 ✓ “The invitation dates were randomized, with new invites being sent out weekly between September 2023 and October 2023.” |
| T3 | T3 |  |  | Treatment (Anonymous) | Granted access to Copilot in earlier waves of the rollout. | Software developers randomly assigned to earlier access dates |  |  | p. 5 ✓ “In the Anonymous Company experiment, all users gained access to the tool over two months, but access dates were randomized” |
| C4 | T4 | yes | no_ai_concurrent | Control (Pooled) | Control conditions pooled across the three experiments. | Control developers in the three pooled experiments |  |  | p. 12 ✓ “‘Pooled’ is the precision-weighted average of the other three estimates.” |
| T4 | T4 |  |  | Treatment (Pooled) | Treatment conditions pooled across the three experiments. | Treated developers in the three pooled experiments |  |  | p. 12 ✓ “we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| C5 | T5 | yes | no_ai_concurrent | Control (Accenture 1) | No Copilot access; assumed zero adoption until October 2023 due to missing data. | Control developers in the first Accenture experiment not laid off |  |  | p. 32 ✓ “we lack adoption data for the control group until October ’23. Without this adoption data, any analysis is potentially biased.” |
| T5 | T5 |  |  | Treatment (Accenture 1) | Assigned to receive Copilot access in the first Accenture experiment. | Treated developers in the first Accenture experiment not laid off |  |  | p. 32 ✓ “we proceed to analyze this experiment in this appendix by imputing that nobody in the Control group adopts Copilot until October ’23” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_PR | completed pull requests | count | up | performance | output_count | productivity_time | worker | extracted from GitHub activity | p. 6 ✓ “A main outcome of interest is the number of “pull requests”.” |
| O_COM | commits | count | up | performance | output_count | productivity_time | worker | extracted from GitHub activity | p. 6 ✓ “Before submitting a pull request, a developer will work separately on her code, tracking smaller changes through “commits.”” |
| O_BUI | builds | count | up | performance | output_count | productivity_time | worker | extracted from GitHub activity | p. 6 ✓ “Periodically, the developer will “build” the code they are working on, and we can observe whether it compiled successfully.” |
| O_BSR | build success rate | share | up | performance | pass_rate | productivity_quality | output | extracted from GitHub activity | p. 12 ✓ “we find no negative effect on the build success rate, which would decline if Copilot produced uncompilable code” |
| O_APP | Approval Rate | share | up | performance | pass_rate | productivity_quality | output | extracted from GitHub activity | p. 14 ✓ “Approval Rate refers to the total number of approvers divided by the total number of reviewers for a pull request.” |
| O_ANY | Any Approver? | dummy | up | performance | pass_rate | productivity_quality | output | extracted from GitHub activity | p. 14 ✓ “Any Approver? is a dummy that is one if and only if there was at least one approver for a pull request.” |
| O_CMT | # Comments Received | count | down | performance | error_count | productivity_quality | output | extracted from GitHub activity | p. 13 ✓ “We also observe the total number of comments a PR receives, which may reflect the level of controversy” |
| O_CNF | # Conflicts | count | down | performance | error_count | productivity_quality | output | extracted from GitHub activity | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file, as a proxy for code modularity.” |
| O_CPF | # Conflicts Per File | count | down | performance | error_count | productivity_quality | output | extracted from GitHub activity | p. 14 ✓ “# Conflicts Per File divides by the number of files touched to correct for a potential change in the scope of PRs.” |
| O_HRS | Hours To PR Completion | hours | down | performance | duration | productivity_time | output | extracted from GitHub activity | p. 13 ✓ “Finally, we measure the time elapsed between a PR’s initial submission and its eventual incorporation into the codebase.” |
| O_ADOPT | cumulative rate of adoption | share | up | behaviour |  | adoption_usage | worker | measured via telemetry | p. 9 ✓ “The first two graphs show the cumulative rate of adoption over time for software developers in both the treatment and control groups” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests. | p. 11 ✓ “At Microsoft, Copilot has a positive effect on the number of completed pull requests, commits, and code builds.” |
| E2 | T1 | T1 vs C | O_PR | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E3 | T1 | T1 vs C | O_PR | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E4 | T1 | T1 vs C | O_PR | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Long Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E5 | T1 | T1 vs C | O_PR | Short Tenure vs Long Tenure |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure vs Long Tenure. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E6 | T1 | T1 vs C | O_PR | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E7 | T1 | T1 vs C | O_PR | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Senior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E8 | T1 | T1 vs C | O_PR | Junior Level vs Senior Level |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level vs Senior Level. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E9 | T1 | T1 vs C | O_PR | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E10 | T1 | T1 vs C | O_PR | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for High Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E11 | T1 | T1 vs C | O_PR | Low Pre-Productivity vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity vs High Pre-Productivity. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E12 | T1 | T1 vs C | O_PR | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E13 | T1 | T1 vs C | O_PR | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E14 | T1 | T1 vs C | O_PR | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E15 | T1 | T1 vs C | O_PR | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E16 | T1 | T1 vs C | O_PR | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E17 | T1 | T1 vs C | O_PR | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E18 | T1 | T1 vs C | O_PR | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E19 | T1 | T1 vs C | O_PR | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E20 | T1 | T1 vs C | O_PR | Short Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E21 | T1 | T1 vs C | O_PR | Long Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Long Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E22 | T1 | T1 vs C | O_PR | Short Tenure vs Long Tenure | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure vs Long Tenure, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E23 | T1 | T1 vs C | O_PR | Junior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E24 | T1 | T1 vs C | O_PR | Senior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Senior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E25 | T1 | T1 vs C | O_PR | Junior Level vs Senior Level | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level vs Senior Level, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E26 | T1 | T1 vs C | O_PR | Low Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E27 | T1 | T1 vs C | O_PR | High Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E28 | T1 | T1 vs C | O_PR | Low Pre-Productivity vs High Pre-Productivity | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E29 | T1 | T1 vs C | O_PR | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E30 | T1 | T1 vs C | O_PR | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E31 | T1 | T1 vs C | O_COM | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits. | p. 11 ✓ “At Microsoft, Copilot has a positive effect on the number of completed pull requests, commits, and code builds.” |
| E32 | T1 | T1 vs C | O_COM | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E33 | T1 | T1 vs C | O_COM | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E34 | T1 | T1 vs C | O_COM | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Long Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E35 | T1 | T1 vs C | O_COM | Short Tenure vs Long Tenure |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure vs Long Tenure. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E36 | T1 | T1 vs C | O_COM | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E37 | T1 | T1 vs C | O_COM | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Senior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E38 | T1 | T1 vs C | O_COM | Junior Level vs Senior Level |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level vs Senior Level. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E39 | T1 | T1 vs C | O_COM | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E40 | T1 | T1 vs C | O_COM | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for High Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E41 | T1 | T1 vs C | O_COM | Low Pre-Productivity vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity vs High Pre-Productivity. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E42 | T1 | T1 vs C | O_COM | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E43 | T1 | T1 vs C | O_COM | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E44 | T1 | T1 vs C | O_COM | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E45 | T1 | T1 vs C | O_COM | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E46 | T1 | T1 vs C | O_COM | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E47 | T1 | T1 vs C | O_COM | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E48 | T1 | T1 vs C | O_COM | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E49 | T1 | T1 vs C | O_COM | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E50 | T1 | T1 vs C | O_COM | Short Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E51 | T1 | T1 vs C | O_COM | Long Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Long Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E52 | T1 | T1 vs C | O_COM | Short Tenure vs Long Tenure | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure vs Long Tenure, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E53 | T1 | T1 vs C | O_COM | Junior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E54 | T1 | T1 vs C | O_COM | Senior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Senior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E55 | T1 | T1 vs C | O_COM | Junior Level vs Senior Level | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level vs Senior Level, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E56 | T1 | T1 vs C | O_COM | Low Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E57 | T1 | T1 vs C | O_COM | High Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E58 | T1 | T1 vs C | O_COM | Low Pre-Productivity vs High Pre-Productivity | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E59 | T1 | T1 vs C | O_COM | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E60 | T1 | T1 vs C | O_COM | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E61 | T1 | T1 vs C | O_BUI | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds. | p. 11 ✓ “At Microsoft, Copilot has a positive effect on the number of completed pull requests, commits, and code builds.” |
| E62 | T1 | T1 vs C | O_BUI | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E63 | T1 | T1 vs C | O_BUI | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E64 | T1 | T1 vs C | O_BUI | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Long Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E65 | T1 | T1 vs C | O_BUI | Short Tenure vs Long Tenure |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure vs Long Tenure. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E66 | T1 | T1 vs C | O_BUI | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E67 | T1 | T1 vs C | O_BUI | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Senior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E68 | T1 | T1 vs C | O_BUI | Junior Level vs Senior Level |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level vs Senior Level. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E69 | T1 | T1 vs C | O_BUI | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E70 | T1 | T1 vs C | O_BUI | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for High Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E71 | T1 | T1 vs C | O_BUI | Low Pre-Productivity vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity vs High Pre-Productivity. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E72 | T1 | T1 vs C | O_BUI | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E73 | T1 | T1 vs C | O_BUI | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E74 | T1 | T1 vs C | O_BUI | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E75 | T1 | T1 vs C | O_BUI | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E76 | T1 | T1 vs C | O_BUI | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E77 | T1 | T1 vs C | O_BUI | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E78 | T1 | T1 vs C | O_BUI | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E79 | T1 | T1 vs C | O_BUI | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E80 | T1 | T1 vs C | O_BUI | Short Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E81 | T1 | T1 vs C | O_BUI | Long Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Long Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E82 | T1 | T1 vs C | O_BUI | Short Tenure vs Long Tenure | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure vs Long Tenure, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E83 | T1 | T1 vs C | O_BUI | Junior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E84 | T1 | T1 vs C | O_BUI | Senior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Senior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E85 | T1 | T1 vs C | O_BUI | Junior Level vs Senior Level | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level vs Senior Level, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E86 | T1 | T1 vs C | O_BUI | Low Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E87 | T1 | T1 vs C | O_BUI | High Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E88 | T1 | T1 vs C | O_BUI | Low Pre-Productivity vs High Pre-Productivity | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E89 | T1 | T1 vs C | O_BUI | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E90 | T1 | T1 vs C | O_BUI | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E91 | T1 | T1 vs C | O_BSR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate. | p. 12 ✓ “we find no negative effect on the build success rate, which would decline if Copilot produced uncompilable code and developers failed to catch these errors.” |
| E92 | T1 | T1 vs C | O_BSR | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E93 | T1 | T1 vs C | O_BSR | Short Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E94 | T1 | T1 vs C | O_BSR | Long Tenure |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Long Tenure. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E95 | T1 | T1 vs C | O_BSR | Short Tenure vs Long Tenure |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure vs Long Tenure. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E96 | T1 | T1 vs C | O_BSR | Junior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E97 | T1 | T1 vs C | O_BSR | Senior Level |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Senior Level. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E98 | T1 | T1 vs C | O_BSR | Junior Level vs Senior Level |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level vs Senior Level. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E99 | T1 | T1 vs C | O_BSR | Low Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E100 | T1 | T1 vs C | O_BSR | High Pre-Productivity |  | ai_vs_no_ai |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for High Pre-Productivity. | p. 18 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period” |
| E101 | T1 | T1 vs C | O_BSR | Low Pre-Productivity vs High Pre-Productivity |  | interaction |  | Figure 6, Figure 10 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity vs High Pre-Productivity. | p. 18 ✓ “For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.” |
| E102 | T1 | T1 vs C | O_BSR | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E103 | T1 | T1 vs C | O_BSR | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E104 | T1 | T1 vs C | O_BSR | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E105 | T1 | T1 vs C | O_BSR | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E106 | T1 | T1 vs C | O_BSR | Pre-Productivity Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q1. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E107 | T1 | T1 vs C | O_BSR | Pre-Productivity Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q2. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E108 | T1 | T1 vs C | O_BSR | Pre-Productivity Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q3. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E109 | T1 | T1 vs C | O_BSR | Pre-Productivity Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q4. | p. 38 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period” |
| E110 | T1 | T1 vs C | O_BSR | Short Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E111 | T1 | T1 vs C | O_BSR | Long Tenure | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Long Tenure, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E112 | T1 | T1 vs C | O_BSR | Short Tenure vs Long Tenure | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure vs Long Tenure, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E113 | T1 | T1 vs C | O_BSR | Junior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E114 | T1 | T1 vs C | O_BSR | Senior Level | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Senior Level, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E115 | T1 | T1 vs C | O_BSR | Junior Level vs Senior Level | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level vs Senior Level, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E116 | T1 | T1 vs C | O_BSR | Low Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E117 | T1 | T1 vs C | O_BSR | High Pre-Productivity | before significant control group adoption | ai_vs_no_ai |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity” |
| E118 | T1 | T1 vs C | O_BSR | Low Pre-Productivity vs High Pre-Productivity | before significant control group adoption | interaction |  | Figure 7 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption. | p. 26 ✓ “For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers.” |
| E119 | T1 | T1 vs C | O_BSR | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E120 | T1 | T1 vs C | O_BSR | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| E121 | T1 | T1 vs C | O_APP | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Approval Rate. | p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%” |
| E122 | T1 | T1 vs C | O_ANY | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Any Approver?. | p. 14 ✓ “mean. *10%, **5%, ***1% likely to be approved by at least one person” |
| E123 | T1 | T1 vs C | O_CMT | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Comments Received. | p. 14 ✓ “the effect on the number of comments is positive, indicating further necessary changes to such code.” |
| E124 | T1 | T1 vs C | O_CNF | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Conflicts. | p. 14 ✓ “mean. *10%, **5%, ***1% likely to be approved by at least one person and creates fewer merge conﬂicts” |
| E125 | T1 | T1 vs C | O_CPF | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Conflicts Per File. | p. 13 ✓ “All other effects are not statistically significant, but they are mostly directionally consistent” |
| E126 | T1 | T1 vs C | O_HRS | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Hours To PR Completion. | p. 13 ✓ “All other effects are not statistically significant, but they are mostly directionally consistent” |
| E127 | T1 | T1 vs C | O_ADOPT | full sample |  | ai_vs_no_ai |  | Figure 2 | In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on cumulative rate of adoption. | p. 8 ✓ “At the conclusion of the experiment in April 2023, the control group was fully given access to Copilot” |
| E128 | T2 | T2 vs C2 | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on completed pull requests. | p. 12 ✓ “Although not always statistically significant, we observe directionally similar effect sizes at Accenture and Anonymous Company” |
| E129 | T2 | T2 vs C2 | O_PR | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on completed pull requests, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E130 | T2 | T2 vs C2 | O_COM | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on commits. | p. 12 ✓ “Although not always statistically significant, we observe directionally similar effect sizes at Accenture and Anonymous Company” |
| E131 | T2 | T2 vs C2 | O_COM | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on commits, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E132 | T2 | T2 vs C2 | O_BUI | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on builds. | p. 12 ✓ “Although not always statistically significant, we observe directionally similar effect sizes at Accenture and Anonymous Company” |
| E133 | T2 | T2 vs C2 | O_BUI | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on builds, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E134 | T2 | T2 vs C2 | O_BSR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on build success rate. | p. 12 ✓ “except for the build success rate, which is negative at Accenture.” |
| E135 | T2 | T2 vs C2 | O_BSR | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on build success rate, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| E136 | T2 | T2 vs C2 | O_ADOPT | full sample |  | ai_vs_no_ai |  | Figure 2 | In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on cumulative rate of adoption. | p. 9 ✓ “Control group participants started adopting Copilot once they gained access in December 2023, but at a slower pace than the treatment group.” |
| E137 | T3 | T3 vs C3 | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Anonymous Company Experiment, Treatment (Anonymous) versus Control (Anonymous) on completed pull requests. | p. 12 ✓ “Although not always statistically significant, we observe directionally similar effect sizes at Accenture and Anonymous Company” |
| E138 | T3 | T3 vs C3 | O_ADOPT | full sample |  | ai_vs_no_ai |  | Figure 2 | In Anonymous Company Experiment, Treatment (Anonymous) versus Control (Anonymous) on cumulative rate of adoption. | p. 9 ✓ “all developers gained access to Copilot after six weeks.” |
| E139 | T4 | T4 vs C4 | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on completed pull requests. | p. 12 ✓ “on average, the number of weekly pull requests made by developers increases by 26.08%” |
| E140 | T4 | T4 vs C4 | O_COM | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on commits. | p. 12 ✓ “the number of weekly commits increases by 13.55%” |
| E141 | T4 | T4 vs C4 | O_BUI | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on builds. | p. 13 ✓ “the number of weekly builds increases by 38.38%” |
| E142 | T4 | T4 vs C4 | O_BSR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on build success rate. | p. 13 ✓ “Our results on build success rate only (weakly) support such an interpretation” |
| E143 | T4 | T4 vs C4 | O_PR | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on completed pull requests, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group” |
| E144 | T4 | T4 vs C4 | O_COM | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on commits, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group” |
| E145 | T4 | T4 vs C4 | O_BUI | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on builds, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group” |
| E146 | T4 | T4 vs C4 | O_BSR | full sample | before significant control group adoption | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on build success rate, at before significant control group adoption. | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group” |
| E147 | T5 | T5 vs C5 | O_PR | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on completed pull requests. | p. 13 ✓ “we find a negative and statistically insignificant point estimate of -39.18%” |
| E148 | T5 | T5 vs C5 | O_COM | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on commits. | p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive” |
| E149 | T5 | T5 vs C5 | O_BUI | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on builds. | p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive” |
| E150 | T5 | T5 vs C5 | O_BSR | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on build success rate. | p. 33 ✓ “This table provides estimates of the effect of GitHub Copilot adoption” |
| E151 | T5 | T5 vs C5 | O_ADOPT | full sample |  | ai_vs_no_ai |  | Figure 8 | In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on cumulative rate of adoption. | p. 33 ✓ “Note that we are assuming that nobody in the Control group adopts Copilot until October 2023.” |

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

*Notes:* Notes: This table contrasts the three ﬁeld experiments on timing, scale, encouragement methods, assignment structure, and overall experimental design. Sample periods are longer than experiment periods as we continue to observe outcomes after everyone gains access to Copilot.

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

*Notes:* Notes: This table presents a comparison of pre-experimental outcomes in control and treatment groups across experiments. For each measure, we present its mean and standard deviation in the control group and in the treatment group. We also show the mean difference across these groups and the p-value associated with an underlying test of a difference in means. We do not present other outcome measures in Panel C because we do not have access to these data. The p-values for the differences are calculated using standard errors clustered at the level of treatment assignment, which varies across experiments (Microsoft: mixed team-level and individual assignment; Accenture: individual assignment; Anonymous Company: team-level assignment.) *10%, **5%, ***1%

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

*Notes:* Notes: This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures. Each entry corresponds to an estimate of b in Equation (1) expressed as a percentage of the control mean. DiD estimates instrument adoption Dit with itself. W-IV estimates instrument Dit with experimental assignment Zit and weight by differences in adoption status across treatment and control (see main text). Standard errors are clustered at the level of treatment assignment, which varies across experiments (Microsoft: mixed team-level and individual assignment; Accenture: individual assignment; Anonymous Company: team-level assignment.) “Pooled” is the precision-weighted average of the other three estimates. We combine the estimates in this way instead of running a pooled regression because of the different experiment designs – the staggered rollout at Anonymous Company cannot be easily combined with the treatment/control split at the other two. *10%, **5%, ***1%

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
| # Conﬂicts | 0.02 | -3.05 | -126.81 | 7.52 |
| # Conﬂicts (SE) | (0.07) | (15.66) | (110.03) | (50.16) |
| # Conﬂicts Per File | 0.01 | 1.65 | -31.40 | -9.50 |
| # Conﬂicts Per File (SE) | (0.04) | (6.80) | (44.92) | (23.92) |
| Hours To PR Completion | 21.84 | 8.74 | 58.77 | -7.02 |
| Hours To PR Completion (SE) | (48.55) | (8.05) | (55.03) | (25.27) |

*Notes:* Notes: This table investigates the effects of GitHub Copilot adoption on various measures of code quality . All quality measures are ﬁrst computed PR-by-PR, and then averaged across all PRs in a developer-week; if there are no PRs in a given week, the outcome is set to missing. Approval Rate refers to the total number of approvers divided by the total number of reviewers for a pull request. Any Approver? is a dummy that is one if and only if there was at least one approver for a pull request. The # Comments Received refers to the total number of comments that a PR received. The # Conﬂicts refers to the number of merge conﬂicts, and # Conﬂicts Per File divides by the number of ﬁles touched to correct for a potential change in the scope of PRs. Hours to PR Completion measures how long it takes between a PR being posted and it being merged to the code base. All effects come from linear regressions, but are expressed as % of the pre-treatment mean. *10%, **5%, ***1%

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

*Notes:* Notes: We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments, cutting the sample just before the Control group adopts Copilot. With the exception of builds at Accenture, we ﬁnd no statistically signiﬁcant effect of being assigned to the treatment group on outcomes. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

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

*Notes:* Notes: We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months (“Short Term”) or has used GitHub Copilot for at least three months already (“Long Term”). While DiD estimates suggest the treatment effect may be growing over time, our experimental (weighted IV) estimates are underpowered to conﬁrm this using experimental variation. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

### Table 7 (p. 32) — Balance Table for First Accenture Experiment

Cells found on the page: 24/24 (table_cells).

|  | Control Mean | Control Std. Dev | Treatment Mean | Treatment Std. Dev | Difference | p-value |
|---|---|---|---|---|---|---|
| Pull Requests | 0.08 | 0.26 | 0.09 | 0.29 | 0.02 | 0.38 |
| Commits | 6.28 | 11.24 | 5.28 | 10.09 | -1.00 | 0.30 |
| Builds | 5.32 | 10.32 | 5.23 | 10.52 | -0.09 | 0.93 |
| Build Success Rate | 0.49 | 0.33 | 0.50 | 0.33 | 0.01 | 0.60 |

*Notes:* Notes: This table presents a comparison of pre-experimental outcomes in control and treatment groups in the ﬁrst Accenture experiment. For each measure, we present its mean and standard deviation in the control group and in the treatment group. We also show the mean difference across these groups and the p-value associated with an underlying test of differences in means. The p-values for the differences are calculated using standard errors clustered at the level of treatment assignment.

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

*Notes:* Notes: This table provides estimates of the effect of GitHub Copilot adoption on the number of Pull Requests, Commits, Builds, and Build Success Rates in the ﬁrst Accenture experiment. Standard errors are clustered at the developer level. The estimates presented in this table are potentially conservative because they require imputing that nobody in the Control group adopts Copilot until October 2023.)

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

*Notes:* Notes:This table builds on Table 3 by reporting the results of additional speciﬁcations. Each entry can be interpreted as an estimate of the percentage effect of adoption of GitHub Copilot. DiD is like in Table 3, DiD-P is like DiD but runs a Poisson model and then reports 100*(exp(b) 1)), IV is like W-IV in Table 3 but without weighting the regression by adoption differences, W-IV is like in Table 3.

### Figure 1 (p. 7) — Distribution of Pull Requests (Conditional on Above Zero)

This ﬁgure provides, for each experiment, a bar chart depicting the distribution of our primary outcome variable, the number of completed pull requests. The unit of observation is a developer-week. We plot this number after winsorizing at the 95-th percentile; its unwinsorized maximum is 892 for Microsoft, 70 for Accenture, and 876 for Anonymous. Furthermore, we condition on observations with non-zero collected pull requests.

| label | value |
|---|---|
| Microsoft | 37.09% > 0 |
| Accenture | 12.90% > 0 |
| Anonymous | 34.01% > 0 |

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

### Figure 10 (p. 36) — Heterogeneity of Effect of Copilot (Unweighted IV)

This ﬁgure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) which level a developer was employed at, and (c) the developer’s pre-experiment productivity . The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% conﬁdence intervals based on standard errors clustered at the level of treatment assignment. For the ﬁrst three outcome measures, the effects on productivity are stronger for short-tenure/more junior/less productive developers. The p-values for differences between individual coefﬁcient estimates are often very small despite substantial overlap in the conﬁdence intervals due to high correlations (exceeding 0.9) between the estimates.

### Figure 11 (p. 37) — Regression Weights

This ﬁgure provides the weights used in the W-IV estimates underlying Tables 3 and 8. Recall that we are weighting the IV estimates to exploit information from periods where the instruments predict uptake. Hence, we use the difference in adoption across the control and treatment groups by a given date as our weight. This matters most for the Microsoft experiment, in which the control group adopted at an elevated rate when its access was granted in March 2023. For this experiment, we put extra weight on the period just before the control group was allowed to adopt Copilot.

### Figure 12 (p. 38) — Heterogeneity of Copilot Effect based on Quantiles

This ﬁgure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate, broken out by (a) the developer’s tenure with Microsoft at the beginning of the experiment, and (b) the developer’s productivity prior to the start of the experiment. In both cases, developers were grouped into four categories based on quartiles of the corresponding variable. The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% conﬁdence intervals based on standard errors clustered at the level of treatment assignment. For the ﬁrst three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically signiﬁcant.

### Numbers stated in the text

- p. 2 ✓ “Eloundou et al. (2024) estimate that generative AI can perform tasks associated with over 80% of U.S. jobs, with particularly high task coverage in occupations requiring advanced degrees.” — Percentage of U.S. jobs with tasks GenAI can perform
- p. 2 ✓ “These experiments randomly assigned access to Copilot, a coding assistant developed by GitHub in collaboration with OpenAI, to just under ﬁve thousand software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company (henceforth Anonymous Company).” — Sample size of software developers in the experiments
- p. 2 ✓ “These experiments lasted two to eight months, after which all groups were granted access to Copilot.” — Duration of the randomized field experiments
- p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” — Increase in completed tasks due to Copilot usage
- p. 2 ✓ “When we look at outcomes of secondary interest, our results support this interpretation, with a 13.55% (SE: 10.0%) increase in the number of code updates (commits) and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” — Increase in code commits and compiled code times
- p. 2 ✓ “Copilot is used by 1.3 million subscribers and more than 50,000 businesses (Microsoft Corporation 2025).” — Number of Copilot subscribers and business users
- p. 3 ✓ “In a lab-in-the-ﬁeld experiment on consultants employed by Boston Consulting Group, Dell’Acqua et al. (2023) ﬁnds that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12%–25%.” — Productivity increase in BCG consultants using GenAI
- p. 3 ✓ “For instance, Brynjolfsson, Li, and Raymond (2025) ﬁnds that an AI-based conversational assistant increases the productivity of customer chat support agents by 14%.” — Productivity increase for chat support agents using AI
- p. 5 ✓ “The experiment at Microsoft started in the ﬁrst week of September 2022, involving 1,746 developers primarily located in the United States.” — Number of developers in the Microsoft experiment
- p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” — Percentage of Microsoft developers selected for treatment
- p. 5 ✓ “In particular, 616 developers were randomized individually , and 1,130 developers were randomized at the team level, with an average team size of 6.2.” — Breakdown of individual and team-level randomization at Microsoft
- p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” — Fraction of developers treated in the Accenture experiment
- p. 6 ✓ “It involved 3,054 developers who were all eventually invited to use Copilot.” — Number of developers in the Anonymous Company experiment
- p. 8 ✓ “In Panel (a), we observe that during the ﬁrst two weeks of the Microsoft experiment, only 8.5 % of the treated group signed up for GitHub Copilot.” — Initial adoption rate in the Microsoft treatment group
- p. 8 ✓ “These additional emails increased the take-up rate to 42.5% within two weeks.” — Adoption rate increase following email reminders
- p. 8 ✓ “As discussed before, the initial compliance in the control group was not perfect because a few control group developers (0.5%) required access to Copilot to work on related products.” — Percentage of control group developers with Copilot access
- p. 8 ✓ “However, even in January 2024, adoption in the control group (64.0%) still remained below that in the treated group (75.6%), thus providing (limited) long-run variation in adoption generated by the experiment.” — Long-term adoption rate difference between control and treatment groups
- p. 9 ✓ “By April 2024, the treated group’s adoption rate was 69.4%, while the control group’s adoption rate was 24.4%.” — End of study adoption rates at Accenture
- p. 10 ✓ “rate is signiﬁcantly below 100% in all three experiments, with around 30-40% of the developers not even trying the product” — Fraction of developers who did not adopt the product
- p. 12 ✓ “While standard errors are consistently large and the effect sizes differ across the three different companies, we ﬁnd evidence of productivity-enhancing effects of GitHub Copilot: on average, the number of weekly pull requests made by developers increases by 26.08% (SE: 10.3%), the number of weekly commits increases by 13.55% (SE: 10.0%), and 18Thus, ˆbPooled =   Âe2E 1/ ˆs2 e   1 Âe2E ˆbe/ ˆs2 e where E = {Microsoft, Accenture” — Pooled estimated increase in pull requests, commits, and builds
- p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we ﬁnd a negative and statistically insigniﬁcant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” — Effect of Copilot on completed pull requests in the first Accenture experiment
- p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically signiﬁcant.” — Effect on commits and builds in the first Accenture experiment
- p. 13 ✓ “The preferred combined estimate does not change much when we include this second Accenture experiment: the number of pull requests made by developers increases by 21.34% (SE: 9.92%), the number of commits increases by 15.39% (SE: 9.69%), and the number of builds increases by 37.03% (SE: 12.22%).” — Pooled estimated effects including the first Accenture experiment
- p. 13 ✓ “We ﬁnd that the approval rate of pull requests goes up by about 10%, suggesting that the code produced after adoption of Copilot is more likely to be merged into the main codebase, a positive signal of quality .” — Increase in approval rate of pull requests
- p. 19 ✓ “The same effect is at play for junior developers, who are 4.7pp (SE: 2.2pp) more likely to adopt (79.2% vs. 74.4%), though the adoption difference is slightly smaller in this dimension.” — Difference in adoption likelihood for junior developers
- p. 19 ✓ “Finally , Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” — Difference in suggestion acceptance for higher-tenure developers
- p. 19 ✓ “When comparing junior to senior developers, this difference in acceptance rates is much smaller at 1.8% (or 0.5pp), though it goes in the same direction as senior developers being less likely to accept AI suggestions.” — Difference in acceptance rates between junior and senior developers
- p. 19 ✓ “While our estimates are noisy and not statistically signiﬁcant at conventional levels, the pattern persists across all three main outcome measures: short-tenure developers increase their output by 27% to 39% while long-tenure developers experience smaller gains of 8% to 13%.” — Heterogeneous output increase ranges based on developer tenure
- p. 19 ✓ “Still, there is no difference in usage conditional on adoption between junior and senior developers in Figure 4(b), and we see in Figure 6(b) that junior developers increase their output by 21% to 40% while senior developers have more marginal gains of 7% to 16%.” — Heterogeneous output increase ranges based on developer seniority
- p. 20 ✓ “To summarize, we ﬁnd that usage of a generative AI code suggestion tool increases software developer productivity by 26.08% (SE: 10.3%).” — Overall estimated increase in software developer productivity
- p. 20 ✓ “We note that this estimate is substantially smaller than the 58% decrease Peng et al. (2023) ﬁnd for the time to complete a software engineering task in the lab.” — Comparison of productivity effect with a prior lab study
- p. 24 ✓ “In the original sample of the dataset, we have 1,746 individuals.” — Original dataset size for the Microsoft experiment
- p. 24 ✓ “We kept only software developers, which leaves us with 1,538, and we dropped people who switched organizations, leaving us 1,522.” — Number of developers in sample after exclusions at Microsoft
- p. 24 ✓ “Finally , we dropped one individual who adopted Copilot before the experiment started, with a ﬁnal sample of 1,521.” — Final working sample size at Microsoft
- p. 24 ✓ “After dropping individuals with no outcome measures, we are left with 320.” — Sample size after filtering out developers missing outcome measures at Accenture
- p. 24 ✓ “After further dropping individuals who left the company , we are left with a ﬁnal sample of 316.” — Final working sample size at Accenture
- p. 24 ✓ “The original sample has 3,054 individuals. We drop individuals who have shown/adopted before they were given access, and are left with a ﬁnal sample of 3,030 individuals.” — Original and final sample sizes for the Anonymous Company
- p. 25 ✓ “In particular, we restrict attention to the ﬁrst 29 weeks for the Microsoft experiment and the ﬁrst 21 weeks for the Accenture experiment.” — Restricted time frame for evaluating Intent-To-Treat effects
- p. 25 ✓ “At Microsoft, only 44.2% of developers adopted Copilot in the ﬁrst 29 weeks (and this is with adoption signiﬁcantly accelerating towards the end of this period).” — Adoption rate for early stages of the Microsoft experiment
- p. 25 ✓ “At Accenture, adoption was only slightly higher at 61.7% by the end of the initial phase.” — Adoption rate for early stages of the Accenture experiment
- p. 30 ✓ “This is also evident in Table 2, which shows a signiﬁcantly lower average number of weekly pull requests at Accenture compared to Microsoft (0.13 vs. 0.86).” — Comparison of average weekly pull requests at Accenture and Microsoft
- p. 32 ✓ “This experiment was abandoned by the company after Accenture laid off 19,000 employees that same month (cnn.com), including 42% of the developers participating in this experiment.” — Number of employees laid off and percentage of participating developers impacted

## c. The estimates mapped to the estimands

### E1 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E1_WIV | main | Table 3, col Microsoft W-IV, row Pull Requests | Weighted IV regression with developer and week fixed effects |  | 0.86 |  |  |  |  |  | 27.38** | 27.38 | regression_coefficient | percent | 12.88 |  |  | ** |  | treatment assignment | p. 12 ✗ “27.38**” |  |
| EST_E1_DiD | supporting | Table 3, col Microsoft DiD, row Pull Requests | Difference-in-differences regression (instrumenting adoption with itself) |  | 0.86 |  |  |  |  |  | 7.63*** | 7.63 | regression_coefficient | percent | 2.49 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.63***” |  |
| EST_E1_DiDP | robustness | Table 9, col Microsoft DiD-P, row Pull Requests | Poisson model difference-in-differences |  | 0.86 |  |  |  |  |  | 6.81*** | 6.81 | regression_coefficient | percent | 2.52 |  |  | *** |  | treatment assignment | p. 35 ✗ “6.81***” |  |
| EST_E1_IV | robustness | Table 9, col Microsoft IV, row Pull Requests | Unweighted IV regression |  | 0.86 |  |  |  |  |  | 10.53 | 10.53 | regression_coefficient | percent | 24.82 |  |  |  |  | treatment assignment | p. 35 ✗ “10.53” |  |

*Why EST_E1_WIV is the main estimate:* Weighted IV is the authors' preferred specification utilizing experimental variation.

### E2 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E2_ITT | main | Table 5, col Microsoft ITT, row Pull Requests | Linear regression cut before control group adoption |  | 0.86 |  |  |  |  |  | 3.91 | 3.91 | regression_coefficient | percent | 3.83 |  |  |  |  | treatment assignment | p. 25 ✗ “3.91” |  |
| EST_E2_IV | supporting | Table 5, col Microsoft IV, row Pull Requests | IV regression cut before control group adoption |  | 0.86 |  |  |  |  |  | 22.19 | 22.19 | regression_coefficient | percent | 22.02 |  |  |  |  | treatment assignment | p. 25 ✗ “22.19” |  |

*Why EST_E2_ITT is the main estimate:* ITT is the main focus of this table and specific section.

### E3 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure.

*No estimate mapped.*

### E4 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Long Tenure.

*No estimate mapped.*

### E5 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure vs Long Tenure.

*No estimate mapped.*

### E6 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level.

*No estimate mapped.*

### E7 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Senior Level.

*No estimate mapped.*

### E8 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level vs Senior Level.

*No estimate mapped.*

### E9 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity.

*No estimate mapped.*

### E10 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for High Pre-Productivity.

*No estimate mapped.*

### E11 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity vs High Pre-Productivity.

*No estimate mapped.*

### E12 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q1.

*No estimate mapped.*

### E13 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q2.

*No estimate mapped.*

### E14 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q3.

*No estimate mapped.*

### E15 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Tenure Q4.

*No estimate mapped.*

### E16 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q1.

*No estimate mapped.*

### E17 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q2.

*No estimate mapped.*

### E18 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q3.

*No estimate mapped.*

### E19 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Pre-Productivity Q4.

*No estimate mapped.*

### E20 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure, at before significant control group adoption.

*No estimate mapped.*

### E21 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E22 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Short Tenure vs Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E23 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level, at before significant control group adoption.

*No estimate mapped.*

### E24 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E25 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Junior Level vs Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E26 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E27 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E28 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E29 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E29_WIV | main | Table 6, col WIV Short Term, row Pull Requests | Weighted IV dynamic treatment effects (Short term) |  | 0.86 |  |  |  |  |  | 32.39* | 32.39 | regression_coefficient | percent | 18.39 |  |  | * |  | treatment assignment | p. 27 ✗ “32.39*” |  |
| EST_E29_DiD | supporting | Table 6, col DiD Short Term, row Pull Requests | Difference-in-differences dynamic treatment effects (Short term) |  | 0.86 |  |  |  |  |  | 2.16 | 2.16 | regression_coefficient | percent | 2.45 |  |  |  |  | treatment assignment | p. 27 ✗ “2.16” |  |

*Why EST_E29_WIV is the main estimate:* Weighted IV is the authors' preferred specification utilizing experimental variation.

### E30 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E30_WIV | main | Table 6, col WIV Long Term, row Pull Requests | Weighted IV dynamic treatment effects (Long term) |  | 0.86 |  |  |  |  |  | 31.51 | 31.51 | regression_coefficient | percent | 22.17 |  |  |  |  | treatment assignment | p. 27 ✗ “31.51” |  |
| EST_E30_DiD | supporting | Table 6, col DiD Long Term, row Pull Requests | Difference-in-differences dynamic treatment effects (Long term) |  | 0.86 |  |  |  |  |  | 10.55*** | 10.55 | regression_coefficient | percent | 3.35 |  |  | *** |  | treatment assignment | p. 27 ✗ “10.55***” |  |

*Why EST_E30_WIV is the main estimate:* Weighted IV is the authors' preferred specification utilizing experimental variation.

### E31 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E31_WIV | main | Table 3, col Microsoft W-IV, row Commits | Weighted IV regression with developer and week fixed effects |  | 9.43 |  |  |  |  |  | 18.32 | 18.32 | regression_coefficient | percent | 11.25 |  |  |  |  | treatment assignment | p. 12 ✗ “18.32” |  |
| EST_E31_DiD | supporting | Table 3, col Microsoft DiD, row Commits | Difference-in-differences regression (instrumenting adoption with itself) |  | 9.43 |  |  |  |  |  | 7.03*** | 7.03 | regression_coefficient | percent | 2.32 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.03***” |  |
| EST_E31_DiDP | robustness | Table 9, col Microsoft DiD-P, row Commits | Poisson model difference-in-differences |  | 9.43 |  |  |  |  |  | 6.42*** | 6.42 | regression_coefficient | percent | 2.46 |  |  | *** |  | treatment assignment | p. 35 ✗ “6.42***” |  |
| EST_E31_IV | robustness | Table 9, col Microsoft IV, row Commits | Unweighted IV regression |  | 9.43 |  |  |  |  |  | 5.54 | 5.54 | regression_coefficient | percent | 22.2 |  |  |  |  | treatment assignment | p. 35 ✗ “5.54” |  |

*Why EST_E31_WIV is the main estimate:* Weighted IV is the authors' preferred specification utilizing experimental variation.

### E32 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EST_E32_ITT | main | Table 5, col Microsoft ITT, row Commits | Linear regression cut before control group adoption |  | 9.43 |  |  |  |  |  | 3.20 | 3.2 | regression_coefficient | percent | 3.4 |  |  |  |  | treatment assignment | p. 25 ✗ “3.20” |  |
| EST_E32_IV | supporting | Table 5, col Microsoft IV, row Commits | IV regression cut before control group adoption |  | 9.43 |  |  |  |  |  | 18.19 | 18.19 | regression_coefficient | percent | 19.45 |  |  |  |  | treatment assignment | p. 25 ✗ “18.19” |  |

*Why EST_E32_ITT is the main estimate:* ITT is the main focus of this table and specific section.

### E33 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure.

*No estimate mapped.*

### E34 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Long Tenure.

*No estimate mapped.*

### E35 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure vs Long Tenure.

*No estimate mapped.*

### E36 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level.

*No estimate mapped.*

### E37 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Senior Level.

*No estimate mapped.*

### E38 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level vs Senior Level.

*No estimate mapped.*

### E39 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity.

*No estimate mapped.*

### E40 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for High Pre-Productivity.

*No estimate mapped.*

### E41 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity vs High Pre-Productivity.

*No estimate mapped.*

### E42 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q1.

*No estimate mapped.*

### E43 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q2.

*No estimate mapped.*

### E44 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q3.

*No estimate mapped.*

### E45 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Tenure Q4.

*No estimate mapped.*

### E46 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q1.

*No estimate mapped.*

### E47 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q2.

*No estimate mapped.*

### E48 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q3.

*No estimate mapped.*

### E49 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Pre-Productivity Q4.

*No estimate mapped.*

### E50 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure, at before significant control group adoption.

*No estimate mapped.*

### E51 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E52 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Short Tenure vs Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E53 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level, at before significant control group adoption.

*No estimate mapped.*

### E54 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E55 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Junior Level vs Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E56 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E57 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E58 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E59 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_DiD | supporting | Table 6, col DiD Short Term, row Commits | Difference-in-differences |  | 9.43 |  |  |  |  |  | 4.24* | 4.24 | difference_in_differences | percent | 2.37 |  |  | * |  | mixed team-level and individual assignment | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |
| est_E59_WIV | main | Table 6, col WIV Short Term, row Commits | Weighted IV |  | 9.43 |  |  |  |  |  | 29.33 | 29.33 | regression_coefficient | percent | 18.41 |  |  |  |  | mixed team-level and individual assignment | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |

*Why est_E59_WIV is the main estimate:* The authors prefer the IV estimates for causal inference, as stated in the text.

### E60 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60_DiD | supporting | Table 6, col DiD Long Term, row Commits | Difference-in-differences |  | 9.43 |  |  |  |  |  | 7.13** | 7.13 | difference_in_differences | percent | 3.24 |  |  | ** |  | mixed team-level and individual assignment | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |
| est_E60_WIV | main | Table 6, col WIV Long Term, row Commits | Weighted IV |  | 9.43 |  |  |  |  |  | 14.83 | 14.83 | regression_coefficient | percent | 19.41 |  |  |  |  | mixed team-level and individual assignment | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |

*Why est_E60_WIV is the main estimate:* The authors prefer the IV estimates for causal inference, as stated in the text.

### E61 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61_DiD | supporting | Table 3, col Microsoft DiD, row Builds | Difference-in-differences |  | 7.76 |  |  |  |  |  | 7.11*** | 7.11 | difference_in_differences | percent | 2.65 |  |  | *** |  | mixed team-level and individual assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” |  |
| est_E61_WIV | main | Table 3, col Microsoft W-IV, row Builds | Weighted IV |  | 7.76 |  |  |  |  |  | 23.19 | 23.19 | regression_coefficient | percent | 14.2 |  |  |  |  | mixed team-level and individual assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” |  |
| est_E61_DiD_P | robustness | Table 9, col Microsoft DiD-P, row Builds | Poisson difference-in-differences |  | 7.76 |  |  |  |  |  | 7.25*** | 7.25 | regression_coefficient | percent | 2.74 |  |  | *** |  | mixed team-level and individual assignment | p. 35 ✓ “Builds \| 7.11*** \| 7.25*** \| 5.87 \| 23.19 \| 39.66*** \| 13.70 \| 96.05*** \| 92.40*** \| - \| - \| - \| - \| 8.23*** \| 7.56*** \| 49.66** \| 38.38***” |  |
| est_E61_IV | robustness | Table 9, col Microsoft IV, row Builds | Unweighted IV |  | 7.76 |  |  |  |  |  | 5.87 | 5.87 | regression_coefficient | percent | 27.25 |  |  |  |  | mixed team-level and individual assignment | p. 35 ✓ “Builds \| 7.11*** \| 7.25*** \| 5.87 \| 23.19 \| 39.66*** \| 13.70 \| 96.05*** \| 92.40*** \| - \| - \| - \| - \| 8.23*** \| 7.56*** \| 49.66** \| 38.38***” |  |

*Why est_E61_WIV is the main estimate:* The authors prefer the IV estimates for causal inference, as stated in the text.

### E62 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_ITT | supporting | Table 5, col Microsoft ITT, row Builds | ITT |  | 7.76 |  |  |  |  |  | 5.09 | 5.09 | regression_coefficient | percent | 4.22 |  |  |  |  | mixed team-level and individual assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |
| est_E62_IV | main | Table 5, col Microsoft IV, row Builds | IV |  | 7.76 |  |  |  |  |  | 28.89 | 28.89 | regression_coefficient | percent | 24.27 |  |  |  |  | mixed team-level and individual assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why est_E62_IV is the main estimate:* The authors prefer the IV estimates for causal inference, as stated in the text.

### E63 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure.

*No estimate mapped.*

### E64 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Long Tenure.

*No estimate mapped.*

### E65 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure vs Long Tenure.

*No estimate mapped.*

### E66 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level.

*No estimate mapped.*

### E67 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Senior Level.

*No estimate mapped.*

### E68 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level vs Senior Level.

*No estimate mapped.*

### E69 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity.

*No estimate mapped.*

### E70 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for High Pre-Productivity.

*No estimate mapped.*

### E71 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity vs High Pre-Productivity.

*No estimate mapped.*

### E72 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q1.

*No estimate mapped.*

### E73 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q2.

*No estimate mapped.*

### E74 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q3.

*No estimate mapped.*

### E75 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Tenure Q4.

*No estimate mapped.*

### E76 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q1.

*No estimate mapped.*

### E77 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q2.

*No estimate mapped.*

### E78 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q3.

*No estimate mapped.*

### E79 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Pre-Productivity Q4.

*No estimate mapped.*

### E80 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure, at before significant control group adoption.

*No estimate mapped.*

### E81 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E82 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Short Tenure vs Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E83 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level, at before significant control group adoption.

*No estimate mapped.*

### E84 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E85 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Junior Level vs Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E86 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E87 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E88 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E89 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_1 | supporting | Table 6, col DiD Short Term, row Builds | Difference-in-differences |  | 7.76 |  |  |  |  |  | 4.43* | 4.43 | regression_coefficient | percent | 2.57 |  |  | * |  | treatment assignment | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |
| E89_2 | main | Table 6, col WIV Short Term, row Builds | Weighted IV |  | 7.76 |  |  |  |  |  | 36.21 | 36.21 | regression_coefficient | percent | 22.21 |  |  |  |  | treatment assignment | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |

*Why E89_2 is the main estimate:* experimental IV estimates are preferred over DiD

### E90 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_1 | supporting | Table 6, col DiD Long Term, row Builds | Difference-in-differences |  | 7.76 |  |  |  |  |  | 7.46** | 7.46 | regression_coefficient | percent | 3.62 |  |  | ** |  | treatment assignment | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |
| E90_2 | main | Table 6, col WIV Long Term, row Builds | Weighted IV |  | 7.76 |  |  |  |  |  | 19.55 | 19.55 | regression_coefficient | percent | 23.58 |  |  |  |  | treatment assignment | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |

*Why E90_2 is the main estimate:* experimental IV estimates are preferred over DiD

### E91 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_1 | main | Table 3, col Microsoft W-IV, row Build Success Rate | Weighted IV |  | 0.72 |  |  |  |  |  | -1.34 | -1.34 | regression_coefficient | percent | 4.23 |  |  |  |  | treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |
| E91_2 | supporting | Table 3, col Microsoft DiD, row Build Success Rate | Difference-in-differences |  | 0.72 |  |  |  |  |  | -0.65 | -0.65 | regression_coefficient | percent | 0.79 |  |  |  |  | treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |
| E91_3 | robustness | Table 9, col Microsoft DiD-P, row Build Success Rate | Poisson difference-in-differences |  | 0.72 |  |  |  |  |  | -0.66 | -0.66 | regression_coefficient | percent | 0.78 |  |  |  |  | treatment assignment | p. 35 ✓ “Build Success -0.65 -0.66 3.92 -1.34 -20.72*** -19.59*** -18.10* -17.40** - - - - -1.13 -1.05 -5.39 -5.53” |  |
| E91_4 | robustness | Table 9, col Microsoft IV, row Build Success Rate | Unweighted IV |  | 0.72 |  |  |  |  |  | 3.92 | 3.92 | regression_coefficient | percent | 8.17 |  |  |  |  | treatment assignment | p. 35 ✓ “Build Success -0.65 -0.66 3.92 -1.34 -20.72*** -19.59*** -18.10* -17.40** - - - - -1.13 -1.05 -5.39 -5.53” |  |

*Why E91_1 is the main estimate:* the paper explicitly states W-IV is their preferred estimate

### E92 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_1 | main | Table 5, col Microsoft ITT, row Build Success Rate | Intention-to-treat |  | 0.72 |  |  |  |  |  | 0.33 | 0.33 | regression_coefficient | percent | 1.38 |  |  |  |  | treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |
| E92_2 | supporting | Table 5, col Microsoft IV, row Build Success Rate | IV using restricted sample |  | 0.72 |  |  |  |  |  | 1.81 | 1.81 | regression_coefficient | percent | 7.65 |  |  |  |  | treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why E92_1 is the main estimate:* the section and table focus on ITT estimates

### E93 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure.

*No estimate mapped.*

### E94 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Long Tenure.

*No estimate mapped.*

### E95 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure vs Long Tenure.

*No estimate mapped.*

### E96 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level.

*No estimate mapped.*

### E97 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Senior Level.

*No estimate mapped.*

### E98 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level vs Senior Level.

*No estimate mapped.*

### E99 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity.

*No estimate mapped.*

### E100 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for High Pre-Productivity.

*No estimate mapped.*

### E101 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity vs High Pre-Productivity.

*No estimate mapped.*

### E102 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q1.

*No estimate mapped.*

### E103 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q2.

*No estimate mapped.*

### E104 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q3.

*No estimate mapped.*

### E105 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Tenure Q4.

*No estimate mapped.*

### E106 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q1.

*No estimate mapped.*

### E107 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q2.

*No estimate mapped.*

### E108 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q3.

*No estimate mapped.*

### E109 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Pre-Productivity Q4.

*No estimate mapped.*

### E110 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure, at before significant control group adoption.

*No estimate mapped.*

### E111 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E112 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Short Tenure vs Long Tenure, at before significant control group adoption.

*No estimate mapped.*

### E113 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level, at before significant control group adoption.

*No estimate mapped.*

### E114 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E115 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Junior Level vs Senior Level, at before significant control group adoption.

*No estimate mapped.*

### E116 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E117 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E118 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, for Low Pre-Productivity vs High Pre-Productivity, at before significant control group adoption.

*No estimate mapped.*

### E119 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E119_1 | supporting | Table 6, col DiD Short Term, row Build Success Rate | Difference-in-differences |  | 0.72 |  |  |  |  |  | -1.17 | -1.17 | regression_coefficient | percent | 0.81 |  |  |  |  | treatment assignment | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |
| E119_2 | main | Table 6, col WIV Short Term, row Build Success Rate | Weighted IV |  | 0.72 |  |  |  |  |  | -5.47 | -5.47 | regression_coefficient | percent | 7.73 |  |  |  |  | treatment assignment | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |

*Why E119_2 is the main estimate:* experimental IV estimates are preferred over DiD

### E120 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E120_1 | supporting | Table 6, col DiD Long Term, row Build Success Rate | Difference-in-differences |  | 0.72 |  |  |  |  |  | -1.52 | -1.52 | regression_coefficient | percent | 0.97 |  |  |  |  | treatment assignment | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |
| E120_2 | main | Table 6, col WIV Long Term, row Build Success Rate | Weighted IV |  | 0.72 |  |  |  |  |  | 1.39 | 1.39 | regression_coefficient | percent | 6.57 |  |  |  |  | treatment assignment | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |

*Why E120_2 is the main estimate:* experimental IV estimates are preferred over DiD

### E121 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Approval Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E121_WIV | main | Table 4, col Weighted IV, row Approval Rate | Weighted IV, instrumenting adoption with assignment |  | 0.6 |  |  |  |  |  | 9.88*** | 9.88 | regression_coefficient | percent | 3.28 |  |  |  |  |  | p. 14 ✓ “Approval Rate \| 0.60 \| 3.78*** \| 24.02** \| 9.88***” | p. 13 ✓ “We ﬁnd that the approval rate of pull requests goes up by about 10%, suggesting that the code produced after adoption of Copilot is more likely to be merged into the main codebase, a positive signal of quality .” |
| E121_ITT | robustness | Table 4, col ITT, row Approval Rate | Intent-to-treat regression |  | 0.6 |  |  |  |  |  | 3.78*** | 3.78 | regression_coefficient | percent | 1.16 |  |  |  |  |  | p. 14 ✓ “Approval Rate \| 0.60 \| 3.78*** \| 24.02** \| 9.88***” |  |
| E121_IV | robustness | Table 4, col IV, row Approval Rate | Unweighted IV |  | 0.6 |  |  |  |  |  | 24.02** | 24.02 | regression_coefficient | percent | 11.54 |  |  |  |  |  | p. 14 ✓ “Approval Rate \| 0.60 \| 3.78*** \| 24.02** \| 9.88***” |  |

*Why E121_WIV is the main estimate:* The text features this weighted IV estimate as its preferred specification for quality.

### E122 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Any Approver?.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E122_WIV | main | Table 4, col Weighted IV, row Any Approver? | Weighted IV |  | 0.37 |  |  |  |  |  | 6.87* | 6.87 | regression_coefficient | percent | 4.08 |  |  |  |  |  | p. 14 ✓ “Any Approver? \| 0.37 \| 4.01** \| 17.83 \| 6.87*” |  |
| E122_ITT | robustness | Table 4, col ITT, row Any Approver? | Intent-to-treat regression |  | 0.37 |  |  |  |  |  | 4.01** | 4.01 | regression_coefficient | percent | 1.92 |  |  |  |  |  | p. 14 ✓ “Any Approver? \| 0.37 \| 4.01** \| 17.83 \| 6.87*” |  |
| E122_IV | robustness | Table 4, col IV, row Any Approver? | Unweighted IV |  | 0.37 |  |  |  |  |  | 17.83 | 17.83 | regression_coefficient | percent | 13.7 |  |  |  |  |  | p. 14 ✓ “Any Approver? \| 0.37 \| 4.01** \| 17.83 \| 6.87*” |  |

*Why E122_WIV is the main estimate:* The paper uses the weighted IV as its preferred specification.

### E123 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Comments Received.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E123_WIV | main | Table 4, col Weighted IV, row # Comments Received | Weighted IV |  | 0.92 |  |  |  |  |  | 22.65 | 22.65 | regression_coefficient | percent | 28.07 |  |  |  |  |  | p. 14 ✓ “# Comments Received \| 0.92 \| 11.98 \| 120.34 \| 22.65” |  |
| E123_ITT | robustness | Table 4, col ITT, row # Comments Received | Intent-to-treat regression |  | 0.92 |  |  |  |  |  | 11.98 | 11.98 | regression_coefficient | percent | 9.93 |  |  |  |  |  | p. 14 ✓ “# Comments Received \| 0.92 \| 11.98 \| 120.34 \| 22.65” |  |
| E123_IV | robustness | Table 4, col IV, row # Comments Received | Unweighted IV |  | 0.92 |  |  |  |  |  | 120.34 | 120.34 | regression_coefficient | percent | 73.55 |  |  |  |  |  | p. 14 ✓ “# Comments Received \| 0.92 \| 11.98 \| 120.34 \| 22.65” |  |

*Why E123_WIV is the main estimate:* The paper uses the weighted IV as its preferred specification.

### E124 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Conflicts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E124_WIV | main | Table 4, col Weighted IV, row # Conﬂicts | Weighted IV |  | 0.02 |  |  |  |  |  | 7.52 | 7.52 | regression_coefficient | percent | 50.16 |  |  |  |  |  | p. 14 ✓ “# Conﬂicts \| 0.02 \| -3.05 \| -126.81 \| 7.52” |  |
| E124_ITT | robustness | Table 4, col ITT, row # Conﬂicts | Intent-to-treat regression |  | 0.02 |  |  |  |  |  | -3.05 | -3.05 | regression_coefficient | percent | 15.66 |  |  |  |  |  | p. 14 ✓ “# Conﬂicts \| 0.02 \| -3.05 \| -126.81 \| 7.52” |  |
| E124_IV | robustness | Table 4, col IV, row # Conﬂicts | Unweighted IV |  | 0.02 |  |  |  |  |  | -126.81 | -126.81 | regression_coefficient | percent | 110.03 |  |  |  |  |  | p. 14 ✓ “# Conﬂicts \| 0.02 \| -3.05 \| -126.81 \| 7.52” |  |

*Why E124_WIV is the main estimate:* The paper uses the weighted IV as its preferred specification.

### E125 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Conflicts Per File.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E125_WIV | main | Table 4, col Weighted IV, row # Conﬂicts Per File | Weighted IV |  | 0.01 |  |  |  |  |  | -9.50 | -9.5 | regression_coefficient | percent | 23.92 |  |  |  |  |  | p. 14 ✓ “# Conﬂicts Per File \| 0.01 \| 1.65 \| -31.40 \| -9.50” |  |
| E125_ITT | robustness | Table 4, col ITT, row # Conﬂicts Per File | Intent-to-treat regression |  | 0.01 |  |  |  |  |  | 1.65 | 1.65 | regression_coefficient | percent | 6.8 |  |  |  |  |  | p. 14 ✓ “# Conﬂicts Per File \| 0.01 \| 1.65 \| -31.40 \| -9.50” |  |
| E125_IV | robustness | Table 4, col IV, row # Conﬂicts Per File | Unweighted IV |  | 0.01 |  |  |  |  |  | -31.40 | -31.4 | regression_coefficient | percent | 44.92 |  |  |  |  |  | p. 14 ✓ “# Conﬂicts Per File \| 0.01 \| 1.65 \| -31.40 \| -9.50” |  |

*Why E125_WIV is the main estimate:* The paper uses the weighted IV as its preferred specification.

### E126 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Hours To PR Completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E126_WIV | main | Table 4, col Weighted IV, row Hours To PR Completion | Weighted IV |  | 21.84 |  |  |  |  |  | -7.02 | -7.02 | regression_coefficient | percent | 25.27 |  |  |  |  |  | p. 14 ✓ “Hours To PR Completion \| 21.84 \| 8.74 \| 58.77 \| -7.02” |  |
| E126_ITT | robustness | Table 4, col ITT, row Hours To PR Completion | Intent-to-treat regression |  | 21.84 |  |  |  |  |  | 8.74 | 8.74 | regression_coefficient | percent | 8.05 |  |  |  |  |  | p. 14 ✓ “Hours To PR Completion \| 21.84 \| 8.74 \| 58.77 \| -7.02” |  |
| E126_IV | robustness | Table 4, col IV, row Hours To PR Completion | Unweighted IV |  | 21.84 |  |  |  |  |  | 58.77 | 58.77 | regression_coefficient | percent | 55.03 |  |  |  |  |  | p. 14 ✓ “Hours To PR Completion \| 21.84 \| 8.74 \| 58.77 \| -7.02” |  |

*Why E126_WIV is the main estimate:* The paper uses the weighted IV as its preferred specification.

### E127 — In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on cumulative rate of adoption.

*No estimate mapped.*

### E128 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on completed pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E128_WIV | main | Table 3, col Accenture W-IV, row Pull Requests | Weighted IV |  | 0.13 |  |  |  |  |  | 17.94 | 17.94 | regression_coefficient | percent | 18.72 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |
| E128_DiD | robustness | Table 3, col Accenture DiD, row Pull Requests | Difference-in-differences |  | 0.13 |  |  |  |  |  | 52.65*** | 52.65 | difference_in_differences | percent | 9.46 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |
| E128_DiDP | robustness | Table 9, col Accenture DiD-P, row Pull Requests | Poisson difference-in-differences |  | 0.13 |  |  |  |  |  | 22.54** | 22.54 | regression_coefficient | percent | 9.35 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38** \| 52.65*** \| 22.54** \| 15.97 \| 17.94 \| 1.70 \| 2.77 \| 54.03 \| 54.03 \| 6.24*** \| 5.23*** \| 18.73 \| 26.08**” |  |
| E128_IV | robustness | Table 9, col Accenture IV, row Pull Requests | Unweighted IV |  | 0.13 |  |  |  |  |  | 15.97 | 15.97 | regression_coefficient | percent | 21.26 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38** \| 52.65*** \| 22.54** \| 15.97 \| 17.94 \| 1.70 \| 2.77 \| 54.03 \| 54.03 \| 6.24*** \| 5.23*** \| 18.73 \| 26.08**” |  |

*Why E128_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E129 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on completed pull requests, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E129_IV | main | Table 5, col Accenture IV, row Pull Requests | Unweighted IV restricted to pre-adoption period |  | 0.13 |  |  |  |  |  | 18.65 | 18.65 | regression_coefficient | percent | 18.96 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |
| E129_ITT | robustness | Table 5, col Accenture ITT, row Pull Requests | ITT restricted to pre-adoption period |  | 0.13 |  |  |  |  |  | 9.41 | 9.41 | regression_coefficient | percent | 9.65 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why E129_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E130 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E130_WIV | main | Table 3, col Accenture W-IV, row Commits | Weighted IV |  | 2.56 |  |  |  |  |  | -4.48 | -4.48 | regression_coefficient | percent | 21.88 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” |  |
| E130_DiD | robustness | Table 3, col Accenture DiD, row Commits | Difference-in-differences |  | 2.56 |  |  |  |  |  | 12.85 | 12.85 | difference_in_differences | percent | 11.62 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” |  |
| E130_DiDP | robustness | Table 9, col Accenture DiD-P, row Commits | Poisson difference-in-differences |  | 2.56 |  |  |  |  |  | -8.67 | -8.67 | regression_coefficient | percent | 12.08 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Commits \| 7.03*** \| 6.42*** \| 5.54 \| 18.32 \| 12.85 \| -8.67 \| -3.60 \| -4.48 \| - \| - \| - \| - \| 7.25*** \| 5.82** \| 0.97 \| 13.55” |  |
| E130_IV | robustness | Table 9, col Accenture IV, row Commits | Unweighted IV |  | 2.56 |  |  |  |  |  | -3.60 | -3.6 | regression_coefficient | percent | 22.19 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Commits \| 7.03*** \| 6.42*** \| 5.54 \| 18.32 \| 12.85 \| -8.67 \| -3.60 \| -4.48 \| - \| - \| - \| - \| 7.25*** \| 5.82** \| 0.97 \| 13.55” |  |

*Why E130_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E131 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on commits, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E131_IV | main | Table 5, col Accenture IV, row Commits | Unweighted IV restricted to pre-adoption period |  | 2.56 |  |  |  |  |  | 3.28 | 3.28 | regression_coefficient | percent | 22.86 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |
| E131_ITT | robustness | Table 5, col Accenture ITT, row Commits | ITT restricted to pre-adoption period |  | 2.56 |  |  |  |  |  | 1.65 | 1.65 | regression_coefficient | percent | 11.54 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why E131_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E132 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E132_WIV | main | Table 3, col Accenture W-IV, row Builds | Weighted IV |  | 0.96 |  |  |  |  |  | 92.40*** | 92.4 | regression_coefficient | percent | 26.78 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” |  |
| E132_DiD | robustness | Table 3, col Accenture DiD, row Builds | Difference-in-differences |  | 0.96 |  |  |  |  |  | 39.66*** | 39.66 | difference_in_differences | percent | 14.03 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” |  |
| E132_DiDP | robustness | Table 9, col Accenture DiD-P, row Builds | Poisson difference-in-differences |  | 0.96 |  |  |  |  |  | 13.70 | 13.7 | regression_coefficient | percent | 12.1 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Builds \| 7.11*** \| 7.25*** \| 5.87 \| 23.19 \| 39.66*** \| 13.70 \| 96.05*** \| 92.40*** \| - \| - \| - \| - \| 8.23*** \| 7.56*** \| 49.66** \| 38.38***” |  |
| E132_IV | robustness | Table 9, col Accenture IV, row Builds | Unweighted IV |  | 0.96 |  |  |  |  |  | 96.05*** | 96.05 | regression_coefficient | percent | 28.05 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Builds \| 7.11*** \| 7.25*** \| 5.87 \| 23.19 \| 39.66*** \| 13.70 \| 96.05*** \| 92.40*** \| - \| - \| - \| - \| 8.23*** \| 7.56*** \| 49.66** \| 38.38***” |  |

*Why E132_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E133 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on builds, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E133_IV | main | Table 5, col Accenture IV, row Builds | Unweighted IV restricted to pre-adoption period |  | 0.96 |  |  |  |  |  | 111.90*** | 111.9 | regression_coefficient | percent | 27.77 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |
| E133_ITT | robustness | Table 5, col Accenture ITT, row Builds | ITT restricted to pre-adoption period |  | 0.96 |  |  |  |  |  | 56.45*** | 56.45 | regression_coefficient | percent | 13.79 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why E133_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E134 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on build success rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E134_WIV | main | Table 3, col Accenture W-IV, row Build Success Rate | Weighted IV |  | 0.51 |  |  |  |  |  | -17.40** | -17.4 | regression_coefficient | percent | 7.12 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |
| E134_DiD | robustness | Table 3, col Accenture DiD, row Build Success Rate | Difference-in-differences |  | 0.51 |  |  |  |  |  | -20.72*** | -20.72 | difference_in_differences | percent | 5.06 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |
| E134_DiDP | robustness | Table 9, col Accenture DiD-P, row Build Success Rate | Poisson difference-in-differences |  | 0.51 |  |  |  |  |  | -19.59*** | -19.59 | regression_coefficient | percent | 5.36 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Build Success -0.65 -0.66 3.92 -1.34 -20.72*** -19.59*** -18.10* -17.40** - - - - -1.13 -1.05 -5.39 -5.53” |  |
| E134_IV | robustness | Table 9, col Accenture IV, row Build Success Rate | Unweighted IV |  | 0.51 |  |  |  |  |  | -18.10* | -18.1 | regression_coefficient | percent | 9.55 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Build Success -0.65 -0.66 3.92 -1.34 -20.72*** -19.59*** -18.10* -17.40** - - - - -1.13 -1.05 -5.39 -5.53” |  |

*Why E134_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E135 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on build success rate, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E135_IV | main | Table 5, col Accenture IV, row Build Success Rate | Unweighted IV restricted to pre-adoption period |  | 0.51 |  |  |  |  |  | -17.24* | -17.24 | regression_coefficient | percent | 10.09 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |
| E135_ITT | robustness | Table 5, col Accenture ITT, row Build Success Rate | ITT restricted to pre-adoption period |  | 0.51 |  |  |  |  |  | -9.73* | -9.73 | regression_coefficient | percent | 5.73 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why E135_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E136 — In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on cumulative rate of adoption.

*No estimate mapped.*

### E137 — In Anonymous Company Experiment, Treatment (Anonymous) versus Control (Anonymous) on completed pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E137_WIV | main | Table 3, col Anon. Comp. W-IV, row Pull Requests | Weighted IV |  | 0.73 |  |  |  |  |  | 54.03 | 54.03 | regression_coefficient | percent | 42.63 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |
| E137_DiD | robustness | Table 3, col Anon. Comp. DiD, row Pull Requests | Difference-in-differences |  | 0.73 |  |  |  |  |  | 1.70 | 1.7 | difference_in_differences | percent | 2.47 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |
| E137_DiDP | robustness | Table 9, col Anon. Comp. DiD-P, row Pull Requests | Poisson difference-in-differences |  | 0.73 |  |  |  |  |  | 2.77 | 2.77 | regression_coefficient | percent | 2.35 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38** \| 52.65*** \| 22.54** \| 15.97 \| 17.94 \| 1.70 \| 2.77 \| 54.03 \| 54.03 \| 6.24*** \| 5.23*** \| 18.73 \| 26.08**” |  |
| E137_IV | robustness | Table 9, col Anon. Comp. IV, row Pull Requests | Unweighted IV |  | 0.73 |  |  |  |  |  | 54.03 | 54.03 | regression_coefficient | percent | 42.63 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38** \| 52.65*** \| 22.54** \| 15.97 \| 17.94 \| 1.70 \| 2.77 \| 54.03 \| 54.03 \| 6.24*** \| 5.23*** \| 18.73 \| 26.08**” |  |

*Why E137_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E138 — In Anonymous Company Experiment, Treatment (Anonymous) versus Control (Anonymous) on cumulative rate of adoption.

*No estimate mapped.*

### E139 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on completed pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E139_WIV | main | Table 3, col Pooled W-IV, row Pull Requests | Precision-weighted average of weighted IV estimates |  |  |  |  |  |  |  | 26.08** | 26.08 | regression_coefficient | percent | 10.3 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” | p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” |
| E139_DiD | robustness | Table 3, col Pooled DiD, row Pull Requests | Precision-weighted average of DiD estimates |  |  |  |  |  |  |  | 6.24*** | 6.24 | difference_in_differences | percent | 1.72 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |
| E139_DiDP | robustness | Table 9, col Pooled DiD-P, row Pull Requests | Precision-weighted average of Poisson DiD estimates |  |  |  |  |  |  |  | 5.23*** | 5.23 | regression_coefficient | percent | 1.69 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38** \| 52.65*** \| 22.54** \| 15.97 \| 17.94 \| 1.70 \| 2.77 \| 54.03 \| 54.03 \| 6.24*** \| 5.23*** \| 18.73 \| 26.08**” |  |
| E139_IV | robustness | Table 9, col Pooled IV, row Pull Requests | Precision-weighted average of unweighted IV estimates |  |  |  |  |  |  |  | 18.73 | 18.73 | regression_coefficient | percent | 15.1 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Pull Requests \| 7.63*** \| 6.81*** \| 10.53 \| 27.38** \| 52.65*** \| 22.54** \| 15.97 \| 17.94 \| 1.70 \| 2.77 \| 54.03 \| 54.03 \| 6.24*** \| 5.23*** \| 18.73 \| 26.08**” |  |

*Why E139_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E140 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E140_WIV | main | Table 3, col Pooled W-IV, row Commits | Precision-weighted average of weighted IV estimates |  |  |  |  |  |  |  | 13.55 | 13.55 | regression_coefficient | percent | 10.0 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” | p. 2 ✓ “When we look at outcomes of secondary interest, our results support this interpretation, with a 13.55% (SE: 10.0%) increase in the number of code updates (commits)...” |
| E140_DiD | robustness | Table 3, col Pooled DiD, row Commits | Precision-weighted average of DiD estimates |  |  |  |  |  |  |  | 7.25*** | 7.25 | difference_in_differences | percent | 2.28 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” |  |
| E140_DiDP | robustness | Table 9, col Pooled DiD-P, row Commits | Precision-weighted average of Poisson DiD estimates |  |  |  |  |  |  |  | 5.82** | 5.82 | regression_coefficient | percent | 2.41 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Commits \| 7.03*** \| 6.42*** \| 5.54 \| 18.32 \| 12.85 \| -8.67 \| -3.60 \| -4.48 \| - \| - \| - \| - \| 7.25*** \| 5.82** \| 0.97 \| 13.55” |  |
| E140_IV | robustness | Table 9, col Pooled IV, row Commits | Precision-weighted average of unweighted IV estimates |  |  |  |  |  |  |  | 0.97 | 0.97 | regression_coefficient | percent | 15.69 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Commits \| 7.03*** \| 6.42*** \| 5.54 \| 18.32 \| 12.85 \| -8.67 \| -3.60 \| -4.48 \| - \| - \| - \| - \| 7.25*** \| 5.82** \| 0.97 \| 13.55” |  |

*Why E140_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E141 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E141_WIV | main | Table 3, col Pooled W-IV, row Builds | Precision-weighted average of weighted IV estimates |  |  |  |  |  |  |  | 38.38*** | 38.38 | regression_coefficient | percent | 12.55 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” | p. 2 ✓ “...and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” |
| E141_DiD | robustness | Table 3, col Pooled DiD, row Builds | Precision-weighted average of DiD estimates |  |  |  |  |  |  |  | 8.23*** | 8.23 | difference_in_differences | percent | 2.6 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” |  |
| E141_DiDP | robustness | Table 9, col Pooled DiD-P, row Builds | Precision-weighted average of Poisson DiD estimates |  |  |  |  |  |  |  | 7.56*** | 7.56 | regression_coefficient | percent | 2.67 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Builds \| 7.11*** \| 7.25*** \| 5.87 \| 23.19 \| 39.66*** \| 13.70 \| 96.05*** \| 92.40*** \| - \| - \| - \| - \| 8.23*** \| 7.56*** \| 49.66** \| 38.38***” |  |
| E141_IV | robustness | Table 9, col Pooled IV, row Builds | Precision-weighted average of unweighted IV estimates |  |  |  |  |  |  |  | 49.66** | 49.66 | regression_coefficient | percent | 19.55 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Builds \| 7.11*** \| 7.25*** \| 5.87 \| 23.19 \| 39.66*** \| 13.70 \| 96.05*** \| 92.40*** \| - \| - \| - \| - \| 8.23*** \| 7.56*** \| 49.66** \| 38.38***” |  |

*Why E141_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E142 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on build success rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E142_WIV | main | Table 3, col Pooled W-IV, row Build Success Rate | Precision-weighted average of weighted IV estimates |  |  |  |  |  |  |  | -5.53 | -5.53 | regression_coefficient | percent | 3.64 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |
| E142_DiD | robustness | Table 3, col Pooled DiD, row Build Success Rate | Precision-weighted average of DiD estimates |  |  |  |  |  |  |  | -1.13 | -1.13 | difference_in_differences | percent | 0.78 |  |  |  |  | level of treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |
| E142_DiDP | robustness | Table 9, col Pooled DiD-P, row Build Success Rate | Precision-weighted average of Poisson DiD estimates |  |  |  |  |  |  |  | -1.05 | -1.05 | regression_coefficient | percent | 0.77 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Build Success -0.65 -0.66 3.92 -1.34 -20.72*** -19.59*** -18.10* -17.40** - - - - -1.13 -1.05 -5.39 -5.53” |  |
| E142_IV | robustness | Table 9, col Pooled IV, row Build Success Rate | Precision-weighted average of unweighted IV estimates |  |  |  |  |  |  |  | -5.39 | -5.39 | regression_coefficient | percent | 6.21 |  |  |  |  | level of treatment assignment | p. 35 ✓ “Build Success -0.65 -0.66 3.92 -1.34 -20.72*** -19.59*** -18.10* -17.40** - - - - -1.13 -1.05 -5.39 -5.53” |  |

*Why E142_WIV is the main estimate:* The paper identifies the weighted IV as its preferred specification.

### E143 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on completed pull requests, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E143_IV | main | Table 5, col Pooled IV, row Pull Requests | Precision-weighted average of IV estimates restricted to pre-adoption period |  |  |  |  |  |  |  | 20.16 | 20.16 | regression_coefficient | percent | 14.37 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |
| E143_ITT | robustness | Table 5, col Pooled ITT, row Pull Requests | Precision-weighted average of ITT estimates restricted to pre-adoption period |  |  |  |  |  |  |  | 4.66 | 4.66 | regression_coefficient | percent | 3.56 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why E143_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E144 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on commits, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E144_IV | main | Table 5, col Pooled IV, row Commits | Precision-weighted average of IV estimates restricted to pre-adoption period |  |  |  |  |  |  |  | 11.93 | 11.93 | regression_coefficient | percent | 14.81 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |
| E144_ITT | robustness | Table 5, col Pooled ITT, row Commits | Precision-weighted average of ITT estimates restricted to pre-adoption period |  |  |  |  |  |  |  | 3.08 | 3.08 | regression_coefficient | percent | 3.26 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why E144_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E145 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on builds, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E145_IV | main | Table 5, col Pooled IV, row Builds | Precision-weighted average of IV estimates restricted to pre-adoption period |  |  |  |  |  |  |  | 64.84*** | 64.84 | regression_coefficient | percent | 18.27 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |
| E145_ITT | robustness | Table 5, col Pooled ITT, row Builds | Precision-weighted average of ITT estimates restricted to pre-adoption period |  |  |  |  |  |  |  | 9.49** | 9.49 | regression_coefficient | percent | 4.04 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why E145_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E146 — In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on build success rate, at before significant control group adoption.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E146_IV | main | Table 5, col Pooled IV, row Build Success Rate | Precision-weighted average of IV estimates restricted to pre-adoption period |  |  |  |  |  |  |  | -5.14 | -5.14 | regression_coefficient | percent | 6.1 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |
| E146_ITT | robustness | Table 5, col Pooled ITT, row Build Success Rate | Precision-weighted average of ITT estimates restricted to pre-adoption period |  |  |  |  |  |  |  | -0.22 | -0.22 | regression_coefficient | percent | 1.34 |  |  |  |  | level of treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why E146_IV is the main estimate:* The text emphasizes IV for estimating the effect for adopters.

### E147 — In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on completed pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E147_WIV | main | Table 8, col Accenture #1, row Pull Requests | Weighted IV with imputed control adoption |  | 0.08 |  |  |  |  |  | -39.18 | -39.18 | regression_coefficient | percent | 36.78 |  |  |  |  | developer | p. 33 ✓ “Pull Requests \| -39.18” | p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we ﬁnd a negative and statistically insigniﬁcant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” |

*Why E147_WIV is the main estimate:* This is the only estimate presented in this table.

### E148 — In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E148_WIV | main | Table 8, col Accenture #1, row Commits | Weighted IV with imputed control adoption |  | 6.28 |  |  |  |  |  | 43.04 | 43.04 | regression_coefficient | percent | 38.8 |  |  |  |  | developer | p. 33 ✓ “Commits \| 43.04” | p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically signiﬁcant.” |

*Why E148_WIV is the main estimate:* This is the only estimate presented in this table.

### E149 — In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E149_WIV | main | Table 8, col Accenture #1, row Builds | Weighted IV with imputed control adoption |  | 5.32 |  |  |  |  |  | 12.33 | 12.33 | regression_coefficient | percent | 53.6 |  |  |  |  | developer | p. 33 ✓ “Builds \| 12.33” | p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically signiﬁcant.” |

*Why E149_WIV is the main estimate:* This is the only estimate presented in this table.

### E150 — In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on build success rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E150_WIV | main | Table 8, col Accenture #1, row Build Success Rate | Weighted IV with imputed control adoption |  | 0.49 |  |  |  |  |  | -0.99 | -0.99 | regression_coefficient | percent | 16.51 |  |  |  |  | developer | p. 33 ✓ “Build Success Rate \| -0.99” |  |

*Why E150_WIV is the main estimate:* This is the only estimate presented in this table.

### E151 — In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on cumulative rate of adoption.

*No estimate mapped.*

### Estimands without a number

- E3: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E4: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E5: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E6: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E7: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E8: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E9: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E10: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E11: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E12: Figure 12 does not print numerical point estimates or standard errors.
- E13: Figure 12 does not print numerical point estimates or standard errors.
- E14: Figure 12 does not print numerical point estimates or standard errors.
- E15: Figure 12 does not print numerical point estimates or standard errors.
- E16: Figure 12 does not print numerical point estimates or standard errors.
- E17: Figure 12 does not print numerical point estimates or standard errors.
- E18: Figure 12 does not print numerical point estimates or standard errors.
- E19: Figure 12 does not print numerical point estimates or standard errors.
- E20: Figure 7 does not print numerical point estimates or standard errors.
- E21: Figure 7 does not print numerical point estimates or standard errors.
- E22: Figure 7 does not print numerical point estimates or standard errors.
- E23: Figure 7 does not print numerical point estimates or standard errors.
- E24: Figure 7 does not print numerical point estimates or standard errors.
- E25: Figure 7 does not print numerical point estimates or standard errors.
- E26: Figure 7 does not print numerical point estimates or standard errors.
- E27: Figure 7 does not print numerical point estimates or standard errors.
- E28: Figure 7 does not print numerical point estimates or standard errors.
- E33: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E34: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E35: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E36: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E37: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E38: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E39: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E40: Figure 6 and Figure 10 do not print numerical point estimates or standard errors.
- E41: The figure presents a chart without numerical labels for the estimates.
- E42: The figure presents a chart without numerical labels for the estimates.
- E43: The figure presents a chart without numerical labels for the estimates.
- E44: The figure presents a chart without numerical labels for the estimates.
- E45: The figure presents a chart without numerical labels for the estimates.
- E46: The figure presents a chart without numerical labels for the estimates.
- E47: The figure presents a chart without numerical labels for the estimates.
- E48: The figure presents a chart without numerical labels for the estimates.
- E49: The figure presents a chart without numerical labels for the estimates.
- E50: The figure presents a chart without numerical labels for the estimates.
- E51: The figure presents a chart without numerical labels for the estimates.
- E52: The figure presents a chart without numerical labels for the estimates.
- E53: The figure presents a chart without numerical labels for the estimates.
- E54: The figure presents a chart without numerical labels for the estimates.
- E55: The figure presents a chart without numerical labels for the estimates.
- E56: The figure presents a chart without numerical labels for the estimates.
- E57: The figure presents a chart without numerical labels for the estimates.
- E58: The figure presents a chart without numerical labels for the estimates.
- E63: The figure presents a chart without numerical labels for the estimates.
- E64: The figure presents a chart without numerical labels for the estimates.
- E65: The figure presents a chart without numerical labels for the estimates.
- E66: The figure presents a chart without numerical labels for the estimates.
- E67: The figure presents a chart without numerical labels for the estimates.
- E68: The figure presents a chart without numerical labels for the estimates.
- E69: The figure presents a chart without numerical labels for the estimates.
- E70: The figure presents a chart without numerical labels for the estimates.
- E71: The figure presents a chart without numerical labels for the estimates.
- E72: The figure presents a chart without numerical labels for the estimates.
- E73: The figure presents a chart without numerical labels for the estimates.
- E74: The figure presents a chart without numerical labels for the estimates.
- E75: The figure presents a chart without numerical labels for the estimates.
- E76: The figure presents a chart without numerical labels for the estimates.
- E77: The figure presents a chart without numerical labels for the estimates.
- E78: The figure presents a chart without numerical labels for the estimates.
- E79: The figure presents a chart without numerical labels for the estimates.
- E80: The figure presents a chart without numerical labels for the estimates.
- E81: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E82: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E83: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E84: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E85: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E86: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E87: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E88: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E93: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E94: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E95: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E96: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E97: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E98: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E99: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E100: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E101: Figures 6 and 10 display estimates visually without printing the numbers, and the text does not state them for Build Success Rate.
- E102: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E103: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E104: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E105: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E106: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E107: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E108: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E109: Figure 12 displays estimates visually without printing the numbers, and the text does not state them.
- E110: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E111: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E112: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E113: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E114: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E115: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E116: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E117: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E118: Figure 7 displays estimates visually without printing the numbers, and the text does not state them.
- E127: Figure 2 prints no numbers, and the text quotes isolated per-arm points but no single effect.
- E136: Figure 2 prints no numbers, and the text quotes isolated per-arm points but no single effect.
- E138: Figure 2 prints no numbers, and the text quotes isolated per-arm points but no single effect.
- E151: Figure 8 prints no numbers, and the text quotes no single effect.

*Pass c was asked in 4 request(s) of 40, 40, 40, 31 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 10 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["private_admin_data"] (p. 6 ✓) |
| period_start_year | 2022 (p. 5 ✓) |
| period_start_month | 1 |
| period_end_year | 2024 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 5120 (p. 5 ✓) |
| preregistered | "no" (p. 28 ✓) |
| preregistration_id | "AEARCTR-0014530" (p. 1 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper analyzes three separate field RCTs at Microsoft, Accenture, and an anonymous company. The main estimates use assignment as an IV for adoption." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "building a wide range of software within Microsoft" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Experiment at Microsoft" |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Microsoft)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Did not receive initial access or communication about GitHub Copilot." (p. 5 ✓) |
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
| arm_label | "Treatment (Microsoft)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 880 (p. 5 ✓) |
| arm_description | "Received email informing them of the opportunity to sign up for GitHub Copilot." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "client projects across various industries" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 30 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Accenture)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "Accenture offices located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Did not receive access to Copilot until December 2023." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treatment (Accenture)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Accenture offices located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | 196 (p. 6 ✓) |
| arm_description | "Informed via email they were eligible for Copilot and participated in a training session." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "software developers at Anonymous Company" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Staggered rollout." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control (Anonymous)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot." (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Did not receive access during the earlier waves of the staggered rollout." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treatment (Anonymous)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot." (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Granted access to Copilot in earlier waves of the rollout." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Pooled Analysis across companies" |
| task_label | null (p. 12 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | null (p. 12 ✓) |
| task_embodiment | null (p. 12 ✓) |
| task_notes | "Precision-weighted average of estimates across the three experiments." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Control (Pooled)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Control conditions pooled across the three experiments." (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Treatment (Pooled)" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Treatment conditions pooled across the three experiments." (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "First Accenture Experiment" |
| task_label | "programming" (p. 33 ✓) |
| soc_major_group | "15" (p. 33 ✓) |
| task_structure | "open_ended" (p. 30 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Abandoned experiment." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Control (Accenture 1)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 32 ✓) |
| sample_population | "204 developers who were not let go" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 33 ✓) |
| sample_expertise | "expert" (p. 33 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["online, unspecified"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "No Copilot access; assumed zero adoption until October 2023 due to missing data." (p. 32 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 32 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Treatment (Accenture 1)" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "204 developers who were not let go" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 33 ✓) |
| sample_expertise | "expert" (p. 33 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["online, unspecified"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "Assigned to receive Copilot access in the first Accenture experiment." (p. 32 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 32 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 32 ✓) |

## The assembled record and its checks

5 task(s), 10 arm(s), 157 result row(s) (43 reference-arm rows, 78 marked main). Quotes found: 435/435.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | completed pull requests | full sample |  | reference | ✓ |  | 0.86 |  |  |  |  | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample |  | main | ✓ |  |  |  | 27.38** | 12.88 | ** | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample |  | supporting |  |  |  |  | 7.63*** | 2.49 | *** | Table 3, col Microsoft DiD, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample |  | robustness |  |  |  |  | 6.81*** | 2.52 | *** | Table 9, col Microsoft DiD-P, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample |  | robustness |  |  |  |  | 10.53 | 24.82 |  | Table 9, col Microsoft IV, row Pull Requests |
| T1 | C |  | completed pull requests | full sample | before significant control group adoption | reference | ✓ |  | 0.86 |  |  |  |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample | before significant control group adoption | main | ✓ |  |  |  | 3.91 | 3.83 |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample | before significant control group adoption | supporting |  |  |  |  | 22.19 | 22.02 |  | Table 5, col Microsoft IV, row Pull Requests |
| T1 | C |  | completed pull requests | full sample | Short Term | reference | ✓ |  | 0.86 |  |  |  |  | Table 6, col WIV Short Term, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample | Short Term | main | ✓ |  |  |  | 32.39* | 18.39 | * | Table 6, col WIV Short Term, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample | Short Term | supporting |  |  |  |  | 2.16 | 2.45 |  | Table 6, col DiD Short Term, row Pull Requests |
| T1 | C |  | completed pull requests | full sample | Long Term | reference | ✓ |  | 0.86 |  |  |  |  | Table 6, col WIV Long Term, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample | Long Term | main | ✓ |  |  |  | 31.51 | 22.17 |  | Table 6, col WIV Long Term, row Pull Requests |
| T1 | T1 | C | completed pull requests | full sample | Long Term | supporting |  |  |  |  | 10.55*** | 3.35 | *** | Table 6, col DiD Long Term, row Pull Requests |
| T1 | C |  | commits | full sample |  | reference | ✓ |  | 9.43 |  |  |  |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | commits | full sample |  | main | ✓ |  |  |  | 18.32 | 11.25 |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | commits | full sample |  | supporting |  |  |  |  | 7.03*** | 2.32 | *** | Table 3, col Microsoft DiD, row Commits |
| T1 | T1 | C | commits | full sample |  | robustness |  |  |  |  | 6.42*** | 2.46 | *** | Table 9, col Microsoft DiD-P, row Commits |
| T1 | T1 | C | commits | full sample |  | robustness |  |  |  |  | 5.54 | 22.2 |  | Table 9, col Microsoft IV, row Commits |
| T1 | C |  | commits | full sample | before significant control group adoption | reference | ✓ |  | 9.43 |  |  |  |  | Table 5, col Microsoft ITT, row Commits |
| T1 | T1 | C | commits | full sample | before significant control group adoption | main | ✓ |  |  |  | 3.20 | 3.4 |  | Table 5, col Microsoft ITT, row Commits |
| T1 | T1 | C | commits | full sample | before significant control group adoption | supporting |  |  |  |  | 18.19 | 19.45 |  | Table 5, col Microsoft IV, row Commits |
| T1 | C |  | commits | full sample | Short Term | reference |  |  | 9.43 |  |  |  |  | Table 6, col DiD Short Term, row Commits |
| T1 | T1 | C | commits | full sample | Short Term | supporting |  |  |  |  | 4.24* | 2.37 | * | Table 6, col DiD Short Term, row Commits |
| T1 | T1 | C | commits | full sample | Short Term | main | ✓ |  |  |  | 29.33 | 18.41 |  | Table 6, col WIV Short Term, row Commits |
| T1 | C |  | commits | full sample | Long Term | reference |  |  | 9.43 |  |  |  |  | Table 6, col DiD Long Term, row Commits |
| T1 | T1 | C | commits | full sample | Long Term | supporting |  |  |  |  | 7.13** | 3.24 | ** | Table 6, col DiD Long Term, row Commits |
| T1 | T1 | C | commits | full sample | Long Term | main | ✓ |  |  |  | 14.83 | 19.41 |  | Table 6, col WIV Long Term, row Commits |
| T1 | C |  | builds | full sample |  | reference |  |  | 7.76 |  |  |  |  | Table 3, col Microsoft DiD, row Builds |
| T1 | T1 | C | builds | full sample |  | supporting |  |  |  |  | 7.11*** | 2.65 | *** | Table 3, col Microsoft DiD, row Builds |
| T1 | T1 | C | builds | full sample |  | main | ✓ |  |  |  | 23.19 | 14.2 |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | T1 | C | builds | full sample |  | robustness |  |  |  |  | 7.25*** | 2.74 | *** | Table 9, col Microsoft DiD-P, row Builds |
| T1 | T1 | C | builds | full sample |  | robustness |  |  |  |  | 5.87 | 27.25 |  | Table 9, col Microsoft IV, row Builds |
| T1 | C |  | builds | full sample | before significant control group adoption | reference |  |  | 7.76 |  |  |  |  | Table 5, col Microsoft ITT, row Builds |
| T1 | T1 | C | builds | full sample | before significant control group adoption | supporting |  |  |  |  | 5.09 | 4.22 |  | Table 5, col Microsoft ITT, row Builds |
| T1 | T1 | C | builds | full sample | before significant control group adoption | main | ✓ |  |  |  | 28.89 | 24.27 |  | Table 5, col Microsoft IV, row Builds |
| T1 | C |  | builds | full sample | Short Term | reference |  |  | 7.76 |  |  |  |  | Table 6, col DiD Short Term, row Builds |
| T1 | T1 | C | builds | full sample | Short Term | supporting |  |  |  |  | 4.43* | 2.57 | * | Table 6, col DiD Short Term, row Builds |
| T1 | T1 | C | builds | full sample | Short Term | main | ✓ |  |  |  | 36.21 | 22.21 |  | Table 6, col WIV Short Term, row Builds |
| T1 | C |  | builds | full sample | Long Term | reference |  |  | 7.76 |  |  |  |  | Table 6, col DiD Long Term, row Builds |
| T1 | T1 | C | builds | full sample | Long Term | supporting |  |  |  |  | 7.46** | 3.62 | ** | Table 6, col DiD Long Term, row Builds |
| T1 | T1 | C | builds | full sample | Long Term | main | ✓ |  |  |  | 19.55 | 23.58 |  | Table 6, col WIV Long Term, row Builds |
| T1 | C |  | build success rate | full sample |  | reference | ✓ |  | 0.72 |  |  |  |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample |  | main | ✓ |  |  |  | -1.34 | 4.23 |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample |  | supporting |  |  |  |  | -0.65 | 0.79 |  | Table 3, col Microsoft DiD, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample |  | robustness |  |  |  |  | -0.66 | 0.78 |  | Table 9, col Microsoft DiD-P, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample |  | robustness |  |  |  |  | 3.92 | 8.17 |  | Table 9, col Microsoft IV, row Build Success Rate |
| T1 | C |  | build success rate | full sample | before significant control group adoption | reference | ✓ |  | 0.72 |  |  |  |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample | before significant control group adoption | main | ✓ |  |  |  | 0.33 | 1.38 |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample | before significant control group adoption | supporting |  |  |  |  | 1.81 | 7.65 |  | Table 5, col Microsoft IV, row Build Success Rate |
| T1 | C |  | build success rate | full sample | Short Term | reference |  |  | 0.72 |  |  |  |  | Table 6, col DiD Short Term, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample | Short Term | supporting |  |  |  |  | -1.17 | 0.81 |  | Table 6, col DiD Short Term, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample | Short Term | main | ✓ |  |  |  | -5.47 | 7.73 |  | Table 6, col WIV Short Term, row Build Success Rate |
| T1 | C |  | build success rate | full sample | Long Term | reference |  |  | 0.72 |  |  |  |  | Table 6, col DiD Long Term, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample | Long Term | supporting |  |  |  |  | -1.52 | 0.97 |  | Table 6, col DiD Long Term, row Build Success Rate |
| T1 | T1 | C | build success rate | full sample | Long Term | main | ✓ |  |  |  | 1.39 | 6.57 |  | Table 6, col WIV Long Term, row Build Success Rate |
| T1 | C |  | Approval Rate | full sample |  | reference | ✓ |  | 0.6 |  |  |  |  | Table 4, col Weighted IV, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | main | ✓ |  |  |  | 9.88*** | 3.28 |  | Table 4, col Weighted IV, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | robustness |  |  |  |  | 3.78*** | 1.16 |  | Table 4, col ITT, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | robustness |  |  |  |  | 24.02** | 11.54 |  | Table 4, col IV, row Approval Rate |
| T1 | C |  | Any Approver? | full sample |  | reference | ✓ |  | 0.37 |  |  |  |  | Table 4, col Weighted IV, row Any Approver? |
| T1 | T1 | C | Any Approver? | full sample |  | main | ✓ |  |  |  | 6.87* | 4.08 |  | Table 4, col Weighted IV, row Any Approver? |
| T1 | T1 | C | Any Approver? | full sample |  | robustness |  |  |  |  | 4.01** | 1.92 |  | Table 4, col ITT, row Any Approver? |
| T1 | T1 | C | Any Approver? | full sample |  | robustness |  |  |  |  | 17.83 | 13.7 |  | Table 4, col IV, row Any Approver? |
| T1 | C |  | # Comments Received | full sample |  | reference | ✓ |  | 0.92 |  |  |  |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | T1 | C | # Comments Received | full sample |  | main | ✓ |  |  |  | 22.65 | 28.07 |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | T1 | C | # Comments Received | full sample |  | robustness |  |  |  |  | 11.98 | 9.93 |  | Table 4, col ITT, row # Comments Received |
| T1 | T1 | C | # Comments Received | full sample |  | robustness |  |  |  |  | 120.34 | 73.55 |  | Table 4, col IV, row # Comments Received |
| T1 | C |  | # Conflicts | full sample |  | reference | ✓ |  | 0.02 |  |  |  |  | Table 4, col Weighted IV, row # Conﬂicts |
| T1 | T1 | C | # Conflicts | full sample |  | main | ✓ |  |  |  | 7.52 | 50.16 |  | Table 4, col Weighted IV, row # Conﬂicts |
| T1 | T1 | C | # Conflicts | full sample |  | robustness |  |  |  |  | -3.05 | 15.66 |  | Table 4, col ITT, row # Conﬂicts |
| T1 | T1 | C | # Conflicts | full sample |  | robustness |  |  |  |  | -126.81 | 110.03 |  | Table 4, col IV, row # Conﬂicts |
| T1 | C |  | # Conflicts Per File | full sample |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 4, col Weighted IV, row # Conﬂicts Per File |
| T1 | T1 | C | # Conflicts Per File | full sample |  | main | ✓ |  |  |  | -9.50 | 23.92 |  | Table 4, col Weighted IV, row # Conﬂicts Per File |
| T1 | T1 | C | # Conflicts Per File | full sample |  | robustness |  |  |  |  | 1.65 | 6.8 |  | Table 4, col ITT, row # Conﬂicts Per File |
| T1 | T1 | C | # Conflicts Per File | full sample |  | robustness |  |  |  |  | -31.40 | 44.92 |  | Table 4, col IV, row # Conﬂicts Per File |
| T1 | C |  | Hours To PR Completion | full sample |  | reference | ✓ |  | 21.84 |  |  |  |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | full sample |  | main | ✓ |  |  |  | -7.02 | 25.27 |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | full sample |  | robustness |  |  |  |  | 8.74 | 8.05 |  | Table 4, col ITT, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | full sample |  | robustness |  |  |  |  | 58.77 | 55.03 |  | Table 4, col IV, row Hours To PR Completion |
| T2 | C2 |  | completed pull requests | full sample |  | reference | ✓ |  | 0.13 |  |  |  |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T2 | C2 | completed pull requests | full sample |  | main | ✓ |  |  |  | 17.94 | 18.72 |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T2 | C2 | completed pull requests | full sample |  | robustness |  |  |  |  | 52.65*** | 9.46 |  | Table 3, col Accenture DiD, row Pull Requests |
| T2 | T2 | C2 | completed pull requests | full sample |  | robustness |  |  |  |  | 22.54** | 9.35 |  | Table 9, col Accenture DiD-P, row Pull Requests |
| T2 | T2 | C2 | completed pull requests | full sample |  | robustness |  |  |  |  | 15.97 | 21.26 |  | Table 9, col Accenture IV, row Pull Requests |
| T2 | C2 |  | completed pull requests | full sample | before significant control group adoption | reference | ✓ |  | 0.13 |  |  |  |  | Table 5, col Accenture IV, row Pull Requests |
| T2 | T2 | C2 | completed pull requests | full sample | before significant control group adoption | main | ✓ |  |  |  | 18.65 | 18.96 |  | Table 5, col Accenture IV, row Pull Requests |
| T2 | T2 | C2 | completed pull requests | full sample | before significant control group adoption | robustness |  |  |  |  | 9.41 | 9.65 |  | Table 5, col Accenture ITT, row Pull Requests |
| T2 | C2 |  | commits | full sample |  | reference | ✓ |  | 2.56 |  |  |  |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T2 | C2 | commits | full sample |  | main | ✓ |  |  |  | -4.48 | 21.88 |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T2 | C2 | commits | full sample |  | robustness |  |  |  |  | 12.85 | 11.62 |  | Table 3, col Accenture DiD, row Commits |
| T2 | T2 | C2 | commits | full sample |  | robustness |  |  |  |  | -8.67 | 12.08 |  | Table 9, col Accenture DiD-P, row Commits |
| T2 | T2 | C2 | commits | full sample |  | robustness |  |  |  |  | -3.60 | 22.19 |  | Table 9, col Accenture IV, row Commits |
| T2 | C2 |  | commits | full sample | before significant control group adoption | reference | ✓ |  | 2.56 |  |  |  |  | Table 5, col Accenture IV, row Commits |
| T2 | T2 | C2 | commits | full sample | before significant control group adoption | main | ✓ |  |  |  | 3.28 | 22.86 |  | Table 5, col Accenture IV, row Commits |
| T2 | T2 | C2 | commits | full sample | before significant control group adoption | robustness |  |  |  |  | 1.65 | 11.54 |  | Table 5, col Accenture ITT, row Commits |
| T2 | C2 |  | builds | full sample |  | reference | ✓ |  | 0.96 |  |  |  |  | Table 3, col Accenture W-IV, row Builds |
| T2 | T2 | C2 | builds | full sample |  | main | ✓ |  |  |  | 92.40*** | 26.78 |  | Table 3, col Accenture W-IV, row Builds |
| T2 | T2 | C2 | builds | full sample |  | robustness |  |  |  |  | 39.66*** | 14.03 |  | Table 3, col Accenture DiD, row Builds |
| T2 | T2 | C2 | builds | full sample |  | robustness |  |  |  |  | 13.70 | 12.1 |  | Table 9, col Accenture DiD-P, row Builds |
| T2 | T2 | C2 | builds | full sample |  | robustness |  |  |  |  | 96.05*** | 28.05 |  | Table 9, col Accenture IV, row Builds |
| T2 | C2 |  | builds | full sample | before significant control group adoption | reference | ✓ |  | 0.96 |  |  |  |  | Table 5, col Accenture IV, row Builds |
| T2 | T2 | C2 | builds | full sample | before significant control group adoption | main | ✓ |  |  |  | 111.90*** | 27.77 |  | Table 5, col Accenture IV, row Builds |
| T2 | T2 | C2 | builds | full sample | before significant control group adoption | robustness |  |  |  |  | 56.45*** | 13.79 |  | Table 5, col Accenture ITT, row Builds |
| T2 | C2 |  | build success rate | full sample |  | reference | ✓ |  | 0.51 |  |  |  |  | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T2 | C2 | build success rate | full sample |  | main | ✓ |  |  |  | -17.40** | 7.12 |  | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T2 | C2 | build success rate | full sample |  | robustness |  |  |  |  | -20.72*** | 5.06 |  | Table 3, col Accenture DiD, row Build Success Rate |
| T2 | T2 | C2 | build success rate | full sample |  | robustness |  |  |  |  | -19.59*** | 5.36 |  | Table 9, col Accenture DiD-P, row Build Success Rate |
| T2 | T2 | C2 | build success rate | full sample |  | robustness |  |  |  |  | -18.10* | 9.55 |  | Table 9, col Accenture IV, row Build Success Rate |
| T2 | C2 |  | build success rate | full sample | before significant control group adoption | reference | ✓ |  | 0.51 |  |  |  |  | Table 5, col Accenture IV, row Build Success Rate |
| T2 | T2 | C2 | build success rate | full sample | before significant control group adoption | main | ✓ |  |  |  | -17.24* | 10.09 |  | Table 5, col Accenture IV, row Build Success Rate |
| T2 | T2 | C2 | build success rate | full sample | before significant control group adoption | robustness |  |  |  |  | -9.73* | 5.73 |  | Table 5, col Accenture ITT, row Build Success Rate |
| T3 | C3 |  | completed pull requests | full sample |  | reference | ✓ |  | 0.73 |  |  |  |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T3 | C3 | completed pull requests | full sample |  | main | ✓ |  |  |  | 54.03 | 42.63 |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T3 | C3 | completed pull requests | full sample |  | robustness |  |  |  |  | 1.70 | 2.47 |  | Table 3, col Anon. Comp. DiD, row Pull Requests |
| T3 | T3 | C3 | completed pull requests | full sample |  | robustness |  |  |  |  | 2.77 | 2.35 |  | Table 9, col Anon. Comp. DiD-P, row Pull Requests |
| T3 | T3 | C3 | completed pull requests | full sample |  | robustness |  |  |  |  | 54.03 | 42.63 |  | Table 9, col Anon. Comp. IV, row Pull Requests |
| T4 | C4 |  | completed pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Pull Requests |
| T4 | T4 | C4 | completed pull requests | full sample |  | main | ✓ |  |  |  | 26.08** | 10.3 |  | Table 3, col Pooled W-IV, row Pull Requests |
| T4 | T4 | C4 | completed pull requests | full sample |  | robustness |  |  |  |  | 6.24*** | 1.72 |  | Table 3, col Pooled DiD, row Pull Requests |
| T4 | T4 | C4 | completed pull requests | full sample |  | robustness |  |  |  |  | 5.23*** | 1.69 |  | Table 9, col Pooled DiD-P, row Pull Requests |
| T4 | T4 | C4 | completed pull requests | full sample |  | robustness |  |  |  |  | 18.73 | 15.1 |  | Table 9, col Pooled IV, row Pull Requests |
| T4 | C4 |  | commits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Commits |
| T4 | T4 | C4 | commits | full sample |  | main | ✓ |  |  |  | 13.55 | 10.0 |  | Table 3, col Pooled W-IV, row Commits |
| T4 | T4 | C4 | commits | full sample |  | robustness |  |  |  |  | 7.25*** | 2.28 |  | Table 3, col Pooled DiD, row Commits |
| T4 | T4 | C4 | commits | full sample |  | robustness |  |  |  |  | 5.82** | 2.41 |  | Table 9, col Pooled DiD-P, row Commits |
| T4 | T4 | C4 | commits | full sample |  | robustness |  |  |  |  | 0.97 | 15.69 |  | Table 9, col Pooled IV, row Commits |
| T4 | C4 |  | builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Builds |
| T4 | T4 | C4 | builds | full sample |  | main | ✓ |  |  |  | 38.38*** | 12.55 |  | Table 3, col Pooled W-IV, row Builds |
| T4 | T4 | C4 | builds | full sample |  | robustness |  |  |  |  | 8.23*** | 2.6 |  | Table 3, col Pooled DiD, row Builds |
| T4 | T4 | C4 | builds | full sample |  | robustness |  |  |  |  | 7.56*** | 2.67 |  | Table 9, col Pooled DiD-P, row Builds |
| T4 | T4 | C4 | builds | full sample |  | robustness |  |  |  |  | 49.66** | 19.55 |  | Table 9, col Pooled IV, row Builds |
| T4 | C4 |  | build success rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T4 | T4 | C4 | build success rate | full sample |  | main | ✓ |  |  |  | -5.53 | 3.64 |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T4 | T4 | C4 | build success rate | full sample |  | robustness |  |  |  |  | -1.13 | 0.78 |  | Table 3, col Pooled DiD, row Build Success Rate |
| T4 | T4 | C4 | build success rate | full sample |  | robustness |  |  |  |  | -1.05 | 0.77 |  | Table 9, col Pooled DiD-P, row Build Success Rate |
| T4 | T4 | C4 | build success rate | full sample |  | robustness |  |  |  |  | -5.39 | 6.21 |  | Table 9, col Pooled IV, row Build Success Rate |
| T4 | C4 |  | completed pull requests | full sample | before significant control group adoption | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Pull Requests |
| T4 | T4 | C4 | completed pull requests | full sample | before significant control group adoption | main | ✓ |  |  |  | 20.16 | 14.37 |  | Table 5, col Pooled IV, row Pull Requests |
| T4 | T4 | C4 | completed pull requests | full sample | before significant control group adoption | robustness |  |  |  |  | 4.66 | 3.56 |  | Table 5, col Pooled ITT, row Pull Requests |
| T4 | C4 |  | commits | full sample | before significant control group adoption | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Commits |
| T4 | T4 | C4 | commits | full sample | before significant control group adoption | main | ✓ |  |  |  | 11.93 | 14.81 |  | Table 5, col Pooled IV, row Commits |
| T4 | T4 | C4 | commits | full sample | before significant control group adoption | robustness |  |  |  |  | 3.08 | 3.26 |  | Table 5, col Pooled ITT, row Commits |
| T4 | C4 |  | builds | full sample | before significant control group adoption | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Builds |
| T4 | T4 | C4 | builds | full sample | before significant control group adoption | main | ✓ |  |  |  | 64.84*** | 18.27 |  | Table 5, col Pooled IV, row Builds |
| T4 | T4 | C4 | builds | full sample | before significant control group adoption | robustness |  |  |  |  | 9.49** | 4.04 |  | Table 5, col Pooled ITT, row Builds |
| T4 | C4 |  | build success rate | full sample | before significant control group adoption | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Build Success Rate |
| T4 | T4 | C4 | build success rate | full sample | before significant control group adoption | main | ✓ |  |  |  | -5.14 | 6.1 |  | Table 5, col Pooled IV, row Build Success Rate |
| T4 | T4 | C4 | build success rate | full sample | before significant control group adoption | robustness |  |  |  |  | -0.22 | 1.34 |  | Table 5, col Pooled ITT, row Build Success Rate |
| T5 | C5 |  | completed pull requests | full sample |  | reference | ✓ |  | 0.08 |  |  |  |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | T5 | C5 | completed pull requests | full sample |  | main | ✓ |  |  |  | -39.18 | 36.78 |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | C5 |  | commits | full sample |  | reference | ✓ |  | 6.28 |  |  |  |  | Table 8, col Accenture #1, row Commits |
| T5 | T5 | C5 | commits | full sample |  | main | ✓ |  |  |  | 43.04 | 38.8 |  | Table 8, col Accenture #1, row Commits |
| T5 | C5 |  | builds | full sample |  | reference | ✓ |  | 5.32 |  |  |  |  | Table 8, col Accenture #1, row Builds |
| T5 | T5 | C5 | builds | full sample |  | main | ✓ |  |  |  | 12.33 | 53.6 |  | Table 8, col Accenture #1, row Builds |
| T5 | C5 |  | build success rate | full sample |  | reference | ✓ |  | 0.49 |  |  |  |  | Table 8, col Accenture #1, row Build Success Rate |
| T5 | T5 | C5 | build success rate | full sample |  | main | ✓ |  |  |  | -0.99 | 16.51 |  | Table 8, col Accenture #1, row Build Success Rate |

### Checks: 3 failing, 280 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 5120 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 880 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 196 does not appear in its quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 12.88 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 2.49 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 2.52 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 24.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 3.83 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 22.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 18.39 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 2.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 22.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 3.35 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 11.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 2.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 2.46 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 22.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 3.4 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 19.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 2.37 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 18.41 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 3.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 19.41 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 2.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 14.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 2.74 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 27.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 4.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 24.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 2.57 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 22.21 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 3.62 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 23.58 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 4.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.78 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 8.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 1.38 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 7.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.81 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 7.73 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.97 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 6.57 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 3.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 1.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 11.54 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 4.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:se` number_on_page_not_in_quote: se = 1.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 13.7 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 28.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 9.93 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 73.55 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 50.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:se` number_on_page_not_in_quote: se = 15.66 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 110.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:se` number_on_page_not_in_quote: se = 23.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].effect:se` number_on_page_not_in_quote: se = 6.8 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:se` number_on_page_not_in_quote: se = 44.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:se` number_on_page_not_in_quote: se = 25.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:se` number_on_page_not_in_quote: se = 8.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:se` number_on_page_not_in_quote: se = 55.03 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 18.72 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 9.46 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 10 of 10; outcomes 11 of 11
- estimands: 151 in both runs, 0 only here, 0 only in r2
- estimates: 114 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 18/20, arms 80/80
- design cells over 0 runs and the primary: 109 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('private_admin_data',) (1)
- `study.sample_size`: 5120 by 2 of 3 readings; also -1 (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('inequality',) (1)
- `tasks[3].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[3].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
