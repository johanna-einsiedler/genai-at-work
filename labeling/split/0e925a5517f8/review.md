# Split extraction, a trial — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Four passes run 2026-11-04 05:26 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 71,406 input and 81,010 output tokens, about $1.11. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software development on GitHub | Developers contributing to GitHub repositories by writing code, testing, and reviewing code. | 669 developers in 103 treatment repositories and 228 developers in 148 control repositories. | p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-adoption period | Development prior to the adoption of AI coding agents. | Developers in repositories that later adopted AI agents. | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request... Behavioral changes are analyzed at the developer level, allowing each developer to serve as their own baseline” |
| T1 | T1 |  |  | Post-adoption period | Working in a repository after the adoption of AI coding agents. | Developers in repositories that adopted AI agents. | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request... Behavioral changes are analyzed at the developer level” |
| T2 | T1 | yes | no_ai_concurrent | Control group (No agents) | Working in a repository without AI coding agent activity. | Developers in repositories with no agent activity. | 228 | p. 4 ✓ “and 228 pairs from 148 control repositories.” | p. 3 ✓ “To distinguish agent-related changes from broader temporal trends, we compare 103 treatment repositories with 148 control repositories that contain no agent activity.” |
| T3 | T1 | yes | other_ai | Low AI agent exposure | Low exposure to AI agents (≤14 agent PRs). | Developers in repositories with below-median agent activity. |  |  | p. 4 ✓ “We also conduct a dose-response analysis by dividing repositories according to the median level of agent activity (14 PRs)... (low exposure: ≤14 agent PRs” |
| T4 | T1 |  |  | High AI agent exposure | High exposure to AI agents (>14 agent PRs). | Developers in repositories with above-median agent activity. |  |  | p. 4 ✓ “We also conduct a dose-response analysis by dividing repositories according to the median level of agent activity (14 PRs)... high exposure: >14)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out_1 | PR Size | size | neutral | performance | output_count | productivity_time | output | Median size of pull requests per developer per period. | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_2 | Files Changed | files | neutral | performance | output_count | productivity_time | output | Median number of files changed per pull request per developer. | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_3 | Commits per PR | commits | neutral | performance | output_count | productivity_time | output | Median number of commits per pull request per developer. | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_4 | PR Description Length | characters | up | performance | output_count | productivity_time | output | Median length of pull request descriptions in characters per developer. | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| out_5 | Test File Ratio | proportion | up | performance | pass_rate | productivity_quality | output | Mean proportion of pull requests containing test files per developer. | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| out_6 | Co-change Rate | proportion | up | performance | pass_rate | productivity_quality | output | Mean proportion of pull requests that include both production and test changes. | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| out_7 | Production-Conditioned Co-change Rate | proportion | up | performance | pass_rate | productivity_quality | output | Mean proportion of pull requests with test changes, among those that modify production code. | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| out_8 | Inline Review Comments | comments | up | performance | error_count | productivity_quality | worker | Median number of inline comments per review per developer. | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| out_9 | Review Turnaround Time | hours | down | performance | duration | productivity_time | worker | Median turnaround time for code reviews in hours. | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| out_10 | Changes Requested Ratio | proportion | neutral | performance | pass_rate | productivity_quality | worker | Mean proportion of reviews where changes were requested. | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| out_11 | Approval Rate | proportion | neutral | performance | pass_rate | productivity_quality | worker | Mean proportion of reviews that approved the pull request. | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | T1 | T1 vs C | out_1 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on PR Size, for full sample. | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |
| est_2 | T1 | T1 vs T2 | out_1 | full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on PR Size, for full sample. | p. 5 ✓ “The DiD analysis refines the within-subject findings: only PR description length remains significant when compared against the control group.” |
| est_3 | T1 | T1 vs C | out_2 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Files Changed, for full sample. | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| est_4 | T1 | T1 vs T2 | out_2 | full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Files Changed, for full sample. | p. 5 ✓ “However, this same pattern is observed among control developers in the DiD analysis (Table 2), indicating that it reflects broader ecosystem trends” |
| est_5 | T1 | T1 vs C | out_3 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Commits per PR, for full sample. | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| est_6 | T1 | T1 vs T2 | out_3 | full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Commits per PR, for full sample. | p. 5 ✓ “However, this same pattern is observed among control developers in the DiD analysis (Table 2), indicating that it reflects broader ecosystem trends” |
| est_7 | T1 | T1 vs C | out_4 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on PR Description Length, for full sample. | p. 5 ✓ “Additionally, PR Description Length shows the largest effect among all coding effort metrics.” |
| est_8 | T1 | T1 vs T2 | out_4 | full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on PR Description Length, for full sample. | p. 5 ✓ “Treatment developers increase descriptions by +121.5 characters, while control developers show no change” |
| est_9 | T1 | T4 vs T3 | out_4 | full sample |  | dose | not_applicable |  | In Software development on GitHub, High AI agent exposure versus Low AI agent exposure on PR Description Length, for full sample. | p. 6 ✓ “Low-exposure developers increase description length by +67.5%... while high-exposure developers increase by +107.4%... a difference of +39.8 percentage points.” |
| est_10 | T1 | T1 vs C | out_5 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Test File Ratio, for full sample. | p. 6 ✓ “Test File Ratio. The median test file ratio is zero in both periods, indicating that most developers do not include test files in the majority of their PRs. Nevertheless, a statistically significant difference is observed” |
| est_11 | T1 | T1 vs T2 | out_5 | full sample |  | ai_vs_no_ai | not_applicable | Table 3, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Test File Ratio, for full sample. | p. 7 ✓ “To assess whether these improvements are associated with agent adoption, we perform a DiD analysis (Table 3). All three testing metrics remain significant after DiD validation” |
| est_12 | T1 | T1 vs C | out_6 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Co-change Rate, for full sample. | p. 7 ✓ “Similarly, Co-change Rate: The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase” |
| est_13 | T1 | T1 vs T2 | out_6 | full sample |  | ai_vs_no_ai | not_applicable | Table 3, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Co-change Rate, for full sample. | p. 7 ✓ “To assess whether these improvements are associated with agent adoption, we perform a DiD analysis (Table 3). All three testing metrics remain significant after DiD validation” |
| est_14 | T1 | T1 vs C | out_7 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Production-Conditioned Co-change Rate, for full sample. | p. 7 ✓ “Additionally, Production-Conditioned Co-change Rate: When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231” |
| est_15 | T1 | T1 vs T2 | out_7 | full sample |  | ai_vs_no_ai | not_applicable | Table 3, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Production-Conditioned Co-change Rate, for full sample. | p. 7 ✓ “To assess whether these improvements are associated with agent adoption, we perform a DiD analysis (Table 3). All three testing metrics remain significant after DiD validation” |
| est_16 | T1 | T1 vs C | out_8 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Inline Review Comments, for full sample. | p. 8 ✓ “Inline Review Comments. The median number of inline comments per review decreases from 5.0 to 4.0” |
| est_17 | T1 | T1 vs T2 | out_8 | full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Inline Review Comments, for full sample. | p. 8 ✓ “To determine whether these changes are attributable to agent adoption, we perform a DiD analysis (Table 4). However, the DiD results change this interpretation.” |
| est_18 | T1 | T1 vs C | out_9 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Review Turnaround Time, for full sample. | p. 8 ✓ “Review Turnaround Time: Median turnaround time decreases from 20.43 to 16.75 hours” |
| est_19 | T1 | T1 vs T2 | out_9 | full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Review Turnaround Time, for full sample. | p. 8 ✓ “To determine whether these changes are attributable to agent adoption, we perform a DiD analysis (Table 4). However, the DiD results change this interpretation.” |
| est_20 | T1 | T1 vs C | out_10 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Changes Requested Ratio, for full sample. | p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines (3.5% → 2.6%, pad j < 0.001, r = 0.259).” |
| est_21 | T1 | T1 vs T2 | out_10 | full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Changes Requested Ratio, for full sample. | p. 8 ✓ “To determine whether these changes are attributable to agent adoption, we perform a DiD analysis (Table 4). However, the DiD results change this interpretation.” |
| est_22 | T1 | T1 vs C | out_11 | full sample |  | pre_vs_post | not_applicable | Table 5 | In Software development on GitHub, Post-adoption period versus Pre-adoption period on Approval Rate, for full sample. | p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441 (+32.2%, pad j < 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” |
| est_23 | T1 | T1 vs T2 | out_11 | full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software development on GitHub, Post-adoption period versus Control group (No agents) on Approval Rate, for full sample. | p. 8 ✓ “To determine whether these changes are attributable to agent adoption, we perform a DiD analysis (Table 4). However, the DiD results change this interpretation.” |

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

The figure contains charts illustrating trends but no specifically labeled numbers estimating an effect.

### Figure 2 (p. 6) — Distribution of coding effort metrics before and after agent adoption.

The figure presents distribution boxplots with no numerical values printed that estimate an effect.

### Figure 3 (p. 7) — Distribution of testing discipline metrics before and after agent adoption.

The figure features distribution charts without printed numbers indicating effect estimates.

### Figure 4 (p. 8) — Distribution of review behavior metrics before and after agent adoption.

The figure contains boxplots showcasing distributions without labeled estimated effect numbers.

### Numbers stated in the text

- p. 1 ✓ “Large-scale datasets such as AIDev report hundreds of thousands of agent-authored contributions across diverse repositories [11], suggesting that AI agents are no longer experimental tools but an emerging © Muhammad Hamza, Dominik Siemon, and Wardah Naeem Awan; licensed” — The large number of agent-authored contributions documented by the AIDev dataset.
- p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” — Sample size of developers and repositories used in the longitudinal study.
- p. 2 ✓ “Controlled experiments show substantial improvements in task completion speed – for example, Peng et al. [15] report a 55.8% increase in task completion speed with GitHub Copilot, while Ziegler et al.[26] find similar perceived productivity benefits.” — Percentage increase in task completion speed observed with GitHub Copilot in prior research.
- p. 3 ✓ “To distinguish agent-related changes from broader temporal trends, we compare 103 treatment repositories with 148 control repositories that contain no agent activity.” — The number of treatment and control repositories used to assess agent-related changes.
- p. 3 ✓ “We retain repositories that exhibit sustained agent activity spanning at least 90 calendar days, defined as a minimum of 90 days between the first and last agent-authored pull request, contain human-authored merged PRs in both pre- and post-adoption periods, and include at least one qualifying developer, yielding 103 treatment repositories.” — Criteria for sustained agent activity duration and resulting final count of treatment repositories.
- p. 3 ✓ “We retain developers who contributed at least five merged PRs in both periods within the same repository, a threshold chosen to balance statistical stability with sample retention.” — Minimum threshold of merged PRs per period to qualify developers for inclusion.
- p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” — The number of control repositories and subsequent qualified control developers.
- p. 3 ✓ “To ensure data reliability, we remove invalid timestamps, exclude review turnaround times exceeding 720 hours (30 days), and retain only reviewers active in both periods.” — The maximum threshold for review turnaround times used to filter extreme values.
- p. 3 ✓ “Coding-related metrics are filtered to reduce the influence of extreme values, and when developer-period groups exceed 20 PRs, we randomly subsample 20 to balance statistical stability and computational cost.” — The maximum subset limit of PRs randomly subsampled per developer-period group.
- p. 4 ✓ “We operationalize developer behavior using 11 metrics across three dimensions, aggregating all measures per developer per period using medians for volume-based metrics and means for proportions.” — The number of metrics utilized to evaluate developers' behavior.
- p. 4 ✓ “To further reduce selection bias between treatment and control repositories, we perform one-to-one nearest-neighbor propensity-score matching [18] based on programming language and log star count (caliper 0.2 standard deviations), achieving 83.2% language overlap and a median log star-distance of 0.52.” — Caliper width, language overlap percentage, and log star distance used in propensity-score matching.
- p. 4 ✓ “We also conduct a dose-response analysis by dividing repositories according to the median level of agent activity (14 PRs) to examine whether stronger agent exposure is associated with larger behavioral changes.” — The median level of agent-authored PRs delineating the dose-response threshold.
- p. 4 ✓ “All p-values are adjusted using the Benjamini–Hochberg [4] procedure across 11 tests (α= 0.05).” — The number of tests adjusted and the chosen alpha level.
- p. 4 ✓ “However, the seven-month observation window captures only short-term behavioral changes; longer-term dynamics, including the gradual emergence of complacency effects predicted by classical theory, remain an important direction for future work.” — The duration of the observation window utilized to analyze behavioral changes.
- p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” — Summary counts of developer-repository pairs and their distinct groups in the final dataset.
- p. 5 ✓ “Across our analyses, seven of ten within-subject significant findings do not survive DiD validation, corresponding to a potential 70% misattribution rate for within-subject-only designs in this setting.” — The count and percentage rate indicating misattribution of within-subject significant findings failing DiD validation.
- p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” — The within-subject p-value and effect size associated with changes in PR Size.
- p. 5 ✓ “The near-equal split between developers who increase versus decrease PR size (49.8% vs. 50.2%) indicates the absence of any systematic directional shift.” — The percentage split showing identical proportions of developers increasing versus decreasing their PR size.
- p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” — The adjusted p-values confirming within-subject changes for Files Changed and Commits per PR.
- p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” — The shift in median PR description length, percentage change, statistical significance, and percentage of increasing developers.
- p. 5 ✓ “Treatment developers increase descriptions by +121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” — The character count difference and comparative DiD analysis effect size for PR description length.
- p. 6 ✓ “To assess whether this increase reflects behavioral adaptation rather than mechanical adoption of agent-generated templates, we compare repositories with lower versus higher levels of agent-authored PR activity (low exposure: ≤14 agent PRs; high exposure: >14) to examine whether stronger agent exposure is associated with larger behavioral changes.” — Thresholds of agent-authored PRs categorizing repositories into low and high agent exposure.
- p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p< 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545), a difference of +39.8 percentage points.” — The percentage increases in PR description length differentiated by developer exposure level to agents.
- p. 7 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” — Adjusted p-value and effect size defining the within-subject difference for test file ratio.
- p. 7 ✓ “Although only 16.9% of developers increase their test file ratio, the magnitude of those increases is sufficient to produce a meaningful rank-based effect, suggesting that testing improvements are concentrated within a subset of developers rather than uniformly across the population.” — The percentage of developers showing an increase in their test file ratio.
- p. 7 ✓ “Similarly, Co-change Rate: The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” — The median values, relative percentage increase, p-value, and effect size for the co-change rate.
- p. 7 ✓ “Additionally, Production-Conditioned Co-change Rate: When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%, pad j = 0.010, r = 0.137, small).” — The initial and subsequent medians, percentage increase, p-value, and effect size corresponding to production-conditioned co-change rate.
- p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” — The decline in median inline comments per review alongside its percentage decrease and statistical significance.
- p. 8 ✓ “Only 34.8% of reviewers increase their commenting activity, indicating a broad reduction in review detail after adoption.” — The proportion of reviewers demonstrating heightened commenting activity post-agent adoption.
- p. 8 ✓ “Review Turnaround Time: Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” — The reduction in review turnaround time median values, alongside statistical changes and percentage of faster reviewers.
- p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” — The decline in the proportion of reviews requesting modifications along with its adjusted p-value and effect.
- p. 8 ✓ “Only 18.2% of reviewers increase their rate of requesting changes, indicating that most reviewers become less strict in enforcing revisions.” — The percentage of reviewers who step up their rate of demanding changes.
- p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” — The increase in review approval rates and corresponding statistical effect size.
- p. 8 ✓ “A majority of reviewers (60.2%) approve a higher proportion of PRs after adoption, reinforcing the shift toward more permissive review practices.” — The overall percentage of reviewers approving a higher relative share of PRs following adoption.
- p. 8 ✓ “All DiD effect sizes are negligible (|r|≤0.039 for three metrics).” — The upper bound describing the negligible difference-in-differences effect sizes pertaining to three evaluation metrics.
- p. 8 ✓ “Turnaround time shows the largest treatment–control difference (−1.54 hours) but does not survive multiple testing correction (pad j = 0.090).” — The absolute treatment-control hours difference and related adjusted p-value for review turnaround time.
- p. 9 ✓ “Because our analysis includes only reviewers active in both periods (n = 532), the findings likely represent conservative estimates of changes in review behavior.” — The total number of reviewers active in both periods used for generating the respective analysis.
- p. 9 ✓ “For example, 65.3% of developers increase PR description length after adoption, whereas 34.7% decrease it; similarly, 34.8% increase inline review comments while 65.2% decrease them.” — Percentage breakdowns of developers raising and lowering PR description lengths and inline review comments respectively.
- p. 9 ✓ “Developers in high-exposure repositories increase PR description length by +107.4%, compared with +67.5% in low-exposure repositories, indicating that the magnitude of the effect scales with agent usage.” — Percentage differences comparing the scale of PR description length increases between high-exposure and low-exposure developer subgroups.
- p. 11 ✓ “This study examined whether AI coding agent adoption changes how developers code, test, and review using a longitudinal within-subject design with comparative validation across 669 developer–repository pairs.” — The overall count of distinct developer-repository combinations validating the analytical framework.

