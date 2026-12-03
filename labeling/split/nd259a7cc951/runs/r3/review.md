# Split extraction, a trial — The Maintainability Footprint of AI-Assisted Development: An Analysis of Student Software Projects (nd259a7cc951)

Four passes run 2026-12-03 05:43 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 27,258 input and 16,303 output tokens, about $0.25. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Student software projects | Undergraduate teams building a Python web application across three consecutive yearly cohorts (2024, 2025, 2026) acting as a natural experiment for AI adoption. | Undergraduate student teams | p. 2 ✓ “The same project-based assignment was offered in three consecutive academic years (2024, 2025, 2026) at a single university, with no material change to the requirements between years.” |
| T2 | Post-project survey | A voluntary survey of the 2026 cohort about their personal AI-tool use. | 2026 cohort students | p. 5 ✓ “A voluntary post-project survey of the 2026 cohort received 23 responses from members of 17 distinct project teams.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | 2024 cohort | Pre-AI cohort (proxy for baseline) | 2024 cohort teams | 37 | p. 3 ✓ “n = 37/31/30 for 2024 / 2025 / 2026.” | p. 1 ✓ “The 2024 cohort started before AI coding assistants reached widespread adoption” |
| T1 | T1 |  |  | 2025 cohort | Overlapped with AI mainstreaming | 2025 cohort teams | 31 | p. 3 ✓ “n = 37/31/30 for 2024 / 2025 / 2026.” | p. 1 ✓ “the 2025 cohort overlapped with their mainstreaming” |
| T2 | T1 |  |  | 2026 cohort | Started with AI tools as an assumed part of the toolchain | 2026 cohort teams | 30 | p. 3 ✓ “n = 37/31/30 for 2024 / 2025 / 2026.” | p. 1 ✓ “the 2026 cohort began with these tools already an assumed part of the toolchain.” |
| C2 | T1 | yes | other_ai | 2025 cohort (reference) | Overlapped with AI mainstreaming | 2025 cohort teams | 31 | p. 3 ✓ “n = 37/31/30 for 2024 / 2025 / 2026.” | p. 4 ✓ “Cohorts that started their projects in 2025 and 2026 had access to a qualitatively different tool landscape than the 2024 cohort.” |
| C3 | T2 | yes | none | No comparison | Descriptive survey baseline | 2026 cohort students | 23 | p. 5 ✓ “A voluntary post-project survey of the 2026 cohort received 23 responses” | p. 5 ✓ “The survey is anonymous and was not linked to specific repositories, so it functions as team- and cohort-level context” |
| T3 | T2 |  |  | 2026 cohort survey respondents | Survey of AI tool use | 2026 cohort students | 23 | p. 5 ✓ “A voluntary post-project survey of the 2026 cohort received 23 responses” | p. 5 ✓ “two of the four “No” respondents explicitly noted that their teammates did use AI assistants, leaving only one of the 17 represented teams with no AI use indicated at any level.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | LOC | lines | neutral | performance | output_count | productivity_time | output | summed across files via Radon | p. 3 ✓ “LOC (raw lines of code)” |
| O2 | LLOC | lines | neutral | performance | output_count | productivity_time | output | summed across files via Radon | p. 3 ✓ “LLOC (logical lines of code)” |
| O3 | SLOC | lines | neutral | performance | output_count | productivity_time | output | summed across files via Radon | p. 3 ✓ “SLOC (source lines of code)” |
| O4 | Halstead Effort | score | down | performance | other | productivity_quality | output | summed across files via Radon | p. 3 ✓ “Halstead Effort (HE) based on operator/operand counts” |
| O5 | Cyclomatic Complexity | count | down | performance | other | productivity_quality | output | summed across files via Radon | p. 3 ✓ “Cyclomatic Complexity (CC) as the McCabe predicate count” |
| O6 | Maintainability Index | score (0-100) | up | performance | rating | productivity_quality | output | SLOC-weighted mean of per-file MI via Radon | p. 3 ✓ “Maintainability Index (MI)” |
| O7 | Cyclomatic-complexity density | CC per SLOC | down | performance | other | productivity_quality | output | per-SLOC density | p. 3 ✓ “Cyclomatic-complexity density rises only modestly” |
| O8 | Halstead-effort density | HE per SLOC | down | performance | other | productivity_quality | output | per-SLOC density | p. 4 ✓ “Halstead-effort density, by contrast, rises about 2.5×” |
| O9 | Share with mean per-file CC > 10 | share | down | performance | pass_rate | productivity_quality | output | share of repositories crossing threshold | p. 4 ✓ “Mean per-file CC> 10” |
| O10 | Share with MI < 65 | share | down | performance | pass_rate | productivity_quality | output | share of repositories crossing threshold | p. 4 ✓ “MI< 65 (SIG “at-risk”)” |
| O11 | Share with MI < 10 | share | down | performance | pass_rate | productivity_quality | output | share of repositories crossing threshold | p. 4 ✓ “MI< 10 (Radon rank C)” |
| O12 | Personal AI-tool use | share | neutral | behaviour |  | adoption_usage | worker | self-report survey | p. 5 ✓ “19/23 responses (82.6%) reported personal AI-tool use” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2025 cohort versus 2024 cohort on LOC. | p. 3 ✓ “The 2024 vs. 2025 step is significant for the five volume / complexity metrics” |
| E_O1_2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2024 cohort on LOC. | p. 3 ✓ “The 2024 vs. 2026 step is significant for every metric, with large effect sizes throughout” |
| E_O1_3 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2025 cohort (reference) on LOC. | p. 3 ✓ “None of the 2025 vs. 2026 comparisons survive correction” |
| E_O2_1 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2025 cohort versus 2024 cohort on LLOC. | p. 3 ✓ “The 2024 vs. 2025 step is significant for the five volume / complexity metrics” |
| E_O2_2 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2024 cohort on LLOC. | p. 3 ✓ “The 2024 vs. 2026 step is significant for every metric, with large effect sizes throughout” |
| E_O2_3 | T1 | T2 vs C2 | O2 | full sample |  | ai_vs_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2025 cohort (reference) on LLOC. | p. 3 ✓ “None of the 2025 vs. 2026 comparisons survive correction” |
| E_O3_1 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2025 cohort versus 2024 cohort on SLOC. | p. 3 ✓ “The 2024 vs. 2025 step is significant for the five volume / complexity metrics” |
| E_O3_2 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2024 cohort on SLOC. | p. 3 ✓ “The 2024 vs. 2026 step is significant for every metric, with large effect sizes throughout” |
| E_O3_3 | T1 | T2 vs C2 | O3 | full sample |  | ai_vs_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2025 cohort (reference) on SLOC. | p. 3 ✓ “None of the 2025 vs. 2026 comparisons survive correction” |
| E_O4_1 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2025 cohort versus 2024 cohort on Halstead Effort. | p. 3 ✓ “The 2024 vs. 2025 step is significant for the five volume / complexity metrics” |
| E_O4_2 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2024 cohort on Halstead Effort. | p. 3 ✓ “The 2024 vs. 2026 step is significant for every metric, with large effect sizes throughout” |
| E_O4_3 | T1 | T2 vs C2 | O4 | full sample |  | ai_vs_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2025 cohort (reference) on Halstead Effort. | p. 3 ✓ “None of the 2025 vs. 2026 comparisons survive correction” |
| E_O5_1 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2025 cohort versus 2024 cohort on Cyclomatic Complexity. | p. 3 ✓ “The 2024 vs. 2025 step is significant for the five volume / complexity metrics” |
| E_O5_2 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2024 cohort on Cyclomatic Complexity. | p. 3 ✓ “The 2024 vs. 2026 step is significant for every metric, with large effect sizes throughout” |
| E_O5_3 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2025 cohort (reference) on Cyclomatic Complexity. | p. 3 ✓ “None of the 2025 vs. 2026 comparisons survive correction” |
| E_O6_1 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2025 cohort versus 2024 cohort on Maintainability Index. | p. 3 ✓ “The 2024 vs. 2025 step is significant for the five volume / complexity metrics” |
| E_O6_2 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2024 cohort on Maintainability Index. | p. 3 ✓ “The 2024 vs. 2026 step is significant for every metric, with large effect sizes throughout” |
| E_O6_3 | T1 | T2 vs C2 | O6 | full sample |  | ai_vs_ai |  | TABLE I, TABLE II, Fig. 1 | In Student software projects, 2026 cohort versus 2025 cohort (reference) on Maintainability Index. | p. 3 ✓ “None of the 2025 vs. 2026 comparisons survive correction” |
| E_O7_1 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In Student software projects, 2026 cohort versus 2024 cohort on Cyclomatic-complexity density. | p. 3 ✓ “Recast as per-SLOC densities, the picture changes.” |
| E_O8_1 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In Student software projects, 2026 cohort versus 2024 cohort on Halstead-effort density. | p. 3 ✓ “Recast as per-SLOC densities, the picture changes.” |
| E_O9_1 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | TABLE III | In Student software projects, 2025 cohort versus 2024 cohort on Share with mean per-file CC > 10. | p. 4 ✓ “the share of repositories whose file-level cumulative CC sits above the per-function risk threshold quadruples across the three years (17%→53%→67%)” |
| E_O9_2 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | TABLE III | In Student software projects, 2026 cohort versus 2024 cohort on Share with mean per-file CC > 10. | p. 4 ✓ “the share of repositories whose file-level cumulative CC sits above the per-function risk threshold quadruples across the three years (17%→53%→67%)” |
| E_O9_3 | T1 | T2 vs C2 | O9 | full sample |  | ai_vs_ai |  | TABLE III | In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with mean per-file CC > 10. | p. 4 ✓ “the share of repositories whose file-level cumulative CC sits above the per-function risk threshold quadruples across the three years (17%→53%→67%)” |
| E_O10_1 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | TABLE III | In Student software projects, 2025 cohort versus 2024 cohort on Share with MI < 65. | p. 4 ✓ “the share with a weighted-mean MI below the SIG “at-risk” band climbs from a majority to a near-totality (57%→73%→87%)” |
| E_O10_2 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | TABLE III | In Student software projects, 2026 cohort versus 2024 cohort on Share with MI < 65. | p. 4 ✓ “the share with a weighted-mean MI below the SIG “at-risk” band climbs from a majority to a near-totality (57%→73%→87%)” |
| E_O10_3 | T1 | T2 vs C2 | O10 | full sample |  | ai_vs_ai |  | TABLE III | In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with MI < 65. | p. 4 ✓ “the share with a weighted-mean MI below the SIG “at-risk” band climbs from a majority to a near-totality (57%→73%→87%)” |
| E_O11_1 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | TABLE III | In Student software projects, 2025 cohort versus 2024 cohort on Share with MI < 10. | p. 4 ✓ “No repository fell into Radon’s most severe rank (MI< 10) in any cohort” |
| E_O11_2 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | TABLE III | In Student software projects, 2026 cohort versus 2024 cohort on Share with MI < 10. | p. 4 ✓ “No repository fell into Radon’s most severe rank (MI< 10) in any cohort” |
| E_O11_3 | T1 | T2 vs C2 | O11 | full sample |  | ai_vs_ai |  | TABLE III | In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with MI < 10. | p. 4 ✓ “No repository fell into Radon’s most severe rank (MI< 10) in any cohort” |
| E_O12_1 | T2 | T3 vs C3 | O12 | full sample |  | other |  |  | In Post-project survey, 2026 cohort survey respondents versus No comparison on Personal AI-tool use. | p. 5 ✓ “Reported tools span Codex, GitHub Copilot, ChatGPT, Deepseek, Cursor, Claude, Perplexity, and Qwen, with no single tool dominating” |

