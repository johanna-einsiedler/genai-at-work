# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-11-17 02:04 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 77,812 input and 67,133 output tokens, about $0.96. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Occupation-specific writing tasks | Participants completed 20- to 30-min writing tasks (e.g., press releases, short reports, analysis plans, delicate emails) designed to resemble real tasks in their occupations. | 453 experienced, college-educated professionals on the survey platform Prolific | p. 1 ✓ “In a preregistered online experiment, we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | placebo_tool | Control (Overleaf) | Instructed to register for the LaTeX editor Overleaf. | Experienced professionals randomly assigned to the control group | 235 | p. 2 ✓ “Table 1 ... N (control) ... 235” | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant between the two groups.” |
| T1 | T1 |  |  | ChatGPT | Instructed to register for ChatGPT, received guidance on using it, and permitted to use it on the second task. | Experienced professionals randomly assigned to the treatment group | 218 | p. 2 ✓ “Table 1 ... N (treatment) ... 218” | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task if they found it useful.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_time | Time spent | minutes | down | performance | duration | productivity_time | worker | Self-reported and objective tracking | p. 1 ✓ “In addition to output quality evaluations, we collected self-reported and objective measures of participants’ time spent on the tasks” |
| o_grade_avg | Average evaluator grade | 1 to 7 scale | up | performance | rating | productivity_quality | output | Graded by blinded experienced professionals | p. 1 ✓ “Output quality was assessed by blinded experienced professionals working in the same occupations. Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7” |
| o_grade_writing | Grade for writing quality | 1 to 7 scale | up | performance | rating | productivity_quality | output | Graded by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| o_grade_content | Grade for content quality | 1 to 7 scale | up | performance | rating | productivity_quality | output | Graded by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| o_grade_originality | Grade for originality | 1 to 7 scale | up | performance | rating | productivity_quality | output | Graded by blinded experienced professionals | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| o_grade_correlation | Correlation between first-task and second-task grades | correlation coefficient | neutral | performance | dispersion | performance_dispersion | worker | Calculated from evaluator grades | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| o_job_sat | Job satisfaction | SDs (originally 1 to 10 scale) | up | subjective |  | secondary_outcome | worker | Self-reported on a survey | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| o_self_efficacy | Self-efficacy | SDs (originally 1 to 10 scale) | up | subjective |  | secondary_outcome | worker | Self-reported on a survey | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| o_worry | Concern for future effects of AI (worried about replacement) | 1 to 10 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported on a survey | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| o_excitement | Excitement about future effects of AI on their occupations | 1 to 10 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported on a survey | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| o_optimism | Overall optimism about impacts of AI | 1 to 10 scale | neutral | subjective |  | secondary_outcome | worker | Self-reported on a survey | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| o_usage_task | Usage of ChatGPT on the tasks | share of workers | up | behaviour |  | adoption_usage | worker | Self-reported and objective tracking | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks” |
| o_usage_job | Usage of ChatGPT in real job | share of workers | up | behaviour |  | adoption_usage | worker | Self-reported in follow-up surveys | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_time_task2_linear_convex | T1 | T1 vs C | o_time | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 2 (post-treatment). | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group” |
| e_grade_task2_linear_convex | T1 | T1 vs C | o_grade_avg | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for linear and convex incentive groups, at task 2 (post-treatment). | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001)” |
| e_grade_task2_fixed | T1 | T1 vs C | o_grade_avg | fixed-time incentive group | task 2 (post-treatment) | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for fixed-time incentive group, at task 2 (post-treatment). | p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task... In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs” |
| e_time_task1_linear_convex | T1 | T1 vs C | o_time | linear and convex incentive groups | task 1 (pre-treatment) | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 1 (pre-treatment). | p. 3 ✓ “Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups.” |
| e_grade_task1_linear_convex | T1 | T1 vs C | o_grade_avg | linear and convex incentive groups | task 1 (pre-treatment) | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for linear and convex incentive groups, at task 1 (pre-treatment). | p. 3 ✓ “Means (and 95% confidence intervals for those means) of self-reported time taken and average grades in the first and second task separately in the treatment and control groups.” |
| e_time_task1_full | T1 | T1 vs C | o_time | full sample | task 1 (pre-treatment) | ai_vs_no_ai | itt | Table 1 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for full sample, at task 1 (pre-treatment). | p. 1 ✓ “Descriptive statistics about the sample, as well as balance and selective attrition tests, are RESEARCH Noy et al ., Science” |
| e_grade_task1_full | T1 | T1 vs C | o_grade_avg | full sample | task 1 (pre-treatment) | ai_vs_no_ai | itt | Table 1 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for full sample, at task 1 (pre-treatment). | p. 1 ✓ “Descriptive statistics about the sample, as well as balance and selective attrition tests, are RESEARCH Noy et al ., Science” |
| e_grade_writing | T1 | T1 vs C | o_grade_writing | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Grade for writing quality, for linear and convex incentive groups, at task 2 (post-treatment). | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| e_grade_content | T1 | T1 vs C | o_grade_content | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Grade for content quality, for linear and convex incentive groups, at task 2 (post-treatment). | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| e_grade_originality | T1 | T1 vs C | o_grade_originality | linear and convex incentive groups | task 2 (post-treatment) | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Grade for originality, for linear and convex incentive groups, at task 2 (post-treatment). | p. 2 ✓ “with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| e_time_low_grade | T1 | T1 vs C | o_time | low grade on the first task | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 2 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for low grade on the first task, at task 2 (post-treatment). | p. 2 ✓ “treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades and 10-min decreases in time spent” |
| e_grade_low_grade | T1 | T1 vs C | o_grade_avg | low grade on the first task | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 2 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for low grade on the first task, at task 2 (post-treatment). | p. 2 ✓ “treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades and 10-min decreases in time spent” |
| e_time_high_grade | T1 | T1 vs C | o_time | high grade on the first task | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 2 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for high grade on the first task, at task 2 (post-treatment). | p. 2 ✓ “whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” |
| e_grade_high_grade | T1 | T1 vs C | o_grade_avg | high grade on the first task | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 2 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for high grade on the first task, at task 2 (post-treatment). | p. 2 ✓ “whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” |
| e_correlation_task2 | T1 | T1 vs C | o_grade_correlation | full sample | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 2 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Correlation between first-task and second-task grades, for full sample, at task 2 (post-treatment). | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| e_jobsat_task1 | T1 | T1 vs C | o_job_sat | full sample | task 1 (pre-treatment) | ai_vs_no_ai | itt | Table 1, Fig. 3 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at task 1 (pre-treatment). | p. 1 ✓ “Descriptive statistics about the sample, as well as balance and selective attrition tests, are RESEARCH Noy et al ., Science” |
| e_jobsat_task2 | T1 | T1 vs C | o_job_sat | full sample | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at task 2 (post-treatment). | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| e_selfefficacy_task1 | T1 | T1 vs C | o_self_efficacy | full sample | task 1 (pre-treatment) | ai_vs_no_ai | itt | Table 1, Fig. 3 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at task 1 (pre-treatment). | p. 1 ✓ “Descriptive statistics about the sample, as well as balance and selective attrition tests, are RESEARCH Noy et al ., Science” |
| e_selfefficacy_task2 | T1 | T1 vs C | o_self_efficacy | full sample | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at task 2 (post-treatment). | p. 5 ✓ “Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| e_worry_task2 | T1 | T1 vs C | o_worry | full sample | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Concern for future effects of AI (worried about replacement), for full sample, at task 2 (post-treatment). | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| e_excitement_task2 | T1 | T1 vs C | o_excitement | full sample | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Excitement about future effects of AI on their occupations, for full sample, at task 2 (post-treatment). | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| e_optimism_task2 | T1 | T1 vs C | o_optimism | full sample | task 2 (post-treatment) | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Overall optimism about impacts of AI, for full sample, at task 2 (post-treatment). | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| e_jobsat_2week | T1 | T1 vs C | o_job_sat | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_selfefficacy_2week | T1 | T1 vs C | o_self_efficacy | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_worry_2week | T1 | T1 vs C | o_worry | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Concern for future effects of AI (worried about replacement), for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_excitement_2week | T1 | T1 vs C | o_excitement | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Excitement about future effects of AI on their occupations, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_optimism_2week | T1 | T1 vs C | o_optimism | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Overall optimism about impacts of AI, for full sample, at 2-week follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_jobsat_2month | T1 | T1 vs C | o_job_sat | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_selfefficacy_2month | T1 | T1 vs C | o_self_efficacy | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_worry_2month | T1 | T1 vs C | o_worry | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Concern for future effects of AI (worried about replacement), for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_excitement_2month | T1 | T1 vs C | o_excitement | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Excitement about future effects of AI on their occupations, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_optimism_2month | T1 | T1 vs C | o_optimism | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Overall optimism about impacts of AI, for full sample, at 2-month follow-up. | p. 4 ✓ “These effects disappeared in the 2-week and 2-month follow-up surveys, indicating that they are best interpreted as short-run phenomena reflecting respondents’ first experiences with the technology” |
| e_usage_task2 | T1 | T1 vs C | o_usage_task | full sample | task 2 (post-treatment) | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT on the tasks, for full sample, at task 2 (post-treatment). | p. 2 ✓ “meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |
| e_usage_2week | T1 | T1 vs C | o_usage_job | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT in real job, for full sample, at 2-week follow-up. | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants” |
| e_usage_2month | T1 | T1 vs C | o_usage_job | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT in real job, for full sample, at 2-month follow-up. | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week” |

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

