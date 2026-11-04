# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-11-04 05:50 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 32,212 input and 9,071 output tokens, about $0.17. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Occupation-specific writing tasks | 20- to 30-min assignments designed to resemble real tasks performed in these occupations, such as writing press releases, short reports, analysis plans, and delicate emails. | Experienced, college-educated professionals on Prolific | p. 1 ✓ “we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Control group (Overleaf) | Instructed to register for LaTeX editor Overleaf; not told they could use it on the second task. | Professionals assigned to control | 235 | p. 2 ✓ “Table 1. Descriptive statistics. Variable N (control) Mean (control) N (treatment) Mean (treatment) Difference ... Occupation: HR professional 235 6% 218 11% 4.6%*” | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant between the two groups.” |
| T1 | T1 |  |  | Treatment group (ChatGPT) | Instructed to register for ChatGPT, received guidance, and permitted to use it on the second task. | Professionals assigned to treatment | 218 | p. 2 ✓ “Table 1. Descriptive statistics. Variable N (control) Mean (control) N (treatment) Mean (treatment) Difference ... Occupation: HR professional 235 6% 218 11% 4.6%*” | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task if they found it useful.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_time | Time taken | Minutes | down | performance | duration | productivity_time | worker | Self-reported and objective measures | p. 1 ✓ “we collected self-reported and objective measures of participants’ time spent on the tasks and took snapshots of participants’ outputs each minute while they performed the task” |
| o_grade | Average grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by blinded experienced professionals in the same occupations | p. 1 ✓ “Output quality was assessed by blinded experienced professionals working in the same occupations.” |
| o_grade_writing | Writing quality grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by blinded experienced professionals in the same occupations | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| o_grade_content | Content quality grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by blinded experienced professionals in the same occupations | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| o_grade_original | Originality grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | Evaluated by blinded experienced professionals in the same occupations | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| o_grade_slope | Slope of task 2 grade on task 1 grade | Coefficient | neutral | performance | dispersion | performance_dispersion | worker | Regression of task 2 grade on task 1 grade with grader fixed effects | p. 4 ✓ “The control group slope is the coefficient on the task 1 grade, and the difference in slopes is the coefficient on the treatment*task 1 grade interaction.” |
| o_time_slope | Slope of task 2 time taken on task 1 grade | Coefficient | neutral | performance | dispersion | performance_dispersion | worker | Regression of task 2 time on task 1 grade | p. 4 ✓ “These latter results were calculated from a participant-evaluator level regression of the outcome variable on the task 1 grade, treatment status, treatment*task 1 grade, and grader fixed effects” |
| o_jobsat | Job satisfaction | Normalized scale (mean 0, SD 1) | up | subjective |  | secondary_outcome | worker | Self-reported on a scale of 1 to 10, then normalized | p. 5 ✓ “(A) and (B) Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| o_selfeff | Self-efficacy | Normalized scale (mean 0, SD 1) | up | subjective |  | secondary_outcome | worker | Self-reported on a scale of 1 to 10, then normalized | p. 5 ✓ “(A) and (B) Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| o_worried | Worried about workers being replaced by AI | 1 to 10 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported survey question | p. 5 ✓ “The first question was “How worried are you about workers in your occupation being replaced by AI?”” |
| o_excited | Optimistic that AI may make workers more productive | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | Self-reported survey question | p. 5 ✓ “The second was “How optimistic are you that AI may make workers in your occupation more productive?”” |
| o_optimism | Feelings about impacts of future advances in AI | 1 to 10 scale | up | subjective |  | secondary_outcome | worker | Self-reported survey question | p. 5 ✓ “The third was “How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic).”” |
| o_usage | Usage of ChatGPT in real job in the past week | Percentage of participants | up | behaviour |  | adoption_usage | worker | Self-reported in follow-up survey | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_time | T1 | T1 vs C | o_time | linear and convex incentive groups | change from before to after treatment | ai_vs_no_ai | itt | Fig. 1 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on time taken, for the linear and convex incentive groups, at the change from before to after treatment. | p. 3 ✓ “The coefficients are estimated from regressions of the within-participant change in outcome from before to after treatment on a treatment dummy” |
| e_grade | T1 | T1 vs C | o_grade | linear and convex incentive groups | change from before to after treatment | ai_vs_no_ai | itt | Fig. 1 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on average grade, for the linear and convex incentive groups, at the change from before to after treatment. | p. 3 ✓ “The coefficients are estimated from regressions of the within-participant change in outcome from before to after treatment on a treatment dummy” |
| e_grade_writing | T1 | T1 vs C | o_grade_writing | full sample | change from before to after treatment | ai_vs_no_ai | itt |  | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on writing quality grade, for the full sample, at the change from before to after treatment. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| e_grade_content | T1 | T1 vs C | o_grade_content | full sample | change from before to after treatment | ai_vs_no_ai | itt |  | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on content quality grade, for the full sample, at the change from before to after treatment. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| e_grade_original | T1 | T1 vs C | o_grade_original | full sample | change from before to after treatment | ai_vs_no_ai | itt |  | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on originality grade, for the full sample, at the change from before to after treatment. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| e_grade_fixed | T1 | T1 vs C | o_grade | third incentive arm (fixed time) | post-treatment | ai_vs_no_ai | itt |  | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on average grade, for the third incentive arm (fixed time), at post-treatment. | p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task” |
| e_grade_slope | T1 | T1 vs C | o_grade_slope | full sample | task 2 | ai_vs_no_ai | itt | Fig. 2 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on slope of task 2 grade on task 1 grade, for the full sample, at task 2. | p. 4 ✓ “The control group slope is the coefficient on the task 1 grade, and the difference in slopes is the coefficient on the treatment*task 1 grade interaction.” |
| e_time_slope | T1 | T1 vs C | o_time_slope | full sample | task 2 | ai_vs_no_ai | itt | Fig. 2 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on slope of task 2 time taken on task 1 grade, for the full sample, at task 2. | p. 4 ✓ “These latter results were calculated from a participant-evaluator level regression of the outcome variable on the task 1 grade, treatment status, treatment*task 1 grade, and grader fixed effects” |
| e_jobsat | T1 | T1 vs C | o_jobsat | full sample | change from before to after treatment | ai_vs_no_ai | itt | Fig. 3 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on job satisfaction, for the full sample, at the change from before to after treatment. | p. 5 ✓ “Also shown are the coefficients on the treatment effect of a regression specified as in Fig. 1A.” |
| e_selfeff | T1 | T1 vs C | o_selfeff | full sample | change from before to after treatment | ai_vs_no_ai | itt | Fig. 3 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on self-efficacy, for the full sample, at the change from before to after treatment. | p. 5 ✓ “Also shown are the coefficients on the treatment effect of a regression specified as in Fig. 1A.” |
| e_worried | T1 | T1 vs C | o_worried | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on worried about workers being replaced by AI, for the full sample, at post-treatment. | p. 5 ✓ “Cross-sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10.” |
| e_excited | T1 | T1 vs C | o_excited | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on optimistic that AI may make workers more productive, for the full sample, at post-treatment. | p. 5 ✓ “Cross-sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10.” |
| e_optimism | T1 | T1 vs C | o_optimism | full sample | post-treatment | ai_vs_no_ai | itt | Fig. 3 | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on feelings about impacts of future advances in AI, for the full sample, at post-treatment. | p. 5 ✓ “Cross-sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10.” |
| e_usage_2w | T1 | T1 vs C | o_usage | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on usage of ChatGPT in real job in the past week, for the full sample, at the 2-week follow-up. | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |
| e_usage_2m | T1 | T1 vs C | o_usage | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on usage of ChatGPT in real job in the past week, for the full sample, at the 2-month follow-up. | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |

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

