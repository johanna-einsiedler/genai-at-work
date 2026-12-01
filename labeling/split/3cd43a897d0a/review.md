# Split extraction, a trial — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 59,917 input and 42,216 output tokens, about $0.63. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software development at Microsoft | Software developers completing tasks that involve engineering, designing, and testing software products. | Software developers at Microsoft | p. 6 ✓ “The developers work on building a wide range of software within Microsoft, with tasks that include engineering, designing, and testing software products and services.” |
| T2 | Software development at Accenture | Software developers executing development workflows whose outputs are tracked quantitatively and qualitatively. | Software developers at Accenture | p. 8 ✓ “From these participants, we have access to various metrics that capture the workflow of software development and allow us to measure their productivity both in quantitative and qualitative terms.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Microsoft Control | No communication regarding GitHub Copilot and no access initially. | Randomly assigned developers at Microsoft |  |  | p. 6 ✓ “Control group participants did not receive any communication as part of the study.” |
| T1 | T1 |  |  | Microsoft Treatment | Notified of the opportunity to sign up for and access GitHub Copilot. | Randomly assigned developers at Microsoft |  |  | p. 6 ✓ “Participants in the treated group were informed via email about the opportunity to sign up for GitHub Copilot.” |
| C2 | T2 | yes | no_ai_concurrent | Accenture Control | No access to GitHub Copilot. | Randomly assigned developers at Accenture |  |  | p. 8 ✗ “Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were granted access to GitHub Copilot.” |
| T2 | T2 |  |  | Accenture Treatment | Given eligibility to sign up for GitHub Copilot and provided with training. | Randomly assigned developers at Accenture |  |  | p. 8 ✓ “Treatment group participants were informed over email that they were eligible to sign up for GitHub Copilot.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_pr | Total number of pull requests | count | up | performance | output_count | productivity_time | worker | Recorded through GitHub version control software. | p. 9 ✓ “Pull requests keep track of a unit of work from a software developer.” |
| o_commits | Total number of commits | count | neutral | performance | output_count | productivity_time | worker | Recorded through GitHub version control software. | p. 10 ✓ “Before a ‘pull’ is requested, a developer will work separately on her code, tracking smaller changes through ‘commits.’” |
| o_builds | Total number of successful builds | count | up | performance | output_count | productivity_time | worker | Count of successful compilations. | p. 10 ✓ “three objective measures of the quality of these completed tasks (the number and rate of successful compilations and the number of errors encountered when compiling).” |
| o_loc | Lines of code changed | count | up | performance | output_count | productivity_time | worker | Tracked through version control software. | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed, which we explain in detail below.” |
| o_adopt | Cumulative adoption of Copilot | percentage | up | behaviour |  | adoption_usage | worker | Tracking software developers' sign-ups and usage over time. | p. 7 ✓ “This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_ms_pr_pre | T1 | T1 vs C | o_pr | full sample | pretreatment period | ai_vs_no_ai |  | Table 2 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of pull requests, at pretreatment period. | p. 7 ✓ “We observe that all outcomes are balanced between the control and treated groups, suggesting that randomization was successful (we discuss balance for the Accenture experiment separately below).” |
| e_ms_commits_pre | T1 | T1 vs C | o_commits | full sample | pretreatment period | ai_vs_no_ai |  | Table 2 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of commits, at pretreatment period. | p. 8 ✓ “The table presents the mean values of our primary outcome variables during the pre-experiment phase, separately for both treatment and control groups.” |
| e_ms_builds_pre | T1 | T1 vs C | o_builds | full sample | pretreatment period | ai_vs_no_ai |  | Table 2 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of successful builds, at pretreatment period. | p. 8 ✓ “To the extent that the randomization was successful, we would expect to not reject the null of a zero difference between treatment and control in any row.” |
| e_ms_pr_dur | T1 | T1 vs C | o_pr | full sample | over the course of the experiment | ai_vs_no_ai |  | Table 3 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of pull requests, at over the course of the experiment. | p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |
| e_ms_commits_dur | T1 | T1 vs C | o_commits | full sample | over the course of the experiment | ai_vs_no_ai |  | Table 3 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of commits, at over the course of the experiment. | p. 11 ✓ “This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures (one per row.)” |
| e_ms_builds_dur | T1 | T1 vs C | o_builds | full sample | over the course of the experiment | ai_vs_no_ai |  | Table 3 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of successful builds, at over the course of the experiment. | p. 11 ✓ “All estimates are expressed as percentages of the pre-treatment mean, and parentheses refer to standard errors clustered at the developer level.” |
| e_ms_loc_dur | T1 | T1 vs C | o_loc | full sample | over the course of the experiment | ai_vs_no_ai |  | Table 3 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Lines of code changed, at over the course of the experiment. | p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |
| e_ms_adopt_dur | T1 | T1 vs C | o_adopt | full sample | over the course of the experiment | ai_vs_no_ai |  | Figure 1 | In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Cumulative adoption of Copilot, at over the course of the experiment. | p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot.” |
| e_acc_pr_pre | T2 | T2 vs C2 | o_pr | full sample | pretreatment period | ai_vs_no_ai |  | Table 2 | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of pull requests, at pretreatment period. | p. 9 ✓ “As for the Microsoft experiment, Table 2 presents a balance table for pretreatment outcomes for the three variables we analyze in the Accenture experiment.” |
| e_acc_commits_pre | T2 | T2 vs C2 | o_commits | full sample | pretreatment period | ai_vs_no_ai |  | Table 2 | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of commits, at pretreatment period. | p. 9 ✓ “By contrast to the Microsoft experiment, we reject the null of no pretreatment difference in the number of commits; the other outcomes are balanced between the control and treated groups.” |
| e_acc_builds_pre | T2 | T2 vs C2 | o_builds | full sample | pretreatment period | ai_vs_no_ai |  | Table 2 | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of successful builds, at pretreatment period. | p. 8 ✓ “Additionally, it includes the P-value from the t-test assessing the mean difference between treatment and control.” |
| e_acc_pr_dur | T2 | T2 vs C2 | o_pr | full sample | over the course of the experiment | ai_vs_no_ai |  | Table 4 | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of pull requests, at over the course of the experiment. | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |
| e_acc_commits_dur | T2 | T2 vs C2 | o_commits | full sample | over the course of the experiment | ai_vs_no_ai |  | Table 4 | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of commits, at over the course of the experiment. | p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits” |
| e_acc_builds_dur | T2 | T2 vs C2 | o_builds | full sample | over the course of the experiment | ai_vs_no_ai |  | Table 4 | In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of successful builds, at over the course of the experiment. | p. 13 ✓ “These effects are positive, statistically significant, and economically meaningful across all specifications. The estimates vary from an 84% increase in builds to a 107% increase in builds.” |
| e_acc_adopt_dur | T2 | T2 vs C2 | o_adopt | full sample | over the course of the experiment | ai_vs_no_ai |  | Figure 2 | In Software development at Accenture, Accenture Treatment versus Accenture Control on Cumulative adoption of Copilot, at over the course of the experiment. | p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment.” |

