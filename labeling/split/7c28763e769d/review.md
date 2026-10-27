# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-10-27 16:43 with gemini-3.1-pro-preview, prompt version 077f376edb; 79,835 input and 50,917 output tokens, about $0.77. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Occupation-specific writing tasks | 20- to 30-min assignments designed to resemble real tasks performed in occupations such as marketers, grant writers, consultants, data analysts, human resource professionals, and managers. | 453 experienced, college-educated professionals on the survey platform Prolific | p. 1 ✓ “In a preregistered online experiment, we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Overleaf control | instructed to register for the LaTeX editor Overleaf | professionals | 235 | p. 2 ✓ “Table 1. Descriptive statistics... Occupation: HR professional \| 235” | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant between the two groups.” |
| T1 | T1 |  |  | ChatGPT treatment | instructed to register for ChatGPT and permitted to use it | professionals | 218 | p. 2 ✓ “Table 1. Descriptive statistics... Occupation: HR professional \| 218” | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| O1 | Time taken | minutes | down | productivity_time | performance | worker | self-reported and objective measures | p. 1 ✓ “In addition to output quality evaluations, we collected self-reported and objective measures of participants’ time spent on the tasks” |
| O2 | Average grade | 1 to 7 scale | up | productivity_quality | performance | output | assessed by blinded experienced professionals | p. 1 ✓ “Output quality was assessed by blinded experienced professionals working in the same occupations... Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7” |
| O3 | Job satisfaction | SDs | up | secondary_outcome | subjective | worker | self-report survey | p. 4 ✓ “We used a battery of questions to assess their subjective reactions to encountering the technology. As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT” |
| O4 | Self-efficacy | SDs | up | secondary_outcome | subjective | worker | self-report survey | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| O5 | Worried about replacement | 1 to 10 scale | neutral | secondary_outcome | subjective | worker | self-report survey | p. 5 ✓ “The first question was 'How worried are you about workers in your occupation being replaced by AI?'” |
| O6 | Excited about enhancement | 1 to 10 scale | up | secondary_outcome | subjective | worker | self-report survey | p. 5 ✓ “The second was 'How optimistic are you that AI may make workers in your occupation more productive?'” |
| O7 | Overall optimism | 1 to 10 scale | up | secondary_outcome | subjective | worker | self-report survey | p. 5 ✓ “The third was 'How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic).'” |
| O8 | Usage of ChatGPT in actual job | percentage | up | adoption_usage | behaviour | worker | self-report in follow-up surveys | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | linear and convex incentive schemes | second task (post-treatment) | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Time taken, for linear and convex incentive schemes, at second task (post-treatment) | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” |
| E2 | T1 | T1 vs C | O2 | linear and convex incentive schemes | second task (post-treatment) | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Average grade, for linear and convex incentive schemes, at second task (post-treatment) | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E3 | T1 | T1 vs C | O2 | third incentive arm (fixed effort) | second task (post-treatment) | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Average grade, for third incentive arm (fixed effort), at second task (post-treatment) | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs” |
| E4 | T1 | T1 vs C | O1 | across the initial grade distribution | second task (post-treatment) | interaction | itt | Fig. 2 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Time taken, for across the initial grade distribution, at second task (post-treatment) | p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades and 10-min decreases in time spent” |
| E5 | T1 | T1 vs C | O2 | across the initial grade distribution | second task (post-treatment) | interaction | itt | Fig. 2 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Average grade, for across the initial grade distribution, at second task (post-treatment) | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14” |
| E6 | T1 | T1 vs C | O3 | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Job satisfaction, for full sample, at post-treatment | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| E7 | T1 | T1 vs C | O4 | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Self-efficacy, for full sample, at post-treatment | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| E8 | T1 | T1 vs C | O5 | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Worried about replacement, for full sample, at post-treatment | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E9 | T1 | T1 vs C | O6 | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Excited about enhancement, for full sample, at post-treatment | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E10 | T1 | T1 vs C | O7 | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Overall optimism, for full sample, at post-treatment | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| E11 | T1 | T1 vs C | O3 | full sample | 2-week and 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Job satisfaction, for full sample, at 2-week and 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E12 | T1 | T1 vs C | O4 | full sample | 2-week and 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Self-efficacy, for full sample, at 2-week and 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E13 | T1 | T1 vs C | O5 | full sample | 2-week and 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Worried about replacement, for full sample, at 2-week and 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E14 | T1 | T1 vs C | O6 | full sample | 2-week and 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Excited about enhancement, for full sample, at 2-week and 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E15 | T1 | T1 vs C | O7 | full sample | 2-week and 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Overall optimism, for full sample, at 2-week and 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E16 | T1 | T1 vs C | O8 | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Usage of ChatGPT in actual job, for full sample, at 2-week follow-up | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants” |
| E17 | T1 | T1 vs C | O8 | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Usage of ChatGPT in actual job, for full sample, at 2-month follow-up | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week” |

