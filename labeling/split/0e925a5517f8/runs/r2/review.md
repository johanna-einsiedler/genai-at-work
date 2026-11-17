# Split extraction, a trial — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Four passes run 2026-11-17 04:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 65,861 input and 79,513 output tokens, about $1.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Developer behavior before and after AI agent adoption | A longitudinal study analyzing developer behavior in GitHub repositories before and after the adoption of AI coding agents, comparing treatment repositories with control repositories without agent activity. | 897 developers (669 treatment, 228 control) | p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-adoption Treatment | Development before observable AI agent adoption | Treatment developers before adoption | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request” |
| T1 | T1 |  |  | Post-adoption Treatment | Sustained collaboration with AI coding agents (post-adoption) | Treatment developers after adoption | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 7 ✓ “The proportion of PRs that include both production and test changes rises, indicating that developers are more likely to couple code changes with corresponding test updates after agent adoption.” |
| C2 | T1 | yes | no_ai_concurrent | Control Developers | Development in repositories without agent activity | Control developers | 228 | p. 4 ✓ “and 228 pairs from 148 control repositories.” | p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | PR Size |  | neutral | performance | other | productivity_time | worker | Median per developer per period | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O2 | Files Changed | files | neutral | performance | output_count | productivity_time | worker | Median per developer per period | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O3 | Commits per PR | commits | neutral | performance | output_count | productivity_time | worker | Median per developer per period | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O4 | PR Description Length | characters | up | performance | other | other | worker | Median characters per developer per period | p. 5 ✓ “Additionally, PR Description Length shows the largest effect among all coding effort metrics.” |
| O5 | Test File Ratio | proportion | up | performance | other | productivity_quality | worker | Mean proportion of PRs with test files per developer per period | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| O6 | Co-change Rate | proportion | up | performance | other | productivity_quality | worker | Mean proportion per developer per period | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| O7 | Production-Conditioned Co-change Rate | proportion | up | performance | other | productivity_quality | worker | Mean proportion per developer per period | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| O8 | Inline Review Comments | comments | up | behaviour |  | other | worker | Median per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| O9 | Review Turnaround Time | hours | down | performance | duration | productivity_time | worker | Median hours per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| O10 | Changes Requested Ratio | proportion | up | behaviour |  | other | worker | Mean proportion per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| O11 | Approval Rate | proportion | neutral | behaviour |  | other | worker | Mean proportion per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Table 5, Figure 2 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Size, for full sample. | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible). The near-equal split between developers who increase versus decrease PR size” |
| E2 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on PR Size, for full sample. | p. 9 ✓ “PR size remains stable under both within-subject and DiD analyses, while files changed and commits per PR show within-subject differences that disappear under DiD validation” |
| E3 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Table 5, Figure 2 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Files Changed, for full sample. | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences” |
| E4 | T1 | T1 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Files Changed, for full sample. | p. 5 ✓ “However, this same pattern is observed among control developers in the DiD analysis (Table 2), indicating that it reflects broader ecosystem trends rather than agent-associated effects.” |
| E5 | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Table 5, Figure 2 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Commits per PR, for full sample. | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences” |
| E6 | T1 | T1 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Commits per PR, for full sample. | p. 5 ✓ “However, this same pattern is observed among control developers in the DiD analysis (Table 2), indicating that it reflects broader ecosystem trends rather than agent-associated effects.” |
| E7 | T1 | T1 vs C | O4 | full sample |  | pre_vs_post |  | Table 5, Figure 2 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for full sample. | p. 5 ✓ “Additionally, PR Description Length shows the largest effect among all coding effort metrics. The median increases from 304.0 to 537.5 characters” |
| E8 | T1 | T1 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on PR Description Length, for full sample. | p. 5 ✓ “The DiD analysis refines the within-subject findings: only PR description length remains significant when compared against the control group.” |
| E9 | T1 | T1 vs C | O4 | low agent exposure |  | pre_vs_post |  |  | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for low agent exposure. | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545)” |
| E10 | T1 | T1 vs C | O4 | high agent exposure |  | pre_vs_post |  |  | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for high agent exposure. | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545)” |
| E11 | T1 | T1 vs C | O4 | high vs low agent exposure |  | ai_vs_no_ai |  |  | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for high vs low agent exposure. | p. 6 ✓ “The significant difference between low- and high-exposure repositories indicates that the effect scales with agent exposure, supporting the interpretation of behavioral adaptation rather than incidental template reuse.” |
| E12 | T1 | T1 vs C | O5 | full sample |  | pre_vs_post |  | Table 5, Figure 3 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Test File Ratio, for full sample. | p. 6 ✓ “The median test file ratio is zero in both periods... Nevertheless, a statistically significant difference is observed (pad j = 0.021, r = 0.203, small).” |
| E13 | T1 | T1 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Test File Ratio, for full sample. | p. 7 ✓ “All three testing metrics remain significant after DiD validation, suggesting that the observed improvements are more strongly associated with agent adoption than broader ecosystem trends.” |
| E14 | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Table 5, Figure 3 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Co-change Rate, for full sample. | p. 7 ✓ “Similarly, Co-change Rate: The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |
| E15 | T1 | T1 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Co-change Rate, for full sample. | p. 7 ✓ “All three testing metrics remain significant after DiD validation, suggesting that the observed improvements are more strongly associated with agent adoption than broader ecosystem trends.” |
| E16 | T1 | T1 vs C | O7 | full sample |  | pre_vs_post |  | Table 5, Figure 3 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Production-Conditioned Co-change Rate, for full sample. | p. 7 ✓ “Additionally, Production-Conditioned Co-change Rate: When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231” |
| E17 | T1 | T1 vs C2 | O7 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Production-Conditioned Co-change Rate, for full sample. | p. 7 ✓ “All three testing metrics remain significant after DiD validation, suggesting that the observed improvements are more strongly associated with agent adoption than broader ecosystem trends.” |
| E18 | T1 | T1 vs C | O8 | full sample |  | pre_vs_post |  | Table 5, Figure 4 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Inline Review Comments, for full sample. | p. 8 ✓ “Inline Review Comments. The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j < 0.001, r = 0.244).” |
| E19 | T1 | T1 vs C2 | O8 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Inline Review Comments, for full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers, including fewer comments, faster reviews, and higher approval rates.” |
| E20 | T1 | T1 vs C | O9 | full sample |  | pre_vs_post |  | Table 5, Figure 4 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Review Turnaround Time, for full sample. | p. 8 ✓ “Review Turnaround Time: Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j < 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” |
| E21 | T1 | T1 vs C2 | O9 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Review Turnaround Time, for full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers, including fewer comments, faster reviews, and higher approval rates.” |
| E22 | T1 | T1 vs C | O10 | full sample |  | pre_vs_post |  | Table 5, Figure 4 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Changes Requested Ratio, for full sample. | p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines (3.5% → 2.6%, pad j < 0.001, r = 0.259).” |
| E23 | T1 | T1 vs C2 | O10 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Changes Requested Ratio, for full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers, including fewer comments, faster reviews, and higher approval rates.” |
| E24 | T1 | T1 vs C | O11 | full sample |  | pre_vs_post |  | Table 5, Figure 4 | In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Approval Rate, for full sample. | p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441 (+32.2%, pad j < 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” |
| E25 | T1 | T1 vs C2 | O11 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Task 1, Post-adoption Treatment versus Control Developers on Approval Rate, for full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers, including fewer comments, faster reviews, and higher approval rates.” |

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

Line plot of pre-adoption trends.

### Figure 2 (p. 6) — Distribution of coding effort metrics before and after agent adoption.

Violin or box plots showing distribution of coding metrics.

### Figure 3 (p. 7) — Distribution of testing discipline metrics before and after agent adoption.

Violin or box plots showing testing metrics distribution.

### Figure 4 (p. 8) — Distribution of review behavior metrics before and after agent adoption.

Violin or box plots showing review behavior metrics distribution.

### Numbers stated in the text

- p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” — Study sample size.
- p. 3 ✓ “To distinguish agent-related changes from broader temporal trends, we compare 103 treatment repositories with 148 control repositories that contain no agent activity.” — Repositories compared in the study.
- p. 3 ✓ “We retain repositories that exhibit sustained agent activity spanning at least 90 calendar days, defined as a minimum of 90 days between the first and last agent-authored pull request, contain human-authored merged PRs in both pre- and post-adoption periods, and include at least one qualifying developer, yielding 103 treatment repositories.” — Filtering criteria and final treatment repository count.
- p. 3 ✓ “We retain developers who contributed at least five merged PRs in both periods within the same repository, a threshold chosen to balance statistical stability with sample retention.” — Filtering criterion for developers.
- p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” — Sample size for the control group.
- p. 3 ✓ “To ensure data reliability, we remove invalid timestamps, exclude review turnaround times exceeding 720 hours (30 days), and retain only reviewers active in both periods.” — Data filtration rules.
- p. 3 ✓ “Coding-related metrics are filtered to reduce the influence of extreme values, and when developer-period groups exceed 20 PRs, we randomly subsample 20 to balance statistical stability and computational cost.” — Handling large developer-period groups.
- p. 4 ✓ “We operationalize developer behavior using 11 metrics across three dimensions, aggregating all measures per developer per period using medians for volume-based metrics and means for proportions.” — Number of metrics defining developer behavior.
- p. 4 ✓ “To further reduce selection bias between treatment and control repositories, we perform one-to-one nearest-neighbor propensity-score matching [18] based on programming language and log star count (caliper 0.2 standard deviations), achieving 83.2% language overlap and a median log star-distance of 0.52.” — Matching algorithm parameters and outcomes.
- p. 4 ✓ “We also conduct a dose-response analysis by dividing repositories according to the median level of agent activity (14 PRs) to examine whether stronger agent exposure is associated with larger behavioral changes.” — Cut-off used for defining dose-response groups.
- p. 4 ✓ “All p-values are adjusted using the Benjamini–Hochberg [4] procedure across 11 tests (α= 0.05).” — Parameters for significance testing adjustment.
- p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” — Final study dataset sizes.
- p. 5 ✓ “Across our analyses, seven of ten within-subject significant findings do not survive DiD validation, corresponding to a potential 70% misattribution rate for within-subject-only designs in this setting.” — Proportion of non-surviving significant findings.
- p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” — Within-subject effect sizes for PR Size.
- p. 5 ✓ “The near-equal split between developers who increase versus decrease PR size (49.8% vs. 50.2%) indicates the absence of any systematic directional shift.” — Directional shift percentage for PR Size.
- p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” — Significance metrics for Files Changed and Commits per PR.
- p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” — Effect size and increase in PR Description length.
- p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” — Difference-in-Differences effect in PR descriptions.
- p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601), while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545), a difference of+39.8 percentage points.” — Dose-response impacts on description length.
- p. 6 ✓ “The median test file ratio is zero in both periods, indicating that most developers do not include test files in the majority of their PRs. Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” — Within-subject effect for Test File Ratio.
- p. 6 ✓ “Although only 16.9% of developers increase their test file ratio, the magnitude of those increases is sufficient to produce a meaningful rank-based effect, suggesting that testing improvements are concentrated within a subset of developers rather than uniformly across the population.” — Proportion of developers showing increase in test file ratio.
- p. 7 ✓ “Similarly,Co-change Rate: The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” — Within-subject changes in Co-change Rate.
- p. 7 ✓ “Additionally,Production-Conditioned Co-change Rate: When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” — Within-subject changes in Production-Conditioned Co-change rate.
- p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” — Effect size and shift in number of inline comments.
- p. 8 ✓ “Only 34.8% of reviewers increase their commenting activity, indicating a broad reduction in review detail after adoption.” — Proportion of reviewers increasing inline comments.
- p. 8 ✓ “Review Turnaround Time:Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” — Metrics on turnaround time reduction.
- p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” — Shift in reviews requesting changes.
- p. 8 ✓ “Only 18.2% of reviewers increase their rate of requesting changes, indicating that most reviewers become less strict in enforcing revisions.” — Percentage of reviewers requesting more changes.
- p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” — Increase in the approval rate of PRs.
- p. 8 ✓ “A majority of reviewers (60.2%) approve a higher proportion of PRs after adoption, reinforcing the shift toward more permissive review practices.” — Proportion of reviewers approving more PRs.
- p. 8 ✓ “All DiD effect sizes are negligible (|r|≤0.039 for three metrics).” — Summary of DiD effect size limits for review behavior.
- p. 9 ✓ “Because our analysis includes only reviewers active in both periods (n = 532), the findings likely represent conservative estimates of changes in review behavior.” — Number of active reviewers included.
- p. 9 ✓ “For example, 65.3% of developers increase PR description length after adoption, whereas 34.7% decrease it; similarly, 34.8% increase inline review comments while 65.2% decrease them.” — Behavioral heterogeneity in review and PR description shifts.
- p. 9 ✓ “Developers in high-exposure repositories increase PR description length by+107.4%, compared with +67.5% in low-exposure repositories, indicating that the magnitude of the effect scales with agent usage.” — Impact scale relative to high vs low agent exposure.
- p. 11 ✓ “This study examined whether AI coding agent adoption changes how developers code, test, and review using a longitudinal within-subject design with comparative validation across 669 developer–repository pairs.” — Summary size of the developer–repository pairs.

