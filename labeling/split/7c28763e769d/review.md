# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-10-27 16:28 with gemini-3.1-pro-preview, prompt version 3209dc3874; 83,098 input and 68,293 output tokens, about $0.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | First occupation-specific writing task (pre-treatment) | An occupation-specific writing task lasting 20-30 minutes, completed prior to treatment assignment to serve as a baseline. | 453 experienced, college-educated professionals | p. 1 ✓ “we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks (21).” |
| T2 | Second occupation-specific writing task (post-treatment) | A second occupation-specific writing task lasting 20-30 minutes, completed after treatment assignment. | 453 experienced, college-educated professionals | p. 1 ✓ “we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks (21).” |
| T3 | Follow-up surveys (2-week and 2-month) | Surveys conducted 2 weeks and 2 months after the initial experiment to track continued usage and subjective outcomes in real jobs. | Participants from the initial experiment | p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | quote |
|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | placebo_tool | Control group (Overleaf) | Instructed to register for the LaTeX editor Overleaf | Half of the 453 recruited professionals | 235 | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of sign up constant between the two groups.” |
| T1 | T1, T2, T3 |  |  | Treatment group (ChatGPT) | Instructed to register for ChatGPT, received guidance, and permitted to use it on the second task | Half of the 453 recruited professionals | 218 | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task if they found it useful.” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| O_time | Time taken on task | minutes | down | productivity_time | performance | worker | self-reported time spent | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” |
| O_time_active | Objective measure of time active | minutes | down | productivity_time | performance | worker | objective measure constructed from snapshots | p. 1 ✓ “took snapshots of participants’ outputs each minute while they performed the task to construct objective measures of activity” |
| O_grade_avg | Average evaluator grade | 1 to 7 scale | up | productivity_quality | performance | output | assessed by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O_grade_overall | Overall grade | 1 to 7 scale | up | productivity_quality | performance | output | assessed by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O_grade_writing | Writing quality grade | 1 to 7 scale | up | productivity_quality | performance | output | assessed by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O_grade_content | Content quality grade | 1 to 7 scale | up | productivity_quality | performance | output | assessed by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O_grade_orig | Originality grade | 1 to 7 scale | up | productivity_quality | performance | output | assessed by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O_usage_task | ChatGPT usage on the experimental task | % of participants | up | adoption_usage | behaviour | worker | self-reported and objective measures | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks... meaning there was at least a 60-percentage point experimentally induced gap in usage” |
| O_satisfaction | Job satisfaction | SDs | up | secondary_outcome | subjective | worker | self-reported on a scale of 1 to 10 | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| O_efficacy | Self-efficacy | SDs | up | secondary_outcome | subjective | worker | self-reported on a scale of 1 to 10 | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| O_worry | Worried about replacement | 1 to 10 scale | neutral | secondary_outcome | subjective | worker | self-reported scale | p. 5 ✓ “The first question was “How worried are you about workers in your occupation being replaced by AI?”” |
| O_excitement | Excited about enhancement | 1 to 10 scale | up | secondary_outcome | subjective | worker | self-reported scale | p. 5 ✓ “The second was “How optimistic are you that AI may make workers in your occupation more productive?”” |
| O_optimism | Overall optimism | 1 to 10 scale | up | secondary_outcome | subjective | worker | self-reported scale | p. 5 ✓ “The third was “How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic).”” |
| O_usage_real | ChatGPT usage in real job | % of participants | up | adoption_usage | behaviour | worker | self-reported survey | p. 4 ✓ “34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T2 | T1 vs C | O_time | linear and convex incentive groups |  | ai_vs_no_ai | itt | Fig. 1 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Time taken on task, for linear and convex incentive groups. | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” |
| E2 | T2 | T1 vs C | O_time_active | linear and convex incentive groups |  | ai_vs_no_ai | itt |  | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Objective measure of time active, for linear and convex incentive groups. | p. 3 ✓ “The results look very similar for the objective measure of time active (see the supplementary materials).” |
| E3 | T2 | T1 vs C | O_grade_avg | linear and convex incentive groups |  | ai_vs_no_ai | itt | Fig. 1 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Average evaluator grade, for linear and convex incentive groups. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E4 | T2 | T1 vs C | O_grade_overall | linear and convex incentive groups |  | ai_vs_no_ai | itt |  | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall grade, for linear and convex incentive groups. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E5 | T2 | T1 vs C | O_grade_writing | linear and convex incentive groups |  | ai_vs_no_ai | itt |  | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Writing quality grade, for linear and convex incentive groups. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E6 | T2 | T1 vs C | O_grade_content | linear and convex incentive groups |  | ai_vs_no_ai | itt |  | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Content quality grade, for linear and convex incentive groups. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E7 | T2 | T1 vs C | O_grade_orig | linear and convex incentive groups |  | ai_vs_no_ai | itt |  | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Originality grade, for linear and convex incentive groups. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E8 | T2 | T1 vs C | O_grade_avg | fixed time incentive group |  | ai_vs_no_ai | itt |  | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Average evaluator grade, for fixed time incentive group. | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs (26).” |
| E9 | T2 | T1 vs C | O_usage_task | full sample |  | ai_vs_no_ai | itt |  | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage on the experimental task, for full sample. | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks... meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |
| E10 | T2 | T1 vs C | O_time | across initial grade distribution |  | interaction | itt | Fig. 2 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Time taken on task, for across initial grade distribution. | p. 4 ✓ “The control group slope is the coefficient on the task 1 grade, and the difference in slopes is the coefficient on the treatment*task 1 grade interaction.” |
| E11 | T2 | T1 vs C | O_grade_avg | across initial grade distribution |  | interaction | itt | Fig. 2 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Average evaluator grade, for across initial grade distribution. | p. 4 ✓ “The control group slope is the coefficient on the task 1 grade, and the difference in slopes is the coefficient on the treatment*task 1 grade interaction.” |
| E12 | T2 | T1 vs C | O_satisfaction | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample. | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| E13 | T2 | T1 vs C | O_efficacy | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample. | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| E14 | T2 | T1 vs C | O_worry | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Worried about replacement, for full sample. | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| E15 | T2 | T1 vs C | O_excitement | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Excited about enhancement, for full sample. | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| E16 | T2 | T1 vs C | O_optimism | full sample |  | ai_vs_no_ai | itt | Fig. 3 | In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism, for full sample. | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| E17 | T3 | T1 vs C | O_usage_real | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage in real job, for full sample, at 2-week follow-up. | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |
| E18 | T3 | T1 vs C | O_usage_real | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage in real job, for full sample, at 2-month follow-up. | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |
| E19 | T3 | T1 vs C | O_satisfaction | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E20 | T3 | T1 vs C | O_satisfaction | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E21 | T3 | T1 vs C | O_efficacy | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E22 | T3 | T1 vs C | O_efficacy | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E23 | T3 | T1 vs C | O_worry | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Worried about replacement, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E24 | T3 | T1 vs C | O_worry | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Worried about replacement, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E25 | T3 | T1 vs C | O_excitement | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Excited about enhancement, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E26 | T3 | T1 vs C | O_excitement | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Excited about enhancement, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E27 | T3 | T1 vs C | O_optimism | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |
| E28 | T3 | T1 vs C | O_optimism | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology (28).” |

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

