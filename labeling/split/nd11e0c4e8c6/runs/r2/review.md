# Split extraction, a trial — GitHub Copilot and Developer Productivity: An Observational Dose-Response Analysis (nd11e0c4e8c6)

Four passes run 2026-12-03 05:43 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 27,731 input and 20,679 output tokens, about $0.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software engineering work | Software engineers completing pull requests and code reviews over 43 weeks. | Software Engineers within Microsoft’s Cloud+AI organization | p. 3 ✓ “16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization, observed over 43 weeks (Feb 23 – Dec 21, 2025).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Zero Usage | 0 interactions | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 4 ✓ “Zero Usage: 0 interactions (32.5% of engineer-weeks)” |
| T1 | T1 |  |  | Low GHCP usage | 1–41 interactions | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 4 ✓ “Low: 1–41 interactions (22.6%)” |
| T2 | T1 |  |  | Moderate GHCP usage | 42–164 interactions | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 4 ✓ “Moderate: 42–164 interactions (22.5%)” |
| T3 | T1 |  |  | High GHCP usage | 165+ interactions | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 4 ✓ “High: 165+ interactions (22.4%)” |
| C2 | T1 | yes | no_ai_prior | Zero M365 Copilot usage | zero days per week with any non-coding Copilot usage | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 5 ✓ “We operationalize the placebo treatment as breadth (days per week with any non-coding Copilot usage)” |
| T4 | T1 |  |  | Low M365 Copilot usage | Low days per week with any non-coding Copilot usage | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 5 ✓ “replace GHCP usage with non-coding M365 Copilot usage in Word, Excel, PowerPoint, Teams, and Outlook.” |
| T5 | T1 |  |  | Mod M365 Copilot usage | Moderate days per week with any non-coding Copilot usage | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 5 ✓ “because depth-equivalent interaction counts are not available across all M365 surfaces.” |
| T6 | T1 |  |  | High M365 Copilot usage | High days per week with any non-coding Copilot usage | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 5 ✓ “This is conservative, since breadth is the more attendance-correlated measure and therefore more likely to spuriously track PR output if any engagement signal exists.” |
| C3 | T1 | yes | no_ai_prior | None (0d) | 0 days per week with at least one GHCP interaction | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 8 ✓ “breadth is days per week with at least one GHCP interaction, bucketed into None (0d)” |
| T7 | T1 |  |  | Low (1d) | 1 day per week with at least one GHCP interaction | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 8 ✓ “bucketed into None (0d), Low (1d), Moderate (2–3d), and High (4d+).” |
| T8 | T1 |  |  | Moderate (2–3d) | 2–3 days per week with at least one GHCP interaction | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 8 ✓ “Breadth and depth are correlated but capture different aspects of usage: breadth is largely a proxy for days spent coding” |
| T9 | T1 |  |  | High (4d+) | 4+ days per week with at least one GHCP interaction | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 8 ✓ “while depth measures engagement volume conditional on working.” |
| C4 | T1 | yes | no_ai_prior | Zero lagged GHCP usage | Zero interactions in the prior week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “A lag model includes the prior week’s usage (𝑡− 1)” |
| T10 | T1 |  |  | Low GHCP usage (t-1) | Low usage in the prior week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “neither displaced measure should have meaningful positive predictive power once we condition on this week’s usage.” |
| T11 | T1 |  |  | Moderate GHCP usage (t-1) | Moderate usage in the prior week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “The lag coefficients are near zero, meaning last week’s GHCP usage adds essentially no information.” |
| T12 | T1 |  |  | High GHCP usage (t-1) | High usage in the prior week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “A positive association does not bleed across week boundaries” |
| C5 | T1 | yes | no_ai_prior | Zero lead GHCP usage | Zero interactions in the following week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “and a lead model includes the following week’s usage (𝑡+ 1).” |
| T13 | T1 |  |  | Low GHCP usage (t+1) | Low usage in the following week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “The lead coefficients are slightly negative, consistent with mean reversion.” |
| T14 | T1 |  |  | Moderate GHCP usage (t+1) | Moderate usage in the following week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “which is not the pattern a persistent unobserved state explanation would predict.” |
| T15 | T1 |  |  | High GHCP usage (t+1) | High usage in the following week | Software Engineers within Microsoft’s Cloud+AI organization |  |  | p. 6 ✓ “timing tests: current ( 𝑡), lagged (𝑡−1), and leading (𝑡+1) GHCP usage coefficients.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Completed PRs | count | up | performance | output_count | productivity_time | worker | PRs are attributed to the week they were created, not merged. ... A 28-day completion window ensures equal opportunity | p. 3 ✓ “PRs are attributed to the week they were created, not merged. This anchors the outcome to the period of active work” |
| O2 | Teammates' PRs | count | up | performance | output_count | productivity_time | worker | leave-one-out team PR count (PRs completed by the individual’s teammates that week) | p. 5 ✓ “leave-one-out team PR count (PRs completed by the individual’s teammates that week).” |
| O3 | PR reviews given | count | up | performance | output_count | productivity_time | worker | re-estimating the headline specification with PR reviews given as the outcome | p. 6 ✓ “re-estimating the headline specification with PR reviews given as the outcome, holding all controls and the treatment definition fixed.” |
| O4 | Small PRs (1 file) | count | up | performance | output_count | productivity_time | worker | files touched is the sum of files added, changed, and deleted in the PR (small: 1 file) | p. 7 ✓ “Decompose the Azure DevOps (ADO) PR count into three sub-counts by files touched” |
| O5 | Medium PRs (2-6 files) | count | up | performance | output_count | productivity_time | worker | medium: 2–6 files | p. 7 ✓ “files touched is the sum of files added, changed, and deleted in the PR” |
| O6 | Large PRs (7+ files) | count | up | performance | output_count | productivity_time | worker | large: 7+ files | p. 7 ✓ “effect is concentrated in PRs touching seven or more files, which are less easily dismissed as trivial slicing.” |
| O7 | Config/documentation-only PRs | count | up | performance | output_count | productivity_time | worker | every file it touches has an extension in a curated config/doc set | p. 7 ✓ “classified as config/documentation-only if every file it touches has an extension in a curated config/doc set” |
| O8 | Other PRs | count | up | performance | output_count | productivity_time | worker | All remaining PRs, including those touching at least one source code file | p. 7 ✓ “All remaining PRs, including those touching at least one source code file, form the other PRs outcome.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure 5, Figure 6, Figure 7 | In Software engineering work, Low GHCP usage versus Zero Usage on Completed PRs. | p. 4 ✓ “The gradient is monotonic (Low +21%, Moderate +39%, High +41%) but flattens from Moderate to High.” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure 5, Figure 6, Figure 7 | In Software engineering work, Moderate GHCP usage versus Zero Usage on Completed PRs. | p. 4 ✓ “This saturation pattern is consistent with diminishing returns, whereas a perfectly linear gradient would be harder to distinguish from mechanical confounding.” |
| E3 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3, Figure 5, Figure 6, Figure 7 | In Software engineering work, High GHCP usage versus Zero Usage on Completed PRs. | p. 4 ✓ “Engineers complete 40.5% more pull requests in their highest GHCP usage weeks compared to their zero-usage weeks” |
| E4 | T1 | T4 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Software engineering work, Low M365 Copilot usage versus Zero M365 Copilot usage on Completed PRs. | p. 5 ✓ “The non-coding M365 Copilot gradient is essentially flat across all usage levels.” |
| E5 | T1 | T5 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Software engineering work, Mod M365 Copilot usage versus Zero M365 Copilot usage on Completed PRs. | p. 5 ✓ “Point estimates oscillate narrowly around zero (Low and Moderate marginally negative” |
| E6 | T1 | T6 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Software engineering work, High M365 Copilot usage versus Zero M365 Copilot usage on Completed PRs. | p. 5 ✓ “High marginally positive at roughly +3%), with confidence intervals that span or sit adjacent to zero.” |
| E7 | T1 | T7 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Figure 10 | In Software engineering work, Low (1d) versus None (0d) on Completed PRs. | p. 8 ✓ “The breadth gradient is also monotonically increasing” |
| E8 | T1 | T8 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Figure 10 | In Software engineering work, Moderate (2–3d) versus None (0d) on Completed PRs. | p. 8 ✓ “with high-breadth weeks associated with a +54% increase in PRs relative to zero-breadth weeks.” |
| E9 | T1 | T9 vs C3 | O1 | full sample |  | ai_vs_no_ai |  | Figure 10 | In Software engineering work, High (4d+) versus None (0d) on Completed PRs. | p. 8 ✓ “The two operationalizations converge on the same qualitative story, suggesting the headline finding is not sensitive to this particular alternative operationalization.” |
| E10 | T1 | T10 vs C4 | O1 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Software engineering work, Low GHCP usage (t-1) versus Zero lagged GHCP usage on Completed PRs. | p. 6 ✓ “Threat: Multi-week productive states drive both GHCP usage and PR output across consecutive weeks, contaminating the contemporaneous estimate.” |
| E11 | T1 | T11 vs C4 | O1 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Software engineering work, Moderate GHCP usage (t-1) versus Zero lagged GHCP usage on Completed PRs. | p. 6 ✓ “Test: Fit two models, each adding one displaced GHCP usage measure alongside the current-week levels.” |
| E12 | T1 | T12 vs C4 | O1 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Software engineering work, High GHCP usage (t-1) versus Zero lagged GHCP usage on Completed PRs. | p. 6 ✓ “Figure 7: Timing tests: current ( 𝑡), lagged (𝑡−1), and leading (𝑡+1) GHCP usage coefficients.” |
| E13 | T1 | T13 vs C5 | O1 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Software engineering work, Low GHCP usage (t+1) versus Zero lead GHCP usage on Completed PRs. | p. 6 ✓ “Result: Neither displaced measure is positively predictive.” |
| E14 | T1 | T14 vs C5 | O1 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Software engineering work, Moderate GHCP usage (t+1) versus Zero lead GHCP usage on Completed PRs. | p. 8 ✓ “The robustness battery narrows the space of plausible confounds substantially” |
| E15 | T1 | T15 vs C5 | O1 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Software engineering work, High GHCP usage (t+1) versus Zero lead GHCP usage on Completed PRs. | p. 8 ✓ “and the timing tests (Section 4.4) indicate the association is contemporaneous rather than driven by cross-week contamination.” |
| E16 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Software engineering work, Low GHCP usage versus Zero Usage on Teammates' PRs. | p. 5 ✓ “The placebo gradient is negligible.” |
| E17 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Software engineering work, Moderate GHCP usage versus Zero Usage on Teammates' PRs. | p. 5 ✓ “GHCP usage coefficients on teammates’ PRs are on the order of 1–2%” |
| E18 | T1 | T3 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 5 | In Software engineering work, High GHCP usage versus Zero Usage on Teammates' PRs. | p. 5 ✓ “compared to 20–40% for the individual’s own PRs. This weighs against shared team-level shocks as the confound.” |
| E19 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Software engineering work, Low GHCP usage versus Zero Usage on PR reviews given. | p. 6 ✓ “The reviews-given gradient is monotonically positive across the GHCP usage levels” |
| E20 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Software engineering work, Moderate GHCP usage versus Zero Usage on PR reviews given. | p. 6 ✓ “mirroring the authored-PRs gradient rather than offsetting it (Figure 6).” |
| E21 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 6 | In Software engineering work, High GHCP usage versus Zero Usage on PR reviews given. | p. 6 ✓ “Both throughput measures rise together at higher GHCP usage” |
| E22 | T1 | T1 vs C | O4 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, Low GHCP usage versus Zero Usage on Small PRs (1 file), for ADO subsample. | p. 7 ✓ “The dose-response steepens with PR size.” |
| E23 | T1 | T2 vs C | O4 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, Moderate GHCP usage versus Zero Usage on Small PRs (1 file), for ADO subsample. | p. 7 ✓ “The small- and medium-PR gradients both rise from Low to Moderate usage” |
| E24 | T1 | T3 vs C | O4 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, High GHCP usage versus Zero Usage on Small PRs (1 file), for ADO subsample. | p. 7 ✓ “and then plateau or attenuate at High usage” |
| E25 | T1 | T1 vs C | O5 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, Low GHCP usage versus Zero Usage on Medium PRs (2-6 files), for ADO subsample. | p. 7 ✓ “while the large-PR gradient is monotonically increasing” |
| E26 | T1 | T2 vs C | O5 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, Moderate GHCP usage versus Zero Usage on Medium PRs (2-6 files), for ADO subsample. | p. 7 ✓ “and the steepest of the three (+11% / +47% / +70%).” |
| E27 | T1 | T3 vs C | O5 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, High GHCP usage versus Zero Usage on Medium PRs (2-6 files), for ADO subsample. | p. 7 ✓ “If GHCP throughput gains were driven by engineers slicing the same work into more, smaller PRs” |
| E28 | T1 | T1 vs C | O6 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, Low GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample. | p. 7 ✓ “the small-PR series would dominate;” |
| E29 | T1 | T2 vs C | O6 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, Moderate GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample. | p. 7 ✓ “instead, the effect is concentrated in PRs touching seven or more files” |
| E30 | T1 | T3 vs C | O6 | ADO subsample |  | ai_vs_no_ai |  | Figure 8 | In Software engineering work, High GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample. | p. 8 ✓ “Decomposing by PR size (Section 4.5) shows the gradient is steepest for large (7+ file) PRs” |
| E31 | T1 | T1 vs C | O7 | ADO subsample |  | ai_vs_no_ai |  | Figure 9 | In Software engineering work, Low GHCP usage versus Zero Usage on Config/documentation-only PRs, for ADO subsample. | p. 7 ✓ “If the threat holds, the gradient should be concentrated in config/documentation-only PRs” |
| E32 | T1 | T2 vs C | O7 | ADO subsample |  | ai_vs_no_ai |  | Figure 9 | In Software engineering work, Moderate GHCP usage versus Zero Usage on Config/documentation-only PRs, for ADO subsample. | p. 7 ✓ “with the “other PRs” gradient flat or substantially attenuated.” |
| E33 | T1 | T3 vs C | O7 | ADO subsample |  | ai_vs_no_ai |  | Figure 9 | In Software engineering work, High GHCP usage versus Zero Usage on Config/documentation-only PRs, for ADO subsample. | p. 7 ✓ “Because this series excludes config/documentation-only PRs by construction” |
| E34 | T1 | T1 vs C | O8 | ADO subsample |  | ai_vs_no_ai |  | Figure 9 | In Software engineering work, Low GHCP usage versus Zero Usage on Other PRs, for ADO subsample. | p. 7 ✓ “The “other PRs” gradient is monotonic (+21% / +51% / +58%)” |
| E35 | T1 | T2 vs C | O8 | ADO subsample |  | ai_vs_no_ai |  | Figure 9 | In Software engineering work, Moderate GHCP usage versus Zero Usage on Other PRs, for ADO subsample. | p. 7 ✓ “and actually steeper at moderate and high usage than the pooled headline gradient.” |
| E36 | T1 | T3 vs C | O8 | ADO subsample |  | ai_vs_no_ai |  | Figure 9 | In Software engineering work, High GHCP usage versus Zero Usage on Other PRs, for ADO subsample. | p. 7 ✓ “if anything, removing those PRs sharpens the dose-response on the remaining slice” |

