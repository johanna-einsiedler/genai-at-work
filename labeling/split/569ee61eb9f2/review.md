# Split extraction, a trial — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Four passes run 2026-11-02 07:01 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 148,053 input and 142,737 output tokens, about $2.01. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft | Software development experiment at Microsoft | 1746 developers | p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” |
| T2 | Accenture | Software development experiment at Accenture | 320 developers | p. 6 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” |
| T3 | Anonymous | Staggered rollout experiment at Anonymous Company | 3054 developers | p. 6 ✓ “The Anonymous Company experiment started in October 2023. It involved 3,054 developers who were all eventually invited to use Copilot.” |
| T4 | Pooled | Combined sample across the three field experiments | Combined developers | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T5 | Accenture 1 | First abandoned experiment at Accenture | 204 developers | p. 32 ✓ “We do not discuss in detail in the main text another experiment conducted by Accenture in April 2023, which included a number of Accenture offices located in Southeast Asia.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Microsoft Control | No initial access to Copilot | Control group developers |  |  | p. 5 ✓ “Control group participants did not receive any communication as part of the study, even when they were eventually allowed access.” |
| T1 | T1 |  |  | Microsoft Treatment | Access to GitHub Copilot | Treatment group developers |  |  | p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” |
| T2 | T2 | yes | no_ai_concurrent | Accenture Control | No initial access to Copilot | Control group developers |  |  | p. 6 ✓ “The experiment ended in December 2023 when the control group was granted access to Copilot.” |
| T3 | T2 |  |  | Accenture Treatment | Access to Copilot with training | Treatment group developers |  |  | p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” |
| T4 | T3 | yes | no_ai_concurrent | Anonymous Control | Later access to Copilot | Later access cohorts |  |  | p. 6 ✓ “The invitation dates were randomized, with new invites being sent out weekly between September 2023 and October 2023.” |
| T5 | T3 |  |  | Anonymous Treatment | Earlier access to Copilot | Earlier access cohorts |  |  | p. 5 ✓ “all users gained access to the tool over two months, but access dates were randomized, with some teams gaining access six weeks before others.” |
| T6 | T4 | yes | no_ai_concurrent | Pooled Control | No initial access to Copilot combined | Combined control groups |  |  | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T7 | T4 |  |  | Pooled Treatment | Access to Copilot combined | Combined treatment groups |  |  | p. 12 ✓ “To obtain a more precise estimate, we combine estimates across experiments in the final column, taking the precision-weighted average across the three separate estimates.” |
| T8 | T5 | yes | no_ai_concurrent | Accenture 1 Control | No initial access to Copilot | Control group developers |  |  | p. 32 ✓ “we lack adoption data for the control group until October ’23. Without this adoption data, any analysis is potentially biased.” |
| T9 | T5 |  |  | Accenture 1 Treatment | Access to Copilot | Treatment group developers |  |  | p. 32 ✓ “This experiment was abandoned by the company after Accenture laid off 19,000 employees that same month” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Pull Requests | count per week | up | performance | output_count | productivity_time | worker | GitHub activity logs | p. 6 ✓ “A main outcome of interest is the number of “pull requests”. A pull request can be thought of as a unit of work for software developers.” |
| o2 | Commits | count per week | up | performance | output_count | productivity_time | worker | GitHub activity logs | p. 6 ✓ “Before submitting a pull request, a developer will work separately on her code, tracking smaller changes through “commits.”” |
| o3 | Builds | count per week | up | performance | output_count | productivity_time | worker | GitHub activity logs | p. 6 ✓ “Periodically, the developer will “build” the code they are working on, and we can observe whether it compiled successfully.” |
| o4 | Build Success Rate | share | up | performance | pass_rate | productivity_quality | worker | GitHub activity logs | p. 13 ✓ “which would decline if Copilot produced uncompilable code and developers failed to catch these errors.” |
| o5 | Approval Rate | share | up | performance | pass_rate | productivity_quality | output | GitHub activity logs | p. 13 ✓ “From this, we construct an approval rate—the fraction of reviewers who approved a given PR” |
| o6 | Any Approver? | dummy | up | performance | pass_rate | productivity_quality | output | GitHub activity logs | p. 13 ✓ “as well as a binary indicator of whether the PR received at least one approval.” |
| o7 | # Comments Received | count | down | performance | error_count | productivity_quality | output | GitHub activity logs | p. 13 ✓ “We also observe the total number of comments a PR receives, which may reflect the level of controversy or the extent of revisions needed” |
| o8 | # Conflicts | count | down | performance | error_count | productivity_quality | output | GitHub activity logs | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file, as a proxy for code modularity.” |
| o9 | # Conflicts Per File | count | down | performance | error_count | productivity_quality | output | GitHub activity logs | p. 13 ✓ “In addition, we track the number of merge conflicts, either per PR or per file, as a proxy for code modularity.” |
| o10 | Hours To PR Completion | hours | down | performance | duration | productivity_time | output | GitHub activity logs | p. 13 ✓ “Finally, we measure the time elapsed between a PR’s initial submission and its eventual incorporation into the codebase.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_did_o1 | T1 | T1 vs C | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_wiv_o1 | T1 | T1 vs C | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_didp_o1 | T1 | T1 vs C | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Microsoft, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_iv_o1 | T1 | T1 vs C | o1 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Microsoft, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_did_o2 | T1 | T1 vs C | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Commits. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_wiv_o2 | T1 | T1 vs C | o2 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Commits. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_didp_o2 | T1 | T1 vs C | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Microsoft, Treatment vs Control on Commits. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_iv_o2 | T1 | T1 vs C | o2 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Microsoft, Treatment vs Control on Commits. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_did_o3 | T1 | T1 vs C | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Builds. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_wiv_o3 | T1 | T1 vs C | o3 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Builds. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_didp_o3 | T1 | T1 vs C | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Microsoft, Treatment vs Control on Builds. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_iv_o3 | T1 | T1 vs C | o3 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Microsoft, Treatment vs Control on Builds. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_did_o4 | T1 | T1 vs C | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Microsoft, Treatment vs Control on Build Success Rate. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_wiv_o4 | T1 | T1 vs C | o4 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Microsoft, Treatment vs Control on Build Success Rate. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t1_didp_o4 | T1 | T1 vs C | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Microsoft, Treatment vs Control on Build Success Rate. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_iv_o4 | T1 | T1 vs C | o4 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Microsoft, Treatment vs Control on Build Success Rate. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_did_o1 | T2 | T3 vs T2 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_wiv_o1 | T2 | T3 vs T2 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_didp_o1 | T2 | T3 vs T2 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Accenture, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_iv_o1 | T2 | T3 vs T2 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Accenture, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_did_o2 | T2 | T3 vs T2 | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Commits. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_wiv_o2 | T2 | T3 vs T2 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Commits. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_didp_o2 | T2 | T3 vs T2 | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Accenture, Treatment vs Control on Commits. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_iv_o2 | T2 | T3 vs T2 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Accenture, Treatment vs Control on Commits. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_did_o3 | T2 | T3 vs T2 | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Builds. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_wiv_o3 | T2 | T3 vs T2 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Builds. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_didp_o3 | T2 | T3 vs T2 | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Accenture, Treatment vs Control on Builds. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_iv_o3 | T2 | T3 vs T2 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Accenture, Treatment vs Control on Builds. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_did_o4 | T2 | T3 vs T2 | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Accenture, Treatment vs Control on Build Success Rate. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_wiv_o4 | T2 | T3 vs T2 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Accenture, Treatment vs Control on Build Success Rate. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t2_didp_o4 | T2 | T3 vs T2 | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Accenture, Treatment vs Control on Build Success Rate. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t2_iv_o4 | T2 | T3 vs T2 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Accenture, Treatment vs Control on Build Success Rate. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t3_did_o1 | T3 | T5 vs T4 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Anonymous, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t3_wiv_o1 | T3 | T5 vs T4 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Anonymous, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t3_didp_o1 | T3 | T5 vs T4 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Anonymous, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t3_iv_o1 | T3 | T5 vs T4 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Anonymous, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_did_o1 | T4 | T7 vs T6 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_wiv_o1 | T4 | T7 vs T6 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Pull Requests. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_didp_o1 | T4 | T7 vs T6 | o1 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Pooled, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_iv_o1 | T4 | T7 vs T6 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Pooled, Treatment vs Control on Pull Requests. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_did_o2 | T4 | T7 vs T6 | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Commits. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_wiv_o2 | T4 | T7 vs T6 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Commits. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_didp_o2 | T4 | T7 vs T6 | o2 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Pooled, Treatment vs Control on Commits. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_iv_o2 | T4 | T7 vs T6 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Pooled, Treatment vs Control on Commits. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_did_o3 | T4 | T7 vs T6 | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Builds. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_wiv_o3 | T4 | T7 vs T6 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Builds. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_didp_o3 | T4 | T7 vs T6 | o3 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Pooled, Treatment vs Control on Builds. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_iv_o3 | T4 | T7 vs T6 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Pooled, Treatment vs Control on Builds. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_did_o4 | T4 | T7 vs T6 | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 3, Table 9 | In Pooled, Treatment vs Control on Build Success Rate. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_wiv_o4 | T4 | T7 vs T6 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 3, Table 9 | In Pooled, Treatment vs Control on Build Success Rate. | p. 11 ✓ “We present our results in Table 3, split by experiment. ... we present both difference-in-differences (DiD) estimates that do not exclusively exploit experimental variation and our main weighted IV results (W-IV)” |
| e_t4_didp_o4 | T4 | T7 vs T6 | o4 | Full sample |  | ai_vs_no_ai | per_protocol | Table 9 | In Pooled, Treatment vs Control on Build Success Rate. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t4_iv_o4 | T4 | T7 vs T6 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 9 | In Pooled, Treatment vs Control on Build Success Rate. | p. 35 ✓ “This table builds on Table 3 by reporting the results of additional specifications.” |
| e_t1_itt_o5 | T1 | T1 vs C | o5 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on Approval Rate. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_iv_o5 | T1 | T1 vs C | o5 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Approval Rate. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_wiv_o5 | T1 | T1 vs C | o5 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Approval Rate. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_itt_o6 | T1 | T1 vs C | o6 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on Any Approver?. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_iv_o6 | T1 | T1 vs C | o6 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Any Approver?. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_wiv_o6 | T1 | T1 vs C | o6 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Any Approver?. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_itt_o7 | T1 | T1 vs C | o7 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on # Comments Received. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_iv_o7 | T1 | T1 vs C | o7 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Comments Received. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_wiv_o7 | T1 | T1 vs C | o7 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Comments Received. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_itt_o8 | T1 | T1 vs C | o8 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on # Conflicts. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_iv_o8 | T1 | T1 vs C | o8 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Conflicts. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_wiv_o8 | T1 | T1 vs C | o8 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Conflicts. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_itt_o9 | T1 | T1 vs C | o9 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on # Conflicts Per File. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_iv_o9 | T1 | T1 vs C | o9 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Conflicts Per File. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_wiv_o9 | T1 | T1 vs C | o9 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on # Conflicts Per File. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_itt_o10 | T1 | T1 vs C | o10 | Full sample |  | ai_vs_no_ai | itt | Table 4 | In Microsoft, Treatment vs Control on Hours To PR Completion. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_iv_o10 | T1 | T1 vs C | o10 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Hours To PR Completion. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_wiv_o10 | T1 | T1 vs C | o10 | Full sample |  | ai_vs_no_ai | tot | Table 4 | In Microsoft, Treatment vs Control on Hours To PR Completion. | p. 13 ✓ “We present our results in Table 4. We find that the approval rate of pull requests goes up by about 10%” |
| e_t1_itt5_o1 | T1 | T1 vs C | o1 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Pull Requests at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t1_iv5_o1 | T1 | T1 vs C | o1 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Pull Requests at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t1_itt5_o2 | T1 | T1 vs C | o2 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Commits at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t1_iv5_o2 | T1 | T1 vs C | o2 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Commits at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t1_itt5_o3 | T1 | T1 vs C | o3 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Builds at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t1_iv5_o3 | T1 | T1 vs C | o3 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Builds at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t1_itt5_o4 | T1 | T1 vs C | o4 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Microsoft, Treatment vs Control on Build Success Rate at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t1_iv5_o4 | T1 | T1 vs C | o4 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Microsoft, Treatment vs Control on Build Success Rate at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_itt5_o1 | T2 | T3 vs T2 | o1 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Pull Requests at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_iv5_o1 | T2 | T3 vs T2 | o1 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Pull Requests at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_itt5_o2 | T2 | T3 vs T2 | o2 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Commits at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_iv5_o2 | T2 | T3 vs T2 | o2 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Commits at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_itt5_o3 | T2 | T3 vs T2 | o3 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Builds at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_iv5_o3 | T2 | T3 vs T2 | o3 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Builds at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_itt5_o4 | T2 | T3 vs T2 | o4 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Accenture, Treatment vs Control on Build Success Rate at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t2_iv5_o4 | T2 | T3 vs T2 | o4 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Accenture, Treatment vs Control on Build Success Rate at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_itt5_o1 | T4 | T7 vs T6 | o1 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Pull Requests at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_iv5_o1 | T4 | T7 vs T6 | o1 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Pull Requests at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_itt5_o2 | T4 | T7 vs T6 | o2 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Commits at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_iv5_o2 | T4 | T7 vs T6 | o2 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Commits at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_itt5_o3 | T4 | T7 vs T6 | o3 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Builds at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_iv5_o3 | T4 | T7 vs T6 | o3 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Builds at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_itt5_o4 | T4 | T7 vs T6 | o4 | Full sample | Initial phase | ai_vs_no_ai | itt | Table 5 | In Pooled, Treatment vs Control on Build Success Rate at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_iv5_o4 | T4 | T7 vs T6 | o4 | Full sample | Initial phase | ai_vs_no_ai | tot | Table 5 | In Pooled, Treatment vs Control on Build Success Rate at Initial phase. | p. 25 ✓ “We report the effects of simply being assigned to the treated group (without necessarily adopting Copilot) during those weeks in Table 5.” |
| e_t4_did_st_o1 | T4 | T7 vs T6 | o1 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_did_lt_o1 | T4 | T7 vs T6 | o1 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_st_o1 | T4 | T7 vs T6 | o1 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_lt_o1 | T4 | T7 vs T6 | o1 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Pull Requests at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_did_st_o2 | T4 | T7 vs T6 | o2 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Commits at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_did_lt_o2 | T4 | T7 vs T6 | o2 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Commits at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_st_o2 | T4 | T7 vs T6 | o2 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Commits at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_lt_o2 | T4 | T7 vs T6 | o2 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Commits at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_did_st_o3 | T4 | T7 vs T6 | o3 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Builds at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_did_lt_o3 | T4 | T7 vs T6 | o3 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Builds at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_st_o3 | T4 | T7 vs T6 | o3 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Builds at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_lt_o3 | T4 | T7 vs T6 | o3 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Builds at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_did_st_o4 | T4 | T7 vs T6 | o4 | Full sample | Short Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_did_lt_o4 | T4 | T7 vs T6 | o4 | Full sample | Long Term | ai_vs_no_ai | per_protocol | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_st_o4 | T4 | T7 vs T6 | o4 | Full sample | Short Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Short Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t4_wiv_lt_o4 | T4 | T7 vs T6 | o4 | Full sample | Long Term | ai_vs_no_ai | tot | Table 6 | In Pooled, Treatment vs Control on Build Success Rate at Long Term. | p. 27 ✓ “We then estimate the DiD model and the weighted IV models, allowing for different effect sizes across these periods” |
| e_t5_wiv_o1 | T5 | T9 vs T8 | o1 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In Accenture 1, Treatment vs Control on Pull Requests. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| e_t5_wiv_o2 | T5 | T9 vs T8 | o2 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In Accenture 1, Treatment vs Control on Commits. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| e_t5_wiv_o3 | T5 | T9 vs T8 | o3 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In Accenture 1, Treatment vs Control on Builds. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| e_t5_wiv_o4 | T5 | T9 vs T8 | o4 | Full sample |  | ai_vs_no_ai | tot | Table 8 | In Accenture 1, Treatment vs Control on Build Success Rate. | p. 32 ✓ “we report the results from this first Accenture experiment in Table 8. We find a negative point estimate” |
| e_f6_o1_st | T1 | T1 vs C | o1 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Pull Requests for Short Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o1_lt | T1 | T1 vs C | o1 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Pull Requests for Long Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o1_jl | T1 | T1 vs C | o1 | Junior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Pull Requests for Junior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o1_sl | T1 | T1 vs C | o1 | Senior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Pull Requests for Senior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o1_lp | T1 | T1 vs C | o1 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Pull Requests for Low Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o1_hp | T1 | T1 vs C | o1 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Pull Requests for High Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o2_st | T1 | T1 vs C | o2 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Commits for Short Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o2_lt | T1 | T1 vs C | o2 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Commits for Long Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o2_jl | T1 | T1 vs C | o2 | Junior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Commits for Junior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o2_sl | T1 | T1 vs C | o2 | Senior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Commits for Senior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o2_lp | T1 | T1 vs C | o2 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Commits for Low Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o2_hp | T1 | T1 vs C | o2 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Commits for High Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o3_st | T1 | T1 vs C | o3 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Builds for Short Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o3_lt | T1 | T1 vs C | o3 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Builds for Long Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o3_jl | T1 | T1 vs C | o3 | Junior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Builds for Junior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o3_sl | T1 | T1 vs C | o3 | Senior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Builds for Senior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o3_lp | T1 | T1 vs C | o3 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Builds for Low Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o3_hp | T1 | T1 vs C | o3 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Builds for High Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o4_st | T1 | T1 vs C | o4 | Short Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Build Success Rate for Short Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o4_lt | T1 | T1 vs C | o4 | Long Tenure |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Build Success Rate for Long Tenure. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o4_jl | T1 | T1 vs C | o4 | Junior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Build Success Rate for Junior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o4_sl | T1 | T1 vs C | o4 | Senior Level |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Build Success Rate for Senior Level. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o4_lp | T1 | T1 vs C | o4 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Build Success Rate for Low Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f6_o4_hp | T1 | T1 vs C | o4 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 6 | In Microsoft, Treatment vs Control on Build Success Rate for High Pre-Productivity. | p. 19 ✓ “Moving on to output measures, Figure 6 reports the results from weighted IV regressions.” |
| e_f7_o1_st | T1 | T1 vs C | o1 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests for Short Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o1_lt | T1 | T1 vs C | o1 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests for Long Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o1_jl | T1 | T1 vs C | o1 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests for Junior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o1_sl | T1 | T1 vs C | o1 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests for Senior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o1_lp | T1 | T1 vs C | o1 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests for Low Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o1_hp | T1 | T1 vs C | o1 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Pull Requests for High Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o2_st | T1 | T1 vs C | o2 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits for Short Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o2_lt | T1 | T1 vs C | o2 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits for Long Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o2_jl | T1 | T1 vs C | o2 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits for Junior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o2_sl | T1 | T1 vs C | o2 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits for Senior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o2_lp | T1 | T1 vs C | o2 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits for Low Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o2_hp | T1 | T1 vs C | o2 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Commits for High Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o3_st | T1 | T1 vs C | o3 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds for Short Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o3_lt | T1 | T1 vs C | o3 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds for Long Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o3_jl | T1 | T1 vs C | o3 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds for Junior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o3_sl | T1 | T1 vs C | o3 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds for Senior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o3_lp | T1 | T1 vs C | o3 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds for Low Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o3_hp | T1 | T1 vs C | o3 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Builds for High Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o4_st | T1 | T1 vs C | o4 | Short Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate for Short Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o4_lt | T1 | T1 vs C | o4 | Long Tenure |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate for Long Tenure. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o4_jl | T1 | T1 vs C | o4 | Junior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate for Junior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o4_sl | T1 | T1 vs C | o4 | Senior Level |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate for Senior Level. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o4_lp | T1 | T1 vs C | o4 | Low Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate for Low Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f7_o4_hp | T1 | T1 vs C | o4 | High Pre-Productivity |  | ai_vs_no_ai | itt | Figure 7 | In Microsoft, Treatment vs Control on Build Success Rate for High Pre-Productivity. | p. 26 ✓ “In Figure 7, we explore heterogeneity in the ITT effects, finding that these effects are significantly higher” |
| e_f10_o1_st | T1 | T1 vs C | o1 | Short Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Pull Requests for Short Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o1_lt | T1 | T1 vs C | o1 | Long Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Pull Requests for Long Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o1_jl | T1 | T1 vs C | o1 | Junior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Pull Requests for Junior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o1_sl | T1 | T1 vs C | o1 | Senior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Pull Requests for Senior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o1_lp | T1 | T1 vs C | o1 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Pull Requests for Low Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o1_hp | T1 | T1 vs C | o1 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Pull Requests for High Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o2_st | T1 | T1 vs C | o2 | Short Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Commits for Short Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o2_lt | T1 | T1 vs C | o2 | Long Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Commits for Long Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o2_jl | T1 | T1 vs C | o2 | Junior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Commits for Junior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o2_sl | T1 | T1 vs C | o2 | Senior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Commits for Senior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o2_lp | T1 | T1 vs C | o2 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Commits for Low Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o2_hp | T1 | T1 vs C | o2 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Commits for High Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o3_st | T1 | T1 vs C | o3 | Short Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Builds for Short Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o3_lt | T1 | T1 vs C | o3 | Long Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Builds for Long Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o3_jl | T1 | T1 vs C | o3 | Junior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Builds for Junior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o3_sl | T1 | T1 vs C | o3 | Senior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Builds for Senior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o3_lp | T1 | T1 vs C | o3 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Builds for Low Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o3_hp | T1 | T1 vs C | o3 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Builds for High Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o4_st | T1 | T1 vs C | o4 | Short Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate for Short Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o4_lt | T1 | T1 vs C | o4 | Long Tenure |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate for Long Tenure. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o4_jl | T1 | T1 vs C | o4 | Junior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate for Junior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o4_sl | T1 | T1 vs C | o4 | Senior Level |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate for Senior Level. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o4_lp | T1 | T1 vs C | o4 | Low Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate for Low Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f10_o4_hp | T1 | T1 vs C | o4 | High Pre-Productivity |  | ai_vs_no_ai | tot | Figure 10 | In Microsoft, Treatment vs Control on Build Success Rate for High Pre-Productivity. | p. 36 ✓ “This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests” |
| e_f12_o1_tq1 | T1 | T1 vs C | o1 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o1_tq2 | T1 | T1 vs C | o1 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o1_tq3 | T1 | T1 vs C | o1 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o1_tq4 | T1 | T1 vs C | o1 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o1_pq1 | T1 | T1 vs C | o1 | Pre-Prod Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o1_pq2 | T1 | T1 vs C | o1 | Pre-Prod Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o1_pq3 | T1 | T1 vs C | o1 | Pre-Prod Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o1_pq4 | T1 | T1 vs C | o1 | Pre-Prod Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_tq1 | T1 | T1 vs C | o2 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_tq2 | T1 | T1 vs C | o2 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_tq3 | T1 | T1 vs C | o2 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_tq4 | T1 | T1 vs C | o2 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_pq1 | T1 | T1 vs C | o2 | Pre-Prod Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_pq2 | T1 | T1 vs C | o2 | Pre-Prod Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_pq3 | T1 | T1 vs C | o2 | Pre-Prod Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o2_pq4 | T1 | T1 vs C | o2 | Pre-Prod Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Commits for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_tq1 | T1 | T1 vs C | o3 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_tq2 | T1 | T1 vs C | o3 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_tq3 | T1 | T1 vs C | o3 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_tq4 | T1 | T1 vs C | o3 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_pq1 | T1 | T1 vs C | o3 | Pre-Prod Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_pq2 | T1 | T1 vs C | o3 | Pre-Prod Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_pq3 | T1 | T1 vs C | o3 | Pre-Prod Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o3_pq4 | T1 | T1 vs C | o3 | Pre-Prod Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Builds for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_tq1 | T1 | T1 vs C | o4 | Tenure Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_tq2 | T1 | T1 vs C | o4 | Tenure Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_tq3 | T1 | T1 vs C | o4 | Tenure Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_tq4 | T1 | T1 vs C | o4 | Tenure Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_pq1 | T1 | T1 vs C | o4 | Pre-Prod Q1 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q1. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_pq2 | T1 | T1 vs C | o4 | Pre-Prod Q2 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q2. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_pq3 | T1 | T1 vs C | o4 | Pre-Prod Q3 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q3. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |
| e_f12_o4_pq4 | T1 | T1 vs C | o4 | Pre-Prod Q4 |  | ai_vs_no_ai | tot | Figure 12 | In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q4. | p. 19 ✓ “We report the heterogeneous effects based on tenure and pre-experiment productivity using a quartile instead of a median split in Figure 12” |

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