*Notes:* This table presents descriptive statistics for our sample. We recode salary reports of >$500,000 to missing (affects two observations). “Employed” includes full-time and part-time employment.
*P < 0.10; ** P < 0.05.

### Fig. 1 (p. 3) — Treatment effects on productivity. Effects shown are restricted to the linear and convex incentive groups. ( A)a n d( B) Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups. The results look very similar for the objective measure of time active (see the supplementary materials). Also shown are treatment effect coefficients and 95% confidence intervals, rescaled to be in terms of pretreatment SDs of the outcome variable. The coefficients are estimated from regressions of the within-participant change in outcome from before to after treatment on a treatment dummy, occupation*task order fixed effects, and incentive arm fixed effects. In (A), this is at the participant level and SEs are hetero-skedasticity robust. In (B), this is at the participant-evaluator level, the regression also includes grader fixed effects, and SEs are clustered at the participant level. ( C and D) Raw graphs of the outcome distribution in the treatment versus control group on the second task; (C) is at the participant level and (D) is at the participant-evaluator level.

Shows treatment effects on time taken and average grades, and their respective distributions.

| label | value |
|---|---|
| Treatment Effect: | -0.75 SDs |
| 95% CI: | [-0.55, -0.95] |
| Control, Mean: | 27 |
| Treatment, Mean: | 17 |
| Treatment Effect: | 0.41 SDs |
| 95% CI: | [0.23, 0.59] |
| Control: Mean | 3.802 |
| Treatment: Mean | 4.53 |

