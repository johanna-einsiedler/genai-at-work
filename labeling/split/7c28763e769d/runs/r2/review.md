# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-11-17 06:02 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 72,972 input and 79,069 output tokens, about $1.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Occupation-specific writing tasks | Participants completed two occupation-specific, incentivized writing tasks (e.g., press releases, short reports). The first task was pre-treatment; the second task was post-treatment. Follow-up surveys were conducted 2 weeks and 2 months later to track ChatGPT usage in their real jobs. | 453 experienced, college-educated professionals on Prolific | p. 1 ✓ “we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Control (Overleaf) | instructed to register for the LaTeX editor Overleaf | experienced, college-educated professionals | 235 | p. 2 ✓ “Table 1. Descriptive statistics.” | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of sign up constant between the two groups.” |
| C2 | T1 | yes | ai_alone | Raw ChatGPT output | the raw ChatGPT output that we gave to evaluators to grade | AI output |  |  | p. 3 ✓ “treated respondents who used ChatGPT did not receive higher average grades than the raw ChatGPT output that we gave to evaluators to grade” |
| T1 | T1 |  |  | Treatment (ChatGPT) | instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task | experienced, college-educated professionals | 218 | p. 2 ✓ “Table 1. Descriptive statistics.” | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task if they found it useful.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Time spent | minutes | down | performance | duration | productivity_time | worker | self-reported and objective measures of participants' time spent on the tasks | p. 1 ✓ “we collected self-reported and objective measures of participants’ time spent on the tasks” |
| O2 | Average grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals working in the same occupations | p. 1 ✓ “Output quality was assessed by blinded experienced professionals working in the same occupations. Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7” |
| O3 | Job satisfaction | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment” |
| O4 | Self-efficacy | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment” |
| O5 | Worried about replacement | 1 to 10 scale | neutral | subjective |  | secondary_outcome | worker | self-reported survey question | p. 5 ✓ “The first question was “How worried are you about workers in your occupation being replaced by AI?”” |
| O6 | Excited about enhancement | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | self-reported survey question | p. 5 ✓ “The second was “How optimistic are you that AI may make workers in your occupation more productive?”” |
| O7 | Overall optimism | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | self-reported survey question | p. 5 ✓ “The third was “How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic).”” |
| O8 | Attrition rate | percentage | down | behaviour |  | other | worker | percentage of participants dropping out of the study | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” |
| O9 | Take-up of ChatGPT | percentage | up | behaviour |  | adoption_usage | worker | self-reported and objective measures of usage | p. 2 ✓ “In the treatment group, 92% of treated participants successfully registered for ChatGPT, and 80% chose to use it on the second task” |
| O10 | Correlation between first-task and second-task grades | correlation coefficient | neutral | performance | dispersion | performance_dispersion | output | correlation of grades | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| O11 | Writing quality grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | specific grades assessed by evaluators | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ... with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O12 | Content quality grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | specific grades assessed by evaluators | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ... with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O13 | Originality grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | specific grades assessed by evaluators | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ... with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | first task (pre-treatment) | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Time spent, for full sample, at first task (pre-treatment) | p. 2 ✓ “Table 1. Descriptive statistics.” |
| E2 | T1 | T1 vs C | O1 | linear and convex incentive groups | first task (pre-treatment) | ai_vs_no_ai |  | Fig. 1 | In T1, T1 versus C on Time spent, for linear and convex incentive groups, at first task (pre-treatment) | p. 3 ✓ “Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups.” |
| E3 | T1 | T1 vs C | O1 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  | Fig. 1 | In T1, T1 versus C on Time spent, for linear and convex incentive groups, at second task (post-treatment) | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” |
| E4 | T1 | T1 vs C | O1 | across the initial grade distribution | second task | interaction |  | Fig. 2 | In T1, T1 versus C on Time spent, for across the initial grade distribution, at second task | p. 4 ✓ “Within each bin, the panels plot the average task 2 grade (A) or task 2 time taken (B) for the observations in the bin separately by treatment versus control.” |
| E5 | T1 | T1 vs C | O2 | full sample | first task (pre-treatment) | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C on Average grade, for full sample, at first task (pre-treatment) | p. 2 ✓ “Table 1. Descriptive statistics.” |
| E6 | T1 | T1 vs C | O2 | linear and convex incentive groups | first task (pre-treatment) | ai_vs_no_ai |  | Fig. 1 | In T1, T1 versus C on Average grade, for linear and convex incentive groups, at first task (pre-treatment) | p. 3 ✓ “Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups.” |
| E7 | T1 | T1 vs C | O2 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  | Fig. 1 | In T1, T1 versus C on Average grade, for linear and convex incentive groups, at second task (post-treatment) | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E8 | T1 | T1 vs C | O2 | across the initial grade distribution | second task | interaction |  | Fig. 2 | In T1, T1 versus C on Average grade, for across the initial grade distribution, at second task | p. 4 ✓ “Within each bin, the panels plot the average task 2 grade (A) or task 2 time taken (B) for the observations in the bin separately by treatment versus control.” |
| E9 | T1 | T1 vs C | O2 | third incentive arm (fixed time) | second task | ai_vs_no_ai |  |  | In T1, T1 versus C on Average grade, for third incentive arm (fixed time), at second task | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs” |
| E10 | T1 | T1 vs C | O3 | full sample | before treatment | ai_vs_no_ai |  | Table 1, Fig. 3 | In T1, T1 versus C on Job satisfaction, for full sample, at before treatment | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| E11 | T1 | T1 vs C | O3 | full sample | after treatment | ai_vs_no_ai |  | Fig. 3 | In T1, T1 versus C on Job satisfaction, for full sample, at after treatment | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| E12 | T1 | T1 vs C | O4 | full sample | before treatment | ai_vs_no_ai |  | Table 1, Fig. 3 | In T1, T1 versus C on Self-efficacy, for full sample, at before treatment | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| E13 | T1 | T1 vs C | O4 | full sample | after treatment | ai_vs_no_ai |  | Fig. 3 | In T1, T1 versus C on Self-efficacy, for full sample, at after treatment | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| E14 | T1 | T1 vs C | O5 | full sample | after treatment | ai_vs_no_ai |  | Fig. 3 | In T1, T1 versus C on Worried about replacement, for full sample, at after treatment | p. 5 ✓ “Cross-sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10.” |
| E15 | T1 | T1 vs C | O6 | full sample | after treatment | ai_vs_no_ai |  | Fig. 3 | In T1, T1 versus C on Excited about enhancement, for full sample, at after treatment | p. 5 ✓ “Cross-sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10.” |
| E16 | T1 | T1 vs C | O7 | full sample | after treatment | ai_vs_no_ai |  | Fig. 3 | In T1, T1 versus C on Overall optimism, for full sample, at after treatment | p. 5 ✓ “Cross-sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10.” |
| E17 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In T1, T1 versus C on Attrition rate, for full sample | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” |
| E18 | T1 | T1 vs C | O9 | full sample | second task | ai_vs_no_ai |  |  | In T1, T1 versus C on Take-up of ChatGPT, for full sample, at second task | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks ... meaning there was at least a 60-percentage point experimentally induced gap in usage” |
| E19 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Fig. 2 | In T1, T1 versus C on Correlation between first-task and second-task grades, for full sample | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| E20 | T1 | T1 vs C | O1 | linear and convex incentive groups | change from before to after treatment | ai_vs_no_ai |  | Fig. 1 | In T1, T1 versus C on Time spent, for linear and convex incentive groups, at change from before to after treatment | p. 3 ✓ “The coefficients are estimated from regressions of the within-participant change in outcome from before to after treatment on a treatment dummy” |
| E21 | T1 | T1 vs C | O2 | linear and convex incentive groups | change from before to after treatment | ai_vs_no_ai |  | Fig. 1 | In T1, T1 versus C on Average grade, for linear and convex incentive groups, at change from before to after treatment | p. 3 ✓ “The coefficients are estimated from regressions of the within-participant change in outcome from before to after treatment on a treatment dummy” |
| E22 | T1 | T1 vs C | O3 | full sample | change from before to after treatment | ai_vs_no_ai |  | Fig. 3 | In T1, T1 versus C on Job satisfaction, for full sample, at change from before to after treatment | p. 5 ✓ “Also shown are the coefficients on the treatment effect of a regression specified as in Fig. 1A.” |
| E23 | T1 | T1 vs C | O4 | full sample | change from before to after treatment | ai_vs_no_ai |  | Fig. 3 | In T1, T1 versus C on Self-efficacy, for full sample, at change from before to after treatment | p. 5 ✓ “Also shown are the coefficients on the treatment effect of a regression specified as in Fig. 1A.” |
| E24 | T1 | T1 vs C | O11 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, T1 versus C on Writing quality grade, for linear and convex incentive groups, at second task (post-treatment) | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ... with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E25 | T1 | T1 vs C | O12 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, T1 versus C on Content quality grade, for linear and convex incentive groups, at second task (post-treatment) | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ... with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E26 | T1 | T1 vs C | O13 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, T1 versus C on Originality grade, for linear and convex incentive groups, at second task (post-treatment) | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ... with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E27 | T1 | T1 vs C2 | O2 | treated respondents who used ChatGPT | second task | human_ai_vs_ai |  |  | In T1, T1 versus C2 on Average grade, for treated respondents who used ChatGPT, at second task | p. 3 ✓ “treated respondents who used ChatGPT did not receive higher average grades than the raw ChatGPT output that we gave to evaluators to grade” |

