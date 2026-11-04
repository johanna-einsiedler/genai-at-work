# Split extraction, a trial — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Four passes run 2026-11-04 05:30 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 70,054 input and 59,247 output tokens, about $0.85. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft experiment | Software development tasks performed by developers at Microsoft, tracked via GitHub. | Software developers at Microsoft | p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” |
| T2 | Accenture experiment | Software development tasks performed by developers at Accenture, tracked via GitHub. | Software developers at Accenture | p. 3 ✓ “The Accenture experiment started in July 2022 and included 311 developers.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (Microsoft) | No access to GitHub Copilot (initially) | Software developers at Microsoft |  |  | p. 6 ✓ “Control group participants did not receive any communication as part of the study.” |
| T1 | T1 |  |  | Treated group (Microsoft) | Opportunity to sign up for GitHub Copilot | Software developers at Microsoft |  |  | p. 6 ✓ “Participants in the treated group were informed via email about the opportunity to sign up for GitHub Copilot.” |
| T2 | T2 | yes | no_ai_concurrent | Control group (Accenture) | No access to GitHub Copilot | Software developers at Accenture |  |  | p. 8 ✗ “Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were granted access to GitHub Copilot.” |
| T3 | T2 |  |  | Treated group (Accenture) | Eligible to sign up for GitHub Copilot and attended a training session | Software developers at Accenture |  |  | p. 8 ✓ “Treatment group participants were informed over email that they were eligible to sign up for GitHub Copilot. They also participated in a training session” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_pr | Total number of pull requests | pull requests | up | performance | output_count | productivity_time | worker | tracked through version control software | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| out_builds | Number of successful builds | builds | up | performance | output_count | productivity_time | worker | tracked through version control software | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| out_loc | Number of lines of code changed | lines of code | up | performance | output_count | productivity_time | worker | tracked through version control software | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| out_commits | Number of tracked code changes (commits) | commits | neutral | performance | output_count | productivity_time | worker | tracked through version control software | p. 10 ✓ “Through the developers’ GitHub activity, we can observe all the variables that are part of this workflow, i.e., the number of tracked code changes of individual developers (commits)” |
| out_adoption | Cumulative adoption of Copilot | share of developers | up | behaviour |  | adoption_usage | worker | observed via telemetry | p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_pr | T1 | T1 vs C | out_pr | full sample |  | ai_vs_no_ai | tot | Table 3 | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample | p. 11 ✓ “In Table 3, we show results from three different specifications that each aim to analyze the impact of Copilot access on Microsoft developers.” |
| est_ms_builds | T1 | T1 vs C | out_builds | full sample |  | ai_vs_no_ai | tot | Table 3 | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample | p. 11 ✓ “In Table 3, we show results from three different specifications that each aim to analyze the impact of Copilot access on Microsoft developers.” |
| est_ms_loc | T1 | T1 vs C | out_loc | full sample |  | ai_vs_no_ai | tot | Table 3 | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample | p. 11 ✓ “In Table 3, we show results from three different specifications that each aim to analyze the impact of Copilot access on Microsoft developers.” |
| est_ms_pr_pre | T1 | T1 vs C | out_pr | full sample | pre-experiment phase | ai_vs_no_ai | itt | Table 2 | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample, at pre-experiment phase | p. 7 ✓ “Table 2 presents a balance table for the three outcome variables we analyze in the study for the pretreatment period.” |
| est_ms_builds_pre | T1 | T1 vs C | out_builds | full sample | pre-experiment phase | ai_vs_no_ai | itt | Table 2 | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample, at pre-experiment phase | p. 7 ✓ “Table 2 presents a balance table for the three outcome variables we analyze in the study for the pretreatment period.” |
| est_ms_loc_pre | T1 | T1 vs C | out_loc | full sample | pre-experiment phase | ai_vs_no_ai | itt | Table 2 | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample, at pre-experiment phase | p. 7 ✓ “Table 2 presents a balance table for the three outcome variables we analyze in the study for the pretreatment period.” |
| est_ms_adoption | T1 | T1 vs C | out_adoption | full sample | over the course of the experiment | ai_vs_no_ai | itt | Figure 1 | In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Cumulative adoption of Copilot, for full sample, at over the course of the experiment | p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot. [...] The initial compliance in the control group was not perfect, with 1.2% of individuals in the control group adopting Copilot.” |
| est_acc_pr | T2 | T3 vs T2 | out_pr | full sample |  | ai_vs_no_ai | tot | Table 4 | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, for full sample | p. 12 ✓ “Table 4 summarizes our estimates of the effect of GitHub Copilot on the productivity of software developers at Accenture.” |
| est_acc_builds | T2 | T3 vs T2 | out_builds | full sample |  | ai_vs_no_ai | tot | Table 4 | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of successful builds, for full sample | p. 12 ✓ “Table 4 summarizes our estimates of the effect of GitHub Copilot on the productivity of software developers at Accenture.” |
| est_acc_commits | T2 | T3 vs T2 | out_commits | full sample |  | ai_vs_no_ai | tot | Table 4 | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of tracked code changes (commits), for full sample | p. 12 ✓ “Table 4 summarizes our estimates of the effect of GitHub Copilot on the productivity of software developers at Accenture.” |
| est_acc_pr_pre | T2 | T3 vs T2 | out_pr | full sample | pre-experiment phase | ai_vs_no_ai | itt | Table 2 | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, for full sample, at pre-experiment phase | p. 9 ✓ “As for the Microsoft experiment, Table 2 presents a balance table for pretreatment outcomes for the three variables we analyze in the Accenture experiment.” |
| est_acc_builds_pre | T2 | T3 vs T2 | out_builds | full sample | pre-experiment phase | ai_vs_no_ai | itt | Table 2 | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of successful builds, for full sample, at pre-experiment phase | p. 9 ✓ “As for the Microsoft experiment, Table 2 presents a balance table for pretreatment outcomes for the three variables we analyze in the Accenture experiment.” |
| est_acc_commits_pre | T2 | T3 vs T2 | out_commits | full sample | pre-experiment phase | ai_vs_no_ai | itt | Table 2 | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of tracked code changes (commits), for full sample, at pre-experiment phase | p. 9 ✓ “By contrast to the Microsoft experiment, we reject the null of no pretreatment difference in the number of commits” |
| est_acc_adoption | T2 | T3 vs T2 | out_adoption | full sample | over the course of the experiment | ai_vs_no_ai | itt | Figure 2 | In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Cumulative adoption of Copilot, for full sample, at over the course of the experiment | p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment. Moreover, in this experiment, there was perfect compliance for the control group” |

