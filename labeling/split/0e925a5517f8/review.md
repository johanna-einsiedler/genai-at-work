# Split extraction, a trial — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 61,679 input and 69,598 output tokens, about $0.96. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software development and code review | Developers submitted and reviewed pull requests in GitHub repositories over a 14-month window. | 669 treatment developers and 228 control developers. | p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control repositories | Repositories with no agent activity. | Developers contributing to control repositories. | 228 | p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” | p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria” |
| C2 | T1 | yes | no_ai_prior | Pre-adoption period | Development before the first observable agent-authored pull request. | Developers contributing to treatment repositories before agent adoption. | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request” |
| T1 | T1 |  |  | Post-adoption period | Development alongside AI coding agents that act as semi-autonomous collaborators. | Developers contributing to treatment repositories after agent adoption. | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “We retain repositories that exhibit sustained agent activity spanning at least 90 calendar days” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_pr_size | PR Size |  | neutral | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period. | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O_files_changed | Files Changed | files | neutral | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period. | p. 5 ✓ “Files Changed and Commits per PR shows statistically significant within-subject differences” |
| O_commits_pr | Commits/PR | commits | neutral | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period. | p. 9 ✓ “files changed and commits per PR show within-subject differences that disappear under DiD validation, suggesting broader ecosystem trends rather than agent-associated effects.” |
| O_pr_desc | PR Description | characters | up | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period. | p. 5 ✓ “Additionally, PR Description Length shows the largest effect among all coding effort metrics.” |
| O_test_file_ratio | Test File Ratio | ratio | up | performance | pass_rate | productivity_quality | worker | Aggregated using means for proportions per developer per period; test files identified using standard filename heuristics. | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| O_cochange | Co-change Rate | rate | up | performance | pass_rate | productivity_quality | worker | Proportion of PRs that include both production and test changes. | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase” |
| O_prod_cochange | Prod. Co-change | rate | up | performance | pass_rate | productivity_quality | worker | Proportion of PRs that include test changes, conditioned on modifying production code. | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231” |
| O_inline_comments | Inline Comments | comments | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | Aggregated using medians per reviewer per period. | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0” |
| O_turnaround | Turnaround (h) | hours | down | performance | duration | productivity_time | worker | Time taken to complete reviews, aggregated using medians. | p. 8 ✓ “Review Turnaround Time: Median turnaround time decreases from 20.43 to 16.75 hours” |
| O_changes_req | Changes Req'd | ratio | neutral | performance | other | productivity_quality | worker | Proportion of reviews where changes were requested. | p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines” |
| O_approval_rate | Approval Rate | rate | neutral | performance | pass_rate | productivity_quality | worker | Proportion of PRs approved. | p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_pr_size_ws | T1 | T1 vs C2 | O_pr_size | full sample |  | pre_vs_post |  | Figure 2, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Size, for full sample. | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |
| E_pr_size_did | T1 | T1 vs C | O_pr_size | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on PR Size, for full sample. | p. 9 ✓ “PR size remains stable under both within-subject and DiD analyses, while files changed and commits per PR show within-subject differences” |
| E_files_changed_ws | T1 | T1 vs C2 | O_files_changed | full sample |  | pre_vs_post |  | Figure 2, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Files Changed, for full sample. | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| E_files_changed_did | T1 | T1 vs C | O_files_changed | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Files Changed, for full sample. | p. 5 ✓ “However, this same pattern is observed among control developers in the DiD analysis (Table 2), indicating that it reflects broader ecosystem trends rather than agent-associated effects.” |
| E_commits_pr_ws | T1 | T1 vs C2 | O_commits_pr | full sample |  | pre_vs_post |  | Figure 2, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Commits/PR, for full sample. | p. 5 ✓ “These effects reflect compression in the upper tails of the distribution: developers who previously submitted broader, multi-file PRs narrow their scope, while the majority remain stable.” |
| E_commits_pr_did | T1 | T1 vs C | O_commits_pr | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Commits/PR, for full sample. | p. 5 ✓ “The near-equal split between developers who increase versus decrease PR size (49.8% vs. 50.2%) indicates the absence of any systematic directional shift.” |
| E_pr_desc_ws | T1 | T1 vs C2 | O_pr_desc | full sample |  | pre_vs_post |  | Figure 2, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for full sample. | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions” |
| E_pr_desc_did | T1 | T1 vs C | O_pr_desc | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on PR Description, for full sample. | p. 5 ✓ “Treatment developers increase descriptions by +121.5 characters, while control developers show no change (pad j < 0.001, r = −0.323, medium effect).” |
| E_pr_desc_ws_low | T1 | T1 vs C2 | O_pr_desc | low exposure |  | pre_vs_post |  |  | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for low exposure. | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545), a difference of +39.8 percentage points.” |
| E_pr_desc_ws_high | T1 | T1 vs C2 | O_pr_desc | high exposure |  | pre_vs_post |  |  | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for high exposure. | p. 9 ✓ “Developers in high-exposure repositories increase PR description length by +107.4%, compared with +67.5% in low-exposure repositories, indicating that the magnitude of the effect scales with agent usage.” |
| E_pr_desc_ws_int | T1 | T1 vs C2 | O_pr_desc | high vs low exposure |  | pre_vs_post |  |  | In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for high vs low exposure. | p. 6 ✓ “The significant difference between low- and high-exposure repositories indicates that the effect scales with agent exposure, supporting the interpretation of behavioral adaptation” |
| E_test_file_ratio_ws | T1 | T1 vs C2 | O_test_file_ratio | full sample |  | pre_vs_post |  | Figure 3, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Test File Ratio, for full sample. | p. 6 ✓ “The median test file ratio is zero in both periods, indicating that most developers do not include test files in the majority of their PRs.” |
| E_test_file_ratio_did | T1 | T1 vs C | O_test_file_ratio | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Test File Ratio, for full sample. | p. 7 ✓ “All three testing metrics remain significant after DiD validation, suggesting that the observed improvements are more strongly associated with agent adoption than broader ecosystem trends.” |
| E_cochange_ws | T1 | T1 vs C2 | O_cochange | full sample |  | pre_vs_post |  | Figure 3, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Co-change Rate, for full sample. | p. 7 ✓ “The proportion of PRs that include both production and test changes rises, indicating that developers are more likely to couple code changes with corresponding test updates after agent adoption.” |
| E_cochange_did | T1 | T1 vs C | O_cochange | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Co-change Rate, for full sample. | p. 7 ✓ “Treatment developers exhibit systematically more positive shifts than controls across all three testing metrics, indicating that the effect is distributional rather than a shift in the median.” |
| E_prod_cochange_ws | T1 | T1 vs C2 | O_prod_cochange | full sample |  | pre_vs_post |  | Figure 3, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Prod. Co-change, for full sample. | p. 7 ✓ “This provides a more conservative estimate by focusing specifically on scenarios where testing is most relevant.” |
| E_prod_cochange_did | T1 | T1 vs C | O_prod_cochange | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Prod. Co-change, for full sample. | p. 7 ✓ “The consistent pattern strengthens confidence that testing improvements are associated with agent adoption rather than broader ecosystem evolution.” |
| E_inline_comments_ws | T1 | T1 vs C2 | O_inline_comments | full sample |  | pre_vs_post |  | Figure 4, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Inline Comments, for full sample. | p. 8 ✓ “Only 34.8% of reviewers increase their commenting activity, indicating a broad reduction in review detail after adoption.” |
| E_inline_comments_did | T1 | T1 vs C | O_inline_comments | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Inline Comments, for full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation.” |
| E_turnaround_ws | T1 | T1 vs C2 | O_turnaround | full sample |  | pre_vs_post |  | Figure 4, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Turnaround (h), for full sample. | p. 8 ✓ “Review Turnaround Time: Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j < 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” |
| E_turnaround_did | T1 | T1 vs C | O_turnaround | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Turnaround (h), for full sample. | p. 8 ✓ “Turnaround time shows the largest treatment–control difference (−1.54 hours) but does not survive multiple testing correction (pad j = 0.090).” |
| E_changes_req_ws | T1 | T1 vs C2 | O_changes_req | full sample |  | pre_vs_post |  | Figure 4, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Changes Req'd, for full sample. | p. 8 ✓ “Only 18.2% of reviewers increase their rate of requesting changes, indicating that most reviewers become less strict in enforcing revisions.” |
| E_changes_req_did | T1 | T1 vs C | O_changes_req | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Changes Req'd, for full sample. | p. 8 ✓ “Control developers exhibit the same directional patterns as treatment developers, including fewer comments, faster reviews, and higher approval rates.” |
| E_approval_rate_ws | T1 | T1 vs C2 | O_approval_rate | full sample |  | pre_vs_post |  | Figure 4, Table 5 | In Software development and code review, Post-adoption period versus Pre-adoption period on Approval Rate, for full sample. | p. 8 ✓ “A majority of reviewers (60.2%) approve a higher proportion of PRs after adoption, reinforcing the shift toward more permissive review practices.” |
| E_approval_rate_did | T1 | T1 vs C | O_approval_rate | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development and code review, Post-adoption period versus Control repositories on Approval Rate, for full sample. | p. 8 ✓ “All DiD effect sizes are negligible (\|r\| ≤ 0.039 for three metrics).” |

