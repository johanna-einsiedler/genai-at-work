# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 73,880 input and 86,901 output tokens, about $1.19. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Occupation-specific writing tasks and follow-ups | Participants completed two occupation-specific, incentivized 20- to 30-min writing tasks. Task 1 was pre-treatment and task 2 post-treatment. Follow-up surveys were conducted 2 weeks and 2 months later. | 453 experienced, college-educated professionals on Prolific | p. 1 ✓ “we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Control (Overleaf) | instructed to register for the LaTeX editor Overleaf | experienced, college-educated professionals | 235 | p. 2 ✗ “235” | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant” |
| T1 | T1 |  |  | Treatment (ChatGPT) | instructed to register for ChatGPT and permitted to use it on the second task | experienced, college-educated professionals | 218 | p. 2 ✗ “218” | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it” |
| C2 | T1 | yes | ai_alone | Raw ChatGPT output | raw ChatGPT output graded by evaluators | none |  |  | p. 3 ✓ “treated respondents who used ChatGPT did not receive higher average grades than the raw ChatGPT output that we gave to evaluators to grade” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Time spent | minutes | down | performance | duration | productivity_time | worker | self-reported and objective measures of participants' time spent | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min” |
| O2 | Average grades | scale of 1 to 7 | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals working in the same occupations | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O3 | Grades for writing quality | scale of 1 to 7 | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O4 | Grades for content quality | scale of 1 to 7 | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O5 | Grades for originality | scale of 1 to 7 | up | performance | rating | productivity_quality | output | assessed by blinded experienced professionals | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| O6 | Correlation between first-task and second-task grades | correlation coefficient | neutral | performance | dispersion | performance_dispersion | worker | calculated correlation of grades across tasks | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| O7 | Job satisfaction | scale of 1 to 10 | up | subjective |  | secondary_outcome | worker | self-reported survey | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| O8 | Self-efficacy | scale of 1 to 10 | up | subjective |  | secondary_outcome | worker | self-reported survey | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment” |
| O9 | Worried about replacement | scale of 1 to 10 | neutral | subjective |  | secondary_outcome | worker | self-reported survey | p. 4 ✓ “Treated participants' concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| O10 | Excited about enhancement | scale of 1 to 10 | neutral | subjective |  | secondary_outcome | worker | self-reported survey | p. 4 ✓ “Treated participants' concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| O11 | Overall optimism | scale of 1 to 10 | up | subjective |  | secondary_outcome | worker | self-reported survey | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| O12 | Usage of ChatGPT on tasks | percentage | neutral | behaviour |  | adoption_usage | worker | self-reported and objective measures | p. 2 ✓ “at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |
| O13 | Usage of ChatGPT in job | percentage | neutral | behaviour |  | adoption_usage | worker | follow-up surveys | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week” |
| O14 | Attrition rate | percentage | neutral | behaviour |  | other | worker | calculated from sample participation | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | T1 | T1 vs C | O1 | full sample | task 1 (pre-treatment) | ai_vs_no_ai |  | Table 1 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for full sample, at task 1 (pre-treatment) | p. 1 ✓ “Descriptive statistics about the sample, as well as balance and selective attrition tests, are RESEARCH Noy et al ., Science” |
| E1_2 | T1 | T1 vs C | O1 | linear and convex incentive groups | task 1 (pre-treatment) | ai_vs_no_ai |  | Fig. 1 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 1 (pre-treatment) | p. 3 ✓ “Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups.” |
| E1_3 | T1 | T1 vs C | O1 | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 1 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 2 (post-treatment) | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group” |
| E1_4 | T1 | T1 vs C | O1 | initial grade distribution | task 2 (post-treatment) | interaction |  | Fig. 2 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for initial grade distribution, at task 2 (post-treatment) | p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experienced ... 10-min decreases in time spent” |
| E2_1 | T1 | T1 vs C | O2 | full sample | task 1 (pre-treatment) | ai_vs_no_ai |  | Table 1 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for full sample, at task 1 (pre-treatment) | p. 1 ✓ “Descriptive statistics about the sample, as well as balance and selective attrition tests, are RESEARCH Noy et al ., Science” |
| E2_2 | T1 | T1 vs C | O2 | linear and convex incentive groups | task 1 (pre-treatment) | ai_vs_no_ai |  | Fig. 1 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for linear and convex incentive groups, at task 1 (pre-treatment) | p. 3 ✓ “Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups.” |
| E2_3 | T1 | T1 vs C | O2 | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 1 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for linear and convex incentive groups, at task 2 (post-treatment) | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001)” |
| E2_4 | T1 | T1 vs C | O2 | fixed-time incentive group | task 2 (post-treatment) | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for fixed-time incentive group, at task 2 (post-treatment) | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs” |
| E2_5 | T1 | T1 vs C | O2 | initial grade distribution | task 2 (post-treatment) | interaction |  | Fig. 2 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for initial grade distribution, at task 2 (post-treatment) | p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades” |
| E2_6 | T1 | T1 vs C2 | O2 | treated respondents who used ChatGPT | task 2 (post-treatment) | human_ai_vs_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Raw ChatGPT output on Average grades, for treated respondents who used ChatGPT, at task 2 (post-treatment) | p. 3 ✓ “treated respondents who used ChatGPT did not receive higher average grades than the raw ChatGPT output that we gave to evaluators to grade” |
| E3_1 | T1 | T1 vs C | O3 | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Grades for writing quality, for linear and convex incentive groups, at task 2 (post-treatment) | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E4_1 | T1 | T1 vs C | O4 | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Grades for content quality, for linear and convex incentive groups, at task 2 (post-treatment) | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E5_1 | T1 | T1 vs C | O5 | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Grades for originality, for linear and convex incentive groups, at task 2 (post-treatment) | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E6_1 | T1 | T1 vs C | O6 | full sample | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 2 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Correlation between first-task and second-task grades, for full sample, at task 2 (post-treatment) | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| E7_1 | T1 | T1 vs C | O7 | full sample | task 1 (pre-treatment) | ai_vs_no_ai |  | Table 1, Fig. 3 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at task 1 (pre-treatment) | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment” |
| E7_2 | T1 | T1 vs C | O7 | full sample | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at task 2 (post-treatment) | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| E7_3 | T1 | T1 vs C | O7 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at 2-week follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E7_4 | T1 | T1 vs C | O7 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E8_1 | T1 | T1 vs C | O8 | full sample | task 1 (pre-treatment) | ai_vs_no_ai |  | Table 1, Fig. 3 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at task 1 (pre-treatment) | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment” |
| E8_2 | T1 | T1 vs C | O8 | full sample | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at task 2 (post-treatment) | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment” |
| E8_3 | T1 | T1 vs C | O8 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at 2-week follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E8_4 | T1 | T1 vs C | O8 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E9_1 | T1 | T1 vs C | O9 | full sample | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Worried about replacement, for full sample, at task 2 (post-treatment) | p. 4 ✓ “Treated participants' concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E9_2 | T1 | T1 vs C | O9 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Worried about replacement, for full sample, at 2-week follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E9_3 | T1 | T1 vs C | O9 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Worried about replacement, for full sample, at 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E10_1 | T1 | T1 vs C | O10 | full sample | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Excited about enhancement, for full sample, at task 2 (post-treatment) | p. 4 ✓ “Treated participants' concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E10_2 | T1 | T1 vs C | O10 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Excited about enhancement, for full sample, at 2-week follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E10_3 | T1 | T1 vs C | O10 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Excited about enhancement, for full sample, at 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E11_1 | T1 | T1 vs C | O11 | full sample | task 2 (post-treatment) | ai_vs_no_ai |  | Fig. 3 | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Overall optimism, for full sample, at task 2 (post-treatment) | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| E11_2 | T1 | T1 vs C | O11 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Overall optimism, for full sample, at 2-week follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E11_3 | T1 | T1 vs C | O11 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Overall optimism, for full sample, at 2-month follow-up | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena” |
| E12_1 | T1 | T1 vs C | O12 | full sample | task 2 (post-treatment) | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Usage of ChatGPT on tasks, for full sample, at task 2 (post-treatment) | p. 2 ✓ “at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |
| E13_1 | T1 | T1 vs C | O13 | full sample | 2-week follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Usage of ChatGPT in job, for full sample, at 2-week follow-up | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week” |
| E13_2 | T1 | T1 vs C | O13 | full sample | 2-month follow-up | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Usage of ChatGPT in job, for full sample, at 2-month follow-up | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT” |
| E14_1 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Attrition rate, for full sample | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treatment group.” |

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

