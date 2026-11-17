# Split extraction, a trial — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Four passes run 2026-11-17 05:19 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 64,722 input and 47,916 output tokens, about $0.70. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft Experiment | A randomized controlled trial among software developers at Microsoft to evaluate the impact of access to GitHub Copilot on developer productivity. | 1,749 software developers at Microsoft | p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” |
| T2 | Accenture Experiment | A randomized controlled trial among software developers at Accenture evaluating the impact of GitHub Copilot on productivity. | 311 software developers at Accenture | p. 8 ✓ “Data from the Accenture experiment is available from July 2022 to November 2023. We drop developers if their data is always missing [...] leaving us with a sample of 311 developers.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (Microsoft) | Did not receive any communication and were not given access to GitHub Copilot during the experiment. | Software developers at Microsoft |  |  | p. 6 ✓ “Control group participants did not receive any communication as part of the study.” |
| T1 | T1 |  |  | Treated group (Microsoft) | Given the opportunity to sign up for GitHub Copilot and informed via email. | Software developers at Microsoft |  |  | p. 6 ✓ “Participants in the treated group were informed via email about the opportunity to sign up for GitHub Copilot.” |
| C2 | T2 | yes | no_ai_concurrent | Control group (Accenture) | Not granted access to GitHub Copilot. | Software developers at Accenture |  |  | p. 8 ✗ “no developers in the control group were granted access to GitHub Copilot.” |
| T2 | T2 |  |  | Treated group (Accenture) | Eligible to sign up for GitHub Copilot, provided a training session, and encouraged by managers. | Software developers at Accenture |  |  | p. 8 ✓ “Treatment group participants were informed over email that they were eligible to sign up for GitHub Copilot. They also participated in a training session” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Total number of pull requests | Count | up | performance | output_count | productivity_time | worker | Through developers' GitHub activity tracked via version control software | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| O2 | Number of successful builds | Count | up | performance | output_count | productivity_time | worker | Through developers' GitHub activity tracked via version control software | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| O3 | Number of lines of code changed | Count | neutral | performance | output_count | productivity_time | worker | Through developers' GitHub activity tracked via version control software | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| O4 | Cumulative adoption of Copilot | Percentage | up | behaviour |  | adoption_usage | worker | Usage tracking data | p. 7 ✓ “This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.” |
| O5 | Number of pull requests | Count | up | performance | output_count | productivity_time | worker | Through developers' GitHub activity tracked via version control software | p. 13 ✓ “Regarding measures of pull requests—our preferred measure of productivity for the Microsoft experiment—we see mixed results at Accenture.” |
| O6 | Number of commits | Count | neutral | performance | output_count | productivity_time | worker | Through developers' GitHub activity tracked via version control software | p. 13 ✓ “To ameliorate this concern, we also look at the effect of Copilot on the number of commits and builds, which are more likely to be directly controlled by individual developers.” |
| O7 | Total number of successful builds | Count | up | performance | output_count | productivity_time | worker | Through developers' GitHub activity tracked via version control software | p. 13 ✓ “For this reason, our primary effects of interest here are the effects on the total number of successful builds. These effects are positive” |
| O8 | Cumulative adoption of Copilot | Percentage | up | behaviour |  | adoption_usage | worker | Usage tracking data | p. 9 ✓ “This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control over the course of the experiment.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 3 | In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample. | p. 11 ✓ “Table 3. Impact of Copilot on productivity in the Microsoft experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample. | p. 11 ✓ “Table 3. Impact of Copilot on productivity in the Microsoft experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 3 | In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample. | p. 11 ✓ “Table 3. Impact of Copilot on productivity in the Microsoft experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Cumulative adoption of Copilot, for full sample. | p. 7 ✓ “Figure 1. Cumulative adoption of copilot for Microsoft experiment. This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group” |
| E5 | T2 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 4 | In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Number of pull requests, for full sample. | p. 12 ✓ “Table 4. Impact of Copilot on productivity in the Accenture experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E6 | T2 | T2 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 4 | In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Number of commits, for full sample. | p. 12 ✓ “Table 4. Impact of Copilot on productivity in the Accenture experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E7 | T2 | T2 vs C2 | O7 | full sample |  | ai_vs_no_ai |  | Table 4 | In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of successful builds, for full sample. | p. 12 ✓ “Table 4. Impact of Copilot on productivity in the Accenture experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E8 | T2 | T2 vs C2 | O8 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Cumulative adoption of Copilot, for full sample. | p. 9 ✓ “Figure 2. Cumulative adoption of Copilot for Accenture experiment. This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control” |