Numbers found on the page: 8/8.

### Fig. 2 (p. 4) — Effects on grades and time across the initial grade distribution. Participant-evaluator observations are binned together according to the task 1 grade given to this participant by this evaluator. (A and B)W i t h i n each bin, the panels plot the average task 2 grade (A) or task 2 time taken (B) for the observations in the bin separately by treatment versus control. Also shown are the control-group slope, control-treatment differ-ence in slopes, and the 95% confidence interval for the difference. These latter results were cal-culated from a participant-evaluator level regression of the outcome variable on the task 1 grade, treatment status, treatment*task 1g r a d e ,a n dg r a d e r fixed effects, clustering SEs at the participant level. The control group slope is the coefficient on the task 1 grade, and the difference in slopes is the coefficient on the treatment*task 1 grade interaction. Note that this difference in slopes will not match up exactly with the difference between the raw slopes plotted in the graph because these raw slopes do not use grader fixed effects.

Shows the control group slope and the change in slope for the treatment group across the initial grade distribution.

| label | value |
|---|---|
| Control Slope: | 0.414 |
| Change in Slope: | -0.272 |
| 95% CI on Change: | [-0.14, -0.405] |

Numbers found on the page: 3/3.

### Fig. 3 (p. 5) — Job satisfaction, self-efficacy, and beliefs about auto-mation.(A)a n d(B) Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treat-ment and control groups. Dots are means and error bars are 95% confidence intervals for means. Also s h o w na r et h ec o e f f i c i e n t so nt h e treatment effect of a regression specified as in Fig. 1A. ( C) Cross-sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10. The first question was “How worried are you about workers in your occupation being replaced by AI? ” The second was “How optimistic are you that AI may make workers in your occupa-tion more productive?” The third was “How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic). ”

Shows treatment effects on job satisfaction, self-efficacy, and beliefs about automation.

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