*Notes:* Notes:This table builds on Table 3 by reporting the results of additional specifications. Each entry can be interpreted as an estimate of the percentage effect of adoption of GitHub Copilot. DiD is like in Table 3, DiD-P is like DiD but runs a Poisson model and then reports 100*(exp(b) 1)), IV is like W-IV in Table 3 but without weighting the regression by adoption differences, W-IV is like in Table 3.

### Figure 1 (p. 7) — Distribution of Pull Requests (Conditional on Above Zero)

Notes: This figure provides, for each experiment, a bar chart depicting the distribution of our primary outcome variable, the number of completed pull requests. The unit of observation is a developer-week. We plot this number after winsorizing at the 95-th percentile; its unwinsorized maximum is 892 for Microsoft, 70 for Accenture, and 876 for Anonymous. Furthermore, we condition on observations with non-zero collected pull requests.

| label | value |
|---|---|
| Microsoft | 37.09% > 0 |
| Accenture | 12.90% > 0 |
| Anonymous | 34.01% > 0 |

Numbers found on the page: 3/3.

### Figure 2 (p. 9) — Cumulative Adoption Rates

Notes: The first two graphs show the cumulative rate of adoption over time for software developers in both the treatment and control groups across various experiments. In the Anonymous Company experiment (Panel c), unlike the other experiments, all developers were granted access to Copilot in a staggered fashion, with the order of access randomized among participants. Hence, we show the cumulative fraction of users invited to participate and who adopted Copilot.

### Figure 3 (p. 16) — Heterogeneity of Adoption of Copilot

Notes: This figure explores heterogeneous adoption patterns of Copilot across developer tenure, level, and pre-period productivity . Panel (a) provides the adoption of Copilot over time, broken out by whether a developer’s tenure with Microsoft at the beginning of the experiment was below or above the median; panel (b) does the same for each level. Panel (c) splits out developers with an above- vs. below-median number of pull requests before the start of the experiment.

### Figure 4 (p. 17) — Heterogeneity of Usage of Copilot

Notes: This figure explores heterogeneous usage patterns of Copilot across developer tenure, level, and pre-period productivity . We show event studies that detail the extensive margin, i.e., how likely a developer is to have used Copilot at all a given number of months after adopting Copilot; short-tenure developers are more likely to stick with Copilot.

### Figure 5 (p. 17) — Heterogeneity of Fraction of Suggestions Accepted

Notes: This figure shows the fraction of Copilot suggestions that developers accept; short-tenure developers are slightly and less productive developers are much more likely to accept suggestions.

### Figure 6 (p. 18) — Heterogeneity of Copilot Effect (Weighted IV)

Notes: This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) which level a developer was employed at and (c) the productivity of the developer before the start of the experiment. The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% confidence intervals based on standard errors clustered at the level of treatment assignment. For all three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.

### Figure 7 (p. 26) — Heterogeneity of Copilot Effect (ITT)

Notes: This figure provides ITT estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) the level at which a developer was employed and (c) the productivity of the developer before the start of the experiment. The dots in each panel are estimates derived from a single regression for each outcome where the ITT effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period as measured by their total number of completed pull requests. The bars provide 95% confidence intervals based on standard errors clustered at the level of treatment assignment. For all three outcome measures, the ITT effects on productivity are stronger for short-tenure/junior/less productive developers. Note that the ITT effects combine heterogeneity in the amount of uptake with potentially heterogeneous treatment effects on adopters.

### Figure 8 (p. 33) — Cumulative Adoption Rates for First Accenture Experiment

Notes: This graph shows the cumulative rate of adoption over time for software developers in both the treatment and control groups in the first Accenture experiment. Note that we are assuming that nobody in the Control group adopts Copilot until October 2023.

### Figure 9 (p. 34) — E-mail Sent to Participants in the Microsoft Experiment

Notes: This figure exhibits the copy that was sent to participants in the Microsoft experiment. Only the subset of users in the Control group who explicitly requested access to GitHub Copilot received the second email.

### Figure 10 (p. 36) — Heterogeneity of Effect of Copilot (Unweighted IV)

Notes: This figure provides unweighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate broken out by (a) whether a developer’s tenure with Microsoft at the beginning of the experiment was below median (short tenure) or above median (long tenure), (b) which level a developer was employed at, and (c) the developer’s pre-experiment productivity . The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, (b) level, or (c) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% confidence intervals based on standard errors clustered at the level of treatment assignment. For the first three outcome measures, the effects on productivity are stronger for short-tenure/more junior/less productive developers. The p-values for differences between individual coefficient estimates are often very small despite substantial overlap in the confidence intervals due to high correlations (exceeding 0.9) between the estimates.

### Figure 11 (p. 37) — Regression Weights

Notes: This figure provides the weights used in the W-IV estimates underlying Tables 3 and 8. Recall that we are weighting the IV estimates to exploit information from periods where the instruments predict uptake. Hence, we use the difference in adoption across the control and treatment groups by a given date as our weight. This matters most for the Microsoft experiment, in which the control group adopted at an elevated rate when its access was granted in March 2023. For this experiment, we put extra weight on the period just before the control group was allowed to adopt Copilot.

### Figure 12 (p. 38) — Heterogeneity of Copilot Effect based on Quantiles

Notes: This figure provides weighted IV estimates of the effect of adopting Copilot on the total number of pull requests, commits, builds, and build success rate, broken out by (a) the developer’s tenure with Microsoft at the beginning of the experiment, and (b) the developer’s productivity prior to the start of the experiment. In both cases, developers were grouped into four categories based on quartiles of the corresponding variable. The dots in each panel are estimates derived from a single regression for each outcome where the treatment effect is allowed to differ by (a) tenure, and (b) the developer’s productivity in the pre-period as measured by his total number of completed pull requests. The bars provide 95% confidence intervals based on standard errors clustered at the level of treatment assignment. For the first three outcome measures, the effects on productivity are stronger for short-tenure/junior/less productive developers, though the difference is typically not statistically significant.

### Numbers stated in the text

