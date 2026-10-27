# Split extraction, a trial — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Four passes run 2026-10-27 17:33 with gemini-3.1-pro-preview, prompt version e70d3eb723+c9a7d06d94; 81,398 input and 57,832 output tokens, about $0.86. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Occupation-specific writing tasks | 20- to 30-min assignments designed to resemble real tasks performed in these occupations, such as writing press releases, short reports, analysis plans, and delicate emails. | 453 experienced, college-educated professionals on the survey platform Prolific | p. 1 ✓ “In a preregistered online experiment, we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group (Overleaf) | Instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant | Experienced, college-educated professionals | 235 | p. 2 ✓ “Occupation: HR professional 235 6% 218 11% 4.6%*” | p. 1 ✓ “The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant between the two groups.” |
| T1 | T1 |  |  | Treatment group (ChatGPT) | Instructed to register for ChatGPT, received guidance on using it, and were told they were permitted to use it on the second task | Experienced, college-educated professionals | 218 | p. 2 ✓ “Occupation: HR professional 235 6% 218 11% 4.6%*” | p. 1 ✓ “The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task if they found it useful.” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| O1 | Time spent on the tasks | minutes | down | productivity_time | performance | worker | Self-reported and objective measures of participants' time spent on the tasks | p. 1 ✓ “In addition to output quality evaluations, we collected self-reported and objective measures of participants’ time spent on the tasks” |
| O2 | Output quality evaluated by professionals | 1 to 7 scale | up | productivity_quality | performance | output | Assessed by blinded experienced professionals on a scale of 1 to 7 | p. 1 ✓ “Output quality was assessed by blinded experienced professionals working in the same occupations. Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7” |
| O3 | Job satisfaction | SDs | up | secondary_outcome | subjective | worker | Self-report | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT” |
| O4 | Self-efficacy | SDs | up | secondary_outcome | subjective | worker | Self-report | p. 5 ✓ “(A) and (B) Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| O5 | Concern for future effects of AI on occupations | 1 to 10 scale | neutral | secondary_outcome | subjective | worker | Self-report (How worried are you about workers in your occupation being replaced by AI?) | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| O6 | Excitement about future effects of AI on occupations | 1 to 10 scale | up | secondary_outcome | subjective | worker | Self-report (How optimistic are you that AI may make workers in your occupation more productive?) | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| O7 | Overall optimism about impacts of AI | SDs | up | secondary_outcome | subjective | worker | Self-report (How do you feel about the impacts of future advances in AI) | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| O8 | Reported using ChatGPT in their job in the past week | % | up | adoption_usage | behaviour | worker | Self-report in follow-up surveys | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants” |
| O9 | Correlation between first-task and second-task grades | correlation coefficient | down | performance_dispersion | performance | output | Correlation of grades between first and second task | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14” |
| O10 | ChatGPT usage on the second task | % | up | adoption_usage | behaviour | worker | Self-reported and objective measures | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supplementary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | linear and convex incentive groups | posttreatment task | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Time spent on the tasks, for linear and convex incentive groups, at posttreatment task. | p. 2 ✓ “In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001).” |
| E2 | T1 | T1 vs C | O2 | linear and convex incentive groups | posttreatment task | ai_vs_no_ai | itt | Fig. 1 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Output quality evaluated by professionals, for linear and convex incentive groups, at posttreatment task. | p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs (P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” |
| E3 | T1 | T1 vs C | O1 | across the initial grade distribution | second task | interaction | itt | Fig. 2 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Time spent on the tasks, for across the initial grade distribution, at second task. | p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” |
| E4 | T1 | T1 vs C | O2 | across the initial grade distribution | second task | interaction | itt | Fig. 2 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Output quality evaluated by professionals, for across the initial grade distribution, at second task. | p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” |
| E5 | T1 | T1 vs C | O2 | fixed effort incentive arm | posttreatment task | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Output quality evaluated by professionals, for fixed effort incentive arm, at posttreatment task. | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs (26).” |
| E6 | T1 | T1 vs C | O9 | full sample | second task | ai_vs_no_ai | itt | Fig. 2 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Correlation between first-task and second-task grades, for full sample, at second task. | p. 2 ✓ “In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 (P < 0.001 for the difference in slopes).” |
| E7 | T1 | T1 vs C | O3 | full sample | posttreatment task | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample, at posttreatment task. | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |
| E8 | T1 | T1 vs C | O4 | full sample | posttreatment task | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample, at posttreatment task. | p. 5 ✓ “(A) and (B) Job satisfaction and self-efficacy (originally elicited on scales of 1 to 10, normalized to have mean = 0 and SD = 1) before and after treatment in the treatment and control groups.” |
| E9 | T1 | T1 vs C | O5 | full sample | posttreatment task | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Concern for future effects of AI on occupations, for full sample, at posttreatment task. | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E10 | T1 | T1 vs C | O6 | full sample | posttreatment task | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Excitement about future effects of AI on occupations, for full sample, at posttreatment task. | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose” |
| E11 | T1 | T1 vs C | O7 | full sample | posttreatment task | ai_vs_no_ai | itt | Fig. 3 | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism about impacts of AI, for full sample, at posttreatment task. | p. 4 ✓ “Treated participants’ concern for (P < 0.01) and excitement about (P < 0.001) future effects of AI on their occupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” |
| E12 | T1 | T1 vs C | O8 | full sample | 2-week follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Reported using ChatGPT in their job in the past week, for full sample, at 2-week follow-up. | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |
| E13 | T1 | T1 vs C | O8 | full sample | 2-month follow-up | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Reported using ChatGPT in their job in the past week, for full sample, at 2-month follow-up. | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |
| E14 | T1 | T1 vs C | O10 | full sample | second task | ai_vs_no_ai | itt |  | In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage on the second task, for full sample, at second task. | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supplementary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |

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

Effects on self-reported time taken and average grades, and their distributions on the second task.

| label | value |
|---|---|
| Treatment Effect: (A Time Taken Decreases) | -0.75 SDs |
| 95% CI: (A Time Taken Decreases) | [-0.55, -0.95] |
| Treatment Effect: (B Average Grades Increase) | 0.41 SDs |
| 95% CI: (B Average Grades Increase) | [0.23, 0.59] |
| Control, Mean: | 27 |
| Treatment, Mean: | 17 |
| Control: Mean | 3.802 |
| Treatment: Mean | 4.53 |

Numbers found on the page: 8/8.

### Fig. 2 (p. 4) — Effects on grades and time across the initial grade distribution.

Within-bin average task 2 grade or time taken plotted against task 1 grade, comparing treatment and control groups.

| label | value |
|---|---|
| Control Slope: | 0.414 |
| Change in Slope: | -0.272 |
| 95% CI on Change: | [-0.14, -0.405] |

Numbers found on the page: 3/3.

### Fig. 3 (p. 5) — Job satisfaction, self-efficacy, and beliefs about automation.

Treatment effects on job satisfaction and self-efficacy (in SDs) and cross-sectional differences in beliefs about AI replacement/enhancement and overall optimism.

| label | value |
|---|---|
| Treatment Effect: (A Job Satisfaction Increases) | 0.47 SDs |
| 95% CI: (A Job Satisfaction Increases) | [0.29, 0.65] |
| Treatment Effect: (B Self-Efficacy Marginally Increases) | 0.19 SDs |
| 95% CI: (B Self-Efficacy Marginally Increases) | [-0.01, 0.39] |
| diff: (Worried About Replacement) | 0.266 SDs |
| p-value: (Worried About Replacement) | 0.005 |
| diff: (Excited About Enhancement) | 0.379 SDs |
| p-value: (Excited About Enhancement) | 0.000 |
| diff: (Overall Optimism) | 0.206 SDs |
| p-value: (Overall Optimism) | 0.029 |

Numbers found on the page: 10/10.

### Numbers stated in the text

- p. 1 ✓ “In a preregistered online experiment, we recruited 453 experi- enced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentiv- ized writing tasks ( 21).” — Sample size and assigned tasks
- p. 1 ✓ “The tasks, which included writing press releases, short reports, analysis plans, and delicate emails, comprised 20- to 30-min assignments designed to resem- ble real tasks performed in these occupations.” — Task duration
- p. 1 ✓ “They received a base pay- ment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour.” — Incentive structure
- p. 1 ✓ “Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correla- tion of 0.44 (23).” — Evaluators and correlation
- p. 1 ✓ “We randomly assigned 50% of participants to the treatment group and 50% to the control group.” — Assignment probabilities
- p. 1 ✓ “The control group was not told they could use Overleaf on the second task and <5% of participants subse- quently reported using it.” — Control group compliance
- p. 2 ✓ “The attrition rate was 6% in the control group and 11% in the treat- ment group.” — Attrition rate
- p. 2 ✓ “In the treatment group, 92% of treated par- ticipants successfully registered for ChatGPT, and 80% chose to use it on the second task (25).” — Registration and usage
- p. 2 ✓ “Users gave it an average self-assessed useful- ness score of 4.4 out of 5.” — Usefulness score
- p. 2 ✓ “Before treatment, 70% of our participants had heard of ChatGPT and 32% had used it before.” — Prior awareness and usage
- p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supple- mentary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” — Control group usage
- p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e db y1 1m i n( 0 . 7 5S D s )r e l a t i v et ot h e control group, who took an average of 27 min (P < 0.001).” — Effect on time taken
- p. 2 ✓ “Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality.” — Effect on grades
- p. 2 ✓ “At the individual worker level, as shown in Fig. 2, treated workers who received a low grade on the first task experi- enced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min.” — Effect by initial grade
- p. 2 ✓ “These results are virtually identical across our two main incentive schemes, which cov- ered 80% of respondents: a “linear” scheme in which respondents were paid $1 for each point they received on each submission (each of which was graded on a 1- to 7-point scale), and a “convex” scheme in which respondents were additionally paid $3 for earning a grade o f6o r7 .” — Incentive schemes details
- p. 2 ✓ “In our third incentive arm involving 20% of participants, we required participants to spend exactly 15 min on each task, thereby holding effort fixed across the treatment and control groups and allowing us to interpret any difference in grades as a pure effect of ChatGPT access on productive capacity.” — Third incentive arm
- p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” — Effect in third incentive arm
- p. 2 ✓ “In an additional intervention, after com- pleting the second task, 30% of the treatment group were shown their first-task human- created output and given the opportunity to edit or replace it using ChatGPT.” — Additional intervention
- p. 2 ✓ “Of these participants, 19% chose to replace their re- sponse with ChatGPT ’so u t p u ta n da n o t h e r 17% used ChatGPT to edit their original re- sponse, suggesting that participants viewed ChatGPT as a means to improve output qual- ity as well as save time.” — Usage in additional intervention
- p. 2 ✓ “As Fig. 2A shows, there was a correlation of 0.41 ( P < 0.001) between a control participant’s grade on the first task and their grade on the second task, holding the evaluator constant.” — Correlation between tasks for control
- p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” — Correlation between tasks for treatment
- p. 3 ✓ “In the treatment group, 33% of participants reported submitting ChatGPT’s initial output without editing it, and 53% reported editing before submit- ting.” — Editing behavior
- p. 3 ✓ “However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min (27).” — Time spent editing
- p. 4 ✓ “Many of our treated participants had never heard of (30%) or never used (68%) ChatGPT before participating in the experiment.” — Prior exposure to ChatGPT
- p. 4 ✓ “As depicted in Fig. 3,participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” — Enjoyment effect
- p. 4 ✓ “Treated participants’ concern for ( P < 0.01) and excitement about (P < 0.001) future effects of AI on their oc- cupations rose, and their overall optimism increased by 0.2 SDs (P < 0.05).” — Effects on subjective beliefs
- p. 4 ✓ “To track this, we resurveyed participants 2 weeks and 2 months after their completion of the initial survey, with response rates of 92% and 83%, respectively, and no treatment- control imbalance in response rates.” — Follow-up response rates
- p. 4 ✓ “In the 2-week follow-up, 34% of former treat- ment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” — 2-week follow-up usage
- p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treat- ment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” — 2-month follow-up usage
- p. 4 ✓ “In the 2-week follow-up, ChatGPT users gave the technology an average usefulness score o f3 . 6 6o u to f5 . 0 0 ,s o m e w h a tl o w e rt h a ni no u r main experiment, likely because of the greater length and complexity of real-world tasks.” — Usefulness score at follow-up
- p. 4 ✓ “The one-third of nonusers who claimed that it was not useful in their job mostly said that this was because the chatbot lacks context-specific k n o w l e d g et h a tf o r m sa ni m p o r t a n tp a r to f their writing.” — Reason for nonuse

## c. The estimates mapped to the estimands

### E1 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Time spent on the tasks, for linear and convex incentive groups, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Fig. 1, panel A, row Treatment Effect | Regression of within-participant change on treatment dummy |  | 27.0 |  |  | 17.0 |  |  | -0.75 | -0.75 | standardized_difference | SDs |  | [-0.95, -0.55] |  | < 0.001 |  | participant | p. 3 ✓ “Treatment Effect: (A Time Taken Decreases): -0.75 SDs” | p. 2 ✓ “In the treatment group, time taken on the posttreatment task d r o p p e db y1 1m i n( 0 . 7 5S D s )r e l a t i v et ot h e control group, who took an average of 27 min (P < 0.001).” |

*Why E1_main is the main estimate:* It is the main estimate shown in Figure 1 and discussed in the text.

### E2 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Output quality evaluated by professionals, for linear and convex incentive groups, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Fig. 1, panel B, row Treatment Effect | Regression of within-participant change on treatment dummy |  | 3.802 |  |  | 4.53 |  |  | 0.41 | 0.41 | standardized_difference | SDs |  | [0.23, 0.59] |  |  |  | participant | p. 3 ✓ “Treatment Effect: (B Average Grades Increase): 0.41 SDs” |  |

*Why E2_main is the main estimate:* It is the main estimate shown in Figure 1 for the grades outcome.

### E3 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Time spent on the tasks, for across the initial grade distribution, at second task.

*No estimate mapped.*

### E4 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Output quality evaluated by professionals, for across the initial grade distribution, at second task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Fig. 2, panel A, row Change in Slope | Regression on task 1 grade, treatment status, and their interaction |  |  |  |  |  |  |  | -0.272 | -0.272 | interaction |  |  | [-0.405, -0.14] |  |  |  | participant | p. 4 ✓ “Change in Slope:: -0.272” | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |

*Why E4_main is the main estimate:* It is the main interaction estimate in Figure 2 showing effects across initial grade.

### E5 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Output quality evaluated by professionals, for fixed effort incentive arm, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | text | Comparison of grades holding time spent fixed at exactly 15 min |  |  |  |  |  |  |  | 0.33 | 0.33 | standardized_difference | SDs |  |  |  |  |  |  | p. 2 ✓ “In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs ( 26).” |  |

*Why E5_main is the main estimate:* Only estimate reported for the fixed effort incentive arm in the text.

### E6 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Correlation between first-task and second-task grades, for full sample, at second task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | text | Correlation between first-task and second-task grades |  | 0.41 |  |  | 0.14 |  |  |  |  | other | correlation coefficient |  |  |  | < 0.001 |  |  | p. 2 ✓ “The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes).” |  |

*Why E6_main is the main estimate:* Text provides the direct correlation coefficients for treatment and control.

### E7 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Job satisfaction, for full sample, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Fig. 3, panel A, row Treatment Effect | Treatment vs Control difference in job satisfaction |  |  |  |  |  |  |  | 0.47 | 0.47 | standardized_difference | SDs |  | [0.29, 0.65] |  | < 0.001 |  |  | p. 5 ✓ “Treatment Effect: (A Job Satisfaction Increases): 0.47 SDs” | p. 4 ✓ “As depicted in Fig. 3, participants enjoyed the tasks more by 0.47 SDs when given access to ChatGPT (P < 0.001).” |

*Why E7_main is the main estimate:* Main estimate from Figure 3 shown for job satisfaction.

### E8 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Self-efficacy, for full sample, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Fig. 3, panel B, row Treatment Effect | Treatment vs Control difference in self-efficacy |  |  |  |  |  |  |  | 0.19 | 0.19 | standardized_difference | SDs |  | [-0.01, 0.39] |  |  |  |  | p. 5 ✓ “Treatment Effect: (B Self-Efficacy Marginally Increases): 0.19 SDs” |  |

*Why E8_main is the main estimate:* Main estimate from Figure 3 shown for self-efficacy.

### E9 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Concern for future effects of AI on occupations, for full sample, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Fig. 3, panel C, row Worried About Replacement | Treatment vs Control difference in beliefs about automation |  |  |  |  |  |  |  | 0.266 | 0.266 | standardized_difference | SDs |  |  | 0.005 | < 0.01 |  |  | p. 5 ✓ “diff: (Worried About Replacement): 0.266 SDs” | p. 4 ✓ “Treated participants’ concern for ( P < 0.01)... future effects of AI on their occupations rose” |

*Why E9_main is the main estimate:* Main estimate from Figure 3 shown for concern about replacement.

### E10 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Excitement about future effects of AI on occupations, for full sample, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Fig. 3, panel C, row Excited About Enhancement | Treatment vs Control difference in excitement about AI enhancement |  |  |  |  |  |  |  | 0.379 | 0.379 | standardized_difference | SDs |  |  | 0.0 | < 0.001 |  |  | p. 5 ✓ “Excited About Enhancement” | p. 4 ✓ “and excitement about (P < 0.001) future effects of AI on their occupations rose” |

*Why E10_main is the main estimate:* Main estimate from Figure 3 shown for excitement about enhancement.

### E11 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Overall optimism about impacts of AI, for full sample, at posttreatment task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Fig. 3, panel C, row Overall Optimism | Treatment vs Control difference in overall optimism |  |  |  |  |  |  |  | 0.206 | 0.206 | standardized_difference | SDs |  |  | 0.029 | < 0.05 |  |  | p. 5 ✓ “diff: (Overall Optimism): 0.206 SDs” | p. 4 ✓ “and their overall optimism increased by 0.2 SDs (P < 0.05).” |

*Why E11_main is the main estimate:* Main estimate from Figure 3 shown for overall optimism.

### E12 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Reported using ChatGPT in their job in the past week, for full sample, at 2-week follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | text | Difference in self-reported ChatGPT usage at 2 weeks |  | 18.0 |  |  | 34.0 |  |  |  |  | mean_difference | percent |  |  |  | < 0.001 |  |  | p. 4 ✓ “In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001).” |  |

*Why E12_main is the main estimate:* The single text-reported result for the 2-week follow-up usage.

### E13 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on Reported using ChatGPT in their job in the past week, for full sample, at 2-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | text | Difference in self-reported ChatGPT usage at 2 months |  | 27.0 |  |  | 42.0 |  |  |  |  | mean_difference | percent |  |  |  | < 0.01 |  |  | p. 4 ✓ “This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01).” |  |

*Why E13_main is the main estimate:* The single text-reported result for the 2-month follow-up usage.

### E14 — In Occupation-specific writing tasks, Treatment group (ChatGPT) versus Control group (Overleaf) on ChatGPT usage on the second task, for full sample, at second task.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | text | Gap in self-reported and objective usage on the second task |  |  |  |  |  |  |  | 60 | 60.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 2 ✓ “Self-reported and objective measures indicated that ~10 to 20% of the control group used ChatGPT on the tasks (see the supplementary materials), meaning there was at least a 60-percentage point experimentally induced gap in usage between our treatment and control groups on the second task.” |  |

*Why E14_main is the main estimate:* Text statement highlighting the experimentally induced gap in usage.

### Estimands without a number

- E3: No specific numerical point estimate for the change in time spent across the initial grade distribution is reported in the exhibits or text; only a chart (Fig. 2B) and an approximate narrative (~10 min) are provided.

### Effect estimates in the exhibits that belong to no estimand

- text, page 2: Treatment effect on average grades for the full sample

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "lab_rct" (p. 1 ✓) |
| design_type | "randomized_between" (p. 1 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data", "online_freelancing_data"] (p. 1 ✓) |
| period_start | "2023-01-27" (p. 1 ✓) |
| period_end | "2023-02-21" (p. 1 ✓) |
| sample_size | 453 (p. 1 ✓) |
| preregistered | "yes" (p. 1 ✓) |
| incentivized | "yes" (p. 1 ✓) |
| focus_topic | ["productivity", "inequality"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study employs a partly within-person design, meaning participants perform the tasks both before and after the treatment assignment, while also using a randomized between-group design (treatment vs control) for the second task." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Occupation-specific writing tasks" |
| task_label | "writing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| iwa | ["4.A.3.b.6.I16", "4.A.3.b.6.I15"] |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Participants performed writing tasks specifically tailored to match their reported professional occupation." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group (Overleaf)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 235 (p. 2 ✓) |
| arm_description | "Instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant" (p. 1 ✓) |
| arm_notes | "The control group was given access to a placebo tool (Overleaf) that was not realistically helpful to perform the specific requested writing tasks." |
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
| sample_population | "experienced, college-educated professionals" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 218 (p. 2 ✓) |
| arm_description | "Instructed to register for ChatGPT, received guidance on using it, and were told they were permitted to use it on the second task" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 26 result row(s) (13 reference-arm rows, 26 marked main). Quotes found: 84/84.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time spent on the tasks | linear and convex incentive groups | posttreatment task | reference | ✓ |  | 27.0 |  |  |  |  | Fig. 1, panel A, row Treatment Effect |
| T1 | T1 | C | Time spent on the tasks | linear and convex incentive groups | posttreatment task | main | ✓ |  | 17.0 |  | -0.75 |  | < 0.001 | Fig. 1, panel A, row Treatment Effect |
| T1 | C |  | Output quality evaluated by professionals | linear and convex incentive groups | posttreatment task | reference | ✓ |  | 3.802 |  |  |  |  | Fig. 1, panel B, row Treatment Effect |
| T1 | T1 | C | Output quality evaluated by professionals | linear and convex incentive groups | posttreatment task | main | ✓ |  | 4.53 |  | 0.41 |  |  | Fig. 1, panel B, row Treatment Effect |
| T1 | C |  | Output quality evaluated by professionals | across the initial grade distribution | second task | reference | ✓ |  |  |  |  |  |  | Fig. 2, panel A, row Change in Slope |
| T1 | T1 | C | Output quality evaluated by professionals | across the initial grade distribution | second task | main | ✓ |  |  |  | -0.272 |  |  | Fig. 2, panel A, row Change in Slope |
| T1 | C |  | Output quality evaluated by professionals | fixed effort incentive arm | posttreatment task | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Output quality evaluated by professionals | fixed effort incentive arm | posttreatment task | main | ✓ |  |  |  | 0.33 |  |  | text |
| T1 | C |  | Correlation between first-task and second-task grades | full sample | second task | reference | ✓ |  | 0.41 |  |  |  |  | text |
| T1 | T1 | C | Correlation between first-task and second-task grades | full sample | second task | main | ✓ |  | 0.14 |  |  |  | < 0.001 | text |
| T1 | C |  | Job satisfaction | full sample | posttreatment task | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel A, row Treatment Effect |
| T1 | T1 | C | Job satisfaction | full sample | posttreatment task | main | ✓ |  |  |  | 0.47 |  | < 0.001 | Fig. 3, panel A, row Treatment Effect |
| T1 | C |  | Self-efficacy | full sample | posttreatment task | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel B, row Treatment Effect |
| T1 | T1 | C | Self-efficacy | full sample | posttreatment task | main | ✓ |  |  |  | 0.19 |  |  | Fig. 3, panel B, row Treatment Effect |
| T1 | C |  | Concern for future effects of AI on occupations | full sample | posttreatment task | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Worried About Replacement |
| T1 | T1 | C | Concern for future effects of AI on occupations | full sample | posttreatment task | main | ✓ |  |  |  | 0.266 |  | < 0.01 | Fig. 3, panel C, row Worried About Replacement |
| T1 | C |  | Excitement about future effects of AI on occupations | full sample | posttreatment task | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Excited About Enhancement |
| T1 | T1 | C | Excitement about future effects of AI on occupations | full sample | posttreatment task | main | ✓ |  |  |  | 0.379 |  | < 0.001 | Fig. 3, panel C, row Excited About Enhancement |
| T1 | C |  | Overall optimism about impacts of AI | full sample | posttreatment task | reference | ✓ |  |  |  |  |  |  | Fig. 3, panel C, row Overall Optimism |
| T1 | T1 | C | Overall optimism about impacts of AI | full sample | posttreatment task | main | ✓ |  |  |  | 0.206 |  | < 0.05 | Fig. 3, panel C, row Overall Optimism |
| T1 | C |  | Reported using ChatGPT in their job in the past week | full sample | 2-week follow-up | reference | ✓ |  | 18.0 |  |  |  |  | text |
| T1 | T1 | C | Reported using ChatGPT in their job in the past week | full sample | 2-week follow-up | main | ✓ |  | 34.0 |  |  |  | < 0.001 | text |
| T1 | C |  | Reported using ChatGPT in their job in the past week | full sample | 2-month follow-up | reference | ✓ |  | 27.0 |  |  |  |  | text |
| T1 | T1 | C | Reported using ChatGPT in their job in the past week | full sample | 2-month follow-up | main | ✓ |  | 42.0 |  |  |  | < 0.01 | text |
| T1 | C |  | ChatGPT usage on the second task | full sample | second task | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | ChatGPT usage on the second task | full sample | second task | main | ✓ |  |  |  | 60 |  |  | text |

### Checks: 1 failing, 1 warnings

- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 0.41 does not appear in its quote
- **warn** `tasks[0].results[9].effect_type` other_without_term: effect_type is other without a proposed term
