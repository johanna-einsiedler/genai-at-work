# Split extraction, a trial — The Productivity Effects of Generative AI: Evidence from a Field Experiment with GitHub Copilot (3cd43a897d0a)

Four passes run 2026-11-04 01:06 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 30,853 input and 9,506 output tokens, about $0.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Microsoft software development | Software development tasks, including engineering, designing, and testing software products and services at Microsoft, tracked through GitHub activity. | software developers at Microsoft | p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” |
| T2 | Accenture software development | Software development work tracked through version control systems (GitHub) at Accenture to measure quantitative and qualitative productivity. | software developers at Accenture | p. 8 ✓ “The Accenture experiment started in the last week of July 2023 and included a number of Accenture offices located in Southeast Asia.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Microsoft Control | No initial access to GitHub Copilot or communication regarding the tool. | software developers at Microsoft |  | p. 6 ✓ “involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” | p. 6 ✓ “Control group participants did not receive any communication as part of the study.” |
| T1 | T1 |  |  | Microsoft Treatment | Option to sign up for GitHub Copilot, introduced via email with details on its potential impact on coding tasks. | software developers at Microsoft |  | p. 6 ✓ “involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” | p. 6 ✓ “Participants in the treated group were informed via email about the opportunity to sign up for GitHub Copilot.” |
| T2 | T2 | yes | no_ai_concurrent | Accenture Control | No access to GitHub Copilot. | software developers at Accenture |  | p. 8 ✓ “Randomization occurred at the developer level with 60% of developers assigned to the treatment group.” | p. 8 ✗ “no developers in the control group were granted access to GitHub Copilot.” |
| T3 | T2 |  |  | Accenture Treatment | Option to sign up for GitHub Copilot, a training session on how to use it, and manager encouragement. | software developers at Accenture |  | p. 8 ✓ “Randomization occurred at the developer level with 60% of developers assigned to the treatment group.” | p. 8 ✓ “Treatment group participants were informed over email that they were eligible to sign up for GitHub Copilot. They also participated in a training session” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | total number of pull requests | percentage of the pre-treatment mean | up | performance | output_count | productivity_time | worker | Counted from developer activity tracked through GitHub version control software. | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| O2 | number of successful builds | percentage of the pre-treatment mean | up | performance | output_count | productivity_time | worker | Count of successful compilations of code changes, tracked via version control software. | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| O3 | number of lines of code changed | percentage of the pre-treatment mean | up | performance | output_count | productivity_time | worker | Count of code lines changed, tracked via GitHub version control software. | p. 6 ✓ “We gathered data on several output performance metrics, including the total number of pull requests, the number of successful builds, and the number of lines of code changed” |
| O4 | number of pull requests | percentage of the pre-treatment mean | up | performance | output_count | productivity_time | worker | Counted from GitHub version control software. | p. 13 ✓ “Regarding measures of pull requests—our preferred measure of productivity for the Microsoft experiment—we see mixed results at Accenture.” |
| O5 | number of commits | percentage of the pre-treatment mean | neutral | performance | output_count | productivity_time | worker | Count of tracked code changes in version control. | p. 13 ✓ “We also look at the effect of Copilot on the number of commits and builds, which are more likely to be directly controlled by individual developers.” |
| O6 | total number of successful builds | percentage of the pre-treatment mean | up | performance | output_count | productivity_time | worker | Count of successful compilations tracked through software development tools. | p. 13 ✓ “For this reason, our primary effects of interest here are the effects on the total number of successful builds.” |
| O7 | cumulative rate of adoption | percentage | up | behaviour |  | adoption_usage | worker | Share of developers signing up for and using GitHub Copilot. | p. 7 ✓ “Figure 1. Cumulative adoption of copilot for Microsoft experiment. This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group” |
| O8 | cumulative adoption rate | percentage | up | behaviour |  | adoption_usage | worker | Share of developers signing up for and using GitHub Copilot. | p. 9 ✓ “Figure 2. Cumulative adoption of Copilot for Accenture experiment. This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | tot | Table 3 | In Microsoft software development, Microsoft Treatment versus Microsoft Control on total number of pull requests. | p. 11 ✓ “Table 3. Impact of Copilot on productivity in the Microsoft experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | tot | Table 3 | In Microsoft software development, Microsoft Treatment versus Microsoft Control on number of successful builds. | p. 11 ✓ “Table 3. Impact of Copilot on productivity in the Microsoft experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | tot | Table 3 | In Microsoft software development, Microsoft Treatment versus Microsoft Control on number of lines of code changed. | p. 11 ✓ “Table 3. Impact of Copilot on productivity in the Microsoft experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E4 | T2 | T3 vs T2 | O4 | full sample |  | ai_vs_no_ai | tot | Table 4 | In Accenture software development, Accenture Treatment versus Accenture Control on number of pull requests. | p. 12 ✓ “Table 4. Impact of Copilot on productivity in the Accenture experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E5 | T2 | T3 vs T2 | O5 | full sample |  | ai_vs_no_ai | tot | Table 4 | In Accenture software development, Accenture Treatment versus Accenture Control on number of commits. | p. 12 ✓ “Table 4. Impact of Copilot on productivity in the Accenture experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E6 | T2 | T3 vs T2 | O6 | full sample |  | ai_vs_no_ai | tot | Table 4 | In Accenture software development, Accenture Treatment versus Accenture Control on total number of successful builds. | p. 12 ✓ “Table 4. Impact of Copilot on productivity in the Accenture experiment. This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures” |
| E7 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Figure 1 | In Microsoft software development, Microsoft Treatment versus Microsoft Control on cumulative rate of adoption. | p. 7 ✓ “Figure 1. Cumulative adoption of copilot for Microsoft experiment. This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group” |
| E8 | T2 | T3 vs T2 | O8 | full sample |  | ai_vs_no_ai | itt | Figure 2 | In Accenture software development, Accenture Treatment versus Accenture Control on cumulative adoption rate. | p. 9 ✓ “Figure 2. Cumulative adoption of Copilot for Accenture experiment. This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control” |

