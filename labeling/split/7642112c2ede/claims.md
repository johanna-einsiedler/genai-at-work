# The abstract's claims — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Two calls run 2026-11-01 08:12 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,300 input and 7,965 output tokens, about $0.12. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–18 (30,092 characters, ending at cap), 200 sentences.

9 sentences, 5 results: 3 with a number, 2 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 1 consistent, 4 partial, 0 none; 0/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This thesis analyses AI -driven Software Development practices, investigating how the ban of ChatGPT in Italy affected GitHub activity using a Difference in Difference analysis. |  |  |  |  |  |  |
| A2 | method | It covers the process of retrieving and processing data from GitHub Archive to form a four-week dataset spanning the period from 17/03/2023 to 14/04/2023. |  |  |  |  |  |  |
| A3 | method | A scoring and selection approach to identify users from Italy (Treatment Group) and Germany (Control Group) resulted in a dataset comprising 244,401 commits from 10,520 individual GitHub users. |  |  |  |  |  |  |
| A4 | result | Results suggest that users affiliated with organizations show a 12.12% increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT . | 12.12% |  | est_6 | partial | 12.12% (abstract): not printed | The stated 12.12% increase is not printed in the record; est_6 instead reports a 0.1139 log point increase for total events among organization users. |
| A5 | result | In contrast, individual users' activities remain largely unaffected by the ban. |  |  | est_1, est_2, est_3 | consistent |  |  |
| A6 | result | Coding errors rose by 8.91% on business days, further indicating a reduction in code quality, while results for weekends and public holidays were insignificant. | 8.91% |  | est_8, est_11 | partial | 8.91% (abstract): not printed | The stated 8.91% increase is not explicitly printed in the record; est_11 reports a 0.0859 log point increase for coding errors on business days. The lack of significance for weekends is consistent with est_8. (note: States two findings.) |
| A7 | result | Lastly, organization -related users active on business days exhibited a 13.39% increase in GitHub events post-ban, suggesting a reduction in coding efficiency, and a 20.6% increase in coding errors, pointing to a decline in code quality. | 13.39%, 20.6% |  | est_14, est_15 | partial | 13.39% (abstract): not printed; 20.6% (abstract): not printed | The stated percentages 13.39% and 20.6% are not printed in the record; instead, est_15 reports 0.1252 log points for total events, and est_14 reports 0.1830 log points for coding errors. (note: States two findings.) |
| A8 | result | No empirical evidence is found for the bans’ effects on collaboration practices. |  |  | est_1, est_4, est_7, est_10, est_13 | partial |  | The claim states no empirical evidence is found for effects on collaboration, but the record shows a statistically significant effect for business days (est_10). |
| A9 | implication | These findings suggest that ChatGPT is well integrated into the daily software development workflow and actively used to assist in writing and debugging code, especially in professional settings. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “Results suggest that users affiliated with organizations show a 12.12% increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT .” — The stated 12.12% increase is not printed in the record; est_6 instead reports a 0.1139 log point increase for total events among organization users.
- **A6** (partial): “Coding errors rose by 8.91% on business days, further indicating a reduction in code quality, while results for weekends and public holidays were insignificant.” — The stated 8.91% increase is not explicitly printed in the record; est_11 reports a 0.0859 log point increase for coding errors on business days. The lack of significance for weekends is consistent with est_8.
- **A7** (partial): “Lastly, organization -related users active on business days exhibited a 13.39% increase in GitHub events post-ban, suggesting a reduction in coding efficiency, and a 20.6% increase in coding errors, pointing to a decline in code quality.” — The stated percentages 13.39% and 20.6% are not printed in the record; instead, est_15 reports 0.1252 log points for total events, and est_14 reports 0.1830 log points for coding errors.
- **A8** (partial): “No empirical evidence is found for the bans’ effects on collaboration practices.” — The claim states no empirical evidence is found for effects on collaboration, but the record shows a statistically significant effect for business days (est_10).

## Main estimates no claim rests on

- est_5: In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_error), for Organizations. — 0.1850*** (Table 3, col (5), row Italy_x_After_ban)
- est_9: In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Weekend & Holidays. — 0.0322 (Table 4, col (3), row Italy_x_After_ban)
- est_12: In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l_totalEvents), for Business days. — 0.0703*** (Table 4, col (6), row Italy_x_After_ban)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_6 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l | 0.1139*** | A4 |
| est_1 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_c | 0.052 | A5, A8 |
| est_2 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_er | 0.0512 | A5 |
| est_3 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l | 0.0385 | A5 |
| est_8 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_er | 0.1009 | A6 |
| est_11 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_er | 0.0859** | A6 |
| est_14 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code quality (l_er | 0.1830*** | A7 |
| est_15 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Code efficiency (l | 0.1252*** | A7 |
| est_4 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_c | 0.0740* | A8 |
| est_7 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_c | 0.0671 | A8 |
| est_10 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_c | 0.0656** | A8 |
| est_13 | main | In GitHub user activity before and during ChatGPT ban, Italian developers versus German developers on Collaboration (l_c | 0.0882* | A8 |