## b. The exhibits as printed

### Table 1 (p. 2) — Descriptive statistics.

Cells found on the page: 60/60 (table_cells).

| Variable | N (control) | Mean (control) | N (treatment) | Mean (treatment) | Difference |
|---|---|---|---|---|---|
| Annual salary in main job ($) | 234 | 67,764 | 213 | 71,938 | 4173 |
| Years of tenure in occupation | 234 | 10.49 | 215 | 10.07 | –0.43 |
| Employed | 226 | 91% | 210 | 96% | 5.0%** |
| Occupation: HR professional | 235 | 6% | 218 | 11% | 4.6%* |
| Occupation: business consultant | 235 | 13% | 218 | 11% | –1.3% |
| Occupation: data analyst | 235 | 11% | 218 | 11% | –0.0% |
| Occupation: grant writer | 235 | 16% | 218 | 17% | 1.2% |
| Occupation: manager | 235 | 43% | 218 | 41% | –1.7% |
| Occupation: marketer | 235 | 11% | 218 | 9% | –2.3% |
| Time spent (task 1, min) | 227 | 26.10 | 212 | 26.58 | 0.47 |
| Average grade (task 1) | 233 | 3.63 | 211 | 3.77 | 0.15 |
| Job satisfaction (task 1, scale of 1 to 10) | 234 | 6.30 | 215 | 6.34 | 0.04 |
| Self-efficacy (task 1, scale of 1 to 10) | 234 | 6.89 | 215 | 6.90 | 0.01 |

*Notes:* This table presents descriptive statistics for our sample. We recode salary reports of >$500,000 to missing (affects two observations). “Employed” includes full-time and part-time employment. *P < 0.10; ** P < 0.05.

### Fig. 1 (p. 3) — Treatment effects on productivity.

Presents treatment effects on productivity metrics, specifically time taken (decreases) and average grades (increases) between control and treatment groups.

| label | value |
|---|---|
| Treatment Effect (Time Taken) | -0.75 SDs |
| 95% CI (Time Taken) | [-0.55, -0.95] |
| Control, Mean (Minutes Spent) | 27 |
| Treatment, Mean (Minutes Spent) | 17 |
| Treatment Effect (Average Grades) | 0.41 SDs |
| 95% CI (Average Grades) | [0.23, 0.59] |
| Control: Mean (Second-Task Grade) | 3.802 |
| Treatment: Mean (Second-Task Grade) | 4.53 |

Numbers found on the page: 8/8.

### Fig. 2 (p. 4) — Effects on grades and time across the initial grade distribution.

Displays the effects of treatment on task 2 grades and time taken plotted across the initial grade distribution (task 1), comparing control and treatment slopes.

| label | value |
|---|---|
| Control Slope | 0.414 |
| Change in Slope | -0.272 |
| 95% CI on Change | [-0.14, -0.405] |

Numbers found on the page: 3/3.

### Fig. 3 (p. 5) — Job satisfaction, self-efficacy, and beliefs about automation.

Illustrates the treatment effects on job satisfaction, self-efficacy, and three different beliefs about automation.