## c. The estimates mapped to the estimands

### est_1 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on PR Size, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_main | main | Table 5, col r, row PR Size | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  | 0.011 | 0.011 | other (rank-biserial correlation) | correlation |  |  | 0.805 | 0.805 |  |  | p. 10 ✓ “RQ1 \| PR Size \| 0.805 \| 0.011 \| 0.053 \| 0/4 \| No effect” | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |
| est_1_supp | supporting | Table 2, col T reat. ∆, row PR Size | Within-subject raw difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” |  |

*Why est_1_main is the main estimate:* Table 5 summarizes the within-subject findings which are discussed as the main results for the pre/post comparison.

### est_2 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on PR Size, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_main | main | Table 2, col DiD, row PR Size | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | +10.5 | 10.5 | difference_in_differences |  |  |  | 0.053 | 0.053 |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” |  |
| est_2_supp | supporting | Table 5, col p DiD, row PR Size | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.053 | 0.053 |  |  | p. 10 ✓ “RQ1 \| PR Size \| 0.805 \| 0.011 \| 0.053 \| 0/4 \| No effect” |  |

*Why est_2_main is the main estimate:* Table 2 presents the detailed DiD results which are the main focus of comparative validation.

### est_3 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Files Changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_main | main | Table 5, col r, row Files Changed | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  | 0.154 | 0.154 | other (rank-biserial correlation) | correlation |  |  | 0.004 | 0.004 |  |  | p. 10 ✓ “RQ1 \| Files Changed \| 0.004 \| 0.154 \| 0.877 \| 1/4 \| Ecosystem trend” | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| est_3_supp | supporting | Table 2, col T reat. ∆, row Files Changed | Within-subject raw difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” |  |