## c. The estimates mapped to the estimands

### E1 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Size, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_est1 | main | Table 5, col r, row PR Size | Within-subject pre vs post comparison |  |  |  |  |  |  |  | 0.011 | 0.011 | other |  |  |  | 0.805 | 0.805 |  |  | p. 10 ✓ “RQ1 \| PR Size \| 0.805 \| 0.011 \| 0.053 \| 0/4 \| No effect” | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |
| E1_est2 | supporting | Table 2, col T reat. ∆, row PR Size | Within-subject pre vs post median difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” |  |

*Why E1_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its p-value and effect statistic.

### E2 — In Task 1, Post-adoption Treatment versus Control Developers on PR Size, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_est1 | main | Table 2, col DiD, row PR Size | Difference-in-Differences |  |  |  |  |  |  |  | +10.5 | 10.5 | difference_in_differences |  |  |  | 0.053 | 0.053 |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” |  |
| E2_est2 | supporting | Table 5, col p DiD, row PR Size | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.053 | 0.053 |  |  | p. 10 ✓ “RQ1 \| PR Size \| 0.805 \| 0.011 \| 0.053 \| 0/4 \| No effect” |  |

*Why E2_est1 is the main estimate:* Main table reporting Difference-in-Differences results for coding effort.

### E3 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Files Changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_est1 | main | Table 5, col r, row Files Changed | Within-subject pre vs post comparison |  |  |  |  |  |  |  | 0.154 | 0.154 | other |  |  |  | 0.004 | 0.004 |  |  | p. 10 ✓ “RQ1 \| Files Changed \| 0.004 \| 0.154 \| 0.877 \| 1/4 \| Ecosystem trend” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| E3_est2 | supporting | Table 2, col T reat. ∆, row Files Changed | Within-subject pre vs post median difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” |  |