- p. 2 ✓ “Eloundou et al. (2024) estimate that generative AI can perform tasks associated with over 80% of U.S. jobs, with particularly high task coverage in occupations requiring advanced degrees.” — task coverage of generative AI
- p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” — main effect on completed tasks
- p. 2 ✓ “When we look at outcomes of secondary interest, our results support this interpretation, with a 13.55% (SE: 10.0%) increase in the number of code updates (commits) and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” — effects on secondary outcomes
- p. 3 ✓ “In a lab-in-the-field experiment on consultants employed by Boston Consulting Group, Dell’Acqua et al. (2023) finds that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12%–25%.” — previous findings on consulting tasks
- p. 3 ✓ “For instance, Brynjolfsson, Li, and Raymond (2025) finds that an AI-based conversational assistant increases the productivity of customer chat support agents by 14%.” — previous findings on customer support
- p. 5 ✓ “The experiment at Microsoft started in the first week of September 2022, involving 1,746 developers primarily located in the United States.” — Microsoft experiment sample size
- p. 5 ✓ “Of these developers, 50.4% were randomly selected to receive access to GitHub Copilot.” — treatment assignment at Microsoft
- p. 5 ✓ “In particular, 616 developers were randomized individually , and 1,130 developers were randomized at the team level, with an average team size of 6.2.” — randomization details at Microsoft
- p. 6 ✓ “Randomization occurred at the developer level, with 61.3% of the 320 developers assigned to the treatment group.” — treatment assignment at Accenture
- p. 6 ✓ “It involved 3,054 developers who were all eventually invited to use Copilot.” — anonymous company sample size
- p. 8 ✓ “In Panel (a), we observe that during the first two weeks of the Microsoft experiment, only 8.5 % of the treated group signed up for GitHub Copilot.” — initial adoption at Microsoft
- p. 8 ✓ “These additional emails increased the take-up rate to 42.5% within two weeks.” — adoption increase after reminders
- p. 8 ✓ “However, even in January 2024, adoption in the control group (64.0%) still remained below that in the treated group (75.6%), thus providing (limited) long-run variation in adoption generated by the experiment.” — long-run adoption rates
- p. 9 ✓ “By April 2024, the treated group’s adoption rate was 69.4%, while the control group’s adoption rate was 24.4%.” — Accenture final adoption rates
- p. 10 ✓ “rate is signiﬁcantly below 100% in all three experiments, with around 30-40% of the developers not even trying the product” — overall non-adoption rate
- p. 13 ✓ “However, if we conservatively impute Copilot adoption status, we find a negative and statistically insignificant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” — alternative estimate for Accenture
- p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically significant.” — secondary outcomes for first Accenture experiment
- p. 13 ✓ “The preferred combined estimate does not change much when we include this second Accenture experiment: the number of pull requests made by developers increases by 21.34% (SE: 9.92%), the number of commits increases by 15.39% (SE: 9.69%), and the number of builds increases by 37.03% (SE: 12.22%).” — robust pooled estimates
- p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%, suggesting that the code produced after adoption of Copilot is more likely to be merged into the main codebase, a positive signal of quality .” — quality measure impact
- p. 19 ✓ “The same effect is at play for junior developers, who are 4.7pp (SE: 2.2pp) more likely to adopt (79.2% vs. 74.4%), though the adoption difference is slightly smaller in this dimension.” — adoption by junior developers
- p. 19 ✓ “Finally , Figure 5 reveals that higher-tenure developers are approximately 4.3% (or 1.0pp) less likely to accept Copilot’s code suggestions.” — suggestion acceptance by tenure
- p. 19 ✓ “When comparing junior to senior developers, this difference in acceptance rates is much smaller at 1.8% (or 0.5pp), though it goes in the same direction as senior developers being less likely to accept AI suggestions.” — suggestion acceptance by seniority
- p. 19 ✓ “While our estimates are noisy and not statistically significant at conventional levels, the pattern persists across all three main outcome measures: short-tenure developers increase their output by 27% to 39% while long-tenure developers experience smaller gains of 8% to 13%.” — output gains by tenure
- p. 19 ✓ “Still, there is no difference in usage conditional on adoption between junior and senior developers in Figure 4(b), and we see in Figure 6(b) that junior developers increase their output by 21% to 40% while senior developers have more marginal gains of 7% to 16%.” — output gains by seniority
- p. 20 ✓ “To summarize, we find that usage of a generative AI code suggestion tool increases software developer productivity by 26.08% (SE: 10.3%).” — final summarized productivity effect
- p. 20 ✓ “We note that this estimate is substantially smaller than the 58% decrease Peng et al. (2023) find for the time to complete a software engineering task in the lab.” — comparison to lab experiment
- p. 25 ✓ “At Microsoft, only 44.2% of developers adopted Copilot in the first 29 weeks (and this is with adoption significantly accelerating towards the end of this period).” — ITT sample adoption rate at Microsoft
- p. 30 ✓ “This is also evident in Table 2, which shows a significantly lower average number of weekly pull requests at Accenture compared to Microsoft (0.13 vs. 0.86).” — baseline productivity differences
- p. 32 ✓ “This experiment was abandoned by the company after Accenture laid off 19,000 employees that same month (cnn.com), including 42% of the developers participating in this experiment.” — attrition in first Accenture experiment

## c. The estimates mapped to the estimands

### e_t1_did_o1 — In Microsoft, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_did_o1 | main | Table 3, col Microsoft DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 7.63*** | 7.63 | percent_change | percent | 2.49 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.63***” |  |

*Why e_t1_did_o1 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o1 — In Microsoft, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o1 | main | Table 3, col Microsoft W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 27.38** | 27.38 | percent_change | percent | 12.88 |  |  | ** |  | treatment assignment | p. 12 ✗ “27.38**” |  |

*Why e_t1_wiv_o1 is the main estimate:* Only estimate for this estimand.

### e_t1_didp_o1 — In Microsoft, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_didp_o1 | main | Table 9, col Microsoft DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 6.81*** | 6.81 | percent_change | percent | 2.52 |  |  | *** |  |  | p. 35 ✗ “6.81***” |  |

*Why e_t1_didp_o1 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o1 — In Microsoft, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o1 | main | Table 9, col Microsoft IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 10.53 | 10.53 | percent_change | percent | 24.82 |  |  |  |  |  | p. 35 ✗ “10.53” |  |

*Why e_t1_iv_o1 is the main estimate:* Only estimate for this estimand.

### e_t1_did_o2 — In Microsoft, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_did_o2 | main | Table 3, col Microsoft DiD, row Commits | Difference-in-differences |  |  |  |  |  |  |  | 7.03*** | 7.03 | percent_change | percent | 2.32 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.03***” |  |

*Why e_t1_did_o2 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o2 — In Microsoft, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o2 | main | Table 3, col Microsoft W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | 18.32 | 18.32 | percent_change | percent | 11.25 |  |  |  |  | treatment assignment | p. 12 ✗ “18.32” |  |

*Why e_t1_wiv_o2 is the main estimate:* Only estimate for this estimand.

### e_t1_didp_o2 — In Microsoft, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_didp_o2 | main | Table 9, col Microsoft DiD-P, row Commits | Poisson Difference-in-differences |  |  |  |  |  |  |  | 6.42*** | 6.42 | percent_change | percent | 2.46 |  |  | *** |  |  | p. 35 ✗ “6.42***” |  |

*Why e_t1_didp_o2 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o2 — In Microsoft, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o2 | main | Table 9, col Microsoft IV, row Commits | Unweighted IV |  |  |  |  |  |  |  | 5.54 | 5.54 | percent_change | percent | 22.2 |  |  |  |  |  | p. 35 ✗ “5.54” |  |

*Why e_t1_iv_o2 is the main estimate:* Only estimate for this estimand.

### e_t1_did_o3 — In Microsoft, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_did_o3 | main | Table 3, col Microsoft DiD, row Builds | Difference-in-differences |  |  |  |  |  |  |  | 7.11*** | 7.11 | percent_change | percent | 2.65 |  |  | *** |  | treatment assignment | p. 12 ✗ “7.11***” |  |

*Why e_t1_did_o3 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o3 — In Microsoft, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o3 | main | Table 3, col Microsoft W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 23.19 | 23.19 | percent_change | percent | 14.2 |  |  |  |  | treatment assignment | p. 12 ✗ “23.19” |  |

*Why e_t1_wiv_o3 is the main estimate:* Only estimate for this estimand.

### e_t1_didp_o3 — In Microsoft, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_didp_o3 | main | Table 9, col Microsoft DiD-P, row Builds | Poisson Difference-in-differences |  |  |  |  |  |  |  | 7.25*** | 7.25 | percent_change | percent | 2.74 |  |  | *** |  |  | p. 35 ✗ “7.25***” |  |

*Why e_t1_didp_o3 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o3 — In Microsoft, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o3 | main | Table 9, col Microsoft IV, row Builds | Unweighted IV |  |  |  |  |  |  |  | 5.87 | 5.87 | percent_change | percent | 27.25 |  |  |  |  |  | p. 35 ✗ “5.87” |  |

*Why e_t1_iv_o3 is the main estimate:* Only estimate for this estimand.

### e_t1_did_o4 — In Microsoft, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_did_o4 | main | Table 3, col Microsoft DiD, row Build Success Rate | Difference-in-differences |  |  |  |  |  |  |  | -0.65 | -0.65 | percent_change | percent | 0.79 |  |  |  |  | treatment assignment | p. 12 ✗ “-0.65” |  |

*Why e_t1_did_o4 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o4 — In Microsoft, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o4 | main | Table 3, col Microsoft W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -1.34 | -1.34 | percent_change | percent | 4.23 |  |  |  |  | treatment assignment | p. 12 ✗ “-1.34” |  |

*Why e_t1_wiv_o4 is the main estimate:* Only estimate for this estimand.

### e_t1_didp_o4 — In Microsoft, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_didp_o4 | main | Table 9, col Microsoft DiD-P, row Build Success Rate | Poisson Difference-in-differences |  |  |  |  |  |  |  | -0.66 | -0.66 | percent_change | percent | 0.78 |  |  |  |  |  | p. 35 ✗ “-0.66” |  |

*Why e_t1_didp_o4 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o4 — In Microsoft, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o4 | main | Table 9, col Microsoft IV, row Build Success Rate | Unweighted IV |  |  |  |  |  |  |  | 3.92 | 3.92 | percent_change | percent | 8.17 |  |  |  |  |  | p. 35 ✗ “3.92” |  |

*Why e_t1_iv_o4 is the main estimate:* Only estimate for this estimand.

### e_t2_did_o1 — In Accenture, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_did_o1 | main | Table 3, col Accenture DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 52.65*** | 52.65 | percent_change | percent | 9.46 |  |  | *** |  | treatment assignment | p. 12 ✗ “52.65***” |  |

*Why e_t2_did_o1 is the main estimate:* Only estimate for this estimand.

### e_t2_wiv_o1 — In Accenture, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_wiv_o1 | main | Table 3, col Accenture W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 17.94 | 17.94 | percent_change | percent | 18.72 |  |  |  |  | treatment assignment | p. 12 ✗ “17.94” |  |

*Why e_t2_wiv_o1 is the main estimate:* Only estimate for this estimand.

### e_t2_didp_o1 — In Accenture, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_didp_o1 | main | Table 9, col Accenture DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 22.54** | 22.54 | percent_change | percent | 9.35 |  |  | ** |  |  | p. 35 ✗ “22.54**” |  |

*Why e_t2_didp_o1 is the main estimate:* Only estimate for this estimand.

### e_t2_iv_o1 — In Accenture, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv_o1 | main | Table 9, col Accenture IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 15.97 | 15.97 | percent_change | percent | 21.26 |  |  |  |  |  | p. 35 ✗ “15.97” |  |

*Why e_t2_iv_o1 is the main estimate:* Only estimate for this estimand.

### e_t2_did_o2 — In Accenture, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_did_o2 | main | Table 3, col Accenture DiD, row Commits | Difference-in-differences |  |  |  |  |  |  |  | 12.85 | 12.85 | percent_change | percent | 11.62 |  |  |  |  | treatment assignment | p. 12 ✗ “12.85” |  |

*Why e_t2_did_o2 is the main estimate:* Only estimate for this estimand.

### e_t2_wiv_o2 — In Accenture, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_wiv_o2 | main | Table 3, col Accenture W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | -4.48 | -4.48 | percent_change | percent | 21.88 |  |  |  |  | treatment assignment | p. 12 ✗ “-4.48” |  |

*Why e_t2_wiv_o2 is the main estimate:* Only estimate for this estimand.

### e_t2_didp_o2 — In Accenture, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_didp_o2 | main | Table 9, col Accenture DiD-P, row Commits | Poisson Difference-in-differences |  |  |  |  |  |  |  | -8.67 | -8.67 | percent_change | percent | 12.08 |  |  |  |  |  | p. 35 ✗ “-8.67” |  |

*Why e_t2_didp_o2 is the main estimate:* Only estimate for this estimand.

### e_t2_iv_o2 — In Accenture, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv_o2 | main | Table 9, col Accenture IV, row Commits | Unweighted IV |  |  |  |  |  |  |  | -3.60 | -3.6 | percent_change | percent | 22.19 |  |  |  |  |  | p. 35 ✗ “-3.60” |  |

*Why e_t2_iv_o2 is the main estimate:* Only estimate for this estimand.

### e_t2_did_o3 — In Accenture, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_did_o3 | main | Table 3, col Accenture DiD, row Builds | Difference-in-differences |  |  |  |  |  |  |  | 39.66*** | 39.66 | percent_change | percent | 14.03 |  |  | *** |  | treatment assignment | p. 12 ✗ “39.66***” |  |

*Why e_t2_did_o3 is the main estimate:* Only estimate for this estimand.

### e_t2_wiv_o3 — In Accenture, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_wiv_o3 | main | Table 3, col Accenture W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 92.40*** | 92.4 | percent_change | percent | 26.78 |  |  | *** |  | treatment assignment | p. 12 ✗ “92.40***” |  |

*Why e_t2_wiv_o3 is the main estimate:* Only estimate for this estimand.

### e_t2_didp_o3 — In Accenture, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_didp_o3 | main | Table 9, col Accenture DiD-P, row Builds | Poisson Difference-in-differences |  |  |  |  |  |  |  | 13.70 | 13.7 | percent_change | percent | 12.1 |  |  |  |  |  | p. 35 ✗ “13.70” |  |

*Why e_t2_didp_o3 is the main estimate:* Only estimate for this estimand.

### e_t2_iv_o3 — In Accenture, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv_o3 | main | Table 9, col Accenture IV, row Builds | Unweighted IV |  |  |  |  |  |  |  | 96.05*** | 96.05 | percent_change | percent | 28.05 |  |  | *** |  |  | p. 35 ✗ “96.05***” |  |

*Why e_t2_iv_o3 is the main estimate:* Only estimate for this estimand.

### e_t2_did_o4 — In Accenture, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_did_o4 | main | Table 3, col Accenture DiD, row Build Success Rate | Difference-in-differences |  |  |  |  |  |  |  | -20.72*** | -20.72 | percent_change | percent | 5.06 |  |  | *** |  | treatment assignment | p. 12 ✗ “-20.72***” |  |

*Why e_t2_did_o4 is the main estimate:* Only estimate for this estimand.

### e_t2_wiv_o4 — In Accenture, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_wiv_o4 | main | Table 3, col Accenture W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -17.40** | -17.4 | percent_change | percent | 7.12 |  |  | ** |  | treatment assignment | p. 12 ✗ “-17.40**” |  |

*Why e_t2_wiv_o4 is the main estimate:* Only estimate for this estimand.

### e_t2_didp_o4 — In Accenture, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_didp_o4 | main | Table 9, col Accenture DiD-P, row Build Success Rate | Poisson Difference-in-differences |  |  |  |  |  |  |  | -19.59*** | -19.59 | percent_change | percent | 5.36 |  |  | *** |  |  | p. 35 ✗ “-19.59***” |  |

*Why e_t2_didp_o4 is the main estimate:* Only estimate for this estimand.

### e_t2_iv_o4 — In Accenture, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv_o4 | main | Table 9, col Accenture IV, row Build Success Rate | Unweighted IV |  |  |  |  |  |  |  | -18.10* | -18.1 | percent_change | percent | 9.55 |  |  | * |  |  | p. 35 ✗ “-18.10*” |  |