*Why est_3_main is the main estimate:* Table 5 summarizes the within-subject findings which are discussed as the main results for the pre/post comparison.

### est_4 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Files Changed, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_main | main | Table 2, col DiD, row Files Changed | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences |  |  |  | 0.877 | 0.877 |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” |  |
| est_4_supp | supporting | Table 5, col p DiD, row Files Changed | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.877 | 0.877 |  |  | p. 10 ✓ “RQ1 \| Files Changed \| 0.004 \| 0.154 \| 0.877 \| 1/4 \| Ecosystem trend” |  |

*Why est_4_main is the main estimate:* Table 2 presents the detailed DiD results.

### est_5 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Commits per PR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_main | main | Table 5, col r, row Commits/PR | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  | 0.121 | 0.121 | other (rank-biserial correlation) | correlation |  |  | 0.022 | 0.022 |  |  | p. 10 ✓ “RQ1 \| Commits/PR \| 0.022 \| 0.121 \| 0.836 \| 1/4 \| Ecosystem trend” | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| est_5_supp | supporting | Table 2, col T reat. ∆, row Commits/PR | Within-subject raw difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” |  |

*Why est_5_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_6 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Commits per PR, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_main | main | Table 2, col DiD, row Commits/PR | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences |  |  |  | 0.836 | 0.836 |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” |  |
| est_6_supp | supporting | Table 5, col p DiD, row Commits/PR | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.836 | 0.836 |  |  | p. 10 ✓ “RQ1 \| Commits/PR \| 0.022 \| 0.121 \| 0.836 \| 1/4 \| Ecosystem trend” |  |