*Why E3_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its p-value.

### E4 — In Task 1, Post-adoption Treatment versus Control Developers on Files Changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_est1 | main | Table 2, col DiD, row Files Changed | Difference-in-Differences |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences |  |  |  | 0.877 | 0.877 |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” |  |
| E4_est2 | supporting | Table 5, col p DiD, row Files Changed | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.877 | 0.877 |  |  | p. 10 ✓ “RQ1 \| Files Changed \| 0.004 \| 0.154 \| 0.877 \| 1/4 \| Ecosystem trend” |  |

*Why E4_est1 is the main estimate:* Main table reporting Difference-in-Differences results.

### E5 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Commits per PR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_est1 | main | Table 5, col r, row Commits/PR | Within-subject pre vs post comparison |  |  |  |  |  |  |  | 0.121 | 0.121 | other |  |  |  | 0.022 | 0.022 |  |  | p. 10 ✓ “RQ1 \| Commits/PR \| 0.022 \| 0.121 \| 0.836 \| 1/4 \| Ecosystem trend” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| E5_est2 | supporting | Table 2, col T reat. ∆, row Commits/PR | Within-subject pre vs post median difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” |  |

*Why E5_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its p-value.

### E6 — In Task 1, Post-adoption Treatment versus Control Developers on Commits per PR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_est1 | main | Table 2, col DiD, row Commits/PR | Difference-in-Differences |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences |  |  |  | 0.836 | 0.836 |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” |  |
| E6_est2 | supporting | Table 5, col p DiD, row Commits/PR | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.836 | 0.836 |  |  | p. 10 ✓ “RQ1 \| Commits/PR \| 0.022 \| 0.121 \| 0.836 \| 1/4 \| Ecosystem trend” |  |