## b. The exhibits as printed

### Figure 1 (p. 7) — Figure 1. Cumulative adoption of copilot for Microsoft experiment. This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.

Shows the cumulative adoption rate of Copilot over time for the Microsoft experiment.

### Figure 2 (p. 9) — Figure 2. Cumulative adoption of Copilot for Accenture experiment. This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control over the course of the experiment.

Shows the cumulative adoption rate of Copilot over time for the Accenture experiment.

### Figure A1 (p. 15) — Figure A1. Screenshot of the e-mail sent to participants in the Microsoft experiment.

A screenshot of an email sent to the participants.

### Numbers stated in the text

- p. 3 ✓ “The Microsoft experiment started in September 2022 and included 1,663 developers.” — Start date and sample size of the Microsoft experiment
- p. 3 ✓ “The Accenture experiment started in July 2022 and included 311 developers.” — Start date and sample size of the Accenture experiment
- p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” — Estimated productivity gains in pull requests per week
- p. 3 ✓ “Peng et al. (2023) hired 95 professional programmers to develop an HTTP server in JavaScript.” — Sample size in the Peng et al. (2023) study
- p. 3 ✓ “The group that used GitHub Copilot completed the task 55.8% faster, yet there was no effect on whether the task was completed.” — Task completion speed increase in Peng et al. (2023)
- p. 3 ✓ “Programmers achieved a 27% increase in speed, whereas nonprogrammers reached performance levels comparable to experienced programmers with the assistance of GPT-3.” — Speed increase for programmers using GPT-3 in Campero et al. (2022)
- p. 4 ✓ “For customer support via chat interfaces, Brynjolfsson, Li, and Raymond (2023) found that access to an AI-based conversational assistant increases the productivity of customer support agents (measured as issues resolved per hour) by 14% on average.” — Productivity increase for customer support agents using an AI assistant
- p. 4 ✓ “In a laboratory experiment on consultants employed by Boston Consulting Group, Dell’Acqua et al. (2023) found that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12% to 25%.” — Productivity increase for consultants using AI on mock tasks
- p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” — Sample size and treatment assignment rate for the Microsoft experiment
- p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot.” — Initial Copilot adoption rate in the Microsoft treatment group
- p. 6 ✓ “These additional emails increased the take-up rate to 35% within two weeks of being sent.” — Copilot adoption rate after reminder emails at Microsoft
- p. 6 ✓ “The initial compliance in the control group was not perfect, with 1.2% of individuals in the control group adopting Copilot.” — Copilot adoption rate in the Microsoft control group
- p. 7 ✓ “We have access to weekly data over the seven months of the experiment, which lasted from September 2022 to March 2023.” — Duration of data collection for the Microsoft experiment
- p. 7 ✓ “By September 2023, adoption in the control group had reached a similar level (50%) as in the treated group (65%).” — Copilot adoption rates in control and treatment groups by September 2023
- p. 8 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” — Start date of the Accenture experiment
- p. 8 ✓ “Randomization occurred at the developer level with 60% of developers assigned to the treatment group.” — Treatment assignment rate for the Accenture experiment
- p. 8 ✓ “We drop developers if their data is always missing (54 participants who do not actively participate in software development) and those who left the company (4 participants), leaving us with a sample of 311 developers.” — Number of developers dropped and final sample size for Accenture experiment
- p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment.” — Copilot adoption rate two months into the Accenture experiment
- p. 10 ✓ “Due to the fat right tail that these variables take on, we winsorize them at the 5th and 95th percentile.” — Winsorization thresholds for outcome variables
- p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” — Estimated increase in pull requests and builds for Microsoft developers
- p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” — Estimated increase in lines of code changed for Microsoft developers
- p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” — Estimated increase in pull requests for Accenture developers using IV1 and IV2
- p. 13 ✓ “hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” — Estimated increase in pull requests for Accenture developers using SLATE
- p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2)” — Estimated effect on commits for Accenture developers using IV1
- p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” — Range of estimated increases in successful builds for Accenture developers
- p. 13 ✓ “While these effects seem large, they are still quite imprecisely estimated, with standard errors as large as 28% of the pretreatment mean.” — Size of standard errors for build estimates in Accenture experiment