### Fig. 1 (p. 3) — Fig. 1. Treatment effects on productivity. Effects shown are restricted to the linear and convex incentive groups. ( A) a n d ( B) Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups. The results look very similar for the objective measure of time active (see the supplementary materials). Also shown are treatment effect coefficients and 95% confidence intervals, rescaled to be in terms of pretreatment SDs of the outcome variable. The coefficients are estimated from regressions of the within-participant change in outcome from before to after treatment on a treatment dummy, occupation*task order fixed effects, and incentive arm fixed effects. In (A), this is at the participant level and SEs are hetero- skedasticity robust. In (B), this is at the participant-evaluator level, the regression also includes grader fixed effects, and SEs are clustered at the participant level. ( C and D) Raw graphs of the outcome distribution in the treatment versus control group on the second task; (C) is at the participant level and (D) is at the participant-evaluator level.

Treatment effects on productivity (time taken and average grades).

| label | value |
|---|---|
| A Treatment Effect: | -0.75 SDs |
| A 95% CI: | [-0.55, -0.95] |
| B Treatment Effect: | 0.41 SDs |
| B 95% CI: | [0.23, 0.59] |
| C Control, Mean: | 27 |
| C Treatment, Mean: | 17 |
| D Control: Mean | 3.802 |
| D Treatment: Mean | 4.53 |

