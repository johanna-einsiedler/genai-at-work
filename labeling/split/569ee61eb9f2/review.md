# Split extraction, a trial — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Four passes run 2026-11-17 23:41 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 145,248 input and 132,449 output tokens, about $1.88. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft Experiment | A randomized controlled trial among software developers at Microsoft evaluating the impact of GitHub Copilot on productivity. | Software developers at Microsoft | p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” |
| T2 | Accenture Experiment | A randomized controlled trial among software developers at Accenture evaluating the impact of GitHub Copilot. | Software developers at Accenture | p. 6 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” |
| T3 | Anonymous Company Experiment | A randomized staggered rollout experiment among software developers at an anonymous Fortune 100 electronics manufacturing company. | Software developers at Anonymous Company | p. 6 ✓ “The Anonymous Company experiment started in October 2023. It involved 3,054 developers who were all eventually invited to use Copilot.” |
| T4 | Pooled Analysis | A precision-weighted combination of the estimates from the Microsoft, Accenture, and Anonymous Company experiments. | Software developers pooled across the three experiments | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T5 | First Accenture Experiment | An initial experiment at Accenture that was abandoned due to a large layoff, analyzed for a subset of remaining developers. | Remaining software developers at Accenture not affected by layoff | p. 13 ✓ “We also discuss an additional experiment run at Accenture that was abandoned due to a large layoff affecting 42% of participants” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control at Microsoft | No access to Copilot initially | Control software developers at Microsoft |  |  | p. 5 ✓ “Control group participants did not receive any communication as part of the study, even when they were eventually allowed access.” |
| T1 | T1 |  |  | Treatment at Microsoft | Access to GitHub Copilot with an email encouragement | Treated software developers at Microsoft |  |  | p. 5 ✓ “Participants in the treated group were informed by email about the opportunity to sign up for GitHub Copilot.” |
| C2 | T2 | yes | no_ai_concurrent | Control at Accenture | No access to Copilot initially | Control software developers at Accenture |  |  | p. 7 ✓ “The experiment ended in December 2023 when the control group was granted access to Copilot.” |
| T2 | T2 |  |  | Treatment at Accenture | Access to GitHub Copilot with training and encouragement | Treated software developers at Accenture |  |  | p. 7 ✓ “Treatment group participants were informed over email that they were eligible to sign up for GitHub Copilot.” |
| C3 | T3 | yes | no_ai_concurrent | Control at Anonymous Co. | Randomly assigned to later access dates for GitHub Copilot | Waitlisted developers at Anonymous Company |  |  | p. 6 ✓ “The invitation dates were randomized, with new invites being sent out weekly between September 2023 and October 2023.” |
| T3 | T3 |  |  | Treatment at Anonymous Co. | Randomly assigned to earlier access dates for GitHub Copilot | Early access developers at Anonymous Company |  |  | p. 5 ✓ “all users gained access to the tool over two months, but access dates were randomized, with some teams gaining access six weeks before others.” |
| C4 | T4 | yes | no_ai_concurrent | Pooled Control | Control conditions pooled across experiments | Control software developers pooled across experiments |  |  | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average” |
| T4 | T4 |  |  | Pooled Treatment | Treatment conditions pooled across experiments | Treated software developers pooled across experiments |  |  | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average” |
| C5 | T5 | yes | no_ai_concurrent | Control at First Accenture Experiment | No access to Copilot initially | Control developers at First Accenture Experiment |  |  | p. 32 ✓ “we lack adoption data for the control group until October ’23. Without this adoption data, any analysis is potentially biased.” |
| T5 | T5 |  |  | Treatment at First Accenture Experiment | Access to Copilot | Treated developers at First Accenture Experiment |  |  | p. 32 ✓ “we proceed to analyze this experiment in this appendix by imputing that nobody in the Control group adopts Copilot until October ’23” |
| C6 | T1, T2, T3, T5 | yes | none | No Comparison Group | No comparison | No participants |  |  | p. 4 ✓ “The landscape of coding assistants is rapidly changing even as we are writing this article.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_PR | Number of pull requests | count | up | performance | output_count | productivity_time | worker | tracked through version control software GitHub | p. 6 ✓ “A main outcome of interest is the number of 'pull requests'. A pull request can be thought of as a unit of work for software developers.” |
| O_COMMITS | Number of commits | count | up | performance | output_count | productivity_time | worker | tracked through version control software GitHub | p. 6 ✓ “Before submitting a pull request, a developer will work separately on her code, tracking smaller changes through 'commits.'” |
| O_BUILDS | Number of builds | count | up | performance | output_count | productivity_time | worker | tracked through version control software GitHub | p. 6 ✓ “Periodically, the developer will 'build' the code they are working on, and we can observe whether it compiled successfully.” |
| O_BSR | Build success rate | fraction | up | performance | pass_rate | productivity_quality | worker | tracked through version control software GitHub | p. 6 ✓ “Periodically, the developer will 'build' the code they are working on, and we can observe whether it compiled successfully.” |
| O_APPR_RATE | Approval rate | fraction | up | performance | pass_rate | productivity_quality | output | tracked through version control software GitHub | p. 13 ✓ “From this, we construct an approval rate—the fraction of reviewers who approved a given PR” |
| O_ANY_APPR | Any Approver? | probability | up | performance | pass_rate | productivity_quality | output | tracked through version control software GitHub | p. 13 ✓ “as well as a binary indicator of whether the PR received at least one approval.” |
| O_COMMENTS | Number of Comments Received | count | down | performance | error_count | productivity_quality | output | tracked through version control software GitHub | p. 13 ✓ “We also observe the total number of comments a PR receives, which may reflect the level of controversy or the extent of revisions needed” |
| O_CONFLICTS | Number of Conflicts | count | down | performance | error_count | productivity_quality | output | tracked through version control software GitHub | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file, as a proxy for code modularity.” |
| O_CONFLICTS_FILE | Number of Conflicts Per File | count | down | performance | error_count | productivity_quality | output | tracked through version control software GitHub | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file, as a proxy for code modularity.” |
| O_HOURS_PR | Hours To PR Completion | hours | down | performance | duration | productivity_time | output | tracked through version control software GitHub | p. 13 ✓ “Finally, we measure the time elapsed between a PR’s initial submission and its eventual incorporation into the codebase.” |
| O_ADOPTION | Cumulative adoption rate | fraction | up | behaviour |  | adoption_usage | worker | telemetry | p. 8 ✓ “We define the adoption period as the first time a developer uses GitHub Copilot and consider the developer as having adopted the tool” |
| O_USAGE | Usage since adoption | fraction | up | behaviour |  | adoption_usage | worker | telemetry | p. 17 ✓ “This figure explores heterogeneous usage patterns of Copilot across developer tenure, level, and pre-period productivity.” |
| O_ACCEPT | Fraction of Suggestions Accepted | fraction | neutral | behaviour |  | adoption_usage | worker | telemetry | p. 17 ✓ “This figure shows the fraction of Copilot suggestions that developers accept” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E2 | T1 | T1 vs C | O_COMMITS | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E3 | T1 | T1 vs C | O_BUILDS | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E4 | T1 | T1 vs C | O_BSR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E5 | T2 | T2 vs C2 | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Pull Requests, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E6 | T2 | T2 vs C2 | O_COMMITS | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Commits, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E7 | T2 | T2 vs C2 | O_BUILDS | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Builds, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E8 | T2 | T2 vs C2 | O_BSR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Build success rate, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E9 | T3 | T3 vs C3 | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Anonymous Company Experiment, Treatment at Anonymous Co. versus Control at Anonymous Co. on Pull Requests, for full sample. | p. 11 ✓ “We present our results in Table 3, split by experiment.” |
| E10 | T4 | T4 vs C4 | O_PR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample. | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column” |
| E11 | T4 | T4 vs C4 | O_COMMITS | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample. | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column” |
| E12 | T4 | T4 vs C4 | O_BUILDS | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample. | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column” |
| E13 | T4 | T4 vs C4 | O_BSR | full sample |  | ai_vs_no_ai |  | Table 3, Table 9 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample. | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column” |
| E14 | T1 | T1 vs C | O_APPR_RATE | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Approval rate, for full sample. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E15 | T1 | T1 vs C | O_ANY_APPR | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Any Approver?, for full sample. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E16 | T1 | T1 vs C | O_COMMENTS | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Comments Received, for full sample. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E17 | T1 | T1 vs C | O_CONFLICTS | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Conflicts, for full sample. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E18 | T1 | T1 vs C | O_CONFLICTS_FILE | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Conflicts Per File, for full sample. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E19 | T1 | T1 vs C | O_HOURS_PR | full sample |  | ai_vs_no_ai |  | Table 4 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Hours To PR Completion, for full sample. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| E20 | T1 | T1 vs C | O_PR | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E21 | T1 | T1 vs C | O_COMMITS | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E22 | T1 | T1 vs C | O_BUILDS | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E23 | T1 | T1 vs C | O_BSR | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E24 | T2 | T2 vs C2 | O_PR | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Pull Requests, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E25 | T2 | T2 vs C2 | O_COMMITS | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Commits, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E26 | T2 | T2 vs C2 | O_BUILDS | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Builds, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E27 | T2 | T2 vs C2 | O_BSR | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Build success rate, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E28 | T4 | T4 vs C4 | O_PR | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E29 | T4 | T4 vs C4 | O_COMMITS | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E30 | T4 | T4 vs C4 | O_BUILDS | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E31 | T4 | T4 vs C4 | O_BSR | full sample | initial phase (before control group adopts) | ai_vs_no_ai |  | Table 5 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at initial phase (before control group adopts). | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| E32 | T4 | T4 vs C4 | O_PR | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E33 | T4 | T4 vs C4 | O_COMMITS | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E34 | T4 | T4 vs C4 | O_BUILDS | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E35 | T4 | T4 vs C4 | O_BSR | full sample | Short Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E36 | T4 | T4 vs C4 | O_PR | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E37 | T4 | T4 vs C4 | O_COMMITS | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E38 | T4 | T4 vs C4 | O_BUILDS | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E39 | T4 | T4 vs C4 | O_BSR | full sample | Long Term | ai_vs_no_ai |  | Table 6 | In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods (but estimate jointly across periods) in Table 6.” |
| E40 | T5 | T5 vs C5 | O_PR | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Pull Requests, for full sample. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E41 | T5 | T5 vs C5 | O_COMMITS | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Commits, for full sample. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E42 | T5 | T5 vs C5 | O_BUILDS | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Builds, for full sample. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E43 | T5 | T5 vs C5 | O_BSR | full sample |  | ai_vs_no_ai |  | Table 8 | In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Build success rate, for full sample. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| E44 | T1 | T1 vs C | O_ADOPTION | full sample |  | ai_vs_no_ai |  | Figure 2 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Cumulative adoption rate, for full sample. | p. 8 ✓ “Figure 2 presents the cumulative adoption rates for the three experiments.” |
| E45 | T2 | T2 vs C2 | O_ADOPTION | full sample |  | ai_vs_no_ai |  | Figure 2 | In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Cumulative adoption rate, for full sample. | p. 8 ✓ “Figure 2 presents the cumulative adoption rates for the three experiments.” |
| E46 | T3 | T3 vs C6 | O_ADOPTION | full sample |  | other |  | Figure 2 | In Anonymous Company Experiment, Treatment at Anonymous Co. versus No Comparison Group on Cumulative adoption rate, for full sample. | p. 8 ✓ “Figure 2 presents the cumulative adoption rates for the three experiments.” |
| E47 | T5 | T5 vs C5 | O_ADOPTION | full sample |  | ai_vs_no_ai |  | Figure 8 | In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Cumulative adoption rate, for full sample. | p. 33 ✓ “This graph shows the cumulative rate of adoption over time for software developers in both the treatment and control groups in the first Accenture experiment.” |
| E48 | T1 | T1 vs C | O_PR | short tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for short tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E49 | T1 | T1 vs C | O_PR | long tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E50 | T1 | T1 vs C | O_PR | short vs long tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for short vs long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E51 | T1 | T1 vs C | O_PR | junior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for junior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E52 | T1 | T1 vs C | O_PR | senior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E53 | T1 | T1 vs C | O_PR | junior vs senior level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for junior vs senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E54 | T1 | T1 vs C | O_PR | low pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for low pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E55 | T1 | T1 vs C | O_PR | high pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E56 | T1 | T1 vs C | O_PR | low vs high pre-productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for low vs high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E57 | T1 | T1 vs C | O_COMMITS | short tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for short tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E58 | T1 | T1 vs C | O_COMMITS | long tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E59 | T1 | T1 vs C | O_COMMITS | short vs long tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for short vs long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E60 | T1 | T1 vs C | O_COMMITS | junior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for junior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E61 | T1 | T1 vs C | O_COMMITS | senior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E62 | T1 | T1 vs C | O_COMMITS | junior vs senior level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for junior vs senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E63 | T1 | T1 vs C | O_COMMITS | low pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for low pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E64 | T1 | T1 vs C | O_COMMITS | high pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E65 | T1 | T1 vs C | O_COMMITS | low vs high pre-productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for low vs high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E66 | T1 | T1 vs C | O_BUILDS | short tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for short tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E67 | T1 | T1 vs C | O_BUILDS | long tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E68 | T1 | T1 vs C | O_BUILDS | short vs long tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for short vs long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E69 | T1 | T1 vs C | O_BUILDS | junior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for junior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E70 | T1 | T1 vs C | O_BUILDS | senior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E71 | T1 | T1 vs C | O_BUILDS | junior vs senior level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for junior vs senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E72 | T1 | T1 vs C | O_BUILDS | low pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for low pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E73 | T1 | T1 vs C | O_BUILDS | high pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E74 | T1 | T1 vs C | O_BUILDS | low vs high pre-productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for low vs high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E75 | T1 | T1 vs C | O_BSR | short tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for short tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E76 | T1 | T1 vs C | O_BSR | long tenure |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E77 | T1 | T1 vs C | O_BSR | short vs long tenure |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for short vs long tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E78 | T1 | T1 vs C | O_BSR | junior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for junior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E79 | T1 | T1 vs C | O_BSR | senior level |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E80 | T1 | T1 vs C | O_BSR | junior vs senior level |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for junior vs senior level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E81 | T1 | T1 vs C | O_BSR | low pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for low pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E82 | T1 | T1 vs C | O_BSR | high pre-productivity |  | ai_vs_no_ai |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E83 | T1 | T1 vs C | O_BSR | low vs high pre-productivity |  | interaction |  | Figure 6, Figure 7, Figure 10 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for low vs high pre-productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| E84 | T1 | T1 vs C | O_PR | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E85 | T1 | T1 vs C | O_PR | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E86 | T1 | T1 vs C | O_PR | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E87 | T1 | T1 vs C | O_PR | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E88 | T1 | T1 vs C | O_COMMITS | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E89 | T1 | T1 vs C | O_COMMITS | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E90 | T1 | T1 vs C | O_COMMITS | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E91 | T1 | T1 vs C | O_COMMITS | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E92 | T1 | T1 vs C | O_BUILDS | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E93 | T1 | T1 vs C | O_BUILDS | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E94 | T1 | T1 vs C | O_BUILDS | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E95 | T1 | T1 vs C | O_BUILDS | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E96 | T1 | T1 vs C | O_BSR | Tenure Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E97 | T1 | T1 vs C | O_BSR | Tenure Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E98 | T1 | T1 vs C | O_BSR | Tenure Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E99 | T1 | T1 vs C | O_BSR | Tenure Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E100 | T1 | T1 vs C | O_PR | Pre-Prod Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E101 | T1 | T1 vs C | O_PR | Pre-Prod Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E102 | T1 | T1 vs C | O_PR | Pre-Prod Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E103 | T1 | T1 vs C | O_PR | Pre-Prod Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E104 | T1 | T1 vs C | O_COMMITS | Pre-Prod Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E105 | T1 | T1 vs C | O_COMMITS | Pre-Prod Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E106 | T1 | T1 vs C | O_COMMITS | Pre-Prod Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E107 | T1 | T1 vs C | O_COMMITS | Pre-Prod Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E108 | T1 | T1 vs C | O_BUILDS | Pre-Prod Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E109 | T1 | T1 vs C | O_BUILDS | Pre-Prod Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E110 | T1 | T1 vs C | O_BUILDS | Pre-Prod Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E111 | T1 | T1 vs C | O_BUILDS | Pre-Prod Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E112 | T1 | T1 vs C | O_BSR | Pre-Prod Q1 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E113 | T1 | T1 vs C | O_BSR | Pre-Prod Q2 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E114 | T1 | T1 vs C | O_BSR | Pre-Prod Q3 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E115 | T1 | T1 vs C | O_BSR | Pre-Prod Q4 |  | ai_vs_no_ai |  | Figure 12 | In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| E116 | T1 | T1 vs C6 | O_ADOPTION | short tenure |  | association |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for short tenure. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E117 | T1 | T1 vs C6 | O_ADOPTION | long tenure |  | association |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for long tenure. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E118 | T1 | T1 vs C6 | O_ADOPTION | short vs long tenure |  | interaction |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for short vs long tenure. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E119 | T1 | T1 vs C6 | O_ADOPTION | junior level |  | association |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for junior level. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E120 | T1 | T1 vs C6 | O_ADOPTION | senior level |  | association |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for senior level. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E121 | T1 | T1 vs C6 | O_ADOPTION | junior vs senior level |  | interaction |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for junior vs senior level. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E122 | T1 | T1 vs C6 | O_ADOPTION | low pre-productivity |  | association |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for low pre-productivity. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E123 | T1 | T1 vs C6 | O_ADOPTION | high pre-productivity |  | association |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for high pre-productivity. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E124 | T1 | T1 vs C6 | O_ADOPTION | low vs high pre-productivity |  | interaction |  | Figure 3 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for low vs high pre-productivity. | p. 16 ✓ “We begin our analysis by considering the heterogeneity in adoption patterns in Figure 3.” |
| E125 | T1 | T1 vs C6 | O_USAGE | short tenure |  | association |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for short tenure. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E126 | T1 | T1 vs C6 | O_USAGE | long tenure |  | association |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for long tenure. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E127 | T1 | T1 vs C6 | O_USAGE | short vs long tenure |  | interaction |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for short vs long tenure. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E128 | T1 | T1 vs C6 | O_USAGE | junior level |  | association |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for junior level. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E129 | T1 | T1 vs C6 | O_USAGE | senior level |  | association |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for senior level. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E130 | T1 | T1 vs C6 | O_USAGE | junior vs senior level |  | interaction |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for junior vs senior level. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E131 | T1 | T1 vs C6 | O_USAGE | low pre-productivity |  | association |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for low pre-productivity. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E132 | T1 | T1 vs C6 | O_USAGE | high pre-productivity |  | association |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for high pre-productivity. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E133 | T1 | T1 vs C6 | O_USAGE | low vs high pre-productivity |  | interaction |  | Figure 4 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for low vs high pre-productivity. | p. 19 ✓ “Next, Figure 4 reveals that employees of shorter tenure are more likely to continue using Copilot more than one month after initial adoption” |
| E134 | T1 | T1 vs C6 | O_ACCEPT | short tenure |  | association |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for short tenure. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E135 | T1 | T1 vs C6 | O_ACCEPT | long tenure |  | association |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for long tenure. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E136 | T1 | T1 vs C6 | O_ACCEPT | short vs long tenure |  | interaction |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for short vs long tenure. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E137 | T1 | T1 vs C6 | O_ACCEPT | junior level |  | association |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for junior level. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E138 | T1 | T1 vs C6 | O_ACCEPT | senior level |  | association |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for senior level. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E139 | T1 | T1 vs C6 | O_ACCEPT | junior vs senior level |  | interaction |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for junior vs senior level. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E140 | T1 | T1 vs C6 | O_ACCEPT | low pre-productivity |  | association |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for low pre-productivity. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E141 | T1 | T1 vs C6 | O_ACCEPT | high pre-productivity |  | association |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for high pre-productivity. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |
| E142 | T1 | T1 vs C6 | O_ACCEPT | low vs high pre-productivity |  | interaction |  | Figure 5 | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for low vs high pre-productivity. | p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |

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

