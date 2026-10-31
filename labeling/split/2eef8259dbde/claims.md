# The abstract's claims — Shifting Work Patterns with Generative AI (2eef8259dbde)

Two calls run 2026-10-31 03:06 with gemini-3.1-pro-preview, prompt version de773e57b5; 16,068 input and 6,190 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (8,826 characters, ending at heading: 1 Treatment Assignment and Patterns of C), 48 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 5/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We present evidence from a field experiment across 66 firms and 7,137 knowledge workers. | 66, 7,137 |  |  |  |  |  |
| A2 | method | Workers were randomly selected to access a generative AI tool integrated into applications they already used at work for email, meetings, and writing. |  |  |  |  |  |  |
| A3 | result | In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours. | 80%, two | I30 (p. 2): “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” I34 (p. 2): “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” | est_e_o1_t2_iv, est_e_o18_t2_ols | partial | 80% (abstract): not printed; two (abstract): exact in est_e_o1_t2_iv.text_quote; 2 (I30): exact in est_e_o1_t2_iv.text_quote; 17% (I30): exact in est_e_o1_t2_iv.text_quote; 0.25 (I34): exact in est_e_o18_t2_ols.effect_reported; 9% (I34): exact in est_e_o18_t2_ols.text_quote | The record prints the 2-hour reduction in email time (Outlook) and the 0.25-hour reduction in total out-of-hours time, but lacks the 80% usage rate among treated workers. (note: The abstract mentions 80% of treated workers used the tool, but the introduction states over 90% used it at least once and usage stabilized at just under 40%.) |
| A4 | result | Apart from these individual time savings, we do not detect shifts in the quantity or composition of workers’ tasks resulting from individual-level AI provision. |  | I32 (p. 2): “We see clear evidence that workers did some of their existing work tasks more quickly, but do not detect meaningful shifts in workers’ tasks (Autor, 2024) or innovations that reorganize work (Brynjolfsson and Hitt, 2000).” I33 (p. 2): “In particular, treated and control workers replied to the same number of email threads, participated in the same number of Teams meetings, and completed the same number of Word documents.2 While we cannot observe a complete accounting of activities during work, given the occupations of the studied workers and their employment at Office-heavy firms, it would be surprising if they took on major new work responsibilities while leaving no trace of changing behavior in these digital applications.” | est_e_o6_t2_ols, est_e_o6_t2_iv, est_e_o9_t2_ols, est_e_o9_t2_iv, est_e_o16_t2_ols, est_e_o16_t2_iv | consistent |  |  |

## Claims the record does not back in full

- **A3** (partial): “In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours.” — The record prints the 2-hour reduction in email time (Outlook) and the 0.25-hour reduction in total out-of-hours time, but lacks the 80% usage rate among treated workers.

## Main estimates no claim rests on