*Why E6_est1 is the main estimate:* Main table reporting Difference-in-Differences results.

### E7 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_est1 | main | Table 5, col r, row PR Description | Within-subject pre vs post comparison |  | 304.0 |  |  | 537.5 |  |  | 0.561 | 0.561 | other |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ1 \| PR Description \| <.001 \| 0.561 \| <.001 \| 4/4 \| agent-associated (large)” | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |
| E7_est2 | supporting | Table 2, col T reat. ∆, row PR Description | Within-subject pre vs post median difference |  |  |  |  |  |  |  | +121.5 | 121.5 | mean_difference | characters |  |  |  |  |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” | p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters” |

*Why E7_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and stating pre- and post-medians.

### E8 — In Task 1, Post-adoption Treatment versus Control Developers on PR Description Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_est1 | main | Table 2, col DiD, row PR Description | Difference-in-Differences |  |  |  |  |  |  |  | +121.5 | 121.5 | difference_in_differences | characters |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” | p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” |
| E8_est2 | supporting | Table 5, col p DiD, row PR Description | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ1 \| PR Description \| <.001 \| 0.561 \| <.001 \| 4/4 \| agent-associated (large)” |  |

*Why E8_est1 is the main estimate:* Main table reporting Difference-in-Differences results with text explicitly quoting the DiD statistics.

### E9 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for low agent exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_est1 | main | text | Within-subject pre vs post comparison for low exposure subgroup |  |  |  |  |  |  |  | +67.5 | 67.5 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601)” |  |

*Why E9_est1 is the main estimate:* Reported only in the text.

### E10 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for high agent exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_est1 | main | text | Within-subject pre vs post comparison for high exposure subgroup |  |  |  |  |  |  |  | +107.4 | 107.4 | percent_change | percent |  |  | 0.001 | < 0.001 |  |  | p. 6 ✓ “while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545)” |  |

*Why E10_est1 is the main estimate:* Reported only in the text.

### E11 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on PR Description Length, for high vs low agent exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_est1 | main | text | Difference in within-subject changes between high and low exposure subgroups |  |  |  |  |  |  |  | +39.8 | 39.8 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 6 ✓ “a difference of+39.8 percentage points.” |  |

*Why E11_est1 is the main estimate:* Reported only in the text.

### E12 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Test File Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_est1 | main | Table 5, col r, row Test File Ratio | Within-subject pre vs post comparison |  | 0.0 |  |  | 0.0 |  |  | 0.203 | 0.203 | other |  |  |  | 0.021 | 0.021 |  |  | p. 10 ✓ “RQ2 \| Test File Ratio \| 0.021 \| 0.203 \| <.001 \| 3/4 \| agent-associated (small)” | p. 6 ✓ “The median test file ratio is zero in both periods, indicating that most developers do not include test files in the majority of their PRs. Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” |
| E12_est2 | supporting | Table 3, col T reat. ∆, row Test File Ratio | Within-subject pre vs post median difference |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” |  |