### E1 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 3, col Microsoft W-IV, row Pull Requests | Weighted IV with developer and week FE |  |  |  |  |  |  |  | 27.38** | 27.38 | percent_change | percent | 12.88 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70” |  |

*Why est_1 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E2 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 3, col Microsoft W-IV, row Commits | Weighted IV with developer and week FE |  |  |  |  |  |  |  | 18.32 | 18.32 | percent_change | percent | 11.25 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25***” |  |

*Why est_2 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E3 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 3, col Microsoft W-IV, row Builds | Weighted IV with developer and week FE |  |  |  |  |  |  |  | 23.19 | 23.19 | percent_change | percent | 14.2 |  |  |  |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40***” |  |

*Why est_3 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E4 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 3, col Microsoft W-IV, row Build Success Rate | Weighted IV with developer and week FE |  |  |  |  |  |  |  | -1.34 | -1.34 | percent_change | percent | 4.23 |  |  |  |  | treatment assignment | p. 12 ✓ “Build Success Rate \| -0.65 \| -1.34 \| -20.72*** \| -17.40**” |  |

*Why est_4 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E5 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Pull Requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 3, col Accenture W-IV, row Pull Requests | Weighted IV with developer and week FE |  |  |  |  |  |  |  | 17.94 | 17.94 | percent_change | percent | 18.72 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70” |  |