## b. The exhibits as printed

### TABLE I (p. 3) — Per-cohort repository-level metrics: median (inter-quartile range).n = 37/31/30 for 2024 / 2025 / 2026.

Cells found on the page: 18/18 (table_cells).

| Metric | 2024 | 2025 | 2026 |
|---|---|---|---|
| LOC | 1205 (504–1863) | 3003 (1476–3988) | 2872 (1998–3790) |
| LLOC | 687 (344–1046) | 1546 (826–2319) | 1460 (1088–1982) |
| SLOC | 906 (349–1421) | 1877 (1026–2841) | 2054 (1562–2753) |
| HE | 1184 (651–3445) | 7056 (3063–15462) | 7994 (5170–17151) |
| CC | 151 (71–230) | 351 (208–588) | 394 (302–558) |
| MI | 63.1 (57.9–69.1) | 54.0 (48.4–65.1) | 52.2 (47.2–56.9) |

### TABLE II (p. 4) — Omnibus Kruskal–Wallisη 2 H and pairwise Cliff’s δby metric. Negativeδ indicates the earlier cohort is smaller (positive, larger); an asterisk (*) marks significance after Holm correction over the 18-test family (α = 0.05).

Cells found on the page: 24/24 (table_cells).

| Metric | η 2 H | 24 vs. 25 | 24 vs. 26 | 25 vs. 26 |
|---|---|---|---|---|
| LOC | 0.27 | − 0.58∗ | −0.69∗ | −0.05 |
| LLOC | 0.26 | − 0.57∗ | −0.68∗ | −0.06 |
| SLOC | 0.26 | − 0.56∗ | −0.69∗ | −0.08 |
| HE | 0.37 | − 0.67∗ | −0.79∗ | −0.15 |
| CC | 0.31 | − 0.59∗ | −0.75∗ | −0.16 |
| MI | 0.12 | +0 .31 | +0 .52∗ | +0.15 |

