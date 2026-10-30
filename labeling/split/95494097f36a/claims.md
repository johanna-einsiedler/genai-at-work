# The abstract's claims — Lawyering in the Age of Artificial Intelligence (95494097f36a)

Two calls run 2026-10-30 21:31 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,671 input and 6,700 output tokens, about $0.11. The abstract from the pool (not found in the PDF); the introduction pp. 2–13 (30,018 characters, ending at cap), 144 sentences.

10 sentences, 4 results: 0 with a number, 4 without (4 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 2 consistent, 1 partial, 1 none; 8/15 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | We conducted the first randomized controlled trial to study the effect of AI assistance on human legal analysis. |  |  |  |  |  |  |
| A2 | method | We randomly assigned law school students to complete realistic legal tasks either with or without the assistance of GPT-4, tracking how long the students took on each task and blind-grading the results. |  |  |  |  |  |  |
| A3 | result | We found that access to GPT-4 only slightly and inconsistently improved the quality of participants’ legal analysis but induced large and consistent increases in speed. |  | I56 (p. 8): “tasks, we blind-graded the results and tracked how long they took on each task.13 We found that access to GPT-4 only slightly improved the quality of participants’ legal analysis, with improvements that were small in magnitude and inconsistent across tasks (+0.17, +0.24, +0.07, and -0.07 on a 4.0 grading scale).” I57 (p. 8): “14 However, we found that AI assistance consistently induced large declines in the amount of time taken to complete tasks (-24.1%, -32.1%, - 21.1%, and -11.8%).” | est_complaint_grade, est_contract_grade, est_handbook_grade, est_memo_grade, est_complaint_time, est_contract_time, est_handbook_time, est_memo_time | partial | 4 (I56): exact in est_complaint_grade.effect_units; 0.17 (I56): exact in est_complaint_grade.effect_reported; 0.24 (I56): exact in est_complaint_grade.text_quote; 0.07 (I56): exact in est_complaint_grade.text_quote; 14 (I57): not printed; -24.1% (I57): exact in est_complaint_time.quote; -32.1% (I57): exact in est_complaint_time.text_quote; 21.1% (I57): exact in est_complaint_time.text_quote; -11.8% (I57): exact in est_complaint_time.text_quote | The record contains the exact grade improvements (+0.17, +0.24, +0.07, -0.07 on a 4.0 scale), but the time decreases stated as percentages (-24.1%, -32.1%, -21.1%, -11.8%) are computed quantities; the record prints the time decreases in minutes instead (-38.77, -22.40, -7.84, -28.75). |
| A4 | result | AI assistance improved the quality of output unevenly—where it was useful at all, the lowest-skilled participants saw the largest improvements. |  | I58 (p. 8): “15 The benefits of AI assistance were not evenly distributed; for the tasks on which AI was the most useful, it was significantly more useful to lower-skilled participants (judged by their scores on tasks for which they did not have AI assistance).” | est_complaint_slope_grade, est_contract_slope_grade, est_handbook_slope_grade, est_memo_slope_grade | consistent | 15 (I58): not printed |  |
| A5 | result | On the other hand, AI assistance saved participants roughly the same amount of time regardless of their baseline speed. |  | I59 (p. 8): “16 On the other hand, AI assistance reduced the amount of time that participants took to complete the tasks roughly uniformly regardless of their baseline speed.” | est_complaint_slope_time, est_contract_slope_time, est_handbook_slope_time, est_memo_slope_time | consistent | 16 (I59): not printed |  |
| A6 | result | In followup surveys, participants reported increased satisfaction from using AI to complete legal tasks and correctly guessed the tasks for which GPT-4 was most helpful. |  | I61 (p. 8): “18 We found that, with respect to the tasks on which GPT- 4 was most useful, participants reported increased satisfaction from using it.” I62 (p. 8): “19 Although they completed the survey without knowing their results, participants also correctly understood GPT-4’s strengths and weaknesses, reporting that they expected the improvements in speed to be greater than the improvements in quality and correctly identifying the tasks at which GPT-4 induced larger quality improvements.” |  | none | 18 (I61): not printed; 4 (I61): not printed; 19 (I62): not printed; 4 (I62): not printed | The record lacks outcomes measuring participant satisfaction in follow-up surveys or their ability to guess which tasks GPT-4 was most helpful for. |
| A7 | implication | These results have important descriptive and normative implications for the future of lawyering. |  |  |  |  |  |  |
| A8 | implication | Descriptively, they suggest that AI assistance can significantly improve productivity and satisfaction, and that it can be selectively employed by lawyers in areas where AI is most useful. |  |  |  |  |  |  |
| A9 | implication | Because AI tools have an equalizing effect on performance, they may also promote equality in a famously unequal profession. |  |  |  |  |  |  |
| A10 | implication | Normatively, our findings suggest that law schools, lawyers, judges, and clients should thoughtfully embrace AI tools and plan for a future in which they will become widespread. © 2024 by Jonathan H. Choi, Amy B. Monahan, and Daniel Schwarcz. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A3** (partial): “We found that access to GPT-4 only slightly and inconsistently improved the quality of participants’ legal analysis but induced large and consistent increases in speed.” — The record contains the exact grade improvements (+0.17, +0.24, +0.07, -0.07 on a 4.0 scale), but the time decreases stated as percentages (-24.1%, -32.1%, -21.1%, -11.8%) are computed quantities; the record prints the time decreases in minutes instead (-38.77, -22.40, -7.84, -28.75).
- **A6** (none): “In followup surveys, participants reported increased satisfaction from using AI to complete legal tasks and correctly guessed the tasks for which GPT-4 was most helpful.” — The record lacks outcomes measuring participant satisfaction in follow-up surveys or their ability to guess which tasks GPT-4 was most helpful for.

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_complaint_grade | main | In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Performance. | 0.17 | A3 |
| est_contract_grade | main | In Contract Drafting, With GPT-4 versus No GPT-4 on Average Performance. | 0.24 | A3 |
| est_handbook_grade | main | In Employee Handbook, With GPT-4 versus No GPT-4 on Average Performance. | 0.07 | A3 |
| est_memo_grade | main | In Client Memo, With GPT-4 versus No GPT-4 on Average Performance. | -0.07 | A3 |
| est_complaint_time | main | In Complaint Drafting, With GPT-4 versus No GPT-4 on Average Time Taken. | -38.77 | A3 |
| est_contract_time | main | In Contract Drafting, With GPT-4 versus No GPT-4 on Average Time Taken. | -22.40 | A3 |
| est_handbook_time | main | In Employee Handbook, With GPT-4 versus No GPT-4 on Average Time Taken. | -7.84 | A3 |
| est_memo_time | main | In Client Memo, With GPT-4 versus No GPT-4 on Average Time Taken. | -28.75 | A3 |
| est_complaint_slope_grade | main | In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of Performance. | 0.50 | A4 |
| est_contract_slope_grade | main | In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of Performance. | 0.37 | A4 |
| est_handbook_slope_grade | main | In Employee Handbook, With GPT-4 versus No GPT-4 on Slope of Performance. | -0.05 | A4 |
| est_memo_slope_grade | main | In Client Memo, With GPT-4 versus No GPT-4 on Slope of Performance. | 0.01 | A4 |
| est_complaint_slope_time | main | In Complaint Drafting, With GPT-4 versus No GPT-4 on Slope of Time Taken. | 0.03 | A5 |
| est_contract_slope_time | main | In Contract Drafting, With GPT-4 versus No GPT-4 on Slope of Time Taken. | 0.34 | A5 |
| est_handbook_slope_time | main | In Employee Handbook, With GPT-4 versus No GPT-4 on Slope of Time Taken. | -0.06 | A5 |
| est_memo_slope_time | main | In Client Memo, With GPT-4 versus No GPT-4 on Slope of Time Taken. | 0.03 | A5 |
