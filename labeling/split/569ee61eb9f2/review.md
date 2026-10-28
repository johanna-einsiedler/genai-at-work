# Split extraction, a trial — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Four passes run 2026-10-28 00:03 with gemini-3.1-pro-preview, prompt version e70d3eb723+fefeff93b1; 140,856 input and 120,393 output tokens, about $1.73. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft Experiment | RCT at Microsoft | software developers at Microsoft | p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” |
| T2 | Accenture Experiment | RCT at Accenture | software developers at Accenture | p. 6 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” |
| T3 | Anonymous Company Experiment | Staggered rollout RCT at Anonymous Company | software developers at Anonymous Company | p. 6 ✓ “The Anonymous Company experiment started in October 2023. It involved 3,054 developers who were all eventually invited to use Copilot.” |
| T4 | First Accenture Experiment | Abandoned RCT at Accenture subsetted to retained employees | retained software developers at Accenture | p. 32 ✓ “another experiment conducted by Accenture in April 2023... subset to the 204 developers who were not let go for our analysis” |
| T5 | Pooled Analysis | Precision-weighted average across experiments | software developers across Microsoft, Accenture, and Anonymous Company | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| T1 | T1, T5 |  |  | Microsoft Treatment | email encouragement and access to GitHub Copilot | software developers at Microsoft |  |  | p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” |
| C | T1, T5 | yes | no_ai_concurrent | Microsoft Control | no access to Copilot initially | software developers at Microsoft |  |  | p. 5 ✓ “Control group participants did not receive any communication as part of the study, even when they were eventually allowed access.” |
| T2 | T2, T5 |  |  | Accenture Treatment | email encouragement, access to Copilot, and training | software developers at Accenture |  |  | p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” |
| T3 | T2, T5 | yes | no_ai_concurrent | Accenture Control | no access to Copilot initially | software developers at Accenture |  |  | p. 6 ✓ “The experiment ended in December 2023 when the control group was granted access to Copilot.” |
| T4 | T3, T5 |  |  | Anonymous Treatment | access to Copilot | software developers at Anonymous Company |  |  | p. 6 ✓ “all users gained access to the tool over two months, but access dates were randomized” |
| T5 | T3, T5 | yes | no_ai_concurrent | Anonymous Control | later staggered access to Copilot | software developers at Anonymous Company |  |  | p. 6 ✓ “The invitation dates were randomized, with new invites being sent out weekly between September 2023 and October 2023.” |
| T6 | T4 |  |  | First Accenture Treatment | access to Copilot | retained software developers at Accenture |  |  | p. 32 ✓ “we proceed to analyze this experiment in this appendix by imputing that nobody in the Control group adopts Copilot until October ’23” |
| T7 | T4 | yes | no_ai_concurrent | First Accenture Control | no access to Copilot initially | retained software developers at Accenture |  |  | p. 32 ✓ “we lack adoption data for the control group until October ’23. Without this adoption data, any analysis is potentially biased.” |
| T8 | T5 |  |  | Pooled Treatment | access to Copilot across all three experiments | treated developers across experiments |  |  | p. 12 ✓ “we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T9 | T5 | yes | no_ai_concurrent | Pooled Control | no access to Copilot initially across all three experiments | control developers across experiments |  |  | p. 12 ✓ “we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| o1 | Pull Requests | count | up | productivity_volume | performance | worker | completed pull requests tracked through version control | p. 6 ✓ “A main outcome of interest is the number of “pull requests”.” |
| o2 | Commits | count | up | productivity_volume | performance | worker | tracking smaller changes through commits | p. 6 ✓ “Before submitting a pull request, a developer will work separately on her code, tracking smaller changes through “commits.”” |
| o3 | Builds | count | up | productivity_volume | performance | worker | number of times code was compiled | p. 6 ✓ “Periodically, the developer will “build” the code they are working on” |
| o4 | Build Success Rate | rate | up | productivity_quality | performance | worker | whether it compiled successfully | p. 6 ✓ “Periodically, the developer will “build” the code they are working on, and we can observe whether it compiled successfully.” |
| o5 | Approval Rate | rate | up | productivity_quality | performance | worker | fraction of reviewers who approved a given PR | p. 13 ✓ “we construct an approval rate—the fraction of reviewers who approved a given PR” |
| o6 | Any Approver? | binary | up | productivity_quality | performance | worker | binary indicator of whether the PR received at least one approval | p. 13 ✓ “as well as a binary indicator of whether the PR received at least one approval.” |
| o7 | # Comments Received | count | down | productivity_quality | performance | worker | total number of comments a PR receives | p. 13 ✓ “We also observe the total number of comments a PR receives” |
| o8 | # Conflicts | count | down | productivity_quality | performance | worker | number of merge conflicts per PR | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file” |
| o9 | # Conflicts Per File | rate | down | productivity_quality | performance | worker | number of merge conflicts per file | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file” |
| o10 | Hours To PR Completion | hours | down | productivity_time | performance | worker | time elapsed between initial submission and incorporation | p. 13 ✓ “Finally, we measure the time elapsed between a PR’s initial submission and its eventual incorporation into the codebase.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e2 | T1 | T1 vs C | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e3 | T1 | T1 vs C | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Commits | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e4 | T1 | T1 vs C | o2 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Commits | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e5 | T1 | T1 vs C | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Builds | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e6 | T1 | T1 vs C | o3 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Builds | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e7 | T1 | T1 vs C | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Build Success Rate | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e8 | T1 | T1 vs C | o4 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Build Success Rate | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e9 | T2 | T2 vs T3 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e10 | T2 | T2 vs T3 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e11 | T2 | T2 vs T3 | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Commits | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e12 | T2 | T2 vs T3 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Commits | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e13 | T2 | T2 vs T3 | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Builds | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e14 | T2 | T2 vs T3 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Builds | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e15 | T2 | T2 vs T3 | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Build Success Rate | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e16 | T2 | T2 vs T3 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Build Success Rate | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e17 | T3 | T4 vs T5 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Anonymous, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e18 | T3 | T4 vs T5 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Anonymous, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e19 | T5 | T8 vs T9 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e20 | T5 | T8 vs T9 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Pull Requests | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e21 | T5 | T8 vs T9 | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Commits | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e22 | T5 | T8 vs T9 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Commits | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e23 | T5 | T8 vs T9 | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Builds | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e24 | T5 | T8 vs T9 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Builds | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e25 | T5 | T8 vs T9 | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Build Success Rate | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e26 | T5 | T8 vs T9 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Build Success Rate | p. 12 ✓ “This table provides difference-in-difference estimates (DiD) and weighted IV (W-IV) estimates of the effect of GitHub Copilot adoption on various productivity measures.” |
| e27 | T1 | T1 vs C | o5 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on Approval Rate | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e28 | T1 | T1 vs C | o5 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Approval Rate | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e29 | T1 | T1 vs C | o6 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on Any Approver? | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e30 | T1 | T1 vs C | o6 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Any Approver? | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e31 | T1 | T1 vs C | o7 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on # Comments Received | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e32 | T1 | T1 vs C | o7 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Comments Received | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e33 | T1 | T1 vs C | o8 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on # Conflicts | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e34 | T1 | T1 vs C | o8 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Conflicts | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e35 | T1 | T1 vs C | o9 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on # Conflicts Per File | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e36 | T1 | T1 vs C | o9 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Conflicts Per File | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e37 | T1 | T1 vs C | o10 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on Hours To PR Completion | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e38 | T1 | T1 vs C | o10 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Hours To PR Completion | p. 14 ✓ “This table investigates the effects of GitHub Copilot adoption on various measures of code quality.” |
| e39 | T1 | T1 vs C | o1 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Pull Requests at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e40 | T1 | T1 vs C | o1 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Pull Requests at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e41 | T1 | T1 vs C | o2 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Commits at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e42 | T1 | T1 vs C | o2 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Commits at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e43 | T1 | T1 vs C | o3 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Builds at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e44 | T1 | T1 vs C | o3 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Builds at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e45 | T1 | T1 vs C | o4 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Build Success Rate at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e46 | T1 | T1 vs C | o4 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Build Success Rate at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e47 | T2 | T2 vs T3 | o1 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Pull Requests at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e48 | T2 | T2 vs T3 | o1 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Pull Requests at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e49 | T2 | T2 vs T3 | o2 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Commits at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e50 | T2 | T2 vs T3 | o2 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Commits at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e51 | T2 | T2 vs T3 | o3 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Builds at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e52 | T2 | T2 vs T3 | o3 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Builds at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e53 | T2 | T2 vs T3 | o4 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Build Success Rate at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e54 | T2 | T2 vs T3 | o4 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Build Success Rate at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e55 | T5 | T8 vs T9 | o1 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Pull Requests at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e56 | T5 | T8 vs T9 | o1 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Pull Requests at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e57 | T5 | T8 vs T9 | o2 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Commits at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e58 | T5 | T8 vs T9 | o2 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Commits at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e59 | T5 | T8 vs T9 | o3 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Builds at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e60 | T5 | T8 vs T9 | o3 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Builds at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e61 | T5 | T8 vs T9 | o4 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Build Success Rate at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e62 | T5 | T8 vs T9 | o4 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Build Success Rate at Initial phase | p. 25 ✓ “We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments” |
| e63 | T5 | T8 vs T9 | o1 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e64 | T5 | T8 vs T9 | o1 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e65 | T5 | T8 vs T9 | o1 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e66 | T5 | T8 vs T9 | o1 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e67 | T5 | T8 vs T9 | o2 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Commits at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e68 | T5 | T8 vs T9 | o2 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Commits at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e69 | T5 | T8 vs T9 | o2 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Commits at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e70 | T5 | T8 vs T9 | o2 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Commits at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e71 | T5 | T8 vs T9 | o3 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Builds at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e72 | T5 | T8 vs T9 | o3 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Builds at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e73 | T5 | T8 vs T9 | o3 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Builds at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e74 | T5 | T8 vs T9 | o3 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Builds at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e75 | T5 | T8 vs T9 | o4 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e76 | T5 | T8 vs T9 | o4 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Short Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e77 | T5 | T8 vs T9 | o4 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e78 | T5 | T8 vs T9 | o4 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Long Term | p. 27 ✓ “We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months” |
| e79 | T4 | T6 vs T7 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In First Accenture, Treatment vs Control on Pull Requests | p. 33 ✓ “This table provides estimates of the effect of GitHub Copilot adoption on the number of Pull Requests, Commits, Builds, and Build Success Rates in the first Accenture experiment.” |
| e80 | T4 | T6 vs T7 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In First Accenture, Treatment vs Control on Commits | p. 33 ✓ “This table provides estimates of the effect of GitHub Copilot adoption on the number of Pull Requests, Commits, Builds, and Build Success Rates in the first Accenture experiment.” |
| e81 | T4 | T6 vs T7 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In First Accenture, Treatment vs Control on Builds | p. 33 ✓ “This table provides estimates of the effect of GitHub Copilot adoption on the number of Pull Requests, Commits, Builds, and Build Success Rates in the first Accenture experiment.” |
| e82 | T4 | T6 vs T7 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In First Accenture, Treatment vs Control on Build Success Rate | p. 33 ✓ “This table provides estimates of the effect of GitHub Copilot adoption on the number of Pull Requests, Commits, Builds, and Build Success Rates in the first Accenture experiment.” |
| e83 | T1 | T1 vs C | o1 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Pull Requests, for Short Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e84 | T1 | T1 vs C | o1 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Pull Requests, for Long Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e85 | T1 | T1 vs C | o1 | Junior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Pull Requests, for Junior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e86 | T1 | T1 vs C | o1 | Senior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Pull Requests, for Senior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e87 | T1 | T1 vs C | o1 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Pull Requests, for Low Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e88 | T1 | T1 vs C | o1 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Pull Requests, for High Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e89 | T1 | T1 vs C | o2 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Commits, for Short Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e90 | T1 | T1 vs C | o2 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Commits, for Long Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e91 | T1 | T1 vs C | o2 | Junior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Commits, for Junior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e92 | T1 | T1 vs C | o2 | Senior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Commits, for Senior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e93 | T1 | T1 vs C | o2 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Commits, for Low Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e94 | T1 | T1 vs C | o2 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Commits, for High Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e95 | T1 | T1 vs C | o3 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Builds, for Short Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e96 | T1 | T1 vs C | o3 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Builds, for Long Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e97 | T1 | T1 vs C | o3 | Junior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Builds, for Junior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e98 | T1 | T1 vs C | o3 | Senior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Builds, for Senior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e99 | T1 | T1 vs C | o3 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Builds, for Low Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e100 | T1 | T1 vs C | o3 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Builds, for High Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e101 | T1 | T1 vs C | o4 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate, for Short Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e102 | T1 | T1 vs C | o4 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate, for Long Tenure | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e103 | T1 | T1 vs C | o4 | Junior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate, for Junior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e104 | T1 | T1 vs C | o4 | Senior Level |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate, for Senior Level | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e105 | T1 | T1 vs C | o4 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate, for Low Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e106 | T1 | T1 vs C | o4 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6, Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate, for High Pre-Productivity | p. 18 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e107 | T1 | T1 vs C | o1 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests, for Short Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e108 | T1 | T1 vs C | o1 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests, for Long Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e109 | T1 | T1 vs C | o1 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests, for Junior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e110 | T1 | T1 vs C | o1 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests, for Senior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e111 | T1 | T1 vs C | o1 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests, for Low Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e112 | T1 | T1 vs C | o1 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests, for High Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e113 | T1 | T1 vs C | o2 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits, for Short Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e114 | T1 | T1 vs C | o2 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits, for Long Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e115 | T1 | T1 vs C | o2 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits, for Junior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e116 | T1 | T1 vs C | o2 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits, for Senior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e117 | T1 | T1 vs C | o2 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits, for Low Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e118 | T1 | T1 vs C | o2 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits, for High Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e119 | T1 | T1 vs C | o3 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds, for Short Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e120 | T1 | T1 vs C | o3 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds, for Long Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e121 | T1 | T1 vs C | o3 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds, for Junior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e122 | T1 | T1 vs C | o3 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds, for Senior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e123 | T1 | T1 vs C | o3 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds, for Low Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e124 | T1 | T1 vs C | o3 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds, for High Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e125 | T1 | T1 vs C | o4 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate, for Short Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e126 | T1 | T1 vs C | o4 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate, for Long Tenure | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e127 | T1 | T1 vs C | o4 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate, for Junior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e128 | T1 | T1 vs C | o4 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate, for Senior Level | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e129 | T1 | T1 vs C | o4 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate, for Low Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e130 | T1 | T1 vs C | o4 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate, for High Pre-Productivity | p. 26 ✓ “This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e131 | T1 | T1 vs C | o1 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e132 | T1 | T1 vs C | o1 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e133 | T1 | T1 vs C | o1 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e134 | T1 | T1 vs C | o1 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e135 | T1 | T1 vs C | o1 | Pre-Productivity Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e136 | T1 | T1 vs C | o1 | Pre-Productivity Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e137 | T1 | T1 vs C | o1 | Pre-Productivity Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e138 | T1 | T1 vs C | o1 | Pre-Productivity Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e139 | T1 | T1 vs C | o2 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Tenure Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e140 | T1 | T1 vs C | o2 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Tenure Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e141 | T1 | T1 vs C | o2 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Tenure Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e142 | T1 | T1 vs C | o2 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Tenure Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e143 | T1 | T1 vs C | o2 | Pre-Productivity Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e144 | T1 | T1 vs C | o2 | Pre-Productivity Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e145 | T1 | T1 vs C | o2 | Pre-Productivity Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e146 | T1 | T1 vs C | o2 | Pre-Productivity Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e147 | T1 | T1 vs C | o3 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Tenure Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e148 | T1 | T1 vs C | o3 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Tenure Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e149 | T1 | T1 vs C | o3 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Tenure Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e150 | T1 | T1 vs C | o3 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Tenure Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e151 | T1 | T1 vs C | o3 | Pre-Productivity Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e152 | T1 | T1 vs C | o3 | Pre-Productivity Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e153 | T1 | T1 vs C | o3 | Pre-Productivity Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e154 | T1 | T1 vs C | o3 | Pre-Productivity Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e155 | T1 | T1 vs C | o4 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e156 | T1 | T1 vs C | o4 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e157 | T1 | T1 vs C | o4 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e158 | T1 | T1 vs C | o4 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e159 | T1 | T1 vs C | o4 | Pre-Productivity Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q1 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e160 | T1 | T1 vs C | o4 | Pre-Productivity Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q2 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e161 | T1 | T1 vs C | o4 | Pre-Productivity Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q3 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |
| e162 | T1 | T1 vs C | o4 | Pre-Productivity Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q4 | p. 38 ✓ “This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate” |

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
| # Conflicts | 0.02 | -3.05 | -126.81 | 7.52 |
| # Conflicts (SE) | (0.07) | (15.66) | (110.03) | (50.16) |
| # Conflicts Per File | 0.01 | 1.65 | -31.40 | -9.50 |
| # Conflicts Per File (SE) | (0.04) | (6.80) | (44.92) | (23.92) |
| Hours To PR Completion | 21.84 | 8.74 | 58.77 | -7.02 |
| Hours To PR Completion (SE) | (48.55) | (8.05) | (55.03) | (25.27) |