### E1_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for full sample, at task 1 (pre-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 1, col Difference, row Time spent (task 1, min) | Difference in means | 227 | 26.1 |  | 212 | 26.58 |  |  | 0.47 | 0.47 | mean_difference | minutes |  |  |  |  |  |  | p. 2 ✓ “Time spent (task 1, min) \| 227 \| 26.10 \| 212 \| 26.58 \| 0.47” |  |

*Why est_1 is the main estimate:* Primary table showing pre-treatment balance on outcomes.

### E1_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 1 (pre-treatment)

*No estimate mapped.*

### E1_3 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Fig. 1, panel A Time Taken Decreases | Regression with controls (fixed effects) |  |  |  |  |  |  |  | -0.75 SDs | -0.75 | standardized_difference | SDs |  | [-0.95, -0.55] |  |  |  |  | p. 3 ✓ “Treatment Effect:: -0.75 SDs 95% CI:: [-0.55, -0.95]” | p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” |
| est_6 | supporting | text | Raw difference |  | 27 |  |  |  |  |  | -11 | -11 | mean_difference | minutes |  |  |  | < 0.001 |  |  | p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e d b y 1 1 m i n ( 0 . 7 5 S D s ) r e l a t i v e t o t h e control group, who took an average of 27 min (P < 0.001).” |  |