Numbers found on the page: 8/8.

### Fig. 2 (p. 4) — Fig. 2. Effects on grades and time across the initial grade distribution. Participant-evaluator observations are binned together according to the task 1 grade given to this participant by this evaluator. (A and B)W i t h i n each bin, the panels plot the average task 2 grade (A) or task 2 time taken (B) for the observations in the bin separately by treatment versus control. Also shown are the control-group slope, control-treatment differ- ence in slopes, and the 95% confidence interval for the difference. These latter results were cal- culated from a participant- evaluator level regression of the outcome variable on the task 1 grade, treatment status, treatment*task 1 g r a d e , a n d g r a d e r fixed effects, clustering SEs at the participant level. The control group slope is the coefficient on the task 1 grade, and the difference in slopes is the coefficient on the treatment*task 1 grade interaction. Note that this difference in slopes will not match up exactly with the difference between the raw slopes plotted in the graph because these raw slopes do not use grader fixed effects.

Effects on grades and time across the initial grade distribution.

| label | value |
|---|---|
| A Control Slope: | 0.414 |
| A Change in Slope: | -0.272 |
| A 95% CI on Change: | [-0.14, -0.405] |

Numbers found on the page: 3/3.

### Fig. 3 (p. 5) — Fig. 3. Job satisfaction, self- efficacy, and beliefs about auto- mation.(A) a n d (B) Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treat- ment and control groups. Dots are means and error bars are 95% confidence intervals for means. Also s h o w n a r e t h e c o e f f i c i e n t s o n t h e treatment effect of a regression specified as in Fig. 1A. ( C) Cross- sectional comparison of beliefs about automation in the treatment and control group, all on a scale of 1 to 10. The first question was “How worried are you about workers in your occupation being replaced by AI? ” The second was “How optimistic are you that AI may make workers in your occupa- tion more productive?” The third was “How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic). ”

Treatment effects on job satisfaction, self-efficacy, and beliefs about automation.