## b. The exhibits as printed

### Table 1 (p. 4) — Dataset summary for treatment and control groups.

Cells found on the page: 11/11 (table_cells).

| Property | T reatment | Control |
|---|---|---|
| Repositories | 103 | 148 |
| Developer–repo pairs | 669 | 228 |
| Enriched PRs | 22,792 | 6,656 |
| Reviews analyzed | 47,468 | 7,168 |
| Qualified reviewers | 532 | – |
| Median before/after (days) | 349 / 344 | – |
| Observation window | 7 months before/after first agent PR | Full history |
| Split criterion | First agent PR | Median PR date |

### Table 2 (p. 6) — DiD results for coding effort (BH-adjusted).

Cells found on the page: 20/20 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD | pad j | r | Agent-Sp. |
|---|---|---|---|---|---|---|
| PR Size | +0.0 | −10.5 | +10.5 | 0.053 | −0.101 | No |
| Files Changed | +0.0 | +0.0 | +0.0 | 0.877 | 0.007 | No |
| Commits/PR | +0.0 | +0.0 | +0.0 | 0.836 | −0.018 | No |
| PR Description | +121.5 | +0.0 | +121.5 | <0.001 | −0.323 | Y es |

### Table 3 (p. 7) — DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.

Cells found on the page: 15/15 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD | pad j | r | Agent-Sp. |
|---|---|---|---|---|---|---|
| Test File Ratio | 0.0 | 0.0 | 0.0 | <0.001 | −0.158 | Y es |
| Co-change Rate | 0.0 | 0.0 | 0.0 | <0.001 | −0.157 | Y es |
| Prod. Co-change | 0.0 | 0.0 | 0.0 | 0.006 | −0.139 | Y es |