*Why est_5 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E6 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Commits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 3, col Accenture W-IV, row Commits | Weighted IV with developer and week FE |  |  |  |  |  |  |  | -4.48 | -4.48 | percent_change | percent | 21.88 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25***” |  |

*Why est_6 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E7 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Builds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, col Accenture W-IV, row Builds | Weighted IV with developer and week FE |  |  |  |  |  |  |  | 92.40*** | 92.4 | percent_change | percent | 26.78 |  |  | *** |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| -” |  |

*Why est_7 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E8 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Build success rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, col Accenture W-IV, row Build Success Rate | Weighted IV with developer and week FE |  |  |  |  |  |  |  | -17.40** | -17.4 | percent_change | percent | 7.12 |  |  | ** |  | treatment assignment | p. 12 ✓ “Build Success Rate \| -0.65 \| -1.34 \| -20.72*** \| -17.40**” |  |

*Why est_8 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E9 — In Anonymous Company Experiment, Treatment at Anonymous Co. versus Control at Anonymous Co. on Pull Requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 3, col Anon. Comp. W-IV, row Pull Requests | Weighted IV with developer and week FE |  |  |  |  |  |  |  | 54.03 | 54.03 | percent_change | percent | 42.63 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03” |  |

*Why est_9 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E10 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 3, col Pooled W-IV, row Pull Requests | Precision-weighted average of W-IV estimates |  |  |  |  |  |  |  | 26.08** | 26.08 | percent_change | percent | 10.3 |  |  | ** |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” | p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks” |

*Why est_10 is the main estimate:* Authors highlight this specific pooled W-IV estimate in the text as their primary result.

### E11 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 3, col Pooled W-IV, row Commits | Precision-weighted average of W-IV estimates |  |  |  |  |  |  |  | 13.55 | 13.55 | percent_change | percent | 10.0 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” | p. 2 ✓ “with a 13.55% (SE: 10.0%) increase in the number of code updates (commits)” |

*Why est_11 is the main estimate:* Authors state the Weighted IV are their preferred estimates and quote this in the text.

### E12 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 3, col Pooled W-IV, row Builds | Precision-weighted average of W-IV estimates |  |  |  |  |  |  |  | 38.38*** | 38.38 | percent_change | percent | 12.55 |  |  | *** |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” | p. 2 ✓ “and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” |

*Why est_12 is the main estimate:* Authors state the Weighted IV are their preferred estimates and quote this in the text.

### E13 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 3, col Pooled W-IV, row Build Success Rate | Precision-weighted average of W-IV estimates |  |  |  |  |  |  |  | -5.53 | -5.53 | percent_change | percent | 3.64 |  |  |  |  | treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |

*Why est_13 is the main estimate:* Authors state the Weighted IV are their preferred estimates.

### E14 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Approval rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 4, col Weighted IV, row Approval Rate | Weighted IV on quality measures |  | 0.6 |  |  |  |  |  | 9.88*** | 9.88 | percent_change | percent | 3.28 |  |  | *** |  | treatment assignment | p. 14 ✓ “Approval Rate \| 0.60 \| 3.78*** \| 24.02** \| 9.88***” | p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%” |

*Why est_14 is the main estimate:* The Weighted IV matches the effect discussed in the main text.

### E15 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Any Approver?, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 4, col Weighted IV, row Any Approver? | Weighted IV on quality measures |  | 0.37 |  |  |  |  |  | 6.87* | 6.87 | percent_change | percent | 4.08 |  |  | * |  | treatment assignment | p. 14 ✓ “Any Approver? \| 0.37 \| 4.01** \| 17.83 \| 6.87*” |  |