## b. The exhibits as printed

### Table 1 (p. 4) — Depth-based dose-response, PPML with two-way fixed effects.

Cells found on the page: 23/23 (table_cells).

|  | 𝛽 | (SE) | exp(𝛽) −1 | (SE, pp) |
|---|---|---|---|---|
| Coding time (hours) | 0.021 | (0.001) | 2.2% | (0.1) |
| Browser time (hours) | 0.031 | (0.001) | 3.1% | (0.1) |
| Low GHCP usage | 0.190 | (0.009) | 21.0% | (1.1) |
| Moderate GHCP usage | 0.332 | (0.009) | 39.4% | (1.3) |
| High GHCP usage | 0.340 | (0.011) | 40.5% | (1.6) |
| Engineer FE | ✓ |  |  |  |
| Week FE | ✓ |  |  |  |
| Observations | 413,732 |  |  |  |
| Engineers | 16,223 |  |  |  |
| Weeks | 43 |  |  |  |

*Notes:* PPML (fepois) with engineer and week fixed effects. Standard errors clustered at the manager level. Coefficients are on the log scale; the percentage change in expected PR count equals exp(𝛽) − 1, with delta-method standard errors in percentage points.

### Figure 1 (p. 2) — Average PRs vs. active coding hours, with propor- tional reference line.