### Table 4 (p. 8) — DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.

Cells found on the page: 20/20 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD | pad j | r | Agent-Sp. |
|---|---|---|---|---|---|---|
| Inline Comments | −1.00 | +0.00 | −1.00 | 0.649 | −0.039 | No |
| Turnaround (h) | −1.59 | −0.05 | −1.54 | 0.090 | 0.094 | No |
| Changes Req’d | +0.00 | +0.00 | +0.00 | 0.828 | 0.022 | No |
| Approval Rate | +0.05 | +0.00 | +0.05 | 0.877 | −0.009 | No |

### Table 5 (p. 10) — Summary of within-subject and DiD findings across all metrics (BH-adjusted).

Cells found on the page: 55/55 (table_cells).

| RQ | Metric | pW S | r | p DiD | Conf. | Conclusion |
|---|---|---|---|---|---|---|
| RQ1 | PR Size | 0.805 | 0.011 | 0.053 | 0/4 | No effect |
| RQ1 | Files Changed | 0.004 | 0.154 | 0.877 | 1/4 | Ecosystem trend |
| RQ1 | Commits/PR | 0.022 | 0.121 | 0.836 | 1/4 | Ecosystem trend |
| RQ1 | PR Description | <.001 | 0.561 | <.001 | 4/4 | agent-associated (large) |
| RQ2 | Test File Ratio | 0.021 | 0.203 | <.001 | 3/4 | agent-associated (small) |
| RQ2 | Co-change Rate | 0.008 | 0.144 | <.001 | 4/4 | agent-associated (small) |
| RQ2 | Prod. Co-change | 0.010 | 0.137 | 0.006 | 3/4 | agent-associated (small) |
| RQ3 | Inline Comments | <.001 | 0.244 | 0.649 | 1/4 | Ecosystem trend |
| RQ3 | Turnaround | <.001 | 0.192 | 0.090 | 2/4 | Ecosystem trend |
| RQ3 | Changes Req’d | <.001 | 0.259 | 0.828 | 1/4 | Ecosystem trend |
| RQ3 | Approval Rate | <.001 | 0.411 | 0.877 | 1/4 | Ecosystem trend |

### Figure 1 (p. 5) — Parallel pre-adoption trends for treatment repositories and median-split control repositories used in the Difference-in-Differences analysis.

Line graphs displaying parallel trends in behavior over time.

### Figure 2 (p. 6) — Distribution of coding effort metrics before and after agent adoption.

Distribution plots illustrating coding effort differences before and after adoption.

### Figure 3 (p. 7) — Distribution of testing discipline metrics before and after agent adoption.

Distribution plots illustrating testing discipline differences before and after adoption.

### Figure 4 (p. 8) — Distribution of review behavior metrics before and after agent adoption.

Distribution plots illustrating review behavior metrics differences before and after adoption.

### Numbers stated in the text