## b. The exhibits as printed

### Table 1 (p. 5) — Table 1. Summary statistics.

Cells found on the page: 0/0 (empty).



*Notes:* The table presents summary statistics for our outcome variables as well as (varying only at the developer level and not across time) a dummy for whether the developer was assigned to be allowed access to Copilot (“Treatment”) and whether by the final week in our data the developer had used Copilot at least once (“Adoption By Last Period”). Note that our sample includes post-experimental periods for Panel A, and hence developers who are not treated may have adopted Copilot by the last period.

### Table 2 (p. 8) — Table 2. Treatment/control balance table for pre-experiment outcomes.

Cells found on the page: 0/0 (empty).



*Notes:* The table presents the mean values of our primary outcome variables during the pre-experiment phase, separately for both treatment and control groups. Additionally, it includes the P-value from the t-test assessing the mean difference between treatment and control. To the extent that the randomization was successful, we would expect to not reject the null of a zero difference between treatment and control in any row.

### Table 3 (p. 11) — Table 3. Impact of Copilot on productivity in the Microsoft experiment.

Cells found on the page: 0/0 (empty).



*Notes:* This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures (one per row.) All estimates are expressed as percentages of the pre-treatment mean, and parentheses refer to standard errors clustered at the developer level. The first column (“IV1”) gives results from a linear regression of the outcome on a dummy for Copilot usage and time fixed effects; the usage dummy has been instrumented by a dummy indicating assignment to the treatment group. The second column (“IV2”) supplements pre-experimental data, adds developer fixed effects, and instruments with a dummy that turns on for developers in the treatment group only after the start of the experiment. Finally, the third column (“SLATE”) is like “IV2” except that we interact the previous instrument with predicted ‘compliance,’ i.e., predicted differences in uptake between control and treatment groups. Effectively, the SLATE specification weights periods with large differences in uptake more heavily than other periods. * 10%, ** 5%, *** 1%.

### Table 4 (p. 12) — Table 4. Impact of Copilot on productivity in the Accenture experiment.

Cells found on the page: 0/0 (empty).



