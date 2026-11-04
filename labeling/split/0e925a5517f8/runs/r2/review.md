# Split extraction, a trial — AIDev: Studying AI Coding Agents on GitHub (0e925a5517f8)

Four passes run 2026-11-04 01:01 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 30,273 input and 5,984 output tokens, about $0.13. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software Development (Coding, Testing, Reviewing) | Developers contributing to and reviewing pull requests in GitHub repositories. | 669 developers in treatment repositories and 228 developers in control repositories | p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-adoption (Treatment Developers) | Development before AI agent adoption | Developers in treatment repositories | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request... allowing each developer to serve as their own baseline” |
| T1 | T1 |  |  | Post-adoption (Treatment Developers) | Sustained collaboration with AI coding agents | Developers in treatment repositories | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “we retain repositories that exhibit sustained agent activity spanning at least 90 calendar days... and include at least one qualifying developer, yielding 103 treatment repositories.” |
| T2 | T1 | yes | no_ai_concurrent | Control Group | Development in repositories without AI agents | Developers in control repositories | 228 | p. 4 ✓ “and 228 pairs from 148 control repositories.” | p. 3 ✓ “To distinguish agent-related changes from broader temporal trends, we compare 103 treatment repositories with 148 control repositories that contain no agent activity.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | PR Size |  | neutral | performance | output_count | productivity_time | worker | Aggregated using medians for volume-based metrics per developer per period | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O2 | Files Changed | files | neutral | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O3 | Commits per PR | commits | neutral | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O4 | PR Description Length | characters | up | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O5 | Test File Ratio | proportion | up | performance | pass_rate | productivity_quality | worker | Aggregated using means for proportions per developer per period; test files identified using standard filename heuristics | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| O6 | Co-change Rate | proportion | up | performance | pass_rate | productivity_quality | worker | Aggregated using means for proportions per developer per period | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| O7 | Production-Conditioned Co-change Rate | proportion | up | performance | pass_rate | productivity_quality | worker | Aggregated using means for proportions per developer per period, restricted to PRs modifying production code | p. 4 ✓ “Testing discipline is measured via test file ratio, co-change rate, and production-conditioned co-change rate” |
| O8 | Inline Review Comments | comments | up | performance | output_count | productivity_time | worker | Aggregated using medians per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| O9 | Review Turnaround Time | hours | down | performance | duration | productivity_time | worker | Aggregated using medians per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| O10 | Changes Requested Ratio | proportion | up | performance | error_count | productivity_quality | worker | Aggregated using means for proportions per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |
| O11 | Approval Rate | proportion | neutral | performance | pass_rate | productivity_quality | worker | Aggregated using means for proportions per developer per period | p. 4 ✓ “Finally, review behavior is assessed through inline comments, review turnaround time, changes-requested ratio, and approval rate.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample |  | pre_vs_post | not_applicable | Figure 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Size, for Full sample. | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |
| E2 | T1 | T1 vs T2 | O1 | Full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on PR Size, for Full sample. | p. 5 ✓ “The DiD analysis refines the within-subject findings: only PR description length remains significant when compared against the control group.” |
| E3 | T1 | T1 vs C | O2 | Full sample |  | pre_vs_post | not_applicable | Figure 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Files Changed, for Full sample. | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| E4 | T1 | T1 vs T2 | O2 | Full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Files Changed, for Full sample. | p. 5 ✓ “However, this same pattern is observed among control developers in the DiD analysis (Table 2), indicating that it reflects broader ecosystem trends rather than agent-associated effects.” |
| E5 | T1 | T1 vs C | O3 | Full sample |  | pre_vs_post | not_applicable | Figure 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Commits per PR, for Full sample. | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |
| E6 | T1 | T1 vs T2 | O3 | Full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Commits per PR, for Full sample. | p. 5 ✓ “However, this same pattern is observed among control developers in the DiD analysis (Table 2), indicating that it reflects broader ecosystem trends rather than agent-associated effects.” |
| E7 | T1 | T1 vs C | O4 | Full sample |  | pre_vs_post | not_applicable | Figure 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for Full sample. | p. 5 ✓ “Additionally, PR Description Length shows the largest effect among all coding effort metrics. The median increases from 304.0 to 537.5 characters” |
| E8 | T1 | T1 vs T2 | O4 | Full sample |  | ai_vs_no_ai | not_applicable | Table 2, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on PR Description Length, for Full sample. | p. 5 ✓ “Treatment developers increase descriptions by +121.5 characters, while control developers show no change (pad j < 0.001, r = −0.323, medium effect).” |
| E9 | T1 | T1 vs C | O4 | Low exposure (≤14 agent PRs) |  | pre_vs_post | not_applicable |  | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for Low exposure (≤14 agent PRs). | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4%” |
| E10 | T1 | T1 vs C | O4 | High exposure (>14 agent PRs) |  | pre_vs_post | not_applicable |  | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for High exposure (>14 agent PRs). | p. 6 ✓ “Low-exposure developers increase description length by +67.5% (p < 0.001, r = 0.601), while high-exposure developers increase by +107.4%” |
| E11 | T1 | T1 vs C | O4 | High vs Low exposure |  | interaction | not_applicable |  | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for High vs Low exposure. | p. 6 ✓ “The significant difference between low- and high-exposure repositories indicates that the effect scales with agent exposure, supporting the interpretation of behavioral adaptation” |
| E12 | T1 | T1 vs C | O5 | Full sample |  | pre_vs_post | not_applicable | Figure 3, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Test File Ratio, for Full sample. | p. 6 ✓ “Test File Ratio. The median test file ratio is zero in both periods... Nevertheless, a statistically significant difference is observed (pad j = 0.021, r = 0.203, small).” |
| E13 | T1 | T1 vs T2 | O5 | Full sample |  | ai_vs_no_ai | not_applicable | Table 3, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Test File Ratio, for Full sample. | p. 7 ✓ “All three testing metrics remain significant after DiD validation, suggesting that the observed improvements are more strongly associated with agent adoption than broader ecosystem trends.” |
| E14 | T1 | T1 vs C | O6 | Full sample |  | pre_vs_post | not_applicable | Figure 3, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Co-change Rate, for Full sample. | p. 7 ✓ “Similarly, Co-change Rate: The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase” |
| E15 | T1 | T1 vs T2 | O6 | Full sample |  | ai_vs_no_ai | not_applicable | Table 3, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Co-change Rate, for Full sample. | p. 7 ✓ “All three testing metrics remain significant after DiD validation, suggesting that the observed improvements are more strongly associated with agent adoption than broader ecosystem trends.” |
| E16 | T1 | T1 vs C | O7 | Full sample |  | pre_vs_post | not_applicable | Figure 3, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Production-Conditioned Co-change Rate, for Full sample. | p. 7 ✓ “Additionally, Production-Conditioned Co-change Rate: When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231” |
| E17 | T1 | T1 vs T2 | O7 | Full sample |  | ai_vs_no_ai | not_applicable | Table 3, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Production-Conditioned Co-change Rate, for Full sample. | p. 7 ✓ “All three testing metrics remain significant after DiD validation, suggesting that the observed improvements are more strongly associated with agent adoption than broader ecosystem trends.” |
| E18 | T1 | T1 vs C | O8 | Full sample |  | pre_vs_post | not_applicable | Figure 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Inline Review Comments, for Full sample. | p. 8 ✓ “Inline Review Comments. The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j < 0.001, r = 0.244).” |
| E19 | T1 | T1 vs T2 | O8 | Full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Inline Review Comments, for Full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers” |
| E20 | T1 | T1 vs C | O9 | Full sample |  | pre_vs_post | not_applicable | Figure 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Review Turnaround Time, for Full sample. | p. 8 ✓ “Review Turnaround Time: Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j < 0.001, r = 0.192)” |
| E21 | T1 | T1 vs T2 | O9 | Full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Review Turnaround Time, for Full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers” |
| E22 | T1 | T1 vs C | O10 | Full sample |  | pre_vs_post | not_applicable | Figure 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Changes Requested Ratio, for Full sample. | p. 8 ✓ “Changes Requested: The proportion of reviews requesting changes declines (3.5% → 2.6%, pad j < 0.001, r = 0.259).” |
| E23 | T1 | T1 vs T2 | O10 | Full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Changes Requested Ratio, for Full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers” |
| E24 | T1 | T1 vs C | O11 | Full sample |  | pre_vs_post | not_applicable | Figure 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Approval Rate, for Full sample. | p. 8 ✓ “Approval Rate: The approval rate increases from 0.333 to 0.441 (+32.2%, pad j < 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” |
| E25 | T1 | T1 vs T2 | O11 | Full sample |  | ai_vs_no_ai | not_applicable | Table 4, Table 5 | In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Approval Rate, for Full sample. | p. 8 ✓ “None of the four metrics remains significant after DiD validation. Control developers exhibit the same directional patterns as treatment developers” |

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

| Metric | T reat. ∆ | Ctrl. ∆ | DiD pad j | r | Agent-Sp. |
|---|---|---|---|---|---|
| PR Size | +0.0 | −10.5 | +10.5 | 0.053 | −0.101 | No |
| Files Changed | +0.0 | +0.0 | +0.0 | 0.877 | 0.007 | No |
| Commits/PR | +0.0 | +0.0 | +0.0 | 0.836 | −0.018 | No |
| PR Description | +121.5 | +0.0 | +121.5 | <0.001 | −0.323 | Y es |

### Table 3 (p. 7) — DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.

Cells found on the page: 15/15 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD pad j | r | Agent-Sp. |
|---|---|---|---|---|---|
| Test File Ratio | 0.0 | 0.0 | 0.0 | <0.001 | −0.158 | Y es |
| Co-change Rate | 0.0 | 0.0 | 0.0 | <0.001 | −0.157 | Y es |
| Prod. Co-change | 0.0 | 0.0 | 0.0 | 0.006 | −0.139 | Y es |

### Table 4 (p. 8) — DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.

Cells found on the page: 20/20 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD pad j | r | Agent-Sp. |
|---|---|---|---|---|---|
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

Figure shows parallel trends, no raw numbers provided in text.

### Figure 2 (p. 6) — Distribution of coding effort metrics before and after agent adoption.

Figure shows distribution of metrics, no raw numbers provided in text.

### Figure 3 (p. 7) — Distribution of testing discipline metrics before and after agent adoption.

Figure shows distribution of testing metrics, no raw numbers provided in text.

### Figure 4 (p. 8) — Distribution of review behavior metrics before and after agent adoption.

Figure shows distribution of review metrics, no raw numbers provided in text.

### Numbers stated in the text

- p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” — Sample sizes and study design.
- p. 2 ✓ “Controlled experiments show substantial improvements in task completion speed – for example, Peng et al. [15] report a 55.8% increase in task completion speed with GitHub Copilot, while Ziegler et al.[26] find similar perceived productivity benefits.” — Productivity benefits in prior studies.
- p. 3 ✓ “We retain repositories that exhibit sustained agent activity spanning at least 90 calendar days, defined as a minimum of 90 days between the first and last agent-authored pull request, contain human-authored merged PRs in both pre- and post-adoption periods, and include at least one qualifying developer, yielding 103 treatment repositories.” — Repository inclusion criteria and sample size.
- p. 3 ✓ “We retain developers who contributed at least five merged PRs in both periods within the same repository, a threshold chosen to balance statistical stability with sample retention.” — Developer inclusion criteria.
- p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” — Control group sample sizes.
- p. 3 ✓ “To ensure data reliability, we remove invalid timestamps, exclude review turnaround times exceeding 720 hours (30 days), and retain only reviewers active in both periods.” — Data filtering criteria.
- p. 3 ✓ “Coding-related metrics are filtered to reduce the influence of extreme values, and when developer-period groups exceed 20 PRs, we randomly subsample 20 to balance statistical stability and computational cost.” — Sampling and filtering threshold.
- p. 4 ✓ “We operationalize developer behavior using 11 metrics across three dimensions, aggregating all measures per developer per period using medians for volume-based metrics and means for proportions.” — Number of metrics and aggregation methods.
- p. 4 ✓ “To further reduce selection bias between treatment and control repositories, we perform one-to-one nearest-neighbor propensity-score matching [18] based on programming language and log star count (caliper 0.2 standard deviations), achieving 83.2% language overlap and a median log star-distance of 0.52.” — Propensity score matching parameters.
- p. 4 ✓ “We also conduct a dose-response analysis by dividing repositories according to the median level of agent activity (14 PRs) to examine whether stronger agent exposure is associated with larger behavioral changes.” — Threshold for dose-response analysis.
- p. 4 ✓ “Allp-values are adjusted using the Benjamini–Hochberg [4] procedure across 11 tests (α= 0.05).” — Multiple testing correction parameters.
- p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” — Final dataset size.
- p. 5 ✓ “Across our analyses, seven of ten within-subject significant findings do not survive DiD validation, corresponding to a potential 70% misattribution rate for within-subject-only designs in this setting.” — Rate of misattribution in within-subject designs.
- p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” — Effect on PR size.
- p. 5 ✓ “The near-equal split between developers who increase versus decrease PR size (49.8% vs. 50.2%) indicates the absence of any systematic directional shift.” — Split in developer behavior regarding PR size.
- p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” — Within-subject differences for files changed and commits per PR.
- p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” — Changes in PR description length.
- p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” — DiD effect on PR description length.
- p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601), while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545), a difference of+39.8 percentage points.” — Effect of agent exposure on PR description length.
- p. 6 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” — Statistical significance of test file ratio change.
- p. 6 ✓ “Although only 16.9% of developers increase their test file ratio, the magnitude of those increases is sufficient to produce a meaningful rank-based effect, suggesting that testing improvements are concentrated within a subset of developers rather than uniformly across the population.” — Increase in test file ratio among developers.
- p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” — Increase in co-change rate.
- p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” — Increase in production-conditioned co-change rate.
- p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” — Decrease in inline comments per review.
- p. 8 ✓ “Only 34.8% of reviewers increase their commenting activity, indicating a broad reduction in review detail after adoption.” — Percentage of reviewers who increased commenting.
- p. 8 ✓ “Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” — Decrease in median turnaround time for reviews.
- p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” — Decline in proportion of reviews requesting changes.
- p. 8 ✓ “Only 18.2% of reviewers increase their rate of requesting changes, indicating that most reviewers become less strict in enforcing revisions.” — Percentage of reviewers increasing change requests.
- p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” — Increase in PR approval rate.
- p. 8 ✓ “A majority of reviewers (60.2%) approve a higher proportion of PRs after adoption, reinforcing the shift toward more permissive review practices.” — Percentage of reviewers who approve more PRs.
- p. 8 ✓ “All DiD effect sizes are negligible (|r|≤0.039 for three metrics).” — Effect sizes from DiD analysis.
- p. 8 ✓ “Turnaround time shows the largest treatment–control difference (−1.54 hours) but does not survive multiple testing correction (pad j = 0.090).” — Turnaround time difference between treatment and control.
- p. 9 ✓ “Because our analysis includes only reviewers active in both periods (n = 532), the findings likely represent conservative estimates of changes in review behavior.” — Number of reviewers active in both periods.
- p. 9 ✓ “For example, 65.3% of developers increase PR description length after adoption, whereas 34.7% decrease it; similarly, 34.8% increase inline review comments while 65.2% decrease them.” — Heterogeneity in developer behavioral changes.
- p. 9 ✓ “Developers in high-exposure repositories increase PR description length by+107.4%, compared with +67.5% in low-exposure repositories, indicating that the magnitude of the effect scales with agent usage.” — Dose-response effect on PR description length.
- p. 11 ✓ “This study examined whether AI coding agent adoption changes how developers code, test, and review using a longitudinal within-subject design with comparative validation across 669 developer–repository pairs.” — Summary of study sample and design.