- p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” — Study sample sizes for developers and repositories.
- p. 2 ✓ “Controlled experiments show substantial improvements in task completion speed – for example, Peng et al. [15] report a 55.8% increase in task completion speed with GitHub Copilot, while Ziegler et al.[26] find similar perceived productivity benefits.” — Increase in task completion speed with GitHub Copilot reported by prior study.
- p. 3 ✓ “We retain repositories that exhibit sustained agent activity spanning at least 90 calendar days, defined as a minimum of 90 days between the first and last agent-authored pull request, contain human-authored merged PRs in both pre- and post-adoption periods, and include at least one qualifying developer, yielding 103 treatment repositories.” — Filter conditions for treatment repositories and the final count obtained.
- p. 3 ✓ “We retain developers who contributed at least five merged PRs in both periods within the same repository, a threshold chosen to balance statistical stability with sample retention.” — Minimum threshold of merged PRs to retain a developer.
- p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” — Count of repositories and qualified developers in the control group.
- p. 3 ✓ “To ensure data reliability, we remove invalid timestamps, exclude review turnaround times exceeding 720 hours (30 days), and retain only reviewers active in both periods.” — Exclusion criterion threshold for review turnaround times.
- p. 3 ✓ “Coding-related metrics are filtered to reduce the influence of extreme values, and when developer-period groups exceed 20 PRs, we randomly subsample 20 to balance statistical stability and computational cost.” — Subsample size for developer-period groups that exceed 20 PRs.
- p. 4 ✓ “We operationalize developer behavior using 11 metrics across three dimensions, aggregating all measures per developer per period using medians for volume-based metrics and means for proportions.” — Number of metrics and dimensions used to measure behavior.
- p. 4 ✓ “To further reduce selection bias between treatment and control repositories, we perform one-to-one nearest-neighbor propensity-score matching [18] based on programming language and log star count (caliper 0.2 standard deviations), achieving 83.2% language overlap and a median log star-distance of 0.52.” — Details of the matching parameters and overlap statistics achieved.
- p. 4 ✓ “We also conduct a dose-response analysis by dividing repositories according to the median level of agent activity (14 PRs) to examine whether stronger agent exposure is associated with larger behavioral changes.” — Median level of agent activity used to split repositories for the dose-response analysis.
- p. 4 ✓ “All p-values are adjusted using the Benjamini–Hochberg [4] procedure across 11 tests (α= 0.05).” — Number of tests over which p-values are adjusted.
- p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” — Final sample sizes in treatment and control datasets.
- p. 5 ✓ “Across our analyses, seven of ten within-subject significant findings do not survive DiD validation, corresponding to a potential 70% misattribution rate for within-subject-only designs in this setting.” — Proportion of significant within-subject findings dropping out in DiD validation.
- p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” — Statistical effect measures for changes in PR Size.
- p. 5 ✓ “The near-equal split between developers who increase versus decrease PR size (49.8% vs. 50.2%) indicates the absence of any systematic directional shift.” — Percentages of developers whose PR size increased or decreased.
- p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” — Adjusted p-values for differences in files changed and commits per PR.
- p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” — Change in PR description length medians and effect sizes.
- p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” — DiD estimate for change in PR description characters.
- p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601), while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545), a difference of+39.8 percentage points.” — Comparison of percentage increases in description length by agent exposure level.
- p. 6 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” — Significance and effect size of changes in test file ratio.
- p. 6 ✓ “Although only 16.9% of developers increase their test file ratio, the magnitude of those increases is sufficient to produce a meaningful rank-based effect, suggesting that testing improvements are concentrated within a subset of developers rather than uniformly across the population.” — Percentage of developers showing an increase in test file ratio.
- p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” — Change in median co-change rate and relative effect details.
- p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” — Change in median production-conditioned co-change rate and statistical test values.
- p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” — Decrease in median number of inline review comments.
- p. 8 ✓ “Only 34.8% of reviewers increase their commenting activity, indicating a broad reduction in review detail after adoption.” — Percentage of reviewers increasing their inline comments per review.
- p. 8 ✓ “Review Turnaround Time:Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” — Decrease in median review turnaround time and reviewer percentage.
- p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” — Decline in the proportion of reviews that requested changes.
- p. 8 ✓ “Only 18.2% of reviewers increase their rate of requesting changes, indicating that most reviewers become less strict in enforcing revisions.” — Percentage of reviewers increasing their rate of requesting changes.
- p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” — Increase in review approval rate and corresponding statistical effects.
- p. 8 ✓ “A majority of reviewers (60.2%) approve a higher proportion of PRs after adoption, reinforcing the shift toward more permissive review practices.” — Percentage of reviewers who approve a higher proportion of PRs.
- p. 8 ✓ “All DiD effect sizes are negligible (|r|≤0.039 for three metrics).” — Maximum absolute effect size observed for three review metrics in DiD analysis.
- p. 9 ✓ “Because our analysis includes only reviewers active in both periods (n = 532), the findings likely represent conservative estimates of changes in review behavior.” — Number of active reviewers tracked in the study periods.
- p. 9 ✓ “For example, 65.3% of developers increase PR description length after adoption, whereas 34.7% decrease it; similarly, 34.8% increase inline review comments while 65.2% decrease them.” — Percentages of developers adjusting their PR descriptions and review comments.
- p. 9 ✓ “Developers in high-exposure repositories increase PR description length by+107.4%, compared with +67.5% in low-exposure repositories, indicating that the magnitude of the effect scales with agent usage.” — Difference in percentage increase of PR description lengths between high-exposure and low-exposure repositories.
- p. 11 ✓ “This study examined whether AI coding agent adoption changes how developers code, test, and review using a longitudinal within-subject design with comparative validation across 669 developer–repository pairs.” — Final count of developer-repository pairs analyzed.

## c. The estimates mapped to the estimands

### E_pr_size_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on PR Size, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pr_size_ws_t2 | supporting | Table 2, col T reat. ∆, row PR Size | Within-subject comparison |  |  |  |  |  |  |  | +0.0 | 0.0 | other | outcome units |  |  |  |  |  |  | p. 6 ✓ “PR Size \| +0.0” |  |
| est_pr_size_ws_t5 | main | Table 5, col r, row PR Size | Within-subject comparison (Wilcoxon signed-rank test) |  |  |  |  |  |  |  | 0.011 | 0.011 | other | correlation |  |  | 0.805 | 0.805 |  |  | p. 10 ✓ “PR Size \| 0.805 \| 0.011” | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |

*Why est_pr_size_ws_t5 is the main estimate:* The text directly quotes this table's p-value and rank-biserial correlation.