## b. The exhibits as printed

### Table 1 (p. 5) — Summary statistics. The table presents summary statistics for our outcome variables as well as (varying only at the developer level and not across time) a dummy for whether the developer was assigned to be allowed access to Copilot (“Treatment”) and whether by the final week in our data the developer had used Copilot at least once (“Adoption By Last Period”).

Cells found on the page: 0/0 (empty).



*Notes:* Note that our sample includes post-experimental periods for Panel A, and hence developers who are not treated may have adopted Copilot by the last period.

### Table 2 (p. 8) — Treatment/control balance table for pre-experiment outcomes. The table presents the mean values of our primary outcome variables during the pre-experiment phase, separately for both treatment and control groups.

Cells found on the page: 0/0 (empty).



*Notes:* Additionally, it includes the P-value from the t-test assessing the mean difference between treatment and control. To the extent that the randomization was successful, we would expect to not reject the null of a zero difference between treatment and control in any row.

### Table 3 (p. 11) — Impact of Copilot on productivity in the Microsoft experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures (one per row.)

Cells found on the page: 0/0 (empty).



*Notes:* All estimates are expressed as percentages of the pre-treatment mean, and parentheses refer to standard errors clustered at the developer level. The first column (“IV1”) gives results from a linear regression of the outcome on a dummy for Copilot usage and time fixed effects; the usage dummy has been instrumented by a dummy indicating assignment to the treatment group. The second column (“IV2”) supplements pre-experimental data, adds developer fixed effects, and instruments with a dummy that turns on for developers in the treatment group only after the start of the experiment. Finally, the third column (“SLATE”) is like “IV2” except that we interact the previous instrument with predicted ‘compliance,’ i.e., predicted differences in uptake between control and treatment groups. Effectively, the SLATE specification weights periods with large differences in uptake more heavily than other periods. * 10%, ** 5%, *** 1%.

### Table 4 (p. 12) — Impact of Copilot on productivity in the Accenture experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures (one per row.)

Cells found on the page: 0/0 (empty).



*Notes:* All estimates are expressed as percentages of the pre-treatment mean, and parentheses refer to standard errors clustered at the developer level. The first column (“IV1”) gives results from a linear regression of the outcome on a dummy for Copilot usage and time fixed effects; the usage dummy has been instrumented by a dummy indicating assignment to the treatment group. The second column (“IV2”) supplements pre-experimental data, adds developer fixed effects, and instruments with a dummy that turns on for developers in the treatment group only after the start of the experiment. Finally, the third sixth column (“SLATE”) is like “IV2” except that we interact the previous instrument with predicted compliance. * 10%, ** 5%, *** 1%.

### Figure 1 (p. 7) — Cumulative adoption of copilot for Microsoft experiment. This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.

Graph showing the cumulative rate of adoption over time in the Microsoft experiment.

### Figure 2 (p. 9) — Cumulative adoption of Copilot for Accenture experiment. This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control over the course of the experiment.

Graph showing the cumulative adoption rate over time in the Accenture experiment.

### Figure A1 (p. 15) — Screenshot of the e-mail sent to participants in the Microsoft experiment.

Screenshot of an email.

### Numbers stated in the text