*Why e_t2_iv_o4 is the main estimate:* Only estimate for this estimand.

### e_t3_did_o1 — In Anonymous, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_did_o1 | main | Table 3, col Anon. Comp. DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 1.70 | 1.7 | percent_change | percent | 2.47 |  |  |  |  | treatment assignment | p. 12 ✗ “1.70” |  |

*Why e_t3_did_o1 is the main estimate:* Only estimate for this estimand.

### e_t3_wiv_o1 — In Anonymous, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_wiv_o1 | main | Table 3, col Anon. Comp. W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 54.03 | 54.03 | percent_change | percent | 42.63 |  |  |  |  | treatment assignment | p. 12 ✗ “54.03” |  |

*Why e_t3_wiv_o1 is the main estimate:* Only estimate for this estimand.

### e_t3_didp_o1 — In Anonymous, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_didp_o1 | main | Table 9, col Anon. Comp. DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 2.77 | 2.77 | percent_change | percent | 2.35 |  |  |  |  |  | p. 35 ✗ “2.77” |  |

*Why e_t3_didp_o1 is the main estimate:* Only estimate for this estimand.

### e_t3_iv_o1 — In Anonymous, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t3_iv_o1 | main | Table 9, col Anon. Comp. IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 54.03 | 54.03 | percent_change | percent | 42.63 |  |  |  |  |  | p. 35 ✗ “54.03” |  |

*Why e_t3_iv_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_did_o1 — In Pooled, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_o1 | main | Table 3, col Pooled DiD, row Pull Requests | Difference-in-differences |  |  |  |  |  |  |  | 6.24*** | 6.24 | percent_change | percent | 1.72 |  |  | *** |  |  | p. 12 ✗ “6.24***” |  |

*Why e_t4_did_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_o1 — In Pooled, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_o1 | main | Table 3, col Pooled W-IV, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | 26.08** | 26.08 | percent_change | percent | 10.3 |  |  | ** |  |  | p. 12 ✗ “26.08**” | p. 2 ✓ “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” |

*Why e_t4_wiv_o1 is the main estimate:* Preferred estimate in text.

### e_t4_didp_o1 — In Pooled, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_didp_o1 | main | Table 9, col Pooled DiD-P, row Pull Requests | Poisson Difference-in-differences |  |  |  |  |  |  |  | 5.23*** | 5.23 | percent_change | percent | 1.69 |  |  | *** |  |  | p. 35 ✗ “5.23***” |  |

*Why e_t4_didp_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_iv_o1 — In Pooled, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv_o1 | main | Table 9, col Pooled IV, row Pull Requests | Unweighted IV |  |  |  |  |  |  |  | 18.73 | 18.73 | percent_change | percent | 15.1 |  |  |  |  |  | p. 35 ✗ “18.73” |  |

*Why e_t4_iv_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_did_o2 — In Pooled, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_o2 | main | Table 3, col Pooled DiD, row Commits | Difference-in-differences |  |  |  |  |  |  |  | 7.25*** | 7.25 | percent_change | percent | 2.28 |  |  | *** |  |  | p. 12 ✗ “7.25***” |  |

*Why e_t4_did_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_o2 — In Pooled, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_o2 | main | Table 3, col Pooled W-IV, row Commits | Weighted IV |  |  |  |  |  |  |  | 13.55 | 13.55 | percent_change | percent | 10.0 |  |  |  |  |  | p. 12 ✗ “13.55” | p. 2 ✓ “with a 13.55% (SE: 10.0%) increase in the number of code updates (commits)” |

*Why e_t4_wiv_o2 is the main estimate:* Preferred estimate in text.

### e_t4_didp_o2 — In Pooled, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_didp_o2 | main | Table 9, col Pooled DiD-P, row Commits | Poisson Difference-in-differences |  |  |  |  |  |  |  | 5.82** | 5.82 | percent_change | percent | 2.41 |  |  | ** |  |  | p. 35 ✗ “5.82**” |  |

*Why e_t4_didp_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_iv_o2 — In Pooled, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv_o2 | main | Table 9, col Pooled IV, row Commits | Unweighted IV |  |  |  |  |  |  |  | 0.97 | 0.97 | percent_change | percent | 15.69 |  |  |  |  |  | p. 35 ✗ “0.97” |  |

*Why e_t4_iv_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_did_o3 — In Pooled, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_o3 | main | Table 3, col Pooled DiD, row Builds | Difference-in-differences |  |  |  |  |  |  |  | 8.23*** | 8.23 | percent_change | percent | 2.6 |  |  | *** |  |  | p. 12 ✗ “8.23***” |  |

*Why e_t4_did_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_o3 — In Pooled, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_o3 | main | Table 3, col Pooled W-IV, row Builds | Weighted IV |  |  |  |  |  |  |  | 38.38*** | 38.38 | percent_change | percent | 12.55 |  |  | *** |  |  | p. 12 ✗ “38.38***” | p. 2 ✓ “and a 38.38% (SE: 12.55%) increase in the number of times code was compiled.” |

*Why e_t4_wiv_o3 is the main estimate:* Preferred estimate in text.

### e_t4_didp_o3 — In Pooled, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_didp_o3 | main | Table 9, col Pooled DiD-P, row Builds | Poisson Difference-in-differences |  |  |  |  |  |  |  | 7.56*** | 7.56 | percent_change | percent | 2.67 |  |  | *** |  |  | p. 35 ✗ “7.56***” |  |

*Why e_t4_didp_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_iv_o3 — In Pooled, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv_o3 | main | Table 9, col Pooled IV, row Builds | Unweighted IV |  |  |  |  |  |  |  | 49.66** | 49.66 | percent_change | percent | 19.55 |  |  | ** |  |  | p. 35 ✗ “49.66**” |  |

*Why e_t4_iv_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_did_o4 — In Pooled, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_o4 | main | Table 3, col Pooled DiD, row Build Success Rate | Difference-in-differences |  |  |  |  |  |  |  | -1.13 | -1.13 | percent_change | percent | 0.78 |  |  |  |  |  | p. 12 ✗ “-1.13” |  |

*Why e_t4_did_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_o4 — In Pooled, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_o4 | main | Table 3, col Pooled W-IV, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -5.53 | -5.53 | percent_change | percent | 3.64 |  |  |  |  |  | p. 12 ✗ “-5.53” |  |

*Why e_t4_wiv_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_didp_o4 — In Pooled, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_didp_o4 | main | Table 9, col Pooled DiD-P, row Build Success Rate | Poisson Difference-in-differences |  |  |  |  |  |  |  | -1.05 | -1.05 | percent_change | percent | 0.77 |  |  |  |  |  | p. 35 ✗ “-1.05” |  |

*Why e_t4_didp_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_iv_o4 — In Pooled, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv_o4 | main | Table 9, col Pooled IV, row Build Success Rate | Unweighted IV |  |  |  |  |  |  |  | -5.39 | -5.39 | percent_change | percent | 6.21 |  |  |  |  |  | p. 35 ✗ “-5.39” |  |

*Why e_t4_iv_o4 is the main estimate:* Only estimate for this estimand.

### e_t1_itt_o5 — In Microsoft, Treatment vs Control on Approval Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt_o5 | main | Table 4, col ITT, row Approval Rate | Intention-to-treat |  |  |  |  |  |  |  | 3.78*** | 3.78 | percent_change | percent | 1.16 |  |  | *** |  |  | p. 14 ✗ “3.78***” |  |

*Why e_t1_itt_o5 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o5 — In Microsoft, Treatment vs Control on Approval Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o5 | main | Table 4, col IV, row Approval Rate | Unweighted IV |  |  |  |  |  |  |  | 24.02** | 24.02 | percent_change | percent | 11.54 |  |  | ** |  |  | p. 14 ✗ “24.02**” |  |

*Why e_t1_iv_o5 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o5 — In Microsoft, Treatment vs Control on Approval Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o5 | main | Table 4, col Weighted IV, row Approval Rate | Weighted IV |  |  |  |  |  |  |  | 9.88*** | 9.88 | percent_change | percent | 3.28 |  |  | *** |  |  | p. 14 ✗ “9.88***” | p. 13 ✓ “We find that the approval rate of pull requests goes up by about 10%” |

*Why e_t1_wiv_o5 is the main estimate:* Preferred estimate in text.

### e_t1_itt_o6 — In Microsoft, Treatment vs Control on Any Approver?.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt_o6 | main | Table 4, col ITT, row Any Approver? | Intention-to-treat |  |  |  |  |  |  |  | 4.01** | 4.01 | percent_change | percent | 1.92 |  |  | ** |  |  | p. 14 ✗ “4.01**” |  |

*Why e_t1_itt_o6 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o6 — In Microsoft, Treatment vs Control on Any Approver?.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o6 | main | Table 4, col IV, row Any Approver? | Unweighted IV |  |  |  |  |  |  |  | 17.83 | 17.83 | percent_change | percent | 13.7 |  |  |  |  |  | p. 14 ✗ “17.83” |  |

*Why e_t1_iv_o6 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o6 — In Microsoft, Treatment vs Control on Any Approver?.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o6 | main | Table 4, col Weighted IV, row Any Approver? | Weighted IV |  |  |  |  |  |  |  | 6.87* | 6.87 | percent_change | percent | 4.08 |  |  | * |  |  | p. 14 ✗ “6.87*” |  |

*Why e_t1_wiv_o6 is the main estimate:* Only estimate for this estimand.

### e_t1_itt_o7 — In Microsoft, Treatment vs Control on # Comments Received.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt_o7 | main | Table 4, col ITT, row # Comments Received | Intention-to-treat |  |  |  |  |  |  |  | 11.98 | 11.98 | percent_change | percent | 9.93 |  |  |  |  |  | p. 14 ✗ “11.98” |  |

*Why e_t1_itt_o7 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o7 — In Microsoft, Treatment vs Control on # Comments Received.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o7 | main | Table 4, col IV, row # Comments Received | Unweighted IV |  |  |  |  |  |  |  | 120.34 | 120.34 | percent_change | percent | 73.55 |  |  |  |  |  | p. 14 ✗ “120.34” |  |

*Why e_t1_iv_o7 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o7 — In Microsoft, Treatment vs Control on # Comments Received.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o7 | main | Table 4, col Weighted IV, row # Comments Received | Weighted IV |  |  |  |  |  |  |  | 22.65 | 22.65 | percent_change | percent | 28.07 |  |  |  |  |  | p. 14 ✗ “22.65” |  |

*Why e_t1_wiv_o7 is the main estimate:* Only estimate for this estimand.

### e_t1_itt_o8 — In Microsoft, Treatment vs Control on # Conflicts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt_o8 | main | Table 4, col ITT, row # Conflicts | Intention-to-treat |  |  |  |  |  |  |  | -3.05 | -3.05 | percent_change | percent | 15.66 |  |  |  |  |  | p. 14 ✗ “-3.05” |  |

*Why e_t1_itt_o8 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o8 — In Microsoft, Treatment vs Control on # Conflicts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o8 | main | Table 4, col IV, row # Conflicts | Unweighted IV |  |  |  |  |  |  |  | -126.81 | -126.81 | percent_change | percent | 110.03 |  |  |  |  |  | p. 14 ✗ “-126.81” |  |

*Why e_t1_iv_o8 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o8 — In Microsoft, Treatment vs Control on # Conflicts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o8 | main | Table 4, col Weighted IV, row # Conflicts | Weighted IV |  |  |  |  |  |  |  | 7.52 | 7.52 | percent_change | percent | 50.16 |  |  |  |  |  | p. 14 ✗ “7.52” |  |

*Why e_t1_wiv_o8 is the main estimate:* Only estimate for this estimand.

### e_t1_itt_o9 — In Microsoft, Treatment vs Control on # Conflicts Per File.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt_o9 | main | Table 4, col ITT, row # Conflicts Per File | Intention-to-treat |  |  |  |  |  |  |  | 1.65 | 1.65 | percent_change | percent | 6.8 |  |  |  |  |  | p. 14 ✗ “1.65” |  |

*Why e_t1_itt_o9 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o9 — In Microsoft, Treatment vs Control on # Conflicts Per File.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o9 | main | Table 4, col IV, row # Conflicts Per File | Unweighted IV |  |  |  |  |  |  |  | -31.40 | -31.4 | percent_change | percent | 44.92 |  |  |  |  |  | p. 14 ✗ “-31.40” |  |

*Why e_t1_iv_o9 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o9 — In Microsoft, Treatment vs Control on # Conflicts Per File.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o9 | main | Table 4, col Weighted IV, row # Conflicts Per File | Weighted IV |  |  |  |  |  |  |  | -9.50 | -9.5 | percent_change | percent | 23.92 |  |  |  |  |  | p. 14 ✗ “-9.50” |  |

*Why e_t1_wiv_o9 is the main estimate:* Only estimate for this estimand.

### e_t1_itt_o10 — In Microsoft, Treatment vs Control on Hours To PR Completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt_o10 | main | Table 4, col ITT, row Hours To PR Completion | Intention-to-treat |  |  |  |  |  |  |  | 8.74 | 8.74 | percent_change | percent | 8.05 |  |  |  |  |  | p. 14 ✗ “8.74” |  |

*Why e_t1_itt_o10 is the main estimate:* Only estimate for this estimand.

### e_t1_iv_o10 — In Microsoft, Treatment vs Control on Hours To PR Completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv_o10 | main | Table 4, col IV, row Hours To PR Completion | Unweighted IV |  |  |  |  |  |  |  | 58.77 | 58.77 | percent_change | percent | 55.03 |  |  |  |  |  | p. 14 ✗ “58.77” |  |

*Why e_t1_iv_o10 is the main estimate:* Only estimate for this estimand.

### e_t1_wiv_o10 — In Microsoft, Treatment vs Control on Hours To PR Completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_wiv_o10 | main | Table 4, col Weighted IV, row Hours To PR Completion | Weighted IV |  |  |  |  |  |  |  | -7.02 | -7.02 | percent_change | percent | 25.27 |  |  |  |  |  | p. 14 ✗ “-7.02” |  |

*Why e_t1_wiv_o10 is the main estimate:* Only estimate for this estimand.

### e_t1_itt5_o1 — In Microsoft, Treatment vs Control on Pull Requests at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt5_o1 | main | Table 5, col Microsoft ITT, row Pull Requests | Intention-to-treat initial phase |  |  |  |  |  |  |  | 3.91 | 3.91 | percent_change | percent | 3.83 |  |  |  |  |  | p. 25 ✗ “3.91” |  |

*Why e_t1_itt5_o1 is the main estimate:* Only estimate for this estimand.

### e_t1_iv5_o1 — In Microsoft, Treatment vs Control on Pull Requests at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv5_o1 | main | Table 5, col Microsoft IV, row Pull Requests | IV initial phase |  |  |  |  |  |  |  | 22.19 | 22.19 | percent_change | percent | 22.02 |  |  |  |  |  | p. 25 ✗ “22.19” |  |

*Why e_t1_iv5_o1 is the main estimate:* Only estimate for this estimand.

### e_t1_itt5_o2 — In Microsoft, Treatment vs Control on Commits at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt5_o2 | main | Table 5, col Microsoft ITT, row Commits | Intention-to-treat initial phase |  |  |  |  |  |  |  | 3.20 | 3.2 | percent_change | percent | 3.4 |  |  |  |  |  | p. 25 ✗ “3.20” |  |

*Why e_t1_itt5_o2 is the main estimate:* Only estimate for this estimand.

### e_t1_iv5_o2 — In Microsoft, Treatment vs Control on Commits at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv5_o2 | main | Table 5, col Microsoft IV, row Commits | IV initial phase |  |  |  |  |  |  |  | 18.19 | 18.19 | percent_change | percent | 19.45 |  |  |  |  |  | p. 25 ✗ “18.19” |  |