A chart showing average PRs against active coding hours alongside a proportional reference line.

### Figure 2 (p. 3) — Weekly GHCP usage trajectories for three sampled engineers. Dot size = PRs completed; dot color = coding hours.

Trajectories tracing weekly GHCP usage, coding hours, and completed PRs for three sampled engineers.

### Figure 3 (p. 4) — Usage depth dose-response.

A plot depicting usage depth dose-response.

### Figure 4 (p. 5) — Placebo treatment: non-coding M365 Copilot breadth vs. GHCP interaction depth as the treatment vari- able.

A chart showing the placebo treatment results comparing non-coding M365 Copilot breadth to GHCP interaction depth.

### Figure 5 (p. 5) — Placebo outcome: own PRs vs. teammates’ PRs by GHCP usage depth.

A graph comparing the individual's own PRs against their teammates' PRs by GHCP usage depth.

### Figure 6 (p. 6) — Task-mix test: GHCP gradient on PRs authored vs. reviews given, holding the specification fixed.

A chart displaying the GHCP gradient on PRs authored compared to reviews given.

### Figure 7 (p. 6) — Timing tests: current ( 𝑡), lagged (𝑡−1), and leading (𝑡+1) GHCP usage coefficients.

A plot visualizing current, lagged, and leading GHCP usage coefficients.