- est_e_o1_t2_ols: In t1, t versus c on o1, for Full sample, at Months 4-6 — -1.37** (Table 2, col OLS (SE), row Outlook total session time)
- est_e_o2_t2_ols: In t1, t versus c on o2, for Full sample, at Months 4-6 — -3.56** (Table 2, col OLS (SE), row Outlook sessions)
- est_e_o3_t2_ols: In t1, t versus c on o3, for Full sample, at Months 4-6 — 1.48** (Table 2, col OLS (SE), row Email-free work time)
- est_e_o4_t2_ols: In t1, t versus c on o4, for Full sample, at Months 4-6 — -0.33** (Table 2, col OLS (SE), row Outlook out-of-hours session time)
- est_e_o5_t2_ols: In t1, t versus c on o5, for Full sample, at Months 4-6 — -6.69** (Table 2, col OLS (SE), row Emails read)
- est_e_o7_t2_ols: In t1, t versus c on o7, for Full sample, at Months 4-6 — -0.33 (Table 2, col OLS (SE), row Time to reply from email delivery)
- est_e_o8_t2_ols: In t1, t versus c on o8, for Full sample, at Months 4-6 — 0.10 (Table 2, col OLS (SE), row Teams meeting time)
- est_e_o10_t2_ols: In t1, t versus c on o10, for Full sample, at Months 4-6 — 0.019 (Table 2, col OLS (SE), row Share of mtgs. attended early/late (%))
- est_e_o11_t2_ols: In t1, t versus c on o11, for Full sample, at Months 4-6 — 0.037 (Table 2, col OLS (SE), row Recurring Teams meeting time)
- est_e_o12_t2_ols: In t1, t versus c on o12, for Full sample, at Months 4-6 — 0.14 (Table 2, col OLS (SE), row Word total session time)
- est_e_o13_t2_ols: In t1, t versus c on o13, for Full sample, at Months 4-6 — -3.98 (Table 2, col OLS (SE), row Avg. document time to complete)
- est_e_o14_t2_ols: In t1, t versus c on o14, for Full sample, at Months 4-6 — -48.03 (Table 2, col OLS (SE), row Avg. collaborative document TTC)
- est_e_o15_t2_ols: In t1, t versus c on o15, for Full sample, at Months 4-6 — 0.16 (Table 2, col OLS (SE), row Avg. non-collaborative document TTC)
- est_e_o17_t2_ols: In t1, t versus c on o17, for Full sample, at Months 4-6 — 0.011 (Table 2, col OLS (SE), row Completed collaborative documents)
- est_e_o1_t3_dir: In t1, t versus c on o1, for Full sample, at Months 4-6 — -1.26** (Table 3, col Direct treatment (SE), row Outlook total session time)
- est_e_o1_t3_team: In t1, t versus c on o1, for Full sample, at Months 4-6 — -0.37 (Table 3, col Teammate treatment (SE), row Outlook total session time)
- est_e_o1_t3_int: In t1, t versus c on o1, for Full sample, at Months 4-6 — -0.29 (Table 3, col Direct× Teammate treatment (SE), row Outlook total session time)
- est_e_o2_t3_dir: In t1, t versus c on o2, for Full sample, at Months 4-6 — -3.32** (Table 3, col Direct treatment (SE), row Outlook sessions)
- est_e_o2_t3_team: In t1, t versus c on o2, for Full sample, at Months 4-6 — -0.54 (Table 3, col Teammate treatment (SE), row Outlook sessions)
- est_e_o2_t3_int: In t1, t versus c on o2, for Full sample, at Months 4-6 — -0.68 (Table 3, col Direct× Teammate treatment (SE), row Outlook sessions)
- est_e_o3_t3_dir: In t1, t versus c on o3, for Full sample, at Months 4-6 — 1.38** (Table 3, col Direct treatment (SE), row Email-free work time)
- est_e_o3_t3_team: In t1, t versus c on o3, for Full sample, at Months 4-6 — 0.41 (Table 3, col Teammate treatment (SE), row Email-free work time)
- est_e_o3_t3_int: In t1, t versus c on o3, for Full sample, at Months 4-6 — 0.28 (Table 3, col Direct× Teammate treatment (SE), row Email-free work time)
- est_e_o19_td2_ols: In t1, t versus c on o19, for Full sample, at Months 4-6 — -0.019 (Table D.2, col OLS (SE), row Total emails in email threads replied to)
- est_e_o20_td2_ols: In t1, t versus c on o20, for Full sample, at Months 4-6 — -1.82 (Table D.2, col OLS (SE), row Average email read duration (s))
- est_e_o21_td2_ols: In t1, t versus c on o21, for Full sample, at Months 4-6 — 0.11 (Table D.2, col OLS (SE), row Total recurring meetings)
- est_e_o22_td2_ols: In t1, t versus c on o22, for Full sample, at Months 4-6 — 0.061* (Table D.2, col OLS (SE), row Big, short meetings)
- est_e_o23_td2_ols: In t1, t versus c on o23, for Full sample, at Months 4-6 — 0.024 (Table D.2, col OLS (SE), row Big, long meetings)
- est_e_o24_td2_ols: In t1, t versus c on o24, for Full sample, at Months 4-6 — 0.13 (Table D.2, col OLS (SE), row Small, short meetings)
- est_e_o25_td2_ols: In t1, t versus c on o25, for Full sample, at Months 4-6 — 0.0011 (Table D.2, col OLS (SE), row Small, long meetings)
- est_e_o26_td2_ols: In t1, t versus c on o26, for Full sample, at Months 4-6 — 0.0087 (Table D.2, col OLS (SE), row Teams out-of-hours meeting time)
- est_e_o27_td2_ols: In t1, t versus c on o27, for Full sample, at Months 4-6 — 0.037 (Table D.2, col OLS (SE), row Word out-of-hours session time)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_e_o1_t2_iv | supporting | In t1, t versus c on o1, for Full sample, at Months 4-6 | -2.03** | A3 |
| est_e_o18_t2_ols | main | In t1, t versus c on o18, for Full sample, at Months 4-6 | -0.25** | A3 |
| est_e_o6_t2_ols | main | In t1, t versus c on o6, for Full sample, at Months 4-6 | -0.16 | A4 |
| est_e_o6_t2_iv | supporting | In t1, t versus c on o6, for Full sample, at Months 4-6 | -0.24 | A4 |
| est_e_o9_t2_ols | main | In t1, t versus c on o9, for Full sample, at Months 4-6 | 0.24 | A4 |
| est_e_o9_t2_iv | supporting | In t1, t versus c on o9, for Full sample, at Months 4-6 | 0.34 | A4 |
| est_e_o16_t2_ols | main | In t1, t versus c on o16, for Full sample, at Months 4-6 | 0.029 | A4 |
| est_e_o16_t2_iv | supporting | In t1, t versus c on o16, for Full sample, at Months 4-6 | 0.039 | A4 |