## b. The exhibits as printed

### Figure 1 (p. 7) — Figure 1. Cumulative adoption of copilot for Microsoft experiment. This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.

The figure contains no printed numbers in the provided text format.

### Figure 2 (p. 9) — Figure 2. Cumulative adoption of Copilot for Accenture experiment. This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control over the course of the experiment.

The figure contains no printed numbers in the provided text format.

### Figure A1 (p. 15) — Figure A1. Screenshot of the e-mail sent to participants in the Microsoft experiment.

The figure contains no printed numbers in the provided text format.

### Numbers stated in the text

- p. 2 ✓ “These experiments randomly assigned access to Copilot (a coding assistant developed by GitHub in collaboration with OpenAI) to about two thousand software developers.” — The approximate total sample size of software developers across both experiments.
- p. 3 ✓ “The Microsoft experiment started in September 2022 and included 1,663 developers.” — The start date and sample size for the Microsoft experiment.
- p. 3 ✓ “The Accenture experiment started in July 2022 and included 311 developers.” — The start date and sample size for the Accenture experiment.
- p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” — The range of estimated productivity effects on completed pull requests per week at Microsoft and Accenture.
- p. 3 ✓ “Peng et al. (2023) hired 95 professional programmers to develop an HTTP server in JavaScript.” — The sample size of a related prior study on developer productivity.
- p. 3 ✓ “The group that used GitHub Copilot completed the task 55.8% faster, yet there was no effect on whether the task was completed.” — The task completion speed improvement in a prior study.
- p. 3 ✓ “Programmers achieved a 27% increase in speed, whereas nonprogrammers reached performance levels comparable to experienced programmers with the assistance of GPT-3.” — The speed increase for programmers using GPT-3 in a related experiment.
- p. 4 ✓ “For customer support via chat interfaces, Brynjolfsson, Li, and Raymond (2023) found that access to an AI-based conversational assistant increases the productivity of customer support agents (measured as issues resolved per hour) by 14% on average.” — The average productivity increase for customer support agents in a related field study.
- p. 4 ✓ “In a laboratory experiment on consultants employed by Boston Consulting Group, Dell’Acqua et al. (2023) found that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12% to 25%.” — The productivity increase and number of tasks for consultants using AI in a related laboratory experiment.
- p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” — The sample size and treatment assignment probability for the Microsoft experiment.
- p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot.” — The initial adoption rate among the treated group at Microsoft.
- p. 6 ✓ “These additional emails increased the take-up rate to 35% within two weeks of being sent.” — The adoption rate among the treated group after reminder emails were sent.
- p. 6 ✓ “The initial compliance in the control group was not perfect, with 1.2% of individuals in the control group adopting Copilot.” — The non-compliance adoption rate in the control group at Microsoft.
- p. 7 ✓ “We have access to weekly data over the seven months of the experiment, which lasted from September 2022 to March 2023.” — The duration of the Microsoft experiment data collection period.
- p. 7 ✓ “By September 2023, adoption in the control group had reached a similar level (50%) as in the treated group (65%).” — The eventual Copilot adoption rates for the control and treatment groups post-experiment.
- p. 8 ✓ “Randomization occurred at the developer level with 60% of developers assigned to the treatment group.” — The proportion of developers assigned to the treatment arm in the Accenture experiment.
- p. 8 ✓ “Data from the Accenture experiment is available from July 2022 to November 2023.” — The time frame for the data collected from the Accenture experiment.
- p. 8 ✓ “We drop developers if their data is always missing (54 participants who do not actively participate in software development) and those who left the company (4 participants), leaving us with a sample of 311 developers.” — The number of dropped participants and the final sample size for the Accenture experiment.
- p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment.” — The adoption rate among treated developers in the Accenture experiment after two months.
- p. 9 ✓ “As this is a single rejection across six outcomes in the balance table, we cautiously interpret this failure of balance not as a failure to randomize (indeed, randomization occurred without access to these variables) but rather as an unlucky draw.” — The total number of outcomes evaluated in the treatment/control balance check.
- p. 10 ✓ “Due to the fat right tail that these variables take on, we winsorize them at the 5th and 95th percentile.” — The statistical thresholds used to winsorize the outcome variables.
- p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” — The estimated maximum increase in pull requests from the SLATE specification.
- p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” — The estimated increase in the number of lines of code changed.
- p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” — The estimated effect of Copilot on the number of pull requests at Accenture using IV1 and IV2.
- p. 13 ✓ “As for the Microsoft experiment, the SLATE specification2 increases precision by focusing on periods in which the instrument is maximally predictive of Copilot adoption; hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” — The statistically significant SLATE estimate of the pull request increase at Accenture.
- p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2) Indeed, once we include the pre-experimental data (IV2 and SLATE), the effect vanishes.” — The initial estimated effect on commits which vanishes when adding controls.
- p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” — The range of estimated increases in the number of successful builds at Accenture.
- p. 13 ✓ “While these effects seem large, they are still quite imprecisely estimated, with standard errors as large as 28% of the pretreatment mean.” — The relative size of standard errors for the estimated effect on successful builds.

