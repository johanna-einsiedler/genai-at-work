# The abstract's claims — Shifting Work Patterns with Generative AI (2eef8259dbde)

Two calls run 2026-10-30 21:26 with gemini-3.1-pro-preview, prompt version de773e57b5; 23,369 input and 5,287 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (8,826 characters, ending at heading: 1 Treatment Assignment and Patterns of C), 48 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 3/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We present evidence from a field experiment across 66 firms and 7,137 knowledge workers. | 66, 7,137 |  |  |  |  |  |
| A2 | method | Workers were randomly selected to access a generative AI tool integrated into applications they already used at work for email, meetings, and writing. |  |  |  |  |  |  |
| A3 | result | In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours. | 80%, two | I30 (p. 2): “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” I34 (p. 2): “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” | est_table2_o1, est_table2_o4, est_table2_o18 | partial | 80% (abstract): not printed; two (abstract): rounded in est_table2_o1.quote; 2 (I30): rounded in est_table2_o1.quote; 17% (I30): not printed; 0.25 (I34): exact in est_table2_o18.effect_reported; 9% (I34): not printed | The record contains Intention-to-Treat estimates (a 1.37-hour reduction for email, and 0.25 to 0.33-hour reductions for out-of-hours time) rather than the Local Average Treatment Effect of 2 hours stated in the claim, and it lacks the 80% usage rate. (note: The abstract mentions 80% of treated workers used the tool, but the introduction states over 90% used it at least once and usage stabilized at just under 40%.) |
| A4 | result | Apart from these individual time savings, we do not detect shifts in the quantity or composition of workers’ tasks resulting from individual-level AI provision. |  | I32 (p. 2): “We see clear evidence that workers did some of their existing work tasks more quickly, but do not detect meaningful shifts in workers’ tasks (Autor, 2024) or innovations that reorganize work (Brynjolfsson and Hitt, 2000).” I33 (p. 2): “In particular, treated and control workers replied to the same number of email threads, participated in the same number of Teams meetings, and completed the same number of Word documents.2 While we cannot observe a complete accounting of activities during work, given the occupations of the studied workers and their employment at Office-heavy firms, it would be surprising if they took on major new work responsibilities while leaving no trace of changing behavior in these digital applications.” | est_table2_o6, est_table2_o9, est_table2_o16 | consistent |  |  |

## Claims the record does not back in full

- **A3** (partial): “In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours.” — The record contains Intention-to-Treat estimates (a 1.37-hour reduction for email, and 0.25 to 0.33-hour reductions for out-of-hours time) rather than the Local Average Treatment Effect of 2 hours stated in the claim, and it lacks the 80% usage rate.

## Main estimates no claim rests on

