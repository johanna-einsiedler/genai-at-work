# Split extraction, a trial — Does Working with AI Agents Change How Developers Code, Test, and Review? (nda42173426e)

Four passes run 2026-12-03 05:34 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 71,700 input and 79,335 output tokens, about $1.10. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software Development and Code Review | Developers working in repositories, contributing code through pull requests and reviewing other developers' code over a longitudinal period. | 669 developers across 103 treatment repositories and 228 developers across 148 control repositories | p. 4 ✓ “We operationalize developer behavior using 11 metrics across three dimensions, aggregating all measures per developer per period” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Treatment group before adoption | Pre-adoption period with no autonomous AI-agent participation | Treatment group developers | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “For each treatment repository, we define the adoption point as the timestamp of the first observable agent-authored pull request” |
| T1 | T1 |  |  | Treatment group after adoption | Observable adoption of AI coding agents | Treatment group developers | 669 | p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories” | p. 3 ✓ “first observable agent-authored pull request, representing the earliest repository-level evidence of autonomous AI-agent participation.” |
| C2 | T1 | yes | no_ai_concurrent | Control group | No agent activity (post pseudo-adoption period used for DiD) | Control group developers | 228 | p. 4 ✓ “and 228 pairs from 148 control repositories.” | p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | PR Size | volume | neutral | performance | output_count | productivity_time | worker | Median per developer | p. 5 ✓ “PR Size. shows no significant change” |
| O2 | Files Changed | files | neutral | performance | output_count | productivity_time | worker | Median per developer | p. 5 ✓ “Similarly, Files Changed and Commits per PR shows statistically significant within-subject differences” |
| O3 | Commits per PR | commits | neutral | performance | output_count | productivity_time | worker | Median per developer | p. 4 ✓ “Coding effort is captured through PR size, files changed, commits per PR, and PR description length.” |
| O4 | PR Description Length | characters | neutral | performance | other | other | worker | Median per developer | p. 5 ✓ “Additionally, PR Description Length shows the largest effect among all coding effort metrics.” |
| O5 | Test File Ratio | ratio | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | worker | Mean per developer | p. 6 ✓ “The median test file ratio is zero in both periods, indicating that most developers do not include test files in the majority of their PRs.” |
| O6 | Co-change Rate | ratio | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | worker | Mean per developer | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase” |
| O7 | Production-Conditioned Co-change Rate | ratio | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | worker | Mean per developer | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231” |
| O8 | Inline Comments | comments | neutral | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | Median per developer | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0” |
| O9 | Review Turnaround Time | hours | down | performance | duration | productivity_time | worker | Median per developer | p. 8 ✓ “Median turnaround time decreases from 20.43 to 16.75 hours” |
| O10 | Changes-Requested Ratio | ratio | neutral | performance | other | productivity_quality | worker | Mean per developer | p. 8 ✓ “The proportion of reviews requesting changes declines” |
| O11 | Approval Rate | ratio | neutral | performance | pass_rate | productivity_quality | worker | Mean per developer | p. 8 ✓ “The approval rate increases from 0.333 to 0.441” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_ws | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Size. | p. 5 ✓ “shows no significant change” |
| E1_did | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on PR Size. | p. 4 ✓ “To distinguish agent-related changes from broader ecosystem trends, we evaluate per-developer DiD deltas” |
| E2_ws | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Files Changed. | p. 5 ✓ “statistically significant within-subject differences” |
| E2_did | T1 | T1 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Files Changed. | p. 5 ✓ “indicating that it reflects broader ecosystem trends rather than agent-associated effects.” |
| E3_ws | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Commits per PR. | p. 5 ✓ “statistically significant within-subject differences” |
| E3_did | T1 | T1 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Commits per PR. | p. 5 ✓ “indicating that it reflects broader ecosystem trends rather than agent-associated effects.” |
| E4_ws | T1 | T1 vs C | O4 | full sample |  | pre_vs_post |  | Table 2, Table 5, Figure 2 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length. | p. 5 ✓ “PR Description Length shows the largest effect among all coding effort metrics.” |
| E4_did | T1 | T1 vs C2 | O4 | full sample |  | ai_vs_no_ai |  | Table 2, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on PR Description Length. | p. 5 ✓ “only PR description length remains significant when compared against the control group.” |
| E4_low | T1 | T1 vs C | O4 | low exposure |  | pre_vs_post |  |  | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for low exposure. | p. 6 ✓ “Low-exposure developers increase description length by +67.5%” |
| E4_high | T1 | T1 vs C | O4 | high exposure |  | pre_vs_post |  |  | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for high exposure. | p. 6 ✓ “while high-exposure developers increase by +107.4%” |
| E4_diff | T1 | T1 vs C | O4 | high vs low exposure |  | interaction |  |  | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for high vs low exposure. | p. 6 ✓ “The significant difference between low- and high-exposure repositories indicates that the effect scales with agent exposure” |
| E5_ws | T1 | T1 vs C | O5 | full sample |  | pre_vs_post |  | Table 3, Table 5, Figure 3 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Test File Ratio. | p. 6 ✓ “Nevertheless, a statistically significant difference is observed” |
| E5_did | T1 | T1 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Test File Ratio. | p. 7 ✓ “All three testing metrics remain significant after DiD validation” |
| E6_ws | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Table 3, Table 5, Figure 3 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Co-change Rate. | p. 7 ✓ “The proportion of PRs that include both production and test changes rises” |
| E6_did | T1 | T1 vs C2 | O6 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Co-change Rate. | p. 7 ✓ “All three testing metrics remain significant after DiD validation” |
| E7_ws | T1 | T1 vs C | O7 | full sample |  | pre_vs_post |  | Table 3, Table 5, Figure 3 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Production-Conditioned Co-change Rate. | p. 7 ✓ “This provides a more conservative estimate by focusing specifically on scenarios where testing is most relevant.” |
| E7_did | T1 | T1 vs C2 | O7 | full sample |  | ai_vs_no_ai |  | Table 3, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Production-Conditioned Co-change Rate. | p. 7 ✓ “All three testing metrics remain significant after DiD validation” |
| E8_ws | T1 | T1 vs C | O8 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Inline Comments. | p. 8 ✓ “Only 34.8% of reviewers increase their commenting activity, indicating a broad reduction in review detail after adoption.” |
| E8_did | T1 | T1 vs C2 | O8 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Inline Comments. | p. 8 ✓ “None of the four metrics remains significant after DiD validation.” |
| E9_ws | T1 | T1 vs C | O9 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Review Turnaround Time. | p. 8 ✓ “with 57.0% of reviewers completing reviews more quickly.” |
| E9_did | T1 | T1 vs C2 | O9 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Review Turnaround Time. | p. 8 ✓ “None of the four metrics remains significant after DiD validation.” |
| E10_ws | T1 | T1 vs C | O10 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Changes-Requested Ratio. | p. 8 ✓ “Only 18.2% of reviewers increase their rate of requesting changes, indicating that most reviewers become less strict in enforcing revisions.” |
| E10_did | T1 | T1 vs C2 | O10 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Changes-Requested Ratio. | p. 8 ✓ “None of the four metrics remains significant after DiD validation.” |
| E11_ws | T1 | T1 vs C | O11 | full sample |  | pre_vs_post |  | Table 4, Table 5, Figure 4 | In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Approval Rate. | p. 8 ✓ “A majority of reviewers (60.2%) approve a higher proportion of PRs after adoption” |
| E11_did | T1 | T1 vs C2 | O11 | full sample |  | ai_vs_no_ai |  | Table 4, Table 5 | In Software Development and Code Review, Treatment group after adoption versus Control group on Approval Rate. | p. 8 ✓ “None of the four metrics remains significant after DiD validation.” |