*Notes:* This table gives the estimated impact of the adoption of GitHub Copilot on various productivity measures (one per row.) All estimates are expressed as percentages of the pre-treatment mean, and parentheses refer to standard errors clustered at the developer level. The first column (“IV1”) gives results from a linear regression of the outcome on a dummy for Copilot usage and time fixed effects; the usage dummy has been instrumented by a dummy indicating assignment to the treatment group. The second column (“IV2”) supplements pre-experimental data, adds developer fixed effects, and instruments with a dummy that turns on for developers in the treatment group only after the start of the experiment. Finally, the third sixth column (“SLATE”) is like “IV2” except that we interact the previous instrument with predicted compliance. * 10%, ** 5%, *** 1%.

### Figure 1 (p. 7) — Figure 1. Cumulative adoption of copilot for Microsoft experiment.

This graph shows the cumulative rate of adoption across time for software developers at Microsoft in both the treatment and control group over the course of the experiment.

### Figure 2 (p. 9) — Figure 2. Cumulative adoption of Copilot for Accenture experiment.

This graph shows the cumulative adoption rate across time for software developers at Accenture in both the treatment and control over the course of the experiment.

### Figure A1 (p. 15) — Figure A1. Screenshot of the e-mail sent to participants in the Microsoft experiment.

Screenshot of experimental treatment email.

### Numbers stated in the text

- p. 2 ✓ “These experiments randomly assigned access to Copilot (a coding assistant developed by GitHub in collaboration with OpenAI) to about two thousand software developers.” — Total sample size
- p. 3 ✓ “The Microsoft experiment started in September 2022 and included 1,663 developers.” — Microsoft experiment sample size
- p. 3 ✓ “The Accenture experiment started in July 2022 and included 311 developers.” — Accenture experiment sample size
- p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” — Estimated increase in pull requests
- p. 3 ✓ “Peng et al. (2023) hired 95 professional programmers to develop an HTTP server in JavaScript.” — Related literature sample size
- p. 3 ✓ “The group that used GitHub Copilot completed the task 55.8% faster, yet there was no effect on whether the task was completed.” — Related literature completion time effect
- p. 3 ✓ “Programmers achieved a 27% increase in speed, whereas nonprogrammers reached performance levels comparable to experienced programmers with the assistance of GPT-3.” — Related literature speed increase
- p. 4 ✓ “For customer support via chat interfaces, Brynjolfsson, Li, and Raymond (2023) found that access to an AI-based conversational assistant increases the productivity of customer support agents (measured as issues resolved per hour) by 14% on average.” — Related literature productivity increase
- p. 4 ✓ “In a laboratory experiment on consultants employed by Boston Consulting Group, Dell’Acqua et al. (2023) found that productivity on 18 tasks designed to mimic the day-to-day work at a consulting company increased by 12% to 25%.” — Related literature productivity increase
- p. 6 ✓ “The experiment at Microsoft started in the first week of September 2022, involving a sample size of 1,749 developers, of which 50.3% were randomly selected to be given access to Github Copilot.” — Microsoft experiment initial sample and treatment arm size
- p. 6 ✓ “As shown in Figure 1, during the first two weeks of the experiment, only 8.6% of the treated group signed up for GitHub Copilot.” — Initial adoption rate in Microsoft treatment group
- p. 6 ✓ “These additional emails increased the take-up rate to 35% within two weeks of being sent.” — Increased adoption rate in Microsoft treatment group
- p. 6 ✓ “The initial compliance in the control group was not perfect, with 1.2% of individuals in the control group adopting Copilot.” — Initial adoption rate in Microsoft control group
- p. 7 ✓ “By September 2023, adoption in the control group had reached a similar level (50%) as in the treated group (65%).” — Long-term adoption rates in control and treatment groups
- p. 8 ✓ “Randomization occurred at the developer level with 60% of developers assigned to the treatment group.” — Treatment assignment probability in Accenture experiment
- p. 8 ✓ “We drop developers if their data is always missing (54 participants who do not actively participate in software development) and those who left the company (4 participants), leaving us with a sample of 311 developers.” — Sample attrition and final sample size in Accenture experiment
- p. 8 ✓ “As reported in Figure 2, treated developers adopted Copilot rapidly, with an adoption rate of 57% two months after the experiment.” — Adoption rate in Accenture treatment group
- p. 10 ✓ “Due to the fat right tail that these variables take on, we winsorize them at the 5th and 95th percentile.” — Winsorization cutoffs for outcome variables
- p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” — Estimated upper bound effect on pull requests and builds
- p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” — Estimated effect on lines of code changed
- p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” — Estimated IV effects on pull requests at Accenture
- p. 13 ✓ “As for the Microsoft experiment, the SLATE specification2 increases precision by focusing on periods in which the instrument is maximally predictive of Copilot adoption; hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” — Estimated SLATE effect on pull requests at Accenture
- p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2)” — Estimated IV1 effect on commits at Accenture
- p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” — Estimated effect range on successful builds at Accenture
- p. 13 ✓ “While these effects seem large, they are still quite imprecisely estimated, with standard errors as large as 28% of the pretreatment mean.” — Standard error of the effect on successful builds

