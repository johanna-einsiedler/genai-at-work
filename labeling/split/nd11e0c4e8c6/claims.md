# The abstract's claims — GitHub Copilot and Developer Productivity: An Observational Dose-Response Analysis (nd11e0c4e8c6)

Two calls run 2026-12-03 15:59 with gemini-3.1-pro-preview, prompt version de773e57b5; 7,233 input and 6,932 output tokens, about $0.10. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–2 (4,810 characters, ending at heading: 2 Methodology), 31 sentences.

10 sentences, 3 results: 1 with a number, 2 without (0 given one by the introduction); 0 restated in the introduction. Against the record: 1 exact, 1 consistent, 1 partial, 0 none; 1/1 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Does GitHub Copilot (GHCP) make engineers more productive, or do the engineers who use it more differ from those who use it less? |  |  |  |  |  |  |
| A2 | background | And even within a single engineer, are GHCP-heavy weeks just busy weeks in which more of everything gets done? |  |  |  |  |  |  |
| A3 | method | We study these questions using 43 weeks of data from 16,223 software engineers across Microsoft’s Cloud+AI organization. | 43, 16,223 |  |  |  |  |  |
| A4 | method | Engineer fixed effects address the first concern by comparing each engineer against themselves rather than against other engineers, eliminating timeinvariant differences in skill, role, and team. |  |  |  |  |  |  |
| A5 | method | Active coding time and browser time then enter a Poisson Pseudo-Maximum Likelihood model with two-way fixed effects to address the harder, within-engineer confound: that GHCP-heavy weeks coincide with high-effort weeks. | two |  |  |  |  |  |
| A6 | method | This defines our estimand as an efficiency effect: more pull requests completed at equivalent levels of coding time. |  |  |  |  |  |  |
| A7 | result | Engineers are estimated to complete 40.5% more PRs in their highest GHCP usage weeks relative to their zero-usage weeks, holding measured development effort constant. | 40.5%, zero |  | est_E3_main | exact | 40.5% (abstract): exact in est_E3_main.effect_reported | 40.5% in est_E3_main (note: The introduction does not restate the paper's quantitative findings.) |
| A8 | result | The gradient is monotonic with diminishing returns at high intensity. |  |  | est_E1_main, est_E2_main, est_E3_main | consistent |  |  |
| A9 | method | Seven robustness and falsification tests target the remaining plausible alternative explanations (non-coding AI engagement, team-level shocks, within-week task reallocation, cross-week contamination, PR slicing into smaller units, shifts toward easier task types, and sensitivity to how the treatment is operationalized). | Seven |  |  |  |  |  |
| A10 | result | Under an explicitly stated conditionalindependence assumption, the within-engineer design estimates a tool-specific efficiency effect that is consistent with all seven robustness tests. |  |  | est_E6_robust, est_E9_robust, est_E28_robust, est_E29_robust, est_E30_robust, est_E34_robust, est_E35_robust, est_E36_robust | partial |  | a qualitative statement about the consistency of seven robustness tests; the record provides estimates for several robustness checks (placebo, breadth, subsets) but does not enumerate seven tests or summarize their overall consistency (note: Excluded 'seven' as it is the count of tests, not a quantity of the finding itself.) |

## Claims the record does not back in full

- **A10** (partial): “Under an explicitly stated conditionalindependence assumption, the within-engineer design estimates a tool-specific efficiency effect that is consistent with all seven robustness tests.” — a qualitative statement about the consistency of seven robustness tests; the record provides estimates for several robustness checks (placebo, breadth, subsets) but does not enumerate seven tests or summarize their overall consistency

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E3_main | main | In Software engineering work, High GHCP usage versus Zero Usage on Completed PRs. | 40.5% | A7, A8 |
| est_E1_main | main | In Software engineering work, Low GHCP usage versus Zero Usage on Completed PRs. | 21.0% | A8 |
| est_E2_main | main | In Software engineering work, Moderate GHCP usage versus Zero Usage on Completed PRs. | 39.4% | A8 |
| est_E6_robust | main | In Software engineering work, High M365 Copilot usage versus Zero M365 Copilot usage on Completed PRs. | +3% | A10 |
| est_E9_robust | main | In Software engineering work, High (4d+) versus None (0d) on Completed PRs. | +54% | A10 |
| est_E28_robust | main | In Software engineering work, Low GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample. | +11% | A10 |
| est_E29_robust | main | In Software engineering work, Moderate GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample. | +47% | A10 |
| est_E30_robust | main | In Software engineering work, High GHCP usage versus Zero Usage on Large PRs (7+ files), for ADO subsample. | +70% | A10 |
| est_E34_robust | main | In Software engineering work, Low GHCP usage versus Zero Usage on Other PRs, for ADO subsample. | +21% | A10 |
| est_E35_robust | main | In Software engineering work, Moderate GHCP usage versus Zero Usage on Other PRs, for ADO subsample. | +51% | A10 |
| est_E36_robust | main | In Software engineering work, High GHCP usage versus Zero Usage on Other PRs, for ADO subsample. | +58% | A10 |