## b. The exhibits as printed

### Table 1 (p. 4) — Table 1 Dataset summary for treatment and control groups.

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

### Table 2 (p. 6) — Table 2 DiD results for coding effort (BH-adjusted).

Cells found on the page: 20/20 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD | pad j | r | Agent-Sp. |
|---|---|---|---|---|---|---|
| PR Size | +0.0 | −10.5 | +10.5 | 0.053 | −0.101 | No |
| Files Changed | +0.0 | +0.0 | +0.0 | 0.877 | 0.007 | No |
| Commits/PR | +0.0 | +0.0 | +0.0 | 0.836 | −0.018 | No |
| PR Description | +121.5 | +0.0 | +121.5 | <0.001 | −0.323 | Y es |

### Table 3 (p. 7) — Table 3 DiD results for testing discipline (BH-adjusted). All three effects remained significant after comparative validation.

Cells found on the page: 15/15 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD | pad j | r | Agent-Sp. |
|---|---|---|---|---|---|---|
| Test File Ratio | 0.0 | 0.0 | 0.0 | <0.001 | −0.158 | Y es |
| Co-change Rate | 0.0 | 0.0 | 0.0 | <0.001 | −0.157 | Y es |
| Prod. Co-change | 0.0 | 0.0 | 0.0 | 0.006 | −0.139 | Y es |

### Table 4 (p. 8) — Table 4 DiD results for review behavior (BH-adjusted). None remained significant after comparative validation.

Cells found on the page: 20/20 (table_cells).

| Metric | T reat. ∆ | Ctrl. ∆ | DiD | pad j | r | Agent-Sp. |
|---|---|---|---|---|---|---|
| Inline Comments | −1.00 | +0.00 | −1.00 | 0.649 | −0.039 | No |
| Turnaround (h) | −1.59 | −0.05 | −1.54 | 0.090 | 0.094 | No |
| Changes Req’d | +0.00 | +0.00 | +0.00 | 0.828 | 0.022 | No |
| Approval Rate | +0.05 | +0.00 | +0.05 | 0.877 | −0.009 | No |

### Table 5 (p. 10) — Table 5 Summary of within-subject and DiD findings across all metrics (BH-adjusted).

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

### Figure 1 (p. 5) — Figure 1 Parallel pre-adoption trends for treatment repositories and median-split control repositories used in the Difference-in-Differences analysis.

Line graphs displaying parallel trends before adoption.

### Figure 2 (p. 6) — Figure 2 Distribution of coding effort metrics before and after agent adoption.

Visualizes the distributions of coding effort metrics.

### Figure 3 (p. 7) — Figure 3 Distribution of testing discipline metrics before and after agent adoption.

Visualizes testing discipline metrics changes.

### Figure 4 (p. 8) — Figure 4 Distribution of review behavior metrics before and after agent adoption.

Visualizes review behavior metrics changes.