*Notes:* Notes: This table investigates the effects of GitHub Copilot adoption on various measures of code quality . All quality measures are first computed PR-by-PR, and then averaged across all PRs in a developer-week; if there are no PRs in a given week, the outcome is set to missing. Approval Rate refers to the total number of approvers divided by the total number of reviewers for a pull request. Any Approver? is a dummy that is one if and only if there was at least one approver for a pull request. The # Comments Received refers to the total number of comments that a PR received. The # Conflicts refers to the number of merge conflicts, and # Conflicts Per File divides by the number of files touched to correct for a potential change in the scope of PRs. Hours to PR Completion measures how long it takes between a PR being posted and it being merged to the code base. All effects come from linear regressions, but are expressed as % of the pre-treatment mean. *10%, **5%, ***1%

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

*Notes:* Notes: We investigate the ITT effects of assigning a developer to the treatment group in the Microsoft and Accenture experiments, cutting the sample just before the Control group adopts Copilot. With the exception of builds at Accenture, we find no statistically significant effect of being assigned to the treatment group on outcomes. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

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

*Notes:* Notes: We separate out treatment effects by whether a developer has adopted GitHub Copilot within the last three months (“Short Term”) or has used GitHub Copilot for at least three months already (“Long Term”). While DiD estimates suggest the treatment effect may be growing over time, our experimental (weighted IV) estimates are underpowered to confirm this using experimental variation. All effects were estimated in linear regressions but are expressed as a % of the pre-treatment mean. *10%, **5%, ***1%

### Table 7 (p. 32) — Balance Table for First Accenture Experiment

Cells found on the page: 24/24 (table_cells).

|  | Control Mean | Control Std. Dev | Treatment Mean | Treatment Std. Dev | Difference | p-value |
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

*Notes:* Notes:This table builds on Table 3 by reporting the results of additional specifications. Each entry can be interpreted as an estimate of the percentage effect of adoption of GitHub Copilot. DiD is like in Table 3, DiD-P is like DiD but runs a Poisson model and then reports 100⇤(exp(b) 1)), IV is like W-IV in Table 3 but without weighting the regression by adoption differences, W-IV is like in Table 3.

### Figure 1 (p. 7) — Figure 1: Distribution of Pull Requests (Conditional on Above Zero)

This figure provides, for each experiment, a bar chart depicting the distribution of our primary outcome variable, the number of completed pull requests.

| label | value |
|---|---|
| (a) Microsoft | 37.09% > 0 |
| (b) Accenture | 12.90% > 0 |
| (c) Anonymous | 34.01% > 0 |