*Why est_5 is the main estimate:* Main productivity results figure.

### E1_4 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Time spent, for initial grade distribution, at task 2 (post-treatment)

*No estimate mapped.*

### E2_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for full sample, at task 1 (pre-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 1, col Difference, row Average grade (task 1) | Difference in means | 233 | 3.63 |  | 211 | 3.77 |  |  | 0.15 | 0.15 | mean_difference |  |  |  |  |  |  |  | p. 2 ✓ “Average grade (task 1) \| 233 \| 3.63 \| 211 \| 3.77 \| 0.15” |  |

*Why est_2 is the main estimate:* Primary table showing pre-treatment balance on outcomes.

### E2_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for linear and convex incentive groups, at task 1 (pre-treatment)

*No estimate mapped.*

### E2_3 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for linear and convex incentive groups, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Fig. 1, panel B Average Grades Increase | Regression with controls (fixed effects) |  |  |  |  |  |  |  | 0.41 SDs | 0.41 | standardized_difference | SDs |  | [0.23, 0.59] |  |  |  | participant | p. 3 ✓ “Treatment Effect:: 0.41 SDs 95% CI:: [0.23, 0.59]” |  |
| est_8 | supporting | Fig. 1, panel D Grade Distribution (Second Task) | Raw difference |  | 3.802 |  |  | 4.53 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Control: Mean 3.802 Treatment: Mean 4.53” |  |
| est_9 | supporting | text | Regression with controls (fixed effects) for full sample |  |  |  |  |  |  |  | 0.45 | 0.45 | standardized_difference | SDs |  |  |  | < 0.001 |  |  | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001)” |  |

*Why est_7 is the main estimate:* Main productivity results figure.

### E2_4 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for fixed-time incentive group, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | text | Fixed-time incentive arm |  |  |  |  |  |  |  | 0.33 | 0.33 | standardized_difference | SDs |  |  |  |  |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |  |