## c. The estimates mapped to the estimands

### E1 — In Microsoft software development, Microsoft Treatment versus Microsoft Control on total number of pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_IV1 | robustness | Table 3, col IV1, row Total number of pull requests | IV regression of outcome on Copilot usage dummy with time fixed effects |  |  |  |  |  |  |  | 17.58 | 17.58 | percent_change | percent | 12.38 |  |  |  |  | developer | p. 6 ✓ “total number of pull requests” |  |
| E1_IV2 | robustness | Table 3, col IV2, row Total number of pull requests | IV regression supplemented with pre-experimental data and developer fixed effects |  |  |  |  |  |  |  | 12.92* | 12.92 | percent_change | percent | 7.23 |  |  | * |  | developer | p. 11 ✗ “12.92* (7.23)” | p. 3 ✓ “Our preliminary results provide suggestive evidence that developers at both companies became more productive after adopting Copilot, completing 12.92% to 21.83% more pull requests per week at Microsoft and 7.51% to 8.69% at Accenture (depending on specification).” |
| E1_SLATE | main | Table 3, col SLATE, row Total number of pull requests | IV2 specification weighting periods based on predicted differences in uptake (SLATE) |  |  |  |  |  |  |  | 21.83* | 21.83 | percent_change | percent | 11.23 |  |  | * |  | developer | p. 11 ✗ “21.83* (11.23)” | p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |

*Why E1_SLATE is the main estimate:* The text highlights the SLATE column to state the main estimated increase.

### E2 — In Microsoft software development, Microsoft Treatment versus Microsoft Control on number of successful builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_IV1 | robustness | Table 3, col IV1, row Number of successful builds | IV regression of outcome on Copilot usage dummy with time fixed effects |  |  |  |  |  |  |  | 10.35 | 10.35 | percent_change | percent | 14.54 |  |  |  |  | developer | p. 6 ✓ “number of successful builds” |  |
| E2_IV2 | robustness | Table 3, col IV2, row Number of successful builds | IV regression supplemented with pre-experimental data and developer fixed effects |  |  |  |  |  |  |  | 2.19 | 2.19 | percent_change | percent | 9.47 |  |  |  |  | developer | p. 11 ✗ “2.19 (9.47)” |  |
| E2_SLATE | main | Table 3, col SLATE, row Number of successful builds | IV2 specification weighting periods based on predicted differences in uptake (SLATE) |  |  |  |  |  |  |  | 22.01 | 22.01 | percent_change | percent | 13.91 |  |  |  |  | developer | p. 11 ✗ “22.01 (13.91)” | p. 12 ✓ “In the SLATE column, we find evidence that the total number of pull requests may increase by as much as 22%, with similar-sized changes in the total number of builds.” |

*Why E2_SLATE is the main estimate:* The text references the SLATE specification results for similar-sized changes in builds.

### E3 — In Microsoft software development, Microsoft Treatment versus Microsoft Control on number of lines of code changed.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_IV1 | robustness | Table 3, col IV1, row Number of lines of code changed | IV regression of outcome on Copilot usage dummy with time fixed effects |  |  |  |  |  |  |  | 9.38 | 9.38 | percent_change | percent | 6.55 |  |  |  |  | developer | p. 6 ✓ “number of lines of code changed” |  |
| E3_IV2 | robustness | Table 3, col IV2, row Number of lines of code changed | IV regression supplemented with pre-experimental data and developer fixed effects |  |  |  |  |  |  |  | 5.79 | 5.79 | percent_change | percent | 4.25 |  |  |  |  | developer | p. 11 ✗ “5.79 (4.25)” |  |
| E3_SLATE | main | Table 3, col SLATE, row Number of lines of code changed | IV2 specification weighting periods based on predicted differences in uptake (SLATE) |  |  |  |  |  |  |  | 11.12* | 11.12 | percent_change | percent | 6.38 |  |  | * |  | developer | p. 11 ✗ “11.12* (6.38)” | p. 12 ✓ “We also find an 11% increase in the number of lines of code changed, suggesting that developers are not simply dividing up the same amount of work into more pull requests.” |