- p. 2 ✓ “These experiments randomly assigned access to Copilot (a coding assistant developed by GitHub in collaboration with OpenAI) to about two thousand software developers.” — Total sample size across both experiments
- p. 3 ✓ “The Microsoft experiment started in September 2022 and included 1,663 developers.” — Sample size for the Microsoft experiment
- p. 3 ✓ “The Accenture experiment started in July 2022 and included 311 developers.” — Sample size for the Accenture experiment
- p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” — Effect of Copilot adoption on pull requests per week
- p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” — Initial sample size and treatment assignment rate for the Microsoft experiment
- p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot.” — Initial adoption rate in the treated group at Microsoft
- p. 6 ✓ “These additional emails increased the take-up rate to 35% within two weeks of being sent.” — Take-up rate after email reminders at Microsoft
- p. 6 ✓ “The initial compliance in the control group was not perfect, with 1.2% of individuals in the control group adopting Copilot.” — Control group non-compliance adoption rate at Microsoft
- p. 7 ✓ “By September 2023, adoption in the control group had reached a similar level (50%) as in the treated group (65%).” — Long-term adoption rates in control and treated groups at Microsoft
- p. 8 ✓ “Randomization occurred at the developer level with 60% of developers assigned to the treatment group.” — Treatment assignment rate for the Accenture experiment
- p. 8 ✓ “We drop developers if their data is always missing (54 participants who do not actively participate in software development) and those who left the company (4 participants), leaving us with a sample of 311 developers.” — Sample attrition and final sample size for the Accenture experiment
- p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment.” — Adoption rate in the treated group at Accenture
- p. 11 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” — Effect on total pull requests at Microsoft
- p. 11 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” — Effect on lines of code changed at Microsoft
- p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” — Effect on pull requests using IV1 and IV2 specifications at Accenture
- p. 13 ✓ “As for the Microsoft experiment, the SLATE specification2 increases precision by focusing on periods in which the instrument is maximally predictive of Copilot adoption; hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” — Effect on pull requests using SLATE specification at Accenture
- p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2)” — Effect on commits using IV1 specification at Accenture
- p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” — Effect on builds at Accenture
- p. 13 ✓ “While these effects seem large, they are still quite imprecisely estimated, with standard errors as large as 28% of the pretreatment mean.” — Standard errors for the effect on builds at Accenture

## c. The estimates mapped to the estimands

### est_ms_pr — In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_pr_iv1 | robustness | Table 3, col IV1, row Total number of pull requests | IV regression of outcome on Copilot usage, instrumented by treatment assignment, with time fixed effects |  |  |  |  |  |  |  | 18.00* | 18.0 | percent_change | percent | 9.99 |  |  | * |  | developer | p. 11 ✗ “Total number of pull requests 18.00* (9.99) 12.92** (5.37) 21.83** (10.98)” |  |
| est_ms_pr_iv2 | supporting | Table 3, col IV2, row Total number of pull requests | IV regression using pre-experimental data, developer fixed effects, instrumenting usage with post-start treatment assignment |  |  |  |  |  |  |  | 12.92** | 12.92 | percent_change | percent | 5.37 |  |  | ** |  | developer | p. 11 ✗ “Total number of pull requests 18.00* (9.99) 12.92** (5.37) 21.83** (10.98)” | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |
| est_ms_pr_slate | main | Table 3, col SLATE, row Total number of pull requests | Weighted IV regression (SLATE) using pre-experimental data, developer fixed effects, interacting instrument with predicted compliance |  |  |  |  |  |  |  | 21.83** | 21.83 | percent_change | percent | 10.98 |  |  | ** |  | developer | p. 11 ✗ “Total number of pull requests 18.00* (9.99) 12.92** (5.37) 21.83** (10.98)” | p. 11 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |

*Why est_ms_pr_slate is the main estimate:* Highlighted by the authors as their preferred, better-identified specification utilizing compliance weighting.

### est_ms_builds — In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_builds_iv1 | robustness | Table 3, col IV1, row Number of successful builds | IV regression of outcome on Copilot usage, instrumented by treatment assignment, with time fixed effects |  |  |  |  |  |  |  | 12.95 | 12.95 | percent_change | percent | 10.32 |  |  |  |  | developer | p. 11 ✗ “Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79)” |  |
| est_ms_builds_iv2 | supporting | Table 3, col IV2, row Number of successful builds | IV regression using pre-experimental data, developer fixed effects, instrumenting usage with post-start treatment assignment |  |  |  |  |  |  |  | 9.38 | 9.38 | percent_change | percent | 8.0 |  |  |  |  | developer | p. 11 ✗ “Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79)” |  |
| est_ms_builds_slate | main | Table 3, col SLATE, row Number of successful builds | Weighted IV regression (SLATE) using pre-experimental data, developer fixed effects, interacting instrument with predicted compliance |  |  |  |  |  |  |  | 20.30 | 20.3 | percent_change | percent | 13.79 |  |  |  |  | developer | p. 11 ✗ “Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79)” | p. 11 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |

*Why est_ms_builds_slate is the main estimate:* Highlighted by the authors as their preferred specification utilizing compliance weighting.

### est_ms_loc — In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_loc_iv1 | robustness | Table 3, col IV1, row Number of lines of code changed | IV regression of outcome on Copilot usage, instrumented by treatment assignment, with time fixed effects |  |  |  |  |  |  |  | 11.83 | 11.83 | percent_change | percent | 11.08 |  |  |  |  | developer | p. 11 ✗ “Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43)” |  |
| est_ms_loc_iv2 | supporting | Table 3, col IV2, row Number of lines of code changed | IV regression using pre-experimental data, developer fixed effects, instrumenting usage with post-start treatment assignment |  |  |  |  |  |  |  | 11.23 | 11.23 | percent_change | percent | 9.95 |  |  |  |  | developer | p. 11 ✗ “Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43)” |  |
| est_ms_loc_slate | main | Table 3, col SLATE, row Number of lines of code changed | Weighted IV regression (SLATE) using pre-experimental data, developer fixed effects, interacting instrument with predicted compliance |  |  |  |  |  |  |  | 11.21 | 11.21 | percent_change | percent | 13.43 |  |  |  |  | developer | p. 11 ✗ “Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43)” | p. 11 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |

*Why est_ms_loc_slate is the main estimate:* Highlighted by the authors as their preferred specification utilizing compliance weighting.