## c. The estimates mapped to the estimands

### E1 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Size, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 5, row RQ1 \| PR Size | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  |  | 0.011 | rank-biserial correlation |  |  |  | 0.805 |  |  |  | p. 10 ✓ “RQ1 \| PR Size \| 0.805 \| 0.011 \| 0.053 \| 0/4 \| No effect” | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |

*Why est_E1 is the main estimate:* Central within-subject finding in the summary table.

### E2 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on PR Size, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 2, row PR Size | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 10.5 | difference_in_differences |  |  |  | 0.053 |  |  |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No” |  |

*Why est_E2 is the main estimate:* Central difference-in-differences result in the main table.

### E3 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Files Changed, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 5, row RQ1 \| Files Changed | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  |  | 0.154 | rank-biserial correlation |  |  |  | 0.004 |  |  |  | p. 10 ✓ “RQ1 \| Files Changed \| 0.004 \| 0.154 \| 0.877 \| 1/4 \| Ecosystem trend” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why est_E3 is the main estimate:* Central within-subject finding in the summary table.

### E4 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Files Changed, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 2, row Files Changed | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 0.0 | difference_in_differences |  |  |  | 0.877 |  |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No” |  |

*Why est_E4 is the main estimate:* Central difference-in-differences result in the main table.

### E5 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Commits per PR, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 5, row RQ1 \| Commits/PR | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  |  | 0.121 | rank-biserial correlation |  |  |  | 0.022 |  |  |  | p. 10 ✓ “RQ1 \| Commits/PR \| 0.022 \| 0.121 \| 0.836 \| 1/4 \| Ecosystem trend” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why est_E5 is the main estimate:* Central within-subject finding in the summary table.