*Why e_t1_iv5_o2 is the main estimate:* Only estimate for this estimand.

### e_t1_itt5_o3 — In Microsoft, Treatment vs Control on Builds at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt5_o3 | main | Table 5, col Microsoft ITT, row Builds | Intention-to-treat initial phase |  |  |  |  |  |  |  | 5.09 | 5.09 | percent_change | percent | 4.22 |  |  |  |  |  | p. 25 ✗ “5.09” |  |

*Why e_t1_itt5_o3 is the main estimate:* Only estimate for this estimand.

### e_t1_iv5_o3 — In Microsoft, Treatment vs Control on Builds at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv5_o3 | main | Table 5, col Microsoft IV, row Builds | IV initial phase |  |  |  |  |  |  |  | 28.89 | 28.89 | percent_change | percent | 24.27 |  |  |  |  |  | p. 25 ✗ “28.89” |  |

*Why e_t1_iv5_o3 is the main estimate:* Only estimate for this estimand.

### e_t1_itt5_o4 — In Microsoft, Treatment vs Control on Build Success Rate at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_itt5_o4 | main | Table 5, col Microsoft ITT, row Build Success Rate | Intention-to-treat initial phase |  |  |  |  |  |  |  | 0.33 | 0.33 | percent_change | percent | 1.38 |  |  |  |  |  | p. 25 ✗ “0.33” |  |

*Why e_t1_itt5_o4 is the main estimate:* Only estimate for this estimand.

### e_t1_iv5_o4 — In Microsoft, Treatment vs Control on Build Success Rate at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t1_iv5_o4 | main | Table 5, col Microsoft IV, row Build Success Rate | IV initial phase |  |  |  |  |  |  |  | 1.81 | 1.81 | percent_change | percent | 7.65 |  |  |  |  |  | p. 25 ✗ “1.81” |  |

*Why e_t1_iv5_o4 is the main estimate:* Only estimate for this estimand.

### e_t2_itt5_o1 — In Accenture, Treatment vs Control on Pull Requests at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_itt5_o1 | main | Table 5, col Accenture ITT, row Pull Requests | Intention-to-treat initial phase |  |  |  |  |  |  |  | 9.41 | 9.41 | percent_change | percent | 9.65 |  |  |  |  |  | p. 25 ✗ “9.41” |  |

*Why e_t2_itt5_o1 is the main estimate:* Only estimate for this estimand.

### e_t2_iv5_o1 — In Accenture, Treatment vs Control on Pull Requests at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv5_o1 | main | Table 5, col Accenture IV, row Pull Requests | IV initial phase |  |  |  |  |  |  |  | 18.65 | 18.65 | percent_change | percent | 18.96 |  |  |  |  |  | p. 25 ✗ “18.65” |  |

*Why e_t2_iv5_o1 is the main estimate:* Only estimate for this estimand.

### e_t2_itt5_o2 — In Accenture, Treatment vs Control on Commits at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_itt5_o2 | main | Table 5, col Accenture ITT, row Commits | Intention-to-treat initial phase |  |  |  |  |  |  |  | 1.65 | 1.65 | percent_change | percent | 11.54 |  |  |  |  |  | p. 25 ✗ “1.65” |  |

*Why e_t2_itt5_o2 is the main estimate:* Only estimate for this estimand.

### e_t2_iv5_o2 — In Accenture, Treatment vs Control on Commits at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv5_o2 | main | Table 5, col Accenture IV, row Commits | IV initial phase |  |  |  |  |  |  |  | 3.28 | 3.28 | percent_change | percent | 22.86 |  |  |  |  |  | p. 25 ✗ “3.28” |  |

*Why e_t2_iv5_o2 is the main estimate:* Only estimate for this estimand.

### e_t2_itt5_o3 — In Accenture, Treatment vs Control on Builds at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_itt5_o3 | main | Table 5, col Accenture ITT, row Builds | Intention-to-treat initial phase |  |  |  |  |  |  |  | 56.45*** | 56.45 | percent_change | percent | 13.79 |  |  | *** |  |  | p. 25 ✗ “56.45***” |  |

*Why e_t2_itt5_o3 is the main estimate:* Only estimate for this estimand.

### e_t2_iv5_o3 — In Accenture, Treatment vs Control on Builds at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv5_o3 | main | Table 5, col Accenture IV, row Builds | IV initial phase |  |  |  |  |  |  |  | 111.90*** | 111.9 | percent_change | percent | 27.77 |  |  | *** |  |  | p. 25 ✗ “111.90***” |  |

*Why e_t2_iv5_o3 is the main estimate:* Only estimate for this estimand.

### e_t2_itt5_o4 — In Accenture, Treatment vs Control on Build Success Rate at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_itt5_o4 | main | Table 5, col Accenture ITT, row Build Success Rate | Intention-to-treat initial phase |  |  |  |  |  |  |  | -9.73* | -9.73 | percent_change | percent | 5.73 |  |  | * |  |  | p. 25 ✗ “-9.73*” |  |

*Why e_t2_itt5_o4 is the main estimate:* Only estimate for this estimand.

### e_t2_iv5_o4 — In Accenture, Treatment vs Control on Build Success Rate at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t2_iv5_o4 | main | Table 5, col Accenture IV, row Build Success Rate | IV initial phase |  |  |  |  |  |  |  | -17.24* | -17.24 | percent_change | percent | 10.09 |  |  | * |  |  | p. 25 ✗ “-17.24*” |  |

*Why e_t2_iv5_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_itt5_o1 — In Pooled, Treatment vs Control on Pull Requests at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_itt5_o1 | main | Table 5, col Pooled ITT, row Pull Requests | Intention-to-treat initial phase |  |  |  |  |  |  |  | 4.66 | 4.66 | percent_change | percent | 3.56 |  |  |  |  |  | p. 25 ✗ “4.66” |  |

*Why e_t4_itt5_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_iv5_o1 — In Pooled, Treatment vs Control on Pull Requests at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv5_o1 | main | Table 5, col Pooled IV, row Pull Requests | IV initial phase |  |  |  |  |  |  |  | 20.16 | 20.16 | percent_change | percent | 14.37 |  |  |  |  |  | p. 25 ✗ “20.16” |  |

*Why e_t4_iv5_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_itt5_o2 — In Pooled, Treatment vs Control on Commits at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_itt5_o2 | main | Table 5, col Pooled ITT, row Commits | Intention-to-treat initial phase |  |  |  |  |  |  |  | 3.08 | 3.08 | percent_change | percent | 3.26 |  |  |  |  |  | p. 25 ✗ “3.08” |  |

*Why e_t4_itt5_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_iv5_o2 — In Pooled, Treatment vs Control on Commits at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv5_o2 | main | Table 5, col Pooled IV, row Commits | IV initial phase |  |  |  |  |  |  |  | 11.93 | 11.93 | percent_change | percent | 14.81 |  |  |  |  |  | p. 25 ✗ “11.93” |  |

*Why e_t4_iv5_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_itt5_o3 — In Pooled, Treatment vs Control on Builds at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_itt5_o3 | main | Table 5, col Pooled ITT, row Builds | Intention-to-treat initial phase |  |  |  |  |  |  |  | 9.49** | 9.49 | percent_change | percent | 4.04 |  |  | ** |  |  | p. 25 ✗ “9.49**” |  |

*Why e_t4_itt5_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_iv5_o3 — In Pooled, Treatment vs Control on Builds at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv5_o3 | main | Table 5, col Pooled IV, row Builds | IV initial phase |  |  |  |  |  |  |  | 64.84*** | 64.84 | percent_change | percent | 18.27 |  |  | *** |  |  | p. 25 ✗ “64.84***” |  |

*Why e_t4_iv5_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_itt5_o4 — In Pooled, Treatment vs Control on Build Success Rate at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_itt5_o4 | main | Table 5, col Pooled ITT, row Build Success Rate | Intention-to-treat initial phase |  |  |  |  |  |  |  | -0.22 | -0.22 | percent_change | percent | 1.34 |  |  |  |  |  | p. 25 ✗ “-0.22” |  |

*Why e_t4_itt5_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_iv5_o4 — In Pooled, Treatment vs Control on Build Success Rate at Initial phase.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_iv5_o4 | main | Table 5, col Pooled IV, row Build Success Rate | IV initial phase |  |  |  |  |  |  |  | -5.14 | -5.14 | percent_change | percent | 6.1 |  |  |  |  |  | p. 25 ✗ “-5.14” |  |

*Why e_t4_iv5_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_did_st_o1 — In Pooled, Treatment vs Control on Pull Requests at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_st_o1 | main | Table 6, col DiD Short Term, row Pull Requests | Difference-in-differences short term |  |  |  |  |  |  |  | 2.16 | 2.16 | percent_change | percent | 2.45 |  |  |  |  |  | p. 27 ✗ “2.16” |  |

*Why e_t4_did_st_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_did_lt_o1 — In Pooled, Treatment vs Control on Pull Requests at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_lt_o1 | main | Table 6, col DiD Long Term, row Pull Requests | Difference-in-differences long term |  |  |  |  |  |  |  | 10.55*** | 10.55 | percent_change | percent | 3.35 |  |  | *** |  |  | p. 27 ✗ “10.55***” |  |

*Why e_t4_did_lt_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_st_o1 — In Pooled, Treatment vs Control on Pull Requests at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_st_o1 | main | Table 6, col WIV Short Term, row Pull Requests | Weighted IV short term |  |  |  |  |  |  |  | 32.39* | 32.39 | percent_change | percent | 18.39 |  |  | * |  |  | p. 27 ✗ “32.39*” |  |

*Why e_t4_wiv_st_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_lt_o1 — In Pooled, Treatment vs Control on Pull Requests at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_lt_o1 | main | Table 6, col WIV Long Term, row Pull Requests | Weighted IV long term |  |  |  |  |  |  |  | 31.51 | 31.51 | percent_change | percent | 22.17 |  |  |  |  |  | p. 27 ✗ “31.51” |  |

*Why e_t4_wiv_lt_o1 is the main estimate:* Only estimate for this estimand.

### e_t4_did_st_o2 — In Pooled, Treatment vs Control on Commits at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_st_o2 | main | Table 6, col DiD Short Term, row Commits | Difference-in-differences short term |  |  |  |  |  |  |  | 4.24* | 4.24 | percent_change | percent | 2.37 |  |  | * |  |  | p. 27 ✗ “4.24*” |  |

*Why e_t4_did_st_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_did_lt_o2 — In Pooled, Treatment vs Control on Commits at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_lt_o2 | main | Table 6, col DiD Long Term, row Commits | Difference-in-differences long term |  |  |  |  |  |  |  | 7.13** | 7.13 | percent_change | percent | 3.24 |  |  | ** |  |  | p. 27 ✗ “7.13**” |  |

*Why e_t4_did_lt_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_st_o2 — In Pooled, Treatment vs Control on Commits at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_st_o2 | main | Table 6, col WIV Short Term, row Commits | Weighted IV short term |  |  |  |  |  |  |  | 29.33 | 29.33 | percent_change | percent | 18.41 |  |  |  |  |  | p. 27 ✗ “29.33” |  |

*Why e_t4_wiv_st_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_lt_o2 — In Pooled, Treatment vs Control on Commits at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_lt_o2 | main | Table 6, col WIV Long Term, row Commits | Weighted IV long term |  |  |  |  |  |  |  | 14.83 | 14.83 | percent_change | percent | 19.41 |  |  |  |  |  | p. 27 ✗ “14.83” |  |

*Why e_t4_wiv_lt_o2 is the main estimate:* Only estimate for this estimand.

### e_t4_did_st_o3 — In Pooled, Treatment vs Control on Builds at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_st_o3 | main | Table 6, col DiD Short Term, row Builds | Difference-in-differences short term |  |  |  |  |  |  |  | 4.43* | 4.43 | percent_change | percent | 2.57 |  |  | * |  |  | p. 27 ✗ “4.43*” |  |

*Why e_t4_did_st_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_did_lt_o3 — In Pooled, Treatment vs Control on Builds at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_lt_o3 | main | Table 6, col DiD Long Term, row Builds | Difference-in-differences long term |  |  |  |  |  |  |  | 7.46** | 7.46 | percent_change | percent | 3.62 |  |  | ** |  |  | p. 27 ✗ “7.46**” |  |

*Why e_t4_did_lt_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_st_o3 — In Pooled, Treatment vs Control on Builds at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_st_o3 | main | Table 6, col WIV Short Term, row Builds | Weighted IV short term |  |  |  |  |  |  |  | 36.21 | 36.21 | percent_change | percent | 22.21 |  |  |  |  |  | p. 27 ✗ “36.21” |  |

*Why e_t4_wiv_st_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_lt_o3 — In Pooled, Treatment vs Control on Builds at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_lt_o3 | main | Table 6, col WIV Long Term, row Builds | Weighted IV long term |  |  |  |  |  |  |  | 19.55 | 19.55 | percent_change | percent | 23.58 |  |  |  |  |  | p. 27 ✗ “19.55” |  |

*Why e_t4_wiv_lt_o3 is the main estimate:* Only estimate for this estimand.

### e_t4_did_st_o4 — In Pooled, Treatment vs Control on Build Success Rate at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_st_o4 | main | Table 6, col DiD Short Term, row Build Success Rate | Difference-in-differences short term |  |  |  |  |  |  |  | -1.17 | -1.17 | percent_change | percent | 0.81 |  |  |  |  |  | p. 27 ✗ “-1.17” |  |

*Why e_t4_did_st_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_did_lt_o4 — In Pooled, Treatment vs Control on Build Success Rate at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_did_lt_o4 | main | Table 6, col DiD Long Term, row Build Success Rate | Difference-in-differences long term |  |  |  |  |  |  |  | -1.52 | -1.52 | percent_change | percent | 0.97 |  |  |  |  |  | p. 27 ✗ “-1.52” |  |

*Why e_t4_did_lt_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_st_o4 — In Pooled, Treatment vs Control on Build Success Rate at Short Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_st_o4 | main | Table 6, col WIV Short Term, row Build Success Rate | Weighted IV short term |  |  |  |  |  |  |  | -5.47 | -5.47 | percent_change | percent | 7.73 |  |  |  |  |  | p. 27 ✗ “-5.47” |  |

*Why e_t4_wiv_st_o4 is the main estimate:* Only estimate for this estimand.

### e_t4_wiv_lt_o4 — In Pooled, Treatment vs Control on Build Success Rate at Long Term.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t4_wiv_lt_o4 | main | Table 6, col WIV Long Term, row Build Success Rate | Weighted IV long term |  |  |  |  |  |  |  | 1.39 | 1.39 | percent_change | percent | 6.57 |  |  |  |  |  | p. 27 ✗ “1.39” |  |

*Why e_t4_wiv_lt_o4 is the main estimate:* Only estimate for this estimand.

### e_t5_wiv_o1 — In Accenture 1, Treatment vs Control on Pull Requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_wiv_o1 | main | Table 8, col Accenture #1, row Pull Requests | Weighted IV |  |  |  |  |  |  |  | -39.18 | -39.18 | percent_change | percent | 36.78 |  |  |  |  | developer level | p. 33 ✗ “-39.18” | p. 13 ✓ “we find a negative and statistically insignificant point estimate of -39.18% (SE: 36.78%) on the number of completed pull requests.” |

*Why e_t5_wiv_o1 is the main estimate:* Preferred estimate in text.

### e_t5_wiv_o2 — In Accenture 1, Treatment vs Control on Commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_wiv_o2 | main | Table 8, col Accenture #1, row Commits | Weighted IV |  |  |  |  |  |  |  | 43.04 | 43.04 | percent_change | percent | 38.8 |  |  |  |  | developer level | p. 33 ✗ “43.04” | p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically significant.” |