- p. 1 ✓ “In a preregistered online experiment, we recruited 453 experi-enced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentiv-ized writing tasks ( 21).” — Sample size
- p. 1 ✓ “The tasks, which included writing press releases, short reports, analysis plans, and delicate emails, comprised 20- to 30-min assignments designed to resem-ble real tasks performed in these occupations.” — Task arm duration
- p. 1 ✓ “They received a base pay-ment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour.” — Payment arm structure
- p. 1 ✓ “Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correla-tion of 0.44 (23).” — Evaluator correlation
- p. 1 ✓ “We randomly assigned 50% of participants to the treatment group and 50% to the control group.” — Treatment assignment probability
- p. 1 ✓ “The control group was not told they could use Overleaf on the second task and <5% of participants subse-quently reported using it.” — Control group take-up
- p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treat-ment group.” — Attrition rate
- p. 2 ✓ “In the treatment group, 92% of treated par-ticipants successfully registered for ChatGPT, and 80% chose to use it on the second task (25).” — Treatment take-up
- p. 2 ✓ “Users gave it an average self-assessed useful-ness score of 4.4 out of 5.” — Subjective usefulness score
- p. 2 ✓ “Before treatment, 70% of our participants had heard of ChatGPT and 32% had used it before.” — Baseline ChatGPT familiarity
- p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supple-mentary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” — Usage gap between groups
- p. 2 ✓ “Our estimates reflect the effects of ChatGPT on the average productivity of the 60 to 70% of participants whose usage was determined by their treatment assignment, and constitute lower bounds on the effects of ChatGPT usage on productivity.” — Complier share
- p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” — Effect on time taken
- p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” — Effect on grades
- p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experi-enced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” — Heterogeneous treatment effects
- p. 2 ✓ “These results are virtually identical across our two main incentive schemes, which cov-ered 80% of respondents: a “linear” scheme in which respondents were paid $1 for each point they received on each submission (each of which was graded on a 1- to 7-point scale), and a “convex” scheme in which respondents were additionally paid $3 for earning a grade o f 6 o r 7 .” — Incentive arm structure
- p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task, thereby holding effort fixed across the treatment and control groups and allowing us to interpret any difference in grades as a pure effect of ChatGPT access on productive capacity.” — Fixed effort incentive arm
- p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” — Treatment effect on grades with fixed time
- p. 2 ✓ “In an additional intervention, after com-pleting the second task, 30% of the treatment group were shown their first-task human-created output and given the opportunity to edit or replace it using ChatGPT.” — Editing intervention arm size
- p. 2 ✓ “Of these participants, 19% chose to replace their re-sponse with ChatGPT ’s o u t p u t a n d a n o t h e r 17% used ChatGPT to edit their original re-sponse, suggesting that participants viewed ChatGPT as a means to improve output qual-ity as well as save time.” — Use of ChatGPT for editing
- p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task, holding the evaluator constant.” — Grade correlation in control group
- p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” — Grade correlation in treatment group
- p. 3 ✓ “In the treatment group, 33% of participants reported submitting ChatGPT’s initial output without editing it, and 53% reported editing before submit-ting.” — Rates of output editing
- p. 3 ✓ “However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min (27).” — Time spent editing
- p. 4 ✓ “Many of our treated participants had never heard of (30%) or never used (68%) ChatGPT before participating in the experiment.” — Baseline usage of treated group
- p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” — Effect on job satisfaction
- p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their oc-cupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” — Effects on subjective beliefs
- p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively, and no treatment-control imbalance in response rates.” — Follow-up survey response rates
- p. 4 ✓ “In the 2-week follow-up, 34% of former treat-ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” — 2-week follow-up usage
- p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat-ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” — 2-month follow-up usage
- p. 4 ✓ “In the 2-week follow-up, ChatGPT users gave the technology an average usefulness score o f 3 . 6 6 o u t o f 5 . 0 0 , s o m e w h a t l o w e r t h a n i n o u r main experiment, likely because of the greater length and complexity of real-world tasks.” — 2-week follow-up usefulness score

## c. The estimates mapped to the estimands

### E1 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Time taken on task, for linear and convex incentive groups.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Fig. 1 | Participant level regression of within-participant change on treatment dummy, occupation*task order FE, and incentive arm FE. |  | 27 |  |  | 17 |  |  | -0.75 SDs | -0.75 | standardized_difference | SDs |  | [-0.95, -0.55] |  |  |  |  | p. 3 ✓ “Treatment Effect:: -0.75 SDs” |
| E1_supp | supporting | text | Difference in means or basic regression reported in text. |  | 27 |  |  |  |  |  | 11 min | -11 | mean_difference | minutes |  |  |  | < 0.001 |  |  | p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” |

*Why E1_main is the main estimate:* Main result highlighted in the central figure for this outcome.

### E2 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Objective measure of time active, for linear and convex incentive groups.

*No estimate mapped.*

### E3 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Average evaluator grade, for linear and convex incentive groups.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Fig. 1 | Participant-evaluator level regression with grader FE, clustered SEs at participant level. |  | 3.802 |  |  | 4.53 |  |  | 0.41 SDs | 0.41 | standardized_difference | SDs |  | [0.23, 0.59] |  |  |  | participant level | p. 3 ✓ “Treatment Effect:: 0.41 SDs” |
| E3_supp | supporting | text | Not explicitly detailed, likely participant-level average. |  |  |  |  |  |  |  | 0.45 SDs | 0.45 | standardized_difference | SDs |  |  |  | < 0.001 |  |  | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001)” |

*Why E3_main is the main estimate:* Main result highlighted in the central figure for this outcome.

### E4 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall grade, for linear and convex incentive groups.

*No estimate mapped.*

### E5 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Writing quality grade, for linear and convex incentive groups.

*No estimate mapped.*

### E6 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Content quality grade, for linear and convex incentive groups.

*No estimate mapped.*

### E7 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Originality grade, for linear and convex incentive groups.

*No estimate mapped.*