| label | value |
|---|---|
| Treatment Effect (Job Satisfaction) | 0.47 SDs |
| 95% CI (Job Satisfaction) | [0.29, 0.65] |
| Treatment Effect (Self-Efficacy) | 0.19 SDs |
| 95% CI (Self-Efficacy) | [-0.01, 0.39] |
| diff (Worried About Replacement) | 0.266 SDs |
| p-value (Worried About Replacement) | 0.005 |
| diff (Excited About Enhancement) | 0.379 SDs |
| p-value (Excited About Enhancement) | 0.000 |
| diff (Overall Optimism) | 0.206 SDs |
| p-value (Overall Optimism) | 0.029 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 1 ✓ “In a preregistered online experiment, we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks ( 21).” — Sample size and task structure.
- p. 1 ✓ “They received a base payment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour.” — Incentive payments provided to participants.
- p. 1 ✓ “Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7 (22).” — Scale of grading used by evaluators.
- p. 1 ✓ “Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correlation of 0.44 (23).” — Number of evaluators and correlation of scores.
- p. 1 ✓ “We randomly assigned 50% of participants to the treatment group and 50% to the control group.” — Proportion of participants randomly assigned to arms.
- p. 1 ✓ “The control group was not told they could use Overleaf on the second task and <5% of participants subsequently reported using it.” — Usage of the control condition tool.
- p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” — Attrition percentages per group.
- p. 2 ✓ “In the treatment group, 92% of treated participants successfully registered for ChatGPT, and 80% chose to use it on the second task (25).” — Registration and usage rate of ChatGPT among the treated arm.
- p. 2 ✓ “Users gave it an average self-assessed usefulness score of 4.4 out of 5.” — Participant rating of the tool's usefulness.
- p. 2 ✓ “Before treatment, 70% of our participants had heard of ChatGPT and 32% had used it before.” — Pretreatment knowledge and prior experience with ChatGPT.
- p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” — Effect of treatment on time spent completing the task.
- p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” — Effect of treatment on task performance and grade.
- p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” — Effect of treatment on grades in the fixed-time incentive arm.
- p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task, holding the evaluator constant.” — Correlation in control group performance across tasks.
- p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” — Change in performance correlation in the treatment arm.
- p. 3 ✓ “In the treatment group, 33% of participants reported submitting ChatGPT’s initial output without editing it, and 53% reported editing before submitting.” — Proportion of editing behaviors among participants using ChatGPT.
- p. 3 ✓ “However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min (27).” — Time spent actively editing the text generated by ChatGPT.
- p. 4 ✓ “Many of our treated participants had never heard of (30%) or never used (68%) ChatGPT before participating in the experiment.” — Rates of inexperience with ChatGPT in the treated sample.
- p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” — Effect of ChatGPT access on task enjoyment.
- p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” — Effect of treatment on subjective beliefs regarding AI.
- p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively, and no treatment-control imbalance in response rates.” — Response rates to follow-up surveys.
- p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” — Real-world job usage of ChatGPT after two weeks.
- p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” — Real-world job usage of ChatGPT after two months.
- p. 4 ✓ “In the 2-week follow-up, ChatGPT users gave the technology an average usefulness score of 3.66 out of 5.00, somewhat lower than in our main experiment, likely because of the greater length and complexity of real-world tasks.” — Rating of real-world usefulness of ChatGPT after two weeks.

## c. The estimates mapped to the estimands

### E1 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Time taken, for linear and convex incentive schemes, at second task (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Fig. 1, row Time Taken | Regression of within-participant change on treatment dummy, occupation*task order FE, and incentive arm FE |  | 27.0 |  |  | 17.0 |  |  | -0.75 | -0.75 | standardized_difference | SDs |  | [-0.95, -0.55] | 0.001 | < 0.001 |  |  | p. 3 ✓ “- Treatment Effect (Time Taken): -0.75 SDs - 95% CI (Time Taken): [-0.55, -0.95] - Control, Mean (Minutes Spent): 27 - Treatment, Mean (Minutes Spent): 17” | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” |

*Why E1_main is the main estimate:* It is the primary result for time taken presented in Figure 1 and discussed in the text.