## c. The estimates mapped to the estimands

### E1 — In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Total number of pull requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | supporting | text | Lower bound specification |  |  |  |  |  |  |  | 12.92% | 12.92 | percent_change | percent |  |  |  |  |  |  | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |  |
| E1_2 | supporting | text | Upper bound specification |  |  |  |  |  |  |  | 21.83% | 21.83 | percent_change | percent |  |  |  |  |  |  | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |  |
| E1_3 | main | text | SLATE |  |  |  |  |  |  |  | 22% | 22 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |  |

*Why E1_3 is the main estimate:* The SLATE specification is described as increasing precision and acts as the preferred estimate.

### E2 — In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of successful builds, for full sample.

*No estimate mapped.*

### E3 — In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Number of lines of code changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | SLATE |  |  |  |  |  |  |  | 11% | 11 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |  |

*Why E3_1 is the main estimate:* Only numerical estimate reported for this outcome in the text.

### E4 — In Microsoft Experiment, Treated group (Microsoft) versus Control group (Microsoft) on Cumulative adoption of Copilot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | supporting | text | Treated group, first two weeks |  |  |  |  | 8.6 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot.” |  |
| E4_2 | supporting | text | Treated group, after additional emails |  |  |  |  | 35 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 6 ✓ “These additional emails increased the take-up rate to 35% within two weeks of being sent.” |  |
| E4_3 | supporting | text | Control group, initial compliance |  | 1.2 |  |  |  |  |  |  |  |  | percent |  |  |  |  |  |  | p. 6 ✓ “The initial compliance in the control group was not perfect, with 1.2% of individuals in the control group adopting Copilot.” |  |
| E4_4 | main | text | By September 2023 |  | 50 |  |  | 65 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 7 ✓ “By September 2023, adoption in the control group had reached a similar level (50%) as in the treated group (65%).” |  |

*Why E4_4 is the main estimate:* Final adoption levels for both groups across the horizon of the study.

### E5 — In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Number of pull requests, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | supporting | text | IV1 |  |  |  |  |  |  |  | 7.75% | 7.75 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |  |
| E5_2 | supporting | text | IV2 |  |  |  |  |  |  |  | 7.51% | 7.51 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |  |
| E5_3 | main | text | SLATE |  |  |  |  |  |  |  | 8.69% | 8.69 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “As for the Microsoft experiment, the SLATE specification2 increases precision by focusing on periods in which the instrument is maximally predictive of Copilot adoption; hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” |  |

*Why E5_3 is the main estimate:* The SLATE estimate is noted as statistically significant due to increased precision, acting as the preferred specification.

### E6 — In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Number of commits, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | IV1 |  |  |  |  |  |  |  | 51% | 51 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2) Indeed, once we include the pre-experimental data (IV2 and SLATE), the effect vanishes.” |  |

*Why E6_1 is the main estimate:* Only numerical estimate reported for this outcome, although the authors state the effect vanishes in preferred specifications.

### E7 — In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Total number of successful builds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | supporting | text | Lower bound specification |  |  |  |  |  |  |  | 84% | 84 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |  |
| E7_2 | main | text | Upper bound specification |  |  |  |  |  |  |  | 107% | 107 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |  |