Graphs detailing effects on time taken and average grades in the second task.

| label | value |
|---|---|
| Treatment Effect (Time Taken Decreases) | -0.75 SDs |
| 95% CI (Time Taken Decreases) | [-0.55, -0.95] |
| Treatment Effect (Average Grades Increase) | 0.41 SDs |
| 95% CI (Average Grades Increase) | [0.23, 0.59] |
| Control, Mean (Time Distribution Second Task) | 27 |
| Treatment, Mean (Time Distribution Second Task) | 17 |
| Control: Mean (Grade Distribution Second Task) | 3.802 |
| Treatment: Mean (Grade Distribution Second Task) | 4.53 |

Numbers found on the page: 8/8.

### Fig. 2 (p. 4) — Effects on grades and time across the initial grade distribution.

Graphs showing a decrease in grade inequality and time spent across the initial grade distribution.

| label | value |
|---|---|
| Control Slope | 0.414 |
| Change in Slope | -0.272 |
| 95% CI on Change | [-0.14, -0.405] |

Numbers found on the page: 3/3.

### Fig. 3 (p. 5) — Job satisfaction, self-efficacy, and beliefs about automation.

Graphs displaying treatment impacts on subjective job satisfaction, self-efficacy, and three specific beliefs about automation.

| label | value |
|---|---|
| Treatment Effect (Job Satisfaction Increases) | 0.47 SDs |
| 95% CI (Job Satisfaction Increases) | [0.29, 0.65] |
| Treatment Effect (Self-Efficacy Marginally Increases) | 0.19 SDs |
| 95% CI (Self-Efficacy Marginally Increases) | [-0.01, 0.39] |
| diff (Worried About Replacement) | 0.266 SDs |
| p-value (Worried About Replacement) | 0.005 |
| diff (Excited About Enhancement) | 0.379 SDs |
| p-value (Excited About Enhancement) | 0.000 |
| diff (Overall Optimism) | 0.206 SDs |
| p-value (Overall Optimism) | 0.029 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 1 ✓ “In a preregistered online experiment, we recruited 453 experi-enced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentiv-ized writing tasks ( 21).” — Sample size and task assignments
- p. 1 ✓ “The experiment took place from 27 January to 21 February 2023 and involved GPT-3.5.” — Experiment dates and technology arm
- p. 1 ✓ “The tasks, which included writing press releases, short reports, analysis plans, and delicate emails, comprised 20- to 30-min assignments designed to resem-ble real tasks performed in these occupations.” — Duration of experimental tasks
- p. 1 ✓ “They received a base pay-ment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour.” — Payment rates and incentive structure
- p. 1 ✓ “Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs c a r e f u l l yo nas c a l eo f1t o7(22).” — Scale of grading outcomes
- p. 1 ✓ “Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correla-tion of 0.44 (23).” — Number of evaluators and correlation
- p. 1 ✓ “We randomly assigned 50% of participants to the treatment group and 50% to the control group.” — Randomization proportions
- p. 1 ✓ “The control group was not told they could use Overleaf on the second task and <5% of participants subse-quently reported using it.” — Compliance to control condition
- p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treat-ment group.” — Study attrition rates
- p. 2 ✓ “In the treatment group, 92% of treated par-ticipants successfully registered for ChatGPT, and 80% chose to use it on the second task (25).” — Treatment arm compliance rates
- p. 2 ✓ “Users gave it an average self-assessed useful-ness score of 4.4 out of 5.” — Self-assessed usefulness outcome
- p. 2 ✓ “Before treatment, 70% of our participants had heard of ChatGPT and 32% had used it before.” — Baseline sample characteristics
- p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supple-mentary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” — Usage gap between arms
- p. 2 ✓ “Our estimates reflect the effects of ChatGPT on the average productivity of the 60 to 70% of participants whose usage was determined by their treatment assignment, and constitute lower bounds on the effects of ChatGPT usage on productivity.” — Local average treatment effect sample proportion
- p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e db y1 1m i n( 0 . 7 5S D s )r e l a t i v et ot h e control group, who took an average of 27 min (P < 0.001).” — Effect on time taken outcome
- p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” — Effect on grade outcome
- p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experi-enced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” — Heterogeneous effects on low and high performers
- p. 2 ✓ “These results are virtually identical across our two main incentive schemes, which cov-ered 80% of respondents: a “linear” scheme in which respondents were paid $1 for each point they received on each submission (each of which was graded on a 1- to 7-point scale), and a “convex” scheme in which respondents were additionally paid $3 for earning a grade o f6o r7 .” — Incentive scheme arm distributions and amounts
- p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task, thereby holding effort fixed across the treatment and control groups and allowing us to interpret any difference in grades as a pure effect of ChatGPT access on productive capacity.” — Third incentive arm description
- p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” — Treatment effect in fixed-time arm
- p. 2 ✓ “In an additional intervention, after com-pleting the second task, 30% of the treatment group were shown their first-task human-created output and given the opportunity to edit or replace it using ChatGPT.” — Additional intervention arm sample share
- p. 2 ✓ “Of these participants, 19% chose to replace their re-sponse with ChatGPT ’so u t p u ta n da n o t h e r 17% used ChatGPT to edit their original re-sponse, suggesting that participants viewed ChatGPT as a means to improve output qual-ity as well as save time.” — Compliance in the additional intervention arm
- p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task, holding the evaluator constant.” — Productivity inequality baseline correlation
- p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” — Productivity inequality treatment effect correlation
- p. 3 ✓ “In the treatment group, 33% of participants reported submitting ChatGPT’s initial output without editing it, and 53% reported editing before submit-ting.” — Human-machine interaction outcomes
- p. 3 ✓ “However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min (27).” — Editing time outcome for users
- p. 4 ✓ “Many of our treated participants had never heard of (30%) or never used (68%) ChatGPT before participating in the experiment.” — Baseline familiarity with technology
- p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” — Effect on subjective job satisfaction
- p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their oc-cupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” — Effect on optimism and beliefs about automation
- p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively, and no treatment-control imbalance in response rates.” — Follow-up response rates
- p. 4 ✓ “In the 2-week follow-up, 34% of former treat-ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” — Effect on ChatGPT usage at 2 weeks
- p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat-ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” — Effect on ChatGPT usage at 2 months
- p. 4 ✓ “In the 2-week follow-up, ChatGPT users gave the technology an average usefulness score o f3 . 6 6o u to f5 . 0 0 ,s o m e w h a tl o w e rt h a ni no u r main experiment, likely because of the greater length and complexity of real-world tasks.” — Usefulness score at 2-week follow-up