### est_ms_pr_pre — In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample, at pre-experiment phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_pr_pre | main | Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests | T-test of mean differences between treatment and control in pre-experiment phase |  | 4.08 |  |  | 4.33 |  |  |  |  |  |  |  |  | 0.485 |  |  |  | p. 6 ✓ “total number of pull requests” |  |

*Why est_ms_pr_pre is the main estimate:* Only estimate reported for the pre-experiment outcome balance test.

### est_ms_builds_pre — In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample, at pre-experiment phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_builds_pre | main | Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds | T-test of mean differences between treatment and control in pre-experiment phase |  | 4.02 |  |  | 3.99 |  |  |  |  |  |  |  |  | 0.923 |  |  |  | p. 6 ✓ “number of successful builds” |  |

*Why est_ms_builds_pre is the main estimate:* Only estimate reported for the pre-experiment outcome balance test.

### est_ms_loc_pre — In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample, at pre-experiment phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_loc_pre | main | Table 2, col Control Mean, Treated Mean, P-Value, row Number of lines of code changed | T-test of mean differences between treatment and control in pre-experiment phase |  | 45.92 |  |  | 47.16 |  |  |  |  |  |  |  |  | 0.301 |  |  |  | p. 6 ✓ “number of lines of code changed” |  |

*Why est_ms_loc_pre is the main estimate:* Only estimate reported for the pre-experiment outcome balance test.

### est_ms_adoption — In Microsoft experiment, Treated group (Microsoft) versus Control group (Microsoft) on Cumulative adoption of Copilot, for full sample, at over the course of the experiment

*No estimate mapped.*

### est_acc_pr — In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_pr_iv1 | supporting | Table 4, col IV1, row Total number of pull requests | IV regression of outcome on Copilot usage, instrumented by treatment assignment, with time fixed effects |  |  |  |  |  |  |  | 7.75 | 7.75 | percent_change | percent | 6.29 |  |  |  |  | developer | p. 12 ✗ “Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06)” | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |
| est_acc_pr_iv2 | supporting | Table 4, col IV2, row Total number of pull requests | IV regression using pre-experimental data, developer fixed effects, instrumenting usage with post-start treatment assignment |  |  |  |  |  |  |  | 7.51 | 7.51 | percent_change | percent | 6.26 |  |  |  |  | developer | p. 12 ✗ “Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06)” | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |
| est_acc_pr_slate | main | Table 4, col SLATE, row Total number of pull requests | Weighted IV regression (SLATE) using pre-experimental data, developer fixed effects, interacting instrument with predicted compliance |  |  |  |  |  |  |  | 8.69** | 8.69 | percent_change | percent | 4.06 |  |  | ** |  | developer | p. 12 ✗ “Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06)” | p. 13 ✓ “As for the Microsoft experiment, the SLATE specification2 increases precision by focusing on periods in which the instrument is maximally predictive of Copilot adoption; hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” |

*Why est_acc_pr_slate is the main estimate:* Highlighted by the authors as their preferred specification utilizing compliance weighting to boost precision.

### est_acc_builds — In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of successful builds, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_builds_iv1 | robustness | Table 4, col IV1, row Number of successful builds | IV regression of outcome on Copilot usage, instrumented by treatment assignment, with time fixed effects |  |  |  |  |  |  |  | 107.03*** | 107.03 | percent_change | percent | 39.51 |  |  | *** |  | developer | p. 12 ✗ “Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47)” | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |
| est_acc_builds_iv2 | supporting | Table 4, col IV2, row Number of successful builds | IV regression using pre-experimental data, developer fixed effects, instrumenting usage with post-start treatment assignment |  |  |  |  |  |  |  | 84.81*** | 84.81 | percent_change | percent | 31.79 |  |  | *** |  | developer | p. 12 ✗ “Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47)” | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |
| est_acc_builds_slate | main | Table 4, col SLATE, row Number of successful builds | Weighted IV regression (SLATE) using pre-experimental data, developer fixed effects, interacting instrument with predicted compliance |  |  |  |  |  |  |  | 88.08*** | 88.08 | percent_change | percent | 28.47 |  |  | *** |  | developer | p. 12 ✗ “Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47)” | p. 13 ✓ “While these effects seem large, they are still quite imprecisely estimated, with standard errors as large as 28% of the pretreatment mean.” |

*Why est_acc_builds_slate is the main estimate:* Highlighted by the authors as their preferred specification utilizing compliance weighting to analyze builds.

### est_acc_commits — In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of tracked code changes (commits), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_commits_iv1 | robustness | Table 4, col IV1, row Number of commits | IV regression of outcome on Copilot usage, instrumented by treatment assignment, with time fixed effects |  |  |  |  |  |  |  | 51.52*** | 51.52 | percent_change | percent | 19.89 |  |  | *** |  | developer | p. 12 ✗ “Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53)” | p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2)” |
| est_acc_commits_iv2 | supporting | Table 4, col IV2, row Number of commits | IV regression using pre-experimental data, developer fixed effects, instrumenting usage with post-start treatment assignment |  |  |  |  |  |  |  | 5.28 | 5.28 | percent_change | percent | 15.82 |  |  |  |  | developer | p. 12 ✗ “Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53)” |  |
| est_acc_commits_slate | main | Table 4, col SLATE, row Number of commits | Weighted IV regression (SLATE) using pre-experimental data, developer fixed effects, interacting instrument with predicted compliance |  |  |  |  |  |  |  | 10.36 | 10.36 | percent_change | percent | 15.53 |  |  |  |  | developer | p. 12 ✗ “Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53)” |  |

