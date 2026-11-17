# Split extraction, a trial — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Four passes run 2026-11-17 23:39 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 67,289 input and 89,989 output tokens, about $1.21. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software development on GitHub | Developers contribute pull requests, test code, and perform code reviews in GitHub repositories, observed before and after the introduction of AI coding agents, compared with control developers in repositories without AI agents. | 669 developer-repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories | p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Treatment group pre-adoption | No AI coding agents (pre-adoption period) | Developers in treatment repositories before the first agent-authored pull request | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request, representing the earliest repository-level evidence of autonomous AI-agent participation.” |
| T1 | T1 |  |  | Treatment group post-adoption | AI coding agents | Developers in treatment repositories after the first agent-authored pull request | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request, representing the earliest repository-level evidence of autonomous AI-agent participation.” |
| C2 | T1 | yes | no_ai_prior | Control group pre-adoption | No AI coding agents (pre-pseudo-adoption period) | Developers in control repositories before the median pull request creation date | 228 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” | p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” |
| C3 | T1 | yes | no_ai_concurrent | Control group post-adoption | No AI coding agents (post-pseudo-adoption period) | Developers in control repositories after the median pull request creation date | 228 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” | p. 3 ✓ “Because control repositories do not have a natural adoption event, we use the median pull request creation date as a pseudo-adoption point to partition repository history into balanced pre- and post-periods.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | PR Size |  | neutral | performance | other | productivity_time | output | aggregated per developer per period using medians for volume-based metrics | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_2 | Files Changed | files | neutral | performance | output_count | productivity_time | output | aggregated per developer per period using medians for volume-based metrics | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_3 | Commits per PR | commits | neutral | performance | output_count | productivity_time | output | aggregated per developer per period using medians for volume-based metrics | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_4 | PR Description Length | characters | neutral | performance | other | productivity_time | output | aggregated per developer per period using medians for volume-based metrics | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_5 | Test File Ratio | ratio | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | aggregated per developer per period using means for proportions | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| out_6 | Co-change Rate | rate | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | aggregated per developer per period using means for proportions | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| out_7 | Production-Conditioned Co-change Rate | rate | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | aggregated per developer per period using means for proportions | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| out_8 | Inline Review Comments | comments | neutral | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | aggregated per developer per period using medians for volume-based metrics | p. 4 ✓ “review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| out_9 | Review Turnaround Time | hours | neutral | performance | duration | productivity_time | worker | aggregated per developer per period using medians for volume-based metrics | p. 4 ✓ “review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| out_10 | Changes Requested | ratio | neutral | performance | pass_rate | productivity_quality | output | aggregated per developer per period using means for proportions | p. 4 ✓ “review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| out_11 | Approval Rate | rate | neutral | performance | pass_rate | productivity_quality | output | aggregated per developer per period using means for proportions | p. 4 ✓ “review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1 | T1 | T1 vs C | out_1 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Size, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_1_2 | T1 | C3 vs C2 | out_1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on PR Size, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_1_3 | T1 | T1 vs C3 | out_1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on PR Size, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_2_1 | T1 | T1 vs C | out_2 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Files Changed, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_2_2 | T1 | C3 vs C2 | out_2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Files Changed, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_2_3 | T1 | T1 vs C3 | out_2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Files Changed, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_3_1 | T1 | T1 vs C | out_3 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Commits per PR, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_3_2 | T1 | C3 vs C2 | out_3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Commits per PR, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_3_3 | T1 | T1 vs C3 | out_3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Commits per PR, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_4_1 | T1 | T1 vs C | out_4 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_4_2 | T1 | C3 vs C2 | out_4 | full sample |  | ai_vs_no_ai |  | Table 2 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on PR Description Length, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_4_3 | T1 | T1 vs C3 | out_4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on PR Description Length, for full sample | p. 6 ✓ “Table 2 DiD results for coding effort (BH-adjusted).” |
| est_4_4 | T1 | T1 vs C | out_4 | Low-exposure |  | pre_vs_post |  |  | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for Low-exposure | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545), a difference of +39.8 percentage points.” |
| est_4_5 | T1 | T1 vs C | out_4 | High-exposure |  | pre_vs_post |  |  | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for High-exposure | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545), a difference of +39.8 percentage points.” |
| est_4_6 | T1 | T1 vs C | out_4 | High-exposure vs Low-exposure |  | interaction |  |  | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for High-exposure vs Low-exposure | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545), a difference of +39.8 percentage points.” |
| est_5_1 | T1 | T1 vs C | out_5 | full sample |  | pre_vs_post |  | Table 3, Table 5, Figure 3 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Test File Ratio, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_5_2 | T1 | C3 vs C2 | out_5 | full sample |  | ai_vs_no_ai |  | Table 3 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Test File Ratio, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_5_3 | T1 | T1 vs C3 | out_5 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Test File Ratio, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_6_1 | T1 | T1 vs C | out_6 | full sample |  | pre_vs_post |  | Table 3, Table 5, Figure 3 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Co-change Rate, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_6_2 | T1 | C3 vs C2 | out_6 | full sample |  | ai_vs_no_ai |  | Table 3 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Co-change Rate, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_6_3 | T1 | T1 vs C3 | out_6 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Co-change Rate, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_7_1 | T1 | T1 vs C | out_7 | full sample |  | pre_vs_post |  | Table 3, Table 5, Figure 3 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Production-Conditioned Co-change Rate, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_7_2 | T1 | C3 vs C2 | out_7 | full sample |  | ai_vs_no_ai |  | Table 3 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Production-Conditioned Co-change Rate, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_7_3 | T1 | T1 vs C3 | out_7 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Production-Conditioned Co-change Rate, for full sample | p. 7 ✓ “Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.” |
| est_8_1 | T1 | T1 vs C | out_8 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Inline Review Comments, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_8_2 | T1 | C3 vs C2 | out_8 | full sample |  | ai_vs_no_ai |  | Table 4 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Inline Review Comments, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_8_3 | T1 | T1 vs C3 | out_8 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Inline Review Comments, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_9_1 | T1 | T1 vs C | out_9 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Review Turnaround Time, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_9_2 | T1 | C3 vs C2 | out_9 | full sample |  | ai_vs_no_ai |  | Table 4 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Review Turnaround Time, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_9_3 | T1 | T1 vs C3 | out_9 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Review Turnaround Time, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_10_1 | T1 | T1 vs C | out_10 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Changes Requested, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_10_2 | T1 | C3 vs C2 | out_10 | full sample |  | ai_vs_no_ai |  | Table 4 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Changes Requested, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_10_3 | T1 | T1 vs C3 | out_10 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Changes Requested, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_11_1 | T1 | T1 vs C | out_11 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Approval Rate, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_11_2 | T1 | C3 vs C2 | out_11 | full sample |  | ai_vs_no_ai |  | Table 4 | In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Approval Rate, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |
| est_11_3 | T1 | T1 vs C3 | out_11 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Approval Rate, for full sample | p. 8 ✓ “Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.” |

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