*Why e_t5_wiv_o2 is the main estimate:* Preferred estimate in text.

### e_t5_wiv_o3 — In Accenture 1, Treatment vs Control on Builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_wiv_o3 | main | Table 8, col Accenture #1, row Builds | Weighted IV |  |  |  |  |  |  |  | 12.33 | 12.33 | percent_change | percent | 53.6 |  |  |  |  | developer level | p. 33 ✗ “12.33” | p. 13 ✓ “The estimates on the number of commits 43.04% (SE: 38.80%) and builds 12.33% (SE: 53.60%) are both positive, though also not statistically significant.” |

*Why e_t5_wiv_o3 is the main estimate:* Preferred estimate in text.

### e_t5_wiv_o4 — In Accenture 1, Treatment vs Control on Build Success Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_t5_wiv_o4 | main | Table 8, col Accenture #1, row Build Success Rate | Weighted IV |  |  |  |  |  |  |  | -0.99 | -0.99 | percent_change | percent | 16.51 |  |  |  |  | developer level | p. 33 ✗ “-0.99” |  |

*Why e_t5_wiv_o4 is the main estimate:* Only estimate for this estimand.

### e_f6_o1_st — In Microsoft, Treatment vs Control on Pull Requests for Short Tenure.

*No estimate mapped.*

### e_f6_o1_lt — In Microsoft, Treatment vs Control on Pull Requests for Long Tenure.

*No estimate mapped.*

### e_f6_o1_jl — In Microsoft, Treatment vs Control on Pull Requests for Junior Level.

*No estimate mapped.*

### e_f6_o1_sl — In Microsoft, Treatment vs Control on Pull Requests for Senior Level.

*No estimate mapped.*

### e_f6_o1_lp — In Microsoft, Treatment vs Control on Pull Requests for Low Pre-Productivity.

*No estimate mapped.*

### e_f6_o1_hp — In Microsoft, Treatment vs Control on Pull Requests for High Pre-Productivity.

*No estimate mapped.*

### e_f6_o2_st — In Microsoft, Treatment vs Control on Commits for Short Tenure.

*No estimate mapped.*

### e_f6_o2_lt — In Microsoft, Treatment vs Control on Commits for Long Tenure.

*No estimate mapped.*

### e_f6_o2_jl — In Microsoft, Treatment vs Control on Commits for Junior Level.

*No estimate mapped.*

### e_f6_o2_sl — In Microsoft, Treatment vs Control on Commits for Senior Level.

*No estimate mapped.*

### e_f6_o2_lp — In Microsoft, Treatment vs Control on Commits for Low Pre-Productivity.

*No estimate mapped.*

### e_f6_o2_hp — In Microsoft, Treatment vs Control on Commits for High Pre-Productivity.

*No estimate mapped.*

### e_f6_o3_st — In Microsoft, Treatment vs Control on Builds for Short Tenure.

*No estimate mapped.*

### e_f6_o3_lt — In Microsoft, Treatment vs Control on Builds for Long Tenure.

*No estimate mapped.*

### e_f6_o3_jl — In Microsoft, Treatment vs Control on Builds for Junior Level.

*No estimate mapped.*

### e_f6_o3_sl — In Microsoft, Treatment vs Control on Builds for Senior Level.

*No estimate mapped.*

### e_f6_o3_lp — In Microsoft, Treatment vs Control on Builds for Low Pre-Productivity.

*No estimate mapped.*

### e_f6_o3_hp — In Microsoft, Treatment vs Control on Builds for High Pre-Productivity.

*No estimate mapped.*

### e_f6_o4_st — In Microsoft, Treatment vs Control on Build Success Rate for Short Tenure.

*No estimate mapped.*

### e_f6_o4_lt — In Microsoft, Treatment vs Control on Build Success Rate for Long Tenure.

*No estimate mapped.*

### e_f6_o4_jl — In Microsoft, Treatment vs Control on Build Success Rate for Junior Level.

*No estimate mapped.*

### e_f6_o4_sl — In Microsoft, Treatment vs Control on Build Success Rate for Senior Level.

*No estimate mapped.*

### e_f6_o4_lp — In Microsoft, Treatment vs Control on Build Success Rate for Low Pre-Productivity.

*No estimate mapped.*

### e_f6_o4_hp — In Microsoft, Treatment vs Control on Build Success Rate for High Pre-Productivity.

*No estimate mapped.*

### e_f7_o1_st — In Microsoft, Treatment vs Control on Pull Requests for Short Tenure.

*No estimate mapped.*

### e_f7_o1_lt — In Microsoft, Treatment vs Control on Pull Requests for Long Tenure.

*No estimate mapped.*

### e_f7_o1_jl — In Microsoft, Treatment vs Control on Pull Requests for Junior Level.

*No estimate mapped.*

### e_f7_o1_sl — In Microsoft, Treatment vs Control on Pull Requests for Senior Level.

*No estimate mapped.*

### e_f7_o1_lp — In Microsoft, Treatment vs Control on Pull Requests for Low Pre-Productivity.

*No estimate mapped.*

### e_f7_o1_hp — In Microsoft, Treatment vs Control on Pull Requests for High Pre-Productivity.

*No estimate mapped.*

### e_f7_o2_st — In Microsoft, Treatment vs Control on Commits for Short Tenure.

*No estimate mapped.*

### e_f7_o2_lt — In Microsoft, Treatment vs Control on Commits for Long Tenure.

*No estimate mapped.*

### e_f7_o2_jl — In Microsoft, Treatment vs Control on Commits for Junior Level.

*No estimate mapped.*

### e_f7_o2_sl — In Microsoft, Treatment vs Control on Commits for Senior Level.

*No estimate mapped.*

### e_f7_o2_lp — In Microsoft, Treatment vs Control on Commits for Low Pre-Productivity.

*No estimate mapped.*

### e_f7_o2_hp — In Microsoft, Treatment vs Control on Commits for High Pre-Productivity.

*No estimate mapped.*

### e_f7_o3_st — In Microsoft, Treatment vs Control on Builds for Short Tenure.

*No estimate mapped.*

### e_f7_o3_lt — In Microsoft, Treatment vs Control on Builds for Long Tenure.

*No estimate mapped.*

### e_f7_o3_jl — In Microsoft, Treatment vs Control on Builds for Junior Level.

*No estimate mapped.*

### e_f7_o3_sl — In Microsoft, Treatment vs Control on Builds for Senior Level.

*No estimate mapped.*

### e_f7_o3_lp — In Microsoft, Treatment vs Control on Builds for Low Pre-Productivity.

*No estimate mapped.*

### e_f7_o3_hp — In Microsoft, Treatment vs Control on Builds for High Pre-Productivity.

*No estimate mapped.*

### e_f7_o4_st — In Microsoft, Treatment vs Control on Build Success Rate for Short Tenure.

*No estimate mapped.*

### e_f7_o4_lt — In Microsoft, Treatment vs Control on Build Success Rate for Long Tenure.

*No estimate mapped.*

### e_f7_o4_jl — In Microsoft, Treatment vs Control on Build Success Rate for Junior Level.

*No estimate mapped.*

### e_f7_o4_sl — In Microsoft, Treatment vs Control on Build Success Rate for Senior Level.

*No estimate mapped.*

### e_f7_o4_lp — In Microsoft, Treatment vs Control on Build Success Rate for Low Pre-Productivity.

*No estimate mapped.*

### e_f7_o4_hp — In Microsoft, Treatment vs Control on Build Success Rate for High Pre-Productivity.

*No estimate mapped.*

### e_f10_o1_st — In Microsoft, Treatment vs Control on Pull Requests for Short Tenure.

*No estimate mapped.*

### e_f10_o1_lt — In Microsoft, Treatment vs Control on Pull Requests for Long Tenure.

*No estimate mapped.*

### e_f10_o1_jl — In Microsoft, Treatment vs Control on Pull Requests for Junior Level.

*No estimate mapped.*

### e_f10_o1_sl — In Microsoft, Treatment vs Control on Pull Requests for Senior Level.

*No estimate mapped.*

### e_f10_o1_lp — In Microsoft, Treatment vs Control on Pull Requests for Low Pre-Productivity.

*No estimate mapped.*

### e_f10_o1_hp — In Microsoft, Treatment vs Control on Pull Requests for High Pre-Productivity.

*No estimate mapped.*

### e_f10_o2_st — In Microsoft, Treatment vs Control on Commits for Short Tenure.

*No estimate mapped.*

### e_f10_o2_lt — In Microsoft, Treatment vs Control on Commits for Long Tenure.

*No estimate mapped.*

### e_f10_o2_jl — In Microsoft, Treatment vs Control on Commits for Junior Level.

*No estimate mapped.*

### e_f10_o2_sl — In Microsoft, Treatment vs Control on Commits for Senior Level.

*No estimate mapped.*

### e_f10_o2_lp — In Microsoft, Treatment vs Control on Commits for Low Pre-Productivity.

*No estimate mapped.*

### e_f10_o2_hp — In Microsoft, Treatment vs Control on Commits for High Pre-Productivity.

*No estimate mapped.*

### e_f10_o3_st — In Microsoft, Treatment vs Control on Builds for Short Tenure.

*No estimate mapped.*

### e_f10_o3_lt — In Microsoft, Treatment vs Control on Builds for Long Tenure.

*No estimate mapped.*

### e_f10_o3_jl — In Microsoft, Treatment vs Control on Builds for Junior Level.

*No estimate mapped.*

### e_f10_o3_sl — In Microsoft, Treatment vs Control on Builds for Senior Level.

*No estimate mapped.*

### e_f10_o3_lp — In Microsoft, Treatment vs Control on Builds for Low Pre-Productivity.

*No estimate mapped.*

### e_f10_o3_hp — In Microsoft, Treatment vs Control on Builds for High Pre-Productivity.

*No estimate mapped.*

### e_f10_o4_st — In Microsoft, Treatment vs Control on Build Success Rate for Short Tenure.

*No estimate mapped.*

### e_f10_o4_lt — In Microsoft, Treatment vs Control on Build Success Rate for Long Tenure.

*No estimate mapped.*

### e_f10_o4_jl — In Microsoft, Treatment vs Control on Build Success Rate for Junior Level.

*No estimate mapped.*

### e_f10_o4_sl — In Microsoft, Treatment vs Control on Build Success Rate for Senior Level.

*No estimate mapped.*

### e_f10_o4_lp — In Microsoft, Treatment vs Control on Build Success Rate for Low Pre-Productivity.

*No estimate mapped.*

### e_f10_o4_hp — In Microsoft, Treatment vs Control on Build Success Rate for High Pre-Productivity.

*No estimate mapped.*

### e_f12_o1_tq1 — In Microsoft, Treatment vs Control on Pull Requests for Tenure Q1.

*No estimate mapped.*

### e_f12_o1_tq2 — In Microsoft, Treatment vs Control on Pull Requests for Tenure Q2.

*No estimate mapped.*

### e_f12_o1_tq3 — In Microsoft, Treatment vs Control on Pull Requests for Tenure Q3.

*No estimate mapped.*

### e_f12_o1_tq4 — In Microsoft, Treatment vs Control on Pull Requests for Tenure Q4.

*No estimate mapped.*

### e_f12_o1_pq1 — In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q1.

*No estimate mapped.*

### e_f12_o1_pq2 — In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q2.

*No estimate mapped.*

### e_f12_o1_pq3 — In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q3.

*No estimate mapped.*

### e_f12_o1_pq4 — In Microsoft, Treatment vs Control on Pull Requests for Pre-Prod Q4.

*No estimate mapped.*

### e_f12_o2_tq1 — In Microsoft, Treatment vs Control on Commits for Tenure Q1.

*No estimate mapped.*

### e_f12_o2_tq2 — In Microsoft, Treatment vs Control on Commits for Tenure Q2.

*No estimate mapped.*

### e_f12_o2_tq3 — In Microsoft, Treatment vs Control on Commits for Tenure Q3.

*No estimate mapped.*

### e_f12_o2_tq4 — In Microsoft, Treatment vs Control on Commits for Tenure Q4.

*No estimate mapped.*

### e_f12_o2_pq1 — In Microsoft, Treatment vs Control on Commits for Pre-Prod Q1.

*No estimate mapped.*

### e_f12_o2_pq2 — In Microsoft, Treatment vs Control on Commits for Pre-Prod Q2.

*No estimate mapped.*

### e_f12_o2_pq3 — In Microsoft, Treatment vs Control on Commits for Pre-Prod Q3.

*No estimate mapped.*

### e_f12_o2_pq4 — In Microsoft, Treatment vs Control on Commits for Pre-Prod Q4.

*No estimate mapped.*

### e_f12_o3_tq1 — In Microsoft, Treatment vs Control on Builds for Tenure Q1.

*No estimate mapped.*

### e_f12_o3_tq2 — In Microsoft, Treatment vs Control on Builds for Tenure Q2.

*No estimate mapped.*

### e_f12_o3_tq3 — In Microsoft, Treatment vs Control on Builds for Tenure Q3.

*No estimate mapped.*

### e_f12_o3_tq4 — In Microsoft, Treatment vs Control on Builds for Tenure Q4.

*No estimate mapped.*

### e_f12_o3_pq1 — In Microsoft, Treatment vs Control on Builds for Pre-Prod Q1.

*No estimate mapped.*

### e_f12_o3_pq2 — In Microsoft, Treatment vs Control on Builds for Pre-Prod Q2.

*No estimate mapped.*

### e_f12_o3_pq3 — In Microsoft, Treatment vs Control on Builds for Pre-Prod Q3.

*No estimate mapped.*

### e_f12_o3_pq4 — In Microsoft, Treatment vs Control on Builds for Pre-Prod Q4.

*No estimate mapped.*

### e_f12_o4_tq1 — In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q1.

*No estimate mapped.*

### e_f12_o4_tq2 — In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q2.

*No estimate mapped.*

### e_f12_o4_tq3 — In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q3.

*No estimate mapped.*

### e_f12_o4_tq4 — In Microsoft, Treatment vs Control on Build Success Rate for Tenure Q4.

*No estimate mapped.*

### e_f12_o4_pq1 — In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q1.

*No estimate mapped.*

### e_f12_o4_pq2 — In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q2.

*No estimate mapped.*

### e_f12_o4_pq3 — In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q3.

*No estimate mapped.*

### e_f12_o4_pq4 — In Microsoft, Treatment vs Control on Build Success Rate for Pre-Prod Q4.

*No estimate mapped.*

### Estimands without a number

- e_f6_o1_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o1_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o1_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o1_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o1_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o1_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o2_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o2_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o2_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o2_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o2_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o2_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o3_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o3_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o3_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o3_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o3_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o3_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o4_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o4_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o4_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o4_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o4_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f6_o4_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o1_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o1_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o1_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o1_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o1_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o1_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o2_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o2_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o2_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o2_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o2_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o2_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o3_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o3_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o3_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o3_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o3_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o3_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o4_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o4_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o4_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o4_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o4_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f7_o4_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o1_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o1_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o1_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o1_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o1_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o1_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o2_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o2_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o2_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o2_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o2_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o2_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o3_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o3_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o3_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o3_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o3_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o3_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o4_st: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o4_lt: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o4_jl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o4_sl: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o4_lp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f10_o4_hp: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_tq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_tq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_tq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_tq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_pq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_pq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_pq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o1_pq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_tq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_tq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_tq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_tq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_pq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_pq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_pq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o2_pq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_tq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_tq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_tq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_tq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_pq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_pq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_pq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o3_pq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_tq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_tq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_tq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_tq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_pq1: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_pq2: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_pq3: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.
- e_f12_o4_pq4: Exhibit is a figure without printed numbers, and text does not provide exact point estimates.

