# The abstract's claims — Shifting Work Patterns with Generative AI (2eef8259dbde)

Two calls run 2026-11-30 23:24 with gemini-3.1-pro-preview, prompt version de773e57b5; 16,108 input and 6,321 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (8,826 characters, ending at heading: 1 Treatment Assignment and Patterns of C), 48 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 0 exact, 1 consistent, 1 partial, 0 none; 5/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | We present evidence from a field experiment across 66 firms and 7,137 knowledge workers. | 66, 7,137 |  |  |  |  |  |
| A2 | method | Workers were randomly selected to access a generative AI tool integrated into applications they already used at work for email, meetings, and writing. |  |  |  |  |  |  |
| A3 | result | In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours. | 80%, two | I30 (p. 2): “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” I34 (p. 2): “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” | est_E2_T2_O1_LATE, est_E35_T2_O18_ITT | partial | 80% (abstract): not printed; two (abstract): exact in est_E2_T2_O1_LATE.text_quote; 2 (I30): exact in est_E2_T2_O1_LATE.text_quote; 17% (I30): exact in est_E2_T2_O1_LATE.text_quote; 0.25 (I34): exact in est_E35_T2_O18_ITT.effect_reported; 9% (I34): exact in est_E35_T2_O18_ITT.text_quote | The record prints the 2-hour LATE reduction in Outlook time (-2.03) and the 0.25-hour ITT reduction in total out-of-hours time (-0.25), but it lacks the 80% adoption rate and does not report the 17% and 9% relative effect sizes. (note: The abstract mentions 80% of treated workers used the tool, but the introduction states over 90% used it at least once and usage stabilized at just under 40%.) |
| A4 | result | Apart from these individual time savings, we do not detect shifts in the quantity or composition of workers’ tasks resulting from individual-level AI provision. |  | I32 (p. 2): “We see clear evidence that workers did some of their existing work tasks more quickly, but do not detect meaningful shifts in workers’ tasks (Autor, 2024) or innovations that reorganize work (Brynjolfsson and Hitt, 2000).” I33 (p. 2): “In particular, treated and control workers replied to the same number of email threads, participated in the same number of Teams meetings, and completed the same number of Word documents.2 While we cannot observe a complete accounting of activities during work, given the occupations of the studied workers and their employment at Office-heavy firms, it would be surprising if they took on major new work responsibilities while leaving no trace of changing behavior in these digital applications.” | est_E11_T2_O6_ITT, est_E12_T2_O6_LATE, est_E17_T2_O9_ITT, est_E18_T2_O9_LATE, est_E31_T2_O16_ITT, est_E32_T2_O16_LATE | consistent |  |  |

## Claims the record does not back in full

- **A3** (partial): “In the second half of the 6-month experiment, the 80% of treated workers who used this tool spent two fewer hours on email each week and reduced their time working outside of regular hours.” — The record prints the 2-hour LATE reduction in Outlook time (-2.03) and the 0.25-hour ITT reduction in total out-of-hours time (-0.25), but it lacks the 80% adoption rate and does not report the 17% and 9% relative effect sizes.

## Main estimates no claim rests on