*Why est_acc_commits_slate is the main estimate:* Preferred SLATE specification utilizing compliance weighting to produce the final estimate.

### est_acc_pr_pre — In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, for full sample, at pre-experiment phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_pr_pre | main | Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests | T-test of mean differences between treatment and control in pre-experiment phase |  | 1.45 |  |  | 1.35 |  |  |  |  |  |  |  |  | 0.43 |  |  |  | p. 6 ✓ “total number of pull requests” |  |

*Why est_acc_pr_pre is the main estimate:* Only estimate reported for the pre-experiment outcome balance test.

### est_acc_builds_pre — In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of successful builds, for full sample, at pre-experiment phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_builds_pre | main | Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds | T-test of mean differences between treatment and control in pre-experiment phase |  | 1.17 |  |  | 0.74 |  |  |  |  |  |  |  |  | 0.395 |  |  |  | p. 6 ✓ “number of successful builds” |  |

*Why est_acc_builds_pre is the main estimate:* Only estimate reported for the pre-experiment outcome balance test.

### est_acc_commits_pre — In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Number of tracked code changes (commits), for full sample, at pre-experiment phase

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_commits_pre | main | Table 2, col Control Mean, Treated Mean, P-Value, row Number of commits | T-test of mean differences between treatment and control in pre-experiment phase |  | 3.21 |  |  | 4.09 |  |  |  |  |  |  |  |  | 0.081 |  |  |  | p. 8 ✗ “Number of commits 3.21 4.09 0.081” |  |

*Why est_acc_commits_pre is the main estimate:* Only estimate reported for the pre-experiment outcome balance test.

### est_acc_adoption — In Accenture experiment, Treated group (Accenture) versus Control group (Accenture) on Cumulative adoption of Copilot, for full sample, at over the course of the experiment

*No estimate mapped.*

### Estimands without a number