*Why est_15 is the main estimate:* Weighted IV is the preferred specification.

### E16 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Comments Received, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 4, col Weighted IV, row # Comments Received | Weighted IV on quality measures |  | 0.92 |  |  |  |  |  | 22.65 | 22.65 | percent_change | percent | 28.07 |  |  |  |  | treatment assignment | p. 14 ✓ “# Comments Received \| 0.92 \| 11.98 \| 120.34 \| 22.65” |  |

*Why est_16 is the main estimate:* Weighted IV is the preferred specification.

### E17 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Conflicts, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 4, col Weighted IV, row # Conflicts | Weighted IV on quality measures |  | 0.02 |  |  |  |  |  | 7.52 | 7.52 | percent_change | percent | 50.16 |  |  |  |  | treatment assignment | p. 14 ✓ “# Conflicts \| 0.02 \| -3.05 \| -126.81 \| 7.52” |  |

*Why est_17 is the main estimate:* Weighted IV is the preferred specification.

### E18 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Conflicts Per File, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 4, col Weighted IV, row # Conflicts Per File | Weighted IV on quality measures |  | 0.01 |  |  |  |  |  | -9.50 | -9.5 | percent_change | percent | 23.92 |  |  |  |  | treatment assignment | p. 14 ✓ “# Conflicts Per File \| 0.01 \| 1.65 \| -31.40 \| -9.50” |  |

*Why est_18 is the main estimate:* Weighted IV is the preferred specification.

### E19 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Hours To PR Completion, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 4, col Weighted IV, row Hours To PR Completion | Weighted IV on quality measures |  | 21.84 |  |  |  |  |  | -7.02 | -7.02 | percent_change | percent | 25.27 |  |  |  |  | treatment assignment | p. 14 ✓ “Hours To PR Completion \| 21.84 \| 8.74 \| 58.77 \| -7.02” |  |

*Why est_19 is the main estimate:* Weighted IV is the preferred specification.

### E20 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 5, col Microsoft ITT, row Pull Requests | ITT regression for initial phase |  |  |  |  |  |  |  | 3.91 | 3.91 | percent_change | percent | 3.83 |  |  |  |  | treatment assignment | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why est_20 is the main estimate:* The table aims to show ITT effects per its title and discussion.

### E21 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 5, col Microsoft ITT, row Commits | ITT regression for initial phase |  |  |  |  |  |  |  | 3.20 | 3.2 | percent_change | percent | 3.4 |  |  |  |  | treatment assignment | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why est_21 is the main estimate:* The table aims to show ITT effects.

### E22 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 5, col Microsoft ITT, row Builds | ITT regression for initial phase |  |  |  |  |  |  |  | 5.09 | 5.09 | percent_change | percent | 4.22 |  |  |  |  | treatment assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why est_22 is the main estimate:* The table aims to show ITT effects.

### E23 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 5, col Microsoft ITT, row Build Success Rate | ITT regression for initial phase |  |  |  |  |  |  |  | 0.33 | 0.33 | percent_change | percent | 1.38 |  |  |  |  | treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why est_23 is the main estimate:* The table aims to show ITT effects.

### E24 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Pull Requests, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 5, col Accenture ITT, row Pull Requests | ITT regression for initial phase |  |  |  |  |  |  |  | 9.41 | 9.41 | percent_change | percent | 9.65 |  |  |  |  | treatment assignment | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why est_24 is the main estimate:* The table aims to show ITT effects.

### E25 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Commits, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 5, col Accenture ITT, row Commits | ITT regression for initial phase |  |  |  |  |  |  |  | 1.65 | 1.65 | percent_change | percent | 11.54 |  |  |  |  | treatment assignment | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why est_25 is the main estimate:* The table aims to show ITT effects.

### E26 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Builds, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 5, col Accenture ITT, row Builds | ITT regression for initial phase |  |  |  |  |  |  |  | 56.45*** | 56.45 | percent_change | percent | 13.79 |  |  | *** |  | treatment assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why est_26 is the main estimate:* The table aims to show ITT effects.

### E27 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Build success rate, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 5, col Accenture ITT, row Build Success Rate | ITT regression for initial phase |  |  |  |  |  |  |  | -9.73* | -9.73 | percent_change | percent | 5.73 |  |  | * |  | treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why est_27 is the main estimate:* The table aims to show ITT effects.

### E28 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 5, col Pooled ITT, row Pull Requests | ITT regression for initial phase |  |  |  |  |  |  |  | 4.66 | 4.66 | percent_change | percent | 3.56 |  |  |  |  | treatment assignment | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why est_28 is the main estimate:* The table aims to show ITT effects.

### E29 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 5, col Pooled ITT, row Commits | ITT regression for initial phase |  |  |  |  |  |  |  | 3.08 | 3.08 | percent_change | percent | 3.26 |  |  |  |  | treatment assignment | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why est_29 is the main estimate:* The table aims to show ITT effects.

### E30 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 5, col Pooled ITT, row Builds | ITT regression for initial phase |  |  |  |  |  |  |  | 9.49** | 9.49 | percent_change | percent | 4.04 |  |  | ** |  | treatment assignment | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why est_30 is the main estimate:* The table aims to show ITT effects.

### E31 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at initial phase (before control group adopts).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 5, col Pooled ITT, row Build Success Rate | ITT regression for initial phase |  |  |  |  |  |  |  | -0.22 | -0.22 | percent_change | percent | 1.34 |  |  |  |  | treatment assignment | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why est_31 is the main estimate:* The table aims to show ITT effects.

### E32 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 6, col WIV Short Term, row Pull Requests | Weighted IV for Short Term |  |  |  |  |  |  |  | 32.39* | 32.39 | percent_change | percent | 18.39 |  |  | * |  | treatment assignment | p. 27 ✓ “Pull Requests \| 2.16 \| 10.55*** \| 32.39* \| 31.51” |  |

*Why est_32 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E33 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 6, col WIV Short Term, row Commits | Weighted IV for Short Term |  |  |  |  |  |  |  | 29.33 | 29.33 | percent_change | percent | 18.41 |  |  |  |  | treatment assignment | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |

*Why est_33 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E34 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 6, col WIV Short Term, row Builds | Weighted IV for Short Term |  |  |  |  |  |  |  | 36.21 | 36.21 | percent_change | percent | 22.21 |  |  |  |  | treatment assignment | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |

*Why est_34 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E35 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 6, col WIV Short Term, row Build Success Rate | Weighted IV for Short Term |  |  |  |  |  |  |  | -5.47 | -5.47 | percent_change | percent | 7.73 |  |  |  |  | treatment assignment | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |

*Why est_35 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E36 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 6, col WIV Long Term, row Pull Requests | Weighted IV for Long Term |  |  |  |  |  |  |  | 31.51 | 31.51 | percent_change | percent | 22.17 |  |  |  |  | treatment assignment | p. 27 ✓ “Pull Requests \| 2.16 \| 10.55*** \| 32.39* \| 31.51” |  |

*Why est_36 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E37 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 6, col WIV Long Term, row Commits | Weighted IV for Long Term |  |  |  |  |  |  |  | 14.83 | 14.83 | percent_change | percent | 19.41 |  |  |  |  | treatment assignment | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |

*Why est_37 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E38 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 6, col WIV Long Term, row Builds | Weighted IV for Long Term |  |  |  |  |  |  |  | 19.55 | 19.55 | percent_change | percent | 23.58 |  |  |  |  | treatment assignment | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |

*Why est_38 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E39 — In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 6, col WIV Long Term, row Build Success Rate | Weighted IV for Long Term |  |  |  |  |  |  |  | 1.39 | 1.39 | percent_change | percent | 6.57 |  |  |  |  | treatment assignment | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |

*Why est_39 is the main estimate:* The authors refer to WIV as the more credible experimental variation.

### E40 — In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Pull Requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 8, col Accenture #1, row Pull Requests | Weighted IV on First Accenture Experiment |  |  |  |  |  |  |  | -39.18 | -39.18 | percent_change | percent | 36.78 |  |  |  |  | developer | p. 33 ✓ “Pull Requests \| -39.18” | p. 13 ✓ “negative and statistically insignificant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” |

*Why est_40 is the main estimate:* This is the only estimate of this estimand provided.