### E_pr_size_did — In Software development and code review, Post-adoption period versus Control repositories on PR Size, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pr_size_did_main | main | Table 2, col DiD, row PR Size | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | +10.5 | 10.5 | difference_in_differences | outcome units |  |  | 0.053 | 0.053 |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053” |  |
| est_pr_size_did_r | supporting | Table 2, col r, row PR Size | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | −0.101 | -0.101 | other | correlation |  |  |  |  |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101” |  |

*Why est_pr_size_did_main is the main estimate:* Main DiD specification table.

### E_files_changed_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Files Changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_files_changed_ws_t2 | supporting | Table 2, col T reat. ∆, row Files Changed | Within-subject comparison |  |  |  |  |  |  |  | +0.0 | 0.0 | other | outcome units |  |  |  |  |  |  | p. 6 ✓ “Files Changed \| +0.0” |  |
| est_files_changed_ws_t5 | main | Table 5, col r, row Files Changed | Within-subject comparison (Wilcoxon signed-rank test) |  |  |  |  |  |  |  | 0.154 | 0.154 | other | correlation |  |  | 0.004 | 0.004 |  |  | p. 10 ✓ “Files Changed \| 0.004 \| 0.154” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why est_files_changed_ws_t5 is the main estimate:* The text directly quotes this table's p-value and rank-biserial correlation.

### E_files_changed_did — In Software development and code review, Post-adoption period versus Control repositories on Files Changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_files_changed_did_main | main | Table 2, col DiD, row Files Changed | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences | outcome units |  |  | 0.877 | 0.877 |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877” |  |

*Why est_files_changed_did_main is the main estimate:* Main DiD specification table.

### E_commits_pr_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Commits/PR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_commits_pr_ws_t2 | supporting | Table 2, col T reat. ∆, row Commits/PR | Within-subject comparison |  |  |  |  |  |  |  | +0.0 | 0.0 | other | outcome units |  |  |  |  |  |  | p. 6 ✓ “Commits/PR \| +0.0” |  |
| est_commits_pr_ws_t5 | main | Table 5, col r, row Commits/PR | Within-subject comparison (Wilcoxon signed-rank test) |  |  |  |  |  |  |  | 0.121 | 0.121 | other | correlation |  |  | 0.022 | 0.022 |  |  | p. 10 ✓ “Commits/PR \| 0.022 \| 0.121” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why est_commits_pr_ws_t5 is the main estimate:* The text directly quotes this table's p-value and rank-biserial correlation.

### E_commits_pr_did — In Software development and code review, Post-adoption period versus Control repositories on Commits/PR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_commits_pr_did_main | main | Table 2, col DiD, row Commits/PR | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences | outcome units |  |  | 0.836 | 0.836 |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836” |  |

*Why est_commits_pr_did_main is the main estimate:* Main DiD specification table.

### E_pr_desc_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pr_desc_ws_text | main | text | Within-subject comparison (Wilcoxon signed-rank test) |  | 304.0 |  |  | 537.5 |  |  | +117 | 117.0 | other | characters |  |  |  |  |  |  | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |  |
| est_pr_desc_ws_text_pct | supporting | text | Within-subject comparison (Wilcoxon signed-rank test) |  | 304.0 |  |  | 537.5 |  |  | +76.8% | 76.8 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |  |
| est_pr_desc_ws_t5 | supporting | Table 5, col r, row PR Description | Within-subject comparison (Wilcoxon signed-rank test) |  |  |  |  |  |  |  | 0.561 | 0.561 | other | correlation |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “PR Description \| <.001 \| 0.561” |  |

*Why est_pr_desc_ws_text is the main estimate:* The text directly states the main difference of medians and relative increase.

### E_pr_desc_did — In Software development and code review, Post-adoption period versus Control repositories on PR Description, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pr_desc_did_main | main | Table 2, col DiD, row PR Description | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | +121.5 | 121.5 | difference_in_differences | outcome units |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001” | p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” |
| est_pr_desc_did_r | supporting | Table 2, col r, row PR Description | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | −0.323 | -0.323 | other | correlation |  |  |  |  |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323” |  |

*Why est_pr_desc_did_main is the main estimate:* Main DiD specification table.

### E_pr_desc_ws_low — In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for low exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pr_desc_ws_low_main | main | text | Within-subject comparison for low-exposure repositories |  |  |  |  |  |  |  | +67.5% | 67.5 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601)” |  |

*Why est_pr_desc_ws_low_main is the main estimate:* The only text-reported estimate for this subgroup.

### E_pr_desc_ws_high — In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for high exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pr_desc_ws_high_main | main | text | Within-subject comparison for high-exposure repositories |  |  |  |  |  |  |  | +107.4% | 107.4 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545)” |  |

*Why est_pr_desc_ws_high_main is the main estimate:* The only text-reported estimate for this subgroup.

### E_pr_desc_ws_int — In Software development and code review, Post-adoption period versus Pre-adoption period on PR Description, for high vs low exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pr_desc_ws_int_main | main | text | Difference in differences (high vs low exposure within-subject change) |  |  |  |  |  |  |  | +39.8 | 39.8 | interaction | percentage points |  |  |  |  |  |  | p. 6 ✓ “a difference of+39.8 percentage points.” |  |