### Figure 8 (p. 7) — PR size decomposition: dose-response by files touched (ADO subsample).

A chart representing PR size decomposition by files touched for small, medium, and large PRs.

### Figure 9 (p. 7) — PR-type decomposition: dose-response for config/ documentation-only PRs vs. all other PRs (ADO subsample).

A visualization of dose-response comparing config/documentation-only PRs to all other PRs.

### Figure 10 (p. 8) — Alternative treatment operationalization: usage breadth dose-response.

A plot showing usage breadth dose-response based on days per week with GHCP usage.

### Numbers stated in the text

- p. 3 ✓ “A 28-day completion window ensures equal opportunity for PRs created in any study week to reach completed status.” — PR completion window duration
- p. 3 ✓ “At theengineer level, we exclude individuals with either zero completed PRs or zero GHCP usage days across the full 43-week pe- riod.” — Exclusion criteria for engineers based on activity
- p. 3 ✓ “At theweek level, engineer-weeks with fewer than 10 hours of total computer activity are excluded as va- cation or leave.” — Exclusion criteria for engineer-weeks based on activity hours
- p. 3 ✓ “16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization, observed over 43 weeks (Feb 23 – Dec 21, 2025).” — Study population size and duration
- p. 4 ✓ “Engineers complete 40.5% more pull requests in their highest GHCP usage weeks compared to their zero-usage weeks, at similar levels of coding and browser time (Table 1).” — Increase in completed PRs during high GHCP usage weeks
- p. 4 ✓ “The gradient is monotonic (Low +21%, Moderate +39%, High +41%) but flattens from Moderate to High.” — Monotonic gradient effect sizes by usage level
- p. 5 ✓ “Point estimates oscillate narrowly around zero (Low and Moderate marginally negative, High marginally positive at roughly +3%), with confidence intervals that span or sit adjacent to zero.” — Placebo effect estimates of non-coding M365 Copilot on PRs
- p. 5 ✓ “The GHCP depth gradient under the headline specification, by contrast, rises monotonically to +40%.” — Monotonic rise of the GHCP depth gradient
- p. 5 ✓ “GHCP usage coefficients on teammates’ PRs are on the order of 1–2%, compared to 20–40% for the individual’s own PRs.” — Comparison of usage coefficients on teammates' versus individual's PRs
- p. 7 ✓ “Decompose the Azure DevOps (ADO) PR count into three sub-counts by files touched, where “files touched” is the sum of files added, changed, and deleted in the PR (small: 1 file; medium: 2–6 files; large: 7+ files).” — Definition of PR size sub-counts by files touched
- p. 7 ✓ “The small- and medium-PR gradients both rise from Low to Moderate usage and then plateau or attenuate at High usage, while the large-PR gradient is monotonically increasing and the steepest of the three (+11% / +47% / +70%).” — Gradient effect sizes decomposed by PR size
- p. 7 ✓ “The “other PRs” gradient is monotonic (+21% / +51% / +58%) and actually steeper at moderate and high usage than the pooled headline gradient.” — Gradient effect size for non-config/doc PRs
- p. 8 ✓ “Refit the headline specification with breadth in place of depth, where breadth is days per week with at least one GHCP interaction, bucketed into None (0d), Low (1d), Moderate (2–3d), and High (4d+).” — Alternative operationalization defining usage breadth buckets
- p. 8 ✓ “The breadth gradient is also monotonically increasing, with high-breadth weeks associated with a +54% increase in PRs relative to zero-breadth weeks.” — Effect of high-breadth usage on PR completion
- p. 8 ✓ “Decomposing by PR size (Section 4.5) shows the gradient is steepest for large (7+ file) PRs, the opposite of what a “slicing into smaller PRs” story predicts; decomposing by PR type (Section 4.6) shows that excluding configuration- and documentation-only PRs strengthens the dose-response on the remaining slice, the opposite of what an “easier task mix” story predicts.” — Steepness of the gradient for large PRs as evidence against a slicing story
- p. 9 ✓ “Using within-engineer panel data with two-way fixed effects, we find that the same engineer completes roughly 40% more PRs in their highest GHCP-usage weeks compared to their zero- usage weeks, holding time spent coding constant.” — Overall impact of high GHCP usage on PR completion