| label | value |
|---|---|
| A Treatment Effect: | 0.47 SDs |
| A 95% CI: | [0.29, 0.65] |
| B Treatment Effect: | 0.19 SDs |
| B 95% CI: | [-0.01, 0.39] |
| C Worried About Replacement diff: | 0.266 SDs |
| C Worried About Replacement p-value: | 0.005 |
| C Excited About Enhancement diff: | 0.379 SDs |
| C Excited About Enhancement p-value: | 0.000 |
| C Overall Optimism diff: | 0.206 SDs |
| C Overall Optimism p-value: | 0.029 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 1 ✓ “In a preregistered online experiment, we recruited 453 experi- enced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentiv- ized writing tasks ( 21).” — Sample size
- p. 1 ✓ “The experiment took place from 27 January to 21 February 2023 and involved GPT-3.5.” — Dates and model version
- p. 1 ✓ “The tasks, which included writing press releases, short reports, analysis plans, and delicate emails, comprised 20- to 30-min assignments designed to resem- ble real tasks performed in these occupations.” — Task duration
- p. 1 ✓ “They received a base pay- ment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour.” — Payment and incentive
- p. 1 ✓ “Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs c a r e f u l l y o n a s c a l e o f 1 t o 7 (22).” — Grading scale
- p. 1 ✓ “Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correla- tion of 0.44 (23).” — Evaluators and correlation
- p. 1 ✓ “We randomly assigned 50% of participants to the treatment group and 50% to the control group.” — Randomization
- p. 1 ✓ “The control group was not told they could use Overleaf on the second task and <5% of participants subse- quently reported using it.” — Control group alternative tool usage
- p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treat- ment group.” — Attrition rate
- p. 2 ✓ “In the treatment group, 92% of treated par- ticipants successfully registered for ChatGPT, and 80% chose to use it on the second task (25).” — ChatGPT registration and usage rates
- p. 2 ✓ “Users gave it an average self-assessed useful- ness score of 4.4 out of 5.” — Self-assessed usefulness
- p. 2 ✓ “Before treatment, 70% of our participants had heard of ChatGPT and 32% had used it before.” — Prior ChatGPT exposure
- p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supple- mentary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” — Control group ChatGPT usage
- p. 2 ✓ “Our estimates reflect the effects of ChatGPT on the average productivity of the 60 to 70% of participants whose usage was determined by their treatment assignment, and constitute lower bounds on the effects of ChatGPT usage on productivity.” — Compliers percentage
- p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” — Effect on time taken
- p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” — Effect on grades
- p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experi- enced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” — Heterogeneous effects by baseline grade
- p. 2 ✓ “These results are virtually identical across our two main incentive schemes, which cov- ered 80% of respondents: a “linear” scheme in which respondents were paid $1 for each point they received on each submission (each of which was graded on a 1- to 7-point scale), and a “convex” scheme in which respondents were additionally paid $3 for earning a grade o f 6 o r 7 .” — Distribution of incentive schemes
- p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task, thereby holding effort fixed across the treatment and control groups and allowing us to interpret any difference in grades as a pure effect of ChatGPT access on productive capacity.” — Third incentive arm details
- p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” — Effect in fixed-time arm
- p. 2 ✓ “In an additional intervention, after com- pleting the second task, 30% of the treatment group were shown their first-task human- created output and given the opportunity to edit or replace it using ChatGPT.” — Additional intervention assignment
- p. 2 ✓ “Of these participants, 19% chose to replace their re- sponse with ChatGPT ’s o u t p u t a n d a n o t h e r 17% used ChatGPT to edit their original re- sponse, suggesting that participants viewed ChatGPT as a means to improve output qual- ity as well as save time.” — Replacement and edit rates
- p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task, holding the evaluator constant.” — Control group grade correlation
- p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” — Treatment group grade correlation
- p. 3 ✓ “In the treatment group, 33% of participants reported submitting ChatGPT’s initial output without editing it, and 53% reported editing before submit- ting.” — Editing behavior
- p. 3 ✓ “However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min (27).” — Time spent editing
- p. 4 ✓ “Many of our treated participants had never heard of (30%) or never used (68%) ChatGPT before participating in the experiment.” — Lack of prior exposure in treatment group
- p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” — Effect on job satisfaction
- p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their oc- cupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” — Effects on concern, excitement, optimism
- p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively, and no treatment- control imbalance in response rates.” — Follow-up survey response rates
- p. 4 ✓ “In the 2-week follow-up, 34% of former treat- ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” — ChatGPT usage after 2 weeks
- p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat- ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” — ChatGPT usage after 2 months
- p. 4 ✓ “In the 2-week follow-up, ChatGPT users gave the technology an average usefulness score o f 3 . 6 6 o u t o f 5 . 0 0 , s o m e w h a t l o w e r t h a n i n o u r main experiment, likely because of the greater length and complexity of real-world tasks.” — Follow-up usefulness score
- p. 4 ✓ “The one-third of nonusers who claimed that it was not useful in their job mostly said that this was because the chatbot lacks context-specific k n o w l e d g e t h a t f o r m s a n i m p o r t a n t p a r t o f their writing.” — Reason for non-use