- est_ms_adoption: Figure 1 is a line graph showing cumulative adoption without printed numerical treatment effect estimates.
- est_acc_adoption: Figure 2 is a line graph showing cumulative adoption without printed numerical treatment effect estimates.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 10 ✓) |
| period_start_year | 2022 (p. 3 ✓) |
| period_start_month | null |
| period_end_year | 2023 (p. 8 ✓) |
| period_end_month | null |
| sample_size | 1974 (p. 3 ✓) |
| preregistered | "not_stated" (p. 1 ✗) |
| incentivized | "not_stated" (p. 1 ✗) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] (p. 1 ✗) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development tasks at Microsoft" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Microsoft)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "software developers at Microsoft" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "No access to GitHub Copilot (initially)" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treated group (Microsoft)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "software developers at Microsoft" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 7 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Opportunity to sign up for GitHub Copilot" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 6 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Software development tasks at Accenture" |
| task_label | "programming" (p. 9 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Control group (Accenture)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✗) |
| arm_description | "No access to GitHub Copilot" (p. 8 ✗) |
| arm_notes | null |
| ai_model | null (p. 9 ✗) |
| ai_role | "none" (p. 9 ✗) |
| is_agentic | null (p. 9 ✗) |
| ai_measure | null (p. 9 ✗) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treated group (Accenture)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Eligible to sign up for GitHub Copilot and attended a training session" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 36 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 91/138.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | Total number of pull requests | full sample |  | robustness |  |  |  |  | 18.00* | 9.99 | * | Table 3, col IV1, row Total number of pull requests |
| T1 | T1 | C | Total number of pull requests | full sample |  | supporting |  |  |  |  | 12.92** | 5.37 | ** | Table 3, col IV2, row Total number of pull requests |
| T1 | C |  | Total number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SLATE, row Total number of pull requests |
| T1 | T1 | C | Total number of pull requests | full sample |  | main | ✓ |  |  |  | 21.83** | 10.98 | ** | Table 3, col SLATE, row Total number of pull requests |
| T1 | T1 | C | Number of successful builds | full sample |  | robustness |  |  |  |  | 12.95 | 10.32 |  | Table 3, col IV1, row Number of successful builds |
| T1 | T1 | C | Number of successful builds | full sample |  | supporting |  |  |  |  | 9.38 | 8.0 |  | Table 3, col IV2, row Number of successful builds |
| T1 | C |  | Number of successful builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SLATE, row Number of successful builds |
| T1 | T1 | C | Number of successful builds | full sample |  | main | ✓ |  |  |  | 20.30 | 13.79 |  | Table 3, col SLATE, row Number of successful builds |
| T1 | T1 | C | Number of lines of code changed | full sample |  | robustness |  |  |  |  | 11.83 | 11.08 |  | Table 3, col IV1, row Number of lines of code changed |
| T1 | T1 | C | Number of lines of code changed | full sample |  | supporting |  |  |  |  | 11.23 | 9.95 |  | Table 3, col IV2, row Number of lines of code changed |
| T1 | C |  | Number of lines of code changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SLATE, row Number of lines of code changed |
| T1 | T1 | C | Number of lines of code changed | full sample |  | main | ✓ |  |  |  | 11.21 | 13.43 |  | Table 3, col SLATE, row Number of lines of code changed |
| T1 | C |  | Total number of pull requests | full sample | pre-experiment phase | reference | ✓ |  | 4.08 |  |  |  |  | Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests |
| T1 | T1 | C | Total number of pull requests | full sample | pre-experiment phase | main | ✓ |  | 4.33 |  |  |  | 0.485 | Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests |
| T1 | C |  | Number of successful builds | full sample | pre-experiment phase | reference | ✓ |  | 4.02 |  |  |  |  | Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds |
| T1 | T1 | C | Number of successful builds | full sample | pre-experiment phase | main | ✓ |  | 3.99 |  |  |  | 0.923 | Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds |
| T1 | C |  | Number of lines of code changed | full sample | pre-experiment phase | reference | ✓ |  | 45.92 |  |  |  |  | Table 2, col Control Mean, Treated Mean, P-Value, row Number of lines of code changed |
| T1 | T1 | C | Number of lines of code changed | full sample | pre-experiment phase | main | ✓ |  | 47.16 |  |  |  | 0.301 | Table 2, col Control Mean, Treated Mean, P-Value, row Number of lines of code changed |
| T2 | T3 | T2 | Total number of pull requests | full sample |  | supporting |  |  |  |  | 7.75 | 6.29 |  | Table 4, col IV1, row Total number of pull requests |
| T2 | T3 | T2 | Total number of pull requests | full sample |  | supporting |  |  |  |  | 7.51 | 6.26 |  | Table 4, col IV2, row Total number of pull requests |
| T2 | T2 |  | Total number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SLATE, row Total number of pull requests |
| T2 | T3 | T2 | Total number of pull requests | full sample |  | main | ✓ |  |  |  | 8.69** | 4.06 | ** | Table 4, col SLATE, row Total number of pull requests |
| T2 | T3 | T2 | Number of tracked code changes (commits) | full sample |  | robustness |  |  |  |  | 51.52*** | 19.89 | *** | Table 4, col IV1, row Number of commits |
| T2 | T3 | T2 | Number of tracked code changes (commits) | full sample |  | supporting |  |  |  |  | 5.28 | 15.82 |  | Table 4, col IV2, row Number of commits |
| T2 | T2 |  | Number of tracked code changes (commits) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SLATE, row Number of commits |
| T2 | T3 | T2 | Number of tracked code changes (commits) | full sample |  | main | ✓ |  |  |  | 10.36 | 15.53 |  | Table 4, col SLATE, row Number of commits |
| T2 | T3 | T2 | Number of successful builds | full sample |  | robustness |  |  |  |  | 107.03*** | 39.51 | *** | Table 4, col IV1, row Number of successful builds |
| T2 | T3 | T2 | Number of successful builds | full sample |  | supporting |  |  |  |  | 84.81*** | 31.79 | *** | Table 4, col IV2, row Number of successful builds |
| T2 | T2 |  | Number of successful builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SLATE, row Number of successful builds |
| T2 | T3 | T2 | Number of successful builds | full sample |  | main | ✓ |  |  |  | 88.08*** | 28.47 | *** | Table 4, col SLATE, row Number of successful builds |
| T2 | T2 |  | Total number of pull requests | full sample | pre-experiment phase | reference | ✓ |  | 1.45 |  |  |  |  | Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests |
| T2 | T3 | T2 | Total number of pull requests | full sample | pre-experiment phase | main | ✓ |  | 1.35 |  |  |  | 0.43 | Table 2, col Control Mean, Treated Mean, P-Value, row Total number of pull requests |
| T2 | T2 |  | Number of tracked code changes (commits) | full sample | pre-experiment phase | reference | ✓ |  | 3.21 |  |  |  |  | Table 2, col Control Mean, Treated Mean, P-Value, row Number of commits |
| T2 | T3 | T2 | Number of tracked code changes (commits) | full sample | pre-experiment phase | main | ✓ |  | 4.09 |  |  |  | 0.081 | Table 2, col Control Mean, Treated Mean, P-Value, row Number of commits |
| T2 | T2 |  | Number of successful builds | full sample | pre-experiment phase | reference | ✓ |  | 1.17 |  |  |  |  | Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds |
| T2 | T3 | T2 | Number of successful builds | full sample | pre-experiment phase | main | ✓ |  | 0.74 |  |  |  | 0.395 | Table 2, col Control Mean, Treated Mean, P-Value, row Number of successful builds |

### Checks: 62 failing, 25 warnings