## b. The exhibits as printed

### Table 1 (p. 2) — Table 1. Descriptive statistics.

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

### Fig. 1 (p. 3) — Fig. 1. Treatment effects on productivity. Effects shown are restricted to the linear and convex incentive groups. ( A)a n d( B) Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups. The results look very similar for the objective measure of time active (see the supplementary materials). Also shown are treatment effect coefficients and 95% confidence intervals, rescaled to be in terms of pretreatment SDs of the outcome variable. The coefficients are estimated from regressions of the within-participant change in outcome from before to after treatment on a treatment dummy, occupation*task order fixed effects, and incentive arm fixed effects. In (A), this is at the participant level and SEs are hetero- skedasticity robust. In (B), this is at the participant-evaluator level, the regression also includes grader fixed effects, and SEs are clustered at the participant level. ( C and D) Raw graphs of the outcome distribution in the treatment versus control group on the second task; (C) is at the participant level and (D) is at the participant-evaluator level.

The figure illustrates the effects of generative AI access on the time taken to complete tasks and the grades received on those tasks.

| label | value |
|---|---|
| Treatment Effect: | -0.75 SDs |
| 95% CI: | [-0.55, -0.95] |
| Treatment Effect: | 0.41 SDs |
| 95% CI: | [0.23, 0.59] |
| Control, Mean: | 27 |
| Treatment, Mean: | 17 |
| Control: Mean | 3.802 |
| Treatment: Mean | 4.53 |