### Numbers stated in the text

- p. 2 ✓ “To answer this question, we conduct a longitudinal study of 669 developers across 103 repositories using the AIDev dataset and complement within-subject analyses with a (DiD) design using 228 control developers from repositories without agent activity.” — sample size of the study
- p. 2 ✓ “Controlled experiments show substantial improvements in task completion speed – for example, Peng et al. [15] report a 55.8% increase in task completion speed with GitHub Copilot, while Ziegler et al.[26] find similar perceived productivity benefits.” — prior study productivity gain
- p. 3 ✓ “We retain repositories that exhibit sustained agent activity spanning at least 90 calendar days, defined as a minimum of 90 days between the first and last agent-authored pull request, contain human-authored merged PRs in both pre- and post-adoption periods, and include at least one qualifying developer, yielding 103 treatment repositories.” — treatment repositories sample
- p. 3 ✓ “We retain developers who contributed at least five merged PRs in both periods within the same repository, a threshold chosen to balance statistical stability with sample retention.” — developer inclusion threshold
- p. 3 ✓ “For the control group, we identify 148 repositories with no agent activity and apply the same developer criteria, yielding 228 qualified developers.” — control repositories and developers
- p. 3 ✓ “To ensure data reliability, we remove invalid timestamps, exclude review turnaround times exceeding 720 hours (30 days), and retain only reviewers active in both periods.” — outlier exclusion threshold
- p. 3 ✓ “Coding-related metrics are filtered to reduce the influence of extreme values, and when developer-period groups exceed 20 PRs, we randomly subsample 20 to balance statistical stability and computational cost.” — subsampling PRs
- p. 4 ✓ “We operationalize developer behavior using 11 metrics across three dimensions, aggregating all measures per developer per period using medians for volume-based metrics and means for proportions.” — number of metrics
- p. 4 ✓ “To further reduce selection bias between treatment and control repositories, we perform one-to-one nearest-neighbor propensity-score matching [18] based on programming language and log star count (caliper 0.2 standard deviations), achieving 83.2% language overlap and a median log star-distance of 0.52.” — propensity score matching results
- p. 4 ✓ “We also conduct a dose-response analysis by dividing repositories according to the median level of agent activity (14 PRs) to examine whether stronger agent exposure is associated with larger behavioral changes.” — median level of agent activity
- p. 4 ✓ “All p-values are adjusted using the Benjamini–Hochberg [4] procedure across 11 tests (α= 0.05).” — p-value adjustment tests and alpha
- p. 4 ✓ “Our final dataset comprises 669 developer–repository pairs from 103 treatment repositories and 228 pairs from 148 control repositories.” — final dataset size
- p. 5 ✓ “Across our analyses, seven of ten within-subject significant findings do not survive DiD validation, corresponding to a potential 70% misattribution rate for within-subject-only designs in this setting.” — misattribution rate
- p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” — PR size change significance
- p. 5 ✓ “The near-equal split between developers who increase versus decrease PR size (49.8% vs. 50.2%) indicates the absence of any systematic directional shift.” — split of developers by PR size change
- p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” — Files changed and commits per PR significance
- p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” — PR description length median increase
- p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” — DiD result for description length
- p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601), while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545), a difference of+39.8 percentage points.” — description length increase by exposure level
- p. 6 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” — Test file ratio within-subject difference
- p. 6 ✓ “Although only 16.9% of developers increase their test file ratio, the magnitude of those increases is sufficient to produce a meaningful rank-based effect, suggesting that testing improvements are concentrated within a subset of developers rather than uniformly across the population.” — proportion of developers increasing test file ratio
- p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” — co-change rate median increase
- p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” — production-conditioned co-change rate increase
- p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” — inline comments per review median decrease
- p. 8 ✓ “Only 34.8% of reviewers increase their commenting activity, indicating a broad reduction in review detail after adoption.” — proportion of reviewers increasing commenting activity
- p. 8 ✓ “Review Turnaround Time:Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192), with 57.0% of reviewers completing reviews more quickly.” — review turnaround time median decrease
- p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” — reviews requesting changes decline
- p. 8 ✓ “Only 18.2% of reviewers increase their rate of requesting changes, indicating that most reviewers become less strict in enforcing revisions.” — reviewers increasing rate of requesting changes
- p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411), representing the strongest within-subject effect in review behavior.” — approval rate increase
- p. 8 ✓ “A majority of reviewers (60.2%) approve a higher proportion of PRs after adoption, reinforcing the shift toward more permissive review practices.” — proportion of reviewers approving more PRs
- p. 8 ✓ “All DiD effect sizes are negligible (|r|≤0.039 for three metrics).” — DiD effect sizes for review metrics
- p. 9 ✓ “Because our analysis includes only reviewers active in both periods (n = 532), the findings likely represent conservative estimates of changes in review behavior.” — number of active reviewers in both periods
- p. 9 ✓ “For example, 65.3% of developers increase PR description length after adoption, whereas 34.7% decrease it; similarly, 34.8% increase inline review comments while 65.2% decrease them.” — heterogeneity of behavioral changes
- p. 9 ✓ “Developers in high-exposure repositories increase PR description length by+107.4%, compared with +67.5% in low-exposure repositories, indicating that the magnitude of the effect scales with agent usage.” — PR description length increase by exposure level
- p. 11 ✓ “This study examined whether AI coding agent adoption changes how developers code, test, and review using a longitudinal within-subject design with comparative validation across 669 developer–repository pairs.” — final sample of developer-repository pairs