Numbers found on the page: 3/3.

### Figure 2 (p. 9) — Figure 2: Cumulative Adoption Rates

The first two graphs show the cumulative rate of adoption over time for software developers in both the treatment and control groups across various experiments.

### Figure 3 (p. 16) — Figure 3: Heterogeneity of Adoption of Copilot

This figure explores heterogeneous adoption patterns of Copilot across developer tenure, level, and pre-period productivity .

### Figure 4 (p. 17) — Figure 4: Heterogeneity of Usage of Copilot

This figure explores heterogeneous usage patterns of Copilot across developer tenure, level, and pre-period productivity .

### Figure 5 (p. 17) — Figure 5: Heterogeneity of Fraction of Suggestions Accepted

This figure shows the fraction of Copilot suggestions that developers accept; short-tenure developers are slightly and less productive developers are much more likely to accept suggestions.

### Figure 6 (p. 18) — Figure 6: Heterogeneity of Copilot Effect (Weighted IV)

This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) which level a developer was employed at and (c) the productivity of the developer before the start of the experiment.

### Figure 7 (p. 26) — Figure 7: Heterogeneity of Copilot Effect (ITT)

This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) the level at which a developer was employed and (c) the productivity of the developer before the start of the experiment.

### Figure 8 (p. 33) — Figure 8: Cumulative Adoption Rates for First Accenture Experiment

This graph shows the cumulative rate of adoption over time for software developers in both the treatment and control groups in the first Accenture experiment.

### Figure 9 (p. 34) — Figure 9: E-mail Sent to Participants in the Microsoft Experiment

This figure exhibits the copy that was sent to participants in the Microsoft experiment.

### Figure 10 (p. 36) — Figure 10: Heterogeneity of Effect of Copilot (Unweighted IV)

This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) which level a developer was employed at, and (c) the developer’s pre-experiment productivity .

### Figure 11 (p. 37) — Figure 11: Regression Weights

This figure provides the weights used in the W-IV estimates underlying Tables 3 and 8.

### Figure 12 (p. 38) — Figure 12: Heterogeneity of Copilot Effect based on Quantiles

This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate, broken out by (a) the developer’s tenure with Microsoft at the beginning of the experiment, and (b) the developer’s productivity prior to the start of the experiment.

### Numbers stated in the text

- p. 2 ✓ “Eloundou et al. (2024) estimate that generative AI can perform tasks associated with over 80% of U.S. jobs, with particularly high task coverage in occupations requiring advanced degrees.” — Percentage of U.S. jobs whose tasks generative AI can perform.
- p. 2 ✓ “These experiments randomly assigned access to Copilot, a coding assistant developed by GitHub in collaboration with OpenAI, to just under five thousand software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company (henceforth Anonymous Company).” — Number of software developers in the field experiments.
- p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” — Effect of the coding assistant on weekly completed tasks.
- p. 2 ✓ “When we look at outcomes of secondary interest, our results support this interpretation, with a 13.55% (SE: 10.0%) increase in the number of code updates (commits) and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” — Effect of the coding assistant on code commits and builds.
- p. 2 ✓ “Copilot is used by 1.3 million subscribers and more than 50,000 businesses (Microsoft Corporation 2025).” — Number of subscribers and businesses using Copilot.
- p. 3 ✓ “In a lab-in-the-field experiment on consultants employed by Boston Consulting Group, Dell’Acqua et al. (2023) finds that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12%–25%.” — Prior estimates of AI productivity gains for consultants.
- p. 3 ✓ “For instance, Brynjolfsson, Li, and Raymond (2025) finds that an AI-based conversational assistant increases the productivity of customer chat support agents by 14%.” — Prior estimates of AI productivity gains for chat support agents.
- p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” — Sample size for the Microsoft experiment.
- p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” — Percentage of Microsoft developers randomly assigned to the treatment group.
- p. 5 ✓ “In particular, 616 developers were randomized individually, and 1,130 developers were randomized at the team level, with an average team size of 6.2.” — Details of the randomization levels and team size at Microsoft.
- p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” — Sample size and treatment assignment percentage for the Accenture experiment.
- p. 6 ✓ “It involved 3,054 developers who were all eventually invited to use Copilot.” — Sample size for the Anonymous Company experiment.
- p. 8 ✓ “In Panel (a), we observe that during the first two weeks of the Microsoft experiment, only 8.5 % of the treated group signed up for GitHub Copilot.” — Initial adoption rate in the Microsoft treatment group.
- p. 8 ✓ “These additional emails increased the take-up rate to 42.5% within two weeks.” — Take-up rate in the Microsoft experiment following email reminders.
- p. 8 ✓ “As discussed before, the initial compliance in the control group was not perfect because a few control group developers (0.5%) required access to Copilot to work on related products.” — Percentage of control group developers with access to Copilot at Microsoft.
- p. 8 ✓ “However, even in January 2024, adoption in the control group (64.0%) still remained below that in the treated group (75.6%), thus providing (limited) long-run variation in adoption generated by the experiment.” — Long-run adoption rates for the control and treatment groups at Microsoft.
- p. 9 ✓ “By April 2024, the treated group’s adoption rate was 69.4%, while the control group’s adoption rate was 24.4%.” — Adoption rates for the control and treatment groups at Accenture in April 2024.
- p. 10 ✓ “rate is signiﬁcantly below 100% in all three experiments, with around 30-40% of the developers not even trying the product” — Percentage of developers not trying Copilot across all experiments.
- p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we find a negative and statistically insignificant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” — Treatment effect estimate on pull requests for the abandoned Accenture experiment.
- p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically significant.” — Treatment effect estimate on commits and builds for the abandoned Accenture experiment.
- p. 13 ✓ “The preferred combined estimate does not change much when we include this second Accenture experiment: the number of pull requests made by developers increases by 21.34% (SE: 9.92%), the number of commits increases by 15.39% (SE: 9.69%), and the number of builds increases by 37.03% (SE: 12.22%).” — Combined effect estimates on outcomes including the abandoned Accenture experiment.
- p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%, suggesting that the code produced after adoption of Copilot is more likely to be merged into the main codebase, a positive signal of quality.” — Increase in the approval rate of pull requests.
- p. 19 ✓ “The same effect is at play for junior developers, who are 4.7pp (SE: 2.2pp) more likely to adopt (79.2% vs. 74.4%), though the adoption difference is slightly smaller in this dimension.” — Difference in adoption rates between junior and senior developers.
- p. 19 ✓ “Finally, Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” — Difference in suggestion acceptance rate for higher-tenure developers.
- p. 19 ✓ “When comparing junior to senior developers, this difference in acceptance rates is much smaller at 1.8% (or 0.5pp), though it goes in the same direction as senior developers being less likely to accept AI suggestions.” — Difference in suggestion acceptance rate between junior and senior developers.
- p. 19 ✓ “While our estimates are noisy and not statistically significant at conventional levels, the pattern persists across all three main outcome measures: short-tenure developers increase their output by 27% to 39% while long-tenure developers experience smaller gains of 8% to 13%.” — Treatment effect estimates on output broken down by developer tenure.
- p. 19 ✓ “Still, there is no difference in usage conditional on adoption between junior and senior developers in Figure 4(b), and we see in Figure 6(b) that junior developers increase their output by 21% to 40% while senior developers have more marginal gains of 7% to 16%.” — Treatment effect estimates on output broken down by developer seniority.
- p. 20 ✓ “To summarize, we find that usage of a generative AI code suggestion tool increases software developer productivity by 26.08% (SE: 10.3%).” — Summary of the main productivity effect estimate of the generative AI tool.
- p. 20 ✓ “We note that this estimate is substantially smaller than the 58% decrease Peng et al. (2023) find for the time to complete a software engineering task in the lab.” — Comparison of productivity effect to a previous laboratory study.
- p. 24 ✓ “In the original sample of the dataset, we have 1,746 individuals.” — Original dataset sample size for the Microsoft experiment.
- p. 24 ✓ “We kept only software developers, which leaves us with 1,538, and we dropped people who switched organizations, leaving us 1,522.” — Sample size reduction steps for the Microsoft experiment.
- p. 24 ✓ “Finally, we dropped one individual who adopted Copilot before the experiment started, with a final sample of 1,521.” — Final sample size for the Microsoft experiment.
- p. 24 ✓ “After dropping individuals with no outcome measures, we are left with 320.” — Sample size reduction for the Accenture experiment.
- p. 24 ✓ “After further dropping individuals who left the company, we are left with a final sample of 316.” — Final sample size for the Accenture experiment.
- p. 24 ✓ “We drop individuals who have shown/adopted before they were given access, and are left with a final sample of 3,030 individuals.” — Final sample size for the Anonymous Company experiment.
- p. 25 ✓ “In particular, we restrict attention to the first 29 weeks for the Microsoft experiment and the first 21 weeks for the Accenture experiment.” — Time windows for analyzing the intent-to-treat effects.
- p. 25 ✓ “At Microsoft, only 44.2% of developers adopted Copilot in the first 29 weeks (and this is with adoption significantly accelerating towards the end of this period).” — Adoption rate for Microsoft developers in the initial 29-week phase.
- p. 25 ✓ “At Accenture, adoption was only slightly higher at 61.7% by the end of the initial phase.” — Adoption rate for Accenture developers in the initial phase.
- p. 30 ✓ “This is also evident in Table 2, which shows a significantly lower average number of weekly pull requests at Accenture compared to Microsoft (0.13 vs. 0.86).” — Comparison of weekly pull requests between Accenture and Microsoft.

## c. The estimates mapped to the estimands

### e1 — In Microsoft, Treatment vs Control on Pull Requests

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1_main | main | Table 3, col Microsoft W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 27.38** | 27.38 | percent_change | percent | 12.88 |  |  | ** |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |

*Why est_e1_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e2 — In Microsoft, Treatment vs Control on Pull Requests