## c. The estimates mapped to the estimands

### e_ms_pr_pre — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of pull requests, at pretreatment period.

*No estimate mapped.*

### e_ms_commits_pre — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of commits, at pretreatment period.

*No estimate mapped.*

### e_ms_builds_pre — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of successful builds, at pretreatment period.

*No estimate mapped.*

### e_ms_pr_dur — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of pull requests, at over the course of the experiment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_pr_dur_1 | supporting | text | IV |  |  |  |  |  |  |  | 12.92% | 12.92 | percent_change | percent |  |  |  |  |  | developer | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |  |
| est_ms_pr_dur_2 | main | text | SLATE |  |  |  |  |  |  |  | 21.83% | 21.83 | percent_change | percent |  |  |  |  |  | developer | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |  |
| est_ms_pr_dur_3 | supporting | text | SLATE |  |  |  |  |  |  |  | 22% | 22.0 | percent_change | percent |  |  |  |  |  | developer | p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |  |

*Why est_ms_pr_dur_2 is the main estimate:* Upper bound of the estimates presented, corresponding to the preferred SLATE specification.

### e_ms_commits_dur — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of commits, at over the course of the experiment.

*No estimate mapped.*

### e_ms_builds_dur — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Total number of successful builds, at over the course of the experiment.

*No estimate mapped.*