### Effect estimates in the exhibits that belong to no estimand

- text, page 13: Combined Pooled effect including the first Accenture experiment for Pull Requests, Commits, and Builds

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 10 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 6 ✓) |
| period_start_year | 2022 (p. 5 ✓) |
| period_start_month | 1 |
| period_end_year | 2024 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 5120 (p. 5 ✓) |
| preregistered | "no" (p. 28 ✓) |
| incentivized | "not_stated" (p. 5 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper estimates effects from three field experiments and provides a precision-weighted pooled estimate across all three. The total sample size reflects the sum of the primary analysis samples in the three main experiments (1746 + 320 + 3054)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development experiment at Microsoft" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "First field experiment at Microsoft." |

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
| arm_description | "No initial access to Copilot" (p. 5 ✓) |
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
| sample_population | "developers primarily located in the United States" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to GitHub Copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Software development experiment at Accenture" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 30 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Second field experiment." |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "Accenture offices located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Southeast Asia"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "No initial access to Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Accenture offices located in Southeast Asia" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["Southeast Asia"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Access to Copilot with training" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Staggered rollout experiment at Anonymous Company" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 29 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Staggered rollout design." |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Anonymous Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers at an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["unspecified"] (p. 2 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Later access to Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Anonymous Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "developers at an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["unspecified"] (p. 2 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Earlier access to Copilot" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Pooled" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Precision-weighted pooled estimates across all three main experiments." |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Pooled Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States", "Southeast Asia", "unspecified"] (p. 5 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "No initial access to Copilot combined" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null (p. 12 ✓) |
| ai_measure | null (p. 12 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Pooled Treatment" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "software developers at Microsoft, Accenture, and an anonymous Fortune 100 electronics manufacturing company" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States", "Southeast Asia", "unspecified"] (p. 5 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Access to Copilot combined" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "First abandoned experiment at Accenture" |
| task_label | "programming" (p. 29 ✓) |
| soc_major_group | "15" (p. 29 ✓) |
| task_structure | "open_ended" (p. 30 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "First, early experiment that was abandoned." |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Accenture 1 Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 32 ✓) |
| sample_population | "Accenture offices located in Southeast Asia" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["Southeast Asia"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "No initial access to Copilot" (p. 32 ✓) |
| arm_notes | "Abandoned due to attrition." |
| ai_model | null (p. 32 ✓) |
| ai_role | "none" (p. 32 ✓) |
| is_agentic | null (p. 32 ✓) |
| ai_measure | null (p. 32 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Accenture 1 Treatment" |
| is_baseline | false |
| control_type | null (p. 32 ✓) |
| sample_population | "Accenture offices located in Southeast Asia" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 29 ✓) |
| sample_representativeness | "non_representative_sample" (p. 32 ✓) |
| countries | ["Southeast Asia"] (p. 32 ✓) |
| n_arm | null (p. 32 ✓) |
| arm_description | "Access to Copilot" (p. 32 ✓) |
| arm_notes | "Abandoned." |
| ai_model | "GitHub Copilot" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 32 ✓) |

## The assembled record and its checks

5 task(s), 10 arm(s), 157 result row(s) (43 reference-arm rows, 157 marked main). Quotes found: 443/443.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft DiD, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | main | ✓ |  |  |  | 7.63*** | 2.49 | *** | Table 3, col Microsoft DiD, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | main | ✓ |  |  |  | 27.38** | 12.88 | ** | Table 3, col Microsoft W-IV, row Pull Requests |
| T1 | C |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft DiD, row Commits |
| T1 | T1 | C | Commits | Full sample |  | main | ✓ |  |  |  | 7.03*** | 2.32 | *** | Table 3, col Microsoft DiD, row Commits |
| T1 | T1 | C | Commits | Full sample |  | main | ✓ |  |  |  | 18.32 | 11.25 |  | Table 3, col Microsoft W-IV, row Commits |
| T1 | C |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft DiD, row Builds |
| T1 | T1 | C | Builds | Full sample |  | main | ✓ |  |  |  | 7.11*** | 2.65 | *** | Table 3, col Microsoft DiD, row Builds |
| T1 | T1 | C | Builds | Full sample |  | main | ✓ |  |  |  | 23.19 | 14.2 |  | Table 3, col Microsoft W-IV, row Builds |
| T1 | C |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Microsoft DiD, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -0.65 | 0.79 |  | Table 3, col Microsoft DiD, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -1.34 | 4.23 |  | Table 3, col Microsoft W-IV, row Build Success Rate |
| T1 | T1 | C | Pull Requests | Full sample |  | main | ✓ |  |  |  | 6.81*** | 2.52 | *** | Table 9, col Microsoft DiD-P, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample |  | main | ✓ |  |  |  | 10.53 | 24.82 |  | Table 9, col Microsoft IV, row Pull Requests |
| T1 | T1 | C | Commits | Full sample |  | main | ✓ |  |  |  | 6.42*** | 2.46 | *** | Table 9, col Microsoft DiD-P, row Commits |
| T1 | T1 | C | Commits | Full sample |  | main | ✓ |  |  |  | 5.54 | 22.2 |  | Table 9, col Microsoft IV, row Commits |
| T1 | T1 | C | Builds | Full sample |  | main | ✓ |  |  |  | 7.25*** | 2.74 | *** | Table 9, col Microsoft DiD-P, row Builds |
| T1 | T1 | C | Builds | Full sample |  | main | ✓ |  |  |  | 5.87 | 27.25 |  | Table 9, col Microsoft IV, row Builds |
| T1 | T1 | C | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -0.66 | 0.78 |  | Table 9, col Microsoft DiD-P, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample |  | main | ✓ |  |  |  | 3.92 | 8.17 |  | Table 9, col Microsoft IV, row Build Success Rate |
| T1 | C |  | Approval Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ITT, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  |  |  | 3.78*** | 1.16 | *** | Table 4, col ITT, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  |  |  | 24.02** | 11.54 | ** | Table 4, col IV, row Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  |  |  | 9.88*** | 3.28 | *** | Table 4, col Weighted IV, row Approval Rate |
| T1 | C |  | Any Approver? | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ITT, row Any Approver? |
| T1 | T1 | C | Any Approver? | Full sample |  | main | ✓ |  |  |  | 4.01** | 1.92 | ** | Table 4, col ITT, row Any Approver? |
| T1 | T1 | C | Any Approver? | Full sample |  | main | ✓ |  |  |  | 17.83 | 13.7 |  | Table 4, col IV, row Any Approver? |
| T1 | T1 | C | Any Approver? | Full sample |  | main | ✓ |  |  |  | 6.87* | 4.08 | * | Table 4, col Weighted IV, row Any Approver? |
| T1 | C |  | # Comments Received | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ITT, row # Comments Received |
| T1 | T1 | C | # Comments Received | Full sample |  | main | ✓ |  |  |  | 11.98 | 9.93 |  | Table 4, col ITT, row # Comments Received |
| T1 | T1 | C | # Comments Received | Full sample |  | main | ✓ |  |  |  | 120.34 | 73.55 |  | Table 4, col IV, row # Comments Received |
| T1 | T1 | C | # Comments Received | Full sample |  | main | ✓ |  |  |  | 22.65 | 28.07 |  | Table 4, col Weighted IV, row # Comments Received |
| T1 | C |  | # Conflicts | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ITT, row # Conflicts |
| T1 | T1 | C | # Conflicts | Full sample |  | main | ✓ |  |  |  | -3.05 | 15.66 |  | Table 4, col ITT, row # Conflicts |
| T1 | T1 | C | # Conflicts | Full sample |  | main | ✓ |  |  |  | -126.81 | 110.03 |  | Table 4, col IV, row # Conflicts |
| T1 | T1 | C | # Conflicts | Full sample |  | main | ✓ |  |  |  | 7.52 | 50.16 |  | Table 4, col Weighted IV, row # Conflicts |
| T1 | C |  | # Conflicts Per File | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ITT, row # Conflicts Per File |
| T1 | T1 | C | # Conflicts Per File | Full sample |  | main | ✓ |  |  |  | 1.65 | 6.8 |  | Table 4, col ITT, row # Conflicts Per File |
| T1 | T1 | C | # Conflicts Per File | Full sample |  | main | ✓ |  |  |  | -31.40 | 44.92 |  | Table 4, col IV, row # Conflicts Per File |
| T1 | T1 | C | # Conflicts Per File | Full sample |  | main | ✓ |  |  |  | -9.50 | 23.92 |  | Table 4, col Weighted IV, row # Conflicts Per File |
| T1 | C |  | Hours To PR Completion | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col ITT, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | Full sample |  | main | ✓ |  |  |  | 8.74 | 8.05 |  | Table 4, col ITT, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | Full sample |  | main | ✓ |  |  |  | 58.77 | 55.03 |  | Table 4, col IV, row Hours To PR Completion |
| T1 | T1 | C | Hours To PR Completion | Full sample |  | main | ✓ |  |  |  | -7.02 | 25.27 |  | Table 4, col Weighted IV, row Hours To PR Completion |
| T1 | C |  | Pull Requests | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 3.91 | 3.83 |  | Table 5, col Microsoft ITT, row Pull Requests |
| T1 | T1 | C | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 22.19 | 22.02 |  | Table 5, col Microsoft IV, row Pull Requests |
| T1 | C |  | Commits | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Commits |
| T1 | T1 | C | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 3.20 | 3.4 |  | Table 5, col Microsoft ITT, row Commits |
| T1 | T1 | C | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 18.19 | 19.45 |  | Table 5, col Microsoft IV, row Commits |
| T1 | C |  | Builds | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Builds |
| T1 | T1 | C | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 5.09 | 4.22 |  | Table 5, col Microsoft ITT, row Builds |
| T1 | T1 | C | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 28.89 | 24.27 |  | Table 5, col Microsoft IV, row Builds |
| T1 | C |  | Build Success Rate | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | 0.33 | 1.38 |  | Table 5, col Microsoft ITT, row Build Success Rate |
| T1 | T1 | C | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | 1.81 | 7.65 |  | Table 5, col Microsoft IV, row Build Success Rate |
| T2 | T2 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture DiD, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 52.65*** | 9.46 | *** | Table 3, col Accenture DiD, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 17.94 | 18.72 |  | Table 3, col Accenture W-IV, row Pull Requests |
| T2 | T2 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture DiD, row Commits |
| T2 | T3 | T2 | Commits | Full sample |  | main | ✓ |  |  |  | 12.85 | 11.62 |  | Table 3, col Accenture DiD, row Commits |
| T2 | T3 | T2 | Commits | Full sample |  | main | ✓ |  |  |  | -4.48 | 21.88 |  | Table 3, col Accenture W-IV, row Commits |
| T2 | T2 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture DiD, row Builds |
| T2 | T3 | T2 | Builds | Full sample |  | main | ✓ |  |  |  | 39.66*** | 14.03 | *** | Table 3, col Accenture DiD, row Builds |
| T2 | T3 | T2 | Builds | Full sample |  | main | ✓ |  |  |  | 92.40*** | 26.78 | *** | Table 3, col Accenture W-IV, row Builds |
| T2 | T2 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Accenture DiD, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -20.72*** | 5.06 | *** | Table 3, col Accenture DiD, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -17.40** | 7.12 | ** | Table 3, col Accenture W-IV, row Build Success Rate |
| T2 | T3 | T2 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 22.54** | 9.35 | ** | Table 9, col Accenture DiD-P, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 15.97 | 21.26 |  | Table 9, col Accenture IV, row Pull Requests |
| T2 | T3 | T2 | Commits | Full sample |  | main | ✓ |  |  |  | -8.67 | 12.08 |  | Table 9, col Accenture DiD-P, row Commits |
| T2 | T3 | T2 | Commits | Full sample |  | main | ✓ |  |  |  | -3.60 | 22.19 |  | Table 9, col Accenture IV, row Commits |
| T2 | T3 | T2 | Builds | Full sample |  | main | ✓ |  |  |  | 13.70 | 12.1 |  | Table 9, col Accenture DiD-P, row Builds |
| T2 | T3 | T2 | Builds | Full sample |  | main | ✓ |  |  |  | 96.05*** | 28.05 | *** | Table 9, col Accenture IV, row Builds |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -19.59*** | 5.36 | *** | Table 9, col Accenture DiD-P, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -18.10* | 9.55 | * | Table 9, col Accenture IV, row Build Success Rate |
| T2 | T2 |  | Pull Requests | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 9.41 | 9.65 |  | Table 5, col Accenture ITT, row Pull Requests |
| T2 | T3 | T2 | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 18.65 | 18.96 |  | Table 5, col Accenture IV, row Pull Requests |
| T2 | T2 |  | Commits | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Commits |
| T2 | T3 | T2 | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 1.65 | 11.54 |  | Table 5, col Accenture ITT, row Commits |
| T2 | T3 | T2 | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 3.28 | 22.86 |  | Table 5, col Accenture IV, row Commits |
| T2 | T2 |  | Builds | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Builds |
| T2 | T3 | T2 | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 56.45*** | 13.79 | *** | Table 5, col Accenture ITT, row Builds |
| T2 | T3 | T2 | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 111.90*** | 27.77 | *** | Table 5, col Accenture IV, row Builds |
| T2 | T2 |  | Build Success Rate | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Accenture ITT, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | -9.73* | 5.73 | * | Table 5, col Accenture ITT, row Build Success Rate |
| T2 | T3 | T2 | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | -17.24* | 10.09 | * | Table 5, col Accenture IV, row Build Success Rate |
| T3 | T4 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Anon. Comp. DiD, row Pull Requests |
| T3 | T5 | T4 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 1.70 | 2.47 |  | Table 3, col Anon. Comp. DiD, row Pull Requests |
| T3 | T5 | T4 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 54.03 | 42.63 |  | Table 3, col Anon. Comp. W-IV, row Pull Requests |
| T3 | T5 | T4 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 2.77 | 2.35 |  | Table 9, col Anon. Comp. DiD-P, row Pull Requests |
| T3 | T5 | T4 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 54.03 | 42.63 |  | Table 9, col Anon. Comp. IV, row Pull Requests |
| T4 | T6 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled DiD, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 6.24*** | 1.72 | *** | Table 3, col Pooled DiD, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 26.08** | 10.3 | ** | Table 3, col Pooled W-IV, row Pull Requests |
| T4 | T6 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled DiD, row Commits |
| T4 | T7 | T6 | Commits | Full sample |  | main | ✓ |  |  |  | 7.25*** | 2.28 | *** | Table 3, col Pooled DiD, row Commits |
| T4 | T7 | T6 | Commits | Full sample |  | main | ✓ |  |  |  | 13.55 | 10.0 |  | Table 3, col Pooled W-IV, row Commits |
| T4 | T6 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled DiD, row Builds |
| T4 | T7 | T6 | Builds | Full sample |  | main | ✓ |  |  |  | 8.23*** | 2.6 | *** | Table 3, col Pooled DiD, row Builds |
| T4 | T7 | T6 | Builds | Full sample |  | main | ✓ |  |  |  | 38.38*** | 12.55 | *** | Table 3, col Pooled W-IV, row Builds |
| T4 | T6 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Pooled DiD, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -1.13 | 0.78 |  | Table 3, col Pooled DiD, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -5.53 | 3.64 |  | Table 3, col Pooled W-IV, row Build Success Rate |
| T4 | T7 | T6 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 5.23*** | 1.69 | *** | Table 9, col Pooled DiD-P, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample |  | main | ✓ |  |  |  | 18.73 | 15.1 |  | Table 9, col Pooled IV, row Pull Requests |
| T4 | T7 | T6 | Commits | Full sample |  | main | ✓ |  |  |  | 5.82** | 2.41 | ** | Table 9, col Pooled DiD-P, row Commits |
| T4 | T7 | T6 | Commits | Full sample |  | main | ✓ |  |  |  | 0.97 | 15.69 |  | Table 9, col Pooled IV, row Commits |
| T4 | T7 | T6 | Builds | Full sample |  | main | ✓ |  |  |  | 7.56*** | 2.67 | *** | Table 9, col Pooled DiD-P, row Builds |
| T4 | T7 | T6 | Builds | Full sample |  | main | ✓ |  |  |  | 49.66** | 19.55 | ** | Table 9, col Pooled IV, row Builds |
| T4 | T7 | T6 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -1.05 | 0.77 |  | Table 9, col Pooled DiD-P, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -5.39 | 6.21 |  | Table 9, col Pooled IV, row Build Success Rate |
| T4 | T6 |  | Pull Requests | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 4.66 | 3.56 |  | Table 5, col Pooled ITT, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample | Initial phase | main | ✓ |  |  |  | 20.16 | 14.37 |  | Table 5, col Pooled IV, row Pull Requests |
| T4 | T6 |  | Commits | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Commits |
| T4 | T7 | T6 | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 3.08 | 3.26 |  | Table 5, col Pooled ITT, row Commits |
| T4 | T7 | T6 | Commits | Full sample | Initial phase | main | ✓ |  |  |  | 11.93 | 14.81 |  | Table 5, col Pooled IV, row Commits |
| T4 | T6 |  | Builds | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Builds |
| T4 | T7 | T6 | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 9.49** | 4.04 | ** | Table 5, col Pooled ITT, row Builds |
| T4 | T7 | T6 | Builds | Full sample | Initial phase | main | ✓ |  |  |  | 64.84*** | 18.27 | *** | Table 5, col Pooled IV, row Builds |
| T4 | T6 |  | Build Success Rate | Full sample | Initial phase | reference | ✓ |  |  |  |  |  |  | Table 5, col Pooled ITT, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | -0.22 | 1.34 |  | Table 5, col Pooled ITT, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample | Initial phase | main | ✓ |  |  |  | -5.14 | 6.1 |  | Table 5, col Pooled IV, row Build Success Rate |
| T4 | T6 |  | Pull Requests | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Short Term, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample | Short Term | main | ✓ |  |  |  | 2.16 | 2.45 |  | Table 6, col DiD Short Term, row Pull Requests |
| T4 | T6 |  | Pull Requests | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Long Term, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample | Long Term | main | ✓ |  |  |  | 10.55*** | 3.35 | *** | Table 6, col DiD Long Term, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample | Short Term | main | ✓ |  |  |  | 32.39* | 18.39 | * | Table 6, col WIV Short Term, row Pull Requests |
| T4 | T7 | T6 | Pull Requests | Full sample | Long Term | main | ✓ |  |  |  | 31.51 | 22.17 |  | Table 6, col WIV Long Term, row Pull Requests |
| T4 | T6 |  | Commits | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Short Term, row Commits |
| T4 | T7 | T6 | Commits | Full sample | Short Term | main | ✓ |  |  |  | 4.24* | 2.37 | * | Table 6, col DiD Short Term, row Commits |
| T4 | T6 |  | Commits | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Long Term, row Commits |
| T4 | T7 | T6 | Commits | Full sample | Long Term | main | ✓ |  |  |  | 7.13** | 3.24 | ** | Table 6, col DiD Long Term, row Commits |
| T4 | T7 | T6 | Commits | Full sample | Short Term | main | ✓ |  |  |  | 29.33 | 18.41 |  | Table 6, col WIV Short Term, row Commits |
| T4 | T7 | T6 | Commits | Full sample | Long Term | main | ✓ |  |  |  | 14.83 | 19.41 |  | Table 6, col WIV Long Term, row Commits |
| T4 | T6 |  | Builds | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Short Term, row Builds |
| T4 | T7 | T6 | Builds | Full sample | Short Term | main | ✓ |  |  |  | 4.43* | 2.57 | * | Table 6, col DiD Short Term, row Builds |
| T4 | T6 |  | Builds | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Long Term, row Builds |
| T4 | T7 | T6 | Builds | Full sample | Long Term | main | ✓ |  |  |  | 7.46** | 3.62 | ** | Table 6, col DiD Long Term, row Builds |
| T4 | T7 | T6 | Builds | Full sample | Short Term | main | ✓ |  |  |  | 36.21 | 22.21 |  | Table 6, col WIV Short Term, row Builds |
| T4 | T7 | T6 | Builds | Full sample | Long Term | main | ✓ |  |  |  | 19.55 | 23.58 |  | Table 6, col WIV Long Term, row Builds |
| T4 | T6 |  | Build Success Rate | Full sample | Short Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Short Term, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample | Short Term | main | ✓ |  |  |  | -1.17 | 0.81 |  | Table 6, col DiD Short Term, row Build Success Rate |
| T4 | T6 |  | Build Success Rate | Full sample | Long Term | reference | ✓ |  |  |  |  |  |  | Table 6, col DiD Long Term, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample | Long Term | main | ✓ |  |  |  | -1.52 | 0.97 |  | Table 6, col DiD Long Term, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample | Short Term | main | ✓ |  |  |  | -5.47 | 7.73 |  | Table 6, col WIV Short Term, row Build Success Rate |
| T4 | T7 | T6 | Build Success Rate | Full sample | Long Term | main | ✓ |  |  |  | 1.39 | 6.57 |  | Table 6, col WIV Long Term, row Build Success Rate |
| T5 | T8 |  | Pull Requests | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | T9 | T8 | Pull Requests | Full sample |  | main | ✓ |  |  |  | -39.18 | 36.78 |  | Table 8, col Accenture #1, row Pull Requests |
| T5 | T8 |  | Commits | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Commits |
| T5 | T9 | T8 | Commits | Full sample |  | main | ✓ |  |  |  | 43.04 | 38.8 |  | Table 8, col Accenture #1, row Commits |
| T5 | T8 |  | Builds | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Builds |
| T5 | T9 | T8 | Builds | Full sample |  | main | ✓ |  |  |  | 12.33 | 53.6 |  | Table 8, col Accenture #1, row Builds |
| T5 | T8 |  | Build Success Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 8, col Accenture #1, row Build Success Rate |
| T5 | T9 | T8 | Build Success Rate | Full sample |  | main | ✓ |  |  |  | -0.99 | 16.51 |  | Table 8, col Accenture #1, row Build Success Rate |

### Checks: 72 failing, 117 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 5120 does not appear in its quote
- **fail** `tasks[0].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[5]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[11]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[12]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[13]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[14]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[15]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[16]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[17]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[18]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[19]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[22]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[23]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[26]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[27]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[30]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[31]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[34]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[35]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[38]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[39]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[42]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[43]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[46]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[49]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[52]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[55]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[5]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[11]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[12]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[13]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[14]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[15]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[16]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[17]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[18]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[19]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[22]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[25]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[28]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[1].results[31]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[3]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[2].results[4]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[2]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[5]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[8]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[11]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[12]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[13]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[14]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[15]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[16]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[17]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[18]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[19]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[22]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[25]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[28]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[31]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[36]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[37]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[42]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[43]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[48]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[49]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[54]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[3].results[55]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 2.49 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 12.88 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 2.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 11.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 2.65 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 14.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.79 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 4.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 2.52 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 24.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 2.46 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 22.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 2.74 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 27.25 is on the cited page but not in the quote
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
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 22.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 3.4 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 19.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 4.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 24.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 1.38 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 7.65 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 9.46 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].effect:se` number_on_page_not_in_quote: se = 18.72 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].effect:se` number_on_page_not_in_quote: se = 11.62 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 21.88 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 14.03 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 26.78 is on the cited page but not in the quote
- **warn** `tasks[1].results[10].effect:se` number_on_page_not_in_quote: se = 5.06 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 7.12 is on the cited page but not in the quote
- **warn** `tasks[1].results[12].effect:se` number_on_page_not_in_quote: se = 9.35 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 21.26 is on the cited page but not in the quote
- **warn** `tasks[1].results[14].effect:se` number_on_page_not_in_quote: se = 12.08 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 22.19 is on the cited page but not in the quote
- **warn** `tasks[1].results[16].effect:se` number_on_page_not_in_quote: se = 12.1 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = 28.05 is on the cited page but not in the quote
- **warn** `tasks[1].results[18].effect:se` number_on_page_not_in_quote: se = 5.36 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:se` number_on_page_not_in_quote: se = 9.55 is on the cited page but not in the quote
- **warn** `tasks[1].results[21].effect:se` number_on_page_not_in_quote: se = 9.65 is on the cited page but not in the quote
- **warn** `tasks[1].results[22].effect:se` number_on_page_not_in_quote: se = 18.96 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 10 of 10; outcomes 10 of 10
- estimands: 68 in both runs, 150 only here, 2 only in r2
- estimates: 35 stable, 56 with a differing field, 23 without a counterpart in r2, 2 extra in r2 (47 matched by their cell under another estimand)
- design cells equal: study 11/12, tasks 20/20, arms 70/80

Disagreements:

- `study.focus_topic`: the runs give ('inequality', 'productivity') and ('productivity',)
- `tasks[0].arms[0].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[0].arms[1].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[0].results[1]`: estimate e_t1_did_o1: run r2 gives role=supporting
- `tasks[0].results[4]`: estimate e_t1_did_o2: run r2 gives role=supporting
- `tasks[0].results[7]`: estimate e_t1_did_o3: run r2 gives role=supporting
- `tasks[0].results[10]`: estimate e_t1_did_o4: run r2 gives role=supporting
- `tasks[0].results[12]`: estimate e_t1_didp_o1: run r2 gives role=robustness
- `tasks[0].results[13]`: estimate e_t1_iv_o1: run r2 gives role=robustness
- `tasks[0].results[14]`: estimate e_t1_didp_o2: run r2 gives role=robustness
- `tasks[0].results[15]`: estimate e_t1_iv_o2: run r2 gives role=robustness
- `tasks[0].results[16]`: estimate e_t1_didp_o3: run r2 gives role=robustness
- `tasks[0].results[17]`: estimate e_t1_iv_o3: run r2 gives role=robustness
- `tasks[0].results[18]`: estimate e_t1_didp_o4: run r2 gives role=robustness
- `tasks[0].results[19]`: estimate e_t1_iv_o4: run r2 gives role=robustness
- `tasks[0].results[21]`: estimate e_t1_itt_o5: run r2 gives mean_ref=0.6, sd_ref=0.17
- `tasks[0].results[22]`: estimate e_t1_iv_o5: run r2 gives mean_ref=0.6, sd_ref=0.17, role=robustness
- `tasks[0].results[23]`: estimate e_t1_wiv_o5: run r2 gives mean_ref=0.6, sd_ref=0.17
- `tasks[0].results[25]`: estimate e_t1_itt_o6: run r2 gives mean_ref=0.37, sd_ref=0.48
- `tasks[0].results[26]`: estimate e_t1_iv_o6: run r2 gives mean_ref=0.37, sd_ref=0.48, role=robustness
- `tasks[0].results[27]`: estimate e_t1_wiv_o6: run r2 gives mean_ref=0.37, sd_ref=0.48
- `tasks[0].results[29]`: estimate e_t1_itt_o7: run r2 gives mean_ref=0.92, sd_ref=2.13
- `tasks[0].results[30]`: estimate e_t1_iv_o7: run r2 gives mean_ref=0.92, sd_ref=2.13, role=robustness
- `tasks[0].results[31]`: estimate e_t1_wiv_o7: run r2 gives mean_ref=0.92, sd_ref=2.13
- `tasks[0].results[33]`: estimate e_t1_itt_o8: run r2 gives mean_ref=0.02, sd_ref=0.07
- `tasks[0].results[34]`: estimate e_t1_iv_o8: run r2 gives mean_ref=0.02, sd_ref=0.07, role=robustness
- `tasks[0].results[37]`: estimate e_t1_itt_o9: run r2 gives mean_ref=0.01, sd_ref=0.04
- `tasks[0].results[38]`: estimate e_t1_iv_o9: run r2 gives mean_ref=0.01, sd_ref=0.04, role=robustness
- `tasks[0].results[41]`: estimate e_t1_itt_o10: run r2 gives mean_ref=21.84, sd_ref=48.55
- `tasks[0].results[42]`: estimate e_t1_iv_o10: run r2 gives mean_ref=21.84, sd_ref=48.55, role=robustness
- `tasks[0].results[43]`: estimate e_t1_wiv_o10: run r2 gives mean_ref=21.84, sd_ref=48.55
- `tasks[1].arms[0].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[1].arms[1].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[1].results[1]`: estimate e_t2_did_o1: run r2 gives role=supporting
- `tasks[1].results[4]`: estimate e_t2_did_o2: run r2 gives role=supporting
- `tasks[1].results[7]`: estimate e_t2_did_o3: run r2 gives role=supporting
- `tasks[1].results[10]`: estimate e_t2_did_o4: run r2 gives role=supporting
- `tasks[1].results[12]`: estimate e_t2_didp_o1: run r2 gives role=robustness
- `tasks[1].results[13]`: estimate e_t2_iv_o1: run r2 gives role=robustness
- `tasks[1].results[14]`: estimate e_t2_didp_o2: run r2 gives role=robustness
- `tasks[1].results[15]`: estimate e_t2_iv_o2: run r2 gives role=robustness
- `tasks[1].results[16]`: estimate e_t2_didp_o3: run r2 gives role=robustness
- `tasks[1].results[17]`: estimate e_t2_iv_o3: run r2 gives role=robustness
- `tasks[1].results[18]`: estimate e_t2_didp_o4: run r2 gives role=robustness
- `tasks[1].results[19]`: estimate e_t2_iv_o4: run r2 gives role=robustness
- `tasks[2].arms[0].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[2].arms[1].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[2].results[1]`: estimate e_t3_did_o1: run r2 gives role=supporting
- `tasks[2].results[3]`: estimate e_t3_didp_o1: run r2 gives role=robustness
- `tasks[2].results[4]`: estimate e_t3_iv_o1: run r2 gives role=robustness
- `tasks[3].arms[0].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[3].arms[1].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[3].results[1]`: estimate e_t4_did_o1: run r2 gives role=supporting
- `tasks[3].results[4]`: estimate e_t4_did_o2: run r2 gives role=supporting
- `tasks[3].results[7]`: estimate e_t4_did_o3: run r2 gives role=supporting
- `tasks[3].results[10]`: estimate e_t4_did_o4: run r2 gives role=supporting
- `tasks[3].results[12]`: estimate e_t4_didp_o1: run r2 gives role=robustness
- `tasks[3].results[13]`: estimate e_t4_iv_o1: run r2 gives role=robustness
- `tasks[3].results[14]`: estimate e_t4_didp_o2: run r2 gives role=robustness
- `tasks[3].results[15]`: estimate e_t4_iv_o2: run r2 gives role=robustness
- `tasks[3].results[16]`: estimate e_t4_didp_o3: run r2 gives role=robustness
- `tasks[3].results[17]`: estimate e_t4_iv_o3: run r2 gives role=robustness
- `tasks[3].results[18]`: estimate e_t4_didp_o4: run r2 gives role=robustness
- `tasks[3].results[19]`: estimate e_t4_iv_o4: run r2 gives role=robustness
- `tasks[4].arms[0].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[4].arms[1].sample_expertise`: the runs give 'expert' and 'mixed'
- `tasks[4].results[1]`: estimate e_t5_wiv_o1: run r2 gives n_obs=204