*No estimate mapped.*

### e3 — In Microsoft, Treatment vs Control on Commits

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3_main | main | Table 3, col Microsoft W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | 18.32 | 18.32 | percent_change | percent | 11.25 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” |  |

*Why est_e3_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e4 — In Microsoft, Treatment vs Control on Commits

*No estimate mapped.*

### e5 — In Microsoft, Treatment vs Control on Builds

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5_main | main | Table 3, col Microsoft W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 23.19 | 23.19 | percent_change | percent | 14.2 |  |  |  |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” |  |

*Why est_e5_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e6 — In Microsoft, Treatment vs Control on Builds

*No estimate mapped.*

### e7 — In Microsoft, Treatment vs Control on Build Success Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7_main | main | Table 3, col Microsoft W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -1.34 | -1.34 | percent_change | percent | 4.23 |  |  |  |  | treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |

*Why est_e7_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e8 — In Microsoft, Treatment vs Control on Build Success Rate

*No estimate mapped.*

### e9 — In Accenture, Treatment vs Control on Pull Requests

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9_main | main | Table 3, col Accenture W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 17.94 | 17.94 | percent_change | percent | 18.72 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |

*Why est_e9_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e10 — In Accenture, Treatment vs Control on Pull Requests

*No estimate mapped.*

### e11 — In Accenture, Treatment vs Control on Commits

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11_main | main | Table 3, col Accenture W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | -4.48 | -4.48 | percent_change | percent | 21.88 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” |  |

*Why est_e11_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e12 — In Accenture, Treatment vs Control on Commits

*No estimate mapped.*

### e13 — In Accenture, Treatment vs Control on Builds

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e13_main | main | Table 3, col Accenture W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 92.40*** | 92.4 | percent_change | percent | 26.78 |  |  | *** |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” |  |

*Why est_e13_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e14 — In Accenture, Treatment vs Control on Builds

*No estimate mapped.*

### e15 — In Accenture, Treatment vs Control on Build Success Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15_main | main | Table 3, col Accenture W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -17.40** | -17.4 | percent_change | percent | 7.12 |  |  | ** |  | treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |

*Why est_e15_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e16 — In Accenture, Treatment vs Control on Build Success Rate

*No estimate mapped.*

### e17 — In Anonymous, Treatment vs Control on Pull Requests

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17_main | main | Table 3, col Anon. Comp. W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 54.03 | 54.03 | percent_change | percent | 42.63 |  |  |  |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” |  |

*Why est_e17_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e18 — In Anonymous, Treatment vs Control on Pull Requests

*No estimate mapped.*

### e19 — In Pooled, Treatment vs Control on Pull Requests

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19_main | main | Table 3, col Pooled W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 26.08** | 26.08 | percent_change | percent | 10.3 |  |  | ** |  | treatment assignment | p. 12 ✓ “Pull Requests \| 7.63*** \| 27.38** \| 52.65*** \| 17.94 \| 1.70 \| 54.03 \| 6.24*** \| 26.08**” | p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08%... increase” |

*Why est_e19_main is the main estimate:* Preferred specification across experiments in the text

### e20 — In Pooled, Treatment vs Control on Pull Requests

*No estimate mapped.*

### e21 — In Pooled, Treatment vs Control on Commits

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e21_main | main | Table 3, col Pooled W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | 13.55 | 13.55 | percent_change | percent | 10.0 |  |  |  |  | treatment assignment | p. 12 ✓ “Commits \| 7.03*** \| 18.32 \| 12.85 \| -4.48 \| - \| - \| 7.25*** \| 13.55” | p. 2 ✓ “with a 13.55%... increase in the number of code updates... and a 38.38%... increase in the number of times code was compiled.” |

*Why est_e21_main is the main estimate:* Preferred specification across experiments in the text

### e22 — In Pooled, Treatment vs Control on Commits

*No estimate mapped.*

### e23 — In Pooled, Treatment vs Control on Builds

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e23_main | main | Table 3, col Pooled W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 38.38*** | 38.38 | percent_change | percent | 12.55 |  |  | *** |  | treatment assignment | p. 12 ✓ “Builds \| 7.11*** \| 23.19 \| 39.66*** \| 92.40*** \| - \| - \| 8.23*** \| 38.38***” | p. 2 ✓ “with a 13.55%... increase in the number of code updates... and a 38.38%... increase in the number of times code was compiled.” |

*Why est_e23_main is the main estimate:* Preferred specification across experiments in the text

### e24 — In Pooled, Treatment vs Control on Builds

*No estimate mapped.*

### e25 — In Pooled, Treatment vs Control on Build Success Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e25_main | main | Table 3, col Pooled W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -5.53 | -5.53 | percent_change | percent | 3.64 |  |  |  |  | treatment assignment | p. 12 ✓ “Build Success -0.65 -1.34 -20.72*** -17.40** - - -1.13 -5.53” |  |

*Why est_e25_main is the main estimate:* Preferred specification (Weighted IV) for main results

### e26 — In Pooled, Treatment vs Control on Build Success Rate

*No estimate mapped.*

### e27 — In Microsoft, Treatment vs Control on Approval Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e27_main | main | Table 4, col Weighted IV, row Approval Rate | Weighted IV |  | 0.6 |  |  |  |  |  | 9.88*** | 9.88 | percent_change | percent | 3.28 |  |  | *** |  |  | p. 14 ✓ “Approval Rate \| 0.60 \| 3.78*** \| 24.02** \| 9.88***” | p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%” |

*Why est_e27_main is the main estimate:* Consistent with preferred Weighted IV specification

### e28 — In Microsoft, Treatment vs Control on Approval Rate

*No estimate mapped.*

### e29 — In Microsoft, Treatment vs Control on Any Approver?

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29_main | main | Table 4, col Weighted IV, row Any Approver? | Weighted IV |  | 0.37 |  |  |  |  |  | 6.87* | 6.87 | percent_change | percent | 4.08 |  |  | * |  |  | p. 14 ✓ “Any Approver? \| 0.37 \| 4.01** \| 17.83 \| 6.87*” |  |

*Why est_e29_main is the main estimate:* Consistent with preferred Weighted IV specification

### e30 — In Microsoft, Treatment vs Control on Any Approver?

*No estimate mapped.*

### e31 — In Microsoft, Treatment vs Control on # Comments Received

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e31_main | main | Table 4, col Weighted IV, row # Comments Received | Weighted IV |  | 0.92 |  |  |  |  |  | 22.65 | 22.65 | percent_change | percent | 28.07 |  |  |  |  |  | p. 14 ✓ “# Comments Received \| 0.92 \| 11.98 \| 120.34 \| 22.65” |  |

*Why est_e31_main is the main estimate:* Consistent with preferred Weighted IV specification

### e32 — In Microsoft, Treatment vs Control on # Comments Received

*No estimate mapped.*

### e33 — In Microsoft, Treatment vs Control on # Conflicts

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33_main | main | Table 4, col Weighted IV, row # Conflicts | Weighted IV |  | 0.02 |  |  |  |  |  | 7.52 | 7.52 | percent_change | percent | 50.16 |  |  |  |  |  | p. 14 ✓ “# Conflicts \| 0.02 \| -3.05 \| -126.81 \| 7.52” |  |

*Why est_e33_main is the main estimate:* Consistent with preferred Weighted IV specification

### e34 — In Microsoft, Treatment vs Control on # Conflicts

*No estimate mapped.*

### e35 — In Microsoft, Treatment vs Control on # Conflicts Per File

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e35_main | main | Table 4, col Weighted IV, row # Conflicts Per File | Weighted IV |  | 0.01 |  |  |  |  |  | -9.50 | -9.5 | percent_change | percent | 23.92 |  |  |  |  |  | p. 14 ✓ “# Conflicts Per File \| 0.01 \| 1.65 \| -31.40 \| -9.50” |  |

*Why est_e35_main is the main estimate:* Consistent with preferred Weighted IV specification

### e36 — In Microsoft, Treatment vs Control on # Conflicts Per File

*No estimate mapped.*

### e37 — In Microsoft, Treatment vs Control on Hours To PR Completion

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e37_main | main | Table 4, col Weighted IV, row Hours To PR Completion | Weighted IV |  | 21.84 |  |  |  |  |  | -7.02 | -7.02 | percent_change | percent | 25.27 |  |  |  |  |  | p. 14 ✓ “Hours To PR Completion \| 21.84 \| 8.74 \| 58.77 \| -7.02” |  |

*Why est_e37_main is the main estimate:* Consistent with preferred Weighted IV specification

### e38 — In Microsoft, Treatment vs Control on Hours To PR Completion

*No estimate mapped.*

### e39 — In Microsoft, Treatment vs Control on Pull Requests at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e39_main | main | Table 5, col Microsoft IV, row Pull Requests | IV |  |  |  |  |  |  |  | 22.19 | 22.19 | percent_change | percent | 22.02 |  |  |  |  |  | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why est_e39_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e40 — In Microsoft, Treatment vs Control on Pull Requests at Initial phase

*No estimate mapped.*

### e41 — In Microsoft, Treatment vs Control on Commits at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e41_main | main | Table 5, col Microsoft IV, row Commits | IV |  |  |  |  |  |  |  | 18.19 | 18.19 | percent_change | percent | 19.45 |  |  |  |  |  | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why est_e41_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e42 — In Microsoft, Treatment vs Control on Commits at Initial phase

*No estimate mapped.*

### e43 — In Microsoft, Treatment vs Control on Builds at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e43_main | main | Table 5, col Microsoft IV, row Builds | IV |  |  |  |  |  |  |  | 28.89 | 28.89 | percent_change | percent | 24.27 |  |  |  |  |  | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why est_e43_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e44 — In Microsoft, Treatment vs Control on Builds at Initial phase

*No estimate mapped.*