## c. The estimates mapped to the estimands

### e_time_task2_linear_convex — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_task2_linear_convex_main | main | Fig. 1, panel A | Linear and convex incentive groups |  | 27.0 |  |  | 17.0 |  |  | -0.75 SDs | -0.75 | standardized_difference | SDs |  | [-0.95, -0.55] |  | <0.001 |  |  | p. 3 ✓ “Treatment Effect: -0.75 SDs   95% CI: [-0.55, -0.95]   Control, Mean: 27   Treatment, Mean: 17” | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” |

*Why est_time_task2_linear_convex_main is the main estimate:* Primary productivity outcome for time spent discussed in the results section.

### e_grade_task2_linear_convex — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for linear and convex incentive groups, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_grade_task2_linear_convex_main | main | Fig. 1, panel B | Linear and convex incentive groups |  | 3.802 |  |  | 4.53 |  |  | 0.41 SDs | 0.41 | standardized_difference | SDs |  | [0.23, 0.59] |  |  |  |  | p. 3 ✓ “Treatment Effect: 0.41 SDs   95% CI: [0.23, 0.59]   Control: Mean 3.802   Treatment: Mean 4.53” |  |

*Why est_grade_task2_linear_convex_main is the main estimate:* Main productivity result for grades in Fig 1.