Numbers found on the page: 8/8.

### Fig. 2 (p. 4) — Fig. 2. Effects on grades and time across the initial grade distribution. Participant-evaluator observations are binned together according to the task 1 grade given to this participant by this evaluator. (A and B)W i t h i n each bin, the panels plot the average task 2 grade (A) or task 2 time taken (B) for the observations in the bin separately by treatment versus control. Also shown are the control-group slope, control-treatment differ- ence in slopes, and the 95% confidence interval for the difference. These latter results were cal- culated from a participant- evaluator level regression of the outcome variable on the task 1 grade, treatment status, treatment*task 1g r a d e ,a n dg r a d e r fixed effects, clustering SEs at the participant level. The control group slope is the coefficient on the task 1 grade, and the difference in slopes is the coefficient on the treatment*task 1 grade interaction. Note that this difference in slopes will not match up exactly with the difference between the raw slopes plotted in the graph because these raw slopes do not use grader fixed effects.

The figure illustrates differences in treatment effects based on initial worker ability, as measured by grades on the first task.

| label | value |
|---|---|
| Control Slope: | 0.414 |
| Change in Slope: | -0.272 |
| 95% CI on Change: | [-0.14, -0.405] |

Numbers found on the page: 3/3.

### Fig. 3 (p. 5) — Fig. 3. Job satisfaction, self- efficacy, and beliefs about auto- mation.(A)a n d(B) Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treat- ment and control groups. Dots are means and error bars are 95% confidence intervals for means. Also s h o w na r et h ec o e f f i c i e n t so nt h e treatment effect of a regression specified as in Fig. 1A. ( C) Cross- sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10. The first question was “How worried are you about workers in your occupation being replaced by AI? ” The second was “How optimistic are you that AI may make workers in your occupa- tion more productive?” The third was “How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic). ”

The figure illustrates the short-run subjective effects of the treatment on job satisfaction, self-efficacy, and beliefs about future AI automation.

