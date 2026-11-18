# Split extraction, a trial — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Four passes run 2026-11-18 00:43 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 64,481 input and 52,091 output tokens, about $0.75. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft Copilot Experiment | Software developers working on building a wide range of software within Microsoft, including engineering, designing, and testing software products and services. | Software developers at Microsoft | p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” |
| T2 | Accenture Copilot Experiment | Software developers at Accenture offices in Southeast Asia working on software development, tracked for quantitative and qualitative productivity metrics. | Software developers at Accenture | p. 8 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (Microsoft) | Did not receive communication or initial access to GitHub Copilot (later allowed access at the end of the experiment). | Software developers at Microsoft assigned to the control group |  |  | p. 6 ✓ “Control group participants did not receive any communication as part of the study.” |
| T1 | T1 |  |  | Treated group (Microsoft) | Given the opportunity to sign up for GitHub Copilot and received email reminders. | Software developers at Microsoft randomly assigned to the treated group |  |  | p. 6 ✓ “Participants in the treated group were informed via email about the opportunity to sign up for GitHub Copilot.” |
| C2 | T2 | yes | no_ai_concurrent | Control group (Accenture) | No access to GitHub Copilot. | Software developers at Accenture assigned to the control group |  |  | p. 8 ✗ “in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were granted access to GitHub Copilot.” |
| T2 | T2 |  |  | Treated group (Accenture) | Eligible to sign up for GitHub Copilot, received a training session, and encouraged by managers to use it. | Software developers at Accenture randomly assigned to the treated group |  |  | p. 8 ✓ “Treatment group participants were informed over email that they were eligible to sign up for GitHub Copilot.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Cumulative adoption of Copilot | Share of developers | up | behaviour |  | adoption_usage | worker | Internal telemetry tracking Copilot usage | p. 7 ✓ “This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.” |
| O2 | Total number of pull requests | Count | up | performance | output_count | productivity_time | worker | GitHub activity data | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| O3 | Total number of builds | Count | up | performance | output_count | productivity_time | worker | GitHub activity data | p. 12 ✓ “we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |
| O4 | Number of lines of code changed | Count | up | performance | other | productivity_time | worker | GitHub activity data | p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |
| O5 | Total number of commits | Count | neutral | performance | output_count | productivity_time | worker | GitHub activity data | p. 13 ✓ “we also look at the effect of Copilot on the number of commits and builds, which are more likely to be directly controlled by individual developers.” |
| O6 | Total number of successful builds | Count | up | performance | output_count | productivity_time | worker | GitHub activity data | p. 13 ✓ “For this reason, our primary effects of interest here are the effects on the total number of successful builds.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Cumulative adoption of Copilot, for full sample. | p. 7 ✓ “This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample. | p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of builds, for full sample. | p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 3 | In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample. | p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |
| E5 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Cumulative adoption of Copilot, for full sample. | p. 9 ✓ “This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control over the course of the experiment.” |
| E6 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 4 | In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, for full sample. | p. 13 ✓ “Regarding measures of pull requests—our preferred measure of productivity for the Microsoft experiment—we see mixed results at Accenture.” |
| E7 | T2 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of commits, for full sample. | p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits” |
| E8 | T2 | T2 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of successful builds, for full sample. | p. 13 ✓ “For this reason, our primary effects of interest here are the effects on the total number of successful builds. These effects are positive, statistically significant, and economically meaningful across all specifications.” |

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

### E1 — In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Cumulative adoption of Copilot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | September 2023 |  | 50 |  |  | 65 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 7 ✓ “By September 2023, adoption in the control group had reached a similar level (50%) as in the treated group (65%).” |  |
| E1_2 | supporting | text | First two weeks |  | 1.2 |  |  | 8.6 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot. [...] The initial compliance in the control group was not perfect, with 1.2% of individuals in the control group adopting Copilot.” |  |

*Why E1_1 is the main estimate:* Final outcome reported for adoption

### E2 — In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | SLATE |  |  |  |  |  |  |  | 21.83% | 21.83 | percent_change | percent |  |  |  |  |  |  | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |  |
| E2_2 | supporting | text | Lower bound specification |  |  |  |  |  |  |  | 12.92% | 12.92 | percent_change | percent |  |  |  |  |  |  | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |  |

*Why E2_1 is the main estimate:* SLATE is described by the authors as the better-identified specification

### E3 — In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of builds, for full sample.

*No estimate mapped.*

### E4 — In Microsoft Copilot Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | SLATE |  |  |  |  |  |  |  | 11% | 11 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |  |

*Why E4_1 is the main estimate:* Only estimate reported for this outcome

### E5 — In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Cumulative adoption of Copilot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Two months after experiment |  |  |  |  | 57 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment.” |  |

*Why E5_1 is the main estimate:* Only estimate reported for this outcome

### E6 — In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of pull requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | SLATE |  |  |  |  |  |  |  | 8.69% | 8.69 | percent_change | percent |  |  |  | <0.05 |  |  | p. 13 ✓ “hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” |  |
| E6_2 | supporting | text | IV1 |  |  |  |  |  |  |  | 7.75% | 7.75 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |  |
| E6_3 | supporting | text | IV2 |  |  |  |  |  |  |  | 7.51% | 7.51 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |  |

*Why E6_1 is the main estimate:* SLATE is highlighted as statistically significant and preferred

### E7 — In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of commits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | IV1 |  |  |  |  |  |  |  | 51% | 51 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2)” |  |

*Why E7_1 is the main estimate:* Only reported estimate with a specific number for this outcome