### est_1_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Size, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_1_tbl2 | main | Table 2, col T reat. ∆, row PR Size | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | +0.0 | 0.0 | other |  |  |  | 0.805 | 0.805 |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |

*Why est_1_1_tbl2 is the main estimate:* Within-subject baseline change, before Difference-in-Differences validation.

### est_1_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on PR Size, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_2_tbl2 | main | Table 2, col Ctrl. ∆, row PR Size | Within-subject difference (Control group) |  |  |  |  |  |  |  | −10.5 | -10.5 | other |  |  |  |  |  |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” |  |

*Why est_1_2_tbl2 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_1_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on PR Size, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_3_tbl2 | main | Table 2, col DiD, row PR Size | Difference-in-differences |  |  |  |  |  |  |  | +10.5 | 10.5 | difference_in_differences |  |  |  | 0.053 | 0.053 |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” |  |

*Why est_1_3_tbl2 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_2_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Files Changed, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1_tbl2 | main | Table 2, col T reat. ∆, row Files Changed | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | +0.0 | 0.0 | other |  |  |  | 0.004 | 0.004 |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why est_2_1_tbl2 is the main estimate:* Within-subject baseline change, before Difference-in-Differences validation.

### est_2_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Files Changed, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_2_tbl2 | main | Table 2, col Ctrl. ∆, row Files Changed | Within-subject difference (Control group) |  |  |  |  |  |  |  | +0.0 | 0.0 | other |  |  |  |  |  |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” |  |

