# The abstract's claims — Early Impacts of M365 Copilot (38096ac1ca7b)

Two calls run 2026-11-30 23:25 with gemini-3.1-pro-preview, prompt version de773e57b5; 10,711 input and 5,054 output tokens, about $0.08. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (8,165 characters, ending at heading: 2 Experiment Design and Implementation), 44 sentences.

4 sentences, 2 results: 2 with a number, 0 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 0 exact, 0 consistent, 1 partial, 1 none; 5/7 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Advances in generative AI have rapidly expanded the potential of computers to perform or assist in a wide array of tasks traditionally performed by humans. |  |  |  |  |  |  |
| A2 | method | We analyze a large, real-world randomized experiment of over 6,000 workers at 56 firms to present some of the earliest evidence on how these technologies are changing the way knowledge workers do their jobs. | 6,000, 56 |  |  |  |  |  |
| A3 | result | We find substantial time savings on common core tasks across a wide range of industries and occupations: workers who make use of this technology spent half an hour less reading email each week and completed documents 12% faster. | half an hour, 12% | I18 (p. 2): “Over this wide range of workers, we find consistent evidence that Copilot helped workers complete some core tasks in less time.” I21 (p. 2): “Treated workers who used Copilot at least once a week reduced their weekly time reading emails by half an hour (18%).” I23 (p. 2): “We find even larger time savings in document creation.” I25 (p. 2): “When they are the primary editor on a document, they complete it half a day faster on average, for those who used Copilot regularly, the effect was almost a whole day.” I26 (p. 2): “(The average document takes 7 days to complete).” | E12_main, E32_main | partial | half (abstract): exact in E12_main.text_quote; 12% (abstract): rounded in E12_main.quote; 18% (I21): exact in E12_main.text_quote; half (I21): exact in E12_main.text_quote; half (I25): exact in E12_main.text_quote; 7 (I26): not printed | The numbers stated in the claim ('half an hour' and '12%') are rounded or computed from the estimates in the record (a reduction of 31.16 minutes in E12_main, and a reduction of 0.933 days against a reference mean of 7.505 days in E32_main, which is approximately 12.4%), rather than printed exactly as such. (note: The abstract states that documents were completed '12% faster', whereas the introduction states the effect as 'almost a whole day' faster on an average completion time of '7 days'.) |
| A4 | result | Despite the newness of the technology, nearly 40% of workers who were given access to the tool used it regularly in their work throughout the 6-month study. | 40% |  |  | none | 40% (abstract): not printed | The record does not contain an outcome or estimate for the adoption or take-up rate of the tool (the 40% of workers who used it regularly). (note: The introduction does not restate the 40% regular usage finding.) |

## Claims the record does not back in full

- **A3** (partial): “We find substantial time savings on common core tasks across a wide range of industries and occupations: workers who make use of this technology spent half an hour less reading email each week and completed documents 12% faster.” — The numbers stated in the claim ('half an hour' and '12%') are rounded or computed from the estimates in the record (a reduction of 31.16 minutes in E12_main, and a reduction of 0.933 days against a reference mean of 7.505 days in E32_main, which is approximately 12.4%), rather than printed exactly as such.
- **A4** (none): “Despite the newness of the technology, nearly 40% of workers who were given access to the tool used it regularly in their work throughout the 6-month study.” — The record does not contain an outcome or estimate for the adoption or take-up rate of the tool (the 40% of workers who used it regularly).

## Main estimates no claim rests on