*Why est_pr_desc_ws_int_main is the main estimate:* The difference between subgroups is explicitly highlighted in the text.

### E_test_file_ratio_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Test File Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_test_file_ratio_ws_t5 | main | Table 5, col r, row Test File Ratio | Within-subject comparison (Wilcoxon signed-rank test) |  |  |  |  |  |  |  | 0.203 | 0.203 | other | correlation |  |  | 0.021 | 0.021 |  |  | p. 10 ✓ “Test File Ratio \| 0.021 \| 0.203” | p. 6 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” |
| est_test_file_ratio_ws_text | supporting | text | Within-subject comparison |  | 0.0 |  |  | 0.0 |  |  |  |  | other | outcome units |  |  |  |  |  |  | p. 6 ✓ “The median test file ratio is zero in both periods” |  |

*Why est_test_file_ratio_ws_t5 is the main estimate:* The text relies on the rank-based effect size from Table 5 to denote significance since medians are identical.

### E_test_file_ratio_did — In Software development and code review, Post-adoption period versus Control repositories on Test File Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_test_file_ratio_did_main | main | Table 3, col DiD, row Test File Ratio | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences | outcome units |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001” |  |
| est_test_file_ratio_did_r | supporting | Table 3, col r, row Test File Ratio | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | −0.158 | -0.158 | other | correlation |  |  |  |  |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158” |  |

*Why est_test_file_ratio_did_main is the main estimate:* Main DiD table.

### E_cochange_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cochange_ws_text | main | text | Within-subject comparison (Wilcoxon signed-rank test) |  | 0.15 |  |  | 0.2 |  |  | 33.3% | 33.3 | percent_change | percent |  |  | 0.008 | 0.008 |  |  | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |  |
| est_cochange_ws_t5 | supporting | Table 5, col r, row Co-change Rate | Within-subject comparison (Wilcoxon signed-rank test) |  |  |  |  |  |  |  | 0.144 | 0.144 | other | correlation |  |  | 0.008 | 0.008 |  |  | p. 10 ✓ “Co-change Rate \| 0.008 \| 0.144” |  |

*Why est_cochange_ws_text is the main estimate:* The text directly states the relative percentage increase and prints the baseline mean.

### E_cochange_did — In Software development and code review, Post-adoption period versus Control repositories on Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_cochange_did_main | main | Table 3, col DiD, row Co-change Rate | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences | outcome units |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001” |  |

*Why est_cochange_did_main is the main estimate:* Main DiD table.

### E_prod_cochange_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Prod. Co-change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_cochange_ws_text | main | text | Within-subject comparison (Wilcoxon signed-rank test) |  | 0.211 |  |  | 0.231 |  |  | +9.6% | 9.6 | percent_change | percent |  |  | 0.01 | 0.010 |  |  | p. 7 ✓ “increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |  |

*Why est_prod_cochange_ws_text is the main estimate:* The text directly states the relative percentage increase and prints the baseline mean.

### E_prod_cochange_did — In Software development and code review, Post-adoption period versus Control repositories on Prod. Co-change, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_cochange_did_main | main | Table 3, col DiD, row Prod. Co-change | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences | outcome units |  |  | 0.006 | 0.006 |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006” |  |

*Why est_prod_cochange_did_main is the main estimate:* Main DiD table.

### E_inline_comments_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Inline Comments, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inline_comments_ws_text | main | text | Within-subject comparison (Wilcoxon signed-rank test) |  | 5.0 |  |  | 4.0 |  |  | −20.0% | -20.0 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |  |

*Why est_inline_comments_ws_text is the main estimate:* Text states the percentage decrease and baseline.

### E_inline_comments_did — In Software development and code review, Post-adoption period versus Control repositories on Inline Comments, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_inline_comments_did_main | main | Table 4, col DiD, row Inline Comments | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | −1.00 | -1.0 | difference_in_differences | outcome units |  |  | 0.649 | 0.649 |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649” |  |

*Why est_inline_comments_did_main is the main estimate:* Main DiD table.

### E_turnaround_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Turnaround (h), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_turnaround_ws_text | main | text | Within-subject comparison (Wilcoxon signed-rank test) |  | 20.43 |  |  | 16.75 |  |  | −18.0% | -18.0 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192)” |  |

*Why est_turnaround_ws_text is the main estimate:* Text states the percentage decrease and baseline.

### E_turnaround_did — In Software development and code review, Post-adoption period versus Control repositories on Turnaround (h), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_turnaround_did_main | main | Table 4, col DiD, row Turnaround (h) | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | −1.54 | -1.54 | difference_in_differences | outcome units |  |  | 0.09 | 0.090 |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090” |  |

*Why est_turnaround_did_main is the main estimate:* Main DiD table.

### E_changes_req_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Changes Req'd, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_changes_req_ws_t5 | main | Table 5, col r, row Changes Req’d | Within-subject comparison (Wilcoxon signed-rank test) |  | 3.5 |  |  | 2.6 |  |  | 0.259 | 0.259 | other | correlation |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “Changes Req’d \| <.001 \| 0.259” | p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” |