*Why est_2_2_tbl2 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_2_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Files Changed, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_3_tbl2 | main | Table 2, col DiD, row Files Changed | Difference-in-differences |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences |  |  |  | 0.877 | 0.877 |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” |  |

*Why est_2_3_tbl2 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_3_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Commits per PR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_1_tbl2 | main | Table 2, col T reat. ∆, row Commits/PR | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | +0.0 | 0.0 | other |  |  |  | 0.022 | 0.022 |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why est_3_1_tbl2 is the main estimate:* Within-subject baseline change, before Difference-in-Differences validation.

### est_3_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Commits per PR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_2_tbl2 | main | Table 2, col Ctrl. ∆, row Commits/PR | Within-subject difference (Control group) |  |  |  |  |  |  |  | +0.0 | 0.0 | other |  |  |  |  |  |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” |  |

*Why est_3_2_tbl2 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_3_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Commits per PR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_3_tbl2 | main | Table 2, col DiD, row Commits/PR | Difference-in-differences |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences |  |  |  | 0.836 | 0.836 |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” |  |

*Why est_3_3_tbl2 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_4_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_1_tbl2 | supporting | Table 2, col T reat. ∆, row PR Description | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | +121.5 | 121.5 | other | characters |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large)...” |
| est_4_1_text1 | robustness | text | Percent change based on medians |  | 304.0 |  |  | 537.5 |  |  | +76.8% | 76.8 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large)...” |  |
| est_4_1_text2 | robustness | text | Median of paired differences |  |  |  |  |  |  |  | +117 | 117 | other | characters |  |  |  |  |  |  | p. 5 ✓ “...and a median paired difference of +117 characters.” |  |

### est_4_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on PR Description Length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_2_tbl2 | main | Table 2, col Ctrl. ∆, row PR Description | Within-subject difference (Control group) |  |  |  |  |  |  |  | +0.0 | 0.0 | other | characters |  |  |  |  |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” |  |

*Why est_4_2_tbl2 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_4_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on PR Description Length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_3_tbl2 | main | Table 2, col DiD, row PR Description | Difference-in-differences |  |  |  |  |  |  |  | +121.5 | 121.5 | difference_in_differences | characters |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” | p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” |

*Why est_4_3_tbl2 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_4_4 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for Low-exposure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_4_text | main | text | Within-subject difference (Low-exposure subgroup) |  |  |  |  |  |  |  | +67.5% | 67.5 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601)...” |  |

*Why est_4_4_text is the main estimate:* Dose-response subgroup analysis for low-exposure developers.

### est_4_5 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for High-exposure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_5_text | main | text | Within-subject difference (High-exposure subgroup) |  |  |  |  |  |  |  | +107.4% | 107.4 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “...while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545)...” |  |

*Why est_4_5_text is the main estimate:* Dose-response subgroup analysis for high-exposure developers.

### est_4_6 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on PR Description Length, for High-exposure vs Low-exposure

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_6_text | main | text | Difference of percent changes (High vs Low exposure) |  |  |  |  |  |  |  | +39.8 | 39.8 | interaction | percentage points |  |  |  |  |  |  | p. 6 ✓ “...a difference of+39.8 percentage points.” |  |

*Why est_4_6_text is the main estimate:* Interaction test for dose-response relationship.

### est_5_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Test File Ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_1_tbl3 | main | Table 3, col T reat. ∆, row Test File Ratio | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  | 0.021 | 0.021 |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” | p. 6 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” |