### e45 — In Microsoft, Treatment vs Control on Build Success Rate at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e45_main | main | Table 5, col Microsoft IV, row Build Success Rate | IV |  |  |  |  |  |  |  | 1.81 | 1.81 | percent_change | percent | 7.65 |  |  |  |  |  | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why est_e45_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e46 — In Microsoft, Treatment vs Control on Build Success Rate at Initial phase

*No estimate mapped.*

### e47 — In Accenture, Treatment vs Control on Pull Requests at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e47_main | main | Table 5, col Accenture IV, row Pull Requests | IV |  |  |  |  |  |  |  | 18.65 | 18.65 | percent_change | percent | 18.96 |  |  |  |  |  | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why est_e47_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e48 — In Accenture, Treatment vs Control on Pull Requests at Initial phase

*No estimate mapped.*

### e49 — In Accenture, Treatment vs Control on Commits at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e49_main | main | Table 5, col Accenture IV, row Commits | IV |  |  |  |  |  |  |  | 3.28 | 3.28 | percent_change | percent | 22.86 |  |  |  |  |  | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why est_e49_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e50 — In Accenture, Treatment vs Control on Commits at Initial phase

*No estimate mapped.*

### e51 — In Accenture, Treatment vs Control on Builds at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e51_main | main | Table 5, col Accenture IV, row Builds | IV |  |  |  |  |  |  |  | 111.90*** | 111.9 | percent_change | percent | 27.77 |  |  | *** |  |  | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why est_e51_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e52 — In Accenture, Treatment vs Control on Builds at Initial phase

*No estimate mapped.*

### e53 — In Accenture, Treatment vs Control on Build Success Rate at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e53_main | main | Table 5, col Accenture IV, row Build Success Rate | IV |  |  |  |  |  |  |  | -17.24* | -17.24 | percent_change | percent | 10.09 |  |  | * |  |  | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why est_e53_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e54 — In Accenture, Treatment vs Control on Build Success Rate at Initial phase

*No estimate mapped.*

### e55 — In Pooled, Treatment vs Control on Pull Requests at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e55_main | main | Table 5, col Pooled IV, row Pull Requests | IV |  |  |  |  |  |  |  | 20.16 | 20.16 | percent_change | percent | 14.37 |  |  |  |  |  | p. 25 ✓ “Pull Requests \| 3.91 \| 22.19 \| 9.41 \| 18.65 \| 4.66 \| 20.16” |  |

*Why est_e55_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e56 — In Pooled, Treatment vs Control on Pull Requests at Initial phase

*No estimate mapped.*

### e57 — In Pooled, Treatment vs Control on Commits at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e57_main | main | Table 5, col Pooled IV, row Commits | IV |  |  |  |  |  |  |  | 11.93 | 11.93 | percent_change | percent | 14.81 |  |  |  |  |  | p. 25 ✓ “Commits \| 3.20 \| 18.19 \| 1.65 \| 3.28 \| 3.08 \| 11.93” |  |

*Why est_e57_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e58 — In Pooled, Treatment vs Control on Commits at Initial phase

*No estimate mapped.*

### e59 — In Pooled, Treatment vs Control on Builds at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e59_main | main | Table 5, col Pooled IV, row Builds | IV |  |  |  |  |  |  |  | 64.84*** | 64.84 | percent_change | percent | 18.27 |  |  | *** |  |  | p. 25 ✓ “Builds \| 5.09 \| 28.89 \| 56.45*** \| 111.90*** \| 9.49** \| 64.84***” |  |

*Why est_e59_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e60 — In Pooled, Treatment vs Control on Builds at Initial phase

*No estimate mapped.*

### e61 — In Pooled, Treatment vs Control on Build Success Rate at Initial phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e61_main | main | Table 5, col Pooled IV, row Build Success Rate | IV |  |  |  |  |  |  |  | -5.14 | -5.14 | percent_change | percent | 6.1 |  |  |  |  |  | p. 25 ✓ “Build Success Rate \| 0.33 \| 1.81 \| -9.73* \| -17.24* \| -0.22 \| -5.14” |  |

*Why est_e61_main is the main estimate:* Authors present IV to account for non-compliance in the initial phase

### e62 — In Pooled, Treatment vs Control on Build Success Rate at Initial phase

*No estimate mapped.*

### e63 — In Pooled, Treatment vs Control on Pull Requests at Short Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e63_main | main | Table 6, col WIV Short Term, row Pull Requests | Weighted IV, Short Term |  |  |  |  |  |  |  | 32.39* | 32.39 | percent_change | percent | 18.39 |  |  | * |  |  | p. 27 ✓ “Pull Requests \| 2.16 \| 10.55*** \| 32.39* \| 31.51” |  |

*Why est_e63_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e64 — In Pooled, Treatment vs Control on Pull Requests at Short Term

*No estimate mapped.*

### e65 — In Pooled, Treatment vs Control on Pull Requests at Long Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e65_main | main | Table 6, col WIV Long Term, row Pull Requests | Weighted IV, Long Term |  |  |  |  |  |  |  | 31.51 | 31.51 | percent_change | percent | 22.17 |  |  |  |  |  | p. 27 ✓ “Pull Requests \| 2.16 \| 10.55*** \| 32.39* \| 31.51” |  |

*Why est_e65_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e66 — In Pooled, Treatment vs Control on Pull Requests at Long Term

*No estimate mapped.*

### e67 — In Pooled, Treatment vs Control on Commits at Short Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e67_main | main | Table 6, col WIV Short Term, row Commits | Weighted IV, Short Term |  |  |  |  |  |  |  | 29.33 | 29.33 | percent_change | percent | 18.41 |  |  |  |  |  | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |

*Why est_e67_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e68 — In Pooled, Treatment vs Control on Commits at Short Term

*No estimate mapped.*

### e69 — In Pooled, Treatment vs Control on Commits at Long Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e69_main | main | Table 6, col WIV Long Term, row Commits | Weighted IV, Long Term |  |  |  |  |  |  |  | 14.83 | 14.83 | percent_change | percent | 19.41 |  |  |  |  |  | p. 27 ✓ “Commits \| 4.24* \| 7.13** \| 29.33 \| 14.83” |  |

*Why est_e69_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e70 — In Pooled, Treatment vs Control on Commits at Long Term

*No estimate mapped.*

### e71 — In Pooled, Treatment vs Control on Builds at Short Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e71_main | main | Table 6, col WIV Short Term, row Builds | Weighted IV, Short Term |  |  |  |  |  |  |  | 36.21 | 36.21 | percent_change | percent | 22.21 |  |  |  |  |  | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |

*Why est_e71_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e72 — In Pooled, Treatment vs Control on Builds at Short Term

*No estimate mapped.*

### e73 — In Pooled, Treatment vs Control on Builds at Long Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e73_main | main | Table 6, col WIV Long Term, row Builds | Weighted IV, Long Term |  |  |  |  |  |  |  | 19.55 | 19.55 | percent_change | percent | 23.58 |  |  |  |  |  | p. 27 ✓ “Builds \| 4.43* \| 7.46** \| 36.21 \| 19.55” |  |

*Why est_e73_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e74 — In Pooled, Treatment vs Control on Builds at Long Term

*No estimate mapped.*

### e75 — In Pooled, Treatment vs Control on Build Success Rate at Short Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e75_main | main | Table 6, col WIV Short Term, row Build Success Rate | Weighted IV, Short Term |  |  |  |  |  |  |  | -5.47 | -5.47 | percent_change | percent | 7.73 |  |  |  |  |  | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |

*Why est_e75_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e76 — In Pooled, Treatment vs Control on Build Success Rate at Short Term

*No estimate mapped.*

### e77 — In Pooled, Treatment vs Control on Build Success Rate at Long Term

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e77_main | main | Table 6, col WIV Long Term, row Build Success Rate | Weighted IV, Long Term |  |  |  |  |  |  |  | 1.39 | 1.39 | percent_change | percent | 6.57 |  |  |  |  |  | p. 27 ✓ “Build Success Rate \| -1.17 \| -1.52 \| -5.47 \| 1.39” |  |

*Why est_e77_main is the main estimate:* Preferred Weighted IV specification applied dynamically

### e78 — In Pooled, Treatment vs Control on Build Success Rate at Long Term

*No estimate mapped.*

### e79 — In First Accenture, Treatment vs Control on Pull Requests

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e79_main | main | Table 8, col Accenture #1, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | -39.18 | -39.18 | percent_change | percent | 36.78 |  |  |  |  | developer | p. 33 ✓ “Pull Requests \| -39.18” | p. 13 ✓ “negative and statistically insignificant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” |

*Why est_e79_main is the main estimate:* Only experimental specification available for this abandoned experiment

### e80 — In First Accenture, Treatment vs Control on Commits

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e80_main | main | Table 8, col Accenture #1, row Commits | Weighted IV |  |  |  |  |  |  |  | 43.04 | 43.04 | percent_change | percent | 38.8 |  |  |  |  | developer | p. 33 ✓ “Commits \| 43.04” | p. 13 ✓ “estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive” |

*Why est_e80_main is the main estimate:* Only experimental specification available for this abandoned experiment

### e81 — In First Accenture, Treatment vs Control on Builds

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e81_main | main | Table 8, col Accenture #1, row Builds | Weighted IV |  |  |  |  |  |  |  | 12.33 | 12.33 | percent_change | percent | 53.6 |  |  |  |  | developer | p. 33 ✓ “Builds \| 12.33” | p. 13 ✓ “estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive” |

*Why est_e81_main is the main estimate:* Only experimental specification available for this abandoned experiment

### e82 — In First Accenture, Treatment vs Control on Build Success Rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e82_main | main | Table 8, col Accenture #1, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -0.99 | -0.99 | percent_change | percent | 16.51 |  |  |  |  | developer | p. 33 ✓ “Build Success Rate \| -0.99” |  |

*Why est_e82_main is the main estimate:* Only experimental specification available for this abandoned experiment

### e83 — In Microsoft, Treatment vs Control on Pull Requests, for Short Tenure

*No estimate mapped.*

