# The abstract's claims — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Two calls run 2026-11-17 12:27 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,745 input and 8,778 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (4,204 characters, ending at heading: 2 Related Work), 22 sentences.

11 sentences, 5 results: 1 with a number, 4 without (0 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 4 consistent, 1 partial, 0 none; 2/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI coding agents such as GitHub Copilot and Claude Code are increasingly contributing pull requests (PRs) autonomously across large-scale software repositories. |  |  |  |  |  |  |
| A2 | background | While prior research has primarily investigated the quality and acceptance of agent-generated artifacts, less is known about how sustained exposure to AI agents influences developers’ own practices. |  |  |  |  |  |  |
| A3 | background | Drawing on automation complacency theory, we investigate whether agent adoption is associated with changes in coding effort, testing discipline, and code review behavior. |  |  |  |  |  |  |
| A4 | method | We conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and analyze behavioral changes before and after agent adoption across 11 metrics. | 669, 103, 11 |  |  |  |  |  |
| A5 | method | To distinguish agent-associated effects from broader ecosystem trends, we complement within-subject analyses with a difference-in-differences (DiD) design using 228 control developers from repositories without agent activity. | 228 |  |  |  |  |  |
| A6 | result | We find one large agent-associated effect: a 76.8% increase in PR description length (r = 0.561), alongside consistent but smaller improvements in testing discipline across all three testing measures. | 76.8%, 0.561 | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_4_1_text1, est_5_3_tbl3, est_6_3_tbl3, est_7_3_tbl3 | partial | 76.8% (abstract): exact in est_4_1_text1.effect_reported; 0.561 (abstract): exact in est_4_1_text1.quote | The record contains the 76.8% increase in PR description length, but it lacks the correlation coefficient r = 0.561. ⚑ every stated number printed, but not called exact |
| A7 | result | Coding effort remains stable. |  | I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_1_3_tbl2, est_2_3_tbl2, est_3_3_tbl2 | consistent |  |  |
| A8 | result | Although review behavior changes noticeably – reviews become faster, less detailed, and more permissive – these patterns are also observed in control repositories and therefore appear to reflect broader ecosystem trends rather than agent adoption. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” | est_8_1_tbl4, est_8_3_tbl4, est_9_1_tbl4, est_9_3_tbl4, est_10_1_tbl4, est_10_3_tbl4, est_11_1_tbl4, est_11_3_tbl4 | consistent |  |  |
| A9 | result | Overall, we find no evidence that developers reduce productive effort when working with AI agents. |  | I18 (p. 2): “Our findings reveal selective behavioral adaptation rather than broad behavioral degradation.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_1_3_tbl2, est_2_3_tbl2, est_3_3_tbl2 | consistent |  |  |
| A10 | result | Instead, developers increase documentation and testing activity, while apparent declines in review thoroughness are better explained by wider changes in software development practice. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_4_3_tbl2, est_5_3_tbl3, est_6_3_tbl3, est_7_3_tbl3, est_8_3_tbl4, est_9_3_tbl4, est_10_3_tbl4, est_11_3_tbl4 | consistent |  |  |
| A11 | implication | These findings not only clarify how developers adapt to AI coding agents but also demonstrate how comparative causal designs help distinguish agent-associated behavioral changes from broader ecosystem trends. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “We find one large agent-associated effect: a 76.8% increase in PR description length (r = 0.561), alongside consistent but smaller improvements in testing discipline across all three testing measures.” — The record contains the 76.8% increase in PR description length, but it lacks the correlation coefficient r = 0.561.

## Main estimates no claim rests on

- est_1_1_tbl2: In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Size, for full sample — +0.0 (Table 2, col T reat. ∆, row PR Size)
- est_1_2_tbl2: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on PR Size, for full sample — −10.5 (Table 2, col Ctrl. ∆, row PR Size)
- est_2_1_tbl2: In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Files Changed, for full sample — +0.0 (Table 2, col T reat. ∆, row Files Changed)
- est_2_2_tbl2: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Files Changed, for full sample — +0.0 (Table 2, col Ctrl. ∆, row Files Changed)
- est_3_1_tbl2: In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Commits per PR, for full sample — +0.0 (Table 2, col T reat. ∆, row Commits/PR)
- est_3_2_tbl2: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Commits per PR, for full sample — +0.0 (Table 2, col Ctrl. ∆, row Commits/PR)
- est_4_2_tbl2: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on PR Description Length, for full sample — +0.0 (Table 2, col Ctrl. ∆, row PR Description)
- est_4_4_text: In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for Low-exposure — +67.5% (text)
- est_4_5_text: In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for High-exposure — +107.4% (text)
- est_4_6_text: In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for High-exposure vs Low-exposure — +39.8 (text)
- est_5_1_tbl3: In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Test File Ratio, for full sample — 0.0 (Table 3, col T reat. ∆, row Test File Ratio)
- est_5_2_tbl3: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Test File Ratio, for full sample — 0.0 (Table 3, col Ctrl. ∆, row Test File Ratio)
- est_6_2_tbl3: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Co-change Rate, for full sample — 0.0 (Table 3, col Ctrl. ∆, row Co-change Rate)
- est_7_2_tbl3: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Production-Conditioned Co-change Rate, for full sample — 0.0 (Table 3, col Ctrl. ∆, row Prod. Co-change)
- est_8_2_tbl4: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Inline Review Comments, for full sample — +0.00 (Table 4, col Ctrl. ∆, row Inline Comments)
- est_9_2_tbl4: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Review Turnaround Time, for full sample — −0.05 (Table 4, col Ctrl. ∆, row Turnaround (h))
- est_10_2_tbl4: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Changes Requested, for full sample — +0.00 (Table 4, col Ctrl. ∆, row Changes Req’d)
- est_11_2_tbl4: In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Approval Rate, for full sample — +0.00 (Table 4, col Ctrl. ∆, row Approval Rate)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_4_1_text1 | robustness | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description L | +76.8% | A6 |
| est_5_3_tbl3 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Test File Ratio,  | 0.0 | A6, A10 |
| est_6_3_tbl3 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Co-change Rate, f | 0.0 | A6, A10 |
| est_7_3_tbl3 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Production-Condit | 0.0 | A6, A10 |
| est_1_3_tbl2 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on PR Size, for full | +10.5 | A7, A9 |
| est_2_3_tbl2 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Files Changed, fo | +0.0 | A7, A9 |
| est_3_3_tbl2 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Commits per PR, f | +0.0 | A7, A9 |
| est_8_1_tbl4 | supporting | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Inline Review Co | −1.00 | A8 |
| est_8_3_tbl4 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Inline Review Com | −1.00 | A8, A10 |
| est_9_1_tbl4 | supporting | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Review Turnaroun | −1.59 | A8 |
| est_9_3_tbl4 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Review Turnaround | −1.54 | A8, A10 |
| est_10_1_tbl4 | supporting | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Changes Requeste | +0.00 | A8 |
| est_10_3_tbl4 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Changes Requested | +0.00 | A8, A10 |
| est_11_1_tbl4 | supporting | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Approval Rate, f | +0.05 | A8 |
| est_11_3_tbl4 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Approval Rate, fo | +0.05 | A8, A10 |
| est_4_3_tbl2 | main | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on PR Description Le | +121.5 | A10 |