*Why est_5_1_tbl3 is the main estimate:* Within-subject baseline change, before Difference-in-Differences validation.

### est_5_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Test File Ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_2_tbl3 | main | Table 3, col Ctrl. ∆, row Test File Ratio | Within-subject difference (Control group) |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” |  |

*Why est_5_2_tbl3 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_5_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Test File Ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_3_tbl3 | main | Table 3, col DiD, row Test File Ratio | Difference-in-differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” |  |

*Why est_5_3_tbl3 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_6_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Co-change Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_1_tbl3 | supporting | Table 3, col T reat. ∆, row Co-change Rate | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  | 0.008 | 0.008 |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |
| est_6_1_text | robustness | text | Percent change based on medians |  | 0.15 |  |  | 0.2 |  |  | 33.3% | 33.3 | percent_change | percent |  |  | 0.008 | 0.008 |  |  | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |  |

### est_6_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Co-change Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_2_tbl3 | main | Table 3, col Ctrl. ∆, row Co-change Rate | Within-subject difference (Control group) |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” |  |

*Why est_6_2_tbl3 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_6_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Co-change Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_3_tbl3 | main | Table 3, col DiD, row Co-change Rate | Difference-in-differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” |  |

*Why est_6_3_tbl3 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_7_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Production-Conditioned Co-change Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1_tbl3 | supporting | Table 3, col T reat. ∆, row Prod. Co-change | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  | 0.01 | 0.010 |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |
| est_7_1_text | robustness | text | Percent change based on medians |  | 0.211 |  |  | 0.231 |  |  | +9.6% | 9.6 | percent_change | percent |  |  | 0.01 | 0.010 |  |  | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |  |

### est_7_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Production-Conditioned Co-change Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_2_tbl3 | main | Table 3, col Ctrl. ∆, row Prod. Co-change | Within-subject difference (Control group) |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” |  |

*Why est_7_2_tbl3 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_7_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Production-Conditioned Co-change Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_3_tbl3 | main | Table 3, col DiD, row Prod. Co-change | Difference-in-differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.006 | 0.006 |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” |  |

*Why est_7_3_tbl3 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_8_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Inline Review Comments, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_1_tbl4 | supporting | Table 4, col T reat. ∆, row Inline Comments | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | −1.00 | -1.0 | other |  |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |
| est_8_1_text | robustness | text | Percent change based on medians |  | 5.0 |  |  | 4.0 |  |  | −20.0% | -20.0 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |  |

### est_8_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Inline Review Comments, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_2_tbl4 | main | Table 4, col Ctrl. ∆, row Inline Comments | Within-subject difference (Control group) |  |  |  |  |  |  |  | +0.00 | 0.0 | other |  |  |  |  |  |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” |  |

*Why est_8_2_tbl4 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_8_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Inline Review Comments, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_3_tbl4 | main | Table 4, col DiD, row Inline Comments | Difference-in-differences |  |  |  |  |  |  |  | −1.00 | -1.0 | difference_in_differences |  |  |  | 0.649 | 0.649 |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” |  |

*Why est_8_3_tbl4 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_9_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Review Turnaround Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1_tbl4 | supporting | Table 4, col T reat. ∆, row Turnaround (h) | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | −1.59 | -1.59 | other | hours |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” | p. 8 ✓ “Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192)...” |
| est_9_1_text | robustness | text | Percent change based on medians |  | 20.43 |  |  | 16.75 |  |  | −18.0% | -18.0 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192)...” |  |

### est_9_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Review Turnaround Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_2_tbl4 | main | Table 4, col Ctrl. ∆, row Turnaround (h) | Within-subject difference (Control group) |  |  |  |  |  |  |  | −0.05 | -0.05 | other | hours |  |  |  |  |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” |  |

*Why est_9_2_tbl4 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_9_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Review Turnaround Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_3_tbl4 | main | Table 4, col DiD, row Turnaround (h) | Difference-in-differences |  |  |  |  |  |  |  | −1.54 | -1.54 | difference_in_differences | hours |  |  | 0.09 | 0.090 |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” |  |