*Why est_10 is the main estimate:* Robustness check with effort held fixed.

### E2_5 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Average grades, for initial grade distribution, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Fig. 2, panel A Grade Inequality Decreases | Interaction regression with fixed effects |  |  |  |  |  |  |  | -0.272 | -0.272 | interaction |  |  | [-0.405, -0.14] |  |  |  | participant | p. 4 ✓ “Change in Slope:: -0.272 95% CI on Change:: [-0.14, -0.405]” | p. 2 ✓ “P < 0.001 for the difference in slopes” |

*Why est_12 is the main estimate:* Main result on productivity inequality by initial grade.

### E2_6 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Raw ChatGPT output on Average grades, for treated respondents who used ChatGPT, at task 2 (post-treatment)

*No estimate mapped.*

### E3_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Grades for writing quality, for linear and convex incentive groups, at task 2 (post-treatment)

*No estimate mapped.*

### E4_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Grades for content quality, for linear and convex incentive groups, at task 2 (post-treatment)

*No estimate mapped.*

### E5_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Grades for originality, for linear and convex incentive groups, at task 2 (post-treatment)

*No estimate mapped.*

### E6_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Correlation between first-task and second-task grades, for full sample, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | text | Correlation between tasks |  | 0.41 |  |  | 0.14 |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task ... The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |  |

*Why est_11 is the main estimate:* Main result on productivity inequality.

### E7_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at task 1 (pre-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) | Difference in means | 234 | 6.3 |  | 215 | 6.34 |  |  | 0.04 | 0.04 | mean_difference |  |  |  |  |  |  |  | p. 2 ✓ “Job satisfaction (task 1, scale of 1 to 10) \| 234 \| 6.30 \| 215 \| 6.34 \| 0.04” |  |

*Why est_3 is the main estimate:* Primary table showing pre-treatment balance on outcomes.

### E7_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Fig. 3, panel A Job Satisfaction Increases | Regression with controls |  |  |  |  |  |  |  | 0.47 SDs | 0.47 | standardized_difference | SDs |  | [0.29, 0.65] |  |  |  |  | p. 5 ✓ “Treatment Effect:: 0.47 SDs 95% CI:: [0.29, 0.65]” | p. 4 ✓ “participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |

*Why est_13 is the main estimate:* Main figure for subjective outcomes.

### E7_3 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at 2-week follow-up

*No estimate mapped.*

### E7_4 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Job satisfaction, for full sample, at 2-month follow-up

*No estimate mapped.*

### E8_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at task 1 (pre-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) | Difference in means | 234 | 6.89 |  | 215 | 6.9 |  |  | 0.01 | 0.01 | mean_difference |  |  |  |  |  |  |  | p. 2 ✓ “Self-efficacy (task 1, scale of 1 to 10) \| 234 \| 6.89 \| 215 \| 6.90 \| 0.01” |  |

*Why est_4 is the main estimate:* Primary table showing pre-treatment balance on outcomes.

### E8_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Fig. 3, panel B Self-Efficacy Marginally Increases | Regression with controls |  |  |  |  |  |  |  | 0.19 SDs | 0.19 | standardized_difference | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “Treatment Effect:: 0.19 SDs 95% CI:: [-0.01, 0.39]” |  |

*Why est_14 is the main estimate:* Main figure for subjective outcomes.

### E8_3 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at 2-week follow-up

*No estimate mapped.*

### E8_4 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Self-efficacy, for full sample, at 2-month follow-up

*No estimate mapped.*

### E9_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Worried about replacement, for full sample, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Fig. 3, panel C Effects on Three Beliefs About Automation | Cross-sectional comparison |  |  |  |  |  |  |  | 0.266 SDs | 0.266 | standardized_difference | SDs |  |  | 0.005 |  |  |  | p. 5 ✓ “diff:: 0.266 SDs p-value:: 0.005” | p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement” |

*Why est_15 is the main estimate:* Main figure for beliefs about automation.

### E9_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Worried about replacement, for full sample, at 2-week follow-up