## c. The estimates mapped to the estimands

### e_time — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on time taken, for the linear and convex incentive groups, at the change from before to after treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_time_1 | main | Fig. 1, panel A, row Treatment Effect | Regression of the within-participant change in outcome from before to after treatment on a treatment dummy, occupation*task order fixed effects, and incentive arm fixed effects. |  |  |  |  |  |  |  | -0.75 SDs | -0.75 | regression_coefficient | SDs |  | [-0.95, -0.55] |  | < 0.001 |  |  | p. 3 ✓ “Treatment Effect: -0.75 SDs” | p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” |

*Why est_e_time_1 is the main estimate:* Lead specification shown in Figure 1 Panel A.

### e_grade — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on average grade, for the linear and convex incentive groups, at the change from before to after treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_grade_1 | main | Fig. 1, panel B, row Treatment Effect | Participant-evaluator level regression of the within-participant change in outcome on a treatment dummy, occupation*task order, incentive arm, and grader fixed effects. |  |  |  |  |  |  |  | 0.41 SDs | 0.41 | regression_coefficient | SDs |  | [0.23, 0.59] |  |  |  | participant | p. 3 ✓ “Treatment Effect: 0.41 SDs” |  |
| est_e_grade_2 | supporting | text | Difference in average evaluator grades. |  |  |  |  |  |  |  | 0.45 SDs | 0.45 | mean_difference | SDs |  |  |  | < 0.001 |  |  | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001)” |  |

*Why est_e_grade_1 is the main estimate:* Lead specification shown in Figure 1 Panel B.

### e_grade_writing — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on writing quality grade, for the full sample, at the change from before to after treatment.

*No estimate mapped.*

### e_grade_content — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on content quality grade, for the full sample, at the change from before to after treatment.

*No estimate mapped.*

### e_grade_original — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on originality grade, for the full sample, at the change from before to after treatment.

*No estimate mapped.*

### e_grade_fixed — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on average grade, for the third incentive arm (fixed time), at post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_grade_fixed_1 | main | text | Difference in grades for the third incentive arm with exactly 15 min spent. |  |  |  |  |  |  |  | 0.33 SDs | 0.33 | mean_difference | SDs |  |  |  |  |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |  |

*Why est_e_grade_fixed_1 is the main estimate:* Only estimate reported for the fixed-time incentive arm.

### e_grade_slope — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on slope of task 2 grade on task 1 grade, for the full sample, at task 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_grade_slope_1 | main | Fig. 2, panel A, row Change in Slope | Participant-evaluator level regression of the outcome on task 1 grade, treatment status, treatment*task 1 grade, and grader fixed effects. |  |  |  |  |  |  |  | -0.272 | -0.272 | interaction |  |  | [-0.405, -0.14] |  | < 0.001 |  | participant | p. 4 ✓ “- A Change in Slope:: -0.272” | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |

*Why est_e_grade_slope_1 is the main estimate:* Main estimate shown in Figure 2A.

### e_time_slope — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on slope of task 2 time taken on task 1 grade, for the full sample, at task 2.

*No estimate mapped.*

### e_jobsat — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on job satisfaction, for the full sample, at the change from before to after treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_jobsat_1 | main | Fig. 3, panel A, row Treatment Effect | Regression on treatment effect specified as in Fig. 1A. |  |  |  |  |  |  |  | 0.47 SDs | 0.47 | regression_coefficient | SDs |  | [0.29, 0.65] |  | < 0.001 |  |  | p. 5 ✓ “Treatment Effect: 0.47 SDs” | p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |

*Why est_e_jobsat_1 is the main estimate:* Main estimate shown in Figure 3A.