### E2 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Average grade, for linear and convex incentive schemes, at second task (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Fig. 1, row Average Grades | Participant-evaluator level regression of within-participant change on treatment dummy with grader FE, clustered at participant level |  | 3.802 |  |  | 4.53 |  |  | 0.41 | 0.41 | standardized_difference | SDs |  | [0.23, 0.59] |  |  |  | participant | p. 3 ✓ “- Treatment Effect (Average Grades): 0.41 SDs - 95% CI (Average Grades): [0.23, 0.59] - Control: Mean (Second-Task Grade): 3.802 - Treatment: Mean (Second-Task Grade): 4.53” | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |

*Why E2_main is the main estimate:* It is the primary result for average grades presented in Figure 1 and highlighted in the text.

### E3 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Average grade, for third incentive arm (fixed effort), at second task (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | text | Fixed-time incentive arm (holding effort fixed) |  |  |  |  |  |  |  | 0.33 | 0.33 | standardized_difference | SDs |  |  |  | not statistically significant |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |  |

*Why E3_main is the main estimate:* It is the only estimate provided for the third (fixed-effort) incentive arm.

### E4 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Time taken, for across the initial grade distribution, at second task (post-treatment)

*No estimate mapped.*

### E5 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Average grade, for across the initial grade distribution, at second task (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Fig. 2, row Change in Slope | Participant-evaluator level regression of task 2 grade on task 1 grade, treatment status, and interaction, with grader FE, clustered at participant |  |  |  |  |  |  |  | -0.272 | -0.272 | interaction |  |  | [-0.405, -0.14] | 0.001 | < 0.001 |  | participant | p. 4 ✓ “- Change in Slope: -0.272 - 95% CI on Change: [-0.14, -0.405]” | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |

*Why E5_main is the main estimate:* It is the primary estimate of heterogeneous effects on grades across the initial ability distribution.

### E6 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Job satisfaction, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Fig. 3, row Job Satisfaction | Regression of within-participant change on treatment dummy |  |  |  |  |  |  |  | 0.47 | 0.47 | standardized_difference | SDs |  | [0.29, 0.65] | 0.001 | < 0.001 |  |  | p. 5 ✓ “- Treatment Effect (Job Satisfaction): 0.47 SDs - 95% CI (Job Satisfaction): [0.29, 0.65]” | p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |

*Why E6_main is the main estimate:* Main estimate of treatment effect on job satisfaction.

### E7 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Self-efficacy, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Fig. 3, row Self-Efficacy | Regression of within-participant change on treatment dummy |  |  |  |  |  |  |  | 0.19 | 0.19 | standardized_difference | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “- Treatment Effect (Self-Efficacy): 0.19 SDs - 95% CI (Self-Efficacy): [-0.01, 0.39]” |  |

*Why E7_main is the main estimate:* Main estimate of treatment effect on self-efficacy.

### E8 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Worried about replacement, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Fig. 3, row Worried About Replacement | Cross-sectional comparison between treatment and control |  |  |  |  |  |  |  | 0.266 | 0.266 | standardized_difference | SDs |  |  | 0.005 | 0.005 |  |  | p. 5 ✓ “- diff (Worried About Replacement): 0.266 SDs - p-value (Worried About Replacement): 0.005” | p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose...” |

*Why E8_main is the main estimate:* Main estimate of treatment effect on worry about replacement.

### E9 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Excited about enhancement, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Fig. 3, row Excited About Enhancement | Cross-sectional comparison between treatment and control |  |  |  |  |  |  |  | 0.379 | 0.379 | standardized_difference | SDs |  |  | 0.0 | 0.000 |  |  | p. 5 ✓ “- diff (Excited About Enhancement): 0.379 SDs - p-value (Excited About Enhancement): 0.000” | p. 4 ✓ “...and excitement about (P < 0.001) future effects of AI on their occupations rose...” |

*Why E9_main is the main estimate:* Main estimate of treatment effect on excitement about enhancement.

