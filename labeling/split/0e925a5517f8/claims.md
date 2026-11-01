# The abstract's claims — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Two calls run 2026-11-01 08:39 with gemini-3.1-pro-preview, prompt version de773e57b5; 8,123 input and 6,993 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (4,204 characters, ending at heading: 2 Related Work), 22 sentences.

11 sentences, 5 results: 1 with a number, 4 without (0 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 4 consistent, 1 partial, 0 none; 2/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI coding agents such as GitHub Copilot and Claude Code are increasingly contributing pull requests (PRs) autonomously across large-scale software repositories. |  |  |  |  |  |  |
| A2 | background | While prior research has primarily investigated the quality and acceptance of agent-generated artifacts, less is known about how sustained exposure to AI agents influences developers’ own practices. |  |  |  |  |  |  |
| A3 | background | Drawing on automation complacency theory, we investigate whether agent adoption is associated with changes in coding effort, testing discipline, and code review behavior. |  |  |  |  |  |  |
| A4 | method | We conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and analyze behavioral changes before and after agent adoption across 11 metrics. | 669, 103, 11 |  |  |  |  |  |
| A5 | method | To distinguish agent-associated effects from broader ecosystem trends, we complement within-subject analyses with a difference-in-differences (DiD) design using 228 control developers from repositories without agent activity. | 228 |  |  |  |  |  |
| A6 | result | We find one large agent-associated effect: a 76.8% increase in PR description length (r = 0.561), alongside consistent but smaller improvements in testing discipline across all three testing measures. | 76.8%, 0.561 | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_7_main, est_8_main, est_10_main, est_11_main, est_12_main, est_13_main, est_14_main, est_15_main | partial | 76.8% (abstract): exact in est_7_main.text_quote; 0.561 (abstract): exact in est_7_main.effect_reported | The record prints the correlation 0.561 in est_7_main, but does not print the 76.8% increase, which must be computed from the means in est_7_main. ⚑ every stated number printed, but not called exact |
| A7 | result | Coding effort remains stable. |  | I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_2_main, est_4_main, est_6_main | consistent |  |  |
| A8 | result | Although review behavior changes noticeably – reviews become faster, less detailed, and more permissive – these patterns are also observed in control repositories and therefore appear to reflect broader ecosystem trends rather than agent adoption. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” | est_16_main, est_17_main, est_18_main, est_19_main, est_20_main, est_21_main, est_22_main, est_23_main | consistent |  |  |
| A9 | result | Overall, we find no evidence that developers reduce productive effort when working with AI agents. |  | I18 (p. 2): “Our findings reveal selective behavioral adaptation rather than broad behavioral degradation.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_2_main, est_4_main, est_6_main | consistent |  |  |
| A10 | result | Instead, developers increase documentation and testing activity, while apparent declines in review thoroughness are better explained by wider changes in software development practice. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_7_main, est_8_main, est_10_main, est_11_main, est_12_main, est_13_main, est_14_main, est_15_main, est_16_main, est_17_main, est_20_main, est_21_main | consistent |  |  |
| A11 | implication | These findings not only clarify how developers adapt to AI coding agents but also demonstrate how comparative causal designs help distinguish agent-associated behavioral changes from broader ecosystem trends. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “We find one large agent-associated effect: a 76.8% increase in PR description length (r = 0.561), alongside consistent but smaller improvements in testing discipline across all three testing measures.” — The record prints the correlation 0.561 in est_7_main, but does not print the 76.8% increase, which must be computed from the means in est_7_main.

## Main estimates no claim rests on

- est_1_main: In Software development on GitHub, Post-adoption period versus Pre-adoption period on PR Size, for full sample. — 0.011 (Table 5, col r, row PR Size)
- est_3_main: In Software development on GitHub, Post-adoption period versus Pre-adoption period on Files Changed, for full sample. — 0.154 (Table 5, col r, row Files Changed)
- est_5_main: In Software development on GitHub, Post-adoption period versus Pre-adoption period on Commits per PR, for full sample. — 0.121 (Table 5, col r, row Commits/PR)
- est_9_main: In Software development on GitHub, High AI agent exposure versus Low AI agent exposure on PR Description Length, for full sample. — +39.8 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_7_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on PR Description Length, for full sa | 0.561 | A6, A10 |
| est_8_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on PR Description Length, for f | +121.5 | A6, A10 |
| est_10_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Test File Ratio, for full sample. | 0.203 | A6, A10 |
| est_11_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Test File Ratio, for full sa | 0.0 | A6, A10 |
| est_12_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Co-change Rate, for full sample. | 0.144 | A6, A10 |
| est_13_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Co-change Rate, for full sam | 0.0 | A6, A10 |
| est_14_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Production-Conditioned Co-change R | 0.137 | A6, A10 |
| est_15_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Production-Conditioned Co-ch | 0.0 | A6, A10 |
| est_2_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on PR Size, for full sample. | +10.5 | A7, A9 |
| est_4_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Files Changed, for full samp | +0.0 | A7, A9 |
| est_6_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Commits per PR, for full sam | +0.0 | A7, A9 |
| est_16_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Inline Review Comments, for full s | 0.244 | A8, A10 |
| est_17_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Inline Review Comments, for  | −1.00 | A8, A10 |
| est_18_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Review Turnaround Time, for full s | 0.192 | A8 |
| est_19_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Review Turnaround Time, for  | −1.54 | A8 |
| est_20_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Changes Requested Ratio, for full  | 0.259 | A8, A10 |
| est_21_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Changes Requested Ratio, for | +0.00 | A8, A10 |
| est_22_main | main | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Approval Rate, for full sample. | 0.411 | A8 |
| est_23_main | main | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Approval Rate, for full samp | +0.05 | A8 |