### E6 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Commits per PR, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 2, row Commits/PR | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 0.0 | difference_in_differences |  |  |  | 0.836 |  |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No” |  |

*Why est_E6 is the main estimate:* Central difference-in-differences result in the main table.

### E7 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 5, row RQ1 \| PR Description | Within-subject Wilcoxon signed-rank test |  | 304.0 |  |  | 537.5 |  |  |  | 0.561 | rank-biserial correlation |  |  |  |  | <.001 |  |  | p. 10 ✓ “RQ1 \| PR Description \| <.001 \| 0.561 \| <.001 \| 4/4 \| agent-associated (large)” | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |
| est_E7_supp1 | supporting | text | Median paired difference |  | 304.0 |  |  | 537.5 |  |  |  | 117 | mean_difference |  |  |  |  | < 0.001 |  |  | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |  |
| est_E7_supp2 | supporting | text | Percentage change |  | 304.0 |  |  | 537.5 |  |  |  | 76.8 | percent_change |  |  |  |  | < 0.001 |  |  | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |  |

*Why est_E7_main is the main estimate:* Central within-subject finding in the summary table.

### E8 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on PR Description Length, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 2, row PR Description | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 121.5 | difference_in_differences |  |  |  |  | <0.001 |  |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es” | p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” |

*Why est_E8 is the main estimate:* Central difference-in-differences result in the main table.