*Why est_9_3_tbl4 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_10_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Changes Requested, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_1_tbl4 | supporting | Table 4, col T reat. ∆, row Changes Req’d | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | +0.00 | 0.0 | mean_difference |  |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” | p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” |
| est_10_1_text | robustness | text | Treatment-group levels |  | 3.5 |  |  | 2.6 |  |  |  |  |  |  |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” |  |

### est_10_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Changes Requested, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_2_tbl4 | main | Table 4, col Ctrl. ∆, row Changes Req’d | Within-subject difference (Control group) |  |  |  |  |  |  |  | +0.00 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” |  |

*Why est_10_2_tbl4 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_10_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Changes Requested, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_3_tbl4 | main | Table 4, col DiD, row Changes Req’d | Difference-in-differences |  |  |  |  |  |  |  | +0.00 | 0.0 | difference_in_differences |  |  |  | 0.828 | 0.828 |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” |  |

*Why est_10_3_tbl4 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

### est_11_1 — In Software development on GitHub, Treatment group post-adoption versus Treatment group pre-adoption on Approval Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_1_tbl4 | supporting | Table 4, col T reat. ∆, row Approval Rate | Within-subject difference (Treatment group) |  |  |  |  |  |  |  | +0.05 | 0.05 | mean_difference |  |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” | p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411)...” |
| est_11_1_text | robustness | text | Percent change based on means |  | 0.333 |  |  | 0.441 |  |  | +32.2% | 32.2 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411)...” |  |

### est_11_2 — In Software development on GitHub, Control group post-adoption versus Control group pre-adoption on Approval Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_2_tbl4 | main | Table 4, col Ctrl. ∆, row Approval Rate | Within-subject difference (Control group) |  |  |  |  |  |  |  | +0.00 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” |  |

*Why est_11_2_tbl4 is the main estimate:* Control group pre-post difference to establish baseline trends.

### est_11_3 — In Software development on GitHub, Treatment group post-adoption versus Control group post-adoption on Approval Rate, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_3_tbl4 | main | Table 4, col DiD, row Approval Rate | Difference-in-differences |  |  |  |  |  |  |  | +0.05 | 0.05 | difference_in_differences |  |  |  | 0.877 | 0.877 |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” |  |