### e_grade_task2_fixed — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for fixed-time incentive group, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_grade_task2_fixed_main | main | text | Fixed-time incentive group |  |  |  |  |  |  |  | 0.33 SDs | 0.33 | standardized_difference | SDs |  |  |  |  |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |  |

*Why est_grade_task2_fixed_main is the main estimate:* Only estimate provided for the fixed-time arm.

### e_time_task1_linear_convex — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for linear and convex incentive groups, at task 1 (pre-treatment).

*No estimate mapped.*

### e_grade_task1_linear_convex — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for linear and convex incentive groups, at task 1 (pre-treatment).

*No estimate mapped.*

### e_time_task1_full — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for full sample, at task 1 (pre-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_task1_full_main | main | Table 1, col Difference, row Time spent (task 1, min) | Full sample baseline | 227 | 26.1 |  | 212 | 26.58 |  |  | 0.47 | 0.47 | mean_difference | minutes |  |  |  |  |  |  | p. 2 ✓ “Time spent (task 1, min) \| 227 \| 26.10 \| 212 \| 26.58 \| 0.47” |  |

*Why est_time_task1_full_main is the main estimate:* Only estimate available for baseline difference on this outcome.

### e_grade_task1_full — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for full sample, at task 1 (pre-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_grade_task1_full_main | main | Table 1, col Difference, row Average grade (task 1) | Full sample baseline | 233 | 3.63 |  | 211 | 3.77 |  |  | 0.15 | 0.15 | mean_difference |  |  |  |  |  |  |  | p. 2 ✓ “Average grade (task 1) \| 233 \| 3.63 \| 211 \| 3.77 \| 0.15” |  |