### E8 — In Accenture Copilot Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of successful builds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Upper bound specification |  |  |  |  |  |  |  | 107% | 107 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |  |
| E8_2 | supporting | text | Lower bound specification |  |  |  |  |  |  |  | 84% | 84 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |  |

*Why E8_1 is the main estimate:* Upper bound of the range provided

### Estimands without a number

- E3: Table 3 is referenced in the text for the outcome of builds but is not transcribed in the provided exhibits, and the text only mentions 'similar-sized changes' without stating specific numerical estimates.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2022 (p. 8 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 8 ✓) |
| period_end_month | 11 |
| sample_size | 1749 (p. 6 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 5 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "The paper includes two separate RCTs at Microsoft and Accenture. The reported sample size is the larger of the two (Microsoft)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development at Microsoft" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Metrics include commits, pull requests, successful builds, and lines of code changed." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Microsoft)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "developers work on building a wide range of software within Microsoft" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Did not receive communication or initial access to GitHub Copilot (later allowed access at the end of the experiment)." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treated group (Microsoft)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "developers work on building a wide range of software within Microsoft" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Given the opportunity to sign up for GitHub Copilot and received email reminders." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Software development at Accenture" |
| task_label | "programming" (p. 4 ✓) |
| soc_major_group | "15" (p. 9 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group (Accenture)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "software developers at Accenture offices in Southeast Asia" (p. 8 ✗) |
| sample_population_type | "professionals_in_domain" (p. 8 ✗) |
| sample_expertise | "expert" (p. 8 ✗) |
| sample_representativeness | "non_representative_sample" (p. 8 ✗) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✗) |
| arm_description | "No access to GitHub Copilot." (p. 8 ✗) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treated group (Accenture)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "software developers at Accenture offices in Southeast Asia" (p. 8 ✗) |
| sample_population_type | "professionals_in_domain" (p. 8 ✗) |
| sample_expertise | "expert" (p. 8 ✗) |
| sample_representativeness | "non_representative_sample" (p. 8 ✗) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Eligible to sign up for GitHub Copilot, received a training session, and encouraged by managers to use it." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 19 result row(s) (7 reference-arm rows, 14 marked main). Quotes found: 82/98.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Cumulative adoption of Copilot | full sample |  | reference | ✓ |  | 50 |  |  |  |  | text |
| T1 | T1 | C | Cumulative adoption of Copilot | full sample |  | main | ✓ |  | 65 |  |  |  |  | text |
| T1 | T1 | C | Cumulative adoption of Copilot | full sample |  | supporting |  |  | 8.6 |  |  |  |  | text |
| T1 | C |  | Total number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total number of pull requests | full sample |  | main | ✓ |  |  |  | 21.83% |  |  | text |
| T1 | T1 | C | Total number of pull requests | full sample |  | supporting |  |  |  |  | 12.92% |  |  | text |
| T1 | C |  | Number of lines of code changed | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Number of lines of code changed | full sample |  | main | ✓ |  |  |  | 11% |  |  | text |
| T2 | C2 |  | Cumulative adoption of Copilot | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Cumulative adoption of Copilot | full sample |  | main | ✓ |  | 57 |  |  |  |  | text |
| T2 | C2 |  | Total number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Total number of pull requests | full sample |  | main | ✓ |  |  |  | 8.69% |  | <0.05 | text |
| T2 | T2 | C2 | Total number of pull requests | full sample |  | supporting |  |  |  |  | 7.75% |  |  | text |
| T2 | T2 | C2 | Total number of pull requests | full sample |  | supporting |  |  |  |  | 7.51% |  |  | text |
| T2 | C2 |  | Total number of commits | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Total number of commits | full sample |  | main | ✓ |  |  |  | 51% |  |  | text |
| T2 | C2 |  | Total number of successful builds | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Total number of successful builds | full sample |  | main | ✓ |  |  |  | 107% |  |  | text |
| T2 | T2 | C2 | Total number of successful builds | full sample |  | supporting |  |  |  |  | 84% |  |  | text |

### Checks: 16 failing, 0 warnings

- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were gr"
- **fail** `tasks[1].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 8): "in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were gr"
- **fail** `tasks[1].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were gr"
- **fail** `tasks[1].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 8): "software developers at Accenture offices in Southeast Asia"
- **fail** `tasks[1].results[0].stats` quote_not_found: quote not found in the PDF text (p. 8): "in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were gr"
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 8): "in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were gr"
- **fail** `tasks[1].results[6].stats` quote_not_found: quote not found in the PDF text (p. 8): "in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were gr"
- **fail** `tasks[1].results[8].stats` quote_not_found: quote not found in the PDF text (p. 8): "in this experiment, there was perfect compliance for the control group, i.e., no developers in the control group were gr"

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 4 of 4; outcomes 6 of 6
- estimands: 7 in both runs, 1 only here, 1 only in r2
- estimates: 4 stable, 8 with a differing field, 0 without a counterpart in r2, 3 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 53 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[2]`: estimate E1_2: run r2 gives mean_ref=None
- `tasks[0].results[4]`: estimate E2_1: run r2 gives effect_value=12.92, role=supporting
- `tasks[0].results[5]`: estimate E2_2: run r2 gives effect_value=21.83
- `tasks[1].results[3]`: estimate E6_1: run r2 gives effect_value=7.75, role=supporting
- `tasks[1].results[4]`: estimate E6_2: run r2 gives effect_value=7.51
- `tasks[1].results[5]`: estimate E6_3: run r2 gives effect_value=8.69, role=main
- `tasks[1].results[9]`: estimate E8_1: run r2 gives effect_value=84, role=supporting
- `tasks[1].results[10]`: estimate E8_2: run r2 gives effect_value=107, role=main
- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('experimental_data',) (1)