## c. The estimates mapped to the estimands

### E1 — In Software engineering work, Low GHCP usage versus Zero Usage on Completed PRs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 1, col exp(𝛽) −1, row Low GHCP usage | PPML with engineer and week fixed effects, and effort controls |  |  |  |  |  |  | 413732 | 21.0% | 21.0 | percent_change | percent | 1.1 |  |  |  |  | manager level | p. 4 ✓ “Low GHCP usage \| 0.190 \| (0.009) \| 21.0% \| (1.1)” | p. 4 ✓ “The gradient is monotonic (Low +21%, Moderate +39%, High +41%) but flattens from Moderate to High.” |
| est_E1_log | supporting | Table 1, col 𝛽, row Low GHCP usage | PPML with engineer and week fixed effects, and effort controls |  |  |  |  |  |  | 413732 | 0.190 | 0.19 | regression_coefficient | log_points | 0.009 |  |  |  |  | manager level | p. 4 ✓ “Low GHCP usage \| 0.190 \| (0.009) \| 21.0% \| (1.1)” |  |

*Why est_E1_main is the main estimate:* Main headline specification in the primary table.

### E2 — In Software engineering work, Moderate GHCP usage versus Zero Usage on Completed PRs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 1, col exp(𝛽) −1, row Moderate GHCP usage | PPML with engineer and week fixed effects, and effort controls |  |  |  |  |  |  | 413732 | 39.4% | 39.4 | percent_change | percent | 1.3 |  |  |  |  | manager level | p. 4 ✓ “Moderate GHCP usage \| 0.332 \| (0.009) \| 39.4% \| (1.3)” | p. 4 ✓ “The gradient is monotonic (Low +21%, Moderate +39%, High +41%) but flattens from Moderate to High.” |
| est_E2_log | supporting | Table 1, col 𝛽, row Moderate GHCP usage | PPML with engineer and week fixed effects, and effort controls |  |  |  |  |  |  | 413732 | 0.332 | 0.332 | regression_coefficient | log_points | 0.009 |  |  |  |  | manager level | p. 4 ✓ “Moderate GHCP usage \| 0.332 \| (0.009) \| 39.4% \| (1.3)” |  |

*Why est_E2_main is the main estimate:* Main headline specification in the primary table.

### E3 — In Software engineering work, High GHCP usage versus Zero Usage on Completed PRs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 1, col exp(𝛽) −1, row High GHCP usage | PPML with engineer and week fixed effects, and effort controls |  |  |  |  |  |  | 413732 | 40.5% | 40.5 | percent_change | percent | 1.6 |  |  |  |  | manager level | p. 4 ✓ “High GHCP usage \| 0.340 \| (0.011) \| 40.5% \| (1.6)” | p. 4 ✓ “Engineers complete 40.5% more pull requests in their highest GHCP usage weeks compared to their zero-usage weeks, at similar levels of coding and browser time (Table 1).” |
| est_E3_log | supporting | Table 1, col 𝛽, row High GHCP usage | PPML with engineer and week fixed effects, and effort controls |  |  |  |  |  |  | 413732 | 0.340 | 0.34 | regression_coefficient | log_points | 0.011 |  |  |  |  | manager level | p. 4 ✓ “High GHCP usage \| 0.340 \| (0.011) \| 40.5% \| (1.6)” |  |