*Why est_grade_task1_full_main is the main estimate:* Only estimate available for baseline difference on this outcome.

### e_grade_writing — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Grade for writing quality, for linear and convex incentive groups, at task 2 (post-treatment).

*No estimate mapped.*

### e_grade_content — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Grade for content quality, for linear and convex incentive groups, at task 2 (post-treatment).

*No estimate mapped.*

### e_grade_originality — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Grade for originality, for linear and convex incentive groups, at task 2 (post-treatment).

*No estimate mapped.*

### e_time_low_grade — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for low grade on the first task, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_low_grade_main | main | text | Subgroup with low grade on the first task |  |  |  |  |  |  |  | 10-min decreases | -10.0 | mean_difference | minutes |  |  |  |  |  |  | p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experi-enced both 1- to 2-point increases in grades and 10-min decreases in time spent” |  |

*Why est_time_low_grade_main is the main estimate:* Only estimate provided for time effect among low graders.

### e_grade_low_grade — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for low grade on the first task, at task 2 (post-treatment).

*No estimate mapped.*

### e_time_high_grade — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for high grade on the first task, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_high_grade_main | main | text | Subgroup with high grade on the first task |  |  |  |  |  |  |  | ~10 min | -10.0 | mean_difference | minutes |  |  |  |  |  |  | p. 2 ✓ “whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” |  |

*Why est_time_high_grade_main is the main estimate:* Only estimate provided for time effect among high graders.

### e_grade_high_grade — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for high grade on the first task, at task 2 (post-treatment).

*No estimate mapped.*

### e_correlation_task2 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Correlation between first-task and second-task grades, for full sample, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_correlation_task2_main | main | Fig. 2, panel A | Interaction between treatment and first-task grade |  |  |  |  |  |  |  | -0.272 | -0.272 | interaction |  |  | [-0.405, -0.14] |  | <0.001 |  |  | p. 4 ✓ “Change in Slope: -0.272   95% CI on Change: [-0.14, -0.405]” | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |

*Why est_correlation_task2_main is the main estimate:* Key result showing the reduction in productivity inequality.

### e_jobsat_task1 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at task 1 (pre-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jobsat_task1_main | main | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) | Full sample baseline | 234 | 6.3 |  | 215 | 6.34 |  |  | 0.04 | 0.04 | mean_difference |  |  |  |  |  |  |  | p. 2 ✓ “Job satisfaction (task 1, scale of 1 to 10) \| 234 \| 6.30 \| 215 \| 6.34 \| 0.04” |  |

*Why est_jobsat_task1_main is the main estimate:* Only explicit estimate available for baseline difference on this outcome.

### e_jobsat_task2 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_jobsat_task2_main | main | Fig. 3, panel A | Full sample |  |  |  |  |  |  |  | 0.47 SDs | 0.47 | standardized_difference | SDs |  | [0.29, 0.65] |  | <0.001 |  |  | p. 5 ✓ “Treatment Effect (Job Satisfaction Increases): 0.47 SDs   95% CI (Job Satisfaction Increases): [0.29, 0.65]” | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |

*Why est_jobsat_task2_main is the main estimate:* Primary subjective outcome result reported in text and Fig 3.