*Why est_6_main is the main estimate:* Table 2 presents the detailed DiD results.

### est_7 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on PR Description Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_main | main | Table 5, col r, row PR Description | Within-subject Wilcoxon signed-rank test |  | 304.0 |  |  | 537.5 |  |  | 0.561 | 0.561 | other (rank-biserial correlation) | correlation |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ1 \| PR Description \| <.001 \| 0.561 \| <.001 \| 4/4 \| agent-associated (large)” | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |
| est_7_supp | supporting | Table 2, col T reat. ∆, row PR Description | Within-subject raw difference |  |  |  |  |  |  |  | +121.5 | 121.5 | mean_difference | characters |  |  |  |  |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” |  |

*Why est_7_main is the main estimate:* Table 5 summarizes the within-subject findings which are the primary results for pre/post differences.

### est_8 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on PR Description Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_main | main | Table 2, col DiD, row PR Description | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | +121.5 | 121.5 | difference_in_differences | characters |  |  | 0.001 | <0.001 |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” | p. 5 ✓ “Treatment developers increase descriptions by +121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” |
| est_8_supp | supporting | Table 5, col p DiD, row PR Description | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ1 \| PR Description \| <.001 \| 0.561 \| <.001 \| 4/4 \| agent-associated (large)” |  |

*Why est_8_main is the main estimate:* Table 2 presents the detailed DiD results.

### est_9 — In Software development on GitHub, High AI agent exposure versus Low AI agent exposure on PR Description Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_main | main | text | Difference in percentage increases between exposure groups |  | 67.5 |  |  | 107.4 |  |  | +39.8 | 39.8 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p< 0.001, r = 0.601), while high-exposure developers increase by +107.4% (p < 0.001, r = 0.545), a difference of +39.8 percentage points.” |  |

*Why est_9_main is the main estimate:* This is the only estimate provided for the high vs low AI exposure comparison.

### est_10 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Test File Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_main | main | Table 5, col r, row Test File Ratio | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  | 0.203 | 0.203 | other (rank-biserial correlation) | correlation |  |  | 0.021 | 0.021 |  |  | p. 10 ✓ “RQ2 \| Test File Ratio \| 0.021 \| 0.203 \| <.001 \| 3/4 \| agent-associated (small)” | p. 7 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” |
| est_10_supp | supporting | Table 3, col T reat. ∆, row Test File Ratio | Within-subject raw difference |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” |  |