*Why est_11_3_tbl4 is the main estimate:* Difference-in-differences is the primary causal design to isolate agent-related changes.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" [proposed: quasi-experimental design] (p. 3 ✓) |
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
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: developer behavior] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Observational study examining developer behavior before and after the natural adoption of AI coding agents in GitHub repositories, using a difference-in-differences design." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development on GitHub" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Analyzes changes in pull request size, testing discipline, and code review behavior." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Treatment group pre-adoption" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "developers across 103 repositories" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "No AI coding agents (pre-adoption period)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group post-adoption" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "developers across 103 repositories" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "AI coding agents" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "AI coding agents" (p. 1 ✓) |
| ai_role | "other" [proposed: autonomous collaborator] (p. 1 ✓) |
| is_agentic | true (p. 1 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group pre-adoption" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "control developers from repositories without agent activity" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 228 (p. 4 ✓) |
| arm_description | "No AI coding agents (pre-pseudo-adoption period)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control group post-adoption" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "control developers from repositories without agent activity" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 1 ✓) |
| n_arm | 228 (p. 4 ✓) |
| arm_description | "No AI coding agents (post-pseudo-adoption period)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 4 arm(s), 80 result row(s) (36 reference-arm rows, 58 marked main). Quotes found: 177/177.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col T reat. ∆, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.805 | Table 2, col T reat. ∆, row PR Size |
| T1 | C2 |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ctrl. ∆, row PR Size |
| T1 | C3 | C2 | PR Size | full sample |  | main | ✓ |  |  |  | −10.5 |  |  | Table 2, col Ctrl. ∆, row PR Size |
| T1 | C3 |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Size |
| T1 | T1 | C3 | PR Size | full sample |  | main | ✓ |  |  |  | +10.5 |  | 0.053 | Table 2, col DiD, row PR Size |
| T1 | C |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col T reat. ∆, row Files Changed |
| T1 | T1 | C | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.004 | Table 2, col T reat. ∆, row Files Changed |
| T1 | C2 |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ctrl. ∆, row Files Changed |
| T1 | C3 | C2 | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  |  | Table 2, col Ctrl. ∆, row Files Changed |
| T1 | C3 |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Files Changed |
| T1 | T1 | C3 | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.877 | Table 2, col DiD, row Files Changed |
| T1 | C |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col T reat. ∆, row Commits/PR |
| T1 | T1 | C | Commits per PR | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.022 | Table 2, col T reat. ∆, row Commits/PR |
| T1 | C2 |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ctrl. ∆, row Commits/PR |
| T1 | C3 | C2 | Commits per PR | full sample |  | main | ✓ |  |  |  | +0.0 |  |  | Table 2, col Ctrl. ∆, row Commits/PR |
| T1 | C3 |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Commits/PR |
| T1 | T1 | C3 | Commits per PR | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.836 | Table 2, col DiD, row Commits/PR |
| T1 | T1 | C | PR Description Length | full sample |  | supporting |  |  |  |  | +121.5 |  | <0.001 | Table 2, col T reat. ∆, row PR Description |
| T1 | C |  | PR Description Length | full sample |  | reference |  |  | 304.0 |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | full sample |  | robustness |  |  | 537.5 |  | +76.8% |  | < 0.001 | text |
| T1 | T1 | C | PR Description Length | full sample |  | robustness |  |  |  |  | +117 |  |  | text |
| T1 | C2 |  | PR Description Length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Ctrl. ∆, row PR Description |
| T1 | C3 | C2 | PR Description Length | full sample |  | main | ✓ |  |  |  | +0.0 |  |  | Table 2, col Ctrl. ∆, row PR Description |
| T1 | C3 |  | PR Description Length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Description |
| T1 | T1 | C3 | PR Description Length | full sample |  | main | ✓ |  |  |  | +121.5 |  | <0.001 | Table 2, col DiD, row PR Description |
| T1 | C |  | PR Description Length | Low-exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | Low-exposure |  | main | ✓ |  |  |  | +67.5% |  | < 0.001 | text |
| T1 | C |  | PR Description Length | High-exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | High-exposure |  | main | ✓ |  |  |  | +107.4% |  | < 0.001 | text |
| T1 | C |  | PR Description Length | High-exposure vs Low-exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | High-exposure vs Low-exposure |  | main | ✓ |  |  |  | +39.8 |  |  | text |
| T1 | C |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col T reat. ∆, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.0 |  | 0.021 | Table 3, col T reat. ∆, row Test File Ratio |
| T1 | C2 |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Ctrl. ∆, row Test File Ratio |
| T1 | C3 | C2 | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.0 |  |  | Table 3, col Ctrl. ∆, row Test File Ratio |
| T1 | C3 |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | C3 | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | C | Co-change Rate | full sample |  | supporting |  |  |  |  | 0.0 |  | 0.008 | Table 3, col T reat. ∆, row Co-change Rate |
| T1 | C |  | Co-change Rate | full sample |  | reference |  |  | 0.15 |  |  |  |  | text |
| T1 | T1 | C | Co-change Rate | full sample |  | robustness |  |  | 0.2 |  | 33.3% |  | 0.008 | text |
| T1 | C2 |  | Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Ctrl. ∆, row Co-change Rate |
| T1 | C3 | C2 | Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  |  | Table 3, col Ctrl. ∆, row Co-change Rate |
| T1 | C3 |  | Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | C3 | Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | supporting |  |  |  |  | 0.0 |  | 0.01 | Table 3, col T reat. ∆, row Prod. Co-change |
| T1 | C |  | Production-Conditioned Co-change Rate | full sample |  | reference |  |  | 0.211 |  |  |  |  | text |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | robustness |  |  | 0.231 |  | +9.6% |  | 0.01 | text |
| T1 | C2 |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col Ctrl. ∆, row Prod. Co-change |
| T1 | C3 | C2 | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  |  | Table 3, col Ctrl. ∆, row Prod. Co-change |
| T1 | C3 |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | C3 | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | 0.006 | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | C | Inline Review Comments | full sample |  | supporting |  |  |  |  | −1.00 |  | < 0.001 | Table 4, col T reat. ∆, row Inline Comments |
| T1 | C |  | Inline Review Comments | full sample |  | reference |  |  | 5.0 |  |  |  |  | text |
| T1 | T1 | C | Inline Review Comments | full sample |  | robustness |  |  | 4.0 |  | −20.0% |  | < 0.001 | text |
| T1 | C2 |  | Inline Review Comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Ctrl. ∆, row Inline Comments |
| T1 | C3 | C2 | Inline Review Comments | full sample |  | main | ✓ |  |  |  | +0.00 |  |  | Table 4, col Ctrl. ∆, row Inline Comments |
| T1 | C3 |  | Inline Review Comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Inline Comments |
| T1 | T1 | C3 | Inline Review Comments | full sample |  | main | ✓ |  |  |  | −1.00 |  | 0.649 | Table 4, col DiD, row Inline Comments |
| T1 | T1 | C | Review Turnaround Time | full sample |  | supporting |  |  |  |  | −1.59 |  | < 0.001 | Table 4, col T reat. ∆, row Turnaround (h) |
| T1 | C |  | Review Turnaround Time | full sample |  | reference |  |  | 20.43 |  |  |  |  | text |
| T1 | T1 | C | Review Turnaround Time | full sample |  | robustness |  |  | 16.75 |  | −18.0% |  | < 0.001 | text |
| T1 | C2 |  | Review Turnaround Time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Ctrl. ∆, row Turnaround (h) |
| T1 | C3 | C2 | Review Turnaround Time | full sample |  | main | ✓ |  |  |  | −0.05 |  |  | Table 4, col Ctrl. ∆, row Turnaround (h) |
| T1 | C3 |  | Review Turnaround Time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | C3 | Review Turnaround Time | full sample |  | main | ✓ |  |  |  | −1.54 |  | 0.09 | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | C | Changes Requested | full sample |  | supporting |  |  |  |  | +0.00 |  | < 0.001 | Table 4, col T reat. ∆, row Changes Req’d |
| T1 | C |  | Changes Requested | full sample |  | reference |  |  | 3.5 |  |  |  |  | text |
| T1 | T1 | C | Changes Requested | full sample |  | robustness |  |  | 2.6 |  |  |  | < 0.001 | text |
| T1 | C2 |  | Changes Requested | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Ctrl. ∆, row Changes Req’d |
| T1 | C3 | C2 | Changes Requested | full sample |  | main | ✓ |  |  |  | +0.00 |  |  | Table 4, col Ctrl. ∆, row Changes Req’d |
| T1 | C3 |  | Changes Requested | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | C3 | Changes Requested | full sample |  | main | ✓ |  |  |  | +0.00 |  | 0.828 | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | C | Approval Rate | full sample |  | supporting |  |  |  |  | +0.05 |  | < 0.001 | Table 4, col T reat. ∆, row Approval Rate |
| T1 | C |  | Approval Rate | full sample |  | reference |  |  | 0.333 |  |  |  |  | text |
| T1 | T1 | C | Approval Rate | full sample |  | robustness |  |  | 0.441 |  | +32.2% |  | < 0.001 | text |
| T1 | C2 |  | Approval Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col Ctrl. ∆, row Approval Rate |
| T1 | C3 | C2 | Approval Rate | full sample |  | main | ✓ |  |  |  | +0.00 |  |  | Table 4, col Ctrl. ∆, row Approval Rate |
| T1 | C3 |  | Approval Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Approval Rate |
| T1 | T1 | C3 | Approval Rate | full sample |  | main | ✓ |  |  |  | +0.05 |  | 0.877 | Table 4, col DiD, row Approval Rate |