### e84 — In Microsoft, Treatment vs Control on Pull Requests, for Long Tenure

*No estimate mapped.*

### e85 — In Microsoft, Treatment vs Control on Pull Requests, for Junior Level

*No estimate mapped.*

### e86 — In Microsoft, Treatment vs Control on Pull Requests, for Senior Level

*No estimate mapped.*

### e87 — In Microsoft, Treatment vs Control on Pull Requests, for Low Pre-Productivity

*No estimate mapped.*

### e88 — In Microsoft, Treatment vs Control on Pull Requests, for High Pre-Productivity

*No estimate mapped.*

### e89 — In Microsoft, Treatment vs Control on Commits, for Short Tenure

*No estimate mapped.*

### e90 — In Microsoft, Treatment vs Control on Commits, for Long Tenure

*No estimate mapped.*

### e91 — In Microsoft, Treatment vs Control on Commits, for Junior Level

*No estimate mapped.*

### e92 — In Microsoft, Treatment vs Control on Commits, for Senior Level

*No estimate mapped.*

### e93 — In Microsoft, Treatment vs Control on Commits, for Low Pre-Productivity

*No estimate mapped.*

### e94 — In Microsoft, Treatment vs Control on Commits, for High Pre-Productivity

*No estimate mapped.*

### e95 — In Microsoft, Treatment vs Control on Builds, for Short Tenure

*No estimate mapped.*

### e96 — In Microsoft, Treatment vs Control on Builds, for Long Tenure

*No estimate mapped.*

### e97 — In Microsoft, Treatment vs Control on Builds, for Junior Level

*No estimate mapped.*

### e98 — In Microsoft, Treatment vs Control on Builds, for Senior Level

*No estimate mapped.*

### e99 — In Microsoft, Treatment vs Control on Builds, for Low Pre-Productivity

*No estimate mapped.*

### e100 — In Microsoft, Treatment vs Control on Builds, for High Pre-Productivity

*No estimate mapped.*

### e101 — In Microsoft, Treatment vs Control on Build Success Rate, for Short Tenure

*No estimate mapped.*

### e102 — In Microsoft, Treatment vs Control on Build Success Rate, for Long Tenure

*No estimate mapped.*

### e103 — In Microsoft, Treatment vs Control on Build Success Rate, for Junior Level

*No estimate mapped.*

### e104 — In Microsoft, Treatment vs Control on Build Success Rate, for Senior Level

*No estimate mapped.*

### e105 — In Microsoft, Treatment vs Control on Build Success Rate, for Low Pre-Productivity

*No estimate mapped.*

### e106 — In Microsoft, Treatment vs Control on Build Success Rate, for High Pre-Productivity

*No estimate mapped.*

### e107 — In Microsoft, Treatment vs Control on Pull Requests, for Short Tenure

*No estimate mapped.*

### e108 — In Microsoft, Treatment vs Control on Pull Requests, for Long Tenure

*No estimate mapped.*

### e109 — In Microsoft, Treatment vs Control on Pull Requests, for Junior Level

*No estimate mapped.*

### e110 — In Microsoft, Treatment vs Control on Pull Requests, for Senior Level

*No estimate mapped.*

### e111 — In Microsoft, Treatment vs Control on Pull Requests, for Low Pre-Productivity

*No estimate mapped.*

### e112 — In Microsoft, Treatment vs Control on Pull Requests, for High Pre-Productivity

*No estimate mapped.*

### e113 — In Microsoft, Treatment vs Control on Commits, for Short Tenure

*No estimate mapped.*

### e114 — In Microsoft, Treatment vs Control on Commits, for Long Tenure

*No estimate mapped.*

### e115 — In Microsoft, Treatment vs Control on Commits, for Junior Level

*No estimate mapped.*

### e116 — In Microsoft, Treatment vs Control on Commits, for Senior Level

*No estimate mapped.*

### e117 — In Microsoft, Treatment vs Control on Commits, for Low Pre-Productivity

*No estimate mapped.*

### e118 — In Microsoft, Treatment vs Control on Commits, for High Pre-Productivity

*No estimate mapped.*

### e119 — In Microsoft, Treatment vs Control on Builds, for Short Tenure

*No estimate mapped.*

### e120 — In Microsoft, Treatment vs Control on Builds, for Long Tenure

*No estimate mapped.*

### e121 — In Microsoft, Treatment vs Control on Builds, for Junior Level

*No estimate mapped.*

### e122 — In Microsoft, Treatment vs Control on Builds, for Senior Level

*No estimate mapped.*

### e123 — In Microsoft, Treatment vs Control on Builds, for Low Pre-Productivity

*No estimate mapped.*

### e124 — In Microsoft, Treatment vs Control on Builds, for High Pre-Productivity

*No estimate mapped.*

### e125 — In Microsoft, Treatment vs Control on Build Success Rate, for Short Tenure

*No estimate mapped.*

### e126 — In Microsoft, Treatment vs Control on Build Success Rate, for Long Tenure

*No estimate mapped.*

### e127 — In Microsoft, Treatment vs Control on Build Success Rate, for Junior Level

*No estimate mapped.*

### e128 — In Microsoft, Treatment vs Control on Build Success Rate, for Senior Level

*No estimate mapped.*

### e129 — In Microsoft, Treatment vs Control on Build Success Rate, for Low Pre-Productivity

*No estimate mapped.*

### e130 — In Microsoft, Treatment vs Control on Build Success Rate, for High Pre-Productivity

*No estimate mapped.*

### e131 — In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q1

*No estimate mapped.*

### e132 — In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q2

*No estimate mapped.*

### e133 — In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q3

*No estimate mapped.*

### e134 — In Microsoft, Treatment vs Control on Pull Requests, for Tenure Q4

*No estimate mapped.*

### e135 — In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q1

*No estimate mapped.*

### e136 — In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q2

*No estimate mapped.*

### e137 — In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q3

*No estimate mapped.*

### e138 — In Microsoft, Treatment vs Control on Pull Requests, for Pre-Productivity Q4

*No estimate mapped.*

### e139 — In Microsoft, Treatment vs Control on Commits, for Tenure Q1

*No estimate mapped.*

### e140 — In Microsoft, Treatment vs Control on Commits, for Tenure Q2

*No estimate mapped.*

### e141 — In Microsoft, Treatment vs Control on Commits, for Tenure Q3

*No estimate mapped.*

### e142 — In Microsoft, Treatment vs Control on Commits, for Tenure Q4

*No estimate mapped.*

### e143 — In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q1

*No estimate mapped.*

### e144 — In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q2

*No estimate mapped.*

### e145 — In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q3

*No estimate mapped.*

### e146 — In Microsoft, Treatment vs Control on Commits, for Pre-Productivity Q4

*No estimate mapped.*

### e147 — In Microsoft, Treatment vs Control on Builds, for Tenure Q1

*No estimate mapped.*

### e148 — In Microsoft, Treatment vs Control on Builds, for Tenure Q2

*No estimate mapped.*

### e149 — In Microsoft, Treatment vs Control on Builds, for Tenure Q3

*No estimate mapped.*

### e150 — In Microsoft, Treatment vs Control on Builds, for Tenure Q4

*No estimate mapped.*

### e151 — In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q1

*No estimate mapped.*

### e152 — In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q2

*No estimate mapped.*

### e153 — In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q3

*No estimate mapped.*

### e154 — In Microsoft, Treatment vs Control on Builds, for Pre-Productivity Q4

*No estimate mapped.*

### e155 — In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q1

*No estimate mapped.*

### e156 — In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q2

*No estimate mapped.*

### e157 — In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q3

*No estimate mapped.*

### e158 — In Microsoft, Treatment vs Control on Build Success Rate, for Tenure Q4

*No estimate mapped.*

### e159 — In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q1

*No estimate mapped.*

### e160 — In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q2

*No estimate mapped.*

### e161 — In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q3

*No estimate mapped.*

### e162 — In Microsoft, Treatment vs Control on Build Success Rate, for Pre-Productivity Q4

*No estimate mapped.*

### Estimands without a number