### TABLE III (p. 4) — Share of repositories (with Python content) crossing recognised quality thresholds, by cohort.

Cells found on the page: 12/12 (table_cells).

| Threshold | 2024 | 2025 | 2026 |
|---|---|---|---|
| Mean per-file CC> 10 | 17% | 53% | 67% |
| MI< 65 (SIG “at-risk”) | 57% | 73% | 87% |
| MI< 10 (Radon rank C) | 0% | 0% | 0% |

### Fig. 1 (p. 4) — Per-cohort distributions of the six repository-level metrics. V olume and complexity distributions shift right and widen between 2024 and the later cohorts; MI shifts leftward.

Violin plots of the six repository-level metrics across the three cohorts.

### Numbers stated in the text

- p. 1 ✓ “The share of repositories whose code crosses the cyclomatic-complexity threshold the course explicitly enforces in CI climbs from 17% in 2024 to 67% in 2026; the share with maintainability index in the recognised “at-risk” band grows from 57% to 87%.” — Threshold crossing rates across cohorts.
- p. 1 ✓ “We compare three consecutive cohorts of undergraduate teams (2024, 2025, 2026) working under the same assignment brief and the same automated quality gates at one university.” — Number of cohorts compared.
- p. 2 ✓ “Large-scale telemetry from GitHub Copilot reports overall suggestion acceptance rates around 27–30%, with Python sitting slightly above the average and acceptance rate acting as the single strongest predictor of self-reported productivity [5].” — Copilot acceptance rates.
- p. 2 ✓ “On greenfield tasks, GPT-4 Python code has mean Cyclomatic Complexity 61% higher than a fourth-year student baseline (p < 0.05) [9].” — CC comparison on greenfield tasks.
- p. 2 ✓ “In refactoring settings the direction inverts: evaluating five LLMs refactoring 30 Java projects, Cordeiro et al. report structural-metric improvements— cyclomatic complexity reduced by 16.5–18.9% and coupling by 19.9–22.3% [1], and large-scale studies of agentic refactoring show statistically significant but practically negligible structural improvements [2].” — Refactoring improvements by LLMs.
- p. 2 ✓ “In novice-student settings the direction inverts again: ChatGPT-assisted novices produce code with lower CC than the unassisted control (5.91 vs. 8.67, Wilcoxon, p < 0.005) [10].” — CC for novice students.
- p. 2 ✓ “Closest to this study, He et al. [15] track 806 open-source projects around Cursor adoption (difference-in-differences) and find a transient velocity gain but a persistent ∼30% rise in static-analysis warnings and ∼41% in complexity — the strongest repository-scale evidence that AI assistance accumulates structural cost.” — Cursor adoption effect on open source projects.
- p. 2 ✓ “At the snippet level, Liu et al. [17] find 47% of 4,066 ChatGPT-generated programs carry maintainability defects (45% even when correct), though a feedback loop self-repairs 20–60%.” — Defects in ChatGPT generated programs.
- p. 2 ✓ “Industry telemetry agrees: GitClear’s analysis of ∼211M changed lines (2020–2024) reports copy-pasted code at a record high and refactored code down nearly 40% year-over-year [18].” — GitClear analysis of changed lines.
- p. 2 ✓ “Teams of four to five students built a small Python web application using a fixed technology stack: FastAPI for the backend, Streamlit for the frontend, SQLite for storage, and GitHub Actions for continuous integration.” — Team size and tech stack.
- p. 3 ✓ “Of the 40 / 33 / 30 normalised submissions for 2024 / 2025 / 2026, 37 / 31 / 30 (98 in total) contained Python content and were clonable.” — Number of cloned submissions per year.
- p. 3 ✓ “The median 2026 repository writes about 2.4× as much code as the median 2024 repository (LOC 1205 → 2872) and embeds nearly 7× the estimated implementation effort (HE 1184→ 7994); median MI drops from 63.1 to 52.2, crossing the SIG “at-risk” boundary (MI< 65) at the cohort level.” — Changes in LOC, HE, and MI.
- p. 3 ✓ “Kruskal–Wallis was significant for all six metrics with large omnibus effects (η2 H between 0.12 for MI and 0.37 for HE; all p < 10−3).” — Significance of metric changes.
- p. 3 ✓ “The 2024 vs. 2026 step is significant for every metric, with large effect sizes throughout (|δ| ≥ 0.52 for all six metrics, |δ| ≥ 0.69 for the five volume / complexity metrics).” — Effect sizes for 2024 vs 2026.
- p. 3 ✓ “Cyclomatic-complexity density rises only modestly (median 0.18 to 0.21;η2 H = 0.05, Cliff’sδ = −0.37 for 2024 vs. 2026) — far less than the near-tripling of total CC (δ = −0.75), so the raw growth is largely volume, consistent with students respecting the per-function gate.” — Change in per-SLOC CC density.
- p. 4 ✓ “Halstead-effort density, by contrast, rises about 2.5× (median 1.9 to 4.9;δ = −0.70) and MI declines: per line of code, later repositories embed more estimated effort and are less maintainable, not merely more code.” — Change in Halstead effort density.
- p. 4 ✓ “Two trajectories stand out: the share of repositories whosefile-level cumulative CC sits above the per-function risk threshold quadruples across the three years (17%→53%→67%), and the share with a weighted-mean MI below the SIG “at-risk” band climbs from a majority to a near-totality (57%→73%→87%).” — Threshold crossings trajectory.
- p. 5 ✓ “A voluntary post-project survey of the 2026 cohort received 23 responses from members of 17 distinct project teams.” — Survey response count.
- p. 5 ✓ “19/23 responses (82.6%) reported personal AI-tool use; two of the four “No” respondents explicitly noted that their teammates did use AI assistants, leaving only one of the 17 represented teams with no AI use indicated at any level.” — AI tool use rates.
- p. 5 ✓ “Reported tools span Codex, GitHub Copilot, ChatGPT, Deepseek, Cursor, Claude, Perplexity, and Qwen, with no single tool dominating; usage modes were led by project-structure planning (8), code writing (6), debugging (3), and test generation (2).” — Specific usage modes of AI tools.
- p. 5 ✓ “Across three yearly cohorts working under the same software-engineering assignment, repository-level Python metrics drifted sharply: code volume, computational effort, and structural complexity grew with large effect sizes (|δ| ≥ 0.69 for the 2024-vs-2026 pairwise comparisons), while Maintainability Index declined (δ = +0 .52).” — Summary of pairwise comparisons.
- p. 5 ✓ “A voluntary survey indicates that 82.6% of the 2026 cohort used AI tools.” — Survey of AI tool use.