- est_table2_o2: T1 vs C1 on o2 — -3.56** (Table 2, col (2) OLS (SE), row Outlook sessions)
- est_table2_o3: T1 vs C1 on o3 — 1.48** (Table 2, col (2) OLS (SE), row Email-free work time)
- est_table2_o5: T1 vs C1 on o5 — -6.69** (Table 2, col (2) OLS (SE), row Emails read)
- est_table2_o7: T1 vs C1 on o7 — -0.33 (Table 2, col (2) OLS (SE), row Time to reply from email delivery)
- est_table2_o8: T1 vs C1 on o8 — 0.10 (Table 2, col (2) OLS (SE), row Teams meeting time)
- est_table2_o10: T1 vs C1 on o10 — 0.019 (Table 2, col (2) OLS (SE), row Share of mtgs. attended early/late (%))
- est_table2_o11: T1 vs C1 on o11 — 0.037 (Table 2, col (2) OLS (SE), row Recurring Teams meeting time)
- est_table2_o12: T1 vs C1 on o12 — 0.14 (Table 2, col (2) OLS (SE), row Word total session time)
- est_table2_o13: T1 vs C1 on o13 — -3.98 (Table 2, col (2) OLS (SE), row Avg. document time to complete)
- est_table2_o14: T1 vs C1 on o14 — -48.03 (Table 2, col (2) OLS (SE), row Avg. collaborative document TTC)
- est_table2_o15: T1 vs C1 on o15 — 0.16 (Table 2, col (2) OLS (SE), row Avg. non-collaborative document TTC)
- est_table2_o17: T1 vs C1 on o17 — 0.011 (Table 2, col (2) OLS (SE), row Completed collaborative documents)
- est_D1_o1: T1 vs C1 on o1 — -1.29 (Table D.1, col (2) All-months OLS (SE), row Outlook total session time)
- est_D1_o2: T1 vs C1 on o2 — -3.58 (Table D.1, col (2) All-months OLS (SE), row Outlook sessions)
- est_D1_o3: T1 vs C1 on o3 — 1.44 (Table D.1, col (2) All-months OLS (SE), row Email-free work time)
- est_D1_o4: T1 vs C1 on o4 — -0.30 (Table D.1, col (2) All-months OLS (SE), row Outlook out-of-hours session time)
- est_D1_o5: T1 vs C1 on o5 — -7.46 (Table D.1, col (2) All-months OLS (SE), row Emails read)
- est_D1_o6: T1 vs C1 on o6 — -0.18 (Table D.1, col (2) All-months OLS (SE), row Unique email threads replied to)
- est_D1_o7: T1 vs C1 on o7 — -0.17 (Table D.1, col (2) All-months OLS (SE), row Time to reply from email delivery)
- est_D1_o8: T1 vs C1 on o8 — 0.081 (Table D.1, col (2) All-months OLS (SE), row Teams meeting time)
- est_D1_o9: T1 vs C1 on o9 — 0.20 (Table D.1, col (2) All-months OLS (SE), row Total Teams meetings attended)
- est_D1_o10: T1 vs C1 on o10 — 0.52 (Table D.1, col (2) All-months OLS (SE), row Share of mtgs. attended early/late (%))
- est_D1_o11: T1 vs C1 on o11 — 0.025 (Table D.1, col (2) All-months OLS (SE), row Recurring Teams meeting time)
- est_D1_o12: T1 vs C1 on o12 — 0.11 (Table D.1, col (2) All-months OLS (SE), row Word total session time)
- est_D1_o13: T1 vs C1 on o13 — -4.93 (Table D.1, col (2) All-months OLS (SE), row Avg. document time to complete)
- est_D1_o14: T1 vs C1 on o14 — -41.60 (Table D.1, col (2) All-months OLS (SE), row Avg. collaborative document TTC)
- est_D1_o15: T1 vs C1 on o15 — 0.55 (Table D.1, col (2) All-months OLS (SE), row Avg. non-collaborative document TTC)
- est_D1_o16: T1 vs C1 on o16 — 0.030 (Table D.1, col (2) All-months OLS (SE), row Completed documents)
- est_D1_o17: T1 vs C1 on o17 — 0.012 (Table D.1, col (2) All-months OLS (SE), row Completed collaborative documents)
- est_D1_o18: T1 vs C1 on o18 — -0.24 (Table D.1, col (2) All-months OLS (SE), row Total out-of-hours session time)
- est_D2_o19: T1 vs C1 on o19 — -0.019 (Table D.2, col (2) OLS (SE), row Total emails in email threads replied to)
- est_D2_o20: T1 vs C1 on o20 — -1.82 (Table D.2, col (2) OLS (SE), row Average email read duration (s))
- est_D2_o21: T1 vs C1 on o21 — 0.11 (Table D.2, col (2) OLS (SE), row Total recurring meetings)
- est_D2_o22: T1 vs C1 on o22 — 0.061* (Table D.2, col (2) OLS (SE), row Big, short meetings)
- est_D2_o23: T1 vs C1 on o23 — 0.024 (Table D.2, col (2) OLS (SE), row Big, long meetings)
- est_D2_o24: T1 vs C1 on o24 — 0.13 (Table D.2, col (2) OLS (SE), row Small, short meetings)
- est_D2_o25: T1 vs C1 on o25 — 0.0011 (Table D.2, col (2) OLS (SE), row Small, long meetings)
- est_D2_o26: T1 vs C1 on o26 — 0.0087 (Table D.2, col (2) OLS (SE), row Teams out-of-hours meeting time)
- est_D2_o27: T1 vs C1 on o27 — 0.037 (Table D.2, col (2) OLS (SE), row Word out-of-hours session time)
- est_D5_o1: T1 vs C1 on o1 — -1.30** (Table D.5, col (3) OLS (SE) Below, row Outlook total session time)
- est_D5_o2: T1 vs C1 on o2 — -3.25** (Table D.5, col (3) OLS (SE) Below, row Outlook sessions)
- est_D5_o3: T1 vs C1 on o3 — 1.34** (Table D.5, col (3) OLS (SE) Below, row Email-free work time)
- est_D5_o4: T1 vs C1 on o4 — -0.33** (Table D.5, col (3) OLS (SE) Below, row Outlook out-of-hours session time)
- est_D5_o5: T1 vs C1 on o5 — -6.13 (Table D.5, col (3) OLS (SE) Below, row Emails read)
- est_D5_o6: T1 vs C1 on o6 — -0.020 (Table D.5, col (3) OLS (SE) Below, row Unique email threads replied to)
- est_D5_o7: T1 vs C1 on o7 — -0.43 (Table D.5, col (3) OLS (SE) Below, row Time to reply from email delivery)
- est_D5_o8: T1 vs C1 on o8 — 0.18 (Table D.5, col (3) OLS (SE) Below, row Teams meeting time)
- est_D5_o9: T1 vs C1 on o9 — 0.37 (Table D.5, col (3) OLS (SE) Below, row Total Teams meetings attended)
- est_D5_o10: T1 vs C1 on o10 — 0.062 (Table D.5, col (3) OLS (SE) Below, row Share of mtgs. attended early/late (%))
- est_D5_o11: T1 vs C1 on o11 — 0.092 (Table D.5, col (3) OLS (SE) Below, row Recurring Teams meeting time)
- est_D5_o12: T1 vs C1 on o12 — 0.15 (Table D.5, col (3) OLS (SE) Below, row Word total session time)
- est_D5_o13: T1 vs C1 on o13 — -8.87 (Table D.5, col (3) OLS (SE) Below, row Avg. document time to complete)
- est_D5_o14: T1 vs C1 on o14 — -10.54 (Table D.5, col (3) OLS (SE) Below, row Avg. collaborative document TTC)
- est_D5_o15: T1 vs C1 on o15 — -10.47 (Table D.5, col (3) OLS (SE) Below, row Avg. non-collaborative document TTC)
- est_D5_o16: T1 vs C1 on o16 — 0.076 (Table D.5, col (3) OLS (SE) Below, row Completed documents)
- est_D5_o17: T1 vs C1 on o17 — 0.028 (Table D.5, col (3) OLS (SE) Below, row Completed collaborative documents)
- est_D5_o18: T1 vs C1 on o18 — -0.25* (Table D.5, col (3) OLS (SE) Below, row Total out-of-hours session time)
- est_D4_EN_top: T1 vs C1 on o1 — -1.649 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time)
- est_D4_EN_bot: T1 vs C1 on o1 — -1.177 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time)
- est_D4_EN_diff: T1 vs C1 on o1 — 0.532 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time)
- est_D4_NN_top: T1 vs C1 on o1 — -1.467 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G5), row Outlook total session time)
- est_D4_NN_bot: T1 vs C1 on o1 — -1.029 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time)
- est_D4_NN_diff: T1 vs C1 on o1 — 0.466 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_table2_o1 | main | T1 vs C1 on o1 | -1.37** | A3 |
| est_table2_o4 | main | T1 vs C1 on o4 | -0.33** | A3 |
| est_table2_o18 | main | T1 vs C1 on o18 | -0.25** | A3 |
| est_table2_o6 | main | T1 vs C1 on o6 | -0.16 | A4 |
| est_table2_o9 | main | T1 vs C1 on o9 | 0.24 | A4 |
| est_table2_o16 | main | T1 vs C1 on o16 | 0.029 | A4 |