- e2: Duplicate of e1; restricted to one main estimate per estimand.
- e4: Duplicate of e3; restricted to one main estimate per estimand.
- e6: Duplicate of e5; restricted to one main estimate per estimand.
- e8: Duplicate of e7; restricted to one main estimate per estimand.
- e10: Duplicate of e9; restricted to one main estimate per estimand.
- e12: Duplicate of e11; restricted to one main estimate per estimand.
- e14: Duplicate of e13; restricted to one main estimate per estimand.
- e16: Duplicate of e15; restricted to one main estimate per estimand.
- e18: Duplicate of e17; restricted to one main estimate per estimand.
- e20: Duplicate of e19; restricted to one main estimate per estimand.
- e22: Duplicate of e21; restricted to one main estimate per estimand.
- e24: Duplicate of e23; restricted to one main estimate per estimand.
- e26: Duplicate of e25; restricted to one main estimate per estimand.
- e28: Duplicate of e27; restricted to one main estimate per estimand.
- e30: Duplicate of e29; restricted to one main estimate per estimand.
- e32: Duplicate of e31; restricted to one main estimate per estimand.
- e34: Duplicate of e33; restricted to one main estimate per estimand.
- e36: Duplicate of e35; restricted to one main estimate per estimand.
- e38: Duplicate of e37; restricted to one main estimate per estimand.
- e40: Duplicate of e39; restricted to one main estimate per estimand.
- e42: Duplicate of e41; restricted to one main estimate per estimand.
- e44: Duplicate of e43; restricted to one main estimate per estimand.
- e46: Duplicate of e45; restricted to one main estimate per estimand.
- e48: Duplicate of e47; restricted to one main estimate per estimand.
- e50: Duplicate of e49; restricted to one main estimate per estimand.
- e52: Duplicate of e51; restricted to one main estimate per estimand.
- e54: Duplicate of e53; restricted to one main estimate per estimand.
- e56: Duplicate of e55; restricted to one main estimate per estimand.
- e58: Duplicate of e57; restricted to one main estimate per estimand.
- e60: Duplicate of e59; restricted to one main estimate per estimand.
- e62: Duplicate of e61; restricted to one main estimate per estimand.
- e64: Duplicate of e63; restricted to one main estimate per estimand.
- e66: Duplicate of e65; restricted to one main estimate per estimand.
- e68: Duplicate of e67; restricted to one main estimate per estimand.
- e70: Duplicate of e69; restricted to one main estimate per estimand.
- e72: Duplicate of e71; restricted to one main estimate per estimand.
- e74: Duplicate of e73; restricted to one main estimate per estimand.
- e76: Duplicate of e75; restricted to one main estimate per estimand.
- e78: Duplicate of e77; restricted to one main estimate per estimand.
- e83: No exact numerical values are printed in the exhibits for this subgroup.
- e84: No exact numerical values are printed in the exhibits for this subgroup.
- e85: No exact numerical values are printed in the exhibits for this subgroup.
- e86: No exact numerical values are printed in the exhibits for this subgroup.
- e87: No exact numerical values are printed in the exhibits for this subgroup.
- e88: No exact numerical values are printed in the exhibits for this subgroup.
- e89: No exact numerical values are printed in the exhibits for this subgroup.
- e90: No exact numerical values are printed in the exhibits for this subgroup.
- e91: No exact numerical values are printed in the exhibits for this subgroup.
- e92: No exact numerical values are printed in the exhibits for this subgroup.
- e93: No exact numerical values are printed in the exhibits for this subgroup.
- e94: No exact numerical values are printed in the exhibits for this subgroup.
- e95: No exact numerical values are printed in the exhibits for this subgroup.
- e96: No exact numerical values are printed in the exhibits for this subgroup.
- e97: No exact numerical values are printed in the exhibits for this subgroup.
- e98: No exact numerical values are printed in the exhibits for this subgroup.
- e99: No exact numerical values are printed in the exhibits for this subgroup.
- e100: No exact numerical values are printed in the exhibits for this subgroup.
- e101: No exact numerical values are printed in the exhibits for this subgroup.
- e102: No exact numerical values are printed in the exhibits for this subgroup.
- e103: No exact numerical values are printed in the exhibits for this subgroup.
- e104: No exact numerical values are printed in the exhibits for this subgroup.
- e105: No exact numerical values are printed in the exhibits for this subgroup.
- e106: No exact numerical values are printed in the exhibits for this subgroup.
- e107: No exact numerical values are printed in the exhibits for this subgroup.
- e108: No exact numerical values are printed in the exhibits for this subgroup.
- e109: No exact numerical values are printed in the exhibits for this subgroup.
- e110: No exact numerical values are printed in the exhibits for this subgroup.
- e111: No exact numerical values are printed in the exhibits for this subgroup.
- e112: No exact numerical values are printed in the exhibits for this subgroup.
- e113: No exact numerical values are printed in the exhibits for this subgroup.
- e114: No exact numerical values are printed in the exhibits for this subgroup.
- e115: No exact numerical values are printed in the exhibits for this subgroup.
- e116: No exact numerical values are printed in the exhibits for this subgroup.
- e117: No exact numerical values are printed in the exhibits for this subgroup.
- e118: No exact numerical values are printed in the exhibits for this subgroup.
- e119: No exact numerical values are printed in the exhibits for this subgroup.
- e120: No exact numerical values are printed in the exhibits for this subgroup.
- e121: No exact numerical values are printed in the exhibits for this subgroup.
- e122: No exact numerical values are printed in the exhibits for this subgroup.
- e123: No exact numerical values are printed in the exhibits for this subgroup.
- e124: No exact numerical values are printed in the exhibits for this subgroup.
- e125: No exact numerical values are printed in the exhibits for this subgroup.
- e126: No exact numerical values are printed in the exhibits for this subgroup.
- e127: No exact numerical values are printed in the exhibits for this subgroup.
- e128: No exact numerical values are printed in the exhibits for this subgroup.
- e129: No exact numerical values are printed in the exhibits for this subgroup.
- e130: No exact numerical values are printed in the exhibits for this subgroup.
- e131: No exact numerical values are printed in the exhibits for this subgroup.
- e132: No exact numerical values are printed in the exhibits for this subgroup.
- e133: No exact numerical values are printed in the exhibits for this subgroup.
- e134: No exact numerical values are printed in the exhibits for this subgroup.
- e135: No exact numerical values are printed in the exhibits for this subgroup.
- e136: No exact numerical values are printed in the exhibits for this subgroup.
- e137: No exact numerical values are printed in the exhibits for this subgroup.
- e138: No exact numerical values are printed in the exhibits for this subgroup.
- e139: No exact numerical values are printed in the exhibits for this subgroup.
- e140: No exact numerical values are printed in the exhibits for this subgroup.
- e141: No exact numerical values are printed in the exhibits for this subgroup.
- e142: No exact numerical values are printed in the exhibits for this subgroup.
- e143: No exact numerical values are printed in the exhibits for this subgroup.
- e144: No exact numerical values are printed in the exhibits for this subgroup.
- e145: No exact numerical values are printed in the exhibits for this subgroup.
- e146: No exact numerical values are printed in the exhibits for this subgroup.
- e147: No exact numerical values are printed in the exhibits for this subgroup.
- e148: No exact numerical values are printed in the exhibits for this subgroup.
- e149: No exact numerical values are printed in the exhibits for this subgroup.
- e150: No exact numerical values are printed in the exhibits for this subgroup.
- e151: No exact numerical values are printed in the exhibits for this subgroup.
- e152: No exact numerical values are printed in the exhibits for this subgroup.
- e153: No exact numerical values are printed in the exhibits for this subgroup.
- e154: No exact numerical values are printed in the exhibits for this subgroup.
- e155: No exact numerical values are printed in the exhibits for this subgroup.
- e156: No exact numerical values are printed in the exhibits for this subgroup.
- e157: No exact numerical values are printed in the exhibits for this subgroup.
- e158: No exact numerical values are printed in the exhibits for this subgroup.
- e159: No exact numerical values are printed in the exhibits for this subgroup.
- e160: No exact numerical values are printed in the exhibits for this subgroup.
- e161: No exact numerical values are printed in the exhibits for this subgroup.
- e162: No exact numerical values are printed in the exhibits for this subgroup.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, All columns: Baseline differences across treatment and control groups
- Table 3, DiD columns: Alternative Difference-in-Differences models
- Table 4, ITT and IV columns: Alternative specifications for quality outcomes
- Table 5, ITT columns: Intention-to-treat effects for the initial phase
- Table 6, DiD Short Term and Long Term columns: Alternative dynamic effects using DiD specifications
- Table 7, All columns: Balance for the first Accenture experiment
- Table 9, All columns: Alternative specifications (DiD, DiD-P, IV) for main results

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 20 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["private_admin_data", "experimental_data"] (p. 6 ✓) |
| period_start_year | 2022 (p. 5 ✓) |
| period_start_month | 1 |
| period_end_year | 2024 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 5120 (p. 5 ✓) |
| preregistered | "no" (p. 28 ✓) |
| incentivized | "no" (p. 2 ✓) |
| focus_topic | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper pools 3 experiments and 1 abandoned experiment." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development at Microsoft" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "RCT at Microsoft" |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Microsoft Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "email encouragement and access to GitHub Copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Microsoft Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "no access to Copilot initially" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Software development at Accenture" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "developers... located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "email encouragement, access to Copilot, and training" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers... located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "no access to Copilot initially" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Software development at Anonymous Company" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Staggered rollout RCT" |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Anonymous Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "access to Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Anonymous Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "later staggered access to Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Software development at Accenture (Abandoned)" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Abandoned RCT at Accenture" |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "First Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "developers who were not let go" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["online, unspecified"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "access to Copilot" (p. 32 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 32 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "First Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 32 ✓) |
| sample_population | "developers who were not let go" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["online, unspecified"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "no access to Copilot initially" (p. 32 ✓) |
| arm_notes | null |
| ai_model | null (p. 32 ✓) |
| ai_role | "none" (p. 32 ✓) |
| is_agentic | null (p. 32 ✓) |
| ai_measure | null (p. 32 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Pooled Analysis" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Precision-weighted average across experiments" |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Microsoft Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "email encouragement and access to GitHub Copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Microsoft Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "no access to Copilot initially" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "developers... located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "email encouragement, access to Copilot, and training" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers... located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "no access to Copilot initially" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Anonymous Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "access to Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Anonymous Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers who were all eventually invited to use Copilot" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "later staggered access to Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Pooled Treatment" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "treated developers across experiments" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "online, unspecified"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "access to Copilot across all three experiments" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Pooled Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "control developers across experiments" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["United States", "online, unspecified"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "no access to Copilot initially across all three experiments" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

## The assembled record and its checks

5 task(s), 16 arm(s), 86 result row(s) (43 reference-arm rows, 86 marked main). Quotes found: 373/373.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | main | ✓ |  |  |  | 27.38** | 12.88 | ** | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | C |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | T1 | C | Commits | Full sample |  | main | ✓ |  |  |  | 18.32 | 11.25 |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | C |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | T1 | C | Builds | Full sample |  | main | ✓ |  |  |  | 23.19 | 14.2 |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | C |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -1.34 | 4.23 |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | C |  | Approval Rate | Full sample |  | reference | ✓ |  | 0.6 |  |  |  |  | Table 4, col Weighted IV, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  |  |  | 9.88*** | 3.28 | *** | Table 4, col Weighted IV, row Approval Rate |
| T1 | C |  | Any Approver? | Full sample |  | reference | ✓ |  | 0.37 |  |  |  |  | Table 4, col Weighted IV, row Any Approver? |
| T1 | T1 | C | Any Approver? | Full sample |  | main | ✓ |  |  |  | 6.87* | 4.08 | * | Table 4, col Weighted IV, row Any Approver? |
| T1 | C |  | # Comments Received | Full sample |  | reference | ✓ |  | 0.92 |  |  |  |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | T1 | C | # Comments Received | Full sample |  | main | ✓ |  |  |  | 22.65 | 28.07 |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | C |  | # Conflicts | Full sample |  | reference | ✓ |  | 0.02 |  |  |  |  | Table 4, col Weighted IV, row # Conflicts |
| T1 | T1 | C | # Conflicts | Full sample |  | main | ✓ |  |  |  | 7.52 | 50.16 |  | Table 4, col Weighted IV, row # Conflicts |
| T1 | C |  | # Conflicts Per File | Full sample |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 4, col Weighted IV, row # Conflicts Per File |
| T1 | T1 | C | # Conflicts Per File | Full sample |  | main | ✓ |  |  |  | -9.50 | 23.92 |  | Table 4, col Weighted IV, row # Conflicts Per File |
| T1 | C |  | Hours To PR Completion | Full sample |  | reference | ✓ |  | 21.84 |  |  |  |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | Full sample |  | main | ✓ |  |  |  | -7.02 | 25.27 |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | C |  | Pull Requests | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft IV, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 22.19 | 22.02 |  | Table 5, col Microsoft IV, row Pull Requests |
| T1 | C |  | Commits | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft IV, row Commits |
| T1 | T1 | C | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 18.19 | 19.45 |  | Table 5, col Microsoft IV, row Commits |
| T1 | C |  | Builds | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft IV, row Builds |
| T1 | T1 | C | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 28.89 | 24.27 |  | Table 5, col Microsoft IV, row Builds |
| T1 | C |  | Build Success Rate | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft IV, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | 1.81 | 7.65 |  | Table 5, col Microsoft IV, row Build Success Rate |
| T2 | T3 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T2 | T3 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 17.94 | 18.72 |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T3 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T2 | T3 | Commits | Full sample |  | main | ✓ |  |  |  | -4.48 | 21.88 |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T3 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Builds |
| T2 | T2 | T3 | Builds | Full sample |  | main | ✓ |  |  |  | 92.40*** | 26.78 | *** | Table 3, col Accenture W-IV, row Builds |
| T2 | T3 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T2 | T3 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -17.40** | 7.12 | ** | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T3 |  | Pull Requests | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture IV, row Pull Requests |
| T2 | T2 | T3 | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 18.65 | 18.96 |  | Table 5, col Accenture IV, row Pull Requests |
| T2 | T3 |  | Commits | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture IV, row Commits |
| T2 | T2 | T3 | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 3.28 | 22.86 |  | Table 5, col Accenture IV, row Commits |
| T2 | T3 |  | Builds | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture IV, row Builds |
| T2 | T2 | T3 | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 111.90*** | 27.77 | *** | Table 5, col Accenture IV, row Builds |
| T2 | T3 |  | Build Success Rate | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture IV, row Build Success Rate |
| T2 | T2 | T3 | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | -17.24* | 10.09 | * | Table 5, col Accenture IV, row Build Success Rate |
| T3 | T5 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T4 | T5 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 54.03 | 42.63 |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T4 | T7 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Pull Requests |
| T4 | T6 | T7 | Pull Requests | Full sample |  | main | ✓ |  |  |  | -39.18 | 36.78 |  | Table 8, col Accenture #1, row Pull Requests |
| T4 | T7 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Commits |
| T4 | T6 | T7 | Commits | Full sample |  | main | ✓ |  |  |  | 43.04 | 38.8 |  | Table 8, col Accenture #1, row Commits |
| T4 | T7 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Builds |
| T4 | T6 | T7 | Builds | Full sample |  | main | ✓ |  |  |  | 12.33 | 53.6 |  | Table 8, col Accenture #1, row Builds |
| T4 | T7 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Build Success Rate |
| T4 | T6 | T7 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -0.99 | 16.51 |  | Table 8, col Accenture #1, row Build Success Rate |
| T5 | T9 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Pull Requests |
| T5 | T8 | T9 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 26.08** | 10.3 | ** | Table 3, col Pooled W-IV, row Pull Requests |
| T5 | T9 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Commits |
| T5 | T8 | T9 | Commits | Full sample |  | main | ✓ |  |  |  | 13.55 | 10.0 |  | Table 3, col Pooled W-IV, row Commits |
| T5 | T9 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Builds |
| T5 | T8 | T9 | Builds | Full sample |  | main | ✓ |  |  |  | 38.38*** | 12.55 | *** | Table 3, col Pooled W-IV, row Builds |
| T5 | T9 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T5 | T8 | T9 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -5.53 | 3.64 |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T5 | T9 |  | Pull Requests | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Pull Requests |
| T5 | T8 | T9 | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 20.16 | 14.37 |  | Table 5, col Pooled IV, row Pull Requests |
| T5 | T9 |  | Commits | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Commits |
| T5 | T8 | T9 | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 11.93 | 14.81 |  | Table 5, col Pooled IV, row Commits |
| T5 | T9 |  | Builds | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Builds |
| T5 | T8 | T9 | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 64.84*** | 18.27 | *** | Table 5, col Pooled IV, row Builds |
| T5 | T9 |  | Build Success Rate | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled IV, row Build Success Rate |
| T5 | T8 | T9 | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | -5.14 | 6.1 |  | Table 5, col Pooled IV, row Build Success Rate |
| T5 | T9 |  | Pull Requests | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Pull Requests |
| T5 | T8 | T9 | Pull Requests | Full sample | Short Term | main | ✓ |  |  |  | 32.39* | 18.39 | * | Table 6, col WIV Short Term, row Pull Requests |
| T5 | T9 |  | Pull Requests | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Pull Requests |
| T5 | T8 | T9 | Pull Requests | Full sample | Long Term | main | ✓ |  |  |  | 31.51 | 22.17 |  | Table 6, col WIV Long Term, row Pull Requests |
| T5 | T9 |  | Commits | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Commits |
| T5 | T8 | T9 | Commits | Full sample | Short Term | main | ✓ |  |  |  | 29.33 | 18.41 |  | Table 6, col WIV Short Term, row Commits |
| T5 | T9 |  | Commits | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Commits |
| T5 | T8 | T9 | Commits | Full sample | Long Term | main | ✓ |  |  |  | 14.83 | 19.41 |  | Table 6, col WIV Long Term, row Commits |
| T5 | T9 |  | Builds | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Builds |
| T5 | T8 | T9 | Builds | Full sample | Short Term | main | ✓ |  |  |  | 36.21 | 22.21 |  | Table 6, col WIV Short Term, row Builds |
| T5 | T9 |  | Builds | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Builds |
| T5 | T8 | T9 | Builds | Full sample | Long Term | main | ✓ |  |  |  | 19.55 | 23.58 |  | Table 6, col WIV Long Term, row Builds |
| T5 | T9 |  | Build Success Rate | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Short Term, row Build Success Rate |
| T5 | T8 | T9 | Build Success Rate | Full sample | Short Term | main | ✓ |  |  |  | -5.47 | 7.73 |  | Table 6, col WIV Short Term, row Build Success Rate |
| T5 | T9 |  | Build Success Rate | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col WIV Long Term, row Build Success Rate |
| T5 | T8 | T9 | Build Success Rate | Full sample | Long Term | main | ✓ |  |  |  | 1.39 | 6.57 |  | Table 6, col WIV Long Term, row Build Success Rate |

### Checks: 2 failing, 40 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 5120 does not appear in its quote
- **fail** `tasks[4].arms` several_baselines: more than one baseline arm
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
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 22.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 19.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 24.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 7.65 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 18.72 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 21.88 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 26.78 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 7.12 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 18.96 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 22.86 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 27.77 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 10.09 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 42.63 is on the cited page but not in the quote
- **warn** `tasks[3].results[7].effect:se` number_on_page_not_in_quote: se = 16.51 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].effect:se` number_on_page_not_in_quote: se = 10.3 is on the cited page but not in the quote
- **warn** `tasks[4].results[3].effect:se` number_on_page_not_in_quote: se = 10.0 is on the cited page but not in the quote
- **warn** `tasks[4].results[5].effect:se` number_on_page_not_in_quote: se = 12.55 is on the cited page but not in the quote
- **warn** `tasks[4].results[7].effect:se` number_on_page_not_in_quote: se = 3.64 is on the cited page but not in the quote
- **warn** `tasks[4].results[9].effect:se` number_on_page_not_in_quote: se = 14.37 is on the cited page but not in the quote
- **warn** `tasks[4].results[11].effect:se` number_on_page_not_in_quote: se = 14.81 is on the cited page but not in the quote
- **warn** `tasks[4].results[13].effect:se` number_on_page_not_in_quote: se = 18.27 is on the cited page but not in the quote
- **warn** `tasks[4].results[15].effect:se` number_on_page_not_in_quote: se = 6.1 is on the cited page but not in the quote
- **warn** `tasks[4].results[17].effect:se` number_on_page_not_in_quote: se = 18.39 is on the cited page but not in the quote
- **warn** `tasks[4].results[19].effect:se` number_on_page_not_in_quote: se = 22.17 is on the cited page but not in the quote
- **warn** `tasks[4].results[21].effect:se` number_on_page_not_in_quote: se = 18.41 is on the cited page but not in the quote
- **warn** `tasks[4].results[23].effect:se` number_on_page_not_in_quote: se = 19.41 is on the cited page but not in the quote
- **warn** `tasks[4].results[25].effect:se` number_on_page_not_in_quote: se = 22.21 is on the cited page but not in the quote
- **warn** `tasks[4].results[27].effect:se` number_on_page_not_in_quote: se = 23.58 is on the cited page but not in the quote
- **warn** `tasks[4].results[29].effect:se` number_on_page_not_in_quote: se = 7.73 is on the cited page but not in the quote
- **warn** `tasks[4].results[31].effect:se` number_on_page_not_in_quote: se = 6.57 is on the cited page but not in the quote
