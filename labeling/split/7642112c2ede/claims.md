# The abstract's claims — how has the rise of Chatgpt impacted Github users? - analysing organisational user activity (7642112c2ede)

Two calls run 2026-11-30 23:27 with gemini-3.1-pro-preview, prompt version de773e57b5; 12,821 input and 8,686 output tokens, about $0.13. The abstract as printed in the PDF (p. 2, anchored); the introduction pp. 2–18 (30,092 characters, ending at cap), 200 sentences.

9 sentences, 5 results: 3 with a number, 2 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 0 exact, 1 consistent, 4 partial, 0 none; 0/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | This thesis analyses AI -driven Software Development practices, investigating how the ban of ChatGPT in Italy affected GitHub activity using a Difference in Difference analysis. |  |  |  |  |  |  |
| A2 | method | It covers the process of retrieving and processing data from GitHub Archive to form a four-week dataset spanning the period from 17/03/2023 to 14/04/2023. |  |  |  |  |  |  |
| A3 | method | A scoring and selection approach to identify users from Italy (Treatment Group) and Germany (Control Group) resulted in a dataset comprising 244,401 commits from 10,520 individual GitHub users. |  |  |  |  |  |  |
| A4 | result | Results suggest that users affiliated with organizations show a 12.12% increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT . | 12.12% |  | E9_T3_C6 | partial | 12.12% (abstract): not printed | The record prints the effect on total efficiency events for organizations in log points (0.1139) but not the computed percentage 12.12%. |
| A5 | result | In contrast, individual users' activities remain largely unaffected by the ban. |  |  | E4_T3_C1, E5_T3_C2, E6_T3_C3 | consistent |  |  |
| A6 | result | Coding errors rose by 8.91% on business days, further indicating a reduction in code quality, while results for weekends and public holidays were insignificant. | 8.91% |  | E13_T4_C1, E14_T4_C2, E15_T4_C3, E17_T4_C5 | partial | 8.91% (abstract): not printed | The record prints the effect for errors on business days in log points (0.0859) and shows insignificant results for weekends, but does not print the computed percentage 8.91%. (note: States two findings.) |
| A7 | result | Lastly, organization -related users active on business days exhibited a 13.39% increase in GitHub events post-ban, suggesting a reduction in coding efficiency, and a 20.6% increase in coding errors, pointing to a decline in code quality. | 13.39%, 20.6% |  | E23_T5_C2, E24_T5_C3 | partial | 13.39% (abstract): not printed; 20.6% (abstract): not printed | The record prints the effects for organization users on business days in log points (0.1252 for events, 0.1830 for errors) but not the computed percentages 13.39% and 20.6%. (note: States two findings.) |
| A8 | result | No empirical evidence is found for the bans’ effects on collaboration practices. |  |  | E4_T3_C1, E7_T3_C4, E13_T4_C1, E16_T4_C4, E22_T5_C1 | partial |  | The record contradicts the claim by showing significant or marginally significant effects for collaboration activity in some subgroups (such as business days or organizations), although it is insignificant for individual users and on weekends. |
| A9 | implication | These findings suggest that ChatGPT is well integrated into the daily software development workflow and actively used to assist in writing and debugging code, especially in professional settings. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (partial): “Results suggest that users affiliated with organizations show a 12.12% increase in GitHub events, implying a decrease in coding efficiency after the ban of ChatGPT .” — The record prints the effect on total efficiency events for organizations in log points (0.1139) but not the computed percentage 12.12%.
- **A6** (partial): “Coding errors rose by 8.91% on business days, further indicating a reduction in code quality, while results for weekends and public holidays were insignificant.” — The record prints the effect for errors on business days in log points (0.0859) and shows insignificant results for weekends, but does not print the computed percentage 8.91%.
- **A7** (partial): “Lastly, organization -related users active on business days exhibited a 13.39% increase in GitHub events post-ban, suggesting a reduction in coding efficiency, and a 20.6% increase in coding errors, pointing to a decline in code quality.” — The record prints the effects for organization users on business days in log points (0.1252 for events, 0.1830 for errors) but not the computed percentages 13.39% and 20.6%.
- **A8** (partial): “No empirical evidence is found for the bans’ effects on collaboration practices.” — The record contradicts the claim by showing significant or marginally significant effects for collaboration activity in some subgroups (such as business days or organizations), although it is insignificant for individual users and on weekends.

## Main estimates no claim rests on

- E8_T3_C5: In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-related commits, for Organizations — 0.1850*** (Table 3, col Organizations (5) l_error, row Italy_x_After_ban)
- E18_T4_C6: In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total efficiency events, for Business days — 0.0703*** (Table 4, col Business days (6) l_totalEvents, row Italy_x_After_ban)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E9_T3_C6 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total effi | 0.1139*** | A4 |
| E4_T3_C1 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaborat | 0.052 | A5, A8 |
| E5_T3_C2 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-rela | 0.0512 | A5 |
| E6_T3_C3 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total effi | 0.0385 | A5 |
| E13_T4_C1 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaborat | 0.0671 | A6, A8 |
| E14_T4_C2 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-rela | 0.1009 | A6 |
| E15_T4_C3 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total effi | 0.0322 | A6 |
| E17_T4_C5 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-rela | 0.0859** | A6 |
| E23_T5_C2 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on error-rela | 0.1830*** | A7 |
| E24_T5_C3 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on total effi | 0.1252*** | A7 |
| E7_T3_C4 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaborat | 0.0740* | A8 |
| E16_T4_C4 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaborat | 0.0656** | A8 |
| E22_T5_C1 | main | In GitHub User Activity Analysis, Italian users during the ChatGPT ban versus Users with access to ChatGPT on collaborat | 0.0882* | A8 |