*Why est_changes_req_ws_t5 is the main estimate:* Table 5 prints the effect measure (correlation), while the text only gives levels for this metric without a direct effect number.

### E_changes_req_did — In Software development and code review, Post-adoption period versus Control repositories on Changes Req'd, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_changes_req_did_main | main | Table 4, col DiD, row Changes Req’d | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | +0.00 | 0.0 | difference_in_differences | outcome units |  |  | 0.828 | 0.828 |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828” |  |

*Why est_changes_req_did_main is the main estimate:* Main DiD table.

### E_approval_rate_ws — In Software development and code review, Post-adoption period versus Pre-adoption period on Approval Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_approval_rate_ws_text | main | text | Within-subject comparison (Wilcoxon signed-rank test) |  | 0.333 |  |  | 0.441 |  |  | +32.2% | 32.2 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411)” |  |

*Why est_approval_rate_ws_text is the main estimate:* Text states the percentage increase and baseline.

### E_approval_rate_did — In Software development and code review, Post-adoption period versus Control repositories on Approval Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_approval_rate_did_main | main | Table 4, col DiD, row Approval Rate | Difference-in-differences (Mann-Whitney U test) |  |  |  |  |  |  |  | +0.05 | 0.05 | difference_in_differences | outcome units |  |  | 0.877 | 0.877 |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877” |  |