### E10 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Overall optimism, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Fig. 3, row Overall Optimism | Cross-sectional comparison between treatment and control |  |  |  |  |  |  |  | 0.206 | 0.206 | standardized_difference | SDs |  |  | 0.029 | 0.029 |  |  | p. 5 ✓ “- diff (Overall Optimism): 0.206 SDs - p-value (Overall Optimism): 0.029” | p. 4 ✓ “...and their overall optimism increased by 0.2 SDs (P < 0.05).” |

*Why E10_main is the main estimate:* Main estimate of treatment effect on overall optimism.

### E11 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Job satisfaction, for full sample, at 2-week and 2-month follow-up

*No estimate mapped.*

### E12 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Self-efficacy, for full sample, at 2-week and 2-month follow-up

*No estimate mapped.*

### E13 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Worried about replacement, for full sample, at 2-week and 2-month follow-up

*No estimate mapped.*

### E14 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Excited about enhancement, for full sample, at 2-week and 2-month follow-up

*No estimate mapped.*

### E15 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Overall optimism, for full sample, at 2-week and 2-month follow-up

*No estimate mapped.*

### E16 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Usage of ChatGPT in actual job, for full sample, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | text | Comparison of usage rates between former treatment and control groups |  | 18.0 |  |  | 34.0 |  |  |  |  | mean_difference | percentage points |  |  | 0.001 | < 0.001 |  |  | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |  |

*Why E16_main is the main estimate:* Main estimate for actual job usage gap at 2-week follow-up.

### E17 — In Occupation-specific writing tasks, ChatGPT treatment versus Overleaf control on Usage of ChatGPT in actual job, for full sample, at 2-month follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | text | Comparison of usage rates between former treatment and control groups |  | 27.0 |  |  | 42.0 |  |  |  |  | mean_difference | percentage points |  |  | 0.01 | < 0.01 |  |  | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |  |

*Why E17_main is the main estimate:* Main estimate for actual job usage gap at 2-month follow-up.

### Estimands without a number