*Why est_10_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_11 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Test File Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_main | main | Table 3, col DiD, row Test File Ratio | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” |  |
| est_11_supp | supporting | Table 5, col p DiD, row Test File Ratio | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ2 \| Test File Ratio \| 0.021 \| 0.203 \| <.001 \| 3/4 \| agent-associated (small)” |  |

*Why est_11_main is the main estimate:* Table 3 presents the detailed DiD results.

### est_12 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_main | main | Table 5, col r, row Co-change Rate | Within-subject Wilcoxon signed-rank test |  | 0.15 |  |  | 0.2 |  |  | 0.144 | 0.144 | other (rank-biserial correlation) | correlation |  |  | 0.008 | 0.008 |  |  | p. 10 ✓ “RQ2 \| Co-change Rate \| 0.008 \| 0.144 \| <.001 \| 4/4 \| agent-associated (small)” | p. 7 ✓ “Similarly, Co-change Rate: The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |
| est_12_supp | supporting | Table 3, col T reat. ∆, row Co-change Rate | Within-subject raw difference |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” |  |

*Why est_12_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_13 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_main | main | Table 3, col DiD, row Co-change Rate | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.001 | <0.001 |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” |  |
| est_13_supp | supporting | Table 5, col p DiD, row Co-change Rate | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ2 \| Co-change Rate \| 0.008 \| 0.144 \| <.001 \| 4/4 \| agent-associated (small)” |  |

*Why est_13_main is the main estimate:* Table 3 presents the detailed DiD results.

### est_14 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Production-Conditioned Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_main | main | Table 5, col r, row Prod. Co-change | Within-subject Wilcoxon signed-rank test |  | 0.211 |  |  | 0.231 |  |  | 0.137 | 0.137 | other (rank-biserial correlation) | correlation |  |  | 0.01 | 0.010 |  |  | p. 10 ✓ “RQ2 \| Prod. Co-change \| 0.010 \| 0.137 \| 0.006 \| 3/4 \| agent-associated (small)” | p. 7 ✓ “Additionally, Production-Conditioned Co-change Rate: When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%, pad j = 0.010, r = 0.137, small).” |
| est_14_supp | supporting | Table 3, col T reat. ∆, row Prod. Co-change | Within-subject raw difference |  |  |  |  |  |  |  | 0.0 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” |  |

*Why est_14_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_15 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Production-Conditioned Co-change Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_main | main | Table 3, col DiD, row Prod. Co-change | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences |  |  |  | 0.006 | 0.006 |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” |  |
| est_15_supp | supporting | Table 5, col p DiD, row Prod. Co-change | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.006 | 0.006 |  |  | p. 10 ✓ “RQ2 \| Prod. Co-change \| 0.010 \| 0.137 \| 0.006 \| 3/4 \| agent-associated (small)” |  |

*Why est_15_main is the main estimate:* Table 3 presents the detailed DiD results.

### est_16 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Inline Review Comments, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_main | main | Table 5, col r, row Inline Comments | Within-subject Wilcoxon signed-rank test |  | 5.0 |  |  | 4.0 |  |  | 0.244 | 0.244 | other (rank-biserial correlation) | correlation |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Inline Comments \| <.001 \| 0.244 \| 0.649 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |
| est_16_supp | supporting | Table 4, col T reat. ∆, row Inline Comments | Within-subject raw difference |  |  |  |  |  |  |  | −1.00 | -1.0 | mean_difference | comments |  |  |  |  |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” |  |

*Why est_16_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_17 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Inline Review Comments, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_main | main | Table 4, col DiD, row Inline Comments | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | −1.00 | -1.0 | difference_in_differences | comments |  |  | 0.649 | 0.649 |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” |  |
| est_17_supp | supporting | Table 5, col p DiD, row Inline Comments | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.649 | 0.649 |  |  | p. 10 ✓ “RQ3 \| Inline Comments \| <.001 \| 0.244 \| 0.649 \| 1/4 \| Ecosystem trend” |  |

*Why est_17_main is the main estimate:* Table 4 presents the detailed DiD results.

### est_18 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Review Turnaround Time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_main | main | Table 5, col r, row Turnaround | Within-subject Wilcoxon signed-rank test |  | 20.43 |  |  | 16.75 |  |  | 0.192 | 0.192 | other (rank-biserial correlation) | correlation |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Turnaround \| <.001 \| 0.192 \| 0.090 \| 2/4 \| Ecosystem trend” | p. 8 ✓ “Review Turnaround Time: Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” |
| est_18_supp | supporting | Table 4, col T reat. ∆, row Turnaround (h) | Within-subject raw difference |  |  |  |  |  |  |  | −1.59 | -1.59 | mean_difference | hours |  |  |  |  |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” |  |

*Why est_18_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_19 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Review Turnaround Time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_main | main | Table 4, col DiD, row Turnaround (h) | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | −1.54 | -1.54 | difference_in_differences | hours |  |  | 0.09 | 0.090 |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” | p. 8 ✓ “Turnaround time shows the largest treatment–control difference (−1.54 hours) but does not survive multiple testing correction (pad j = 0.090).” |
| est_19_supp | supporting | Table 5, col p DiD, row Turnaround | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.09 | 0.090 |  |  | p. 10 ✓ “RQ3 \| Turnaround \| <.001 \| 0.192 \| 0.090 \| 2/4 \| Ecosystem trend” |  |

*Why est_19_main is the main estimate:* Table 4 presents the detailed DiD results.