### e_selfefficacy_task1 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at task 1 (pre-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_selfefficacy_task1_main | main | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) | Full sample baseline | 234 | 6.89 |  | 215 | 6.9 |  |  | 0.01 | 0.01 | mean_difference |  |  |  |  |  |  |  | p. 2 ✓ “Self-efficacy (task 1, scale of 1 to 10) \| 234 \| 6.89 \| 215 \| 6.90 \| 0.01” |  |

*Why est_selfefficacy_task1_main is the main estimate:* Only explicit estimate available for baseline difference on this outcome.

### e_selfefficacy_task2 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_selfefficacy_task2_main | main | Fig. 3, panel B | Full sample |  |  |  |  |  |  |  | 0.19 SDs | 0.19 | standardized_difference | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “Treatment Effect (Self-Efficacy Marginally Increases): 0.19 SDs   95% CI (Self-Efficacy Marginally Increases): [-0.01, 0.39]” |  |

*Why est_selfefficacy_task2_main is the main estimate:* Main self-efficacy result reported in Fig 3.

### e_worry_task2 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Concern for future effects of AI (worried about replacement), for full sample, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_worry_task2_main | main | Fig. 3, panel C | Full sample |  |  |  |  |  |  |  | 0.266 SDs | 0.266 | standardized_difference | SDs |  |  | 0.005 | 0.005 |  |  | p. 5 ✓ “diff (Worried About Replacement): 0.266 SDs   p-value (Worried About Replacement): 0.005” | p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement” |

*Why est_worry_task2_main is the main estimate:* Main result on beliefs regarding worry about replacement.

### e_excitement_task2 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Excitement about future effects of AI on their occupations, for full sample, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_excitement_task2_main | main | Fig. 3, panel C | Full sample |  |  |  |  |  |  |  | 0.379 SDs | 0.379 | standardized_difference | SDs |  |  | 0.0 | 0.000 |  |  | p. 5 ✓ “diff (Excited About Enhancement): 0.379 SDs   p-value (Excited About Enhancement): 0.000” | p. 4 ✓ “excitement about (P < 0.001) future effects of AI on their occupations rose” |

*Why est_excitement_task2_main is the main estimate:* Main result on beliefs regarding excitement.

### e_optimism_task2 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Overall optimism about impacts of AI, for full sample, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_optimism_task2_main | main | Fig. 3, panel C | Full sample |  |  |  |  |  |  |  | 0.206 SDs | 0.206 | standardized_difference | SDs |  |  | 0.029 | 0.029 |  |  | p. 5 ✓ “diff (Overall Optimism): 0.206 SDs   p-value (Overall Optimism): 0.029” | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |

*Why est_optimism_task2_main is the main estimate:* Main result on overall optimism.

### e_jobsat_2week — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at 2-week follow-up.

*No estimate mapped.*

### e_selfefficacy_2week — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at 2-week follow-up.

*No estimate mapped.*

### e_worry_2week — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Concern for future effects of AI (worried about replacement), for full sample, at 2-week follow-up.

*No estimate mapped.*

### e_excitement_2week — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Excitement about future effects of AI on their occupations, for full sample, at 2-week follow-up.

*No estimate mapped.*

### e_optimism_2week — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Overall optimism about impacts of AI, for full sample, at 2-week follow-up.

*No estimate mapped.*

### e_jobsat_2month — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at 2-month follow-up.

*No estimate mapped.*

### e_selfefficacy_2month — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at 2-month follow-up.

*No estimate mapped.*

### e_worry_2month — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Concern for future effects of AI (worried about replacement), for full sample, at 2-month follow-up.

*No estimate mapped.*

### e_excitement_2month — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Excitement about future effects of AI on their occupations, for full sample, at 2-month follow-up.

*No estimate mapped.*

### e_optimism_2month — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Overall optimism about impacts of AI, for full sample, at 2-month follow-up.

*No estimate mapped.*

### e_usage_task2 — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT on the tasks, for full sample, at task 2 (post-treatment).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_usage_task2_main | main | text | Full sample gap on second task |  |  |  |  |  |  |  | 60 | 60.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supple-mentary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |  |

*Why est_usage_task2_main is the main estimate:* Establishes compliance and treatment differential on the task.

### e_usage_2week — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT in real job, for full sample, at 2-week follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_usage_2week_main | main | text | Full sample 2-week follow-up |  | 18.0 |  |  | 34.0 |  |  |  |  | mean_difference |  |  |  |  | <0.001 |  |  | p. 4 ✓ “In the 2-week follow-up, 34% of former treat-ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |  |

