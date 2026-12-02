# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 66,291 input and 51,561 output tokens, about $0.75. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Occupation-specific writing tasks | Two occupation-specific, incentivized writing tasks (press releases, short reports, analysis plans, and delicate emails) completed by experienced professionals, with the first task serving as a pretreatment baseline and the second as a posttreatment task. | 453 experienced, college-educated professionals on the survey platform Prolific | p. 1 ✓ “In a preregistered online experiment, we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Control | Instructed to register for the LaTeX editor Overleaf. | College-educated professionals. | 235 | p. 2 ✓ “Occupation: HR professional \| 235 \| 6% \| 218 \| 11% \| 4.6%*” | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant between the two groups.” |
| T1 | T1 |  |  | Treatment | Instructed to register for ChatGPT, received guidance on using it, and permitted to use it. | College-educated professionals. | 218 | p. 2 ✓ “Occupation: HR professional \| 235 \| 6% \| 218 \| 11% \| 4.6%*” | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task if they found it useful.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | attrition rate | percentage | down | behaviour |  | other | worker | drop-out from the experiment between tasks | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” |
| O2 | used ChatGPT on the tasks | percentage | up | behaviour |  | adoption_usage | worker | Self-reported and objective measures of usage during the task | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks” |
| O3 | time taken | minutes | down | performance | duration | productivity_time | worker | self-reported and objective measures of participants’ time spent on the tasks | p. 1 ✓ “we collected self-reported and objective measures of participants’ time spent on the tasks and took snapshots of participants ’ outputs each minute while they performed the task” |
| O4 | evaluator grades | standard deviations | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals working in the same occupations on a scale of 1 to 7 | p. 1 ✓ “Output quality was assessed by blinded experienced professionals working in the same occupations. Evaluators were asked to treat the output as if encountered in a work setting” |
| O5 | grades for writing quality | standard deviations | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O6 | grades for content quality | standard deviations | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O7 | grades for originality | standard deviations | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O8 | job satisfaction | standard deviations | up | subjective |  | secondary_outcome | worker | self-reported through a battery of questions on scales of 1 to 10 | p. 4 ✓ “We used a battery of questions to assess their subjective reactions to encountering the technology. As depicted in Fig. 3, participants enjoyed the tasks more” |
| O9 | self-efficacy | standard deviations | up | subjective |  | secondary_outcome | worker | self-reported on scales of 1 to 10, normalized | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment” |
| O10 | worried about replacement | scale of 1 to 10 | neutral | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 5 ✓ “The first question was “How worried are you about workers in your occupation being replaced by AI?”” |
| O11 | excited about enhancement | scale of 1 to 10 | up | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 5 ✓ “The second was “How optimistic are you that AI may make workers in your occupation more productive?”” |
| O12 | overall optimism | scale of 1 to 10 | up | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 5 ✓ “The third was “How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic).”” |
| O13 | slope of task 2 grade on task 1 grade | coefficient | neutral | performance | dispersion | performance_dispersion | output | participant-evaluator level regression of the outcome variable on the task 1 grade | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| O14 | usage of ChatGPT in real job | percentage | up | behaviour |  | adoption_usage | worker | self-reported in follow-up surveys | p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In T1, Treatment versus Control on attrition rate. | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” |
| E2 | T1 | T1 vs C | O2 | full sample | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, Treatment versus Control on used ChatGPT on the tasks, at second task (post-treatment). | p. 2 ✓ “meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |
| E3 | T1 | T1 vs C | O3 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  | Fig. 1 | In T1, Treatment versus Control on time taken, for linear and convex incentive groups, at second task (post-treatment). | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group” |
| E4 | T1 | T1 vs C | O4 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  | Fig. 1 | In T1, Treatment versus Control on evaluator grades, for linear and convex incentive groups, at second task (post-treatment). | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001)” |
| E5 | T1 | T1 vs C | O5 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, Treatment versus Control on grades for writing quality, for linear and convex incentive groups, at second task (post-treatment). | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E6 | T1 | T1 vs C | O6 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, Treatment versus Control on grades for content quality, for linear and convex incentive groups, at second task (post-treatment). | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E7 | T1 | T1 vs C | O7 | linear and convex incentive groups | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, Treatment versus Control on grades for originality, for linear and convex incentive groups, at second task (post-treatment). | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E8 | T1 | T1 vs C | O4 | fixed 15-minute time arm | second task (post-treatment) | ai_vs_no_ai |  |  | In T1, Treatment versus Control on evaluator grades, for fixed 15-minute time arm, at second task (post-treatment). | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs” |
| E9 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Fig. 2 | In T1, Treatment versus Control on slope of task 2 grade on task 1 grade. | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| E10 | T1 | T1 vs C | O8 | full sample | second task (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In T1, Treatment versus Control on job satisfaction, at second task (post-treatment). | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| E11 | T1 | T1 vs C | O9 | full sample | second task (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In T1, Treatment versus Control on self-efficacy, at second task (post-treatment). | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| E12 | T1 | T1 vs C | O10 | full sample | second task (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In T1, Treatment versus Control on worried about replacement, at second task (post-treatment). | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E13 | T1 | T1 vs C | O11 | full sample | second task (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In T1, Treatment versus Control on excited about enhancement, at second task (post-treatment). | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E14 | T1 | T1 vs C | O12 | full sample | second task (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In T1, Treatment versus Control on overall optimism, at second task (post-treatment). | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| E15 | T1 | T1 vs C | O14 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on usage of ChatGPT in real job, at 2-week follow-up. | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |
| E16 | T1 | T1 vs C | O14 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on usage of ChatGPT in real job, at 2-month follow-up. | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |
| E17 | T1 | T1 vs C | O8 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on job satisfaction, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E18 | T1 | T1 vs C | O9 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on self-efficacy, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E19 | T1 | T1 vs C | O10 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on worried about replacement, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E20 | T1 | T1 vs C | O11 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on excited about enhancement, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E21 | T1 | T1 vs C | O12 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on overall optimism, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E22 | T1 | T1 vs C | O8 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on job satisfaction, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E23 | T1 | T1 vs C | O9 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on self-efficacy, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E24 | T1 | T1 vs C | O10 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on worried about replacement, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E25 | T1 | T1 vs C | O11 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on excited about enhancement, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| E26 | T1 | T1 vs C | O12 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In T1, Treatment versus Control on overall optimism, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |

## b. The exhibits as printed

### Table 1 (p. 2) — Descriptive statistics.

Cells found on the page: 60/60 (table_cells).

| Variable | N (control) | Mean (control) | N (treatment) | Mean (treatment) | Difference |
|---|---|---|---|---|---|
| Annual salary in main job ($) | 234 | 67,764 | 213 | 71,938 | 4173............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Years of tenure in occupation | 234 | 10.49 | 215 | 10.07 | –0.43............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Employed | 226 | 91% | 210 | 96% | 5.0%**............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Occupation: HR professional | 235 | 6% | 218 | 11% | 4.6%*............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Occupation: business consultant | 235 | 13% | 218 | 11% | –1.3%............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Occupation: data analyst | 235 | 11% | 218 | 11% | –0.0%............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Occupation: grant writer | 235 | 16% | 218 | 17% | 1.2%............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Occupation: manager | 235 | 43% | 218 | 41% | –1.7%............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Occupation: marketer | 235 | 11% | 218 | 9% | –2.3%............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Time spent (task 1, min) | 227 | 26.10 | 212 | 26.58 | 0.47............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Average grade (task 1) | 233 | 3.63 | 211 | 3.77 | 0.15............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Job satisfaction (task 1, scale of 1 to 10) | 234 | 6.30 | 215 | 6.34 | 0.04............................................................................................................................... ............................................................................................................................... .............................................................................. |
| Self-efficacy (task 1, scale of 1 to 10) | 234 | 6.89 | 215 | 6.90 | 0.01 ............................................................................................................................... ............................................................................................................................... .............................................................................. |

*Notes:* This table presents descriptive statistics for our sample. We recode salary reports of >$500,000 to missing (affects two observations). “Employed” includes full-time and part-time employment. *P < 0.10; ** P < 0.05.

### Fig. 1 (p. 3) — Fig. 1. Treatment effects on productivity.

Effects shown are restricted to the linear and convex incentive groups. Depicts means and distributions for time taken and grades on tasks.

| label | value |
|---|---|
| Treatment Effect: | -0.75 SDs |
| 95% CI: | [-0.55, -0.95] |
| Self-Reported Time Spent (Minutes) | 15, 20, 25, 30, 35 |
| Treatment Effect: | 0.41 SDs |
| 95% CI: | [0.23, 0.59] |
| Mean Grade | 3.6, 4, 4.4, 4.8, 5.2 |
| Minutes Spent on Second Task | 0-5, 6-10, 11-15, 16-20, 21-25, 26-30, 31-35, 36-40, 41-45, >45 |
| Percent of Respondents | 0, 5, 10, 15, 20, 25 |
| Control, Mean: | 27 |
| Treatment, Mean: | 17 |
| Second-Task Grade | 1, 2, 3, 4, 5, 6, 7 |
| Percent of Essay-Grades | 0, 10, 20, 30, 40, 50 |
| Control: Mean | 3.802 |
| Treatment: Mean | 4.53 |

Numbers found on the page: 13/14.

### Fig. 2 (p. 4) — Fig. 2. Effects on grades and time across the initial grade distribution.

Shows effects on task 2 grades and time taken across the task 1 initial grade distribution for treatment versus control groups.

| label | value |
|---|---|
| Control Slope: | 0.414 |
| Change in Slope: | -0.272 |
| 95% CI on Change: | [-0.14, -0.405] |
| Grade: Task 1 | 1, 2, 3, 4, 5, 6, 7 |
| Grade: Task 2 | 2, 3, 4, 5, 6 |
| Time Taken: Task 2 | 10, 15, 20, 25, 30, 35, 40 |

Numbers found on the page: 6/6.

### Fig. 3 (p. 5) — Fig. 3. Job satisfaction, self-efficacy, and beliefs about automation.

Displays outcomes for job satisfaction, self-efficacy, and automated-related beliefs (worried about replacement, excited about enhancement, overall optimism) for treatment vs control.

| label | value |
|---|---|
| Treatment Effect: | 0.47 SDs |
| 95% CI: | [0.29, 0.65] |
| Job Satisfaction (SDs) | -.4, -.2, 0, .2, .4 |
| Treatment Effect: | 0.19 SDs |
| 95% CI: | [-0.01, 0.39] |
| Self-Efficacy (SDs) | -.2, -.1, 0, .1, .2 |
| diff: | 0.266 SDs |
| p-value: | 0.005 |
| diff: | 0.379 SDs |
| p-value: | 0.000 |
| diff: | 0.206 SDs |
| p-value: | 0.029 |
| Average Response (1-10 Scale) | 4, 5, 6, 7, 8 |

Numbers found on the page: 13/13.

### Numbers stated in the text

- p. 1 ✓ “In a preregistered online experiment, we recruited 453 experi-enced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentiv-ized writing tasks ( 21).” — Sample size and experimental setup
- p. 1 ✓ “The tasks, which included writing press releases, short reports, analysis plans, and delicate emails, comprised 20- to 30-min assignments designed to resem-ble real tasks performed in these occupations.” — Task duration
- p. 1 ✓ “They received a base pay-ment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour.” — Incentives and base payment
- p. 1 ✓ “Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs c a r e f u l l y o n a s c a l e o f 1 t o 7 (22).” — Grading scale for evaluators
- p. 1 ✓ “Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correla-tion of 0.44 (23).” — Evaluators per essay and correlation
- p. 1 ✓ “We randomly assigned 50% of participants to the treatment group and 50% to the control group.” — Treatment allocation percentages
- p. 1 ✓ “The control group was not told they could use Overleaf on the second task and <5% of participants subse-quently reported using it.” — Control group Overleaf usage
- p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treat-ment group.” — Attrition rates by group
- p. 2 ✓ “In the treatment group, 92% of treated par-ticipants successfully registered for ChatGPT, and 80% chose to use it on the second task (25).” — Registration and usage of ChatGPT in treatment group
- p. 2 ✓ “Users gave it an average self-assessed useful-ness score of 4.4 out of 5.” — Usefulness score
- p. 2 ✓ “Before treatment, 70% of our participants had heard of ChatGPT and 32% had used it before.” — Prior awareness and usage of ChatGPT
- p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supple-mentary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” — Control group usage and usage gap
- p. 2 ✓ “Our estimates reflect the effects of ChatGPT on the average productivity of the 60 to 70% of participants whose usage was determined by their treatment assignment, and constitute lower bounds on the effects of ChatGPT usage on productivity.” — Percentage of compliers
- p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” — Effect on time taken
- p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” — Effect on average grades
- p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experi-enced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” — Individual treatment effects by initial grade
- p. 2 ✓ “These results are virtually identical across our two main incentive schemes, which cov-ered 80% of respondents: a “linear” scheme in which respondents were paid $1 for each point they received on each submission (each of which was graded on a 1- to 7-point scale), and a “convex” scheme in which respondents were additionally paid $3 for earning a grade o f 6 o r 7 .” — Incentive scheme arms detail
- p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task, thereby holding effort fixed across the treatment and control groups and allowing us to interpret any difference in grades as a pure effect of ChatGPT access on productive capacity.” — Third incentive arm description
- p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” — Grade effect in third incentive arm
- p. 2 ✓ “In an additional intervention, after com-pleting the second task, 30% of the treatment group were shown their first-task human-created output and given the opportunity to edit or replace it using ChatGPT.” — Editing opportunity intervention arm
- p. 2 ✓ “Of these participants, 19% chose to replace their re-sponse with ChatGPT ’s o u t p u t a n d a n o t h e r 17% used ChatGPT to edit their original re-sponse, suggesting that participants viewed ChatGPT as a means to improve output qual-ity as well as save time.” — Editing intervention choices
- p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task, holding the evaluator constant.” — Control group grade correlation
- p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treat-ment: The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” — Treatment group grade correlation
- p. 3 ✓ “In the treatment group, 33% of participants reported submitting ChatGPT’s initial output without editing it, and 53% reported editing before submit-ting.” — Editing behaviors
- p. 3 ✓ “However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min (27).” — Time spent editing
- p. 4 ✓ “Many of our treated participants had never heard of (30%) or never used (68%) ChatGPT before participating in the experiment.” — Prior experience among treated participants
- p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” — Effect on job satisfaction
- p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their oc-cupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” — Effects on concern, excitement, and overall optimism
- p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively, and no treatment-control imbalance in response rates.” — Follow-up survey response rates
- p. 4 ✓ “In the 2-week follow-up, 34% of former treat-ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” — Usage at 2-week follow-up
- p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat-ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” — Usage at 2-month follow-up
- p. 4 ✓ “In the 2-week follow-up, ChatGPT users gave the technology an average usefulness score o f 3 . 6 6 o u t o f 5 . 0 0 , s o m e w h a t l o w e r t h a n i n o u r main experiment, likely because of the greater length and complexity of real-world tasks.” — Usefulness rating at 2-week follow-up

## c. The estimates mapped to the estimands

### E1 — In T1, Treatment versus Control on attrition rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | raw percentage |  | 6 |  |  | 11 |  |  |  |  |  |  |  |  |  |  |  |  | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treat-ment group.” |  |

*Why E1_1 is the main estimate:* Only estimate of this estimand provided in the paper.

### E2 — In T1, Treatment versus Control on used ChatGPT on the tasks, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | percentage point gap in usage |  |  |  |  |  |  |  | 60-percentage point | 60 | mean_difference | percentage points |  |  |  |  |  |  | p. 2 ✓ “meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |  |

*Why E2_1 is the main estimate:* Only estimate of this estimand provided in the paper.

### E3 — In T1, Treatment versus Control on time taken, for linear and convex incentive groups, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Fig. 1, panel A | standardized difference |  | 27 |  |  |  |  |  | -0.75 SDs | -0.75 | standardized_difference | SDs |  | [-0.95, -0.55] |  |  |  |  | p. 3 ✓ “Treatment Effect:: -0.75 SDs” |  |
| E3_2 | supporting | Fig. 1, panel C | raw difference in minutes |  | 27 |  |  | 17 |  |  | 11 min | -11 | mean_difference | minutes |  |  |  | <0.001 |  |  | p. 3 ✓ “Control, Mean:: 27” | p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” |

*Why E3_1 is the main estimate:* Main standardized effect size presented in the primary figure.

### E4 — In T1, Treatment versus Control on evaluator grades, for linear and convex incentive groups, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Fig. 1, panel B | standardized difference |  | 3.802 |  |  |  |  |  | 0.41 SDs | 0.41 | standardized_difference | SDs |  | [0.23, 0.59] |  |  |  |  | p. 3 ✓ “Treatment Effect:: 0.41 SDs” |  |
| E4_2 | supporting | Fig. 1, panel D | raw means |  | 3.802 |  |  | 4.53 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Control: Mean 3.802” |  |

*Why E4_1 is the main estimate:* Main standardized effect size presented in the primary figure.

### E5 — In T1, Treatment versus Control on grades for writing quality, for linear and convex incentive groups, at second task (post-treatment).

*No estimate mapped.*

### E6 — In T1, Treatment versus Control on grades for content quality, for linear and convex incentive groups, at second task (post-treatment).

*No estimate mapped.*

### E7 — In T1, Treatment versus Control on grades for originality, for linear and convex incentive groups, at second task (post-treatment).

*No estimate mapped.*

### E8 — In T1, Treatment versus Control on evaluator grades, for fixed 15-minute time arm, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | standardized difference |  |  |  |  |  |  |  | 0.33 SDs | 0.33 | standardized_difference | SDs |  |  |  |  |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |  |

*Why E8_1 is the main estimate:* Only estimate of this estimand provided in the paper.

### E9 — In T1, Treatment versus Control on slope of task 2 grade on task 1 grade.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Fig. 2 | difference in slopes |  | 0.414 |  |  |  |  |  | -0.272 | -0.272 | interaction |  |  | [-0.405, -0.14] |  | <0.001 |  |  | p. 4 ✓ “Change in Slope:: -0.272” | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treat-ment: The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |

*Why E9_1 is the main estimate:* Main figure reporting the interaction effect (difference in slopes).

### E10 — In T1, Treatment versus Control on job satisfaction, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Fig. 3, panel A | standardized difference |  |  |  |  |  |  |  | 0.47 SDs | 0.47 | standardized_difference | SDs |  | [0.29, 0.65] |  | <0.001 |  |  | p. 5 ✓ “Treatment Effect:: 0.47 SDs” | p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |

*Why E10_1 is the main estimate:* Main figure for subjective outcomes.

### E11 — In T1, Treatment versus Control on self-efficacy, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Fig. 3, panel B | standardized difference |  |  |  |  |  |  |  | 0.19 SDs | 0.19 | standardized_difference | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “Treatment Effect:: 0.19 SDs” |  |

*Why E11_1 is the main estimate:* Main figure for subjective outcomes.

### E12 — In T1, Treatment versus Control on worried about replacement, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Fig. 3, panel C, row Worried About Replacement | standardized difference |  |  |  |  |  |  |  | 0.266 SDs | 0.266 | standardized_difference | SDs |  |  | 0.005 | <0.01 |  |  | p. 5 ✓ “diff:: 0.266 SDs” | p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their oc-cupations rose” |

*Why E12_1 is the main estimate:* Main figure for subjective outcomes.

### E13 — In T1, Treatment versus Control on excited about enhancement, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Fig. 3, panel C, row Excited About Enhancement | standardized difference |  |  |  |  |  |  |  | 0.379 SDs | 0.379 | standardized_difference | SDs |  |  | 0.0 |  |  |  | p. 5 ✓ “diff:: 0.379 SDs” |  |

*Why E13_1 is the main estimate:* Main figure for subjective outcomes.

### E14 — In T1, Treatment versus Control on overall optimism, at second task (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Fig. 3, panel C, row Overall Optimism | standardized difference |  |  |  |  |  |  |  | 0.206 SDs | 0.206 | standardized_difference | SDs |  |  | 0.029 | <0.05 |  |  | p. 5 ✓ “diff:: 0.206 SDs” | p. 4 ✓ “their overall optimism increased by 0.2 SDs (P < 0.05).” |

*Why E14_1 is the main estimate:* Main figure for subjective outcomes.

### E15 — In T1, Treatment versus Control on usage of ChatGPT in real job, at 2-week follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | text | raw percentages |  | 18 |  |  | 34 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 4 ✓ “In the 2-week follow-up, 34% of former treat-ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |  |

*Why E15_1 is the main estimate:* Only estimate of this estimand provided in the paper.

### E16 — In T1, Treatment versus Control on usage of ChatGPT in real job, at 2-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | text | raw percentages |  | 27 |  |  | 42 |  |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat-ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |  |

*Why E16_1 is the main estimate:* Only estimate of this estimand provided in the paper.

### E17 — In T1, Treatment versus Control on job satisfaction, at 2-week follow-up.

*No estimate mapped.*

### E18 — In T1, Treatment versus Control on self-efficacy, at 2-week follow-up.

*No estimate mapped.*

### E19 — In T1, Treatment versus Control on worried about replacement, at 2-week follow-up.

*No estimate mapped.*

### E20 — In T1, Treatment versus Control on excited about enhancement, at 2-week follow-up.

*No estimate mapped.*

### E21 — In T1, Treatment versus Control on overall optimism, at 2-week follow-up.

*No estimate mapped.*

### E22 — In T1, Treatment versus Control on job satisfaction, at 2-month follow-up.

*No estimate mapped.*

### E23 — In T1, Treatment versus Control on self-efficacy, at 2-month follow-up.

*No estimate mapped.*

### E24 — In T1, Treatment versus Control on worried about replacement, at 2-month follow-up.

*No estimate mapped.*

### E25 — In T1, Treatment versus Control on excited about enhancement, at 2-month follow-up.

*No estimate mapped.*

### E26 — In T1, Treatment versus Control on overall optimism, at 2-month follow-up.

*No estimate mapped.*

### Estimands without a number

- E5: The text states that these specific grades increased similarly but provides no explicit numbers.
- E6: The text states that these specific grades increased similarly but provides no explicit numbers.
- E7: The text states that these specific grades increased similarly but provides no explicit numbers.
- E17: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E18: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E19: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E20: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E21: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E22: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E23: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E24: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E25: The text states that these effects disappeared in the follow-ups but provides no numbers.
- E26: The text states that these effects disappeared in the follow-ups but provides no numbers.

### Effect estimates in the exhibits that belong to no estimand

- text, page 2: Average evaluator grades increase (full sample)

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
| preregistration_id | "https://www.socialscienceregistry.org/trials/10882" (p. 6 ✓) |
| also_reported_in | null |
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
| task_label | "writing_editing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 1 ✓) |
| sample_population | "college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 235 (p. 2 ✓) |
| arm_description | "Instructed to register for the LaTeX editor Overleaf." (p. 1 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 2 ✓) |
| arm_description | "Instructed to register for ChatGPT, received guidance on using it, and permitted to use it." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 28 result row(s) (13 reference-arm rows, 26 marked main). Quotes found: 88/88.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | attrition rate | full sample |  | reference | ✓ |  | 6 |  |  |  |  | text |
| T1 | T1 | C | attrition rate | full sample |  | main | ✓ |  | 11 |  |  |  |  | text |
| T1 | C |  | used ChatGPT on the tasks | full sample | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | used ChatGPT on the tasks | full sample | second task (post-treatment) | main | ✓ |  |  |  | 60-percentage point |  |  | text |
| T1 | C |  | time taken | linear and convex incentive groups | second task (post-treatment) | reference | ✓ |  | 27 |  |  |  |  | Fig. 1, panel A |
| T1 | T1 | C | time taken | linear and convex incentive groups | second task (post-treatment) | main | ✓ |  |  |  | -0.75 SDs |  |  | Fig. 1, panel A |
| T1 | T1 | C | time taken | linear and convex incentive groups | second task (post-treatment) | supporting |  |  | 17 |  | 11 min |  | <0.001 | Fig. 1, panel C |
| T1 | C |  | evaluator grades | linear and convex incentive groups | second task (post-treatment) | reference | ✓ |  | 3.802 |  |  |  |  | Fig. 1, panel B |
| T1 | T1 | C | evaluator grades | linear and convex incentive groups | second task (post-treatment) | main | ✓ |  |  |  | 0.41 SDs |  |  | Fig. 1, panel B |
| T1 | T1 | C | evaluator grades | linear and convex incentive groups | second task (post-treatment) | supporting |  |  | 4.53 |  |  |  |  | Fig. 1, panel D |
| T1 | C |  | evaluator grades | fixed 15-minute time arm | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | evaluator grades | fixed 15-minute time arm | second task (post-treatment) | main | ✓ |  |  |  | 0.33 SDs |  |  | text |
| T1 | C |  | slope of task 2 grade on task 1 grade | full sample |  | reference | ✓ |  | 0.414 |  |  |  |  | Fig. 2 |
| T1 | T1 | C | slope of task 2 grade on task 1 grade | full sample |  | main | ✓ |  |  |  | -0.272 |  | <0.001 | Fig. 2 |
| T1 | C |  | job satisfaction | full sample | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel A |
| T1 | T1 | C | job satisfaction | full sample | second task (post-treatment) | main | ✓ |  |  |  | 0.47 SDs |  | <0.001 | Fig. 3, panel A |
| T1 | C |  | self-efficacy | full sample | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel B |
| T1 | T1 | C | self-efficacy | full sample | second task (post-treatment) | main | ✓ |  |  |  | 0.19 SDs |  |  | Fig. 3, panel B |
| T1 | C |  | worried about replacement | full sample | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Worried About Replacement |
| T1 | T1 | C | worried about replacement | full sample | second task (post-treatment) | main | ✓ |  |  |  | 0.266 SDs |  | <0.01 | Fig. 3, panel C, row Worried About Replacement |
| T1 | C |  | excited about enhancement | full sample | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Excited About Enhancement |
| T1 | T1 | C | excited about enhancement | full sample | second task (post-treatment) | main | ✓ |  |  |  | 0.379 SDs |  | 0.0 | Fig. 3, panel C, row Excited About Enhancement |
| T1 | C |  | overall optimism | full sample | second task (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Overall Optimism |
| T1 | T1 | C | overall optimism | full sample | second task (post-treatment) | main | ✓ |  |  |  | 0.206 SDs |  | <0.05 | Fig. 3, panel C, row Overall Optimism |
| T1 | C |  | usage of ChatGPT in real job | full sample | 2-week follow-up | reference | ✓ |  | 18 |  |  |  |  | text |
| T1 | T1 | C | usage of ChatGPT in real job | full sample | 2-week follow-up | main | ✓ |  | 34 |  |  |  | <0.001 | text |
| T1 | C |  | usage of ChatGPT in real job | full sample | 2-month follow-up | reference | ✓ |  | 27 |  |  |  |  | text |
| T1 | T1 | C | usage of ChatGPT in real job | full sample | 2-month follow-up | main | ✓ |  | 42 |  |  |  | <0.01 | text |

### Checks: 2 failing, 9 warnings

- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 17 does not appear in its quote
- **fail** `tasks[0].results[6].effect:effect_value` number_not_in_quote: effect_value = -11 does not appear in its quote
- **info** `estimates[E2_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E2_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E10_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E11_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E12_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E13_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E14_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E15_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E16_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 14 of 14
- estimands: 26 in both runs, 0 only here, 0 only in r2
- estimates: 15 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also crowdworkers_online_panel (1)