*No estimate mapped.*

### E9_3 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Worried about replacement, for full sample, at 2-month follow-up

*No estimate mapped.*

### E10_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Excited about enhancement, for full sample, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Fig. 3, panel C Effects on Three Beliefs About Automation | Cross-sectional comparison |  |  |  |  |  |  |  | 0.379 SDs | 0.379 | standardized_difference | SDs |  |  | 0 |  |  |  | p. 5 ✓ “diff:: 0.379 SDs p-value:: 0.000” | p. 4 ✓ “excitement about (P < 0.001) future effects of AI on their oc-cupations rose” |

*Why est_16 is the main estimate:* Main figure for beliefs about automation.

### E10_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Excited about enhancement, for full sample, at 2-week follow-up

*No estimate mapped.*

### E10_3 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Excited about enhancement, for full sample, at 2-month follow-up

*No estimate mapped.*

### E11_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Overall optimism, for full sample, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Fig. 3, panel C Effects on Three Beliefs About Automation | Cross-sectional comparison |  |  |  |  |  |  |  | 0.206 SDs | 0.206 | standardized_difference | SDs |  |  | 0.029 |  |  |  | p. 5 ✓ “diff:: 0.206 SDs p-value:: 0.029” | p. 4 ✓ “overall optimism increased by 0.2 SDs (P < 0.05).” |

*Why est_17 is the main estimate:* Main figure for beliefs about automation.

### E11_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Overall optimism, for full sample, at 2-week follow-up

*No estimate mapped.*

### E11_3 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Overall optimism, for full sample, at 2-month follow-up

*No estimate mapped.*

### E12_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Usage of ChatGPT on tasks, for full sample, at task 2 (post-treatment)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | text | Simple difference |  |  |  |  |  |  |  | 60 | 60 | mean_difference | percentage points |  |  |  |  |  |  | p. 2 ✓ “there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |  |

*Why est_18 is the main estimate:* Main result for treatment compliance.

### E13_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Usage of ChatGPT in job, for full sample, at 2-week follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | text | Simple difference |  | 18 |  |  | 34 |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 4 ✓ “In the 2-week follow-up, 34% of former treat-ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |  |

*Why est_19 is the main estimate:* Main result for long-run technology adoption.

### E13_2 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Usage of ChatGPT in job, for full sample, at 2-month follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | text | Simple difference |  | 27 |  |  | 42 |  |  |  |  |  |  |  |  |  | < 0.01 |  |  | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat-ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |  |

*Why est_20 is the main estimate:* Main result for long-run technology adoption.

### E14_1 — In Occupation-specific writing tasks and follow-ups, Treatment (ChatGPT) versus Control (Overleaf) on Attrition rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Raw descriptives |  | 6 |  |  | 11 |  |  |  |  |  |  |  |  |  |  |  |  | p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treat-ment group.” |  |

*Why est_21 is the main estimate:* Reported as part of data quality checks.

### Estimands without a number