## c. The estimates mapped to the estimands

### E_O1_1 — In Student software projects, 2025 cohort versus 2024 cohort on LOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | TABLE II, col 24 vs. 25, row LOC | Pairwise Cliff's delta |  | 1205 |  |  | 3003 |  |  | − 0.58∗ | -0.58 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “LOC 0.27 − 0.58∗ −0.69∗ −0.05” |  |

*Why est_1 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O1_2 — In Student software projects, 2026 cohort versus 2024 cohort on LOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | TABLE II, col 24 vs. 26, row LOC | Pairwise Cliff's delta |  | 1205 |  |  | 2872 |  |  | −0.69∗ | -0.69 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “LOC 0.27 − 0.58∗ −0.69∗ −0.05” | p. 3 ✓ “The median 2026 repository writes about 2.4× as much code as the median 2024 repository (LOC 1205 → 2872)” |

*Why est_2 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O1_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on LOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | TABLE II, col 25 vs. 26, row LOC | Pairwise Cliff's delta |  | 3003 |  |  | 2872 |  |  | −0.05 | -0.05 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “LOC 0.27 − 0.58∗ −0.69∗ −0.05” |  |

*Why est_3 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O2_1 — In Student software projects, 2025 cohort versus 2024 cohort on LLOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | TABLE II, col 24 vs. 25, row LLOC | Pairwise Cliff's delta |  | 687 |  |  | 1546 |  |  | − 0.57∗ | -0.57 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “LLOC 0.26 − 0.57∗ −0.68∗ −0.06” |  |

*Why est_4 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O2_2 — In Student software projects, 2026 cohort versus 2024 cohort on LLOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | TABLE II, col 24 vs. 26, row LLOC | Pairwise Cliff's delta |  | 687 |  |  | 1460 |  |  | −0.68∗ | -0.68 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “LLOC 0.26 − 0.57∗ −0.68∗ −0.06” |  |

*Why est_5 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O2_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on LLOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | TABLE II, col 25 vs. 26, row LLOC | Pairwise Cliff's delta |  | 1546 |  |  | 1460 |  |  | −0.06 | -0.06 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “LLOC 0.26 − 0.57∗ −0.68∗ −0.06” |  |

*Why est_6 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O3_1 — In Student software projects, 2025 cohort versus 2024 cohort on SLOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | TABLE II, col 24 vs. 25, row SLOC | Pairwise Cliff's delta |  | 906 |  |  | 1877 |  |  | − 0.56∗ | -0.56 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “SLOC 0.26 − 0.56∗ −0.69∗ −0.08” |  |

*Why est_7 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O3_2 — In Student software projects, 2026 cohort versus 2024 cohort on SLOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | TABLE II, col 24 vs. 26, row SLOC | Pairwise Cliff's delta |  | 906 |  |  | 2054 |  |  | −0.69∗ | -0.69 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “SLOC 0.26 − 0.56∗ −0.69∗ −0.08” |  |

*Why est_8 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O3_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on SLOC.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | TABLE II, col 25 vs. 26, row SLOC | Pairwise Cliff's delta |  | 1877 |  |  | 2054 |  |  | −0.08 | -0.08 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “SLOC 0.26 − 0.56∗ −0.69∗ −0.08” |  |

*Why est_9 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O4_1 — In Student software projects, 2025 cohort versus 2024 cohort on Halstead Effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | TABLE II, col 24 vs. 25, row HE | Pairwise Cliff's delta |  | 1184 |  |  | 7056 |  |  | − 0.67∗ | -0.67 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “HE 0.37 − 0.67∗ −0.79∗ −0.15” |  |

*Why est_10 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O4_2 — In Student software projects, 2026 cohort versus 2024 cohort on Halstead Effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | TABLE II, col 24 vs. 26, row HE | Pairwise Cliff's delta |  | 1184 |  |  | 7994 |  |  | −0.79∗ | -0.79 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “HE 0.37 − 0.67∗ −0.79∗ −0.15” | p. 3 ✓ “and embeds nearly 7× the estimated implementation effort (HE 1184→ 7994)” |

*Why est_11 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O4_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on Halstead Effort.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | TABLE II, col 25 vs. 26, row HE | Pairwise Cliff's delta |  | 7056 |  |  | 7994 |  |  | −0.15 | -0.15 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “HE 0.37 − 0.67∗ −0.79∗ −0.15” |  |

*Why est_12 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O5_1 — In Student software projects, 2025 cohort versus 2024 cohort on Cyclomatic Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | TABLE II, col 24 vs. 25, row CC | Pairwise Cliff's delta |  | 151 |  |  | 351 |  |  | − 0.59∗ | -0.59 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “CC 0.31 − 0.59∗ −0.75∗ −0.16” |  |

