# The abstract's claims — The Heterogeneous Productivity Effects of Generative AI (6e50e8745e1b)

Two calls run 2026-11-30 23:26 with gemini-3.1-pro-preview, prompt version de773e57b5; 15,244 input and 4,553 output tokens, about $0.09. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–7 (14,630 characters, ending at heading: 3 Data), 74 sentences.

3 sentences, 1 results: 0 with a number, 1 without (0 given one by the introduction); 1 restated in the introduction. Against the record: 0 exact, 0 consistent, 1 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | other | We analyse the individual productivity effects of Italy’s ban on ChatGPT, a generative pretrained transformer chatbot. |  |  |  |  |  |  |
| A2 | method | We compile data on the daily coding output quantity and quality of over 36,000 GitHub users in Italy and other European countries and combine these data with the sudden announcement of the ban in a difference-in-differences framework. | 36,000 |  |  |  |  |  |
| A3 | result | Among the affected users in Italy, we find a short-term increase in output quantity and quality for less experienced users and a decrease in productivity on more routine tasks for experienced users. |  | I29 (p. 4): “We find that the ban had no systematic effect on the overall output of more experienced developers and only some small negative effects on their output for more routine tasks (resolving issues and debugging).” I30 (p. 4): “However, among less experienced users, the short-term lack of access to ChatGPT increased both the amount of output and its quality.” | E_T1_O1_less_1, E_T1_O1_exp_1 | partial |  | The record shows an increase in output quantity for less experienced users and no significant effect on overall output for experienced users, but it lacks estimates for output quality for less experienced users and for productivity on routine tasks (such as closing issues) for experienced users. |

## Claims the record does not back in full

- **A3** (partial): “Among the affected users in Italy, we find a short-term increase in output quantity and quality for less experienced users and a decrease in productivity on more routine tasks for experienced users.” — The record shows an increase in output quantity for less experienced users and no significant effect on overall output for experienced users, but it lacks estimates for output quality for less experienced users and for productivity on routine tasks (such as closing issues) for experienced users.

## Main estimates no claim rests on

- E_T1_O1_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for full sample — 0.0062 (Table 1, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post)
- E_T1_O2_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Output (Shen, 2023), for full sample — 0.0102 (Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post)
- E_T1_O3_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Output (Holub & Thies, 2023), for full sample — 0.0090 (Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post)
- E_T1_O4_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Issue closed, for full sample — -0.0045** (Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post)
- E_T1_O5_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on PR merge ratio, for full sample — 0.0045 (Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post)
- E_T1_O6_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on PR opened, for full sample — 0.0000 (Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post)
- E_T1_O7_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Avg. lines added per opened PR, for full sample — -0.0039 (Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post)
- E_T1_O8_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Avg. lines added per merged PR, for full sample — 0.0220 (Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post)
- E_T1_O9_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Easy issue closed, for full sample — -0.0004 (Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post)
- E_T1_O10_full_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Interactive Activity, for full sample — 0.0006 (Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post)
- E_T1_O1_pkg_1: In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Pkg. contributor — 0.0181 (Table 1, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post)
- E_T2_O1_full_1: In Task_2, Access to ChatGPT versus ChatGPT ban on Output, for full sample — -0.0010 (Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 239,912) Treated ×Post)
- E_T3_O1_exp_1: In Task_3, Access to ChatGPT versus ChatGPT ban on Output, for Experienced — -0.0069** (Table D.3, col (1) Output, row Experienced (N = 20,728) Treated×Post)
- E_T4_vpn_1: In Task_4, Access to ChatGPT versus ChatGPT ban on VPN searches, for full sample — 20.6 (text)
- E_T4_tor_1: In Task_4, Access to ChatGPT versus ChatGPT ban on TOR bridge users, for full sample — 9.4 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E_T1_O1_less_1 | main | In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Less experienced | 0.0193* | A3 |
| E_T1_O1_exp_1 | main | In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Experienced | -0.0079 | A3 |
