# The abstract's claims — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Two calls run 2026-11-30 23:23 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,839 input and 7,451 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (4,204 characters, ending at heading: 2 Related Work), 22 sentences.

11 sentences, 5 results: 1 with a number, 4 without (0 given one by the introduction); 5 restated in the introduction. Against the record: 1 exact, 4 consistent, 0 partial, 0 none; 2/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | AI coding agents such as GitHub Copilot and Claude Code are increasingly contributing pull requests (PRs) autonomously across large-scale software repositories. |  |  |  |  |  |  |
| A2 | background | While prior research has primarily investigated the quality and acceptance of agent-generated artifacts, less is known about how sustained exposure to AI agents influences developers’ own practices. |  |  |  |  |  |  |
| A3 | background | Drawing on automation complacency theory, we investigate whether agent adoption is associated with changes in coding effort, testing discipline, and code review behavior. |  |  |  |  |  |  |
| A4 | method | We conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and analyze behavioral changes before and after agent adoption across 11 metrics. | 669, 103, 11 |  |  |  |  |  |
| A5 | method | To distinguish agent-associated effects from broader ecosystem trends, we complement within-subject analyses with a difference-in-differences (DiD) design using 228 control developers from repositories without agent activity. | 228 |  |  |  |  |  |
| A6 | result | We find one large agent-associated effect: a 76.8% increase in PR description length (r = 0.561), alongside consistent but smaller improvements in testing discipline across all three testing measures. | 76.8%, 0.561 | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_pr_desc_ws_text_pct, est_pr_desc_ws_t5, est_test_file_ratio_ws_t5, est_cochange_ws_t5, est_cochange_ws_text, est_prod_cochange_ws_text | exact | 76.8% (abstract): exact in est_pr_desc_ws_text_pct.effect_reported; 0.561 (abstract): exact in est_pr_desc_ws_text_pct.quote | 76.8% increase in est_pr_desc_ws_text_pct; r = 0.561 in est_pr_desc_ws_t5. |
| A7 | result | Coding effort remains stable. |  | I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_pr_size_did_main, est_files_changed_did_main, est_commits_pr_did_main, est_pr_size_ws_t2, est_files_changed_ws_t2, est_commits_pr_ws_t2 | consistent |  |  |
| A8 | result | Although review behavior changes noticeably – reviews become faster, less detailed, and more permissive – these patterns are also observed in control repositories and therefore appear to reflect broader ecosystem trends rather than agent adoption. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” | est_turnaround_ws_text, est_inline_comments_ws_text, est_approval_rate_ws_text, est_changes_req_ws_t5, est_turnaround_did_main, est_inline_comments_did_main, est_approval_rate_did_main, est_changes_req_did_main | consistent |  |  |
| A9 | result | Overall, we find no evidence that developers reduce productive effort when working with AI agents. |  | I18 (p. 2): “Our findings reveal selective behavioral adaptation rather than broad behavioral degradation.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_pr_size_did_main, est_files_changed_did_main, est_commits_pr_did_main | consistent |  |  |
| A10 | result | Instead, developers increase documentation and testing activity, while apparent declines in review thoroughness are better explained by wider changes in software development practice. |  | I19 (p. 2): “Agent adoption is associated with increased documentation effort and improved testing discipline, while changes in review behavior largely reflect broader ecosystem-wide trends rather than agent-associated effects.” I21 (p. 2): “Empirically, they show that developers maintain coding effort while strengthening documentation and testing practices when working with AI agents.” | est_pr_desc_ws_text, est_test_file_ratio_ws_t5, est_cochange_ws_text, est_prod_cochange_ws_text, est_inline_comments_ws_text, est_inline_comments_did_main, est_changes_req_ws_t5, est_changes_req_did_main | consistent |  |  |
| A11 | implication | These findings not only clarify how developers adapt to AI coding agents but also demonstrate how comparative causal designs help distinguish agent-associated behavioral changes from broader ecosystem trends. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_pr_size_ws_t5: In Software development and code review, Post-adoption period versus Pre-adoption period on PR Size, for full sample. — 0.011 (Table 5, col r, row PR Size)
- est_files_changed_ws_t5: In Software development and code review, Post-adoption period versus Pre-adoption period on Files Changed, for full sample. — 0.154 (Table 5, col r, row Files Changed)
- est_commits_pr_ws_t5: In Software development and code review, Post-adoption period versus Pre-adoption period on Commits/PR, for full sample. — 0.121 (Table 5, col r, row Commits/PR)
- est_pr_desc_did_main: In Software development and code review, Post-adoption period versus Control repositories on PR Description, for full sample. — +121.5 (Table 2, col DiD, row PR Description)
- est_pr_desc_ws_low_main: In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for low exposure. — +67.5% (text)
- est_pr_desc_ws_high_main: In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for high exposure. — +107.4% (text)
- est_pr_desc_ws_int_main: In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for high vs low exposure. — +39.8 (text)
- est_test_file_ratio_did_main: In Software development and code review, Post-adoption period versus Control repositories on Test File Ratio, for full sample. — 0.0 (Table 3, col DiD, row Test File Ratio)
- est_cochange_did_main: In Software development and code review, Post-adoption period versus Control repositories on Co-change Rate, for full sample. — 0.0 (Table 3, col DiD, row Co-change Rate)
- est_prod_cochange_did_main: In Software development and code review, Post-adoption period versus Control repositories on Prod. Co-change, for full sample. — 0.0 (Table 3, col DiD, row Prod. Co-change)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_pr_desc_ws_text_pct | supporting | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for full sam | +76.8% | A6 |
| est_pr_desc_ws_t5 | supporting | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for full sam | 0.561 | A6 |
| est_test_file_ratio_ws_t5 | main | In Software development and code review, Post-adoption period versus Pre-adoption period on Test File Ratio, for full sa | 0.203 | A6, A10 |
| est_cochange_ws_t5 | supporting | In Software development and code review, Post-adoption period versus Pre-adoption period on Co-change Rate, for full sam | 0.144 | A6 |
| est_cochange_ws_text | main | In Software development and code review, Post-adoption period versus Pre-adoption period on Co-change Rate, for full sam | 33.3% | A6, A10 |
| est_prod_cochange_ws_text | main | In Software development and code review, Post-adoption period versus Pre-adoption period on Prod. Co-change, for full sa | +9.6% | A6, A10 |
| est_pr_size_did_main | main | In Software development and code review, Post-adoption period versus Control repositories on PR Size, for full sample. | +10.5 | A7, A9 |
| est_files_changed_did_main | main | In Software development and code review, Post-adoption period versus Control repositories on Files Changed, for full sam | +0.0 | A7, A9 |
| est_commits_pr_did_main | main | In Software development and code review, Post-adoption period versus Control repositories on Commits/PR, for full sample | +0.0 | A7, A9 |
| est_pr_size_ws_t2 | supporting | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Size, for full sample. | +0.0 | A7 |
| est_files_changed_ws_t2 | supporting | In Software development and code review, Post-adoption period versus Pre-adoption period on Files Changed, for full samp | +0.0 | A7 |
| est_commits_pr_ws_t2 | supporting | In Software development and code review, Post-adoption period versus Pre-adoption period on Commits/PR, for full sample. | +0.0 | A7 |
| est_turnaround_ws_text | main | In Software development and code review, Post-adoption period versus Pre-adoption period on Turnaround (h), for full sam | −18.0% | A8 |
| est_inline_comments_ws_text | main | In Software development and code review, Post-adoption period versus Pre-adoption period on Inline Comments, for full sa | −20.0% | A8, A10 |
| est_approval_rate_ws_text | main | In Software development and code review, Post-adoption period versus Pre-adoption period on Approval Rate, for full samp | +32.2% | A8 |
| est_changes_req_ws_t5 | main | In Software development and code review, Post-adoption period versus Pre-adoption period on Changes Req'd, for full samp | 0.259 | A8, A10 |
| est_turnaround_did_main | main | In Software development and code review, Post-adoption period versus Control repositories on Turnaround (h), for full sa | −1.54 | A8 |
| est_inline_comments_did_main | main | In Software development and code review, Post-adoption period versus Control repositories on Inline Comments, for full s | −1.00 | A8, A10 |
| est_approval_rate_did_main | main | In Software development and code review, Post-adoption period versus Control repositories on Approval Rate, for full sam | +0.05 | A8 |
| est_changes_req_did_main | main | In Software development and code review, Post-adoption period versus Control repositories on Changes Req'd, for full sam | +0.00 | A8, A10 |
| est_pr_desc_ws_text | main | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for full sam | +117 | A10 |