*Why E3_SLATE is the main estimate:* The text directly references the 11% estimate from the SLATE specification.

### E4 — In Accenture software development, Accenture Treatment versus Accenture Control on number of pull requests.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_IV1 | robustness | Table 4, col IV1, row Number of pull requests | IV regression of outcome on Copilot usage dummy with time fixed effects |  |  |  |  |  |  |  | 7.75 | 7.75 | percent_change | percent | 5.48 |  |  |  |  | developer | p. 12 ✓ “number of pull requests” | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |
| E4_IV2 | robustness | Table 4, col IV2, row Number of pull requests | IV regression supplemented with pre-experimental data and developer fixed effects |  |  |  |  |  |  |  | 7.51 | 7.51 | percent_change | percent | 5.09 |  |  |  |  | developer | p. 12 ✗ “7.51 (5.09)” | p. 13 ✓ “IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these effects are not statistically significant.” |
| E4_SLATE | main | Table 4, col SLATE, row Number of pull requests | IV2 specification weighting periods based on predicted differences in uptake (SLATE) |  |  |  |  |  |  |  | 8.69** | 8.69 | percent_change | percent | 4.39 |  |  | ** |  | developer | p. 12 ✗ “8.69** (4.39)” | p. 13 ✓ “As for the Microsoft experiment, the SLATE specification2 increases precision by focusing on periods in which the instrument is maximally predictive of Copilot adoption; hence, the SLATE estimate of 8.69% is statistically significant at the 5% level.” |

*Why E4_SLATE is the main estimate:* The SLATE specification is identified in the text as the one yielding a statistically significant precision-enhanced estimate.

### E5 — In Accenture software development, Accenture Treatment versus Accenture Control on number of commits.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_IV1 | robustness | Table 4, col IV1, row Number of commits | IV regression of outcome on Copilot usage dummy with time fixed effects |  |  |  |  |  |  |  | 51.52* | 51.52 | percent_change | percent | 27.6 |  |  | * |  | developer | p. 12 ✗ “Number of commits 51.52* (27.60)” | p. 13 ✓ “We find a large positive effect of 51% on commits in IV1, but this result may be driven by a slight imbalance of randomization across the pre-experiment number of commits (see Table 2)” |
| E5_IV2 | robustness | Table 4, col IV2, row Number of commits | IV regression supplemented with pre-experimental data and developer fixed effects |  |  |  |  |  |  |  | 6.94 | 6.94 | percent_change | percent | 17.2 |  |  |  |  | developer | p. 12 ✗ “6.94 (17.20)” |  |
| E5_SLATE | main | Table 4, col SLATE, row Number of commits | IV2 specification weighting periods based on predicted differences in uptake (SLATE) |  |  |  |  |  |  |  | 1.05 | 1.05 | percent_change | percent | 20.3 |  |  |  |  | developer | p. 12 ✗ “1.05 (20.30)” |  |

*Why E5_SLATE is the main estimate:* SLATE incorporates pre-experimental controls and is treated as the preferred overarching specification in the text.

### E6 — In Accenture software development, Accenture Treatment versus Accenture Control on total number of successful builds.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_IV1 | robustness | Table 4, col IV1, row Total number of successful builds | IV regression of outcome on Copilot usage dummy with time fixed effects |  |  |  |  |  |  |  | 107.01*** | 107.01 | percent_change | percent | 28.0 |  |  | *** |  | developer | p. 13 ✓ “total number of successful builds” | p. 13 ✓ “While these effects seem large, they are still quite imprecisely estimated, with standard errors as large as 28% of the pretreatment mean.” |
| E6_IV2 | robustness | Table 4, col IV2, row Total number of successful builds | IV regression supplemented with pre-experimental data and developer fixed effects |  |  |  |  |  |  |  | 84.77*** | 84.77 | percent_change | percent | 19.34 |  |  | *** |  | developer | p. 12 ✗ “84.77*** (19.34)” |  |
| E6_SLATE | main | Table 4, col SLATE, row Total number of successful builds | IV2 specification weighting periods based on predicted differences in uptake (SLATE) |  |  |  |  |  |  |  | 84.34*** | 84.34 | percent_change | percent | 19.16 |  |  | *** |  | developer | p. 12 ✗ “84.34*** (19.16)” | p. 13 ✓ “The estimates vary from an 84% increase in builds to a 107% increase in builds.” |