### e_selfeff — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on self-efficacy, for the full sample, at the change from before to after treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_selfeff_1 | main | Fig. 3, panel B, row Treatment Effect | Regression on treatment effect specified as in Fig. 1A. |  |  |  |  |  |  |  | 0.19 SDs | 0.19 | regression_coefficient | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “Treatment Effect: 0.19 SDs” |  |

*Why est_e_selfeff_1 is the main estimate:* Main estimate shown in Figure 3B.

### e_worried — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on worried about workers being replaced by AI, for the full sample, at post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_worried_1 | main | Fig. 3, panel C, row Worried About Replacement diff | Cross-sectional comparison. |  |  |  |  |  |  |  | 0.266 SDs | 0.266 | mean_difference | SDs |  |  | 0.005 | < 0.01 |  |  | p. 5 ✓ “- C Worried About Replacement diff:: 0.266 SDs” | p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement” |

*Why est_e_worried_1 is the main estimate:* Main estimate shown in Figure 3C.

### e_excited — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on optimistic that AI may make workers more productive, for the full sample, at post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_excited_1 | main | Fig. 3, panel C, row Excited About Enhancement diff | Cross-sectional comparison. |  |  |  |  |  |  |  | 0.379 SDs | 0.379 | mean_difference | SDs |  |  | 0.0 | < 0.001 |  |  | p. 5 ✓ “- C Excited About Enhancement diff:: 0.379 SDs” | p. 4 ✓ “and excitement about (P < 0.001) future effects of AI on their oc- cupations rose” |

*Why est_e_excited_1 is the main estimate:* Main estimate shown in Figure 3C.

### e_optimism — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on feelings about impacts of future advances in AI, for the full sample, at post-treatment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_optimism_1 | main | Fig. 3, panel C, row Overall Optimism diff | Cross-sectional comparison. |  |  |  |  |  |  |  | 0.206 SDs | 0.206 | mean_difference | SDs |  |  | 0.029 | < 0.05 |  |  | p. 5 ✓ “- C Overall Optimism diff:: 0.206 SDs” | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |

*Why est_e_optimism_1 is the main estimate:* Main estimate shown in Figure 3C.

### e_usage_2w — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on usage of ChatGPT in real job in the past week, for the full sample, at the 2-week follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_usage_2w_1 | main | text | Difference in percentage of participants self-reporting usage. |  | 18.0 |  |  | 34.0 |  |  |  |  | mean_difference | percentage points |  |  |  | < 0.001 |  |  | p. 4 ✓ “In the 2-week follow-up, 34% of former treat- ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |  |

*Why est_e_usage_2w_1 is the main estimate:* Only estimate available for 2-week follow up.

### e_usage_2m — In occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on usage of ChatGPT in real job in the past week, for the full sample, at the 2-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_usage_2m_1 | main | text | Difference in percentage of participants self-reporting usage. |  | 27.0 |  |  | 42.0 |  |  |  |  | mean_difference | percentage points |  |  |  | < 0.01 |  |  | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat- ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |  |

*Why est_e_usage_2m_1 is the main estimate:* Only estimate available for 2-month follow up.

### Estimands without a number

- e_grade_writing: No numerical estimates provided in the exhibits or text for writing quality grades.
- e_grade_content: No numerical estimates provided in the exhibits or text for content quality grades.
- e_grade_original: No numerical estimates provided in the exhibits or text for originality grades.
- e_time_slope: The numbers for Figure 2 Panel B are neither transcribed in the exhibits nor stated in the text.

### Effect estimates in the exhibits that belong to no estimand