### E41 — In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Commits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 8, col Accenture #1, row Commits | Weighted IV on First Accenture Experiment |  |  |  |  |  |  |  | 43.04 | 43.04 | percent_change | percent | 38.8 |  |  |  |  | developer | p. 33 ✓ “Commits \| 43.04” | p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%)” |

*Why est_41 is the main estimate:* This is the only estimate of this estimand provided.

### E42 — In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Builds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 8, col Accenture #1, row Builds | Weighted IV on First Accenture Experiment |  |  |  |  |  |  |  | 12.33 | 12.33 | percent_change | percent | 53.6 |  |  |  |  | developer | p. 33 ✓ “Builds \| 12.33” | p. 13 ✓ “and builds 12.33% (SE: 53.60%) are both positive, though also not statistically significant.” |

*Why est_42 is the main estimate:* This is the only estimate of this estimand provided.

### E43 — In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Build success rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 8, col Accenture #1, row Build Success Rate | Weighted IV on First Accenture Experiment |  |  |  |  |  |  |  | -0.99 | -0.99 | percent_change | percent | 16.51 |  |  |  |  | developer | p. 33 ✓ “Build Success Rate \| -0.99” |  |

*Why est_43 is the main estimate:* This is the only estimate of this estimand provided.

### E44 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Cumulative adoption rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | text | Adoption levels for Microsoft treatment and control arms |  | 64.0 |  |  | 75.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “adoption in the control group (64.0%) still remained below that in the treated group (75.6%)” |  |

*Why est_44 is the main estimate:* Reported in text as the ultimate adoption rates for the Microsoft experiment.

### E45 — In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Cumulative adoption rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | text | Adoption levels for Accenture treatment and control arms |  | 24.4 |  |  | 69.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “the treated group’s adoption rate was 69.4%, while the control group’s adoption rate was 24.4%” |  |

*Why est_45 is the main estimate:* Reported in text as the ultimate adoption rates for the Accenture experiment.

### E46 — In Anonymous Company Experiment, Treatment at Anonymous Co. versus No Comparison Group on Cumulative adoption rate, for full sample.

*No estimate mapped.*

### E47 — In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Cumulative adoption rate, for full sample.

*No estimate mapped.*

### E48 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for short tenure.

*No estimate mapped.*

### E49 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for long tenure.

*No estimate mapped.*

### E50 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for short vs long tenure.

*No estimate mapped.*

### E51 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for junior level.

*No estimate mapped.*

### E52 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for senior level.

*No estimate mapped.*

### E53 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for junior vs senior level.

*No estimate mapped.*

### E54 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for low pre-productivity.

*No estimate mapped.*

### E55 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for high pre-productivity.

*No estimate mapped.*

### E56 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for low vs high pre-productivity.

*No estimate mapped.*

### E57 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for short tenure.

*No estimate mapped.*

### E58 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for long tenure.

*No estimate mapped.*

### E59 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for short vs long tenure.

*No estimate mapped.*

### E60 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for junior level.

*No estimate mapped.*

### E61 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for senior level.

*No estimate mapped.*

### E62 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for junior vs senior level.

*No estimate mapped.*

### E63 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for low pre-productivity.

*No estimate mapped.*

### E64 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for high pre-productivity.

*No estimate mapped.*

### E65 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for low vs high pre-productivity.

*No estimate mapped.*

### E66 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for short tenure.

*No estimate mapped.*

### E67 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for long tenure.

*No estimate mapped.*

### E68 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for short vs long tenure.

*No estimate mapped.*

### E69 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for junior level.

*No estimate mapped.*

### E70 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for senior level.

*No estimate mapped.*

### E71 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for junior vs senior level.

*No estimate mapped.*

### E72 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for low pre-productivity.

*No estimate mapped.*

### E73 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for high pre-productivity.

*No estimate mapped.*

### E74 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for low vs high pre-productivity.

*No estimate mapped.*

### E75 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for short tenure.

*No estimate mapped.*

### E76 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for long tenure.

*No estimate mapped.*

### E77 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for short vs long tenure.

*No estimate mapped.*

### E78 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for junior level.

*No estimate mapped.*

### E79 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for senior level.

*No estimate mapped.*

### E80 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for junior vs senior level.

*No estimate mapped.*

### E81 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for low pre-productivity.

*No estimate mapped.*

### E82 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for high pre-productivity.

*No estimate mapped.*

### E83 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for low vs high pre-productivity.

*No estimate mapped.*

### E84 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q1.

*No estimate mapped.*

### E85 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q2.

*No estimate mapped.*

### E86 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q3.

*No estimate mapped.*

### E87 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Tenure Q4.

*No estimate mapped.*

### E88 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q1.

*No estimate mapped.*

### E89 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q2.

*No estimate mapped.*

### E90 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q3.

*No estimate mapped.*

### E91 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Tenure Q4.

*No estimate mapped.*

### E92 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q1.

*No estimate mapped.*

### E93 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q2.

*No estimate mapped.*

### E94 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q3.

*No estimate mapped.*

### E95 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Tenure Q4.

*No estimate mapped.*

### E96 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q1.

*No estimate mapped.*

### E97 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q2.

*No estimate mapped.*

### E98 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q3.

*No estimate mapped.*

### E99 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Tenure Q4.

*No estimate mapped.*

### E100 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q1.

*No estimate mapped.*

### E101 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q2.

*No estimate mapped.*

### E102 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q3.

*No estimate mapped.*

### E103 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for Pre-Prod Q4.

*No estimate mapped.*

### E104 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q1.

*No estimate mapped.*

### E105 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q2.

*No estimate mapped.*

### E106 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q3.

*No estimate mapped.*

### E107 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for Pre-Prod Q4.

*No estimate mapped.*

### E108 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q1.

*No estimate mapped.*

### E109 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q2.

*No estimate mapped.*

### E110 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q3.

*No estimate mapped.*

### E111 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for Pre-Prod Q4.

*No estimate mapped.*

### E112 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q1.

*No estimate mapped.*

### E113 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q2.

*No estimate mapped.*

### E114 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q3.

*No estimate mapped.*

### E115 — In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for Pre-Prod Q4.

*No estimate mapped.*

### E116 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for short tenure.

*No estimate mapped.*

### E117 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for long tenure.

*No estimate mapped.*

### E118 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for short vs long tenure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | text | Difference in adoption rate between short and long tenure developers |  |  |  |  |  |  |  | 9.4 | 9.4 | mean_difference | percentage points | 2.2 |  |  |  |  |  | p. 19 ✗ “short-tenure developers are 9.4 percentage points (pp) (SE: 2.2pp) more likely to adopt (81.6% vs 72.1%)” |  |

*Why est_46 is the main estimate:* Stated as the primary subgroup difference in adoption.

### E119 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for junior level.

*No estimate mapped.*

### E120 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for senior level.

*No estimate mapped.*

### E121 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for junior vs senior level.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | text | Difference in adoption rate between junior and senior developers |  |  |  |  |  |  |  | 4.7 | 4.7 | mean_difference | percentage points | 2.2 |  |  |  |  |  | p. 19 ✓ “junior developers, who are 4.7pp (SE: 2.2pp) more likely to adopt (79.2% vs. 74.4%)” |  |

*Why est_47 is the main estimate:* Stated as the primary subgroup difference in adoption.

### E122 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for low pre-productivity.

*No estimate mapped.*

### E123 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for high pre-productivity.

*No estimate mapped.*

### E124 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for low vs high pre-productivity.

*No estimate mapped.*

### E125 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for short tenure.

*No estimate mapped.*

### E126 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for long tenure.

*No estimate mapped.*

### E127 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for short vs long tenure.

*No estimate mapped.*

### E128 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for junior level.

*No estimate mapped.*

### E129 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for senior level.

*No estimate mapped.*

### E130 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for junior vs senior level.

*No estimate mapped.*

### E131 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for low pre-productivity.

*No estimate mapped.*

### E132 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for high pre-productivity.

*No estimate mapped.*

### E133 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Usage since adoption, for low vs high pre-productivity.

*No estimate mapped.*

### E134 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for short tenure.

*No estimate mapped.*

### E135 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for long tenure.

*No estimate mapped.*

### E136 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for short vs long tenure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | text | Difference in suggestion acceptance between short and long tenure developers |  |  |  |  |  |  |  | 1.0 | -1.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 19 ✓ “higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” |  |

*Why est_48 is the main estimate:* Stated as the primary subgroup difference in suggestion acceptance.

### E137 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for junior level.