*Why E12_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and reporting levels.

### E13 — In Task 1, Post-adoption Treatment versus Control Developers on Test File Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_est1 | main | Table 3, col DiD, row Test File Ratio | Difference-in-Differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” |  |
| E13_est2 | supporting | Table 5, col p DiD, row Test File Ratio | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ2 \| Test File Ratio \| 0.021 \| 0.203 \| <.001 \| 3/4 \| agent-associated (small)” |  |

*Why E13_est1 is the main estimate:* Main table reporting Difference-in-Differences results for testing discipline.

### E14 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_est1 | main | Table 5, col r, row Co-change Rate | Within-subject pre vs post comparison |  | 0.15 |  |  | 0.2 |  |  | 0.144 | 0.144 | other |  |  |  | 0.008 | 0.008 |  |  | p. 10 ✓ “RQ2 \| Co-change Rate \| 0.008 \| 0.144 \| <.001 \| 4/4 \| agent-associated (small)” | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |
| E14_est2 | supporting | Table 3, col T reat. ∆, row Co-change Rate | Within-subject pre vs post median difference |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” |  |

*Why E14_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and levels.

### E15 — In Task 1, Post-adoption Treatment versus Control Developers on Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_est1 | main | Table 3, col DiD, row Co-change Rate | Difference-in-Differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” |  |
| E15_est2 | supporting | Table 5, col p DiD, row Co-change Rate | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ2 \| Co-change Rate \| 0.008 \| 0.144 \| <.001 \| 4/4 \| agent-associated (small)” |  |

*Why E15_est1 is the main estimate:* Main table reporting Difference-in-Differences results.

### E16 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Production-Conditioned Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_est1 | main | Table 5, col r, row Prod. Co-change | Within-subject pre vs post comparison |  | 0.211 |  |  | 0.231 |  |  | 0.137 | 0.137 | other |  |  |  | 0.01 | 0.010 |  |  | p. 10 ✓ “RQ2 \| Prod. Co-change \| 0.010 \| 0.137 \| 0.006 \| 3/4 \| agent-associated (small)” | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |
| E16_est2 | supporting | Table 3, col T reat. ∆, row Prod. Co-change | Within-subject pre vs post median difference |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” |  |

*Why E16_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and levels.

### E17 — In Task 1, Post-adoption Treatment versus Control Developers on Production-Conditioned Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_est1 | main | Table 3, col DiD, row Prod. Co-change | Difference-in-Differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.006 | 0.006 |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” |  |
| E17_est2 | supporting | Table 5, col p DiD, row Prod. Co-change | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.006 | 0.006 |  |  | p. 10 ✓ “RQ2 \| Prod. Co-change \| 0.010 \| 0.137 \| 0.006 \| 3/4 \| agent-associated (small)” |  |

*Why E17_est1 is the main estimate:* Main table reporting Difference-in-Differences results.

### E18 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Inline Review Comments, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_est1 | main | Table 5, col r, row Inline Comments | Within-subject pre vs post comparison |  | 5.0 |  |  | 4.0 |  |  | 0.244 | 0.244 | other |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Inline Comments \| <.001 \| 0.244 \| 0.649 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |
| E18_est2 | supporting | Table 4, col T reat. ∆, row Inline Comments | Within-subject pre vs post median difference |  |  |  |  |  |  |  | −1.00 | -1.0 | mean_difference | comments |  |  |  |  |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” |  |

*Why E18_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and levels.

### E19 — In Task 1, Post-adoption Treatment versus Control Developers on Inline Review Comments, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_est1 | main | Table 4, col DiD, row Inline Comments | Difference-in-Differences |  |  |  |  |  |  |  | −1.00 | -1.0 | difference_in_differences | comments |  |  | 0.649 | 0.649 |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” |  |
| E19_est2 | supporting | Table 5, col p DiD, row Inline Comments | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.649 | 0.649 |  |  | p. 10 ✓ “RQ3 \| Inline Comments \| <.001 \| 0.244 \| 0.649 \| 1/4 \| Ecosystem trend” |  |

*Why E19_est1 is the main estimate:* Main table reporting Difference-in-Differences results for review behavior.

### E20 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Review Turnaround Time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_est1 | main | Table 5, col r, row Turnaround | Within-subject pre vs post comparison |  | 20.43 |  |  | 16.75 |  |  | 0.192 | 0.192 | other |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Turnaround \| <.001 \| 0.192 \| 0.090 \| 2/4 \| Ecosystem trend” | p. 8 ✓ “Review Turnaround Time:Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192)” |
| E20_est2 | supporting | Table 4, col T reat. ∆, row Turnaround (h) | Within-subject pre vs post median difference |  |  |  |  |  |  |  | −1.59 | -1.59 | mean_difference | hours |  |  |  |  |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” |  |