### E8 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Average evaluator grade, for fixed time incentive group.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | text | Fixed effort incentive arm (15 mins). |  |  |  |  |  |  |  | 0.33 SDs | 0.33 | standardized_difference | SDs |  |  |  | not statistically significant |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |

*Why E8_main is the main estimate:* Only estimate provided for the fixed time incentive arm.

### E9 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage on the experimental task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | text | Difference in self-reported and objective usage. |  |  |  |  |  |  |  | 60-percentage point | 60 | mean_difference | percentage points |  |  |  |  |  |  | p. 2 ✓ “meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |

*Why E9_main is the main estimate:* Only estimate provided for this estimand.

### E10 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Time taken on task, for across initial grade distribution.

*No estimate mapped.*

### E11 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Average evaluator grade, for across initial grade distribution.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Fig. 2 | Participant-evaluator level regression of task 2 grade on task 1 grade, treatment, interaction, grader FE. |  |  |  |  |  |  |  | -0.272 | -0.272 | interaction | slope change |  | [-0.405, -0.14] |  |  |  | participant level | p. 4 ✓ “Change in Slope:: -0.272” |

*Why E11_main is the main estimate:* Only formal estimate provided for the interaction effect.

### E12 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Fig. 3 | Regression of within-participant change on treatment dummy. |  |  |  |  |  |  |  | 0.47 SDs | 0.47 | standardized_difference | SDs |  | [0.29, 0.65] |  |  |  |  | p. 5 ✓ “Treatment Effect:: 0.47 SDs” |

*Why E12_main is the main estimate:* Main estimate from the central figure on subjective outcomes.

### E13 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Fig. 3 | Regression of within-participant change on treatment dummy. |  |  |  |  |  |  |  | 0.19 SDs | 0.19 | standardized_difference | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “Treatment Effect:: 0.19 SDs” |

*Why E13_main is the main estimate:* Main estimate from the central figure on subjective outcomes.

### E14 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Worried about replacement, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Fig. 3 | Cross-sectional comparison of beliefs. |  |  |  |  |  |  |  | 0.266 SDs | 0.266 | mean_difference | SDs |  |  | 0.005 |  |  |  | p. 5 ✓ “diff:: 0.266 SDs” |

*Why E14_main is the main estimate:* Main estimate from the central figure on subjective outcomes.

### E15 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Excited about enhancement, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Fig. 3 | Cross-sectional comparison of beliefs. |  |  |  |  |  |  |  | 0.379 SDs | 0.379 | mean_difference | SDs |  |  | 0.0 |  |  |  | p. 5 ✓ “diff:: 0.379 SDs” |

*Why E15_main is the main estimate:* Main estimate from the central figure on subjective outcomes.

### E16 — In Second occupation-specific writing task (post-treatment), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Fig. 3 | Cross-sectional comparison of beliefs. |  |  |  |  |  |  |  | 0.206 SDs | 0.206 | mean_difference | SDs |  |  | 0.029 |  |  |  | p. 5 ✓ “diff:: 0.206 SDs” |

*Why E16_main is the main estimate:* Main estimate from the central figure on subjective outcomes.

### E17 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage in real job, for full sample, at 2-week follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | text | Difference in group means. |  | 18 |  |  | 34 |  |  |  |  | mean_difference | percentage points |  |  |  | < 0.001 |  |  | p. 4 ✓ “In the 2-week follow-up, 34% of former treat-ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |

*Why E17_main is the main estimate:* Only estimate provided for 2-week follow up usage.

### E18 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage in real job, for full sample, at 2-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | text | Difference in group means. |  | 27 |  |  | 42 |  |  |  |  | mean_difference | percentage points |  |  |  | < 0.01 |  |  | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat-ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |

*Why E18_main is the main estimate:* Only estimate provided for 2-month follow up usage.

### E19 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample, at 2-week follow-up.

*No estimate mapped.*

### E20 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample, at 2-month follow-up.

*No estimate mapped.*

### E21 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample, at 2-week follow-up.

*No estimate mapped.*

### E22 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample, at 2-month follow-up.

*No estimate mapped.*

### E23 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Worried about replacement, for full sample, at 2-week follow-up.

*No estimate mapped.*

### E24 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Worried about replacement, for full sample, at 2-month follow-up.

*No estimate mapped.*