### e_ms_loc_dur — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Lines of code changed, at over the course of the experiment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_ms_loc_dur_1 | main | text | SLATE |  |  |  |  |  |  |  | 11% | 11.0 | percent_change | percent |  |  |  |  |  | developer | p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |  |

*Why est_ms_loc_dur_1 is the main estimate:* Only estimate of this outcome reported in the text.

### e_ms_adopt_dur — In Software development at Microsoft, Microsoft Treatment versus Microsoft Control on Cumulative adoption of Copilot, at over the course of the experiment.

*No estimate mapped.*

### e_acc_pr_pre — In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of pull requests, at pretreatment period.

*No estimate mapped.*

### e_acc_commits_pre — In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of commits, at pretreatment period.

*No estimate mapped.*

### e_acc_builds_pre — In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of successful builds, at pretreatment period.

*No estimate mapped.*

### e_acc_pr_dur — In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of pull requests, at over the course of the experiment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_pr_dur_1 | supporting | text | IV1 |  |  |  |  |  |  |  | 7.75% | 7.75 | percent_change | percent |  |  |  |  |  | developer | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |  |
| est_acc_pr_dur_2 | supporting | text | IV2 |  |  |  |  |  |  |  | 7.51% | 7.51 | percent_change | percent |  |  |  |  |  | developer | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |  |
| est_acc_pr_dur_3 | main | text | SLATE |  |  |  |  |  |  |  | 8.69% | 8.69 | percent_change | percent |  |  |  | <0.05 |  | developer | p. 13 ✓ “hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” |  |

*Why est_acc_pr_dur_3 is the main estimate:* The SLATE specification is described by the authors as more precise and significant.

### e_acc_commits_dur — In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of commits, at over the course of the experiment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_commits_dur_1 | main | text | IV1 |  |  |  |  |  |  |  | 51% | 51.0 | percent_change | percent |  |  |  |  |  | developer | p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2)” |  |

*Why est_acc_commits_dur_1 is the main estimate:* Only estimate reported in text for this outcome.

### e_acc_builds_dur — In Software development at Accenture, Accenture Treatment versus Accenture Control on Total number of successful builds, at over the course of the experiment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_acc_builds_dur_1 | supporting | text | IV |  |  |  |  |  |  |  | 84% | 84.0 | percent_change | percent |  |  |  |  |  | developer | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |  |
| est_acc_builds_dur_2 | main | text | SLATE |  |  |  |  |  |  |  | 107% | 107.0 | percent_change | percent |  |  |  |  |  | developer | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |  |

*Why est_acc_builds_dur_2 is the main estimate:* Upper bound of the estimates presented, likely corresponding to preferred SLATE specification.

### e_acc_adopt_dur — In Software development at Accenture, Accenture Treatment versus Accenture Control on Cumulative adoption of Copilot, at over the course of the experiment.

*No estimate mapped.*

### Estimands without a number