### est_20 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Changes Requested Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_main | main | Table 5, col r, row Changes Req’d | Within-subject Wilcoxon signed-rank test |  | 0.035 |  |  | 0.026 |  |  | 0.259 | 0.259 | other (rank-biserial correlation) | correlation |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Changes Req’d \| <.001 \| 0.259 \| 0.828 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” |
| est_20_supp | supporting | Table 4, col T reat. ∆, row Changes Req’d | Within-subject raw difference |  |  |  |  |  |  |  | +0.00 | 0.0 | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” |  |

*Why est_20_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_21 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Changes Requested Ratio, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_main | main | Table 4, col DiD, row Changes Req’d | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | +0.00 | 0.0 | difference_in_differences |  |  |  | 0.828 | 0.828 |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” |  |
| est_21_supp | supporting | Table 5, col p DiD, row Changes Req’d | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.828 | 0.828 |  |  | p. 10 ✓ “RQ3 \| Changes Req’d \| <.001 \| 0.259 \| 0.828 \| 1/4 \| Ecosystem trend” |  |

*Why est_21_main is the main estimate:* Table 4 presents the detailed DiD results.

### est_22 — In Software development on GitHub, Post-adoption period versus Pre-adoption period on Approval Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_main | main | Table 5, col r, row Approval Rate | Within-subject Wilcoxon signed-rank test |  | 0.333 |  |  | 0.441 |  |  | 0.411 | 0.411 | other (rank-biserial correlation) | correlation |  |  | 0.001 | <.001 |  |  | p. 10 ✓ “RQ3 \| Approval Rate \| <.001 \| 0.411 \| 0.877 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” |
| est_22_supp | supporting | Table 4, col T reat. ∆, row Approval Rate | Within-subject raw difference |  |  |  |  |  |  |  | +0.05 | 0.05 | mean_difference |  |  |  |  |  |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” |  |

*Why est_22_main is the main estimate:* Table 5 summarizes the within-subject findings.

### est_23 — In Software development on GitHub, Post-adoption period versus Control group (No agents) on Approval Rate, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_main | main | Table 4, col DiD, row Approval Rate | Difference-in-Differences, per-developer Mann-Whitney U test |  |  |  |  |  |  |  | +0.05 | 0.05 | difference_in_differences |  |  |  | 0.877 | 0.877 |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” |  |
| est_23_supp | supporting | Table 5, col p DiD, row Approval Rate | Difference-in-Differences |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.877 | 0.877 |  |  | p. 10 ✓ “RQ3 \| Approval Rate \| <.001 \| 0.411 \| 0.877 \| 1/4 \| Ecosystem trend” |  |