*Why est_usage_2week_main is the main estimate:* Main measure of short-term persistent usage in real job.

### e_usage_2month — In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT in real job, for full sample, at 2-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_usage_2month_main | main | text | Full sample 2-month follow-up |  | 27.0 |  |  | 42.0 |  |  |  |  | mean_difference |  |  |  |  | <0.01 |  |  | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat-ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |  |

*Why est_usage_2month_main is the main estimate:* Main measure of longer-term persistent usage in real job.

### Estimands without a number

- e_time_task1_linear_convex: No numerical estimate printed in exhibits or text for the pre-treatment baseline of this specific subgroup; only graphical representation without exact numbers.
- e_grade_task1_linear_convex: No numerical estimate printed in exhibits or text for the pre-treatment baseline of this specific subgroup; only graphical representation.
- e_grade_writing: The text states 'with similar increases' for this specific grade sub-component, but provides no numerical estimate.
- e_grade_content: The text states 'with similar increases' for this specific grade sub-component, but provides no numerical estimate.
- e_grade_originality: The text states 'with similar increases' for this specific grade sub-component, but provides no numerical estimate.
- e_grade_low_grade: The text reports an approximate range ('1- to 2-point increases') rather than a precise point estimate.
- e_grade_high_grade: The text says workers 'maintained their grade level' but does not provide a numeric estimate for the change.
- e_jobsat_2week: The text simply states 'These effects disappeared in the 2-week and 2-month follow-up surveys' without printing numeric estimates.
- e_selfefficacy_2week: The text mentions effects disappeared without printing numeric estimates.
- e_worry_2week: The text mentions effects disappeared without printing numeric estimates.
- e_excitement_2week: The text mentions effects disappeared without printing numeric estimates.
- e_optimism_2week: The text mentions effects disappeared without printing numeric estimates.
- e_jobsat_2month: The text mentions effects disappeared without printing numeric estimates.
- e_selfefficacy_2month: The text mentions effects disappeared without printing numeric estimates.
- e_worry_2month: The text mentions effects disappeared without printing numeric estimates.
- e_excitement_2month: The text mentions effects disappeared without printing numeric estimates.
- e_optimism_2month: The text mentions effects disappeared without printing numeric estimates.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, row 'Annual salary in main job ($)': Baseline difference in annual salary
- Table 1, row 'Years of tenure in occupation': Baseline difference in occupational tenure
- Table 1, row 'Employed': Baseline difference in employment status
- Table 1, rows starting with 'Occupation:': Baseline differences in occupation distributions
- text, page 2: Treatment effect on average grades for the full sample (0.45 SDs)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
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
| task_notes | "Participants completed two writing tasks, one before and one after the treatment assignment." |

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
| arm_description | "Instructed to register for the LaTeX editor Overleaf." (p. 1 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 2 ✓) |
| arm_description | "Instructed to register for ChatGPT, received guidance on using it, and permitted to use it on the second task." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 36 result row(s) (18 reference-arm rows, 36 marked main). Quotes found: 100/100.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent | linear and convex incentive groups | task 2 (post-treatment) | reference | ✓ |  | 27.0 |  |  |  |  | Fig. 1, panel A |
| T1 | T1 | C | Time spent | linear and convex incentive groups | task 2 (post-treatment) | main | ✓ |  | 17.0 |  | -0.75 SDs |  | <0.001 | Fig. 1, panel A |
| T1 | C |  | Average evaluator grade | linear and convex incentive groups | task 2 (post-treatment) | reference | ✓ |  | 3.802 |  |  |  |  | Fig. 1, panel B |
| T1 | T1 | C | Average evaluator grade | linear and convex incentive groups | task 2 (post-treatment) | main | ✓ |  | 4.53 |  | 0.41 SDs |  |  | Fig. 1, panel B |
| T1 | C |  | Average evaluator grade | fixed-time incentive group | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Average evaluator grade | fixed-time incentive group | task 2 (post-treatment) | main | ✓ |  |  |  | 0.33 SDs |  |  | text |
| T1 | C |  | Time spent | full sample | task 1 (pre-treatment) | reference | ✓ | 227 | 26.1 |  |  |  |  | Table 1, col Difference, row Time spent (task 1, min) |
| T1 | T1 | C | Time spent | full sample | task 1 (pre-treatment) | main | ✓ | 212 | 26.58 |  | 0.47 |  |  | Table 1, col Difference, row Time spent (task 1, min) |
| T1 | C |  | Average evaluator grade | full sample | task 1 (pre-treatment) | reference | ✓ | 233 | 3.63 |  |  |  |  | Table 1, col Difference, row Average grade (task 1) |
| T1 | T1 | C | Average evaluator grade | full sample | task 1 (pre-treatment) | main | ✓ | 211 | 3.77 |  | 0.15 |  |  | Table 1, col Difference, row Average grade (task 1) |
| T1 | C |  | Time spent | low grade on the first task | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time spent | low grade on the first task | task 2 (post-treatment) | main | ✓ |  |  |  | 10-min decreases |  |  | text |
| T1 | C |  | Time spent | high grade on the first task | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Time spent | high grade on the first task | task 2 (post-treatment) | main | ✓ |  |  |  | ~10 min |  |  | text |
| T1 | C |  | Correlation between first-task and second-task grades | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 2, panel A |
| T1 | T1 | C | Correlation between first-task and second-task grades | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | -0.272 |  | <0.001 | Fig. 2, panel A |
| T1 | C |  | Job satisfaction | full sample | task 1 (pre-treatment) | reference | ✓ | 234 | 6.3 |  |  |  |  | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) |
| T1 | T1 | C | Job satisfaction | full sample | task 1 (pre-treatment) | main | ✓ | 215 | 6.34 |  | 0.04 |  |  | Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10) |
| T1 | C |  | Job satisfaction | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel A |
| T1 | T1 | C | Job satisfaction | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.47 SDs |  | <0.001 | Fig. 3, panel A |
| T1 | C |  | Self-efficacy | full sample | task 1 (pre-treatment) | reference | ✓ | 234 | 6.89 |  |  |  |  | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) |
| T1 | T1 | C | Self-efficacy | full sample | task 1 (pre-treatment) | main | ✓ | 215 | 6.9 |  | 0.01 |  |  | Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10) |
| T1 | C |  | Self-efficacy | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel B |
| T1 | T1 | C | Self-efficacy | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.19 SDs |  |  | Fig. 3, panel B |
| T1 | C |  | Concern for future effects of AI (worried about replacement) | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C |
| T1 | T1 | C | Concern for future effects of AI (worried about replacement) | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.266 SDs |  | 0.005 | Fig. 3, panel C |
| T1 | C |  | Excitement about future effects of AI on their occupations | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C |
| T1 | T1 | C | Excitement about future effects of AI on their occupations | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.379 SDs |  | 0.0 | Fig. 3, panel C |
| T1 | C |  | Overall optimism about impacts of AI | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C |
| T1 | T1 | C | Overall optimism about impacts of AI | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 0.206 SDs |  | 0.029 | Fig. 3, panel C |
| T1 | C |  | Usage of ChatGPT on the tasks | full sample | task 2 (post-treatment) | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT on the tasks | full sample | task 2 (post-treatment) | main | ✓ |  |  |  | 60 |  |  | text |
| T1 | C |  | Usage of ChatGPT in real job | full sample | 2-week follow-up | reference | ✓ |  | 18.0 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in real job | full sample | 2-week follow-up | main | ✓ |  | 34.0 |  |  |  | <0.001 | text |
| T1 | C |  | Usage of ChatGPT in real job | full sample | 2-month follow-up | reference | ✓ |  | 27.0 |  |  |  |  | text |
| T1 | T1 | C | Usage of ChatGPT in real job | full sample | 2-month follow-up | main | ✓ |  | 42.0 |  |  |  | <0.01 | text |

### Checks: 0 failing, 11 warnings

- **info** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Annual salary in main job ($)” of Table 1 carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Years of tenure in occupation” of Table 1 carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Employed” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Occupation: HR professional” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Occupation: business consultant” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “Occupation: data analyst” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “Occupation: grant writer” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “Occupation: manager” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[8]` exhibit_row_unreferenced: row “Occupation: marketer” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Mean (control)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “Mean (treatment)” of Table 1 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 13 of 13
- estimands: 15 in both runs, 20 only here, 0 only in r2
- estimates: 6 stable, 0 with a differing field, 12 without a counterpart in r2, 6 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 30 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'across_person' by 2 of 3 readings; also within_person (1)
- `tasks[0].arms[0].control_type`: 'placebo_tool' by 2 of 3 readings; also no_ai_concurrent (1)
- `tasks[0].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also crowdworkers_online_panel (1)
- `tasks[0].arms[1].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also crowdworkers_online_panel (1)