## c. The estimates mapped to the estimands

### E1_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Size.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_ws_main | main | Table 2, col Treat. ∆, row PR Size | Within-subject difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference | volume |  |  | 0.805 | 0.805 | 0.011 |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No \|” | p. 5 ✓ “PR Size. shows no significant change (pad j = 0.805, r = 0.011, negligible).” |

*Why E1_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E1_did — In Software Development and Code Review, Treatment group after adoption versus Control group on PR Size.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_did_main | main | Table 2, col DiD, row PR Size | Difference-in-differences |  |  |  |  |  |  |  | +10.5 | 10.5 | difference_in_differences | volume |  |  | 0.053 | 0.053 | −0.101 |  | p. 6 ✓ “PR Size \| +0.0 \| −10.5 \| +10.5 \| 0.053 \| −0.101 \| No \|” |  |

*Why E1_did_main is the main estimate:* Main table reporting the DiD effect.

### E2_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Files Changed.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_ws_main | main | Table 2, col Treat. ∆, row Files Changed | Within-subject difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference | files |  |  | 0.004 | 0.004 |  |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No \|” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why E2_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E2_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Files Changed.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_did_main | main | Table 2, col DiD, row Files Changed | Difference-in-differences |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences | files |  |  | 0.877 | 0.877 | 0.007 |  | p. 6 ✓ “Files Changed \| +0.0 \| +0.0 \| +0.0 \| 0.877 \| 0.007 \| No \|” |  |

*Why E2_did_main is the main estimate:* Main table reporting the DiD effect.

### E3_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Commits per PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_ws_main | main | Table 2, col Treat. ∆, row Commits/PR | Within-subject difference |  |  |  |  |  |  |  | +0.0 | 0.0 | mean_difference | commits |  |  | 0.022 | 0.022 |  |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No \|” | p. 5 ✓ “Similarly,Files Changed and Commits per PR shows statistically significant within-subject differences (pad j = 0.004 and 0.022, small effects) despite identical medians.” |

*Why E3_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E3_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Commits per PR.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_did_main | main | Table 2, col DiD, row Commits/PR | Difference-in-differences |  |  |  |  |  |  |  | +0.0 | 0.0 | difference_in_differences | commits |  |  | 0.836 | 0.836 | −0.018 |  | p. 6 ✓ “Commits/PR \| +0.0 \| +0.0 \| +0.0 \| 0.836 \| −0.018 \| No \|” |  |

*Why E3_did_main is the main estimate:* Main table reporting the DiD effect.

### E4_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_ws_main | main | Table 2, col Treat. ∆, row PR Description | Within-subject difference |  | 304.0 |  |  | 537.5 |  |  | +121.5 | 121.5 | mean_difference | characters |  |  |  | < 0.001 | 0.561 |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es \|” | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |
| E4_ws_text | supporting | text | Median paired difference |  | 304.0 |  |  | 537.5 |  |  | +117 | 117.0 | mean_difference | characters |  |  |  | < 0.001 | 0.561 |  | p. 5 ✓ “The median increases from 304.0 to 537.5 characters (+76.8%, pad j < 0.001, r = 0.561, large), with 65.3% of developers increasing their descriptions and a median paired difference of +117 characters.” |  |

*Why E4_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E4_did — In Software Development and Code Review, Treatment group after adoption versus Control group on PR Description Length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_did_main | main | Table 2, col DiD, row PR Description | Difference-in-differences |  |  |  |  |  |  |  | +121.5 | 121.5 | difference_in_differences | characters |  |  |  | <0.001 | −0.323 |  | p. 6 ✓ “PR Description \| +121.5 \| +0.0 \| +121.5 \| <0.001 \| −0.323 \| Y es \|” | p. 5 ✓ “Treatment developers increase descriptions by+121.5 characters, while control developers show no change (pad j< 0.001, r =−0.323, medium effect).” |

*Why E4_did_main is the main estimate:* Main table reporting the DiD effect.

### E4_low — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for low exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_low_main | main | text | Within-subject difference, low exposure |  |  |  |  |  |  |  | +67.5% | 67.5 | percent_change | percent |  |  |  | < 0.001 | 0.601 |  | p. 6 ✓ “Low-exposure developers increase description length by+67.5% (p< 0.001, r = 0.601)” |  |

*Why E4_low_main is the main estimate:* Reported in text as main subgroup finding.

### E4_high — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for high exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_high_main | main | text | Within-subject difference, high exposure |  |  |  |  |  |  |  | +107.4% | 107.4 | percent_change | percent |  |  |  | < 0.001 | 0.545 |  | p. 6 ✓ “while high-exposure developers increase by+107.4% (p < 0.001, r = 0.545)” |  |

*Why E4_high_main is the main estimate:* Reported in text as main subgroup finding.

### E4_diff — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on PR Description Length, for high vs low exposure.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_diff_main | main | text | Difference in percentage points between high and low exposure |  |  |  |  |  |  |  | +39.8 | 39.8 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 6 ✓ “a difference of+39.8 percentage points.” |  |

*Why E4_diff_main is the main estimate:* Reported in text as main interaction finding.