| label | value |
|---|---|
| Treatment Effect: | 0.47 SDs |
| 95% CI: | [0.29, 0.65] |
| Treatment Effect: | 0.19 SDs |
| 95% CI: | [-0.01, 0.39] |
| diff: | 0.266 SDs |
| p-value: | 0.005 |
| diff: | 0.379 SDs |
| p-value: | 0.000 |
| diff: | 0.206 SDs |
| p-value: | 0.029 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 1 ✓ “In a preregistered online experiment, we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks ( 21).” — Sample size and task design
- p. 1 ✓ “They received a base payment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour.” — Participant payment details
- p. 1 ✓ “Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correlation of 0.44 (23).” — Evaluator correlation
- p. 1 ✓ “We randomly assigned 50% of participants to the treatment group and 50% to the control group.” — Treatment and control assignment
- p. 1 ✓ “The control group was not told they could use Overleaf on the second task and <5% of participants subsequently reported using it.” — Control group platform usage
- p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” — Attrition rate by arm
- p. 2 ✓ “In the treatment group, 92% of treated participants successfully registered for ChatGPT, and 80% chose to use it on the second task (25).” — ChatGPT registration and usage
- p. 2 ✓ “Users gave it an average self-assessed usefulness score of 4.4 out of 5.” — ChatGPT subjective usefulness
- p. 2 ✓ “Before treatment, 70% of our participants had heard of ChatGPT and 32% had used it before.” — Prior ChatGPT exposure
- p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supplementary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” — Control group noncompliance and usage gap
- p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” — Grade increases
- p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” — Heterogeneous effects by worker ability
- p. 2 ✓ “These results are virtually identical across our two main incentive schemes, which covered 80% of respondents: a “linear” scheme in which respondents were paid $1 for each point they received on each submission (each of which was graded on a 1- to 7-point scale), and a “convex” scheme in which respondents were additionally paid $3 for earning a grade of 6 or 7.” — Incentive schemes description
- p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task, thereby holding effort fixed across the treatment and control groups and allowing us to interpret any difference in grades as a pure effect of ChatGPT access on productive capacity.” — Third incentive arm description
- p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” — Effect on grades in third arm
- p. 2 ✓ “In an additional intervention, after completing the second task, 30% of the treatment group were shown their first-task human-created output and given the opportunity to edit or replace it using ChatGPT.” — Editing intervention group size
- p. 2 ✓ “Of these participants, 19% chose to replace their response with ChatGPT ’s output and another 17% used ChatGPT to edit their original response, suggesting that participants viewed ChatGPT as a means to improve output quality as well as save time.” — Results of editing intervention
- p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task, holding the evaluator constant.” — Control group grade correlation
- p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” — Treatment group grade correlation
- p. 3 ✓ “In the treatment group, 33% of participants reported submitting ChatGPT’s initial output without editing it, and 53% reported editing before submitting.” — Editing behavior rates
- p. 3 ✓ “However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min (27).” — Time spent on editing
- p. 4 ✓ “Many of our treated participants had never heard of (30%) or never used (68%) ChatGPT before participating in the experiment.” — Treated participants prior experience
- p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” — Effect on job satisfaction
- p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” — Effect on beliefs regarding automation
- p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively, and no treatment-control imbalance in response rates.” — Response rates for follow-up surveys
- p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” — Two-week follow-up ChatGPT usage
- p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” — Two-month follow-up ChatGPT usage
- p. 4 ✓ “In the 2-week follow-up, ChatGPT users gave the technology an average usefulness score of 3.66 out of 5.00, somewhat lower than in our main experiment, likely because of the greater length and complexity of real-world tasks.” — Follow-up usefulness rating

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Time spent, for full sample, at first task (pre-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 1, col Difference, row Time spent (task 1, min) | Difference in means | 227 | 26.1 |  | 212 | 26.58 |  | 439 | 0.47 | 0.47 | mean_difference | minutes |  |  |  |  |  |  | p. 2 ✓ “Time spent (task 1, min) \| 227 \| 26.10 \| 212 \| 26.58 \| 0.47” |  |

*Why est_E1 is the main estimate:* Main pre-treatment balance check for this outcome.

### E2 — In T1, T1 versus C on Time spent, for linear and convex incentive groups, at first task (pre-treatment)

*No estimate mapped.*

### E3 — In T1, T1 versus C on Time spent, for linear and convex incentive groups, at second task (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Fig. 1, panel C | Means by arm |  | 27 |  |  | 17 |  |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 3 ✓ “- Control, Mean:: 27 - Treatment, Mean:: 17” | p. 2 ✓ “relative to the control group, who took an average of 27 min” |

*Why est_E3 is the main estimate:* Only descriptive estimate for this outcome and subgroup in the exhibits.

### E4 — In T1, T1 versus C on Time spent, for across the initial grade distribution, at second task

*No estimate mapped.*

### E5 — In T1, T1 versus C on Average grade, for full sample, at first task (pre-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 1, col Difference, row Average grade (task 1) | Difference in means | 233 | 3.63 |  | 211 | 3.77 |  | 444 | 0.15 | 0.15 | mean_difference | grades |  |  |  |  |  |  | p. 2 ✓ “Average grade (task 1) \| 233 \| 3.63 \| 211 \| 3.77 \| 0.15” |  |

*Why est_E5 is the main estimate:* Main pre-treatment balance check for this outcome.

### E6 — In T1, T1 versus C on Average grade, for linear and convex incentive groups, at first task (pre-treatment)

*No estimate mapped.*

### E7 — In T1, T1 versus C on Average grade, for linear and convex incentive groups, at second task (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Fig. 1, panel D | Means by arm |  | 3.802 |  |  | 4.53 |  |  |  |  | mean_difference | grades |  |  |  |  |  |  | p. 3 ✓ “- Control: Mean 3.802 - Treatment: Mean 4.53” |  |

*Why est_E7 is the main estimate:* Only descriptive estimate for this outcome and subgroup in the exhibits.

### E8 — In T1, T1 versus C on Average grade, for across the initial grade distribution, at second task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Fig. 2, panel A | Regression on task 1 grade, treatment, interaction, and grader FE |  | 0.414 |  |  |  |  |  | -0.272 | -0.272 | interaction | slope |  | [-0.405, -0.14] |  |  |  | participant | p. 4 ✓ “- Control Slope:: 0.414 - Change in Slope:: -0.272 - 95% CI on Change:: [-0.14, -0.405]” |  |

*Why est_E8 is the main estimate:* Main specification plotted in Figure 2.

### E9 — In T1, T1 versus C on Average grade, for third incentive arm (fixed time), at second task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Subsample of third incentive arm holding time fixed at 15 min |  |  |  |  |  |  |  | 0.33 SDs | 0.33 | standardized_difference | SDs |  |  |  |  |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |  |

*Why est_E9 is the main estimate:* Only estimate of this estimand in the text.

### E10 — In T1, T1 versus C on Job satisfaction, for full sample, at before treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) | Difference in means | 234 | 6.3 |  | 215 | 6.34 |  | 449 | 0.04 | 0.04 | mean_difference | scale points |  |  |  |  |  |  | p. 2 ✓ “Job satisfaction (task 1, scale of 1 to 10) \| 234 \| 6.30 \| 215 \| 6.34 \| 0.04” |  |

*Why est_E10 is the main estimate:* Main pre-treatment balance check for this outcome.

### E11 — In T1, T1 versus C on Job satisfaction, for full sample, at after treatment

*No estimate mapped.*

### E12 — In T1, T1 versus C on Self-efficacy, for full sample, at before treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) | Difference in means | 234 | 6.89 |  | 215 | 6.9 |  | 449 | 0.01 | 0.01 | mean_difference | scale points |  |  |  |  |  |  | p. 2 ✓ “Self-efficacy (task 1, scale of 1 to 10) \| 234 \| 6.89 \| 215 \| 6.90 \| 0.01” |  |

*Why est_E12 is the main estimate:* Main pre-treatment balance check for this outcome.

### E13 — In T1, T1 versus C on Self-efficacy, for full sample, at after treatment

*No estimate mapped.*

### E14 — In T1, T1 versus C on Worried about replacement, for full sample, at after treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Fig. 3, panel C | Cross-sectional comparison |  |  |  |  |  |  |  | 0.266 SDs | 0.266 | standardized_difference | SDs |  |  | 0.005 | P < 0.01 |  |  | p. 5 ✓ “- diff:: 0.266 SDs - p-value:: 0.005” | p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |

*Why est_E14 is the main estimate:* Main specification plotted in Figure 3.

### E15 — In T1, T1 versus C on Excited about enhancement, for full sample, at after treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Fig. 3, panel C | Cross-sectional comparison |  |  |  |  |  |  |  | 0.379 SDs | 0.379 | standardized_difference | SDs |  |  | 0.0 | P < 0.001 |  |  | p. 5 ✓ “- diff:: 0.379 SDs - p-value:: 0.000” | p. 4 ✓ “and excitement about (P < 0.001) future effects of AI on their occupations rose” |

*Why est_E15 is the main estimate:* Main specification plotted in Figure 3.

### E16 — In T1, T1 versus C on Overall optimism, for full sample, at after treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Fig. 3, panel C | Cross-sectional comparison |  |  |  |  |  |  |  | 0.206 SDs | 0.206 | standardized_difference | SDs |  |  | 0.029 | P < 0.05 |  |  | p. 5 ✓ “- diff:: 0.206 SDs - p-value:: 0.029” | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |

*Why est_E16 is the main estimate:* Main specification plotted in Figure 3.

### E17 — In T1, T1 versus C on Attrition rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | text | Difference in means |  | 6 |  |  | 11 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” |  |

*Why est_E17 is the main estimate:* Only estimate of this estimand in the text.

### E18 — In T1, T1 versus C on Take-up of ChatGPT, for full sample, at second task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | text | Difference in usage rates on the second task |  |  |  |  | 80 |  |  | 60 | 60 | mean_difference | percentage points |  |  |  |  |  |  | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supplementary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |  |

*Why est_E18 is the main estimate:* Only estimate of this estimand in the text.

### E19 — In T1, T1 versus C on Correlation between first-task and second-task grades, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | Correlation between first-task and second-task grades |  | 0.41 |  |  | 0.14 |  |  |  |  | other | correlation coefficient |  |  |  | P < 0.001 |  |  | p. 2 ✓ “there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task... The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |  |

*Why est_E19 is the main estimate:* Only estimate of this estimand in the text.

### E20 — In T1, T1 versus C on Time spent, for linear and convex incentive groups, at change from before to after treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Fig. 1, panel A | Regression of within-participant change on a treatment dummy, occupation*task order FE, and incentive arm FE |  |  |  |  |  |  |  | -0.75 SDs | -0.75 | standardized_difference | SDs |  | [-0.95, -0.55] |  | P < 0.001 |  |  | p. 3 ✓ “- Treatment Effect:: -0.75 SDs - 95% CI:: [-0.55, -0.95]” | p. 2 ✓ “time taken on the posttreatment task dropped by 11 min ( 0.75 SDs ) relative to the control group, who took an average of 27 min (P < 0.001).” |
| est_E20_2 | supporting | text | Regression of within-participant change on a treatment dummy, occupation*task order FE, and incentive arm FE (in minutes) |  |  |  |  |  |  |  | 11 min | -11 | difference_in_differences | minutes |  |  |  |  |  |  | p. 2 ✓ “time taken on the posttreatment task dropped by 11 min” |  |

*Why est_E20 is the main estimate:* Main specification plotted in Figure 1.

### E21 — In T1, T1 versus C on Average grade, for linear and convex incentive groups, at change from before to after treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Fig. 1, panel B | Regression of within-participant change on a treatment dummy, occupation*task order FE, incentive arm FE, and grader FE |  |  |  |  |  |  |  | 0.41 SDs | 0.41 | standardized_difference | SDs |  | [0.23, 0.59] |  |  |  | participant | p. 3 ✓ “- Treatment Effect:: 0.41 SDs - 95% CI:: [0.23, 0.59]” |  |

*Why est_E21 is the main estimate:* Main specification plotted in Figure 1.

### E22 — In T1, T1 versus C on Job satisfaction, for full sample, at change from before to after treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Fig. 3, panel A | Regression of within-participant change on a treatment dummy |  |  |  |  |  |  |  | 0.47 SDs | 0.47 | standardized_difference | SDs |  | [0.29, 0.65] |  | P < 0.001 |  |  | p. 5 ✓ “- Treatment Effect:: 0.47 SDs - 95% CI:: [0.29, 0.65]” | p. 4 ✓ “participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |

*Why est_E22 is the main estimate:* Main specification plotted in Figure 3.

### E23 — In T1, T1 versus C on Self-efficacy, for full sample, at change from before to after treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Fig. 3, panel B | Regression of within-participant change on a treatment dummy |  |  |  |  |  |  |  | 0.19 SDs | 0.19 | standardized_difference | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “- Treatment Effect:: 0.19 SDs - 95% CI:: [-0.01, 0.39]” |  |

*Why est_E23 is the main estimate:* Main specification plotted in Figure 3.

### E24 — In T1, T1 versus C on Writing quality grade, for linear and convex incentive groups, at second task (post-treatment)

*No estimate mapped.*

### E25 — In T1, T1 versus C on Content quality grade, for linear and convex incentive groups, at second task (post-treatment)

*No estimate mapped.*

### E26 — In T1, T1 versus C on Originality grade, for linear and convex incentive groups, at second task (post-treatment)

*No estimate mapped.*

### E27 — In T1, T1 versus C2 on Average grade, for treated respondents who used ChatGPT, at second task

*No estimate mapped.*

### Estimands without a number

- E2: Figure 1 plots pre-treatment time spent means but reports no numbers for them.
- E4: Figure 2B plots interaction effects for time spent but reports no numbers.
- E6: Figure 1 plots pre-treatment average grade means but reports no numbers for them.
- E11: Figure 3 plots post-treatment job satisfaction means but reports no numbers.
- E13: Figure 3 plots post-treatment self-efficacy means but reports no numbers.
- E24: Text notes similar increases for writing quality grades but reports no numbers.
- E25: Text notes similar increases for content quality grades but reports no numbers.
- E26: Text notes similar increases for originality grades but reports no numbers.
- E27: Text states raw ChatGPT grades were compared in the supplementary materials.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 2: Treatment effect on average grades for the full sample (0.45 SDs)
- text, p. 2: Heterogeneous effects on time spent and grades for low and high initial grade workers
- text, p. 2: Proportion of editing intervention group that replaced or edited their response with ChatGPT
- text, p. 4: 2-week follow-up ChatGPT usage by treatment vs control (34% vs 18%)
- text, p. 4: 2-month follow-up ChatGPT usage by treatment vs control (42% vs 27%)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 1 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | 2023 (p. 1 ✓) |
| period_start_month | 1 |
| period_end_year | 2023 (p. 1 ✓) |
| period_end_month | 2 |
| sample_size | 453 (p. 1 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "yes" (p. 1 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | ["inequality"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Occupation-specific writing tasks" |
| task_label | "writing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Participants completed two tasks, one before treatment and one after treatment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Overleaf)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 235 (p. 2 ✓) |
| arm_description | "instructed to register for the LaTeX editor Overleaf" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Raw ChatGPT output" |
| is_baseline | true |
| control_type | "ai_alone" (p. 3 ✓) |
| sample_population | "raw ChatGPT output" (p. 3 ✓) |
| sample_population_type | "other" [proposed: AI output] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "the raw ChatGPT output that we gave to evaluators to grade" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 2 ✓) |
| arm_description | "instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 37 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 111/111.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent | full sample | first task (pre-treatment) | reference | ✓ | 227 | 26.1 |  |  |  |  | Table 1, col Difference, row Time spent (task 1, min) |
| T1 | T1 | C | Time spent | full sample | first task (pre-treatment) | main | ✓ | 212 | 26.58 |  | 0.47 |  |  | Table 1, col Difference, row Time spent (task 1, min) |
| T1 | C |  | Time spent | linear and convex incentive groups | second task (post-treatment) | reference | ✓ |  | 27 |  |  |  |  | Fig. 1, panel C |
| T1 | T1 | C | Time spent | linear and convex incentive groups | second task (post-treatment) | main | ✓ |  | 17 |  |  |  |  | Fig. 1, panel C |
| T1 | C |  | Average grade | full sample | first task (pre-treatment) | reference | ✓ | 233 | 3.63 |  |  |  |  | Table 1, col Difference, row Average grade (task 1) |
| T1 | T1 | C | Average grade | full sample | first task (pre-treatment) | main | ✓ | 211 | 3.77 |  | 0.15 |  |  | Table 1, col Difference, row Average grade (task 1) |
| T1 | C |  | Average grade | linear and convex incentive groups | second task (post-treatment) | reference | ✓ |  | 3.802 |  |  |  |  | Fig. 1, panel D |
| T1 | T1 | C | Average grade | linear and convex incentive groups | second task (post-treatment) | main | ✓ |  | 4.53 |  |  |  |  | Fig. 1, panel D |
| T1 | C |  | Average grade | across the initial grade distribution | second task | reference | ✓ |  | 0.414 |  |  |  |  | Fig. 2, panel A |
| T1 | T1 | C | Average grade | across the initial grade distribution | second task | main | ✓ |  |  |  | -0.272 |  |  | Fig. 2, panel A |
| T1 | C |  | Average grade | third incentive arm (fixed time) | second task | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average grade | third incentive arm (fixed time) | second task | main | ✓ |  |  |  | 0.33 SDs |  |  | text |
| T1 | C |  | Job satisfaction | full sample | before treatment | reference | ✓ | 234 | 6.3 |  |  |  |  | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) |
| T1 | T1 | C | Job satisfaction | full sample | before treatment | main | ✓ | 215 | 6.34 |  | 0.04 |  |  | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) |
| T1 | C |  | Self-efficacy | full sample | before treatment | reference | ✓ | 234 | 6.89 |  |  |  |  | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) |
| T1 | T1 | C | Self-efficacy | full sample | before treatment | main | ✓ | 215 | 6.9 |  | 0.01 |  |  | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) |
| T1 | C |  | Worried about replacement | full sample | after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C |
| T1 | T1 | C | Worried about replacement | full sample | after treatment | main | ✓ |  |  |  | 0.266 SDs |  | P < 0.01 | Fig. 3, panel C |
| T1 | C |  | Excited about enhancement | full sample | after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C |
| T1 | T1 | C | Excited about enhancement | full sample | after treatment | main | ✓ |  |  |  | 0.379 SDs |  | P < 0.001 | Fig. 3, panel C |
| T1 | C |  | Overall optimism | full sample | after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C |
| T1 | T1 | C | Overall optimism | full sample | after treatment | main | ✓ |  |  |  | 0.206 SDs |  | P < 0.05 | Fig. 3, panel C |
| T1 | C |  | Attrition rate | full sample |  | reference | ✓ |  | 6 |  |  |  |  | text |
| T1 | T1 | C | Attrition rate | full sample |  | main | ✓ |  | 11 |  |  |  |  | text |
| T1 | C |  | Take-up of ChatGPT | full sample | second task | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Take-up of ChatGPT | full sample | second task | main | ✓ |  | 80 |  | 60 |  |  | text |
| T1 | C |  | Correlation between first-task and second-task grades | full sample |  | reference | ✓ |  | 0.41 |  |  |  |  | text |
| T1 | T1 | C | Correlation between first-task and second-task grades | full sample |  | main | ✓ |  | 0.14 |  |  |  | P < 0.001 | text |
| T1 | C |  | Time spent | linear and convex incentive groups | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 1, panel A |
| T1 | T1 | C | Time spent | linear and convex incentive groups | change from before to after treatment | main | ✓ |  |  |  | -0.75 SDs |  | P < 0.001 | Fig. 1, panel A |
| T1 | T1 | C | Time spent | linear and convex incentive groups | change from before to after treatment | supporting |  |  |  |  | 11 min |  |  | text |
| T1 | C |  | Average grade | linear and convex incentive groups | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 1, panel B |
| T1 | T1 | C | Average grade | linear and convex incentive groups | change from before to after treatment | main | ✓ |  |  |  | 0.41 SDs |  |  | Fig. 1, panel B |
| T1 | C |  | Job satisfaction | full sample | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel A |
| T1 | T1 | C | Job satisfaction | full sample | change from before to after treatment | main | ✓ |  |  |  | 0.47 SDs |  | P < 0.001 | Fig. 3, panel A |
| T1 | C |  | Self-efficacy | full sample | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel B |
| T1 | T1 | C | Self-efficacy | full sample | change from before to after treatment | main | ✓ |  |  |  | 0.19 SDs |  |  | Fig. 3, panel B |

### Checks: 3 failing, 27 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 235 does not appear in its quote
- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 218 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 80 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 439 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 444 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 449 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 449 is not in the quote (counts are often stated elsewhere)
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Annual salary in main job ($)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Years of tenure in occupation” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Employed” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Occupation: HR professional” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Occupation: business consultant” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Occupation: data analyst” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “Occupation: grant writer” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “Occupation: manager” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[8]` exhibit_row_unreferenced: row “Occupation: marketer” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Mean (control)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “Mean (treatment)” of Table 1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