*Why est_E3_main is the main estimate:* Main headline specification in the primary table.

### E4 — In Software engineering work, Low M365 Copilot usage versus Zero M365 Copilot usage on Completed PRs.

*No estimate mapped.*

### E5 — In Software engineering work, Mod M365 Copilot usage versus Zero M365 Copilot usage on Completed PRs.

*No estimate mapped.*

### E6 — In Software engineering work, High M365 Copilot usage versus Zero M365 Copilot usage on Completed PRs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_robust | main | text | PPML with fixed effects replacing GHCP usage with non-coding M365 Copilot usage (placebo) |  |  |  |  |  |  |  | +3% | 3.0 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Point estimates oscillate narrowly around zero (Low and Moderate marginally negative, High marginally positive at roughly +3%), with confidence intervals that span or sit adjacent to zero.” |  |

*Why est_E6_robust is the main estimate:* Placebo test using non-coding AI tools to rule out generic AI engagement effect.

### E7 — In Software engineering work, Low (1d) versus None (0d) on Completed PRs.

*No estimate mapped.*

### E8 — In Software engineering work, Moderate (2–3d) versus None (0d) on Completed PRs.

*No estimate mapped.*

### E9 — In Software engineering work, High (4d+) versus None (0d) on Completed PRs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_robust | main | text | PPML with fixed effects using days per week of GHCP usage (breadth) |  |  |  |  |  |  |  | +54% | 54.0 | percent_change | percent |  |  |  |  |  |  | p. 8 ✓ “The breadth gradient is also monotonically increasing, with high-breadth weeks associated with a +54% increase in PRs relative to zero-breadth weeks.” |  |

*Why est_E9_robust is the main estimate:* Alternative treatment operationalization using breadth (days per week) instead of depth.

### E10 — In Software engineering work, Low GHCP usage (t-1) versus Zero lagged GHCP usage on Completed PRs.

*No estimate mapped.*

### E11 — In Software engineering work, Moderate GHCP usage (t-1) versus Zero lagged GHCP usage on Completed PRs.

*No estimate mapped.*

### E12 — In Software engineering work, High GHCP usage (t-1) versus Zero lagged GHCP usage on Completed PRs.

*No estimate mapped.*

### E13 — In Software engineering work, Low GHCP usage (t+1) versus Zero lead GHCP usage on Completed PRs.

*No estimate mapped.*

### E14 — In Software engineering work, Moderate GHCP usage (t+1) versus Zero lead GHCP usage on Completed PRs.

*No estimate mapped.*

### E15 — In Software engineering work, High GHCP usage (t+1) versus Zero lead GHCP usage on Completed PRs.

*No estimate mapped.*

### E16 — In Software engineering work, Low GHCP usage versus Zero Usage on Teammates' PRs.

*No estimate mapped.*

### E17 — In Software engineering work, Moderate GHCP usage versus Zero Usage on Teammates' PRs.

*No estimate mapped.*

### E18 — In Software engineering work, High GHCP usage versus Zero Usage on Teammates' PRs.

*No estimate mapped.*

### E19 — In Software engineering work, Low GHCP usage versus Zero Usage on PR reviews given.

*No estimate mapped.*

### E20 — In Software engineering work, Moderate GHCP usage versus Zero Usage on PR reviews given.

*No estimate mapped.*

### E21 — In Software engineering work, High GHCP usage versus Zero Usage on PR reviews given.

*No estimate mapped.*

### E22 — In Software engineering work, Low GHCP usage versus Zero Usage on Small PRs (1 file), for ADO subsample.

*No estimate mapped.*

### E23 — In Software engineering work, Moderate GHCP usage versus Zero Usage on Small PRs (1 file), for ADO subsample.

*No estimate mapped.*

### E24 — In Software engineering work, High GHCP usage versus Zero Usage on Small PRs (1 file), for ADO subsample.

*No estimate mapped.*

### E25 — In Software engineering work, Low GHCP usage versus Zero Usage on Medium PRs (2-6 files), for ADO subsample.

*No estimate mapped.*

### E26 — In Software engineering work, Moderate GHCP usage versus Zero Usage on Medium PRs (2-6 files), for ADO subsample.

*No estimate mapped.*

### E27 — In Software engineering work, High GHCP usage versus Zero Usage on Medium PRs (2-6 files), for ADO subsample.

*No estimate mapped.*

### E28 — In Software engineering work, Low GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_robust | main | text | PPML with fixed effects applied to Large PRs outcome subset |  |  |  |  |  |  |  | +11% | 11.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “The small- and medium-PR gradients both rise from Low to Moderate usage and then plateau or attenuate at High usage, while the large-PR gradient is monotonically increasing and the steepest of the three (+11% / +47% / +70%).” |  |

*Why est_E28_robust is the main estimate:* Decomposition by PR size to test if throughput gains are from slicing tasks.

### E29 — In Software engineering work, Moderate GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_robust | main | text | PPML with fixed effects applied to Large PRs outcome subset |  |  |  |  |  |  |  | +47% | 47.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “The small- and medium-PR gradients both rise from Low to Moderate usage and then plateau or attenuate at High usage, while the large-PR gradient is monotonically increasing and the steepest of the three (+11% / +47% / +70%).” |  |