### E5_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Test File Ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_ws_main | main | Table 3, col Treat. ∆, row Test File Ratio | Within-subject difference |  | 0.0 |  |  | 0.0 |  |  | 0.0 | 0.0 | mean_difference | ratio |  |  | 0.021 | 0.021 | 0.203 |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es \|” | p. 6 ✓ “Nevertheless, a statistically significant difference is observed (pad j = 0.021,r = 0.203, small).” |

*Why E5_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E5_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Test File Ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_did_main | main | Table 3, col DiD, row Test File Ratio | Difference-in-differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences | ratio |  |  |  | <0.001 | −0.158 |  | p. 7 ✓ “Test File Ratio \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.158 \| Y es \|” |  |

*Why E5_did_main is the main estimate:* Main table reporting the DiD effect.

### E6_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Co-change Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_ws_main | main | Table 3, col Treat. ∆, row Co-change Rate | Within-subject difference |  | 0.15 |  |  | 0.2 |  |  | 0.0 | 0.0 | mean_difference | ratio |  |  | 0.008 | 0.008 | 0.144 |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es \|” | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |
| E6_ws_text | supporting | text | Relative increase |  | 0.15 |  |  | 0.2 |  |  | 33.3% | 33.3 | percent_change | percent |  |  | 0.008 | 0.008 | 0.144 |  | p. 7 ✓ “The co-change rate increases from a median of 0.150 to 0.200, corresponding to a 33.3% relative increase (pad j = 0.008, r = 0.144, small).” |  |

*Why E6_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E6_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Co-change Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_did_main | main | Table 3, col DiD, row Co-change Rate | Difference-in-differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences | ratio |  |  |  | <0.001 | −0.157 |  | p. 7 ✓ “Co-change Rate \| 0.0 \| 0.0 \| 0.0 \| <0.001 \| −0.157 \| Y es \|” |  |

*Why E6_did_main is the main estimate:* Main table reporting the DiD effect.

### E7_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Production-Conditioned Co-change Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_ws_main | main | Table 3, col Treat. ∆, row Prod. Co-change | Within-subject difference |  | 0.211 |  |  | 0.231 |  |  | 0.0 | 0.0 | mean_difference | ratio |  |  | 0.01 | 0.010 | 0.137 |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es \|” | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |
| E7_ws_text | supporting | text | Relative increase |  | 0.211 |  |  | 0.231 |  |  | +9.6% | 9.6 | percent_change | percent |  |  | 0.01 | 0.010 | 0.137 |  | p. 7 ✓ “When restricted to PRs that modify production code, the co-change rate increases from 0.211 to 0.231 (+9.6%,pad j = 0.010, r = 0.137, small).” |  |

*Why E7_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E7_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Production-Conditioned Co-change Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_did_main | main | Table 3, col DiD, row Prod. Co-change | Difference-in-differences |  |  |  |  |  |  |  | 0.0 | 0.0 | difference_in_differences | ratio |  |  | 0.006 | 0.006 | −0.139 |  | p. 7 ✓ “Prod. Co-change \| 0.0 \| 0.0 \| 0.0 \| 0.006 \| −0.139 \| Y es \|” |  |

*Why E7_did_main is the main estimate:* Main table reporting the DiD effect.

### E8_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Inline Comments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_ws_main | main | Table 4, col Treat. ∆, row Inline Comments | Within-subject difference |  | 5.0 |  |  | 4.0 |  |  | −1.00 | -1.0 | mean_difference | comments |  |  |  | < 0.001 | 0.244 |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No \|” | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |
| E8_ws_text | supporting | text | Relative decrease |  | 5.0 |  |  | 4.0 |  |  | −20.0% | -20.0 | percent_change | percent |  |  |  | < 0.001 | 0.244 |  | p. 8 ✓ “The median number of inline comments per review decreases from 5.0 to 4.0 (−20.0%, pad j< 0.001, r = 0.244).” |  |

*Why E8_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E8_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Inline Comments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_did_main | main | Table 4, col DiD, row Inline Comments | Difference-in-differences |  |  |  |  |  |  |  | −1.00 | -1.0 | difference_in_differences | comments |  |  | 0.649 | 0.649 | −0.039 |  | p. 8 ✓ “Inline Comments \| −1.00 \| +0.00 \| −1.00 \| 0.649 \| −0.039 \| No \|” |  |

*Why E8_did_main is the main estimate:* Main table reporting the DiD effect.

### E9_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Review Turnaround Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_ws_main | main | Table 4, col Treat. ∆, row Turnaround (h) | Within-subject difference |  | 20.43 |  |  | 16.75 |  |  | −1.59 | -1.59 | mean_difference | hours |  |  |  | < 0.001 | 0.192 |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No \|” | p. 8 ✓ “Review Turnaround Time:Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192)” |
| E9_ws_text | supporting | text | Relative decrease |  | 20.43 |  |  | 16.75 |  |  | −18.0% | -18.0 | percent_change | percent |  |  |  | < 0.001 | 0.192 |  | p. 8 ✓ “Review Turnaround Time:Median turnaround time decreases from 20.43 to 16.75 hours (−18.0%, pad j< 0.001, r = 0.192)” |  |