- E1_main: In T1, T1 versus C on O1, for full sample — -9.31** (Table II, col Copilot License Effect (SE), row Messages Read)
- E2_main: In T1, T2 versus C on O1, for full sample — -23.58** (Table II, col Copilot Users (SE), row Messages Read)
- E3_main: In T1, T1 versus C on O2, for full sample — -0.03** (Table II, col Copilot License Effect (SE), row Reply Conversation Length)
- E4_main: In T1, T2 versus C on O2, for full sample — -0.07* (Table II, col Copilot Users (SE), row Reply Conversation Length)
- E5_main: In T1, T1 versus C on O3, for full sample — -0.23* (Table II, col Copilot License Effect (SE), row Reply Conversation Count)
- E6_main: In T1, T2 versus C on O3, for full sample — -0.56* (Table II, col Copilot Users (SE), row Reply Conversation Count)
- E7_main: In T1, T1 versus C on O4, for full sample — -0.04** (Table II, col Copilot License Effect (SE), row Read Duration (min))
- E8_main: In T1, T2 versus C on O4, for full sample — -0.10** (Table II, col Copilot Users (SE), row Read Duration (min))
- E9_main: In T1, T1 versus C on O5, for full sample — -0.06** (Table II, col Copilot License Effect (SE), row log(Read Duration))
- E10_main: In T1, T2 versus C on O5, for full sample — -0.15** (Table II, col Copilot Users (SE), row log(Read Duration))
- E11_main: In T1, T1 versus C on O6, for full sample — -12.30** (Table II, col Copilot License Effect (SE), row Total Read Duration (min))
- E13_main: In T1, T1 versus C on O7, for full sample — -18.37** (Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min))
- E14_main: In T1, T2 versus C on O7, for full sample — -46.35** (Table II, col Copilot Users (SE), row Time to Reply from Read Start Time (min))
- E15_main: In T1, T1 versus C on O1, for Individual Contributor (IC) — -5.02* (Table III, col Copilot License Effect (SE) IC, row Messages Read)
- E16_main: In T1, T1 versus C on O5, for Individual Contributor (IC) — -0.05** (Table III, col Copilot License Effect (SE) IC, row log(Read Duration))
- E17_main: In T1, T1 versus C on O6, for Individual Contributor (IC) — -7.91 (Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min))
- E18_main: In T1, T1 versus C on O7, for Individual Contributor (IC) — -44.40** (Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min))
- E19_main: In T1, T1 versus C on O1, for Manager (Mgr) — -10.36** (Table III, col Copilot License Effect (SE) Mgr, row Messages Read)
- E20_main: In T1, T1 versus C on O5, for Manager (Mgr) — -0.03 (Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration))
- E21_main: In T1, T1 versus C on O6, for Manager (Mgr) — -4.73 (Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min))
- E22_main: In T1, T1 versus C on O7, for Manager (Mgr) — 6.13 (Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min))
- E23_main: In T1, T1 versus C on O8, for full sample — 0.069* (Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited)
- E24_main: In T1, T2 versus C on O8, for full sample — 0.166* (Table IV, col Copilot Users (SE), row Wrd, Exl, Ppt Files Edited)
- E25_main: In T1, T1 versus C on O9, for full sample — 0.020* (Table IV, col Copilot License Effect (SE), row Word Docs Created)
- E26_main: In T1, T2 versus C on O9, for full sample — 0.495* (Table IV, col Copilot Users (SE), row Word Docs Created)
- E27_main: In T1, T1 versus C on O10, for full sample — 0.023** (Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs)
- E28_main: In T1, T2 versus C on O10, for full sample — 0.056** (Table IV, col Copilot Users (SE), row Primary Editor Word Docs)
- E29_main: In T1, T1 versus C on O11, for full sample — 0.031** (Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs)
- E30_main: In T1, T2 versus C on O11, for full sample — 0.075** (Table IV, col Copilot Users (SE), row Read Other’s Word Docs)
- E31_main: In T1, T1 versus C on O12, for full sample — -0.477** (Table IV, col Copilot License Effect (SE), row Time to Complete (days))
- E33_main: In T1, T1 versus C on O13, for full sample — 0.012 (Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk)
- E34_main: In T1, T2 versus C on O13, for full sample — 0.029 (Table IV, col Copilot Users (SE), row Completed Word Docs in ≤ 1 wk)
- E35_main: In T1, T1 versus C on O14, for full sample — -0.0002 (Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk)
- E36_main: In T1, T2 versus C on O14, for full sample — -0.0005 (Table IV, col Copilot Users (SE), row Completed Word Docs in > 1 wk)
- E37_main: In T1, T1 versus C on O15, for full sample — 2.38 (Table V, col Copilot License Effect (SE), row Total Session Duration Minutes)
- E38_main: In T1, T2 versus C on O15, for full sample — 5.78 (Table V, col Copilot Users (SE), row Total Session Duration Minutes)
- E39_main: In T1, T1 versus C on O16, for full sample — 0.11 (Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended)
- E40_main: In T1, T2 versus C on O16, for full sample — 0.26 (Table V, col Copilot Users (SE), row Total Scheduled Meetings Attended)
- E41_main: In T1, T1 versus C on O17, for full sample — 0.05** (Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late)
- E42_main: In T1, T2 versus C on O17, for full sample — 0.12** (Table V, col Copilot Users (SE), row Joined Scheduled Meeting 5 Min Late)
- E43_main: In T1, T1 versus C on O18, for full sample — 0.04** (Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early)
- E44_main: In T1, T2 versus C on O18, for full sample — 0.11** (Table V, col Copilot Users (SE), row Left Scheduled Meeting 10 Min Early)
- E45_main: In T1, T1 versus C on O15, for Positive Firms — 26.52** (Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms)
- E46_main: In T1, T1 versus C on O15, for Negative Firms — -25.19** (Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E12_main | main | In T1, T2 versus C on O6, for full sample | -31.16** | A3 |
| E32_main | main | In T1, T2 versus C on O12, for full sample | -0.933** | A3 |