*Why est_E29_robust is the main estimate:* Decomposition by PR size to test if throughput gains are from slicing tasks.

### E30 — In Software engineering work, High GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_robust | main | text | PPML with fixed effects applied to Large PRs outcome subset |  |  |  |  |  |  |  | +70% | 70.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “The small- and medium-PR gradients both rise from Low to Moderate usage and then plateau or attenuate at High usage, while the large-PR gradient is monotonically increasing and the steepest of the three (+11% / +47% / +70%).” |  |

*Why est_E30_robust is the main estimate:* Decomposition by PR size to test if throughput gains are from slicing tasks.

### E31 — In Software engineering work, Low GHCP usage versus Zero Usage on Config/documentation-only PRs, for ADO subsample.

*No estimate mapped.*

### E32 — In Software engineering work, Moderate GHCP usage versus Zero Usage on Config/documentation-only PRs, for ADO subsample.

*No estimate mapped.*

### E33 — In Software engineering work, High GHCP usage versus Zero Usage on Config/documentation-only PRs, for ADO subsample.

*No estimate mapped.*

### E34 — In Software engineering work, Low GHCP usage versus Zero Usage on Other PRs, for ADO subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_robust | main | text | PPML with fixed effects applied to Other PRs outcome subset |  |  |  |  |  |  |  | +21% | 21.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “The “other PRs” gradient is monotonic (+21% / +51% / +58%) and actually steeper at moderate and high usage than the pooled headline gradient.” |  |

*Why est_E34_robust is the main estimate:* Decomposition by PR type excluding config/doc files to test if throughput gains are from easier tasks.

### E35 — In Software engineering work, Moderate GHCP usage versus Zero Usage on Other PRs, for ADO subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_robust | main | text | PPML with fixed effects applied to Other PRs outcome subset |  |  |  |  |  |  |  | +51% | 51.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “The “other PRs” gradient is monotonic (+21% / +51% / +58%) and actually steeper at moderate and high usage than the pooled headline gradient.” |  |

*Why est_E35_robust is the main estimate:* Decomposition by PR type excluding config/doc files to test if throughput gains are from easier tasks.

### E36 — In Software engineering work, High GHCP usage versus Zero Usage on Other PRs, for ADO subsample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_robust | main | text | PPML with fixed effects applied to Other PRs outcome subset |  |  |  |  |  |  |  | +58% | 58.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “The “other PRs” gradient is monotonic (+21% / +51% / +58%) and actually steeper at moderate and high usage than the pooled headline gradient.” |  |

*Why est_E36_robust is the main estimate:* Decomposition by PR type excluding config/doc files to test if throughput gains are from easier tasks.

### Estimands without a number