- est_E1_T2_O1_ITT: In T1, T1 vs C1 on O1, at Months 4-6 — -1.37** (Table 2, col OLS (SE), row Outlook total session time)
- est_E3_T2_O2_ITT: In T1, T1 vs C1 on O2, at Months 4-6 — -3.56** (Table 2, col OLS (SE), row Outlook sessions)
- est_E4_T2_O2_LATE: In T1, T1 vs C1 on O2, for Adopters (LATE), at Months 4-6 — -5.30** (Table 2, col IV (SE), row Outlook sessions)
- est_E5_T2_O3_ITT: In T1, T1 vs C1 on O3, at Months 4-6 — 1.48** (Table 2, col OLS (SE), row Email-free work time)
- est_E6_T2_O3_LATE: In T1, T1 vs C1 on O3, for Adopters (LATE), at Months 4-6 — 2.20** (Table 2, col IV (SE), row Email-free work time)
- est_E7_T2_O4_ITT: In T1, T1 vs C1 on O4, at Months 4-6 — -0.33** (Table 2, col OLS (SE), row Outlook out-of-hours session time)
- est_E8_T2_O4_LATE: In T1, T1 vs C1 on O4, for Adopters (LATE), at Months 4-6 — -0.49** (Table 2, col IV (SE), row Outlook out-of-hours session time)
- est_E9_T2_O5_ITT: In T1, T1 vs C1 on O5, at Months 4-6 — -6.69** (Table 2, col OLS (SE), row Emails read)
- est_E10_T2_O5_LATE: In T1, T1 vs C1 on O5, for Adopters (LATE), at Months 4-6 — -10.02** (Table 2, col IV (SE), row Emails read)
- est_E13_T2_O7_ITT: In T1, T1 vs C1 on O7, at Months 4-6 — -0.33 (Table 2, col OLS (SE), row Time to reply from email delivery)
- est_E14_T2_O7_LATE: In T1, T1 vs C1 on O7, for Adopters (LATE), at Months 4-6 — -0.47 (Table 2, col IV (SE), row Time to reply from email delivery)
- est_E15_T2_O8_ITT: In T1, T1 vs C1 on O8, at Months 4-6 — 0.10 (Table 2, col OLS (SE), row Teams meeting time)
- est_E16_T2_O8_LATE: In T1, T1 vs C1 on O8, for Adopters (LATE), at Months 4-6 — 0.14 (Table 2, col IV (SE), row Teams meeting time)
- est_E19_T2_O10_ITT: In T1, T1 vs C1 on O10, at Months 4-6 — 0.019 (Table 2, col OLS (SE), row Share of mtgs. attended early/late (%))
- est_E20_T2_O10_LATE: In T1, T1 vs C1 on O10, for Adopters (LATE), at Months 4-6 — 0.026 (Table 2, col IV (SE), row Share of mtgs. attended early/late (%))
- est_E21_T2_O11_ITT: In T1, T1 vs C1 on O11, at Months 4-6 — 0.037 (Table 2, col OLS (SE), row Recurring Teams meeting time)
- est_E22_T2_O11_LATE: In T1, T1 vs C1 on O11, for Adopters (LATE), at Months 4-6 — 0.052 (Table 2, col IV (SE), row Recurring Teams meeting time)
- est_E23_T2_O12_ITT: In T1, T1 vs C1 on O12, at Months 4-6 — 0.14 (Table 2, col OLS (SE), row Word total session time)
- est_E24_T2_O12_LATE: In T1, T1 vs C1 on O12, for Adopters (LATE), at Months 4-6 — 0.19 (Table 2, col IV (SE), row Word total session time)
- est_E25_T2_O13_ITT: In T1, T1 vs C1 on O13, at Months 4-6 — -3.98 (Table 2, col OLS (SE), row Avg. document time to complete)
- est_E26_T2_O13_LATE: In T1, T1 vs C1 on O13, for Adopters (LATE), at Months 4-6 — -5.27 (Table 2, col IV (SE), row Avg. document time to complete)
- est_E27_T2_O14_ITT: In T1, T1 vs C1 on O14, at Months 4-6 — -48.03 (Table 2, col OLS (SE), row Avg. collaborative document TTC)
- est_E28_T2_O14_LATE: In T1, T1 vs C1 on O14, for Adopters (LATE), at Months 4-6 — -60.56 (Table 2, col IV (SE), row Avg. collaborative document TTC)
- est_E29_T2_O15_ITT: In T1, T1 vs C1 on O15, at Months 4-6 — 0.16 (Table 2, col OLS (SE), row Avg. non-collaborative document TTC)
- est_E30_T2_O15_LATE: In T1, T1 vs C1 on O15, for Adopters (LATE), at Months 4-6 — 0.22 (Table 2, col IV (SE), row Avg. non-collaborative document TTC)
- est_E33_T2_O17_ITT: In T1, T1 vs C1 on O17, at Months 4-6 — 0.011 (Table 2, col OLS (SE), row Completed collaborative documents)
- est_E34_T2_O17_LATE: In T1, T1 vs C1 on O17, for Adopters (LATE), at Months 4-6 — 0.015 (Table 2, col IV (SE), row Completed collaborative documents)
- est_E36_T2_O18_LATE: In T1, T1 vs C1 on O18, for Adopters (LATE), at Months 4-6 — -0.36** (Table 2, col IV (SE), row Total out-of-hours session time)
- est_E_T3_O1_Direct: In T1, T1 vs C1 on O1, for Close coworker not treated, at Months 4-6 — -1.26** (Table 3, col Direct treatment (SE), row Outlook total session time)
- est_E_T3_O1_Teammate: In T1, T_teammate vs C1 on O1, at Months 4-6 — -0.37 (Table 3, col Teammate treatment (SE), row Outlook total session time)
- est_E_T3_O1_Interaction: In T1, T1 vs C1 on O1, for Close coworker treated vs not treated, at Months 4-6 — -0.29 (Table 3, col Direct× Teammate treatment (SE), row Outlook total session time)
- E_T3_O2_Direct_1: In T1, T1 vs C1 on O2, for Close coworker not treated, at Months 4-6 — -3.32** (Table 3, col Direct treatment (SE), row Outlook sessions)
- E_T3_O2_Teammate_1: In T1, T_teammate vs C1 on O2, at Months 4-6 — -0.54 (Table 3, col Teammate treatment (SE), row Outlook sessions)
- E_T3_O2_Interaction_1: In T1, T1 vs C1 on O2, for Close coworker treated vs not treated, at Months 4-6 — -0.68 (Table 3, col Direct× Teammate treatment (SE), row Outlook sessions)
- E_D2_O19_ITT_1: In T1, T1 vs C1 on O19, at Months 4-6 — -0.019 (Table D.2, col OLS (SE), row Total emails in email threads replied to)
- E_D2_O19_LATE_1: In T1, T1 vs C1 on O19, for Adopters (LATE), at Months 4-6 — -0.027 (Table D.2, col IV (SE), row Total emails in email threads replied to)
- E_D2_O20_ITT_1: In T1, T1 vs C1 on O20, at Months 4-6 — -1.82 (Table D.2, col OLS (SE), row Average email read duration (s))
- E_D2_O20_LATE_1: In T1, T1 vs C1 on O20, for Adopters (LATE), at Months 4-6 — -2.72 (Table D.2, col IV (SE), row Average email read duration (s))
- E_D1_O1_ITT_1: In T1, T1 vs C1 on O1, at All post-period weeks — -1.29 (Table D.1, col All-months OLS (SE), row Outlook total session time)
- E_D1_O1_LATE_1: In T1, T1 vs C1 on O1, for Adopters (LATE), at All post-period weeks — -1.91 (Table D.1, col All-months IV (SE), row Outlook total session time)
- E_D3_O1_Outlook_1: In T1, T_outlook vs C1 on O1, at Months 4-6 — -1.88 (Table D.3, col (1) Outlook Copilot, row Outlook total session time)
- E_D3_O1_Teams_1: In T1, T_teams vs C1 on O1, at Months 4-6 — -0.33 (Table D.3, col (2) Teams Copilot, row Outlook total session time)
- E_D3_O1_Word_1: In T1, T_word vs C1 on O1, at Months 4-6 — -0.18 (Table D.3, col (3) Word Copilot, row Outlook total session time)
- E_D3_O1_Other_1: In T1, T_other vs C1 on O1, at Months 4-6 — -0.16 (Table D.3, col (4) Other Copilot, row Outlook total session time)
- E_D4_O1_EN_Most_1: In T1, T1 vs C1 on O1, for Elastic Net 20% Most, at Months 4-6 — -1.649 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time)
- E_D4_O1_EN_Least_1: In T1, T1 vs C1 on O1, for Elastic Net 20% Least, at Months 4-6 — -1.177 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time)
- E_D4_O1_EN_Diff_1: In T1, T1 vs C1 on O1, for Elastic Net 20% Most vs Least, at Months 4-6 — 0.532 (Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time)
- E_D5_O1_Below_ITT_1: In T1, T1 vs C1 on O1, for Below median coworkers with Copilot, at Months 4-6 — -1.30** (Table D.5, col (3) OLS Below, row Outlook total session time)
- E_D5_O1_Delta_ITT_1: In T1, T1 vs C1 on O1, for Below vs Above median coworkers with Copilot, at Months 4-6 — -0.17 (Table D.5, col (4) OLS ∆(Above), row Outlook total session time)
- E_D5_O1_Below_LATE_1: In T1, T1 vs C1 on O1, for Adopters - Below median coworkers, at Months 4-6 — -1.70** (Table D.5, col (5) IV Below, row Outlook total session time)
- E_Tab1_O28_1: In T1, T1 vs C_none on O28, at Months 4-6 — 0.282 (Table 1, col (1), row Constant)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E2_T2_O1_LATE | main | In T1, T1 vs C1 on O1, for Adopters (LATE), at Months 4-6 | -2.03** | A3 |
| est_E35_T2_O18_ITT | main | In T1, T1 vs C1 on O18, at Months 4-6 | -0.25** | A3 |
| est_E11_T2_O6_ITT | main | In T1, T1 vs C1 on O6, at Months 4-6 | -0.16 | A4 |
| est_E12_T2_O6_LATE | main | In T1, T1 vs C1 on O6, for Adopters (LATE), at Months 4-6 | -0.24 | A4 |
| est_E17_T2_O9_ITT | main | In T1, T1 vs C1 on O9, at Months 4-6 | 0.24 | A4 |
| est_E18_T2_O9_LATE | main | In T1, T1 vs C1 on O9, for Adopters (LATE), at Months 4-6 | 0.34 | A4 |
| est_E31_T2_O16_ITT | main | In T1, T1 vs C1 on O16, at Months 4-6 | 0.029 | A4 |
| est_E32_T2_O16_LATE | main | In T1, T1 vs C1 on O16, for Adopters (LATE), at Months 4-6 | 0.039 | A4 |