*Why E20_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and levels.

### E21 — In Task 1, Post-adoption Treatment versus Control Developers on Review Turnaround Time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_est1 | main | Table 4, col DiD, row Turnaround (h) | Difference-in-Differences |  |  |  |  |  |  |  | −1.54 | -1.54 | difference_in_differences | hours |  |  | 0.09 | 0.090 |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” | p. 8 ✓ “Turnaround time shows the largest treatment–control difference (−1.54 hours) but does not survive multiple testing correction (pad j = 0.090).” |
| E21_est2 | supporting | Table 5, col p DiD, row Turnaround | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.09 | 0.090 |  |  | p. 10 ✓ “RQ3 \| Turnaround \| <.001 \| 0.192 \| 0.090 \| 2/4 \| Ecosystem trend” |  |

*Why E21_est1 is the main estimate:* Main table reporting Difference-in-Differences results for review behavior.

### E22 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Changes Requested Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_est1 | main | Table 5, col r, row Changes Req’d | Within-subject pre vs post comparison |  | 0.035 |  |  | 0.026 |  |  | 0.259 | 0.259 | other |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Changes Req’d \| <.001 \| 0.259 \| 0.828 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” |
| E22_est2 | supporting | Table 4, col T reat. ∆, row Changes Req’d | Within-subject pre vs post median difference |  |  |  |  |  |  |  | +0.00 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” |  |

*Why E22_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and levels.

### E23 — In Task 1, Post-adoption Treatment versus Control Developers on Changes Requested Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_est1 | main | Table 4, col DiD, row Changes Req’d | Difference-in-Differences |  |  |  |  |  |  |  | +0.00 | 0.0 | difference_in_differences |  |  |  | 0.828 | 0.828 |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” |  |
| E23_est2 | supporting | Table 5, col p DiD, row Changes Req’d | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.828 | 0.828 |  |  | p. 10 ✓ “RQ3 \| Changes Req’d \| <.001 \| 0.259 \| 0.828 \| 1/4 \| Ecosystem trend” |  |

*Why E23_est1 is the main estimate:* Main table reporting Difference-in-Differences results.

### E24 — In Task 1, Post-adoption Treatment versus Pre-adoption Treatment on Approval Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_est1 | main | Table 5, col r, row Approval Rate | Within-subject pre vs post comparison |  | 0.333 |  |  | 0.441 |  |  | 0.411 | 0.411 | other |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Approval Rate \| <.001 \| 0.411 \| 0.877 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” |
| E24_est2 | supporting | Table 4, col T reat. ∆, row Approval Rate | Within-subject pre vs post median difference |  |  |  |  |  |  |  | +0.05 | 0.05 | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” |  |

*Why E24_est1 is the main estimate:* Main table summarizing within-subject findings with text directly quoting its statistics and levels.

### E25 — In Task 1, Post-adoption Treatment versus Control Developers on Approval Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_est1 | main | Table 4, col DiD, row Approval Rate | Difference-in-Differences |  |  |  |  |  |  |  | +0.05 | 0.05 | difference_in_differences |  |  |  | 0.877 | 0.877 |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” |  |
| E25_est2 | supporting | Table 5, col p DiD, row Approval Rate | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.877 | 0.877 |  |  | p. 10 ✓ “RQ3 \| Approval Rate \| <.001 \| 0.411 \| 0.877 \| 1/4 \| Ecosystem trend” |  |