### E9 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for Low exposure (≤14 agent PRs).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Percent change |  |  |  |  |  |  |  |  | 67.5 | percent_change |  |  |  |  | < 0.001 |  |  | p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601)” |  |
| est_E9_supp | supporting | text | Within-subject correlation |  |  |  |  |  |  |  |  | 0.601 | rank-biserial correlation |  |  |  |  | < 0.001 |  |  | p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601)” |  |

*Why est_E9 is the main estimate:* Low exposure subgroup effect reported in text.

### E10 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for High exposure (>14 agent PRs).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Percent change |  |  |  |  |  |  |  |  | 107.4 | percent_change |  |  |  |  | < 0.001 |  |  | p. 6 ✓ “while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545)” |  |
| est_E10_supp | supporting | text | Within-subject correlation |  |  |  |  |  |  |  |  | 0.545 | rank-biserial correlation |  |  |  |  | < 0.001 |  |  | p. 6 ✓ “while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545)” |  |

*Why est_E10 is the main estimate:* High exposure subgroup effect reported in text.

### E11 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on PR Description Length, for High vs Low exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Difference in percentage points |  |  |  |  |  |  |  |  | 39.8 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 6 ✓ “a difference of+39.8 percentage points.” |  |

*Why est_E11 is the main estimate:* Difference between exposure subgroups reported in text.