*Why E6_SLATE is the main estimate:* The text refers directly to the approximately 84% estimate, and SLATE is the generally preferred specification.

### E7 — In Microsoft software development, Microsoft Treatment versus Microsoft Control on cumulative rate of adoption.

*No estimate mapped.*

### E8 — In Accenture software development, Accenture Treatment versus Accenture Control on cumulative adoption rate.

*No estimate mapped.*

### Estimands without a number

- E7: Figure 1 shows cumulative adoption curves over time but does not report a single treatment effect point estimate.
- E8: Figure 2 shows cumulative adoption curves over time but does not report a single treatment effect point estimate.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| identification_strategy | "instrumental_variable" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 9 ✓) |
| period_start_year | 2022 (p. 3 ✓) |
| period_start_month | 7 |
| period_end_year | 2023 (p. 8 ✓) |
| period_end_month | 11 |
| sample_size | 1974 (p. 3 ✓) |
| preregistered | "not_stated" (p. 3 ✓) |
| incentivized | "not_stated" (p. 6 ✓) |
| focus_topic | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Two field RCTs at Microsoft and Accenture. Sample size is calculated as 1663 + 311 = 1974 based on page 3 numbers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Microsoft software development" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "15" (p. 6 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Microsoft software development." |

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
| arm_description | "No initial access to GitHub Copilot or communication regarding the tool." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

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
| arm_description | "Option to sign up for GitHub Copilot, introduced via email with details on its potential impact on coding tasks." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Accenture software development" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Accenture software development." |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Accenture Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✗) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "No access to GitHub Copilot." (p. 8 ✗) |
| arm_notes | null |
| ai_model | null (p. 8 ✗) |
| ai_role | "none" (p. 8 ✗) |
| is_agentic | null (p. 8 ✗) |
| ai_measure | null (p. 8 ✗) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Accenture Treatment" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "software developers at Accenture" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Southeast Asia"] (p. 8 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Option to sign up for GitHub Copilot, a training session on how to use it, and manager encouragement." (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 24 result row(s) (6 reference-arm rows, 12 marked main). Quotes found: 92/119.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C | total number of pull requests | full sample |  | robustness |  |  |  |  | 17.58 | 12.38 |  | Table 3, col IV1, row Total number of pull requests |
| T1 | T1 | C | total number of pull requests | full sample |  | robustness |  |  |  |  | 12.92* | 7.23 | * | Table 3, col IV2, row Total number of pull requests |
| T1 | C |  | total number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SLATE, row Total number of pull requests |
| T1 | T1 | C | total number of pull requests | full sample |  | main | ✓ |  |  |  | 21.83* | 11.23 | * | Table 3, col SLATE, row Total number of pull requests |
| T1 | T1 | C | number of successful builds | full sample |  | robustness |  |  |  |  | 10.35 | 14.54 |  | Table 3, col IV1, row Number of successful builds |
| T1 | T1 | C | number of successful builds | full sample |  | robustness |  |  |  |  | 2.19 | 9.47 |  | Table 3, col IV2, row Number of successful builds |
| T1 | C |  | number of successful builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SLATE, row Number of successful builds |
| T1 | T1 | C | number of successful builds | full sample |  | main | ✓ |  |  |  | 22.01 | 13.91 |  | Table 3, col SLATE, row Number of successful builds |
| T1 | T1 | C | number of lines of code changed | full sample |  | robustness |  |  |  |  | 9.38 | 6.55 |  | Table 3, col IV1, row Number of lines of code changed |
| T1 | T1 | C | number of lines of code changed | full sample |  | robustness |  |  |  |  | 5.79 | 4.25 |  | Table 3, col IV2, row Number of lines of code changed |
| T1 | C |  | number of lines of code changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col SLATE, row Number of lines of code changed |
| T1 | T1 | C | number of lines of code changed | full sample |  | main | ✓ |  |  |  | 11.12* | 6.38 | * | Table 3, col SLATE, row Number of lines of code changed |
| T2 | T3 | T2 | number of pull requests | full sample |  | robustness |  |  |  |  | 7.75 | 5.48 |  | Table 4, col IV1, row Number of pull requests |
| T2 | T3 | T2 | number of pull requests | full sample |  | robustness |  |  |  |  | 7.51 | 5.09 |  | Table 4, col IV2, row Number of pull requests |
| T2 | T2 |  | number of pull requests | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SLATE, row Number of pull requests |
| T2 | T3 | T2 | number of pull requests | full sample |  | main | ✓ |  |  |  | 8.69** | 4.39 | ** | Table 4, col SLATE, row Number of pull requests |
| T2 | T3 | T2 | number of commits | full sample |  | robustness |  |  |  |  | 51.52* | 27.6 | * | Table 4, col IV1, row Number of commits |
| T2 | T3 | T2 | number of commits | full sample |  | robustness |  |  |  |  | 6.94 | 17.2 |  | Table 4, col IV2, row Number of commits |
| T2 | T2 |  | number of commits | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SLATE, row Number of commits |
| T2 | T3 | T2 | number of commits | full sample |  | main | ✓ |  |  |  | 1.05 | 20.3 |  | Table 4, col SLATE, row Number of commits |
| T2 | T3 | T2 | total number of successful builds | full sample |  | robustness |  |  |  |  | 107.01*** | 28.0 | *** | Table 4, col IV1, row Total number of successful builds |
| T2 | T3 | T2 | total number of successful builds | full sample |  | robustness |  |  |  |  | 84.77*** | 19.34 | *** | Table 4, col IV2, row Total number of successful builds |
| T2 | T2 |  | total number of successful builds | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col SLATE, row Total number of successful builds |
| T2 | T3 | T2 | total number of successful builds | full sample |  | main | ✓ |  |  |  | 84.34*** | 19.16 | *** | Table 4, col SLATE, row Total number of successful builds |

### Checks: 35 failing, 19 warnings

- **fail** `tasks[1].arms[0].control_type` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].arm_description` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[0].results[1].effect` quote_not_found: quote not found in the PDF text (p. 11): "12.92* (7.23) | Our preliminary results provide suggestive evidence that developers at both companies became more produc"
- **fail** `tasks[0].results[3].effect` quote_not_found: quote not found in the PDF text (p. 11): "21.83* (11.23) | In the SLATE column, we find evidence that the total number of pull requests may increase by as much as"
- **fail** `tasks[0].results[5].stats` quote_not_found: quote not found in the PDF text (p. 11): "2.19 (9.47)"
- **fail** `tasks[0].results[5].effect` quote_not_found: quote not found in the PDF text (p. 11): "2.19 (9.47)"
- **fail** `tasks[0].results[7].effect` quote_not_found: quote not found in the PDF text (p. 11): "22.01 (13.91) | In the SLATE column, we find evidence that the total number of pull requests may increase by as much as "
- **fail** `tasks[0].results[9].stats` quote_not_found: quote not found in the PDF text (p. 11): "5.79 (4.25)"
- **fail** `tasks[0].results[9].effect` quote_not_found: quote not found in the PDF text (p. 11): "5.79 (4.25)"
- **fail** `tasks[0].results[11].effect` quote_not_found: quote not found in the PDF text (p. 11): "11.12* (6.38) | We also find an 11% increase in the number of lines of code changed, suggesting that developers are not "
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 12): "7.51 (5.09) | IV1 and IV2 estimates suggest an increase in the number of pull requests by 7.75% and 7.51%, but these eff"
- **fail** `tasks[1].results[2].stats` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[3].effect` quote_not_found: quote not found in the PDF text (p. 12): "8.69** (4.39) | As for the Microsoft experiment, the SLATE specification2 increases precision by focusing on periods in "
- **fail** `tasks[1].results[4].effect` quote_not_found: quote not found in the PDF text (p. 12): "Number of commits 51.52* (27.60) | We find a large positive effect of 51% on commits in IV1, but this result may be driv"
- **fail** `tasks[1].results[5].stats` quote_not_found: quote not found in the PDF text (p. 12): "6.94 (17.20)"
- **fail** `tasks[1].results[5].effect` quote_not_found: quote not found in the PDF text (p. 12): "6.94 (17.20)"
- **fail** `tasks[1].results[6].stats` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[7].stats` quote_not_found: quote not found in the PDF text (p. 12): "1.05 (20.30)"
- **fail** `tasks[1].results[7].effect` quote_not_found: quote not found in the PDF text (p. 12): "1.05 (20.30)"
- **fail** `tasks[1].results[9].stats` quote_not_found: quote not found in the PDF text (p. 12): "84.77*** (19.34)"
- **fail** `tasks[1].results[9].effect` quote_not_found: quote not found in the PDF text (p. 12): "84.77*** (19.34)"
- **fail** `tasks[1].results[10].stats` quote_not_found: quote not found in the PDF text (p. 8): "no developers in the control group were granted access to GitHub Copilot."
- **fail** `tasks[1].results[11].effect` quote_not_found: quote not found in the PDF text (p. 12): "84.34*** (19.16) | The estimates vary from an 84% increase in builds to a 107% increase in builds."
- **fail** `study.sample_size` number_not_in_quote: sample_size = 1974 does not appear in its quote
- **fail** `tasks[0].results[0].effect:effect_value` number_not_in_quote: effect_value = 17.58 does not appear in its quote
- **fail** `tasks[0].results[0].effect:se` number_not_in_quote: se = 12.38 does not appear in its quote
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = 10.35 does not appear in its quote
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 14.54 does not appear in its quote
- **fail** `tasks[0].results[8].effect:effect_value` number_not_in_quote: effect_value = 9.38 does not appear in its quote
- **fail** `tasks[1].results[0].effect:se` number_not_in_quote: se = 5.48 does not appear in its quote
- **fail** `tasks[1].results[8].effect:effect_value` number_not_in_quote: effect_value = 107.01 does not appear in its quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 6.55 is on the cited page but not in the quote
- **warn** `estimates[E1_IV1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV1', 'row': 'Total number of pull requests', 'page': 11}
- **warn** `estimates[E1_IV2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV2', 'row': 'Total number of pull requests', 'page': 11}
- **warn** `estimates[E1_SLATE]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'SLATE', 'row': 'Total number of pull requests', 'page': 11}
- **warn** `estimates[E2_IV1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV1', 'row': 'Number of successful builds', 'page': 11}
- **warn** `estimates[E2_IV2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV2', 'row': 'Number of successful builds', 'page': 11}
- **warn** `estimates[E2_SLATE]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'SLATE', 'row': 'Number of successful builds', 'page': 11}
- **warn** `estimates[E3_IV1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV1', 'row': 'Number of lines of code changed', 'page': 11}
- **warn** `estimates[E3_IV2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'IV2', 'row': 'Number of lines of code changed', 'page': 11}
- **warn** `estimates[E3_SLATE]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'SLATE', 'row': 'Number of lines of code changed', 'page': 11}
- **warn** `estimates[E4_IV1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV1', 'row': 'Number of pull requests', 'page': 12}
- **warn** `estimates[E4_IV2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV2', 'row': 'Number of pull requests', 'page': 12}
- **warn** `estimates[E4_SLATE]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'SLATE', 'row': 'Number of pull requests', 'page': 12}
- **warn** `estimates[E5_IV1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV1', 'row': 'Number of commits', 'page': 12}
- **warn** `estimates[E5_IV2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV2', 'row': 'Number of commits', 'page': 12}
- **warn** `estimates[E5_SLATE]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'SLATE', 'row': 'Number of commits', 'page': 12}
- **warn** `estimates[E6_IV1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV1', 'row': 'Total number of successful builds', 'page': 12}
- **warn** `estimates[E6_IV2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'IV2', 'row': 'Total number of successful builds', 'page': 12}
- **warn** `estimates[E6_SLATE]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'SLATE', 'row': 'Total number of successful builds', 'page': 12}