*Why E25_est1 is the main estimate:* Main table reporting Difference-in-Differences results.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, column "Ctrl. ∆": Pre-vs-post difference for Control group on PR Size, Files Changed, Commits/PR, PR Description
- Table 3, column "Ctrl. ∆": Pre-vs-post difference for Control group on testing discipline metrics
- Table 4, column "Ctrl. ∆": Pre-vs-post difference for Control group on review behavior metrics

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
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: developer behavior] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Longitudinal study analyzing developer behavior in GitHub repositories before and after the adoption of AI coding agents." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development in GitHub repositories" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Observational study on GitHub using the AIDev dataset." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-adoption Treatment" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "developers who contributed at least five merged PRs in both periods within the same repository" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Development before observable AI agent adoption" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-adoption Treatment" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "developers who contributed at least five merged PRs in both periods within the same repository" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Sustained collaboration with AI coding agents (post-adoption)" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "AI coding agents such as GitHub Copilot, Cursor, and Claude Code" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | true (p. 1 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control Developers" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "control repositories that contain no agent activity" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 228 (p. 4 ✓) |
| arm_description | "Development in repositories without agent activity" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 3 arm(s), 72 result row(s) (25 reference-arm rows, 50 marked main). Quotes found: 166/166.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | main | ✓ |  |  |  | 0.011 |  | 0.805 | Table 5, col r, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row PR Size |
| T1 | C2 |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Size |
| T1 | T1 | C2 | PR Size | full sample |  | main | ✓ |  |  |  | +10.5 |  | 0.053 | Table 2, col DiD, row PR Size |
| T1 | T1 | C2 | PR Size | full sample |  | supporting |  |  |  |  |  |  | 0.053 | Table 5, col p DiD, row PR Size |
| T1 | C |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Files Changed |
| T1 | T1 | C | Files Changed | full sample |  | main | ✓ |  |  |  | 0.154 |  | 0.004 | Table 5, col r, row Files Changed |
| T1 | T1 | C | Files Changed | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row Files Changed |
| T1 | C2 |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Files Changed |
| T1 | T1 | C2 | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.877 | Table 2, col DiD, row Files Changed |
| T1 | T1 | C2 | Files Changed | full sample |  | supporting |  |  |  |  |  |  | 0.877 | Table 5, col p DiD, row Files Changed |
| T1 | C |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Commits/PR |
| T1 | T1 | C | Commits per PR | full sample |  | main | ✓ |  |  |  | 0.121 |  | 0.022 | Table 5, col r, row Commits/PR |
| T1 | T1 | C | Commits per PR | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row Commits/PR |
| T1 | C2 |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Commits/PR |
| T1 | T1 | C2 | Commits per PR | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.836 | Table 2, col DiD, row Commits/PR |
| T1 | T1 | C2 | Commits per PR | full sample |  | supporting |  |  |  |  |  |  | 0.836 | Table 5, col p DiD, row Commits/PR |
| T1 | C |  | PR Description Length | full sample |  | reference | ✓ |  | 304.0 |  |  |  |  | Table 5, col r, row PR Description |
| T1 | T1 | C | PR Description Length | full sample |  | main | ✓ |  | 537.5 |  | 0.561 |  | <.001 | Table 5, col r, row PR Description |
| T1 | T1 | C | PR Description Length | full sample |  | supporting |  |  |  |  | +121.5 |  |  | Table 2, col T reat. ∆, row PR Description |
| T1 | C2 |  | PR Description Length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Description |
| T1 | T1 | C2 | PR Description Length | full sample |  | main | ✓ |  |  |  | +121.5 |  | <0.001 | Table 2, col DiD, row PR Description |
| T1 | T1 | C2 | PR Description Length | full sample |  | supporting |  |  |  |  |  |  | <.001 | Table 5, col p DiD, row PR Description |
| T1 | C |  | PR Description Length | low agent exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | low agent exposure |  | main | ✓ |  |  |  | +67.5 |  | < 0.001 | text |
| T1 | C |  | PR Description Length | high agent exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | high agent exposure |  | main | ✓ |  |  |  | +107.4 |  | < 0.001 | text |
| T1 | C |  | PR Description Length | high vs low agent exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | high vs low agent exposure |  | main | ✓ |  |  |  | +39.8 |  |  | text |
| T1 | C |  | Test File Ratio | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 5, col r, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | main | ✓ |  | 0.0 |  | 0.203 |  | 0.021 | Table 5, col r, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | supporting |  |  |  |  | 0.0 |  |  | Table 3, col T reat. ∆, row Test File Ratio |
| T1 | C2 |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | C2 | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | C2 | Test File Ratio | full sample |  | supporting |  |  |  |  |  |  | <.001 | Table 5, col p DiD, row Test File Ratio |
| T1 | C |  | Co-change Rate | full sample |  | reference | ✓ |  | 0.15 |  |  |  |  | Table 5, col r, row Co-change Rate |
| T1 | T1 | C | Co-change Rate | full sample |  | main | ✓ |  | 0.2 |  | 0.144 |  | 0.008 | Table 5, col r, row Co-change Rate |
| T1 | T1 | C | Co-change Rate | full sample |  | supporting |  |  |  |  | 0.0 |  |  | Table 3, col T reat. ∆, row Co-change Rate |
| T1 | C2 |  | Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | C2 | Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | C2 | Co-change Rate | full sample |  | supporting |  |  |  |  |  |  | <.001 | Table 5, col p DiD, row Co-change Rate |
| T1 | C |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  | 0.211 |  |  |  |  | Table 5, col r, row Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  | 0.231 |  | 0.137 |  | 0.01 | Table 5, col r, row Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | supporting |  |  |  |  | 0.0 |  |  | Table 3, col T reat. ∆, row Prod. Co-change |
| T1 | C2 |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | C2 | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | 0.006 | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | C2 | Production-Conditioned Co-change Rate | full sample |  | supporting |  |  |  |  |  |  | 0.006 | Table 5, col p DiD, row Prod. Co-change |
| T1 | C |  | Inline Review Comments | full sample |  | reference | ✓ |  | 5.0 |  |  |  |  | Table 5, col r, row Inline Comments |
| T1 | T1 | C | Inline Review Comments | full sample |  | main | ✓ |  | 4.0 |  | 0.244 |  | <.001 | Table 5, col r, row Inline Comments |
| T1 | T1 | C | Inline Review Comments | full sample |  | supporting |  |  |  |  | −1.00 |  |  | Table 4, col T reat. ∆, row Inline Comments |
| T1 | C2 |  | Inline Review Comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Inline Comments |
| T1 | T1 | C2 | Inline Review Comments | full sample |  | main | ✓ |  |  |  | −1.00 |  | 0.649 | Table 4, col DiD, row Inline Comments |
| T1 | T1 | C2 | Inline Review Comments | full sample |  | supporting |  |  |  |  |  |  | 0.649 | Table 5, col p DiD, row Inline Comments |
| T1 | C |  | Review Turnaround Time | full sample |  | reference | ✓ |  | 20.43 |  |  |  |  | Table 5, col r, row Turnaround |
| T1 | T1 | C | Review Turnaround Time | full sample |  | main | ✓ |  | 16.75 |  | 0.192 |  | <.001 | Table 5, col r, row Turnaround |
| T1 | T1 | C | Review Turnaround Time | full sample |  | supporting |  |  |  |  | −1.59 |  |  | Table 4, col T reat. ∆, row Turnaround (h) |
| T1 | C2 |  | Review Turnaround Time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | C2 | Review Turnaround Time | full sample |  | main | ✓ |  |  |  | −1.54 |  | 0.09 | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | C2 | Review Turnaround Time | full sample |  | supporting |  |  |  |  |  |  | 0.09 | Table 5, col p DiD, row Turnaround |
| T1 | C |  | Changes Requested Ratio | full sample |  | reference | ✓ |  | 0.035 |  |  |  |  | Table 5, col r, row Changes Req’d |
| T1 | T1 | C | Changes Requested Ratio | full sample |  | main | ✓ |  | 0.026 |  | 0.259 |  | <.001 | Table 5, col r, row Changes Req’d |
| T1 | T1 | C | Changes Requested Ratio | full sample |  | supporting |  |  |  |  | +0.00 |  |  | Table 4, col T reat. ∆, row Changes Req’d |
| T1 | C2 |  | Changes Requested Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | C2 | Changes Requested Ratio | full sample |  | main | ✓ |  |  |  | +0.00 |  | 0.828 | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | C2 | Changes Requested Ratio | full sample |  | supporting |  |  |  |  |  |  | 0.828 | Table 5, col p DiD, row Changes Req’d |
| T1 | C |  | Approval Rate | full sample |  | reference | ✓ |  | 0.333 |  |  |  |  | Table 5, col r, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | main | ✓ |  | 0.441 |  | 0.411 |  | <.001 | Table 5, col r, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | supporting |  |  |  |  | +0.05 |  |  | Table 4, col T reat. ∆, row Approval Rate |
| T1 | C2 |  | Approval Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Approval Rate |
| T1 | T1 | C2 | Approval Rate | full sample |  | main | ✓ |  |  |  | +0.05 |  | 0.877 | Table 4, col DiD, row Approval Rate |
| T1 | T1 | C2 | Approval Rate | full sample |  | supporting |  |  |  |  |  |  | 0.877 | Table 5, col p DiD, row Approval Rate |