*Why est_13 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O5_2 — In Student software projects, 2026 cohort versus 2024 cohort on Cyclomatic Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | TABLE II, col 24 vs. 26, row CC | Pairwise Cliff's delta |  | 151 |  |  | 394 |  |  | −0.75∗ | -0.75 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “CC 0.31 − 0.59∗ −0.75∗ −0.16” |  |

*Why est_14 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O5_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on Cyclomatic Complexity.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | TABLE II, col 25 vs. 26, row CC | Pairwise Cliff's delta |  | 351 |  |  | 394 |  |  | −0.16 | -0.16 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “CC 0.31 − 0.59∗ −0.75∗ −0.16” |  |

*Why est_15 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O6_1 — In Student software projects, 2025 cohort versus 2024 cohort on Maintainability Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | TABLE II, col 24 vs. 25, row MI | Pairwise Cliff's delta |  | 63.1 |  |  | 54.0 |  |  | +0 .31 | 0.31 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “MI 0.12 +0 .31 +0 .52∗ +0.15” |  |

*Why est_16 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O6_2 — In Student software projects, 2026 cohort versus 2024 cohort on Maintainability Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | TABLE II, col 24 vs. 26, row MI | Pairwise Cliff's delta |  | 63.1 |  |  | 52.2 |  |  | +0 .52∗ | 0.52 | other | Cliff's delta |  |  |  | * |  |  | p. 4 ✓ “MI 0.12 +0 .31 +0 .52∗ +0.15” | p. 3 ✓ “median MI drops from 63.1 to 52.2, crossing the SIG “at-risk” boundary (MI< 65) at the cohort level.” |

*Why est_17 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O6_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on Maintainability Index.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | TABLE II, col 25 vs. 26, row MI | Pairwise Cliff's delta |  | 54.0 |  |  | 52.2 |  |  | +0.15 | 0.15 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “MI 0.12 +0 .31 +0 .52∗ +0.15” |  |

*Why est_18 is the main estimate:* Main table reporting pairwise effect sizes.

### E_O7_1 — In Student software projects, 2026 cohort versus 2024 cohort on Cyclomatic-complexity density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | text | Pairwise Cliff's delta on per-SLOC density |  | 0.18 |  |  | 0.21 |  |  | −0.37 | -0.37 | other | Cliff's delta |  |  |  |  |  |  | p. 3 ✓ “Cyclomatic-complexity density rises only modestly (median 0.18 to 0.21;η2 H = 0.05, Cliff’sδ = −0.37 for 2024 vs. 2026)” |  |

*Why est_28 is the main estimate:* Reported in text as a key size-normalized metric.

### E_O8_1 — In Student software projects, 2026 cohort versus 2024 cohort on Halstead-effort density.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | text | Pairwise Cliff's delta on per-SLOC density |  | 1.9 |  |  | 4.9 |  |  | −0.70 | -0.7 | other | Cliff's delta |  |  |  |  |  |  | p. 4 ✓ “Halstead-effort density, by contrast, rises about 2.5× (median 1.9 to 4.9;δ = −0.70)” |  |

*Why est_29 is the main estimate:* Reported in text to show effort scaling beyond volume.

### E_O9_1 — In Student software projects, 2025 cohort versus 2024 cohort on Share with mean per-file CC > 10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | TABLE III, row Mean per-file CC> 10 | Descriptive shares |  | 17 |  |  | 53 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Mean per-file CC> 10 17% 53% 67%” | p. 4 ✓ “the share of repositories whosefile-level cumulative CC sits above the per-function risk threshold quadruples across the three years (17%→53%→67%)” |

*Why est_19 is the main estimate:* Main table reporting threshold crossings.

### E_O9_2 — In Student software projects, 2026 cohort versus 2024 cohort on Share with mean per-file CC > 10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | TABLE III, row Mean per-file CC> 10 | Descriptive shares |  | 17 |  |  | 67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Mean per-file CC> 10 17% 53% 67%” | p. 1 ✓ “The share of repositories whose code crosses the cyclomatic-complexity threshold the course explicitly enforces in CI climbs from 17% in 2024 to 67% in 2026” |

*Why est_20 is the main estimate:* Main table reporting threshold crossings.

### E_O9_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with mean per-file CC > 10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | TABLE III, row Mean per-file CC> 10 | Descriptive shares |  | 53 |  |  | 67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “Mean per-file CC> 10 17% 53% 67%” | p. 4 ✓ “the share of repositories whosefile-level cumulative CC sits above the per-function risk threshold quadruples across the three years (17%→53%→67%)” |

*Why est_21 is the main estimate:* Main table reporting threshold crossings.

### E_O10_1 — In Student software projects, 2025 cohort versus 2024 cohort on Share with MI < 65.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | TABLE III, row MI< 65 (SIG “at-risk”) | Descriptive shares |  | 57 |  |  | 73 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “MI< 65 (SIG “at-risk”) 57% 73% 87%” | p. 4 ✓ “the share with a weighted-mean MI below the SIG “at-risk” band climbs from a majority to a near-totality (57%→73%→87%)” |

*Why est_22 is the main estimate:* Main table reporting threshold crossings.

### E_O10_2 — In Student software projects, 2026 cohort versus 2024 cohort on Share with MI < 65.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | TABLE III, row MI< 65 (SIG “at-risk”) | Descriptive shares |  | 57 |  |  | 87 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “MI< 65 (SIG “at-risk”) 57% 73% 87%” | p. 1 ✓ “the share with maintainability index in the recognised “at-risk” band grows from 57% to 87%” |

*Why est_23 is the main estimate:* Main table reporting threshold crossings.

### E_O10_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with MI < 65.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | TABLE III, row MI< 65 (SIG “at-risk”) | Descriptive shares |  | 73 |  |  | 87 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “MI< 65 (SIG “at-risk”) 57% 73% 87%” | p. 4 ✓ “the share with a weighted-mean MI below the SIG “at-risk” band climbs from a majority to a near-totality (57%→73%→87%)” |

*Why est_24 is the main estimate:* Main table reporting threshold crossings.

### E_O11_1 — In Student software projects, 2025 cohort versus 2024 cohort on Share with MI < 10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | TABLE III, row MI< 10 (Radon rank C) | Descriptive shares |  | 0 |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “MI< 10 (Radon rank C) 0% 0% 0%” |  |