### E12 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Test File Ratio, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 5, row RQ2 \| Test File Ratio | Within-subject Wilcoxon signed-rank test |  |  |  |  |  |  |  |  | 0.203 | rank-biserial correlation |  |  |  | 0.021 |  |  |  | p. 10 ✓ “RQ2 \| Test File Ratio \| 0.021 \| 0.203 \| <.001 \| 3/4 \| agent-associated (small)” | p. 6 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” |

*Why est_E12 is the main estimate:* Central within-subject finding in the summary table.

### E13 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Test File Ratio, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 3, row Test File Ratio | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 0.0 | difference_in_differences |  |  |  |  | <0.001 |  |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es” |  |

*Why est_E13 is the main estimate:* Central difference-in-differences result in the main table.

### E14 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Co-change Rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 5, row RQ2 \| Co-change Rate | Within-subject Wilcoxon signed-rank test |  | 0.15 |  |  | 0.2 |  |  |  | 0.144 | rank-biserial correlation |  |  |  | 0.008 |  |  |  | p. 10 ✓ “RQ2 \| Co-change Rate \| 0.008 \| 0.144 \| <.001 \| 4/4 \| agent-associated (small)” | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |
| est_E14_supp | supporting | text | Percent change |  | 0.15 |  |  | 0.2 |  |  |  | 33.3 | percent_change |  |  |  | 0.008 |  |  |  | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |  |

*Why est_E14 is the main estimate:* Central within-subject finding in the summary table.

### E15 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Co-change Rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 3, row Co-change Rate | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 0.0 | difference_in_differences |  |  |  |  | <0.001 |  |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es” |  |

*Why est_E15 is the main estimate:* Central difference-in-differences result in the main table.

### E16 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Production-Conditioned Co-change Rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 5, row RQ2 \| Prod. Co-change | Within-subject Wilcoxon signed-rank test |  | 0.211 |  |  | 0.231 |  |  |  | 0.137 | rank-biserial correlation |  |  |  | 0.01 |  |  |  | p. 10 ✓ “RQ2 \| Prod. Co-change \| 0.010 \| 0.137 \| 0.006 \| 3/4 \| agent-associated (small)” | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |
| est_E16_supp | supporting | text | Percent change |  | 0.211 |  |  | 0.231 |  |  |  | 9.6 | percent_change |  |  |  | 0.01 |  |  |  | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |  |

*Why est_E16 is the main estimate:* Central within-subject finding in the summary table.

### E17 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Production-Conditioned Co-change Rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 3, row Prod. Co-change | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 0.0 | difference_in_differences |  |  |  | 0.006 |  |  |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es” |  |

*Why est_E17 is the main estimate:* Central difference-in-differences result in the main table.

### E18 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Inline Review Comments, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 5, row RQ3 \| Inline Comments | Within-subject Wilcoxon signed-rank test |  | 5.0 |  |  | 4.0 |  |  |  | 0.244 | rank-biserial correlation |  |  |  |  | <.001 |  |  | p. 10 ✓ “RQ3 \| Inline Comments \| <.001 \| 0.244 \| 0.649 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |
| est_E18_supp | supporting | text | Percent change |  | 5.0 |  |  | 4.0 |  |  |  | -20.0 | percent_change |  |  |  |  | < 0.001 |  |  | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |  |

*Why est_E18 is the main estimate:* Central within-subject finding in the summary table.

### E19 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Inline Review Comments, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 4, row Inline Comments | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | -1.0 | difference_in_differences |  |  |  | 0.649 |  |  |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No” |  |

*Why est_E19 is the main estimate:* Central difference-in-differences result in the main table.

### E20 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Review Turnaround Time, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table 5, row RQ3 \| Turnaround | Within-subject Wilcoxon signed-rank test |  | 20.43 |  |  | 16.75 |  |  |  | 0.192 | rank-biserial correlation |  |  |  |  | <.001 |  |  | p. 10 ✓ “RQ3 \| Turnaround \| <.001 \| 0.192 \| 0.090 \| 2/4 \| Ecosystem trend” | p. 8 ✓ “Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” |
| est_E20_supp | supporting | text | Percent change |  | 20.43 |  |  | 16.75 |  |  |  | -18.0 | percent_change |  |  |  |  | < 0.001 |  |  | p. 8 ✓ “Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” |  |

*Why est_E20 is the main estimate:* Central within-subject finding in the summary table.

