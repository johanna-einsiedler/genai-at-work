# The abstract's claims — Does Working with AI Agents Change How Developers Code, Test, and Review? (nda42173426e)

Two calls run 2026-12-03 16:03 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,344 input and 8,415 output tokens, about $0.12. The abstract from the pool (not found in the PDF); the introduction pp. 1–2 (4,062 characters, ending at heading: 2 Related Work), 22 sentences.

11 sentences, 5 results: 1 with a number, 4 without (0 given one by the introduction); 5 restated in the introduction. Against the record: 0 exact, 4 consistent, 1 partial, 0 none; 2/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI coding agents such as GitHub Copilot and Claude Code are increasingly contributing pull requests (PRs) autonomously across large-scale software repositories. |  |  |  |  |  |  |
| A2 | background | While prior research has primarily investigated the quality and acceptance of agent-generated artifacts, less is known about how sustained exposure to AI agents influences developers' own practices. |  |  |  |  |  |  |
| A3 | background | Drawing on automation complacency theory, we investigate whether agent adoption is associated with changes in coding effort, testing discipline, and code review behavior. |  |  |  |  |  |  |
| A4 | method | We conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and analyze behavioral changes before and after agent adoption across 11 metrics. |  |  |  |  |  |  |
| A5 | method | To distinguish agent-associated effects from broader ecosystem trends, we complement within-subject analyses with a difference-indifferences (DiD) design using 228 control developers from repositories without agent activity. |  |  |  |  |  |  |
| A6 | result | We find one large agent-associated effect: a 76.8% increase in PR description length (r = 0.561), alongside consistent but smaller improvements in testing discipline across all three testing measures. | 76.8%, 0.561 | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | E4_ws_main, E5_ws_main, E6_ws_main, E7_ws_main | partial | 76.8% (abstract): exact in E4_ws_main.text_quote; 0.561 (abstract): exact in E4_ws_main.statistic | The record matches the 0.561 statistic for the increase in PR description length, but lacks the 76.8% figure, which can only be computed from the reported means. It supports the improvements across the three testing measures. ⚑ every stated number printed, but not called exact |
| A7 | result | Coding effort remains stable. |  | I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | E1_ws_main, E1_did_main, E2_ws_main, E2_did_main, E3_ws_main, E3_did_main | consistent |  |  |
| A8 | result | Although review behavior changes noticeably-reviews become faster, less detailed, and more permissive-these patterns are also observed in control repositories and therefore appear to reflect broader ecosystem trends rather than agent adoption. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” | E8_ws_main, E8_did_main, E9_ws_main, E9_did_main, E10_ws_main, E10_did_main, E11_ws_main, E11_did_main | consistent |  |  |
| A9 | result | Overall, we find no evidence that developers reduce productive effort when working with AI agents. |  | I18 (p. 2): “Our findings reveal selective behavioral adaptation rather than broad behavioral degradation.” | E1_ws_main, E1_did_main, E2_ws_main, E2_did_main, E3_ws_main, E3_did_main, E4_ws_main, E4_did_main, E5_ws_main, E5_did_main, E6_ws_main, E6_did_main, E7_ws_main, E7_did_main | consistent |  |  |
| A10 | result | Instead, developers increase documentation and testing activity, while apparent declines in review thoroughness are better explained by wider changes in software development practice. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | E4_ws_main, E4_did_main, E5_ws_main, E5_did_main, E6_ws_main, E6_did_main, E7_ws_main, E7_did_main, E8_ws_main, E8_did_main, E9_ws_main, E9_did_main, E10_ws_main, E10_did_main, E11_ws_main, E11_did_main | consistent |  |  |
| A11 | implication | These findings highlight the importance of comparative causal designs when evaluating behavioral effects of AI-assisted development. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A6** (partial): “We find one large agent-associated effect: a 76.8% increase in PR description length (r = 0.561), alongside consistent but smaller improvements in testing discipline across all three testing measures.” — The record matches the 0.561 statistic for the increase in PR description length, but lacks the 76.8% figure, which can only be computed from the reported means. It supports the improvements across the three testing measures.

## Main estimates no claim rests on

- E4_low_main: In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for low exposure. — +67.5% (text)
- E4_high_main: In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for high exposure. — +107.4% (text)
- E4_diff_main: In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for high vs low exposure. — +39.8 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E4_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Des | +121.5 | A6, A9, A10 |
| E5_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Test F | 0.0 | A6, A9, A10 |
| E6_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Co-cha | 0.0 | A6, A9, A10 |
| E7_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Produc | 0.0 | A6, A9, A10 |
| E1_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Siz | +0.0 | A7, A9 |
| E1_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on PR Size. | +10.5 | A7, A9 |
| E2_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Files  | +0.0 | A7, A9 |
| E2_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Files Changed. | +0.0 | A7, A9 |
| E3_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Commit | +0.0 | A7, A9 |
| E3_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Commits per PR. | +0.0 | A7, A9 |
| E8_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Inline | −1.00 | A8, A10 |
| E8_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Inline Comments. | −1.00 | A8, A10 |
| E9_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Review | −1.59 | A8, A10 |
| E9_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Review Turnaround Time. | −1.54 | A8, A10 |
| E10_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Change | +0.00 | A8, A10 |
| E10_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Changes-Requested Ratio. | +0.00 | A8, A10 |
| E11_ws_main | main | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Approv | +0.05 | A8, A10 |
| E11_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Approval Rate. | +0.05 | A8, A10 |
| E4_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on PR Description Length. | +121.5 | A9, A10 |
| E5_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Test File Ratio. | 0.0 | A9, A10 |
| E6_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Co-change Rate. | 0.0 | A9, A10 |
| E7_did_main | main | In Software Development and Code Review, Treatment group after adoption versus Control group on Production-Conditioned C | 0.0 | A9, A10 |
