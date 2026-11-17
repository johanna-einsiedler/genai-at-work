# The abstract's claims — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Two calls run 2026-11-17 12:48 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,012 input and 7,880 output tokens, about $0.12. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–18 (30,092 characters, ending at cap), 200 sentences.

9 sentences, 5 results: 3 with a number, 2 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 1 consistent, 4 partial, 0 none; 0/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This thesis analyses AI -driven Software Development practices, investigating how the ban of ChatGPT in Italy affected GitHub activity using a Difference in Difference analysis. |  |  |  |  |  |  |
| A2 | method | It covers the process of retrieving and processing data from GitHub Archive to form a four-week dataset spanning the period from 17/03/2023 to 14/04/2023. |  |  |  |  |  |  |
| A3 | method | A scoring and selection approach to identify users from Italy (Treatment Group) and Germany (Control Group) resulted in a dataset comprising 244,401 commits from 10,520 individual GitHub users. |  |  |  |  |  |  |
| A4 | result | Results suggest that users affiliated with organizations show a 12.12% increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT . | 12.12% |  | est_E9_1 | partial | 12.12% (abstract): not printed | The estimate prints a log effect of 0.1139; the stated 12.12% is a computed percentage not explicitly printed in the record. |
| A5 | result | In contrast, individual users' activities remain largely unaffected by the ban. |  |  | est_E4_1, est_E5_1, est_E6_1 | consistent |  |  |
| A6 | result | Coding errors rose by 8.91% on business days, further indicating a reduction in code quality, while results for weekends and public holidays were insignificant. | 8.91% |  | est_E11_1, est_E14_1 | partial | 8.91% (abstract): not printed | The estimates print a log effect of 0.0859 for business days and an insignificant effect for weekends; the stated 8.91% is a computed percentage not explicitly printed in the record. (note: States two findings.) |
| A7 | result | Lastly, organization -related users active on business days exhibited a 13.39% increase in GitHub events post-ban, suggesting a reduction in coding efficiency, and a 20.6% increase in coding errors, pointing to a decline in code quality. | 13.39%, 20.6% |  | est_E17_1, est_E18_1 | partial | 13.39% (abstract): not printed; 20.6% (abstract): not printed | The estimates print log effects of 0.1252 and 0.183; the stated 13.39% and 20.6% are computed percentages not explicitly printed in the record. (note: States two findings.) |
| A8 | result | No empirical evidence is found for the bans’ effects on collaboration practices. |  |  | est_E4_1, est_E7_1, est_E10_1, est_E13_1, est_E16_1 | partial |  | The claim of no empirical evidence likely rests on the full sample estimate which is missing from the record, whereas the record shows marginally to moderately significant effects for collaboration activity on business days and for organization users. |
| A9 | implication | These findings suggest that ChatGPT is well integrated into the daily software development workflow and actively used to assist in writing and debugging code, especially in professional settings. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “Results suggest that users affiliated with organizations show a 12.12% increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT .” — The estimate prints a log effect of 0.1139; the stated 12.12% is a computed percentage not explicitly printed in the record.
- **A6** (partial): “Coding errors rose by 8.91% on business days, further indicating a reduction in code quality, while results for weekends and public holidays were insignificant.” — The estimates print a log effect of 0.0859 for business days and an insignificant effect for weekends; the stated 8.91% is a computed percentage not explicitly printed in the record.
- **A7** (partial): “Lastly, organization -related users active on business days exhibited a 13.39% increase in GitHub events post-ban, suggesting a reduction in coding efficiency, and a 20.6% increase in coding errors, pointing to a decline in code quality.” — The estimates print log effects of 0.1252 and 0.183; the stated 13.39% and 20.6% are computed percentages not explicitly printed in the record.
- **A8** (partial): “No empirical evidence is found for the bans’ effects on collaboration practices.” — The claim of no empirical evidence likely rests on the full sample estimate which is missing from the record, whereas the record shows marginally to moderately significant effects for collaboration activity on business days and for organization users.

## Main estimates no claim rests on

- est_E8_1: In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for Organization users. — 0.1850*** (Table 3, col Organizations (5) l_error, row Italy_x_After_ban)
- est_E12_1: In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Weekends and Holidays. — 0.0322 (Table 4, col Weekends (3) l_totalEvents, row Italy_x_After_ban)
- est_E15_1: In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalEvents), for Business days. — 0.0703*** (Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E9_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalE | 0.1139*** | A4 |
| est_E4_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_c | 0.052 | A5, A8 |
| est_E5_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for | 0.0512 | A5 |
| est_E6_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalE | 0.0385 | A5 |
| est_E11_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for | 0.1009 | A6 |
| est_E14_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for | 0.0859** | A6 |
| est_E17_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Code quality (l_error), for | 0.1830*** | A7 |
| est_E18_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Coding efficiency (l_totalE | 0.1252*** | A7 |
| est_E7_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_c | 0.0740* | A8 |
| est_E10_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_c | 0.0671 | A8 |
| est_E13_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_c | 0.0656** | A8 |
| est_E16_1 | main | In Software development activity on GitHub, Access to ChatGPT versus No access to ChatGPT on Collaboration activity (l_c | 0.0882* | A8 |