### E21 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Review Turnaround Time, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table 4, row Turnaround (h) | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | -1.54 | difference_in_differences |  |  |  | 0.09 |  |  |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No” | p. 8 ✓ “Turnaround time shows the largest treatment–control difference (−1.54 hours) but does not survive multiple testing correction (pad j = 0.090).” |

*Why est_E21 is the main estimate:* Central difference-in-differences result in the main table.

### E22 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Changes Requested Ratio, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Table 5, row RQ3 \| Changes Req’d | Within-subject Wilcoxon signed-rank test |  | 3.5 |  |  | 2.6 |  |  |  | 0.259 | rank-biserial correlation |  |  |  |  | <.001 |  |  | p. 10 ✓ “RQ3 \| Changes Req’d \| <.001 \| 0.259 \| 0.828 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” |

*Why est_E22 is the main estimate:* Central within-subject finding in the summary table.

### E23 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Changes Requested Ratio, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Table 4, row Changes Req’d | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 0.0 | difference_in_differences |  |  |  | 0.828 |  |  |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No” |  |

*Why est_E23 is the main estimate:* Central difference-in-differences result in the main table.

### E24 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Pre-adoption (Treatment Developers) on Approval Rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Table 5, row RQ3 \| Approval Rate | Within-subject Wilcoxon signed-rank test |  | 0.333 |  |  | 0.441 |  |  |  | 0.411 | rank-biserial correlation |  |  |  |  | <.001 |  |  | p. 10 ✓ “RQ3 \| Approval Rate \| <.001 \| 0.411 \| 0.877 \| 1/4 \| Ecosystem trend” | p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” |
| est_E24_supp | supporting | text | Percent change |  | 0.333 |  |  | 0.441 |  |  |  | 32.2 | percent_change |  |  |  |  | < 0.001 |  |  | p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” |  |

*Why est_E24 is the main estimate:* Central within-subject finding in the summary table.

### E25 — In Software Development (Coding, Testing, Reviewing), Post-adoption (Treatment Developers) versus Control Group on Approval Rate, for Full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Table 4, row Approval Rate | Difference-in-Differences analysis |  |  |  |  |  |  |  |  | 0.05 | difference_in_differences |  |  |  | 0.877 |  |  |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No” |  |