- E4: Text says 'marginally negative' but does not print the exact estimate.
- E5: Text says 'marginally negative' but does not print the exact estimate.
- E7: Text describes the breadth gradient but only reports the number for high usage.
- E8: Text describes the breadth gradient but only reports the number for high usage.
- E10: Figure 7 does not print numbers and text only says 'near zero'.
- E11: Figure 7 does not print numbers and text only says 'near zero'.
- E12: Figure 7 does not print numbers and text only says 'near zero'.
- E13: Figure 7 does not print numbers and text only says 'slightly negative'.
- E14: Figure 7 does not print numbers and text only says 'slightly negative'.
- E15: Figure 7 does not print numbers and text only says 'slightly negative'.
- E16: Text gives a range '1-2%' rather than a specific estimate for this arm.
- E17: Text gives a range '1-2%' rather than a specific estimate for this arm.
- E18: Text gives a range '1-2%' rather than a specific estimate for this arm.
- E19: Figure 6 prints no numbers.
- E20: Figure 6 prints no numbers.
- E21: Figure 6 prints no numbers.
- E22: Figure 8 prints no numbers for small PRs.
- E23: Figure 8 prints no numbers for small PRs.
- E24: Figure 8 prints no numbers for small PRs.
- E25: Figure 8 prints no numbers for medium PRs.
- E26: Figure 8 prints no numbers for medium PRs.
- E27: Figure 8 prints no numbers for medium PRs.
- E31: Figure 9 prints no numbers for config/doc PRs.
- E32: Figure 9 prints no numbers for config/doc PRs.
- E33: Figure 9 prints no numbers for config/doc PRs.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "observational" (p. 1 ✓) |
| identification_strategy | "regression_adjustment" (p. 2 ✓) |
| experimental_design | "within_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["private_admin_data", "ai_usage_data"] (p. 3 ✓) |
| period_start_year | 2025 (p. 3 ✓) |
| period_start_month | 2 |
| period_end_year | 2025 (p. 3 ✓) |
| period_end_month | 12 |
| sample_size | 16223 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study analyzes an observational panel dataset using Poisson Pseudo-Maximum Likelihood (PPML) with engineer fixed effects to estimate a within-person dose-response of AI usage on PRs completed." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Software engineering work" |
| task_label | "programming" (p. 6 ✓) |
| soc_major_group | "15" (p. 3 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Participants completed pull requests while choosing how much to interact with GitHub Copilot (and optionally M365 Copilot as a placebo). Productivity is analyzed using PR output relative to active coding hours." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Zero Usage" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "0 interactions" (p. 4 ✓) |
| arm_notes | "All 16,223 engineers are part of the within-person sample and entered periods of zero and non-zero usage." |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Low GHCP usage" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "1–41 interactions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Moderate GHCP usage" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "42–164 interactions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "High GHCP usage" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "165+ interactions" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Zero M365 Copilot usage" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "zero days per week with any non-coding Copilot usage" (p. 5 ✓) |
| arm_notes | "Placebo comparison condition." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Low M365 Copilot usage" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Low days per week with any non-coding Copilot usage" (p. 5 ✓) |
| arm_notes | "Placebo treatment arm checking M365 interaction breadth." |
| ai_model | "M365 Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Mod M365 Copilot usage" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Moderate days per week with any non-coding Copilot usage" (p. 5 ✓) |
| arm_notes | "Placebo treatment arm checking M365 interaction breadth." |
| ai_model | "M365 Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "High M365 Copilot usage" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "High days per week with any non-coding Copilot usage" (p. 5 ✓) |
| arm_notes | "Placebo treatment arm checking M365 interaction breadth." |
| ai_model | "M365 Copilot" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "None (0d)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 8 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "0 days per week with at least one GHCP interaction" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Low (1d)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "1 day per week with at least one GHCP interaction" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Moderate (2–3d)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "2–3 days per week with at least one GHCP interaction" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "High (4d+)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "4+ days per week with at least one GHCP interaction" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 8 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Zero lagged GHCP usage" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Zero interactions in the prior week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | null |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "Low GHCP usage (t-1)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Low usage in the prior week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Moderate GHCP usage (t-1)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Moderate usage in the prior week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "High GHCP usage (t-1)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "High usage in the prior week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Zero lead GHCP usage" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Zero interactions in the following week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | null |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Low GHCP usage (t+1)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Low usage in the following week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Moderate GHCP usage (t+1)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "Moderate usage in the following week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "High GHCP usage (t+1)" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "16,223 individual contributor Software Engineers within Microsoft’s Cloud+AI organization" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "High usage in the following week" (p. 6 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 20 arm(s), 19 result row(s) (5 reference-arm rows, 16 marked main). Quotes found: 292/292.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Completed PRs | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col exp(𝛽) −1, row Low GHCP usage |
| T1 | T1 | C | Completed PRs | full sample |  | main | ✓ |  |  |  | 21.0% | 1.1 |  | Table 1, col exp(𝛽) −1, row Low GHCP usage |
| T1 | T1 | C | Completed PRs | full sample |  | supporting |  |  |  |  | 0.190 | 0.009 |  | Table 1, col 𝛽, row Low GHCP usage |
| T1 | T2 | C | Completed PRs | full sample |  | main | ✓ |  |  |  | 39.4% | 1.3 |  | Table 1, col exp(𝛽) −1, row Moderate GHCP usage |
| T1 | T2 | C | Completed PRs | full sample |  | supporting |  |  |  |  | 0.332 | 0.009 |  | Table 1, col 𝛽, row Moderate GHCP usage |
| T1 | T3 | C | Completed PRs | full sample |  | main | ✓ |  |  |  | 40.5% | 1.6 |  | Table 1, col exp(𝛽) −1, row High GHCP usage |
| T1 | T3 | C | Completed PRs | full sample |  | supporting |  |  |  |  | 0.340 | 0.011 |  | Table 1, col 𝛽, row High GHCP usage |
| T1 | C2 |  | Completed PRs | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T6 | C2 | Completed PRs | full sample |  | main | ✓ |  |  |  | +3% |  |  | text |
| T1 | C3 |  | Completed PRs | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T9 | C3 | Completed PRs | full sample |  | main | ✓ |  |  |  | +54% |  |  | text |
| T1 | C |  | Large PRs (7+ files) | ADO subsample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Large PRs (7+ files) | ADO subsample |  | main | ✓ |  |  |  | +11% |  |  | text |
| T1 | T2 | C | Large PRs (7+ files) | ADO subsample |  | main | ✓ |  |  |  | +47% |  |  | text |
| T1 | T3 | C | Large PRs (7+ files) | ADO subsample |  | main | ✓ |  |  |  | +70% |  |  | text |
| T1 | C |  | Other PRs | ADO subsample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Other PRs | ADO subsample |  | main | ✓ |  |  |  | +21% |  |  | text |
| T1 | T2 | C | Other PRs | ADO subsample |  | main | ✓ |  |  |  | +51% |  |  | text |
| T1 | T3 | C | Other PRs | ADO subsample |  | main | ✓ |  |  |  | +58% |  |  | text |

### Checks: 0 failing, 573 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 413732 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 413732 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 413732 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 413732 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 413732 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 413732 is on the cited page but not in the quote
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “Coding time (hours)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Browser time (hours)” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[4]` exhibit_column_unreferenced: column “(SE, pp)” of Table 1 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C5 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on O4
- …