*No estimate mapped.*

### E138 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for senior level.

*No estimate mapped.*

### E139 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for junior vs senior level.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | text | Difference in suggestion acceptance between junior and senior developers |  |  |  |  |  |  |  | 0.5 | 0.5 | mean_difference | percentage points |  |  |  |  |  |  | p. 19 ✓ “When comparing junior to senior developers, this difference in acceptance rates is much smaller at 1.8% (or 0.5pp)” |  |

*Why est_49 is the main estimate:* Stated as the primary subgroup difference in suggestion acceptance.

### E140 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for low pre-productivity.

*No estimate mapped.*

### E141 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for high pre-productivity.

*No estimate mapped.*

### E142 — In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for low vs high pre-productivity.

*No estimate mapped.*

### Estimands without a number

- E46: Figure 2c plots adoption over time without labeling precise levels.
- E47: Figure 8 plots adoption over time without labeling precise levels.
- E48: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 27% to 39% for short-tenure developers across outcomes.
- E49: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 8% to 13% for long-tenure developers across outcomes.
- E50: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E51: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 21% to 40% for junior developers across outcomes.
- E52: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 7% to 16% for senior developers across outcomes.
- E53: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E54: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E55: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E56: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E57: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 27% to 39%.
- E58: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 8% to 13%.
- E59: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E60: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 21% to 40%.
- E61: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 7% to 16%.
- E62: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E63: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E64: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E65: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E66: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 27% to 39%.
- E67: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 8% to 13%.
- E68: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E69: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 21% to 40%.
- E70: Figures 6, 7, 10, 12 plot subgroup effects without numbers, and the text only states a range of 7% to 16%.
- E71: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E72: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E73: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E74: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E75: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E76: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E77: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E78: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E79: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E80: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E81: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E82: Plotted in Figures 6, 7, 10, 12 but no specific effect size is printed or stated.
- E83: Plotted in Figures 6, 7, 10, 12 but no specific interaction effect size is printed or stated.
- E84: Plotted in Figure 12 without numbers.
- E85: Plotted in Figure 12 without numbers.
- E86: Plotted in Figure 12 without numbers.
- E87: Plotted in Figure 12 without numbers.
- E88: Plotted in Figure 12 without numbers.
- E89: Plotted in Figure 12 without numbers.
- E90: Plotted in Figure 12 without numbers.
- E91: Plotted in Figure 12 without numbers.
- E92: Plotted in Figure 12 without numbers.
- E93: Plotted in Figure 12 without numbers.
- E94: Plotted in Figure 12 without numbers.
- E95: Plotted in Figure 12 without numbers.
- E96: Plotted in Figure 12 without numbers.
- E97: Plotted in Figure 12 without numbers.
- E98: Plotted in Figure 12 without numbers.
- E99: Plotted in Figure 12 without numbers.
- E100: Plotted in Figure 12 without numbers.
- E101: Plotted in Figure 12 without numbers.
- E102: Plotted in Figure 12 without numbers.
- E103: Plotted in Figure 12 without numbers.
- E104: Plotted in Figure 12 without numbers.
- E105: Plotted in Figure 12 without numbers.
- E106: Plotted in Figure 12 without numbers.
- E107: Plotted in Figure 12 without numbers.
- E108: Plotted in Figure 12 without numbers.
- E109: Plotted in Figure 12 without numbers.
- E110: Plotted in Figure 12 without numbers.
- E111: Plotted in Figure 12 without numbers.
- E112: Plotted in Figure 12 without numbers.
- E113: Plotted in Figure 12 without numbers.
- E114: Plotted in Figure 12 without numbers.
- E115: Plotted in Figure 12 without numbers.
- E116: Figure 3 plots adoption patterns without labeling precise rates, and text only highlights the difference.
- E117: Figure 3 plots adoption patterns without labeling precise rates, and text only highlights the difference.
- E119: Figure 3 plots adoption patterns without labeling precise rates, and text only highlights the difference.
- E120: Figure 3 plots adoption patterns without labeling precise rates, and text only highlights the difference.
- E122: Figure 3 plots adoption patterns without labeling precise rates.
- E123: Figure 3 plots adoption patterns without labeling precise rates.
- E124: Figure 3 plots adoption patterns without labeling precise rates.
- E125: Figure 4 plots usage patterns without labeling precise values.
- E126: Figure 4 plots usage patterns without labeling precise values.
- E127: Figure 4 plots usage patterns without labeling precise values.
- E128: Figure 4 plots usage patterns without labeling precise values.
- E129: Figure 4 plots usage patterns without labeling precise values.
- E130: Figure 4 plots usage patterns without labeling precise values.
- E131: Figure 4 plots usage patterns without labeling precise values.
- E132: Figure 4 plots usage patterns without labeling precise values.
- E133: Figure 4 plots usage patterns without labeling precise values.
- E134: Figure 5 plots suggestion acceptance without labeling precise values.
- E135: Figure 5 plots suggestion acceptance without labeling precise values.
- E137: Figure 5 plots suggestion acceptance without labeling precise values.
- E138: Figure 5 plots suggestion acceptance without labeling precise values.
- E140: Figure 5 plots suggestion acceptance without labeling precise values.
- E141: Figure 5 plots suggestion acceptance without labeling precise values.
- E142: Figure 5 plots suggestion acceptance without labeling precise values.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, All rows and columns: Baseline balance checks
- Table 3, All DiD columns: Alternative DiD specifications for the main outcomes
- Table 4, Mean Dep, ITT, and IV columns: Alternative specifications and baseline means for code quality outcomes
- Table 5, Microsoft IV, Accenture IV, Pooled IV columns: IV specifications for the initial phase
- Table 6, DiD Short Term, DiD Long Term columns: DiD specifications for dynamic treatment effects
- Table 7, All rows and columns: Baseline balance checks for First Accenture Experiment
- Table 9, All rows and columns: Robustness checks and alternative specifications for main outcomes

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 10 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2022 (p. 5 ✓) |
| period_start_month | 1 |
| period_end_year | 2024 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 3054 (p. 6 ✓) |
| preregistered | "no" (p. 1 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["entry_level"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper pools data from three field experiments (Microsoft, Accenture, Anonymous Company), using RCT and randomized staggered rollout designs." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "building a wide range of software" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control at Microsoft" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "No access to Copilot initially" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment at Microsoft" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to GitHub Copilot with an email encouragement" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "No Comparison Group" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "No participants" (p. 1 ✗) |
| sample_population_type | null |
| sample_expertise | null |
| sample_representativeness | null |
| countries | [] |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "resolving client issues and providing support" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control at Accenture" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "developers... located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Southeast Asia"] (p. 6 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "No access to Copilot initially" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treatment at Accenture" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "developers... located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Southeast Asia"] (p. 6 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Access to GitHub Copilot with training and encouragement" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "No Comparison Group" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "No participants" (p. 1 ✗) |
| sample_population_type | null |
| sample_expertise | null |
| sample_representativeness | null |
| countries | [] |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null |
| ai_measure | null |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "writing firmware and factory automation software" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control at Anonymous Co." |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Randomly assigned to later access dates for GitHub Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treatment at Anonymous Co." |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Randomly assigned to earlier access dates for GitHub Copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "No Comparison Group" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "No participants" (p. 1 ✗) |
| sample_population_type | null |
| sample_expertise | null |
| sample_representativeness | null |
| countries | [] |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "software development tasks" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | null |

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
| countries | ["United States", "Southeast Asia"] (p. 6 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Control conditions pooled across experiments" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| countries | ["United States", "Southeast Asia"] (p. 6 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Treatment conditions pooled across experiments" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 12 ✗) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "resolving client issues and providing support" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 29 ✓) |
| task_notes | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Control at First Accenture Experiment" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 32 ✓) |
| sample_population | "developers who were not let go" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["Southeast Asia"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "No access to Copilot initially" (p. 32 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 32 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Treatment at First Accenture Experiment" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "developers who were not let go" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["Southeast Asia"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "Access to Copilot" (p. 32 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 33 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 25 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "No Comparison Group" |
| is_baseline | true |
| control_type | "none" (p. 4 ✓) |
| sample_population | "No participants" (p. 1 ✗) |
| sample_population_type | null |
| sample_expertise | null |
| sample_representativeness | null |
| countries | [] |
| n_arm | null (p. 4 ✓) |
| arm_description | "No comparison" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

5 task(s), 14 arm(s), 98 result row(s) (49 reference-arm rows, 98 marked main). Quotes found: 315/326.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | Number of pull requests | full sample |  | main | ✓ |  |  |  | 27.38** | 12.88 |  | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | C |  | Number of commits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | Number of commits | full sample |  | main | ✓ |  |  |  | 18.32 | 11.25 |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | C |  | Number of builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | T1 | C | Number of builds | full sample |  | main | ✓ |  |  |  | 23.19 | 14.2 |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | C |  | Build success rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | Build success rate | full sample |  | main | ✓ |  |  |  | -1.34 | 4.23 |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | C |  | Approval rate | full sample |  | reference | ✓ |  | 0.6 |  |  |  |  | Table 4, col Weighted IV, row Approval Rate |
| T1 | T1 | C | Approval rate | full sample |  | main | ✓ |  |  |  | 9.88*** | 3.28 | *** | Table 4, col Weighted IV, row Approval Rate |
| T1 | C |  | Any Approver? | full sample |  | reference | ✓ |  | 0.37 |  |  |  |  | Table 4, col Weighted IV, row Any Approver? |
| T1 | T1 | C | Any Approver? | full sample |  | main | ✓ |  |  |  | 6.87* | 4.08 | * | Table 4, col Weighted IV, row Any Approver? |
| T1 | C |  | Number of Comments Received | full sample |  | reference | ✓ |  | 0.92 |  |  |  |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | T1 | C | Number of Comments Received | full sample |  | main | ✓ |  |  |  | 22.65 | 28.07 |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | C |  | Number of Conflicts | full sample |  | reference | ✓ |  | 0.02 |  |  |  |  | Table 4, col Weighted IV, row # Conflicts |
| T1 | T1 | C | Number of Conflicts | full sample |  | main | ✓ |  |  |  | 7.52 | 50.16 |  | Table 4, col Weighted IV, row # Conflicts |
| T1 | C |  | Number of Conflicts Per File | full sample |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 4, col Weighted IV, row # Conflicts Per File |
| T1 | T1 | C | Number of Conflicts Per File | full sample |  | main | ✓ |  |  |  | -9.50 | 23.92 |  | Table 4, col Weighted IV, row # Conflicts Per File |
| T1 | C |  | Hours To PR Completion | full sample |  | reference | ✓ |  | 21.84 |  |  |  |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | full sample |  | main | ✓ |  |  |  | -7.02 | 25.27 |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | C |  | Number of pull requests | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | T1 | C | Number of pull requests | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 3.91 | 3.83 |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | C |  | Number of commits | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Commits |
| T1 | T1 | C | Number of commits | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 3.20 | 3.4 |  | Table 5, col Microsoft ITT, row Commits |
| T1 | C |  | Number of builds | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Builds |
| T1 | T1 | C | Number of builds | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 5.09 | 4.22 |  | Table 5, col Microsoft ITT, row Builds |
| T1 | C |  | Build success rate | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | T1 | C | Build success rate | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 0.33 | 1.38 |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | C |  | Cumulative adoption rate | full sample |  | reference | ✓ |  | 64.0 |  |  |  |  | text |
| T1 | T1 | C | Cumulative adoption rate | full sample |  | main | ✓ |  | 75.6 |  |  |  |  | text |
| T1 | C6 |  | Cumulative adoption rate | short vs long tenure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C6 | Cumulative adoption rate | short vs long tenure |  | main | ✓ |  |  |  | 9.4 | 2.2 |  | text |
| T1 | C6 |  | Cumulative adoption rate | junior vs senior level |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C6 | Cumulative adoption rate | junior vs senior level |  | main | ✓ |  |  |  | 4.7 | 2.2 |  | text |
| T1 | C6 |  | Fraction of Suggestions Accepted | short vs long tenure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C6 | Fraction of Suggestions Accepted | short vs long tenure |  | main | ✓ |  |  |  | 1.0 |  |  | text |
| T1 | C6 |  | Fraction of Suggestions Accepted | junior vs senior level |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C6 | Fraction of Suggestions Accepted | junior vs senior level |  | main | ✓ |  |  |  | 0.5 |  |  | text |
| T2 | C2 |  | Number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T2 | C2 | Number of pull requests | full sample |  | main | ✓ |  |  |  | 17.94 | 18.72 |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | C2 |  | Number of commits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T2 | C2 | Number of commits | full sample |  | main | ✓ |  |  |  | -4.48 | 21.88 |  | Table 3, col Accenture W-IV, row Commits |
| T2 | C2 |  | Number of builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Builds |
| T2 | T2 | C2 | Number of builds | full sample |  | main | ✓ |  |  |  | 92.40*** | 26.78 | *** | Table 3, col Accenture W-IV, row Builds |
| T2 | C2 |  | Build success rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T2 | C2 | Build success rate | full sample |  | main | ✓ |  |  |  | -17.40** | 7.12 | ** | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | C2 |  | Number of pull requests | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Pull Requests |
| T2 | T2 | C2 | Number of pull requests | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 9.41 | 9.65 |  | Table 5, col Accenture ITT, row Pull Requests |
| T2 | C2 |  | Number of commits | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Commits |
| T2 | T2 | C2 | Number of commits | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 1.65 | 11.54 |  | Table 5, col Accenture ITT, row Commits |
| T2 | C2 |  | Number of builds | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Builds |
| T2 | T2 | C2 | Number of builds | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 56.45*** | 13.79 | *** | Table 5, col Accenture ITT, row Builds |
| T2 | C2 |  | Build success rate | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Build Success Rate |
| T2 | T2 | C2 | Build success rate | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | -9.73* | 5.73 | * | Table 5, col Accenture ITT, row Build Success Rate |
| T2 | C2 |  | Cumulative adoption rate | full sample |  | reference | ✓ |  | 24.4 |  |  |  |  | text |
| T2 | T2 | C2 | Cumulative adoption rate | full sample |  | main | ✓ |  | 69.4 |  |  |  |  | text |
| T3 | C3 |  | Number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T3 | C3 | Number of pull requests | full sample |  | main | ✓ |  |  |  | 54.03 | 42.63 |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T4 | C4 |  | Number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Pull Requests |
| T4 | T4 | C4 | Number of pull requests | full sample |  | main | ✓ |  |  |  | 26.08** | 10.3 | ** | Table 3, col Pooled W-IV, row Pull Requests |
| T4 | C4 |  | Number of commits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Commits |
| T4 | T4 | C4 | Number of commits | full sample |  | main | ✓ |  |  |  | 13.55 | 10.0 |  | Table 3, col Pooled W-IV, row Commits |
| T4 | C4 |  | Number of builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Builds |
| T4 | T4 | C4 | Number of builds | full sample |  | main | ✓ |  |  |  | 38.38*** | 12.55 | *** | Table 3, col Pooled W-IV, row Builds |
| T4 | C4 |  | Build success rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T4 | T4 | C4 | Build success rate | full sample |  | main | ✓ |  |  |  | -5.53 | 3.64 |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T4 | C4 |  | Number of pull requests | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Pull Requests |
| T4 | T4 | C4 | Number of pull requests | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 4.66 | 3.56 |  | Table 5, col Pooled ITT, row Pull Requests |
| T4 | C4 |  | Number of commits | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Commits |
| T4 | T4 | C4 | Number of commits | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 3.08 | 3.26 |  | Table 5, col Pooled ITT, row Commits |
| T4 | C4 |  | Number of builds | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Builds |
| T4 | T4 | C4 | Number of builds | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | 9.49** | 4.04 | ** | Table 5, col Pooled ITT, row Builds |
| T4 | C4 |  | Build success rate | full sample | initial phase (before control group adopts) | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Build Success Rate |
| T4 | T4 | C4 | Build success rate | full sample | initial phase (before control group adopts) | main | ✓ |  |  |  | -0.22 | 1.34 |  | Table 5, col Pooled ITT, row Build Success Rate |
| T4 | C4 |  | Number of pull requests | full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Pull Requests |
| T4 | T4 | C4 | Number of pull requests | full sample | Short Term | main | ✓ |  |  |  | 32.39* | 18.39 | * | Table 6, col WIV Short Term, row Pull Requests |
| T4 | C4 |  | Number of commits | full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Commits |
| T4 | T4 | C4 | Number of commits | full sample | Short Term | main | ✓ |  |  |  | 29.33 | 18.41 |  | Table 6, col WIV Short Term, row Commits |
| T4 | C4 |  | Number of builds | full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Builds |
| T4 | T4 | C4 | Number of builds | full sample | Short Term | main | ✓ |  |  |  | 36.21 | 22.21 |  | Table 6, col WIV Short Term, row Builds |
| T4 | C4 |  | Build success rate | full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Build Success Rate |
| T4 | T4 | C4 | Build success rate | full sample | Short Term | main | ✓ |  |  |  | -5.47 | 7.73 |  | Table 6, col WIV Short Term, row Build Success Rate |
| T4 | C4 |  | Number of pull requests | full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Pull Requests |
| T4 | T4 | C4 | Number of pull requests | full sample | Long Term | main | ✓ |  |  |  | 31.51 | 22.17 |  | Table 6, col WIV Long Term, row Pull Requests |
| T4 | C4 |  | Number of commits | full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Commits |
| T4 | T4 | C4 | Number of commits | full sample | Long Term | main | ✓ |  |  |  | 14.83 | 19.41 |  | Table 6, col WIV Long Term, row Commits |
| T4 | C4 |  | Number of builds | full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Builds |
| T4 | T4 | C4 | Number of builds | full sample | Long Term | main | ✓ |  |  |  | 19.55 | 23.58 |  | Table 6, col WIV Long Term, row Builds |
| T4 | C4 |  | Build success rate | full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Build Success Rate |
| T4 | T4 | C4 | Build success rate | full sample | Long Term | main | ✓ |  |  |  | 1.39 | 6.57 |  | Table 6, col WIV Long Term, row Build Success Rate |
| T5 | C5 |  | Number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | T5 | C5 | Number of pull requests | full sample |  | main | ✓ |  |  |  | -39.18 | 36.78 |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | C5 |  | Number of commits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Commits |
| T5 | T5 | C5 | Number of commits | full sample |  | main | ✓ |  |  |  | 43.04 | 38.8 |  | Table 8, col Accenture #1, row Commits |
| T5 | C5 |  | Number of builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Builds |
| T5 | T5 | C5 | Number of builds | full sample |  | main | ✓ |  |  |  | 12.33 | 53.6 |  | Table 8, col Accenture #1, row Builds |
| T5 | C5 |  | Build success rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Build Success Rate |
| T5 | T5 | C5 | Build success rate | full sample |  | main | ✓ |  |  |  | -0.99 | 16.51 |  | Table 8, col Accenture #1, row Build Success Rate |

### Checks: 11 failing, 73 warnings

- **fail** `tasks[0].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "No participants"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "No comparison"
- **fail** `tasks[1].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "No participants"
- **fail** `tasks[1].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "No comparison"
- **fail** `tasks[2].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "No participants"
- **fail** `tasks[2].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "No comparison"
- **fail** `tasks[3].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 12): "Copilot"
- **fail** `tasks[4].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "No participants"
- **fail** `tasks[4].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "No comparison"
- **fail** `tasks[0].results[31].stats` quote_not_found: quote not found in the PDF text (p. 19): "short-tenure developers are 9.4 percentage points (pp) (SE: 2.2pp) more likely to adopt (81.6% vs 72.1%)"
- **fail** `tasks[0].results[31].effect` quote_not_found: quote not found in the PDF text (p. 19): "short-tenure developers are 9.4 percentage points (pp) (SE: 2.2pp) more likely to adopt (81.6% vs 72.1%)"
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 12.88 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 11.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 14.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 4.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 3.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 4.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 28.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 50.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 23.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 25.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 3.83 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 3.4 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 4.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 1.38 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 18.72 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 21.88 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 26.78 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 7.12 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 9.65 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 11.54 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 13.79 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 5.73 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 42.63 is on the cited page but not in the quote
- **warn** `tasks[3].results[7].effect:se` number_on_page_not_in_quote: se = 3.64 is on the cited page but not in the quote
- **warn** `tasks[3].results[9].effect:se` number_on_page_not_in_quote: se = 3.56 is on the cited page but not in the quote
- **warn** `tasks[3].results[11].effect:se` number_on_page_not_in_quote: se = 3.26 is on the cited page but not in the quote
- **warn** `tasks[3].results[13].effect:se` number_on_page_not_in_quote: se = 4.04 is on the cited page but not in the quote
- **warn** `tasks[3].results[15].effect:se` number_on_page_not_in_quote: se = 1.34 is on the cited page but not in the quote
- **warn** `tasks[3].results[17].effect:se` number_on_page_not_in_quote: se = 18.39 is on the cited page but not in the quote
- **warn** `tasks[3].results[19].effect:se` number_on_page_not_in_quote: se = 18.41 is on the cited page but not in the quote
- **warn** `tasks[3].results[21].effect:se` number_on_page_not_in_quote: se = 22.21 is on the cited page but not in the quote
- **warn** `tasks[3].results[23].effect:se` number_on_page_not_in_quote: se = 7.73 is on the cited page but not in the quote
- **warn** `tasks[3].results[25].effect:se` number_on_page_not_in_quote: se = 22.17 is on the cited page but not in the quote
- **warn** `tasks[3].results[27].effect:se` number_on_page_not_in_quote: se = 19.41 is on the cited page but not in the quote
- **warn** `tasks[3].results[29].effect:se` number_on_page_not_in_quote: se = 23.58 is on the cited page but not in the quote
- **warn** `tasks[3].results[31].effect:se` number_on_page_not_in_quote: se = 6.57 is on the cited page but not in the quote
- **warn** `tasks[4].results[7].effect:se` number_on_page_not_in_quote: se = 16.51 is on the cited page but not in the quote
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Microsoft DiD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “Accenture DiD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “Anon. Comp. DiD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[7]` exhibit_column_unreferenced: column “Pooled DiD” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Mean Dep” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “ITT” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “IV” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[2]` exhibit_column_unreferenced: column “Microsoft IV” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[4]` exhibit_column_unreferenced: column “Accenture IV” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].header[6]` exhibit_column_unreferenced: column “Pooled IV” of Table 5 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[1]` exhibit_column_unreferenced: column “DiD Short Term” of Table 6 is never cited although the panel is in use
- **warn** `exhibits[Table 6].panels[0].header[2]` exhibit_column_unreferenced: column “DiD Long Term” of Table 6 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_USAGE
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_ACCEPT
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_PR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_ANY_APPR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_BSR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_BUILDS
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_APPR_RATE
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_COMMITS
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_CONFLICTS
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_COMMENTS
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C6 on O_CONFLICTS_FILE
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 10 of 11; outcomes 11 of 13
- estimands: 103 in both runs, 39 only here, 24 only in r2
- estimates: 10 stable, 1 with a differing field, 38 without a counterpart in r2, 7 extra in r2 (1 matched by their cell under another estimand)
- design cells equal: study 11/14, tasks 20/20, arms 80/80
- design cells over 0 runs and the primary: 131 agree, 3 settled by a majority (uncertainty marker), 12 unsettled (for a coder)

Disagreements:

- `tasks[4].results[1]`: estimate est_40: run r2 gives n_obs=204
- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data',) (1)
- `study.sample_size`: 5120 by 2 of 3 readings; also 3054 (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also ('entry_level',) (1)
- `tasks[0].arms[2].sample_population_type`: 2 readings, no majority: None (1), other (1)
- `tasks[0].arms[2].sample_expertise`: 2 readings, no majority: None (1), not_applicable (1)
- `tasks[0].arms[2].sample_representativeness`: 2 readings, no majority: None (1), non_representative_sample (1)
- `tasks[1].arms[2].sample_population_type`: 2 readings, no majority: None (1), other (1)
- `tasks[1].arms[2].sample_expertise`: 2 readings, no majority: None (1), not_applicable (1)
- `tasks[1].arms[2].sample_representativeness`: 2 readings, no majority: None (1), non_representative_sample (1)
- `tasks[2].arms[2].sample_population_type`: 2 readings, no majority: None (1), other (1)
- `tasks[2].arms[2].sample_expertise`: 2 readings, no majority: None (1), not_applicable (1)
- `tasks[2].arms[2].sample_representativeness`: 2 readings, no majority: None (1), non_representative_sample (1)
- `tasks[4].arms[2].sample_population_type`: 2 readings, no majority: None (1), other (1)
- `tasks[4].arms[2].sample_expertise`: 2 readings, no majority: None (1), not_applicable (1)
- `tasks[4].arms[2].sample_representativeness`: 2 readings, no majority: None (1), non_representative_sample (1)