*Why est_E25 is the main estimate:* Central difference-in-differences result in the main table.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" (p. 11 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | null (p. 4 ✓) |
| period_start_month | null |
| period_end_year | null (p. 4 ✓) |
| period_end_month | null |
| sample_size | 897 (p. 4 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | ["other"] [proposed: developer behavior] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study uses the AIDev dataset to examine developers' coding, testing, and code review behavior before and after the introduction of AI agents to GitHub repositories, comparing them with developers in control repositories." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software Development (Coding, Testing, Reviewing)" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-adoption (Treatment Developers)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "treatment repositories" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Development before AI agent adoption" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-adoption (Treatment Developers)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "treatment repositories" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Sustained collaboration with AI coding agents" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "AI coding agents" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | true (p. 3 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "control repositories" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 228 (p. 4 ✓) |
| arm_description | "Development in repositories without AI agents" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 59 result row(s) (25 reference-arm rows, 50 marked main). Quotes found: 150/150.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | PR Size | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, row RQ1 \| PR Size |
| T1 | T1 | C | PR Size | Full sample |  | main | ✓ |  |  |  |  |  | 0.805 | Table 5, row RQ1 \| PR Size |
| T1 | T2 |  | PR Size | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, row PR Size |
| T1 | T1 | T2 | PR Size | Full sample |  | main | ✓ |  |  |  |  |  | 0.053 | Table 2, row PR Size |
| T1 | C |  | Files Changed | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, row RQ1 \| Files Changed |
| T1 | T1 | C | Files Changed | Full sample |  | main | ✓ |  |  |  |  |  | 0.004 | Table 5, row RQ1 \| Files Changed |
| T1 | T2 |  | Files Changed | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, row Files Changed |
| T1 | T1 | T2 | Files Changed | Full sample |  | main | ✓ |  |  |  |  |  | 0.877 | Table 2, row Files Changed |
| T1 | C |  | Commits per PR | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, row RQ1 \| Commits/PR |
| T1 | T1 | C | Commits per PR | Full sample |  | main | ✓ |  |  |  |  |  | 0.022 | Table 5, row RQ1 \| Commits/PR |
| T1 | T2 |  | Commits per PR | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, row Commits/PR |
| T1 | T1 | T2 | Commits per PR | Full sample |  | main | ✓ |  |  |  |  |  | 0.836 | Table 2, row Commits/PR |
| T1 | C |  | PR Description Length | Full sample |  | reference | ✓ |  | 304.0 |  |  |  |  | Table 5, row RQ1 \| PR Description |
| T1 | T1 | C | PR Description Length | Full sample |  | main | ✓ |  | 537.5 |  |  |  | <.001 | Table 5, row RQ1 \| PR Description |
| T1 | T1 | C | PR Description Length | Full sample |  | supporting |  |  | 537.5 |  |  |  | < 0.001 | text |
| T1 | T1 | C | PR Description Length | Full sample |  | supporting |  |  | 537.5 |  |  |  | < 0.001 | text |
| T1 | T2 |  | PR Description Length | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, row PR Description |
| T1 | T1 | T2 | PR Description Length | Full sample |  | main | ✓ |  |  |  |  |  | <0.001 | Table 2, row PR Description |
| T1 | C |  | PR Description Length | Low exposure (≤14 agent PRs) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | Low exposure (≤14 agent PRs) |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T1 | T1 | C | PR Description Length | Low exposure (≤14 agent PRs) |  | supporting |  |  |  |  |  |  | < 0.001 | text |
| T1 | C |  | PR Description Length | High exposure (>14 agent PRs) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | High exposure (>14 agent PRs) |  | main | ✓ |  |  |  |  |  | < 0.001 | text |
| T1 | T1 | C | PR Description Length | High exposure (>14 agent PRs) |  | supporting |  |  |  |  |  |  | < 0.001 | text |
| T1 | C |  | PR Description Length | High vs Low exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | High vs Low exposure |  | main | ✓ |  |  |  |  |  |  | text |
| T1 | C |  | Test File Ratio | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, row RQ2 \| Test File Ratio |
| T1 | T1 | C | Test File Ratio | Full sample |  | main | ✓ |  |  |  |  |  | 0.021 | Table 5, row RQ2 \| Test File Ratio |
| T1 | T2 |  | Test File Ratio | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Test File Ratio |
| T1 | T1 | T2 | Test File Ratio | Full sample |  | main | ✓ |  |  |  |  |  | <0.001 | Table 3, row Test File Ratio |
| T1 | C |  | Co-change Rate | Full sample |  | reference | ✓ |  | 0.15 |  |  |  |  | Table 5, row RQ2 \| Co-change Rate |
| T1 | T1 | C | Co-change Rate | Full sample |  | main | ✓ |  | 0.2 |  |  |  | 0.008 | Table 5, row RQ2 \| Co-change Rate |
| T1 | T1 | C | Co-change Rate | Full sample |  | supporting |  |  | 0.2 |  |  |  | 0.008 | text |
| T1 | T2 |  | Co-change Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Co-change Rate |
| T1 | T1 | T2 | Co-change Rate | Full sample |  | main | ✓ |  |  |  |  |  | <0.001 | Table 3, row Co-change Rate |
| T1 | C |  | Production-Conditioned Co-change Rate | Full sample |  | reference | ✓ |  | 0.211 |  |  |  |  | Table 5, row RQ2 \| Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | Full sample |  | main | ✓ |  | 0.231 |  |  |  | 0.01 | Table 5, row RQ2 \| Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | Full sample |  | supporting |  |  | 0.231 |  |  |  | 0.01 | text |
| T1 | T2 |  | Production-Conditioned Co-change Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Prod. Co-change |
| T1 | T1 | T2 | Production-Conditioned Co-change Rate | Full sample |  | main | ✓ |  |  |  |  |  | 0.006 | Table 3, row Prod. Co-change |
| T1 | C |  | Inline Review Comments | Full sample |  | reference | ✓ |  | 5.0 |  |  |  |  | Table 5, row RQ3 \| Inline Comments |
| T1 | T1 | C | Inline Review Comments | Full sample |  | main | ✓ |  | 4.0 |  |  |  | <.001 | Table 5, row RQ3 \| Inline Comments |
| T1 | T1 | C | Inline Review Comments | Full sample |  | supporting |  |  | 4.0 |  |  |  | < 0.001 | text |
| T1 | T2 |  | Inline Review Comments | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, row Inline Comments |
| T1 | T1 | T2 | Inline Review Comments | Full sample |  | main | ✓ |  |  |  |  |  | 0.649 | Table 4, row Inline Comments |
| T1 | C |  | Review Turnaround Time | Full sample |  | reference | ✓ |  | 20.43 |  |  |  |  | Table 5, row RQ3 \| Turnaround |
| T1 | T1 | C | Review Turnaround Time | Full sample |  | main | ✓ |  | 16.75 |  |  |  | <.001 | Table 5, row RQ3 \| Turnaround |
| T1 | T1 | C | Review Turnaround Time | Full sample |  | supporting |  |  | 16.75 |  |  |  | < 0.001 | text |
| T1 | T2 |  | Review Turnaround Time | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, row Turnaround (h) |
| T1 | T1 | T2 | Review Turnaround Time | Full sample |  | main | ✓ |  |  |  |  |  | 0.09 | Table 4, row Turnaround (h) |
| T1 | C |  | Changes Requested Ratio | Full sample |  | reference | ✓ |  | 3.5 |  |  |  |  | Table 5, row RQ3 \| Changes Req’d |
| T1 | T1 | C | Changes Requested Ratio | Full sample |  | main | ✓ |  | 2.6 |  |  |  | <.001 | Table 5, row RQ3 \| Changes Req’d |
| T1 | T2 |  | Changes Requested Ratio | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, row Changes Req’d |
| T1 | T1 | T2 | Changes Requested Ratio | Full sample |  | main | ✓ |  |  |  |  |  | 0.828 | Table 4, row Changes Req’d |
| T1 | C |  | Approval Rate | Full sample |  | reference | ✓ |  | 0.333 |  |  |  |  | Table 5, row RQ3 \| Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | main | ✓ |  | 0.441 |  |  |  | <.001 | Table 5, row RQ3 \| Approval Rate |
| T1 | T1 | C | Approval Rate | Full sample |  | supporting |  |  | 0.441 |  |  |  | < 0.001 | text |
| T1 | T2 |  | Approval Rate | Full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, row Approval Rate |
| T1 | T1 | T2 | Approval Rate | Full sample |  | main | ✓ |  |  |  |  |  | 0.877 | Table 4, row Approval Rate |

### Checks: 15 failing, 64 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 897 does not appear in its quote
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].results[1].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[5].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[9].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[13].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[20].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[23].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[27].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[31].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[36].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[41].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[46].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[51].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **fail** `tasks[0].results[55].effect_type` not_in_options: 'rank-biserial correlation' is not a category of effect_type
- **warn** `tasks[0].results[1]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[5]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[9]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[13]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[14]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[15]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[19]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[20]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[22]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[23]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[27]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[31]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[32]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[36]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[37]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[41]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[42]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[46]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[47]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[51]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[55]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `tasks[0].results[56]` contrast_mismatch: contrast_type 'pre_vs_post' against a reference arm of type 'no_ai_concurrent'
- **warn** `estimates[est_E3]` number_not_in_source_row: p_value = 0.004 is not in the cited row “RQ1” nor its SE row
- **warn** `estimates[est_E5]` number_not_in_source_row: p_value = 0.022 is not in the cited row “RQ1” nor its SE row
- **warn** `estimates[est_E7_main]` number_not_in_source_row: mean_ref = 304.0 is not in the cited row “RQ1” nor its SE row
- **warn** `estimates[est_E7_main]` number_not_in_source_row: mean_treat = 537.5 is not in the cited row “RQ1” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: p_value = 0.008 is not in the cited row “RQ2” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: mean_ref = 0.15 is not in the cited row “RQ2” nor its SE row
- **warn** `estimates[est_E14]` number_not_in_source_row: mean_treat = 0.2 is not in the cited row “RQ2” nor its SE row
- **warn** `estimates[est_E16]` number_not_in_source_row: p_value = 0.01 is not in the cited row “RQ2” nor its SE row
- **warn** `estimates[est_E16]` number_not_in_source_row: mean_ref = 0.211 is not in the cited row “RQ2” nor its SE row
- **warn** `estimates[est_E16]` number_not_in_source_row: mean_treat = 0.231 is not in the cited row “RQ2” nor its SE row
- **warn** `estimates[est_E18]` number_not_in_source_row: mean_ref = 5.0 is not in the cited row “RQ3” nor its SE row
- **warn** `estimates[est_E20]` number_not_in_source_row: mean_ref = 20.43 is not in the cited row “RQ3” nor its SE row
- **warn** `estimates[est_E20]` number_not_in_source_row: mean_treat = 16.75 is not in the cited row “RQ3” nor its SE row
- **warn** `estimates[est_E22]` number_not_in_source_row: mean_ref = 3.5 is not in the cited row “RQ3” nor its SE row
- **warn** `estimates[est_E22]` number_not_in_source_row: mean_treat = 2.6 is not in the cited row “RQ3” nor its SE row
- **warn** `estimates[est_E24]` number_not_in_source_row: mean_ref = 0.333 is not in the cited row “RQ3” nor its SE row
- **warn** `estimates[est_E24]` number_not_in_source_row: mean_treat = 0.441 is not in the cited row “RQ3” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “DiD pad j” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “r” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[5]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[3]` exhibit_column_unreferenced: column “DiD pad j” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “r” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[5]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[2]` exhibit_column_unreferenced: column “Ctrl. ∆” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[3]` exhibit_column_unreferenced: column “DiD pad j” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[4]` exhibit_column_unreferenced: column “r” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 4].panels[0].header[5]` exhibit_column_unreferenced: column “Agent-Sp.” of Table 4 is never cited although the panel is in use
- **warn** `exhibits[Table 5].panels[0].rows[1]` exhibit_row_unreferenced: row “RQ1” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[2]` exhibit_row_unreferenced: row “RQ1” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[3]` exhibit_row_unreferenced: row “RQ1” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[5]` exhibit_row_unreferenced: row “RQ2” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[6]` exhibit_row_unreferenced: row “RQ2” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[8]` exhibit_row_unreferenced: row “RQ3” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[9]` exhibit_row_unreferenced: row “RQ3” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].rows[10]` exhibit_row_unreferenced: row “RQ3” of Table 5 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 5].panels[0].header[1]` exhibit_column_unreferenced: column “Metric” of Table 5 is never cited although the panel is in use
- …