### E25 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Excited about enhancement, for full sample, at 2-week follow-up.

*No estimate mapped.*

### E26 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Excited about enhancement, for full sample, at 2-month follow-up.

*No estimate mapped.*

### E27 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism, for full sample, at 2-week follow-up.

*No estimate mapped.*

### E28 — In Follow-up surveys (2-week and 2-month), Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism, for full sample, at 2-month follow-up.

*No estimate mapped.*

### Estimands without a number

- E2: The paper mentions that the results look very similar for the objective measure of time active, but does not provide specific numbers in the text or main exhibits.
- E4: The paper states there were similar increases for overall grades, but provides no numerical estimates.
- E5: The paper states there were similar increases for writing quality grades, but provides no numerical estimates.
- E6: The paper states there were similar increases for content quality grades, but provides no numerical estimates.
- E7: The paper states there were similar increases for originality grades, but provides no numerical estimates.
- E10: The paper states time dropped by ~10 min for both low and high grades but does not report a single interaction estimate or slope change for time.
- E19: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E20: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E21: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E22: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E23: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E24: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E25: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E26: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E27: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.
- E28: The paper states these subjective effects disappeared in the 2-week and 2-month follow-up surveys, but provides no numerical estimates.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Difference column: Baseline imbalance (differences in pre-treatment characteristics) between treatment and control groups.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "lab_rct" (p. 1 ✓) |
| design_type | "randomized_between" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start | "2023-01-27" (p. 1 ✓) |
| period_end | "2023-02-21" (p. 1 ✓) |
| sample_size | 453 (p. 1 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "yes" (p. 1 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Main design is between-subjects comparison on the second task, controlling for pre-treatment performance." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Occupation-specific writing task (pre-treatment)" |
| task_label | "writing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| iwa | ["4.A.3.b.6.I16", "4.A.3.b.6.I15"] |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| graded_how | "Output quality was assessed by blinded experienced professionals working in the same occupations. Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7" (p. 1 ✓) |
| task_notes | "First task completed prior to treatment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Overleaf)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals on the survey platform Prolific" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 235 (p. 1 ✓) |
| arm_description | "Instructed to register for the LaTeX editor Overleaf" (p. 1 ✓) |
| arm_notes | "Control participants." |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals on the survey platform Prolific" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 1 ✓) |
| arm_description | "Instructed to register for ChatGPT, received guidance, and permitted to use it on the second task" (p. 1 ✓) |
| arm_notes | "Treatment participants." |
| ai_model | "GPT-3.5 via ChatGPT" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Occupation-specific writing task (post-treatment)" |
| task_label | "writing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| iwa | ["4.A.3.b.6.I16", "4.A.3.b.6.I15"] |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| graded_how | "Output quality was assessed by blinded experienced professionals working in the same occupations." (p. 1 ✓) |
| task_notes | "Second task completed post-treatment assignment." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Overleaf)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals on the survey platform Prolific" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 235 (p. 1 ✓) |
| arm_description | "Instructed to register for the LaTeX editor Overleaf" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals on the survey platform Prolific" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 1 ✓) |
| arm_description | "Instructed to register for ChatGPT, received guidance, and permitted to use it on the second task" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5 via ChatGPT" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Follow-up surveys" |
| task_label | "other" [proposed: survey] (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| iwa | [] |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| graded_how | null (p. 4 ✓) |
| task_notes | "Not a work task, but outcome measurement." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Overleaf)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals on the survey platform Prolific" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 235 (p. 1 ✓) |
| arm_description | "Instructed to register for the LaTeX editor Overleaf" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals on the survey platform Prolific" (p. 1 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 1 ✓) |
| arm_description | "Instructed to register for ChatGPT, received guidance, and permitted to use it on the second task" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5 via ChatGPT" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 26 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 152/152.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T2 | C |  | Time taken on task | linear and convex incentive groups |  | reference | ✓ |  | 27 |  |  |  |  | Fig. 1 |
| T2 | T1 | C | Time taken on task | linear and convex incentive groups |  | main | ✓ |  | 17 |  | -0.75 SDs |  |  | Fig. 1 |
| T2 | T1 | C | Time taken on task | linear and convex incentive groups |  | supporting |  |  |  |  | 11 min |  | < 0.001 | text |
| T2 | C |  | Average evaluator grade | linear and convex incentive groups |  | reference | ✓ |  | 3.802 |  |  |  |  | Fig. 1 |
| T2 | T1 | C | Average evaluator grade | linear and convex incentive groups |  | main | ✓ |  | 4.53 |  | 0.41 SDs |  |  | Fig. 1 |
| T2 | T1 | C | Average evaluator grade | linear and convex incentive groups |  | supporting |  |  |  |  | 0.45 SDs |  | < 0.001 | text |
| T2 | C |  | Average evaluator grade | fixed time incentive group |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Average evaluator grade | fixed time incentive group |  | main | ✓ |  |  |  | 0.33 SDs |  | not statistically significant | text |
| T2 | C |  | ChatGPT usage on the experimental task | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | ChatGPT usage on the experimental task | full sample |  | main | ✓ |  |  |  | 60-percentage point |  |  | text |
| T2 | C |  | Average evaluator grade | across initial grade distribution |  | reference | ✓ |  |  |  |  |  |  | Fig. 2 |
| T2 | T1 | C | Average evaluator grade | across initial grade distribution |  | main | ✓ |  |  |  | -0.272 |  |  | Fig. 2 |
| T2 | C |  | Job satisfaction | full sample |  | reference | ✓ |  |  |  |  |  |  | Fig. 3 |
| T2 | T1 | C | Job satisfaction | full sample |  | main | ✓ |  |  |  | 0.47 SDs |  |  | Fig. 3 |
| T2 | C |  | Self-efficacy | full sample |  | reference | ✓ |  |  |  |  |  |  | Fig. 3 |
| T2 | T1 | C | Self-efficacy | full sample |  | main | ✓ |  |  |  | 0.19 SDs |  |  | Fig. 3 |
| T2 | C |  | Worried about replacement | full sample |  | reference | ✓ |  |  |  |  |  |  | Fig. 3 |
| T2 | T1 | C | Worried about replacement | full sample |  | main | ✓ |  |  |  | 0.266 SDs |  | 0.005 | Fig. 3 |
| T2 | C |  | Excited about enhancement | full sample |  | reference | ✓ |  |  |  |  |  |  | Fig. 3 |
| T2 | T1 | C | Excited about enhancement | full sample |  | main | ✓ |  |  |  | 0.379 SDs |  | 0.0 | Fig. 3 |
| T2 | C |  | Overall optimism | full sample |  | reference | ✓ |  |  |  |  |  |  | Fig. 3 |
| T2 | T1 | C | Overall optimism | full sample |  | main | ✓ |  |  |  | 0.206 SDs |  | 0.029 | Fig. 3 |
| T3 | C |  | ChatGPT usage in real job | full sample | 2-week follow-up | reference | ✓ |  | 18 |  |  |  |  | text |
| T3 | T1 | C | ChatGPT usage in real job | full sample | 2-week follow-up | main | ✓ |  | 34 |  |  |  | < 0.001 | text |
| T3 | C |  | ChatGPT usage in real job | full sample | 2-month follow-up | reference | ✓ |  | 27 |  |  |  |  | text |
| T3 | T1 | C | ChatGPT usage in real job | full sample | 2-month follow-up | main | ✓ |  | 42 |  |  |  | < 0.01 | text |

### Checks: 8 failing, 1 warnings

- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 235 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 218 does not appear in its quote
- **fail** `tasks[1].arms[0].n_arm` number_not_in_quote: n_arm = 235 does not appear in its quote
- **fail** `tasks[1].arms[1].n_arm` number_not_in_quote: n_arm = 218 does not appear in its quote
- **fail** `tasks[2].arms[0].n_arm` number_not_in_quote: n_arm = 235 does not appear in its quote
- **fail** `tasks[2].arms[1].n_arm` number_not_in_quote: n_arm = 218 does not appear in its quote
- **fail** `tasks[1].results[2].effect:effect_value` number_not_in_quote: effect_value = -11 does not appear in its quote
- **fail** `tasks[1].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.379 does not appear in its quote
- **warn** `tasks[1].results[21].effect:p_value` number_on_page_not_in_quote: p_value = 0.029 is on the cited page but not in the quote