- E1_2: Fig 1 A displays the distributions for pre-treatment time spent but does not print the difference or exact values.
- E2_2: Fig 1 B displays the distributions for pre-treatment grades but does not print the difference or exact values.
- E2_6: The text states that users 'did not receive higher average grades than the raw ChatGPT output' but provides no numerical estimate.
- E3_1: The text notes 'similar increases for... grades for writing quality' without providing the numbers.
- E4_1: The text notes 'similar increases for... content quality' without providing the numbers.
- E5_1: The text notes 'similar increases for... originality' without providing the numbers.
- E7_3: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E7_4: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E8_3: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E8_4: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E9_2: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E9_3: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E10_2: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E10_3: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E11_2: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E11_3: The text states 'These effects disappeared in the 2-week and 2-month follow-up' but provides no numbers.
- E1_4: The text describes an approximate 10-minute decrease in time spent across the initial grade distribution, but the interaction coefficient is not estimated.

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
| task_name | "Occupation-specific writing tasks and follow-ups" |
| task_label | "writing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Overleaf)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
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

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (ChatGPT)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 2 ✓) |
| arm_description | "instructed to register for ChatGPT and permitted to use it on the second task" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Raw ChatGPT output" |
| is_baseline | true |
| control_type | "ai_alone" (p. 3 ✓) |
| sample_population | "none" (p. 3 ✓) |
| sample_population_type | null |
| sample_expertise | null |
| sample_representativeness | null |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "raw ChatGPT output graded by evaluators" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 39 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 112/112.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent | full sample | task 1 (pre-treatment) | reference | ✓ | 227 | 26.1 |  |  |  |  | Table 1, col Difference, row Time spent (task 1, min) |
| T1 | T1 | C | Time spent | full sample | task 1 (pre-treatment) | main | ✓ | 212 | 26.58 |  | 0.47 |  |  | Table 1, col Difference, row Time spent (task 1, min) |
| T1 | C |  | Average grades | full sample | task 1 (pre-treatment) | reference | ✓ | 233 | 3.63 |  |  |  |  | Table 1, col Difference, row Average grade (task 1) |
| T1 | T1 | C | Average grades | full sample | task 1 (pre-treatment) | main | ✓ | 211 | 3.77 |  | 0.15 |  |  | Table 1, col Difference, row Average grade (task 1) |
| T1 | C |  | Job satisfaction | full sample | task 1 (pre-treatment) | reference | ✓ | 234 | 6.3 |  |  |  |  | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) |
| T1 | T1 | C | Job satisfaction | full sample | task 1 (pre-treatment) | main | ✓ | 215 | 6.34 |  | 0.04 |  |  | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) |
| T1 | C |  | Self-efficacy | full sample | task 1 (pre-treatment) | reference | ✓ | 234 | 6.89 |  |  |  |  | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) |
| T1 | T1 | C | Self-efficacy | full sample | task 1 (pre-treatment) | main | ✓ | 215 | 6.9 |  | 0.01 |  |  | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) |
| T1 | C |  | Time spent | linear and convex incentive groups | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 1, panel A Time Taken Decreases |
| T1 | T1 | C | Time spent | linear and convex incentive groups | task 2 (post-treatment) | main | ✓ |  |  |  | -0.75 SDs |  |  | Fig. 1, panel A Time Taken Decreases |
| T1 | T1 | C | Time spent | linear and convex incentive groups | task 2 (post-treatment) | supporting |  |  |  |  | -11 |  | < 0.001 | text |
| T1 | C |  | Average grades | linear and convex incentive groups | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 1, panel B Average Grades Increase |
| T1 | T1 | C | Average grades | linear and convex incentive groups | task 2 (post-treatment) | main | ✓ |  |  |  | 0.41 SDs |  |  | Fig. 1, panel B Average Grades Increase |
| T1 | T1 | C | Average grades | linear and convex incentive groups | task 2 (post-treatment) | supporting |  |  | 4.53 |  |  |  |  | Fig. 1, panel D Grade Distribution (Second Task) |
| T1 | T1 | C | Average grades | linear and convex incentive groups | task 2 (post-treatment) | supporting |  |  |  |  | 0.45 |  | < 0.001 | text |
| T1 | C |  | Average grades | fixed-time incentive group | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average grades | fixed-time incentive group | task 2 (post-treatment) | main | ✓ |  |  |  | 0.33 |  |  | text |
| T1 | C |  | Correlation between first-task and second-task grades | full sample | task 2 (post-treatment) | reference | ✓ |  | 0.41 |  |  |  |  | text |
| T1 | T1 | C | Correlation between first-task and second-task grades | full sample | task 2 (post-treatment) | main | ✓ |  | 0.14 |  |  |  | < 0.001 | text |
| T1 | C |  | Average grades | initial grade distribution | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 2, panel A Grade Inequality Decreases |
| T1 | T1 | C | Average grades | initial grade distribution | task 2 (post-treatment) | main | ✓ |  |  |  | -0.272 |  |  | Fig. 2, panel A Grade Inequality Decreases |
| T1 | C |  | Job satisfaction | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel A Job Satisfaction Increases |
| T1 | T1 | C | Job satisfaction | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.47 SDs |  |  | Fig. 3, panel A Job Satisfaction Increases |
| T1 | C |  | Self-efficacy | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel B Self-Efficacy Marginally Increases |
| T1 | T1 | C | Self-efficacy | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.19 SDs |  |  | Fig. 3, panel B Self-Efficacy Marginally Increases |
| T1 | C |  | Worried about replacement | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C Effects on Three Beliefs About Automation |
| T1 | T1 | C | Worried about replacement | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.266 SDs |  | 0.005 | Fig. 3, panel C Effects on Three Beliefs About Automation |
| T1 | C |  | Excited about enhancement | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C Effects on Three Beliefs About Automation |
| T1 | T1 | C | Excited about enhancement | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.379 SDs |  | 0 | Fig. 3, panel C Effects on Three Beliefs About Automation |
| T1 | C |  | Overall optimism | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C Effects on Three Beliefs About Automation |
| T1 | T1 | C | Overall optimism | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.206 SDs |  | 0.029 | Fig. 3, panel C Effects on Three Beliefs About Automation |
| T1 | C |  | Usage of ChatGPT on tasks | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT on tasks | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 60 |  |  | text |
| T1 | C |  | Usage of ChatGPT in job | full sample | 2-week follow-up | reference | ✓ |  | 18 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in job | full sample | 2-week follow-up | main | ✓ |  | 34 |  |  |  | < 0.001 | text |
| T1 | C |  | Usage of ChatGPT in job | full sample | 2-month follow-up | reference | ✓ |  | 27 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in job | full sample | 2-month follow-up | main | ✓ |  | 42 |  |  |  | < 0.01 | text |
| T1 | C |  | Attrition rate | full sample |  | reference | ✓ |  | 6 |  |  |  |  | text |
| T1 | T1 | C | Attrition rate | full sample |  | main | ✓ |  | 11 |  |  |  |  | text |

