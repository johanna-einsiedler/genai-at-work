# The abstract's claims — Shifting Work Patterns with Generative AI (2eef8259dbde)

Two calls run 2026-11-17 06:55 with gemini-3.1-pro-preview, prompt version de773e57b5; 17,969 input and 5,820 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (8,826 characters, ending at heading: 1 Treatment Assignment and Patterns of C), 48 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 0 consistent, 2 partial, 0 none; 4/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We present evidence from a field experiment across 66 firms and 7,137 knowledge workers. | 66, 7,137 |  |  |  |  |  |
| A2 | method | Workers were randomly selected to access a generative AI tool integrated into applications they already used at work for email, meetings, and writing. |  |  |  |  |  |  |
| A3 | result | In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours. | 80%, two | I30 (p. 2): “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” I34 (p. 2): “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” | E1_1_T2_IV, E18_1_T2_IV, E18_1_T2_OLS | partial | 80% (abstract): not printed; two (abstract): exact in E1_1_T2_IV.text_quote; 2 (I30): exact in E1_1_T2_IV.text_quote; 17% (I30): exact in E1_1_T2_IV.text_quote; 0.25 (I34): exact in E18_1_T2_IV.quote; 9% (I34): not printed | The record supports the reduction in time with a 2.03-hour IV estimate for Outlook time (rounded to two) and a 0.25-hour OLS estimate for out-of-hours session time, but it lacks the 80% adoption rate among treated workers. (note: The abstract mentions 80% of treated workers used the tool, but the introduction states over 90% used it at least once and usage stabilized at just under 40%.) |
| A4 | result | Apart from these individual time savings, we do not detect shifts in the quantity or composition of workers’ tasks resulting from individual-level AI provision. |  | I32 (p. 2): “We see clear evidence that workers did some of their existing work tasks more quickly, but do not detect meaningful shifts in workers’ tasks (Autor, 2024) or innovations that reorganize work (Brynjolfsson and Hitt, 2000).” I33 (p. 2): “In particular, treated and control workers replied to the same number of email threads, participated in the same number of Teams meetings, and completed the same number of Word documents.2 While we cannot observe a complete accounting of activities during work, given the occupations of the studied workers and their employment at Office-heavy firms, it would be surprising if they took on major new work responsibilities while leaving no trace of changing behavior in these digital applications.” | E6_1_T2_OLS, E6_1_T2_IV | partial |  | The record shows no significant effect on the number of unique email threads replied to, but lacks the estimates for Teams meetings and Word documents, which were omitted from the record. |

## Claims the record does not back in full

- **A3** (partial): “In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours.” — The record supports the reduction in time with a 2.03-hour IV estimate for Outlook time (rounded to two) and a 0.25-hour OLS estimate for out-of-hours session time, but it lacks the 80% adoption rate among treated workers.
- **A4** (partial): “Apart from these individual time savings, we do not detect shifts in the quantity or composition of workers’ tasks resulting from individual-level AI provision.” — The record shows no significant effect on the number of unique email threads replied to, but lacks the estimates for Teams meetings and Word documents, which were omitted from the record.

## Main estimates no claim rests on

- E1_1_T2_OLS: In T1, T1 versus C on O1, for Full sample, at months 4-6 — -1.37** (Table 2, col OLS (SE), row Outlook total session time)
- E1_7_D4: In T1, T1 versus C on O1, for Top 20% by CATE (Elastic Net) — -1.649 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time)
- E1_8_D4: In T1, T1 versus C on O1, for Bottom 20% by CATE (Elastic Net) — -1.177 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time)
- E1_9_D4: In T1, T1 versus C on O1, for Top vs Bottom 20% by CATE (Elastic Net) — 0.532 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time)
- E1_10_D4: In T1, T1 versus C on O1, for Top 20% by CATE (Neural Network) — -1.467 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G 5), row Outlook total session time)
- E1_11_D4: In T1, T1 versus C on O1, for Bottom 20% by CATE (Neural Network) — -1.029 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time)
- E1_12_D4: In T1, T1 versus C on O1, for Top vs Bottom 20% by CATE (Neural Network) — 0.466 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time)
- E2_1_T2_OLS: In T1, T1 versus C on O2, for Full sample, at months 4-6 — -3.56** (Table 2, col OLS (SE), row Outlook sessions)
- E3_1_T2_OLS: In T1, T1 versus C on O3, for Full sample, at months 4-6 — 1.48** (Table 2, col OLS (SE), row Email-free work time)
- E4_1_T2_OLS: In T1, T1 versus C on O4, for Full sample, at months 4-6 — -0.33** (Table 2, col OLS (SE), row Outlook out-of-hours session time)
- E5_1_T2_OLS: In T1, T1 versus C on O5, for Full sample, at months 4-6 — -6.69** (Table 2, col OLS (SE), row Emails read)
- E7_1_T2_OLS: In T1, T1 versus C on O7, for Full sample, at months 4-6 — -0.33 (Table 2, col OLS (SE), row Time to reply from email delivery)
- E8_1_T2_OLS: In T1, T1 versus C on O8, for Full sample, at months 4-6 — 0.10 (Table 2, col OLS (SE), row Teams meeting time)
- E12_1_T2_OLS: In T1, T1 versus C on O12, for Full sample, at months 4-6 — 0.14 (Table 2, col OLS (SE), row Word total session time)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_1_T2_IV | supporting | In T1, T1 versus C on O1, for Full sample, at months 4-6 | -2.03** | A3 |
| E18_1_T2_IV | supporting | In T1, T1 versus C on O18, for Full sample, at months 4-6 | -0.36** | A3 |
| E18_1_T2_OLS | main | In T1, T1 versus C on O18, for Full sample, at months 4-6 | -0.25** | A3 |
| E6_1_T2_OLS | main | In T1, T1 versus C on O6, for Full sample, at months 4-6 | -0.16 | A4 |
| E6_1_T2_IV | supporting | In T1, T1 versus C on O6, for Full sample, at months 4-6 | -0.24 | A4 |