*Why E7_2 is the main estimate:* Upper bound of the estimates.

### E8 — In Accenture Experiment, Treated group (Accenture) versus Control group (Accenture) on Cumulative adoption of Copilot, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Two months after experiment |  |  |  |  | 57 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment.” |  |

*Why E8_1 is the main estimate:* Adoption rate reported for the treated group.

### Estimands without a number

- E2: Table 3 is missing from the transcription, and the text describes the effect only qualitatively ('similar-sized changes') without printing a number.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 10 ✓) |
| period_start_year | 2022 (p. 3 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 8 ✓) |
| period_end_month | 11 |
| sample_size | 1749 (p. 6 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 5 ✓) |
| study_notes | "Two field RCTs evaluating GitHub Copilot among developers at Microsoft and Accenture. The paper utilizes an encouragement design and relies on IV regressions." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development at Microsoft" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Software developers performing their natural work in the Microsoft environment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Microsoft)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "software developers at Microsoft" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Did not receive any communication and were not given access to GitHub Copilot during the experiment." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treated group (Microsoft)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "software developers at Microsoft" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Given the opportunity to sign up for GitHub Copilot and informed via email." (p. 6 ✓) |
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
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Similar task as T1 but performed by a different sample (Accenture)." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group (Accenture)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✗) |
| arm_description | "Not granted access to GitHub Copilot." (p. 8 ✗) |
| arm_notes | null |
| ai_model | null (p. 9 ✗) |
| ai_role | "none" (p. 9 ✗) |
| is_agentic | null (p. 9 ✗) |
| ai_measure | null (p. 9 ✗) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treated group (Accenture)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Eligible to sign up for GitHub Copilot, provided a training session, and encouraged by managers." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 8 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 22 result row(s) (7 reference-arm rows, 13 marked main). Quotes found: 101/112.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | Total number of pull requests | full sample |  | supporting |  |  |  |  | 12.92% |  |  | text |
| T1 | T1 | C | Total number of pull requests | full sample |  | supporting |  |  |  |  | 21.83% |  |  | text |
| T1 | C |  | Total number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total number of pull requests | full sample |  | main | ✓ |  |  |  | 22% |  |  | text |
| T1 | C |  | Number of lines of code changed | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Number of lines of code changed | full sample |  | main | ✓ |  |  |  | 11% |  |  | text |
| T1 | T1 | C | Cumulative adoption of Copilot | full sample |  | supporting |  |  | 8.6 |  |  |  |  | text |
| T1 | T1 | C | Cumulative adoption of Copilot | full sample |  | supporting |  |  | 35 |  |  |  |  | text |
| T1 | C |  | Cumulative adoption of Copilot | full sample |  | reference |  |  | 1.2 |  |  |  |  | text |
| T1 | T1 | C | Cumulative adoption of Copilot | full sample |  | supporting |  |  |  |  |  |  |  | text |
| T1 | T1 | C | Cumulative adoption of Copilot | full sample |  | main | ✓ |  | 65 |  |  |  |  | text |
| T2 | T2 | C2 | Number of pull requests | full sample |  | supporting |  |  |  |  | 7.75% |  |  | text |
| T2 | T2 | C2 | Number of pull requests | full sample |  | supporting |  |  |  |  | 7.51% |  |  | text |
| T2 | C2 |  | Number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Number of pull requests | full sample |  | main | ✓ |  |  |  | 8.69% |  |  | text |
| T2 | C2 |  | Number of commits | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Number of commits | full sample |  | main | ✓ |  |  |  | 51% |  |  | text |
| T2 | T2 | C2 | Total number of successful builds | full sample |  | supporting |  |  |  |  | 84% |  |  | text |
| T2 | C2 |  | Total number of successful builds | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Total number of successful builds | full sample |  | main | ✓ |  |  |  | 107% |  |  | text |
| T2 | C2 |  | Cumulative adoption of Copilot | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Cumulative adoption of Copilot | full sample |  | main | ✓ |  | 57 |  |  |  |  | text |

### Checks: 11 failing, 0 warnings

- **fail** `tasks[1].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 9): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[4].stats` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[7].stats` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[9].stats` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