### Checks: 1 failing, 34 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 897 does not appear in its quote
- **warn** `estimates[E1_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'PR Size', 'page': 10}
- **warn** `estimates[E2_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'PR Size', 'page': 10}
- **warn** `estimates[E3_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Files Changed', 'page': 10}
- **warn** `estimates[E4_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Files Changed', 'page': 10}
- **warn** `estimates[E5_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Commits/PR', 'page': 10}
- **warn** `estimates[E6_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Commits/PR', 'page': 10}
- **warn** `estimates[E7_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'PR Description', 'page': 10}
- **warn** `estimates[E8_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'PR Description', 'page': 10}
- **warn** `estimates[E12_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Test File Ratio', 'page': 10}
- **warn** `estimates[E13_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Test File Ratio', 'page': 10}
- **warn** `estimates[E14_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Co-change Rate', 'page': 10}
- **warn** `estimates[E15_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Co-change Rate', 'page': 10}
- **warn** `estimates[E16_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Prod. Co-change', 'page': 10}
- **warn** `estimates[E17_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Prod. Co-change', 'page': 10}
- **warn** `estimates[E18_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Inline Comments', 'page': 10}
- **warn** `estimates[E19_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Inline Comments', 'page': 10}
- **warn** `estimates[E20_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Turnaround', 'page': 10}
- **warn** `estimates[E21_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Turnaround', 'page': 10}
- **warn** `estimates[E22_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Changes Req’d', 'page': 10}
- **warn** `estimates[E23_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Changes Req’d', 'page': 10}
- **warn** `estimates[E24_est1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Approval Rate', 'page': 10}
- **warn** `estimates[E25_est2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Approval Rate', 'page': 10}
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[5]` exhibit_column_unreferenced: column “r” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “r” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “pad j” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “r” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[6]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 4 is never cited although the panel is in use