- Fig. 1, C Control, Mean:: 27 and Treatment, Mean:: 17: Mean time taken on the second task (post-treatment level rather than change)
- Fig. 1, D Control: Mean: 3.802 and Treatment: Mean: 4.53: Mean grade on the second task (post-treatment level rather than change)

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
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The task consists of writing tasks spanning multiple professional domains, so 'not_applicable' is used for SOC major group." |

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
| n_arm | 235 (p. 2 ✓) |
| arm_description | "Instructed to register for LaTeX editor Overleaf; not told they could use it on the second task." (p. 1 ✓) |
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
| n_arm | 218 (p. 2 ✓) |
| arm_description | "Instructed to register for ChatGPT, received guidance, and permitted to use it on the second task." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 23 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 81/81.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time taken | linear and convex incentive groups | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 1, panel A, row Treatment Effect |
| T1 | T1 | C | Time taken | linear and convex incentive groups | change from before to after treatment | main | ✓ |  |  |  | -0.75 SDs |  | < 0.001 | Fig. 1, panel A, row Treatment Effect |
| T1 | C |  | Average grade | linear and convex incentive groups | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 1, panel B, row Treatment Effect |
| T1 | T1 | C | Average grade | linear and convex incentive groups | change from before to after treatment | main | ✓ |  |  |  | 0.41 SDs |  |  | Fig. 1, panel B, row Treatment Effect |
| T1 | T1 | C | Average grade | linear and convex incentive groups | change from before to after treatment | supporting |  |  |  |  | 0.45 SDs |  | < 0.001 | text |
| T1 | C |  | Average grade | third incentive arm (fixed time) | post-treatment | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average grade | third incentive arm (fixed time) | post-treatment | main | ✓ |  |  |  | 0.33 SDs |  |  | text |
| T1 | C |  | Slope of task 2 grade on task 1 grade | full sample | task 2 | reference | ✓ |  |  |  |  |  |  | Fig. 2, panel A, row Change in Slope |
| T1 | T1 | C | Slope of task 2 grade on task 1 grade | full sample | task 2 | main | ✓ |  |  |  | -0.272 |  | < 0.001 | Fig. 2, panel A, row Change in Slope |
| T1 | C |  | Job satisfaction | full sample | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel A, row Treatment Effect |
| T1 | T1 | C | Job satisfaction | full sample | change from before to after treatment | main | ✓ |  |  |  | 0.47 SDs |  | < 0.001 | Fig. 3, panel A, row Treatment Effect |
| T1 | C |  | Self-efficacy | full sample | change from before to after treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel B, row Treatment Effect |
| T1 | T1 | C | Self-efficacy | full sample | change from before to after treatment | main | ✓ |  |  |  | 0.19 SDs |  |  | Fig. 3, panel B, row Treatment Effect |
| T1 | C |  | Worried about workers being replaced by AI | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Worried About Replacement diff |
| T1 | T1 | C | Worried about workers being replaced by AI | full sample | post-treatment | main | ✓ |  |  |  | 0.266 SDs |  | < 0.01 | Fig. 3, panel C, row Worried About Replacement diff |
| T1 | C |  | Optimistic that AI may make workers more productive | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Excited About Enhancement diff |
| T1 | T1 | C | Optimistic that AI may make workers more productive | full sample | post-treatment | main | ✓ |  |  |  | 0.379 SDs |  | < 0.001 | Fig. 3, panel C, row Excited About Enhancement diff |
| T1 | C |  | Feelings about impacts of future advances in AI | full sample | post-treatment | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Overall Optimism diff |
| T1 | T1 | C | Feelings about impacts of future advances in AI | full sample | post-treatment | main | ✓ |  |  |  | 0.206 SDs |  | < 0.05 | Fig. 3, panel C, row Overall Optimism diff |
| T1 | C |  | Usage of ChatGPT in real job in the past week | full sample | 2-week follow-up | reference | ✓ |  | 18.0 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in real job in the past week | full sample | 2-week follow-up | main | ✓ |  | 34.0 |  |  |  | < 0.001 | text |
| T1 | C |  | Usage of ChatGPT in real job in the past week | full sample | 2-month follow-up | reference | ✓ |  | 27.0 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in real job in the past week | full sample | 2-month follow-up | main | ✓ |  | 42.0 |  |  |  | < 0.01 | text |

### Checks: 0 failing, 0 warnings


