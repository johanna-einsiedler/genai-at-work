# The abstract's claims — Experimental evidence on the productivity effects of generative artificial intelligence (7c28763e769d)

Two calls run 2026-10-31 03:07 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,065 input and 4,778 output tokens, about $0.07. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–1 (3,371 characters, ending at heading: Methods), 22 sentences.

5 sentences, 3 results: 2 with a number, 1 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 1 consistent, 2 partial, 0 none; 1/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We examined the productivity effects of a generative artificial intelligence (AI) technology, the assistive chatbot ChatGPT, in the context of midlevel professional writing tasks. |  |  |  |  |  |  |
| A2 | method | In a preregistered online experiment, we assigned occupation-specific, incentivized writing tasks to 453 college-educated professionals and randomly exposed half of them to ChatGPT. | 453, half |  |  |  |  |  |
| A3 | result | Our results show that ChatGPT substantially raised productivity: The average time taken decreased by 40% and output quality rose by 18%. | 40%, 18% |  | est_time_task2_linear_convex_main, est_grade_task2_linear_convex_main | partial | 40% (abstract): not printed; 18% (abstract): not printed | The record supports the direction of the effects, providing means for time spent (17.0 vs 27.0 minutes) and average grade (4.53 vs 3.802), from which the 40% and 18% differences are computed, but it does not print these percentages as such. (note: States two findings.) |
| A4 | result | Inequality between workers decreased, and concern and excitement about AI temporarily rose. |  |  | est_correlation_task2_main, est_worry_task2_main, est_excitement_task2_main | consistent |  |  (note: States two distinct findings.) |
| A5 | result | Workers exposed to ChatGPT during the experiment were 2 times as likely to report using it in their real job 2 weeks after the experiment and 1.6 times as likely 2 months after the experiment. | 2 times, 1.6 times |  | est_usage_2week_main, est_usage_2month_main | partial | 2 (abstract): exact in est_usage_2week_main.quote; 1.6 (abstract): not printed | The record provides the reference and treatment means for usage at 2 weeks (18.0 vs 34.0) and 2 months (27.0 vs 42.0), whose ratios compute to approximately 2 and 1.6, but it does not print the '2 times' and '1.6 times' multipliers themselves. (note: States findings for two different time horizons.) |

## Claims the record does not back in full

- **A3** (partial): “Our results show that ChatGPT substantially raised productivity: The average time taken decreased by 40% and output quality rose by 18%.” — The record supports the direction of the effects, providing means for time spent (17.0 vs 27.0 minutes) and average grade (4.53 vs 3.802), from which the 40% and 18% differences are computed, but it does not print these percentages as such.
- **A5** (partial): “Workers exposed to ChatGPT during the experiment were 2 times as likely to report using it in their real job 2 weeks after the experiment and 1.6 times as likely 2 months after the experiment.” — The record provides the reference and treatment means for usage at 2 weeks (18.0 vs 34.0) and 2 months (27.0 vs 42.0), whose ratios compute to approximately 2 and 1.6, but it does not print the '2 times' and '1.6 times' multipliers themselves.

## Main estimates no claim rests on

- est_grade_task2_fixed_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for fixed-time incentive group, at task 2 (post-treatment). — 0.33 SDs (text)
- est_time_task1_full_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for full sample, at task 1 (pre-treatment). — 0.47 (Table 1, col Difference, row Time spent (task 1, min))
- est_grade_task1_full_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for full sample, at task 1 (pre-treatment). — 0.15 (Table 1, col Difference, row Average grade (task 1))
- est_time_low_grade_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for low grade on the first task, at task 2 (post-treatment). — 10-min decreases (text)
- est_time_high_grade_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for high grade on the first task, at task 2 (post-treatment). — ~10 min (text)
- est_jobsat_task1_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at task 1 (pre-treatment). — 0.04 (Table 1, col Difference, row Job satisfaction (task 1, scale of 1 to 10))
- est_jobsat_task2_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Job satisfaction, for full sample, at task 2 (post-treatment). — 0.47 SDs (Fig. 3, panel A)
- est_selfefficacy_task1_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at task 1 (pre-treatment). — 0.01 (Table 1, col Difference, row Self-efficacy (task 1, scale of 1 to 10))
- est_selfefficacy_task2_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Self-efficacy, for full sample, at task 2 (post-treatment). — 0.19 SDs (Fig. 3, panel B)
- est_optimism_task2_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Overall optimism about impacts of AI, for full sample, at task 2 (post-treatment). — 0.206 SDs (Fig. 3, panel C)
- est_usage_task2_main: In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT on the tasks, for full sample, at task 2 (post-treatment). — 60 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_time_task2_linear_convex_main | main | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Time spent, for linear and convex incentive g | -0.75 SDs | A3 |
| est_grade_task2_linear_convex_main | main | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Average evaluator grade, for linear and conve | 0.41 SDs | A3 |
| est_correlation_task2_main | main | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Correlation between first-task and second-tas | -0.272 | A4 |
| est_worry_task2_main | main | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Concern for future effects of AI (worried abo | 0.266 SDs | A4 |
| est_excitement_task2_main | main | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Excitement about future effects of AI on thei | 0.379 SDs | A4 |
| est_usage_2week_main | main | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT in real job, for full sample |  | A5 |
| est_usage_2month_main | main | In Occupation-specific writing tasks, ChatGPT versus Control (Overleaf) on Usage of ChatGPT in real job, for full sample |  | A5 |