*Why E9_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E9_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Review Turnaround Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_did_main | main | Table 4, col DiD, row Turnaround (h) | Difference-in-differences |  |  |  |  |  |  |  | −1.54 | -1.54 | difference_in_differences | hours |  |  | 0.09 | 0.090 | 0.094 |  | p. 8 ✓ “Turnaround (h) \| −1.59 \| −0.05 \| −1.54 \| 0.090 \| 0.094 \| No \|” |  |

*Why E9_did_main is the main estimate:* Main table reporting the DiD effect.

### E10_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Changes-Requested Ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_ws_main | main | Table 4, col Treat. ∆, row Changes Req’d | Within-subject difference. Text states percentages (3.5% to 2.6%). |  | 3.5 |  |  | 2.6 |  |  | +0.00 | 0.0 | mean_difference | ratio |  |  |  | < 0.001 | 0.259 |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No \|” | p. 8 ✓ “The proportion of reviews requesting changes declines (3.5%→2.6%, pad j< 0.001, r = 0.259).” |

*Why E10_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E10_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Changes-Requested Ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_did_main | main | Table 4, col DiD, row Changes Req’d | Difference-in-differences |  |  |  |  |  |  |  | +0.00 | 0.0 | difference_in_differences | ratio |  |  | 0.828 | 0.828 | 0.022 |  | p. 8 ✓ “Changes Req’d \| +0.00 \| +0.00 \| +0.00 \| 0.828 \| 0.022 \| No \|” |  |

*Why E10_did_main is the main estimate:* Main table reporting the DiD effect.

### E11_ws — In Software Development and Code Review, Treatment group after adoption versus Treatment group before adoption on Approval Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_ws_main | main | Table 4, col Treat. ∆, row Approval Rate | Within-subject difference |  | 0.333 |  |  | 0.441 |  |  | +0.05 | 0.05 | mean_difference | ratio |  |  |  | < 0.001 | 0.411 |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No \|” | p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411)” |
| E11_ws_text | supporting | text | Relative increase |  | 0.333 |  |  | 0.441 |  |  | +32.2% | 32.2 | percent_change | percent |  |  |  | < 0.001 | 0.411 |  | p. 8 ✓ “The approval rate increases from 0.333 to 0.441 (+32.2%, pad j< 0.001, r = 0.411)” |  |

*Why E11_ws_main is the main estimate:* Main table reporting the within-subject effect.

### E11_did — In Software Development and Code Review, Treatment group after adoption versus Control group on Approval Rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_did_main | main | Table 4, col DiD, row Approval Rate | Difference-in-differences |  |  |  |  |  |  |  | +0.05 | 0.05 | difference_in_differences | ratio |  |  | 0.877 | 0.877 | −0.009 |  | p. 8 ✓ “Approval Rate \| +0.05 \| +0.00 \| +0.05 \| 0.877 \| −0.009 \| No \|” |  |