*Why est_23_main is the main estimate:* Table 4 presents the detailed DiD results.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, column "Ctrl. ∆": Within-subject change for the control group across coding effort metrics.
- Table 3, column "Ctrl. ∆": Within-subject change for the control group across testing discipline metrics.
- Table 4, column "Ctrl. ∆": Within-subject change for the control group across review behavior metrics.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 5 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | null (p. 3 ✓) |
| period_start_month | null |
| period_end_year | null (p. 3 ✓) |
| period_end_month | null |
| sample_size | 897 (p. 4 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper uses a quasi-experimental DiD approach with GitHub repository data to see if adopting an AI coding agent changes human developers' coding, testing, and reviewing behavior." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software development on GitHub" |
| task_label | "programming" (p. 11 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Developers are contributing to open-source or proprietary GitHub repositories, involving coding, testing, and code review." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-adoption period" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "Developers in repositories that adopted AI agents." (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Development prior to the adoption of AI coding agents." (p. 3 ✓) |
| arm_notes | "Pre-treatment period for developers in treated repositories." |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-adoption period" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Developers in repositories that adopted AI agents." (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Working in a repository after the adoption of AI coding agents." (p. 3 ✓) |
| arm_notes | "Post-treatment period for developers in treated repositories." |
| ai_model | null (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| is_agentic | true (p. 1 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Control group (No agents)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "Developers in repositories with no agent activity." (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 228 (p. 4 ✓) |
| arm_description | "Working in a repository without AI coding agent activity." (p. 3 ✓) |
| arm_notes | "A concurrent control group constructed by splitting repository history at median PR date." |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Low AI agent exposure" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "Developers in repositories with below-median agent activity." (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Low exposure to AI agents (≤14 agent PRs)." (p. 4 ✓) |
| arm_notes | "A subgroup of treated repositories used to measure dose-response." |
| ai_model | null (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "observed_usage" (p. 6 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "High AI agent exposure" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Developers in repositories with above-median agent activity." (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["online, unspecified"] (p. 6 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "High exposure to AI agents (>14 agent PRs)." (p. 4 ✓) |
| arm_notes | "A subgroup of treated repositories used to measure dose-response." |
| ai_model | null (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | true (p. 6 ✓) |
| ai_measure | "observed_usage" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 5 arm(s), 68 result row(s) (23 reference-arm rows, 46 marked main). Quotes found: 195/195.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | main | ✓ |  |  |  | 0.011 |  | 0.805 | Table 5, col r, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row PR Size |
| T1 | T2 |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Size |
| T1 | T1 | T2 | PR Size | full sample |  | main | ✓ |  |  |  | +10.5 |  | 0.053 | Table 2, col DiD, row PR Size |
| T1 | T1 | T2 | PR Size | full sample |  | supporting |  |  |  |  |  |  | 0.053 | Table 5, col p DiD, row PR Size |
| T1 | C |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Files Changed |
| T1 | T1 | C | Files Changed | full sample |  | main | ✓ |  |  |  | 0.154 |  | 0.004 | Table 5, col r, row Files Changed |
| T1 | T1 | C | Files Changed | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row Files Changed |
| T1 | T2 |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Files Changed |
| T1 | T1 | T2 | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.877 | Table 2, col DiD, row Files Changed |
| T1 | T1 | T2 | Files Changed | full sample |  | supporting |  |  |  |  |  |  | 0.877 | Table 5, col p DiD, row Files Changed |
| T1 | C |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Commits/PR |
| T1 | T1 | C | Commits per PR | full sample |  | main | ✓ |  |  |  | 0.121 |  | 0.022 | Table 5, col r, row Commits/PR |
| T1 | T1 | C | Commits per PR | full sample |  | supporting |  |  |  |  | +0.0 |  |  | Table 2, col T reat. ∆, row Commits/PR |
| T1 | T2 |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Commits/PR |
| T1 | T1 | T2 | Commits per PR | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.836 | Table 2, col DiD, row Commits/PR |
| T1 | T1 | T2 | Commits per PR | full sample |  | supporting |  |  |  |  |  |  | 0.836 | Table 5, col p DiD, row Commits/PR |
| T1 | C |  | PR Description Length | full sample |  | reference | ✓ |  | 304.0 |  |  |  |  | Table 5, col r, row PR Description |
| T1 | T1 | C | PR Description Length | full sample |  | main | ✓ |  | 537.5 |  | 0.561 |  | <.001 | Table 5, col r, row PR Description |
| T1 | T1 | C | PR Description Length | full sample |  | supporting |  |  |  |  | +121.5 |  |  | Table 2, col T reat. ∆, row PR Description |
| T1 | T2 |  | PR Description Length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Description |
| T1 | T1 | T2 | PR Description Length | full sample |  | main | ✓ |  |  |  | +121.5 |  | <0.001 | Table 2, col DiD, row PR Description |
| T1 | T1 | T2 | PR Description Length | full sample |  | supporting |  |  |  |  |  |  | <.001 | Table 5, col p DiD, row PR Description |
| T1 | T3 |  | PR Description Length | full sample |  | reference | ✓ |  | 67.5 |  |  |  |  | text |
| T1 | T4 | T3 | PR Description Length | full sample |  | main | ✓ |  | 107.4 |  | +39.8 |  |  | text |
| T1 | C |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col r, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.203 |  | 0.021 | Table 5, col r, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | supporting |  |  |  |  | 0.0 |  |  | Table 3, col T reat. ∆, row Test File Ratio |
| T1 | T2 |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | T2 | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | T2 | Test File Ratio | full sample |  | supporting |  |  |  |  |  |  | <.001 | Table 5, col p DiD, row Test File Ratio |
| T1 | C |  | Co-change Rate | full sample |  | reference | ✓ |  | 0.15 |  |  |  |  | Table 5, col r, row Co-change Rate |
| T1 | T1 | C | Co-change Rate | full sample |  | main | ✓ |  | 0.2 |  | 0.144 |  | 0.008 | Table 5, col r, row Co-change Rate |
| T1 | T1 | C | Co-change Rate | full sample |  | supporting |  |  |  |  | 0.0 |  |  | Table 3, col T reat. ∆, row Co-change Rate |
| T1 | T2 |  | Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | T2 | Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | T2 | Co-change Rate | full sample |  | supporting |  |  |  |  |  |  | <.001 | Table 5, col p DiD, row Co-change Rate |
| T1 | C |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  | 0.211 |  |  |  |  | Table 5, col r, row Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  | 0.231 |  | 0.137 |  | 0.01 | Table 5, col r, row Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | supporting |  |  |  |  | 0.0 |  |  | Table 3, col T reat. ∆, row Prod. Co-change |
| T1 | T2 |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | T2 | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | 0.006 | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | T2 | Production-Conditioned Co-change Rate | full sample |  | supporting |  |  |  |  |  |  | 0.006 | Table 5, col p DiD, row Prod. Co-change |
| T1 | C |  | Inline Review Comments | full sample |  | reference | ✓ |  | 5.0 |  |  |  |  | Table 5, col r, row Inline Comments |
| T1 | T1 | C | Inline Review Comments | full sample |  | main | ✓ |  | 4.0 |  | 0.244 |  | <.001 | Table 5, col r, row Inline Comments |
| T1 | T1 | C | Inline Review Comments | full sample |  | supporting |  |  |  |  | −1.00 |  |  | Table 4, col T reat. ∆, row Inline Comments |
| T1 | T2 |  | Inline Review Comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Inline Comments |
| T1 | T1 | T2 | Inline Review Comments | full sample |  | main | ✓ |  |  |  | −1.00 |  | 0.649 | Table 4, col DiD, row Inline Comments |
| T1 | T1 | T2 | Inline Review Comments | full sample |  | supporting |  |  |  |  |  |  | 0.649 | Table 5, col p DiD, row Inline Comments |
| T1 | C |  | Review Turnaround Time | full sample |  | reference | ✓ |  | 20.43 |  |  |  |  | Table 5, col r, row Turnaround |
| T1 | T1 | C | Review Turnaround Time | full sample |  | main | ✓ |  | 16.75 |  | 0.192 |  | <.001 | Table 5, col r, row Turnaround |
| T1 | T1 | C | Review Turnaround Time | full sample |  | supporting |  |  |  |  | −1.59 |  |  | Table 4, col T reat. ∆, row Turnaround (h) |
| T1 | T2 |  | Review Turnaround Time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | T2 | Review Turnaround Time | full sample |  | main | ✓ |  |  |  | −1.54 |  | 0.09 | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | T2 | Review Turnaround Time | full sample |  | supporting |  |  |  |  |  |  | 0.09 | Table 5, col p DiD, row Turnaround |
| T1 | C |  | Changes Requested Ratio | full sample |  | reference | ✓ |  | 0.035 |  |  |  |  | Table 5, col r, row Changes Req’d |
| T1 | T1 | C | Changes Requested Ratio | full sample |  | main | ✓ |  | 0.026 |  | 0.259 |  | <.001 | Table 5, col r, row Changes Req’d |
| T1 | T1 | C | Changes Requested Ratio | full sample |  | supporting |  |  |  |  | +0.00 |  |  | Table 4, col T reat. ∆, row Changes Req’d |
| T1 | T2 |  | Changes Requested Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | T2 | Changes Requested Ratio | full sample |  | main | ✓ |  |  |  | +0.00 |  | 0.828 | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | T2 | Changes Requested Ratio | full sample |  | supporting |  |  |  |  |  |  | 0.828 | Table 5, col p DiD, row Changes Req’d |
| T1 | C |  | Approval Rate | full sample |  | reference | ✓ |  | 0.333 |  |  |  |  | Table 5, col r, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | main | ✓ |  | 0.441 |  | 0.411 |  | <.001 | Table 5, col r, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | supporting |  |  |  |  | +0.05 |  |  | Table 4, col T reat. ∆, row Approval Rate |
| T1 | T2 |  | Approval Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Approval Rate |
| T1 | T1 | T2 | Approval Rate | full sample |  | main | ✓ |  |  |  | +0.05 |  | 0.877 | Table 4, col DiD, row Approval Rate |
| T1 | T1 | T2 | Approval Rate | full sample |  | supporting |  |  |  |  |  |  | 0.877 | Table 5, col p DiD, row Approval Rate |

### Checks: 13 failing, 99 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 897 does not appear in its quote
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].results[1].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[7].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[13].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[19].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[27].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[33].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[39].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[45].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[51].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[57].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **fail** `tasks[0].results[63].effect_type` not_in_options: 'other (rank-biserial correlation)' is not a category of effect_type
- **warn** `tasks[0].results[1]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[2]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[7]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[8]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[13]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[14]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[19]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[20]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[27]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[28]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[33]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[34]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[39]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[40]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[45]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[46]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[51]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[52]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[57]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[58]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[63]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[64]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'other_ai'
- **warn** `estimates[est_1_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'PR Size', 'page': 10}
- **warn** `estimates[est_2_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'PR Size', 'page': 10}
- **warn** `estimates[est_3_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Files Changed', 'page': 10}
- **warn** `estimates[est_4_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Files Changed', 'page': 10}
- **warn** `estimates[est_5_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Commits/PR', 'page': 10}
- **warn** `estimates[est_6_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Commits/PR', 'page': 10}
- **warn** `estimates[est_7_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'PR Description', 'page': 10}
- **warn** `estimates[est_8_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'PR Description', 'page': 10}
- **warn** `estimates[est_10_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Test File Ratio', 'page': 10}
- **warn** `estimates[est_11_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Test File Ratio', 'page': 10}
- **warn** `estimates[est_12_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Co-change Rate', 'page': 10}
- **warn** `estimates[est_13_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Co-change Rate', 'page': 10}
- **warn** `estimates[est_14_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Prod. Co-change', 'page': 10}
- **warn** `estimates[est_15_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Prod. Co-change', 'page': 10}
- **warn** `estimates[est_16_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Inline Comments', 'page': 10}
- **warn** `estimates[est_17_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Inline Comments', 'page': 10}
- **warn** `estimates[est_18_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Turnaround', 'page': 10}
- **warn** `estimates[est_19_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Turnaround', 'page': 10}
- **warn** `estimates[est_20_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Changes Req’d', 'page': 10}
- **warn** `estimates[est_21_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Changes Req’d', 'page': 10}
- **warn** `estimates[est_22_main]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'r', 'row': 'Approval Rate', 'page': 10}
- **warn** `estimates[est_23_supp]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 5', 'panel': None, 'column': 'p DiD', 'row': 'Approval Rate', 'page': 10}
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
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T3 on out_9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T3 on out_5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T3 on out_1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T3 on out_4
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 5; outcomes 11 of 11
- estimands: 22 in both runs, 1 only here, 3 only in r2
- estimates: 8 stable, 15 with a differing field, 22 without a counterpart in r2, 7 extra in r2 (10 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 55 agree, 1 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `tasks[0].results[8]`: estimate est_3_supp: run r2 gives p_value=0.877, role=main
- `tasks[0].results[14]`: estimate est_5_supp: run r2 gives p_value=0.836, role=main
- `tasks[0].results[19]`: estimate est_7_main: run r2 gives p_value=None
- `tasks[0].results[20]`: estimate est_7_supp: run r2 gives role=main
- `tasks[0].results[25]`: estimate est_9_main: run r2 gives mean_ref=None, mean_treat=None
- `tasks[0].results[28]`: estimate est_10_supp: run r2 gives role=main
- `tasks[0].results[34]`: estimate est_12_supp: run r2 gives role=main
- `tasks[0].results[40]`: estimate est_14_supp: run r2 gives p_value=0.006, role=main
- `tasks[0].results[45]`: estimate est_16_main: run r2 gives p_value=None
- `tasks[0].results[46]`: estimate est_16_supp: run r2 gives p_value=0.649, role=main
- `tasks[0].results[51]`: estimate est_18_main: run r2 gives p_value=None
- `tasks[0].results[57]`: estimate est_20_main: run r2 gives mean_ref=3.5, mean_treat=2.6, p_value=None
- `tasks[0].results[58]`: estimate est_20_supp: run r2 gives p_value=0.828, role=main
- `tasks[0].results[63]`: estimate est_22_main: run r2 gives p_value=None
- `tasks[0].results[64]`: estimate est_22_supp: run r2 gives p_value=0.877, role=main
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `tasks[0].arms[3].control_type`: 2 readings, no majority: other_ai (1), other (1)