- E4: No numerical estimates for time taken across the initial grade distribution are provided in the exhibits or text.
- E11: The exhibits and text do not print point estimates for the subjective outcomes at the 2-week and 2-month follow-up, only stating that the effects disappeared.
- E12: The exhibits and text do not print point estimates for the subjective outcomes at the 2-week and 2-month follow-up, only stating that the effects disappeared.
- E13: The exhibits and text do not print point estimates for the subjective outcomes at the 2-week and 2-month follow-up, only stating that the effects disappeared.
- E14: The exhibits and text do not print point estimates for the subjective outcomes at the 2-week and 2-month follow-up, only stating that the effects disappeared.
- E15: The exhibits and text do not print point estimates for the subjective outcomes at the 2-week and 2-month follow-up, only stating that the effects disappeared.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "lab_rct" (p. 1 ✓) |
| design_type | "randomized_between" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start | "2023-01-27" (p. 1 ✓) |
| period_end | "2023-02-21" (p. 1 ✓) |
| sample_size | 453 (p. 1 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "yes" (p. 1 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The participants were randomly split into treatment and control groups. The study essentially uses a difference-in-differences approach (a within-participant design comparing pre-treatment and post-treatment outcomes across the two assigned groups)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Occupation-specific writing tasks" |
| task_label | "writing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| iwa | ["4.A.3.b.6.I16", "4.A.3.b.6.I07", "4.A.3.b.6.I15"] |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| graded_how | "Output quality was assessed by blinded experienced professionals working in the same occupations." (p. 1 ✓) |
| task_notes | "A set of open-ended short writing tasks adapted for each respondent's profession." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Overleaf control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 235 (p. 2 ✓) |
| arm_description | "instructed to register for the LaTeX editor Overleaf" (p. 1 ✓) |
| arm_notes | "Fewer than 5% subsequently reported using Overleaf." |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT treatment" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 2 ✓) |
| arm_description | "instructed to register for ChatGPT and permitted to use it" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 22 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 75/79.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time taken | linear and convex incentive schemes | second task (post-treatment) | reference | ✓ |  | 27.0 |  |  |  |  | Fig. 1, row Time Taken |
| T1 | T1 | C | Time taken | linear and convex incentive schemes | second task (post-treatment) | main | ✓ |  | 17.0 |  | -0.75 |  | < 0.001 | Fig. 1, row Time Taken |
| T1 | C |  | Average grade | linear and convex incentive schemes | second task (post-treatment) | reference | ✓ |  | 3.802 |  |  |  |  | Fig. 1, row Average Grades |
| T1 | T1 | C | Average grade | linear and convex incentive schemes | second task (post-treatment) | main | ✓ |  | 4.53 |  | 0.41 |  |  | Fig. 1, row Average Grades |
| T1 | C |  | Average grade | third incentive arm (fixed effort) | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average grade | third incentive arm (fixed effort) | second task (post-treatment) | main | ✓ |  |  |  | 0.33 |  | not statistically significant | text |
| T1 | C |  | Average grade | across the initial grade distribution | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 2, row Change in Slope |
| T1 | T1 | C | Average grade | across the initial grade distribution | second task (post-treatment) | main | ✓ |  |  |  | -0.272 |  | < 0.001 | Fig. 2, row Change in Slope |
| T1 | C |  | Job satisfaction | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, row Job Satisfaction |
| T1 | T1 | C | Job satisfaction | full sample | post-treatment | main | ✓ |  |  |  | 0.47 |  | < 0.001 | Fig. 3, row Job Satisfaction |
| T1 | C |  | Self-efficacy | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, row Self-Efficacy |
| T1 | T1 | C | Self-efficacy | full sample | post-treatment | main | ✓ |  |  |  | 0.19 |  |  | Fig. 3, row Self-Efficacy |
| T1 | C |  | Worried about replacement | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, row Worried About Replacement |
| T1 | T1 | C | Worried about replacement | full sample | post-treatment | main | ✓ |  |  |  | 0.266 |  | 0.005 | Fig. 3, row Worried About Replacement |
| T1 | C |  | Excited about enhancement | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, row Excited About Enhancement |
| T1 | T1 | C | Excited about enhancement | full sample | post-treatment | main | ✓ |  |  |  | 0.379 |  | 0.0 | Fig. 3, row Excited About Enhancement |
| T1 | C |  | Overall optimism | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, row Overall Optimism |
| T1 | T1 | C | Overall optimism | full sample | post-treatment | main | ✓ |  |  |  | 0.206 |  | 0.029 | Fig. 3, row Overall Optimism |
| T1 | C |  | Usage of ChatGPT in actual job | full sample | 2-week follow-up | reference | ✓ |  | 18.0 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in actual job | full sample | 2-week follow-up | main | ✓ |  | 34.0 |  |  |  | < 0.001 | text |
| T1 | C |  | Usage of ChatGPT in actual job | full sample | 2-month follow-up | reference | ✓ |  | 27.0 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in actual job | full sample | 2-month follow-up | main | ✓ |  | 42.0 |  |  |  | < 0.01 | text |

### Checks: 4 failing, 0 warnings

- **fail** `tasks[0].results[9].stats` quote_not_found: quote not found in the PDF text (p. 5): "Fig. 3: Treatment Effect (Job Satisfaction): 0.47 SDs; 95% CI (Job Satisfaction): [0.29, 0.65]; Treatment Effect (Self-E"
- **fail** `tasks[0].results[9].effect` quote_not_found: quote not found in the PDF text (p. 5): "Fig. 3: Treatment Effect (Job Satisfaction): 0.47 SDs; 95% CI (Job Satisfaction): [0.29, 0.65]; Treatment Effect (Self-E"
- **fail** `tasks[0].results[11].stats` quote_not_found: quote not found in the PDF text (p. 5): "Fig. 3: Treatment Effect (Job Satisfaction): 0.47 SDs; 95% CI (Job Satisfaction): [0.29, 0.65]; Treatment Effect (Self-E"
- **fail** `tasks[0].results[11].effect` quote_not_found: quote not found in the PDF text (p. 5): "Fig. 3: Treatment Effect (Job Satisfaction): 0.47 SDs; 95% CI (Job Satisfaction): [0.29, 0.65]; Treatment Effect (Self-E"