### Checks: 1 failing, 28 warnings

- **fail** `tasks[0].results[10].effect:effect_value` number_not_in_quote: effect_value = -11 does not appear in its quote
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
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **warn** `estimates[0]` cell_text_mismatch: cell_as_printed '0.47' differs from the transcribed cell '0.47..........................'
- **warn** `estimates[1]` cell_text_mismatch: cell_as_printed '0.15' differs from the transcribed cell '0.15..........................'
- **warn** `estimates[2]` cell_text_mismatch: cell_as_printed '0.04' differs from the transcribed cell '0.04..........................'
- **warn** `estimates[3]` cell_text_mismatch: cell_as_printed '0.01' differs from the transcribed cell '0.01 .........................'

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 13 of 14
- estimands: 25 in both runs, 10 only here, 2 only in r2
- estimates: 9 stable, 8 with a differing field, 4 without a counterpart in r2, 2 extra in r2 (6 matched by their cell under another estimand)
- design cells equal: study 14/14, tasks 4/4, arms 19/24
- design cells over 0 runs and the primary: 36 agree, 5 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_1: run r2 gives n_obs=439
- `tasks[0].results[3]`: estimate est_2: run r2 gives n_obs=444
- `tasks[0].results[5]`: estimate est_3: run r2 gives n_obs=449
- `tasks[0].results[7]`: estimate est_4: run r2 gives n_obs=449
- `tasks[0].results[10]`: estimate est_6: run r2 gives mean_ref=None
- `tasks[0].results[20]`: estimate est_12: run r2 gives mean_ref=0.414
- `tasks[0].results[28]`: estimate est_16: run r2 gives p_value=0.0
- `tasks[0].results[32]`: estimate est_18: run r2 gives mean_treat=80
- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `tasks[0].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[2].sample_population_type`: 'other' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].sample_expertise`: 3 readings, no majority: None (1), not_applicable (1), not_stated (1)
- `tasks[0].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also None (1)