*Why est_25 is the main estimate:* Main table reporting threshold crossings.

### E_O11_2 — In Student software projects, 2026 cohort versus 2024 cohort on Share with MI < 10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | TABLE III, row MI< 10 (Radon rank C) | Descriptive shares |  | 0 |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “MI< 10 (Radon rank C) 0% 0% 0%” |  |

*Why est_26 is the main estimate:* Main table reporting threshold crossings.

### E_O11_3 — In Student software projects, 2026 cohort versus 2025 cohort (reference) on Share with MI < 10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | TABLE III, row MI< 10 (Radon rank C) | Descriptive shares |  | 0 |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “MI< 10 (Radon rank C) 0% 0% 0%” |  |

*Why est_27 is the main estimate:* Main table reporting threshold crossings.

### E_O12_1 — In Post-project survey, 2026 cohort survey respondents versus No comparison on Personal AI-tool use.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | text | Survey self-report share |  |  |  | 23 | 82.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “19/23 responses (82.6%) reported personal AI-tool use” |  |

*Why est_30 is the main estimate:* Main descriptive statistic of the survey.

### Effect estimates in the exhibits that belong to no estimand

- TABLE II, row LOC, column η 2 H: Omnibus Kruskal-Wallis effect size across all three cohorts
- TABLE II, row LLOC, column η 2 H: Omnibus Kruskal-Wallis effect size across all three cohorts
- TABLE II, row SLOC, column η 2 H: Omnibus Kruskal-Wallis effect size across all three cohorts
- TABLE II, row HE, column η 2 H: Omnibus Kruskal-Wallis effect size across all three cohorts
- TABLE II, row CC, column η 2 H: Omnibus Kruskal-Wallis effect size across all three cohorts
- TABLE II, row MI, column η 2 H: Omnibus Kruskal-Wallis effect size across all three cohorts

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 1 ✓) |
| identification_strategy | "pre_post" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "team" (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 1 ✓) |
| period_start_month | null |
| period_end_year | 2026 (p. 1 ✓) |
| period_end_month | null |
| sample_size | -1 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 2 ✓) |
| focus_topic | "other" [proposed: software_quality] (p. 1 ✓) |
| focus_topic_secondary | ["productivity"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Sample size (participants) is not precisely stated; there are 98 teams in the dataset of 4-5 students each." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "building a small Python web application" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Cohort year acts as a proxy for AI adoption in an educational setting." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "2024 cohort" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 1 ✓) |
| sample_population | "undergraduate teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 37 (p. 3 ✓) |
| arm_description | "Pre-AI cohort (proxy for baseline)" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| ai_use_required | null (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "2025 cohort" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "undergraduate teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 31 (p. 3 ✓) |
| arm_description | "Overlapped with AI mainstreaming" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "AI coding assistants" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✗) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 1 ✗) |
| ai_measure | "adoption" (p. 1 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "2026 cohort" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "undergraduate teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 30 (p. 3 ✓) |
| arm_description | "Started with AI tools as an assumed part of the toolchain" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "AI tools" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✗) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 1 ✗) |
| ai_measure | "adoption" (p. 1 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "2025 cohort (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "undergraduate teams" (p. 1 ✓) |
| sample_population_type | "students" (p. 1 ✓) |
| sample_expertise | "intermediate" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 31 (p. 3 ✓) |
| arm_description | "Overlapped with AI mainstreaming" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "AI coding assistants" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✗) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 1 ✗) |
| ai_measure | "adoption" (p. 1 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "A voluntary post-project survey" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Survey of 2026 cohort" |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No comparison" |
| is_baseline | true |
| control_type | "none" (p. 5 ✓) |
| sample_population | "members of 17 distinct project teams" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 23 (p. 5 ✓) |
| arm_description | "Descriptive survey baseline" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "2026 cohort survey respondents" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "members of 17 distinct project teams" (p. 5 ✓) |
| sample_population_type | "students" (p. 5 ✓) |
| sample_expertise | "intermediate" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 23 (p. 5 ✓) |
| arm_description | "Survey of AI tool use" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Codex, GitHub Copilot, ChatGPT, Deepseek, Cursor, Claude, Perplexity, and Qwen" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "observed_usage" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 51 result row(s) (21 reference-arm rows, 51 marked main). Quotes found: 179/185.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | LOC | full sample |  | reference | ✓ |  | 1205 |  |  |  |  | TABLE II, col 24 vs. 25, row LOC |
| T1 | T1 | C | LOC | full sample |  | main | ✓ |  | 3003 |  | − 0.58∗ |  | * | TABLE II, col 24 vs. 25, row LOC |
| T1 | T2 | C | LOC | full sample |  | main | ✓ |  | 2872 |  | −0.69∗ |  | * | TABLE II, col 24 vs. 26, row LOC |
| T1 | C2 |  | LOC | full sample |  | reference | ✓ |  | 3003 |  |  |  |  | TABLE II, col 25 vs. 26, row LOC |
| T1 | T2 | C2 | LOC | full sample |  | main | ✓ |  | 2872 |  | −0.05 |  |  | TABLE II, col 25 vs. 26, row LOC |
| T1 | C |  | LLOC | full sample |  | reference | ✓ |  | 687 |  |  |  |  | TABLE II, col 24 vs. 25, row LLOC |
| T1 | T1 | C | LLOC | full sample |  | main | ✓ |  | 1546 |  | − 0.57∗ |  | * | TABLE II, col 24 vs. 25, row LLOC |
| T1 | T2 | C | LLOC | full sample |  | main | ✓ |  | 1460 |  | −0.68∗ |  | * | TABLE II, col 24 vs. 26, row LLOC |
| T1 | C2 |  | LLOC | full sample |  | reference | ✓ |  | 1546 |  |  |  |  | TABLE II, col 25 vs. 26, row LLOC |
| T1 | T2 | C2 | LLOC | full sample |  | main | ✓ |  | 1460 |  | −0.06 |  |  | TABLE II, col 25 vs. 26, row LLOC |
| T1 | C |  | SLOC | full sample |  | reference | ✓ |  | 906 |  |  |  |  | TABLE II, col 24 vs. 25, row SLOC |
| T1 | T1 | C | SLOC | full sample |  | main | ✓ |  | 1877 |  | − 0.56∗ |  | * | TABLE II, col 24 vs. 25, row SLOC |
| T1 | T2 | C | SLOC | full sample |  | main | ✓ |  | 2054 |  | −0.69∗ |  | * | TABLE II, col 24 vs. 26, row SLOC |
| T1 | C2 |  | SLOC | full sample |  | reference | ✓ |  | 1877 |  |  |  |  | TABLE II, col 25 vs. 26, row SLOC |
| T1 | T2 | C2 | SLOC | full sample |  | main | ✓ |  | 2054 |  | −0.08 |  |  | TABLE II, col 25 vs. 26, row SLOC |
| T1 | C |  | Halstead Effort | full sample |  | reference | ✓ |  | 1184 |  |  |  |  | TABLE II, col 24 vs. 25, row HE |
| T1 | T1 | C | Halstead Effort | full sample |  | main | ✓ |  | 7056 |  | − 0.67∗ |  | * | TABLE II, col 24 vs. 25, row HE |
| T1 | T2 | C | Halstead Effort | full sample |  | main | ✓ |  | 7994 |  | −0.79∗ |  | * | TABLE II, col 24 vs. 26, row HE |
| T1 | C2 |  | Halstead Effort | full sample |  | reference | ✓ |  | 7056 |  |  |  |  | TABLE II, col 25 vs. 26, row HE |
| T1 | T2 | C2 | Halstead Effort | full sample |  | main | ✓ |  | 7994 |  | −0.15 |  |  | TABLE II, col 25 vs. 26, row HE |
| T1 | C |  | Cyclomatic Complexity | full sample |  | reference | ✓ |  | 151 |  |  |  |  | TABLE II, col 24 vs. 25, row CC |
| T1 | T1 | C | Cyclomatic Complexity | full sample |  | main | ✓ |  | 351 |  | − 0.59∗ |  | * | TABLE II, col 24 vs. 25, row CC |
| T1 | T2 | C | Cyclomatic Complexity | full sample |  | main | ✓ |  | 394 |  | −0.75∗ |  | * | TABLE II, col 24 vs. 26, row CC |
| T1 | C2 |  | Cyclomatic Complexity | full sample |  | reference | ✓ |  | 351 |  |  |  |  | TABLE II, col 25 vs. 26, row CC |
| T1 | T2 | C2 | Cyclomatic Complexity | full sample |  | main | ✓ |  | 394 |  | −0.16 |  |  | TABLE II, col 25 vs. 26, row CC |
| T1 | C |  | Maintainability Index | full sample |  | reference | ✓ |  | 63.1 |  |  |  |  | TABLE II, col 24 vs. 25, row MI |
| T1 | T1 | C | Maintainability Index | full sample |  | main | ✓ |  | 54.0 |  | +0 .31 |  |  | TABLE II, col 24 vs. 25, row MI |
| T1 | T2 | C | Maintainability Index | full sample |  | main | ✓ |  | 52.2 |  | +0 .52∗ |  | * | TABLE II, col 24 vs. 26, row MI |
| T1 | C2 |  | Maintainability Index | full sample |  | reference | ✓ |  | 54.0 |  |  |  |  | TABLE II, col 25 vs. 26, row MI |
| T1 | T2 | C2 | Maintainability Index | full sample |  | main | ✓ |  | 52.2 |  | +0.15 |  |  | TABLE II, col 25 vs. 26, row MI |
| T1 | C |  | Share with mean per-file CC > 10 | full sample |  | reference | ✓ |  | 17 |  |  |  |  | TABLE III, row Mean per-file CC> 10 |
| T1 | T1 | C | Share with mean per-file CC > 10 | full sample |  | main | ✓ |  | 53 |  |  |  |  | TABLE III, row Mean per-file CC> 10 |
| T1 | T2 | C | Share with mean per-file CC > 10 | full sample |  | main | ✓ |  | 67 |  |  |  |  | TABLE III, row Mean per-file CC> 10 |
| T1 | C2 |  | Share with mean per-file CC > 10 | full sample |  | reference | ✓ |  | 53 |  |  |  |  | TABLE III, row Mean per-file CC> 10 |
| T1 | T2 | C2 | Share with mean per-file CC > 10 | full sample |  | main | ✓ |  | 67 |  |  |  |  | TABLE III, row Mean per-file CC> 10 |
| T1 | C |  | Share with MI < 65 | full sample |  | reference | ✓ |  | 57 |  |  |  |  | TABLE III, row MI< 65 (SIG “at-risk”) |
| T1 | T1 | C | Share with MI < 65 | full sample |  | main | ✓ |  | 73 |  |  |  |  | TABLE III, row MI< 65 (SIG “at-risk”) |
| T1 | T2 | C | Share with MI < 65 | full sample |  | main | ✓ |  | 87 |  |  |  |  | TABLE III, row MI< 65 (SIG “at-risk”) |
| T1 | C2 |  | Share with MI < 65 | full sample |  | reference | ✓ |  | 73 |  |  |  |  | TABLE III, row MI< 65 (SIG “at-risk”) |
| T1 | T2 | C2 | Share with MI < 65 | full sample |  | main | ✓ |  | 87 |  |  |  |  | TABLE III, row MI< 65 (SIG “at-risk”) |
| T1 | C |  | Share with MI < 10 | full sample |  | reference | ✓ |  | 0 |  |  |  |  | TABLE III, row MI< 10 (Radon rank C) |
| T1 | T1 | C | Share with MI < 10 | full sample |  | main | ✓ |  | 0 |  |  |  |  | TABLE III, row MI< 10 (Radon rank C) |
| T1 | T2 | C | Share with MI < 10 | full sample |  | main | ✓ |  | 0 |  |  |  |  | TABLE III, row MI< 10 (Radon rank C) |
| T1 | C2 |  | Share with MI < 10 | full sample |  | reference | ✓ |  | 0 |  |  |  |  | TABLE III, row MI< 10 (Radon rank C) |
| T1 | T2 | C2 | Share with MI < 10 | full sample |  | main | ✓ |  | 0 |  |  |  |  | TABLE III, row MI< 10 (Radon rank C) |
| T1 | C |  | Cyclomatic-complexity density | full sample |  | reference | ✓ |  | 0.18 |  |  |  |  | text |
| T1 | T2 | C | Cyclomatic-complexity density | full sample |  | main | ✓ |  | 0.21 |  | −0.37 |  |  | text |
| T1 | C |  | Halstead-effort density | full sample |  | reference | ✓ |  | 1.9 |  |  |  |  | text |
| T1 | T2 | C | Halstead-effort density | full sample |  | main | ✓ |  | 4.9 |  | −0.70 |  |  | text |
| T2 | C3 |  | Personal AI-tool use | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Personal AI-tool use | full sample |  | main | ✓ | 23 | 82.6 |  |  |  |  | text |

### Checks: 34 failing, 56 warnings

- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "developers ask, the model proposes, the human accepts, revises, or moves on"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "developers ask, the model proposes, the human accepts, revises, or moves on"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "developers ask, the model proposes, the human accepts, revises, or moves on"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "developers ask, the model proposes, the human accepts, revises, or moves on"
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "developers ask, the model proposes, the human accepts, revises, or moves on"
- **fail** `tasks[0].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "developers ask, the model proposes, the human accepts, revises, or moves on"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 1205 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 3003 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 3003 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 2872 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 687 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 1546 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 1460 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 1546 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 1460 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 906 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 1877 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 2054 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 1877 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 2054 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 1184 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 7056 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 7056 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 7994 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 151 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 351 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 394 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 351 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 394 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 63.1 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 54.0 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 54.0 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 52.2 does not appear in its quote
- **warn** `estimates[est_1]` number_not_in_source_row: mean_ref = 1205 is not in the cited row “LOC” nor its SE row
- **warn** `estimates[est_1]` number_not_in_source_row: mean_treat = 3003 is not in the cited row “LOC” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: mean_ref = 1205 is not in the cited row “LOC” nor its SE row
- **warn** `estimates[est_2]` number_not_in_source_row: mean_treat = 2872 is not in the cited row “LOC” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_ref = 3003 is not in the cited row “LOC” nor its SE row
- **warn** `estimates[est_3]` number_not_in_source_row: mean_treat = 2872 is not in the cited row “LOC” nor its SE row
- **warn** `estimates[est_4]` number_not_in_source_row: mean_ref = 687 is not in the cited row “LLOC” nor its SE row
- **warn** `estimates[est_4]` number_not_in_source_row: mean_treat = 1546 is not in the cited row “LLOC” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: mean_ref = 687 is not in the cited row “LLOC” nor its SE row
- **warn** `estimates[est_5]` number_not_in_source_row: mean_treat = 1460 is not in the cited row “LLOC” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: mean_ref = 1546 is not in the cited row “LLOC” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: mean_treat = 1460 is not in the cited row “LLOC” nor its SE row
- **warn** `estimates[est_7]` number_not_in_source_row: mean_ref = 906 is not in the cited row “SLOC” nor its SE row
- **warn** `estimates[est_7]` number_not_in_source_row: mean_treat = 1877 is not in the cited row “SLOC” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_ref = 906 is not in the cited row “SLOC” nor its SE row
- **warn** `estimates[est_8]` number_not_in_source_row: mean_treat = 2054 is not in the cited row “SLOC” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: mean_ref = 1877 is not in the cited row “SLOC” nor its SE row
- **warn** `estimates[est_9]` number_not_in_source_row: mean_treat = 2054 is not in the cited row “SLOC” nor its SE row
- **warn** `estimates[est_10]` number_not_in_source_row: mean_ref = 1184 is not in the cited row “HE” nor its SE row
- **warn** `estimates[est_10]` number_not_in_source_row: mean_treat = 7056 is not in the cited row “HE” nor its SE row
- **warn** `estimates[est_11]` number_not_in_source_row: mean_ref = 1184 is not in the cited row “HE” nor its SE row
- **warn** `estimates[est_11]` number_not_in_source_row: mean_treat = 7994 is not in the cited row “HE” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: mean_ref = 7056 is not in the cited row “HE” nor its SE row
- **warn** `estimates[est_12]` number_not_in_source_row: mean_treat = 7994 is not in the cited row “HE” nor its SE row
- **warn** `estimates[est_13]` number_not_in_source_row: mean_ref = 151 is not in the cited row “CC” nor its SE row
- **warn** `estimates[est_13]` number_not_in_source_row: mean_treat = 351 is not in the cited row “CC” nor its SE row
- **warn** `estimates[est_14]` number_not_in_source_row: mean_ref = 151 is not in the cited row “CC” nor its SE row
- **warn** `estimates[est_14]` number_not_in_source_row: mean_treat = 394 is not in the cited row “CC” nor its SE row
- **warn** `estimates[est_15]` number_not_in_source_row: mean_ref = 351 is not in the cited row “CC” nor its SE row
- **warn** `estimates[est_15]` number_not_in_source_row: mean_treat = 394 is not in the cited row “CC” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: mean_ref = 63.1 is not in the cited row “MI” nor its SE row
- **warn** `estimates[est_16]` number_not_in_source_row: mean_treat = 54.0 is not in the cited row “MI” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: mean_ref = 63.1 is not in the cited row “MI” nor its SE row
- **warn** `estimates[est_17]` number_not_in_source_row: mean_treat = 52.2 is not in the cited row “MI” nor its SE row
- **warn** `estimates[est_18]` number_not_in_source_row: mean_ref = 54.0 is not in the cited row “MI” nor its SE row
- **warn** `estimates[est_18]` number_not_in_source_row: mean_treat = 52.2 is not in the cited row “MI” nor its SE row
- **warn** `exhibits[TABLE II].panels[0].header[1]` exhibit_column_unreferenced: column “η 2 H” of TABLE II is never cited although the panel is in use
- **warn** `exhibits[TABLE III].panels[0].header[1]` exhibit_column_unreferenced: column “2024” of TABLE III is never cited although the panel is in use
- **warn** `exhibits[TABLE III].panels[0].header[2]` exhibit_column_unreferenced: column “2025” of TABLE III is never cited although the panel is in use
- **warn** `exhibits[TABLE III].panels[0].header[3]` exhibit_column_unreferenced: column “2026” of TABLE III is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **warn** `estimates[est_25]` duplicate_numbers_across_estimands: the same numbers (mean_treat = 0, mean_ref = 0) under estimands E_O11_1, E_O11_2, E_O11_3: est_25, est_26, est_27