### Checks: 1 failing, 31 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 897 does not appear in its quote
- **warn** `estimates[est_1_1_tbl2]` number_not_in_source_row: p_value = 0.805 is not in the cited row “PR Size” nor its SE row
- **warn** `estimates[est_9_1_tbl4]` number_not_in_source_row: p_value = 0.001 is not in the cited row “Turnaround (h)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[5]` exhibit_column_unreferenced: column “r” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “r” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “r” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 4 is never cited although the panel is in use
- **warn** `estimands[est_4_1]` no_main: 3 estimates, none marked main
- **warn** `estimands[est_6_1]` no_main: 2 estimates, none marked main
- **warn** `estimands[est_7_1]` no_main: 2 estimates, none marked main
- **warn** `estimands[est_8_1]` no_main: 2 estimates, none marked main
- **warn** `estimands[est_9_1]` no_main: 2 estimates, none marked main
- **warn** `estimands[est_10_1]` no_main: 2 estimates, none marked main
- **warn** `estimands[est_11_1]` no_main: 2 estimates, none marked main
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on out_1
- **warn** `estimates[est_4_1_tbl2]` duplicate_numbers_across_estimands: the same numbers (effect_value = 121.5, p_value = 0.001) under estimands est_4_1, est_4_3: est_4_1_tbl2, est_4_3_tbl2
- **warn** `estimates[est_5_3_tbl3]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0, p_value = 0.001) under estimands est_10_1, est_5_3, est_6_3: est_5_3_tbl3, est_6_3_tbl3, est_10_1_tbl4

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 4; outcomes 11 of 11
- estimands: 14 in both runs, 22 only here, 11 only in r2
- estimates: 8 stable, 17 with a differing field, 19 without a counterpart in r2, 11 extra in r2 (11 matched by their cell under another estimand)
- design cells equal: study 14/14, tasks 4/4, arms 21/24
- design cells over 0 runs and the primary: 45 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_1_1_tbl2: run r2 gives p_value=None, role=supporting
- `tasks[0].results[7]`: estimate est_2_1_tbl2: run r2 gives p_value=None, role=supporting
- `tasks[0].results[9]`: estimate est_2_2_tbl2: run r2 gives p_value=0.877
- `tasks[0].results[13]`: estimate est_3_1_tbl2: run r2 gives p_value=None, role=supporting
- `tasks[0].results[15]`: estimate est_3_2_tbl2: run r2 gives p_value=0.836
- `tasks[0].results[18]`: estimate est_4_1_tbl2: run r2 gives p_value=None
- `tasks[0].results[33]`: estimate est_5_1_tbl3: run r2 gives p_value=None, role=supporting
- `tasks[0].results[35]`: estimate est_5_2_tbl3: run r2 gives p_value=0.001
- `tasks[0].results[38]`: estimate est_6_1_tbl3: run r2 gives p_value=None
- `tasks[0].results[42]`: estimate est_6_2_tbl3: run r2 gives p_value=0.001
- `tasks[0].results[45]`: estimate est_7_1_tbl3: run r2 gives p_value=None
- `tasks[0].results[49]`: estimate est_7_2_tbl3: run r2 gives p_value=0.006
- `tasks[0].results[52]`: estimate est_8_1_tbl4: run r2 gives p_value=None
- `tasks[0].results[59]`: estimate est_9_1_tbl4: run r2 gives p_value=None
- `tasks[0].results[66]`: estimate est_10_1_tbl4: run r2 gives p_value=None
- `tasks[0].results[70]`: estimate est_10_2_tbl4: run r2 gives p_value=0.828
- `tasks[0].results[73]`: estimate est_11_1_tbl4: run r2 gives p_value=None
- `study.preregistered`: 'not_stated' by 2 of 3 readings; also None (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].ai_role`: 'other' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[2].control_type`: 'no_ai_prior' by 2 of 3 readings; also no_ai_concurrent (1)