*Why est_approval_rate_did_main is the main estimate:* Main DiD table.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Column 'Ctrl. ∆': Pre-post change in control repositories
- Table 3, Column 'Ctrl. ∆': Pre-post change in control repositories
- Table 4, Column 'Ctrl. ∆': Pre-post change in control repositories

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 897 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Observational study employing a DiD and within-subject design on GitHub pull request data." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development and code review" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Task measures coding effort, testing discipline, and review behaviors based on GitHub PR data." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control repositories" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "control developers from repositories without agent activity" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 228 (p. 3 ✓) |
| arm_description | "Repositories with no agent activity." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-adoption period" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "developers across 103 repositories" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Development before the first observable agent-authored pull request." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-adoption period" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "developers across 103 repositories" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Development alongside AI coding agents that act as semi-autonomous collaborators." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot, Cursor, and Claude Code" (p. 1 ✓) |
| ai_role | "ai_as_counterpart" (p. 1 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | true (p. 1 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 60 result row(s) (25 reference-arm rows, 50 marked main). Quotes found: 143/143.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | T1 | C2 | PR Size | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row PR Size |
| T1 | C2 |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row PR Size |
| T1 | T1 | C2 | PR Size | full sample |  | main | ✓ |  |  |  | 0.011 |  | 0.805 | Table 5, col r, row PR Size |
| T1 | C |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | main | ✓ |  |  |  | +10.5 |  | 0.053 | Table 2, col DiD, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | supporting |  |  |  |  | −0.101 |  |  | Table 2, col r, row PR Size |
| T1 | T1 | C2 | Files Changed | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row Files Changed |
| T1 | C2 |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Files Changed |
| T1 | T1 | C2 | Files Changed | full sample |  | main | ✓ |  |  |  | 0.154 |  | 0.004 | Table 5, col r, row Files Changed |
| T1 | C |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Files Changed |
| T1 | T1 | C | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.877 | Table 2, col DiD, row Files Changed |
| T1 | T1 | C2 | Commits/PR | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row Commits/PR |
| T1 | C2 |  | Commits/PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Commits/PR |
| T1 | T1 | C2 | Commits/PR | full sample |  | main | ✓ |  |  |  | 0.121 |  | 0.022 | Table 5, col r, row Commits/PR |
| T1 | C |  | Commits/PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Commits/PR |
| T1 | T1 | C | Commits/PR | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.836 | Table 2, col DiD, row Commits/PR |
| T1 | C2 |  | PR Description | full sample |  | reference | ✓ |  | 304.0 |  |  |  |  | text |
| T1 | T1 | C2 | PR Description | full sample |  | main | ✓ |  | 537.5 |  | +117 |  |  | text |
| T1 | T1 | C2 | PR Description | full sample |  | supporting |  |  | 537.5 |  | +76.8% |  | < 0.001 | text |
| T1 | T1 | C2 | PR Description | full sample |  | supporting |  |  |  |  | 0.561 |  | <.001 | Table 5, col r, row PR Description |
| T1 | C |  | PR Description | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Description |
| T1 | T1 | C | PR Description | full sample |  | main | ✓ |  |  |  | +121.5 |  | <0.001 | Table 2, col DiD, row PR Description |
| T1 | T1 | C | PR Description | full sample |  | supporting |  |  |  |  | −0.323 |  |  | Table 2, col r, row PR Description |
| T1 | C2 |  | PR Description | low exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | PR Description | low exposure |  | main | ✓ |  |  |  | +67.5% |  | < 0.001 | text |
| T1 | C2 |  | PR Description | high exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | PR Description | high exposure |  | main | ✓ |  |  |  | +107.4% |  | < 0.001 | text |
| T1 | C2 |  | PR Description | high vs low exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | PR Description | high vs low exposure |  | main | ✓ |  |  |  | +39.8 |  |  | text |
| T1 | C2 |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Test File Ratio |
| T1 | T1 | C2 | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.203 |  | 0.021 | Table 5, col r, row Test File Ratio |
| T1 | T1 | C2 | Test File Ratio | full sample |  | supporting |  |  | 0.0 |  |  |  |  | text |
| T1 | C |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | supporting |  |  |  |  | −0.158 |  |  | Table 3, col r, row Test File Ratio |
| T1 | C2 |  | Co-change Rate | full sample |  | reference | ✓ |  | 0.15 |  |  |  |  | text |
| T1 | T1 | C2 | Co-change Rate | full sample |  | main | ✓ |  | 0.2 |  | 33.3% |  | 0.008 | text |
| T1 | T1 | C2 | Co-change Rate | full sample |  | supporting |  |  |  |  | 0.144 |  | 0.008 | Table 5, col r, row Co-change Rate |
| T1 | C |  | Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | C | Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Co-change Rate |
| T1 | C2 |  | Prod. Co-change | full sample |  | reference | ✓ |  | 0.211 |  |  |  |  | text |
| T1 | T1 | C2 | Prod. Co-change | full sample |  | main | ✓ |  | 0.231 |  | +9.6% |  | 0.01 | text |
| T1 | C |  | Prod. Co-change | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | C | Prod. Co-change | full sample |  | main | ✓ |  |  |  | 0.0 |  | 0.006 | Table 3, col DiD, row Prod. Co-change |
| T1 | C2 |  | Inline Comments | full sample |  | reference | ✓ |  | 5.0 |  |  |  |  | text |
| T1 | T1 | C2 | Inline Comments | full sample |  | main | ✓ |  | 4.0 |  | −20.0% |  | < 0.001 | text |
| T1 | C |  | Inline Comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Inline Comments |
| T1 | T1 | C | Inline Comments | full sample |  | main | ✓ |  |  |  | −1.00 |  | 0.649 | Table 4, col DiD, row Inline Comments |
| T1 | C2 |  | Turnaround (h) | full sample |  | reference | ✓ |  | 20.43 |  |  |  |  | text |
| T1 | T1 | C2 | Turnaround (h) | full sample |  | main | ✓ |  | 16.75 |  | −18.0% |  | < 0.001 | text |
| T1 | C |  | Turnaround (h) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | C | Turnaround (h) | full sample |  | main | ✓ |  |  |  | −1.54 |  | 0.09 | Table 4, col DiD, row Turnaround (h) |
| T1 | C2 |  | Changes Req'd | full sample |  | reference | ✓ |  | 3.5 |  |  |  |  | Table 5, col r, row Changes Req’d |
| T1 | T1 | C2 | Changes Req'd | full sample |  | main | ✓ |  | 2.6 |  | 0.259 |  | <.001 | Table 5, col r, row Changes Req’d |
| T1 | C |  | Changes Req'd | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | C | Changes Req'd | full sample |  | main | ✓ |  |  |  | +0.00 |  | 0.828 | Table 4, col DiD, row Changes Req’d |
| T1 | C2 |  | Approval Rate | full sample |  | reference | ✓ |  | 0.333 |  |  |  |  | text |
| T1 | T1 | C2 | Approval Rate | full sample |  | main | ✓ |  | 0.441 |  | +32.2% |  | < 0.001 | text |
| T1 | C |  | Approval Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | main | ✓ |  |  |  | +0.05 |  | 0.877 | Table 4, col DiD, row Approval Rate |

### Checks: 2 failing, 38 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 897 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **warn** `estimates[est_pr_size_ws_t5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'PR Size', 'page': 10}
- **warn** `estimates[est_files_changed_ws_t5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Files Changed', 'page': 10}
- **warn** `estimates[est_commits_pr_ws_t5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Commits/PR', 'page': 10}
- **warn** `estimates[est_pr_desc_ws_t5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'PR Description', 'page': 10}
- **warn** `estimates[est_test_file_ratio_ws_t5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Test File Ratio', 'page': 10}
- **warn** `estimates[est_cochange_ws_t5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Co-change Rate', 'page': 10}
- **warn** `estimates[est_changes_req_ws_t5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Changes Req’d', 'page': 10}
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “r” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 4 is never cited although the panel is in use
- **warn** `estimates[est_test_file_ratio_did_main]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0, p_value = 0.001) under estimands E_cochange_did, E_test_file_ratio_did: est_test_file_ratio_did_main, est_cochange_did_main
- **info** `estimates[est_pr_size_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_files_changed_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_commits_pr_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_pr_desc_ws_text]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_pr_desc_ws_text_pct]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_pr_desc_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_test_file_ratio_ws_text]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_test_file_ratio_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_cochange_ws_text]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_cochange_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_prod_cochange_ws_text]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_prod_cochange_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_inline_comments_ws_text]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_inline_comments_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_turnaround_ws_text]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_turnaround_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_changes_req_ws_t5]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_changes_req_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_approval_rate_ws_text]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_approval_rate_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 11 of 11
- estimands: 25 in both runs, 0 only here, 0 only in r2
- estimates: 35 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 40 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