- **fail** `study.preregistered` quote_not_found: quote not found in the PDF text (p. 1): "not_stated"
- **fail** `study.incentivized` quote_not_found: quote not found in the PDF text (p. 1): "not_stated"
- **fail** `study.focus_topic_secondary` quote_not_found: quote not found in the PDF text (p. 1): "not_stated"
- **fail** `tasks[1].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[0].results[0].stats` quote_not_found: quote not found in the PDF text (p. 11): "Total number of pull requests 18.00* (9.99) 12.92** (5.37) 21.83** (10.98)"
- **fail** `tasks[0].results[0].effect` quote_not_found: quote not found in the PDF text (p. 11): "Total number of pull requests 18.00* (9.99) 12.92** (5.37) 21.83** (10.98)"
- **fail** `tasks[0].results[1].effect` quote_not_found: quote not found in the PDF text (p. 11): "Total number of pull requests 18.00* (9.99) 12.92** (5.37) 21.83** (10.98) | Our preliminary results provide suggestive "
- **fail** `tasks[0].results[3].effect` quote_not_found: quote not found in the PDF text (p. 11): "Total number of pull requests 18.00* (9.99) 12.92** (5.37) 21.83** (10.98) | In the SLATE column, we find evidence that "
- **fail** `tasks[0].results[4].stats` quote_not_found: quote not found in the PDF text (p. 11): "Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79)"
- **fail** `tasks[0].results[4].effect` quote_not_found: quote not found in the PDF text (p. 11): "Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79)"
- **fail** `tasks[0].results[5].stats` quote_not_found: quote not found in the PDF text (p. 11): "Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79)"
- **fail** `tasks[0].results[5].effect` quote_not_found: quote not found in the PDF text (p. 11): "Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79)"
- **fail** `tasks[0].results[7].stats` quote_not_found: quote not found in the PDF text (p. 11): "Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79) | In the SLATE column, we find evidence that the tot"
- **fail** `tasks[0].results[7].effect` quote_not_found: quote not found in the PDF text (p. 11): "Number of successful builds 12.95 (10.32) 9.38 (8.00) 20.30 (13.79) | In the SLATE column, we find evidence that the tot"
- **fail** `tasks[0].results[8].stats` quote_not_found: quote not found in the PDF text (p. 11): "Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43)"
- **fail** `tasks[0].results[8].effect` quote_not_found: quote not found in the PDF text (p. 11): "Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43)"
- **fail** `tasks[0].results[9].stats` quote_not_found: quote not found in the PDF text (p. 11): "Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43)"
- **fail** `tasks[0].results[9].effect` quote_not_found: quote not found in the PDF text (p. 11): "Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43)"
- **fail** `tasks[0].results[11].effect` quote_not_found: quote not found in the PDF text (p. 11): "Number of lines of code changed 11.83 (11.08) 11.23 (9.95) 11.21 (13.43) | We also find an 11% increase in the number of"
- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 12): "Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06) | IV1 and IV2 estimates suggest an increase in the n"
- **fail** `tasks[1].results[0].effect` quote_not_found: quote not found in the PDF text (p. 12): "Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06) | IV1 and IV2 estimates suggest an increase in the n"
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 12): "Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06) | IV1 and IV2 estimates suggest an increase in the n"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 12): "Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06) | IV1 and IV2 estimates suggest an increase in the n"
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].results[3].effect` quote_not_found: quote not found in the PDF text (p. 12): "Total number of pull requests 7.75 (6.29) 7.51 (6.26) 8.69** (4.06) | As for the Microsoft experiment, the SLATE specifi"
- **fail** `tasks[1].results[4].effect` quote_not_found: quote not found in the PDF text (p. 12): "Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53) | We find a large positive effect of 51% on commits in IV1"
- **fail** `tasks[1].results[5].stats` quote_not_found: quote not found in the PDF text (p. 12): "Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53)"
- **fail** `tasks[1].results[5].effect` quote_not_found: quote not found in the PDF text (p. 12): "Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53)"
- **fail** `tasks[1].results[6].stats` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].results[7].stats` quote_not_found: quote not found in the PDF text (p. 12): "Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53)"
- **fail** `tasks[1].results[7].effect` quote_not_found: quote not found in the PDF text (p. 12): "Number of commits 51.52*** (19.89) 5.28 (15.82) 10.36 (15.53)"
- **fail** `tasks[1].results[8].stats` quote_not_found: quote not found in the PDF text (p. 12): "Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47) | The estimates vary from an 84% increas"
- **fail** `tasks[1].results[8].effect` quote_not_found: quote not found in the PDF text (p. 12): "Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47) | The estimates vary from an 84% increas"
- **fail** `tasks[1].results[9].stats` quote_not_found: quote not found in the PDF text (p. 12): "Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47) | The estimates vary from an 84% increas"
- **fail** `tasks[1].results[9].effect` quote_not_found: quote not found in the PDF text (p. 12): "Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47) | The estimates vary from an 84% increas"
- **fail** `tasks[1].results[10].stats` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].results[11].stats` quote_not_found: quote not found in the PDF text (p. 12): "Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47) | While these effects seem large, they a"
- **fail** `tasks[1].results[11].effect` quote_not_found: quote not found in the PDF text (p. 12): "Number of successful builds 107.03*** (39.51) 84.81*** (31.79) 88.08*** (28.47) | While these effects seem large, they a"
- **fail** `tasks[1].results[14].stats` quote_not_found: quote not found in the PDF text (p. 8): "Number of commits 3.21 4.09 0.081"
- **fail** `tasks[1].results[15].stats` quote_not_found: quote not found in the PDF text (p. 8): "Number of commits 3.21 4.09 0.081"
- **fail** `tasks[1].results[15].effect` quote_not_found: quote not found in the PDF text (p. 8): "Number of commits 3.21 4.09 0.081"
- **fail** `study.sample_size` number_not_in_quote: sample_size = 1974 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 4.08 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 4.33 does not appear in its quote
- **fail** `tasks[0].results[13].effect:p_value` number_not_in_quote: p_value = 0.485 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 4.02 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 3.99 does not appear in its quote
- **fail** `tasks[0].results[15].effect:p_value` number_not_in_quote: p_value = 0.923 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 45.92 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 47.16 does not appear in its quote
- **fail** `tasks[1].results[12].stats:mean` number_not_in_quote: mean = 1.45 does not appear in its quote
- **fail** `tasks[1].results[13].stats:mean` number_not_in_quote: mean = 1.35 does not appear in its quote
- **fail** `tasks[1].results[13].effect:p_value` number_not_in_quote: p_value = 0.43 does not appear in its quote
- **fail** `tasks[1].results[16].stats:mean` number_not_in_quote: mean = 1.17 does not appear in its quote
- **fail** `tasks[1].results[17].stats:mean` number_not_in_quote: mean = 0.74 does not appear in its quote
- **fail** `tasks[1].results[17].effect:p_value` number_not_in_quote: p_value = 0.395 does not appear in its quote
- **warn** `tasks[0].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.301 is on the cited page but not in the quote
- **warn** `estimates[est_ms_pr_iv1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV1', 'row': 'Total number of pull requests', 'page': 11}
- **warn** `estimates[est_ms_pr_iv2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV2', 'row': 'Total number of pull requests', 'page': 11}
- **warn** `estimates[est_ms_pr_slate]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'SLATE', 'row': 'Total number of pull requests', 'page': 11}
- **warn** `estimates[est_ms_builds_iv1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV1', 'row': 'Number of successful builds', 'page': 11}
- **warn** `estimates[est_ms_builds_iv2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV2', 'row': 'Number of successful builds', 'page': 11}
- **warn** `estimates[est_ms_builds_slate]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'SLATE', 'row': 'Number of successful builds', 'page': 11}
- **warn** `estimates[est_ms_loc_iv1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV1', 'row': 'Number of lines of code changed', 'page': 11}
- **warn** `estimates[est_ms_loc_iv2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV2', 'row': 'Number of lines of code changed', 'page': 11}
- **warn** `estimates[est_ms_loc_slate]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'SLATE', 'row': 'Number of lines of code changed', 'page': 11}
- **warn** `estimates[est_ms_pr_pre]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Control Mean, Treated Mean, P-Value', 'row': 'Total number of pull requests', 'page': 8}
- **warn** `estimates[est_ms_builds_pre]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Control Mean, Treated Mean, P-Value', 'row': 'Number of successful builds', 'page': 8}
- **warn** `estimates[est_ms_loc_pre]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Control Mean, Treated Mean, P-Value', 'row': 'Number of lines of code changed', 'page': 8}
- **warn** `estimates[est_acc_pr_iv1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV1', 'row': 'Total number of pull requests', 'page': 12}
- **warn** `estimates[est_acc_pr_iv2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV2', 'row': 'Total number of pull requests', 'page': 12}
- **warn** `estimates[est_acc_pr_slate]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'SLATE', 'row': 'Total number of pull requests', 'page': 12}
- **warn** `estimates[est_acc_commits_iv1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV1', 'row': 'Number of commits', 'page': 12}
- **warn** `estimates[est_acc_commits_iv2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV2', 'row': 'Number of commits', 'page': 12}
- **warn** `estimates[est_acc_commits_slate]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'SLATE', 'row': 'Number of commits', 'page': 12}
- **warn** `estimates[est_acc_builds_iv1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV1', 'row': 'Number of successful builds', 'page': 12}
- **warn** `estimates[est_acc_builds_iv2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV2', 'row': 'Number of successful builds', 'page': 12}
- **warn** `estimates[est_acc_builds_slate]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'SLATE', 'row': 'Number of successful builds', 'page': 12}
- **warn** `estimates[est_acc_pr_pre]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Control Mean, Treated Mean, P-Value', 'row': 'Total number of pull requests', 'page': 8}
- **warn** `estimates[est_acc_commits_pre]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Control Mean, Treated Mean, P-Value', 'row': 'Number of commits', 'page': 8}
- **warn** `estimates[est_acc_builds_pre]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': None, 'column': 'Control Mean, Treated Mean, P-Value', 'row': 'Number of successful builds', 'page': 8}

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 5 of 5
- estimands: 5 in both runs, 9 only here, 3 only in r2
- estimates: 0 stable, 12 with a differing field, 12 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 53 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[0]`: estimate est_ms_pr_iv1: run r2 gives effect_value=17.58, se=12.38
- `tasks[0].results[1]`: estimate est_ms_pr_iv2: run r2 gives se=7.23, role=robustness
- `tasks[0].results[3]`: estimate est_ms_pr_slate: run r2 gives se=11.23
- `tasks[0].results[4]`: estimate est_ms_builds_iv1: run r2 gives effect_value=10.35, se=14.54
- `tasks[0].results[5]`: estimate est_ms_builds_iv2: run r2 gives effect_value=2.19, se=9.47, role=robustness
- `tasks[0].results[7]`: estimate est_ms_builds_slate: run r2 gives effect_value=22.01, se=13.91
- `tasks[0].results[8]`: estimate est_ms_loc_iv1: run r2 gives effect_value=9.38, se=6.55
- `tasks[0].results[9]`: estimate est_ms_loc_iv2: run r2 gives effect_value=5.79, se=4.25, role=robustness
- `tasks[0].results[11]`: estimate est_ms_loc_slate: run r2 gives effect_value=11.12, se=6.38
- `tasks[1].results[4]`: estimate est_acc_commits_iv1: run r2 gives se=27.6
- `tasks[1].results[5]`: estimate est_acc_commits_iv2: run r2 gives effect_value=6.94, se=17.2, role=robustness
- `tasks[1].results[7]`: estimate est_acc_commits_slate: run r2 gives effect_value=1.05, se=20.3
- `study.sample_size`: 1974 by 2 of 3 readings; also 2060 (1)