- e_ms_pr_pre: Table 2 with pretreatment balance checks is missing from the transcription.
- e_ms_commits_pre: Table 2 with pretreatment balance checks is missing from the transcription.
- e_ms_builds_pre: Table 2 with pretreatment balance checks is missing from the transcription.
- e_ms_commits_dur: Table 3 is missing from the transcription and no corresponding number was reported in the text.
- e_ms_builds_dur: Table 3 is missing from the transcription and no specific number was reported in the text.
- e_ms_adopt_dur: Figure 1 is not transcribed with its numeric values in the text.
- e_acc_pr_pre: Table 2 with pretreatment balance checks is missing from the transcription.
- e_acc_commits_pre: Table 2 with pretreatment balance checks is missing from the transcription.
- e_acc_builds_pre: Table 2 with pretreatment balance checks is missing from the transcription.
- e_acc_adopt_dur: Figure 2 is not transcribed with its numeric values in the text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2022 (p. 3 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 8 ✓) |
| period_end_month | 11 |
| sample_size | 1749 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development at Microsoft" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "15" (p. 6 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Microsoft Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "software developers at Microsoft" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "No communication regarding GitHub Copilot and no access initially." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Microsoft Treatment" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "software developers at Microsoft" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Notified of the opportunity to sign up for and access GitHub Copilot." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Software development at Accenture" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✗) |
| arm_description | "No access to GitHub Copilot." (p. 8 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Given eligibility to sign up for GitHub Copilot and provided with training." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 15 result row(s) (5 reference-arm rows, 10 marked main). Quotes found: 89/96.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | Total number of pull requests | full sample | over the course of the experiment | supporting |  |  |  |  | 12.92% |  |  | text |
| T1 | C |  | Total number of pull requests | full sample | over the course of the experiment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total number of pull requests | full sample | over the course of the experiment | main | ✓ |  |  |  | 21.83% |  |  | text |
| T1 | T1 | C | Total number of pull requests | full sample | over the course of the experiment | supporting |  |  |  |  | 22% |  |  | text |
| T1 | C |  | Lines of code changed | full sample | over the course of the experiment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Lines of code changed | full sample | over the course of the experiment | main | ✓ |  |  |  | 11% |  |  | text |
| T2 | T2 | C2 | Total number of pull requests | full sample | over the course of the experiment | supporting |  |  |  |  | 7.75% |  |  | text |
| T2 | T2 | C2 | Total number of pull requests | full sample | over the course of the experiment | supporting |  |  |  |  | 7.51% |  |  | text |
| T2 | C2 |  | Total number of pull requests | full sample | over the course of the experiment | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Total number of pull requests | full sample | over the course of the experiment | main | ✓ |  |  |  | 8.69% |  | <0.05 | text |
| T2 | C2 |  | Total number of commits | full sample | over the course of the experiment | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Total number of commits | full sample | over the course of the experiment | main | ✓ |  |  |  | 51% |  |  | text |
| T2 | T2 | C2 | Total number of successful builds | full sample | over the course of the experiment | supporting |  |  |  |  | 84% |  |  | text |
| T2 | C2 |  | Total number of successful builds | full sample | over the course of the experiment | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Total number of successful builds | full sample | over the course of the experiment | main | ✓ |  |  |  | 107% |  |  | text |

### Checks: 7 failing, 10 warnings

- **fail** `tasks[1].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].results[4].stats` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **fail** `tasks[1].results[7].stats` quote_not_found: quote not found in the PDF text (p. 8): "Moreover, in this experiment, there was perfect compliance for the control group, i.e., no developers in the control gro"
- **info** `estimates[est_ms_pr_dur_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_ms_pr_dur_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_ms_pr_dur_3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_acc_pr_dur_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_acc_pr_dur_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_acc_pr_dur_3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_ms_loc_dur_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_acc_commits_dur_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_acc_builds_dur_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_acc_builds_dur_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 5 of 5
- estimands: 15 in both runs, 0 only here, 0 only in r2
- estimates: 10 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 53 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data',) (1)