*Why E11_did_main is the main estimate:* Main table reporting the DiD effect.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Column Ctrl. ∆, all rows: Within-subject change for the control group (not an estimand)
- Table 3, Column Ctrl. ∆, all rows: Within-subject change for the control group (not an estimand)
- Table 4, Column Ctrl. ∆, all rows: Within-subject change for the control group (not an estimand)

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
| preregistered | "not_stated" (p. 1 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | "other" [proposed: developer behavior] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Observational Difference-in-Differences study using the AIDev dataset." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software Development and Code Review" |
| task_label | null |
| soc_major_group | "15" (p. 3 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "This entry is treated as general work covering software development, documentation, testing, and reviewing over a longitudinal period without being restricted to a singular, defined test task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Treatment group before adoption" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "669 developer–repository pairs from 103 treatment repositories" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Pre-adoption period with no autonomous AI-agent participation" (p. 3 ✓) |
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
| arm_label | "Treatment group after adoption" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "669 developer–repository pairs from 103 treatment repositories" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 669 (p. 4 ✓) |
| arm_description | "Observable adoption of AI coding agents" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | true (p. 1 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "228 pairs from 148 control repositories" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 228 (p. 4 ✓) |
| arm_description | "No agent activity (post pseudo-adoption period used for DiD)" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 3 arm(s), 56 result row(s) (25 reference-arm rows, 50 marked main). Quotes found: 133/133.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Treat. ∆, row PR Size |
| T1 | T1 | C | PR Size | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.805 | Table 2, col Treat. ∆, row PR Size |
| T1 | C2 |  | PR Size | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Size |
| T1 | T1 | C2 | PR Size | full sample |  | main | ✓ |  |  |  | +10.5 |  | 0.053 | Table 2, col DiD, row PR Size |
| T1 | C |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Treat. ∆, row Files Changed |
| T1 | T1 | C | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.004 | Table 2, col Treat. ∆, row Files Changed |
| T1 | C2 |  | Files Changed | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Files Changed |
| T1 | T1 | C2 | Files Changed | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.877 | Table 2, col DiD, row Files Changed |
| T1 | C |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Treat. ∆, row Commits/PR |
| T1 | T1 | C | Commits per PR | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.022 | Table 2, col Treat. ∆, row Commits/PR |
| T1 | C2 |  | Commits per PR | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row Commits/PR |
| T1 | T1 | C2 | Commits per PR | full sample |  | main | ✓ |  |  |  | +0.0 |  | 0.836 | Table 2, col DiD, row Commits/PR |
| T1 | C |  | PR Description Length | full sample |  | reference | ✓ |  | 304.0 |  |  |  |  | Table 2, col Treat. ∆, row PR Description |
| T1 | T1 | C | PR Description Length | full sample |  | main | ✓ |  | 537.5 |  | +121.5 |  | < 0.001 | Table 2, col Treat. ∆, row PR Description |
| T1 | T1 | C | PR Description Length | full sample |  | supporting |  |  | 537.5 |  | +117 |  | < 0.001 | text |
| T1 | C2 |  | PR Description Length | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col DiD, row PR Description |
| T1 | T1 | C2 | PR Description Length | full sample |  | main | ✓ |  |  |  | +121.5 |  | <0.001 | Table 2, col DiD, row PR Description |
| T1 | C |  | PR Description Length | low exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | low exposure |  | main | ✓ |  |  |  | +67.5% |  | < 0.001 | text |
| T1 | C |  | PR Description Length | high exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | high exposure |  | main | ✓ |  |  |  | +107.4% |  | < 0.001 | text |
| T1 | C |  | PR Description Length | high vs low exposure |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | PR Description Length | high vs low exposure |  | main | ✓ |  |  |  | +39.8 |  |  | text |
| T1 | C |  | Test File Ratio | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 3, col Treat. ∆, row Test File Ratio |
| T1 | T1 | C | Test File Ratio | full sample |  | main | ✓ |  | 0.0 |  | 0.0 |  | 0.021 | Table 3, col Treat. ∆, row Test File Ratio |
| T1 | C2 |  | Test File Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Test File Ratio |
| T1 | T1 | C2 | Test File Ratio | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Test File Ratio |
| T1 | C |  | Co-change Rate | full sample |  | reference | ✓ |  | 0.15 |  |  |  |  | Table 3, col Treat. ∆, row Co-change Rate |
| T1 | T1 | C | Co-change Rate | full sample |  | main | ✓ |  | 0.2 |  | 0.0 |  | 0.008 | Table 3, col Treat. ∆, row Co-change Rate |
| T1 | T1 | C | Co-change Rate | full sample |  | supporting |  |  | 0.2 |  | 33.3% |  | 0.008 | text |
| T1 | C2 |  | Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Co-change Rate |
| T1 | T1 | C2 | Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | <0.001 | Table 3, col DiD, row Co-change Rate |
| T1 | C |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  | 0.211 |  |  |  |  | Table 3, col Treat. ∆, row Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  | 0.231 |  | 0.0 |  | 0.01 | Table 3, col Treat. ∆, row Prod. Co-change |
| T1 | T1 | C | Production-Conditioned Co-change Rate | full sample |  | supporting |  |  | 0.231 |  | +9.6% |  | 0.01 | text |
| T1 | C2 |  | Production-Conditioned Co-change Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 3, col DiD, row Prod. Co-change |
| T1 | T1 | C2 | Production-Conditioned Co-change Rate | full sample |  | main | ✓ |  |  |  | 0.0 |  | 0.006 | Table 3, col DiD, row Prod. Co-change |
| T1 | C |  | Inline Comments | full sample |  | reference | ✓ |  | 5.0 |  |  |  |  | Table 4, col Treat. ∆, row Inline Comments |
| T1 | T1 | C | Inline Comments | full sample |  | main | ✓ |  | 4.0 |  | −1.00 |  | < 0.001 | Table 4, col Treat. ∆, row Inline Comments |
| T1 | T1 | C | Inline Comments | full sample |  | supporting |  |  | 4.0 |  | −20.0% |  | < 0.001 | text |
| T1 | C2 |  | Inline Comments | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Inline Comments |
| T1 | T1 | C2 | Inline Comments | full sample |  | main | ✓ |  |  |  | −1.00 |  | 0.649 | Table 4, col DiD, row Inline Comments |
| T1 | C |  | Review Turnaround Time | full sample |  | reference | ✓ |  | 20.43 |  |  |  |  | Table 4, col Treat. ∆, row Turnaround (h) |
| T1 | T1 | C | Review Turnaround Time | full sample |  | main | ✓ |  | 16.75 |  | −1.59 |  | < 0.001 | Table 4, col Treat. ∆, row Turnaround (h) |
| T1 | T1 | C | Review Turnaround Time | full sample |  | supporting |  |  | 16.75 |  | −18.0% |  | < 0.001 | text |
| T1 | C2 |  | Review Turnaround Time | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Turnaround (h) |
| T1 | T1 | C2 | Review Turnaround Time | full sample |  | main | ✓ |  |  |  | −1.54 |  | 0.09 | Table 4, col DiD, row Turnaround (h) |
| T1 | C |  | Changes-Requested Ratio | full sample |  | reference | ✓ |  | 3.5 |  |  |  |  | Table 4, col Treat. ∆, row Changes Req’d |
| T1 | T1 | C | Changes-Requested Ratio | full sample |  | main | ✓ |  | 2.6 |  | +0.00 |  | < 0.001 | Table 4, col Treat. ∆, row Changes Req’d |
| T1 | C2 |  | Changes-Requested Ratio | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Changes Req’d |
| T1 | T1 | C2 | Changes-Requested Ratio | full sample |  | main | ✓ |  |  |  | +0.00 |  | 0.828 | Table 4, col DiD, row Changes Req’d |
| T1 | C |  | Approval Rate | full sample |  | reference | ✓ |  | 0.333 |  |  |  |  | Table 4, col Treat. ∆, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | main | ✓ |  | 0.441 |  | +0.05 |  | < 0.001 | Table 4, col Treat. ∆, row Approval Rate |
| T1 | T1 | C | Approval Rate | full sample |  | supporting |  |  | 0.441 |  | +32.2% |  | < 0.001 | text |
| T1 | C2 |  | Approval Rate | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 4, col DiD, row Approval Rate |
| T1 | T1 | C2 | Approval Rate | full sample |  | main | ✓ |  |  |  | +0.05 |  | 0.877 | Table 4, col DiD, row Approval Rate |

### Checks: 2 failing, 54 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 897 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **warn** `tasks[0].results[13].effect_value` effect_vs_means: a raw difference of 121.5 but the means 537.5 vs 304.0 differ by 233.5
- **warn** `tasks[0].results[14].effect_value` effect_vs_means: a raw difference of 117.0 but the means 537.5 vs 304.0 differ by 233.5
- **warn** `tasks[0].results[28].effect_value` effect_vs_means: a raw difference of 0.0 but the means 0.2 vs 0.15 differ by 0.05
- **warn** `tasks[0].results[33].effect_value` effect_vs_means: a raw difference of 0.0 but the means 0.231 vs 0.211 differ by 0.02
- **warn** `tasks[0].results[43].effect_value` effect_vs_means: a raw difference of -1.59 but the means 16.75 vs 20.43 differ by -3.68
- **warn** `tasks[0].results[48].effect_value` effect_vs_means: a raw difference of 0.0 but the means 2.6 vs 3.5 differ by -0.9
- **warn** `tasks[0].results[52].effect_value` effect_vs_means: a raw difference of 0.05 but the means 0.441 vs 0.333 differ by 0.108
- **warn** `estimates[E1_ws_main]` number_not_in_source_row: p_value = 0.805 is not in the cited row “PR Size” nor its SE row
- **warn** `estimates[E2_ws_main]` number_not_in_source_row: p_value = 0.004 is not in the cited row “Files Changed” nor its SE row
- **warn** `estimates[E3_ws_main]` number_not_in_source_row: p_value = 0.022 is not in the cited row “Commits/PR” nor its SE row
- **warn** `estimates[E4_ws_main]` number_not_in_source_row: mean_ref = 304.0 is not in the cited row “PR Description” nor its SE row
- **warn** `estimates[E4_ws_main]` number_not_in_source_row: mean_treat = 537.5 is not in the cited row “PR Description” nor its SE row
- **warn** `estimates[E5_ws_main]` number_not_in_source_row: p_value = 0.021 is not in the cited row “Test File Ratio” nor its SE row
- **warn** `estimates[E6_ws_main]` number_not_in_source_row: p_value = 0.008 is not in the cited row “Co-change Rate” nor its SE row
- **warn** `estimates[E6_ws_main]` number_not_in_source_row: mean_ref = 0.15 is not in the cited row “Co-change Rate” nor its SE row
- **warn** `estimates[E6_ws_main]` number_not_in_source_row: mean_treat = 0.2 is not in the cited row “Co-change Rate” nor its SE row
- **warn** `estimates[E7_ws_main]` number_not_in_source_row: p_value = 0.01 is not in the cited row “Prod. Co-change” nor its SE row
- **warn** `estimates[E7_ws_main]` number_not_in_source_row: mean_ref = 0.211 is not in the cited row “Prod. Co-change” nor its SE row
- **warn** `estimates[E7_ws_main]` number_not_in_source_row: mean_treat = 0.231 is not in the cited row “Prod. Co-change” nor its SE row
- **warn** `estimates[E8_ws_main]` number_not_in_source_row: mean_ref = 5.0 is not in the cited row “Inline Comments” nor its SE row
- **warn** `estimates[E8_ws_main]` number_not_in_source_row: mean_treat = 4.0 is not in the cited row “Inline Comments” nor its SE row
- **warn** `estimates[E9_ws_main]` number_not_in_source_row: mean_ref = 20.43 is not in the cited row “Turnaround (h)” nor its SE row
- **warn** `estimates[E9_ws_main]` number_not_in_source_row: mean_treat = 16.75 is not in the cited row “Turnaround (h)” nor its SE row
- **warn** `estimates[E10_ws_main]` number_not_in_source_row: mean_ref = 3.5 is not in the cited row “Changes Req’d” nor its SE row
- **warn** `estimates[E10_ws_main]` number_not_in_source_row: mean_treat = 2.6 is not in the cited row “Changes Req’d” nor its SE row
- **warn** `estimates[E11_ws_main]` number_not_in_source_row: mean_ref = 0.333 is not in the cited row “Approval Rate” nor its SE row
- **warn** `estimates[E11_ws_main]` number_not_in_source_row: mean_treat = 0.441 is not in the cited row “Approval Rate” nor its SE row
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
- **info** `estimates[E1_ws_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E1_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E2_ws_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E2_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E3_ws_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E3_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E4_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E4_diff_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E5_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E6_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E7_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E8_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E9_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E10_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E11_did_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 11 of 11
- estimands: 25 in both runs, 0 only here, 0 only in r2
- estimates: 31 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 3/4, arms 22/24
- design cells over 0 runs and the primary: 38 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: 'programming' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also ai_acts_human_oversees (1)
