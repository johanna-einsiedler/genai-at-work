# Split extraction, a trial — The Productivity-Entry Paradox: AI Coding Tools Boost Output but Do Not Lower Barriers to Open-Source Contribution (nd5ef1721d97)

Four passes run 2026-12-03 05:32 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 52,881 input and 41,602 output tokens, about $0.60. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open-source development on GitHub | Contributors making commits to open-source repositories on GitHub in 10 programming languages, analyzed before and after the release of GitHub Copilot. | 54,539 unique contributors across 42,000 repositories in 10 programming languages | p. 2 ✓ “We collected data from GHArchive, a comprehensive record of all public GitHub events. Our dataset covers the period from January 2019 to December 2023, encompassing the pre- and post-Copilot periods.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Control languages | Less-supported languages (C, C++, Rust, Julia, Haskell) with sparser or more complex codebases | Repositories and contributors using control languages |  |  | p. 2 ✓ “Concretely, our treated group is {Python, JavaScript, TypeScript, Go, Ruby} and our control group is {C, C++, Rust, Julia, Haskell}.” |
| T1 | T1 |  |  | Treated languages | Well-supported languages (Python, JavaScript, TypeScript, Go, Ruby) receiving substantially higher-quality suggestions from Copilot | Repositories and contributors using treated languages |  |  | p. 2 ✓ “Languages with more abundant training data (Python, JavaScript, TypeScript) receive substantially higher-quality suggestions than languages with sparser or more complex codebases (Rust, Haskell, Julia).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Commits (log) | log count | up | performance | output_count | productivity_time | worker | The natural log of total commit counts per language per month. | p. 2 ✓ “The natural log of total commit counts per language per month.” |
| O2 | First-Time Contributors (log) | log count | up | labour_market |  | employment_hiring | worker | The natural log of the count of developers making their first-ever commit to any repository in a given language during that month. | p. 2 ✓ “The natural log of the count of developers making their first-ever commit to any repository in a given language during that month.” |
| O3 | Contributors per repository | count / log count | up | labour_market |  | employment_hiring | worker | Count of contributors per repository | p. 2 ✓ “Count of contributors per repository classified as newcomers by platform tenure” |
| O4 | Commits per repository | count / log count | up | performance | output_count | productivity_time | worker | Total commits at the repository level | p. 3 ✓ “We estimate a triple-difference model at the repository level:” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Post-Copilot | ai_vs_ai |  | Table 1, Figure 1 | In T1, Treat1 versus C1 on Commits (log), at Post-Copilot | p. 4 ✓ “Copilot increased commit output by approximately 20% (𝛽 = 0.179, 𝑝 = 0.016).” |
| E2 | T1 | T1 vs C | O2 | full sample | Post-Copilot | ai_vs_ai |  | Table 1, Figure 1 | In T1, Treat1 versus C1 on First-Time Contributors (log), at Post-Copilot | p. 4 ✓ “Table 1 shows that the effect on first-time contributors is precisely zero across all specifications.” |
| E3 | T1 | T1 vs C | O3 | newcomers vs veterans | Post-Copilot | interaction |  | Table 2 | In T1, Treat1 versus C1 on Contributors per repository, for newcomers vs veterans, at Post-Copilot | p. 4 ✓ “Table 2 presents the DDD results. The DDD coefficient 𝛿 is uniformly small, negative, and statistically insignificant across all specifications” |
| E4 | T1 | T1 vs C | O4 | newcomers vs veterans | Post-Copilot | interaction |  | Table 2 | In T1, Treat1 versus C1 on Commits per repository, for newcomers vs veterans, at Post-Copilot | p. 4 ✓ “so Copilot does not differentially benefit newcomers or veterans—the productivity boost is uniform.” |

## b. The exhibits as printed

### Table 1 (p. 3) — Effect of Copilot on Commits and First-Time Contributors

Cells found on the page: 32/32 (table_cells).

|  | Commits (log) Model 1 | Commits (log) Model 2 | First-Time Contributors (log) Model 1 | First-Time Contributors (log) Model 2 |
|---|---|---|---|---|
| Treated×Post | 0.369 † | 0.179* | −0.060 | −0.029 |
| Treated×Post (SE) | (0.193) | (0.061) | (0.096) | (0.070) |
| Log repo age |  | −0.241** |  | 0.018 |
| Log repo age (SE) |  | (0.085) |  | (0.042) |
| Log active repos |  | 0.453*** |  | 0.108 |
| Log active repos (SE) |  | (0.097) |  | (0.065) |
| Log cum. contributors |  | 0.312** |  | −0.051 |
| Log cum. contributors (SE) |  | (0.104) |  | (0.078) |
| Pct. young repos |  | 0.003 |  | −0.001 |
| Pct. young repos (SE) |  | (0.002) |  | (0.001) |
| 𝑁 | 720 | 663 | 720 | 663 |
| Wild cluster bootstrap𝑝 | 0.050 | 0.000 | 0.571 | 1.000 |

*Notes:* Unstandardized coefficients with cluster-robust SE in parentheses. Wild cluster bootstrap: 9,999 Rademacher iterations imposing the null. †𝑝<.10. ∗𝑝<.05. ∗∗𝑝<.01. ∗∗∗𝑝<.001.

### Table 2 (p. 4) — Newcomer×Treated×Post

Cells found on the page: 12/12 (table_cells).

|  | Contributors OLS (log) | Contributors Poisson | Commits OLS (log) | Commits Poisson |
|---|---|---|---|---|
| Treated×Newcomer×Post (𝛿) | −0.094 | −0.063 | −0.183 | −0.089 |
| Treated×Newcomer×Post (𝛿) (SE) | (0.053) | (0.068) | (0.169) | (0.202) |
| 𝑁 | 9,109 | 9,109 | 9,109 | 9,109 |

*Notes:* Cluster-robust SE in parentheses. All 𝛿 estimates 𝑝>0.10. ∗𝑝<.05. ∗∗𝑝<.01. ∗∗∗𝑝<.001.

### Figure 1 (p. 3) — The Productivity–Entry Paradox.

Shows commit activity diverging upward for treated vs control, and first-time contributors trajectories identical with no divergence.

### Numbers stated in the text

- p. 1 ✓ “Comparing well-supported with less-supported languages, we find Copilot increased commit output by 20% but had zero effect on first-time contributors.” — Main effect of Copilot on commits and first-time contributors
- p. 1 ✓ “Peng et al. [11] conducted a randomized controlled trial showing that developers with access to GitHub Copilot completed tasks 55.8% faster.” — Prior literature finding on Copilot productivity
- p. 1 ✓ “Noy and Zhang[10] found that ChatGPT increased writing productivity by 40% and reduced quality gaps between high- and low-skilled workers.” — Prior literature finding on ChatGPT productivity
- p. 1 ✓ “In organizational settings, Brynjolfsson et al . [5] showed that generative AI tools improved customer service agent productivity by 14%, with the largest gains accruing to less experienced workers.” — Prior literature finding on generative AI productivity
- p. 2 ✓ “Industry surveys suggest that 92% of developers use AI tools and 70% report productivity benefits [7].” — Industry survey on AI tool usage and benefits
- p. 2 ✓ “Steinmacher et al. [13] systematically reviewed 20 studies and identified 15 categories of barriers facing newcomers, including: finding a suitable task, setting up the development environment, understanding project architecture, navigating social norms, and surviving code review.” — Number of studies reviewed and barriers identified
- p. 2 ✓ “We identified repositories meeting the following criteria: (1) at least 50 stars, (2) primary language in our treatment or control group, (3) active (at least one push event per quarter). This yielded 42,000 repositories across 10 programming languages.” — Sample size of repositories and languages
- p. 2 ✓ “For the contributor tenure analysis, we used the GitHub REST API to collect individual contribution records for 4,804 active repositories, identifying 54,539 unique contributors and their account creation dates.” — Sample size of repositories and contributors for tenure analysis
- p. 2 ✓ “We define anewcomeras a contributor whose GitHubaccountwas created less than 24 months before Copilot’s launch, and aveteranas one whose account is 24 or more months old at launch.” — Definition of newcomer and veteran based on account age
- p. 2 ✓ “We therefore treat 24 months as one cut point among several and show in a threshold-sensitivity analysis (Appendix) that our null result holds at 12, 24, 36, and 48 months.” — Sensitivity analysis thresholds for newcomer tenure
- p. 3 ✓ “Standard errors are clustered at the language level ( 𝐺= 10).” — Clustering of standard errors
- p. 3 ✓ “We verify this with an event-study specification and find no evidence of differential pre-trends—a formal test of a differential linear pre-trend is insignificant for every outcome (commits 𝑝= 0.48; first-time contributors 𝑝= 0.19; total contributors 𝑝= 0.50).” — P-values from formal tests for differential pre-trends
- p. 4 ✓ “Copilot increased commit output by approximately 20% (𝛽= 0.179, 𝑝= 0.016).” — Effect size of Copilot on commits
- p. 4 ✓ “Point estimates are consistently small and negative (𝛽 ranging from−0.029to −0.060), and no specification approaches statistical significance (𝑝 values range from 0.544 to 1.000).” — Effect size of Copilot on first-time contributors
- p. 4 ✓ “The wild cluster bootstrap confirms this null with 𝑝= 1.000 for the full controls model.” — P-value from wild cluster bootstrap for first-time contributors
- p. 4 ✓ “The DDD coefficient 𝛿 is uniformly small, negative, and statistically insignificant across all specifications (𝑝> 0.10in all models), so Copilot doesnotdifferentially benefit newcomers or veterans—the productivity boost is uniform.” — DDD results for differential effect between newcomers and veterans
- p. 4 ✓ “This finding directly supports H3 and provides the mechanism behind the paradox: every developer, newcomer and veteran alike, produces roughly 20% more code, but newcomerentry ratesdo not change.” — Summary of mechanism findings
- p. 4 ✓ “First, while prior studies have demonstrated individual-level gains in controlled experiments [10, 11], our study shows these gains aggregate to meaningful ecosystem-level effects: a 20% increase in commit output that is robust to multiple inference strategies.” — Discussion of commit output increase ecosystem-level effects

## c. The estimates mapped to the estimands

### E1 — In T1, Treat1 versus C1 on Commits (log), at Post-Copilot

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col Commits (log) Model 2, row Treated×Post | TWFE difference-in-differences model with time-varying controls, dependent variable is natural log of total commit counts |  |  |  |  |  |  | 663 | 0.179* | 0.179 | difference_in_differences | log_points | 0.061 |  | 0.0 | * |  | language level | p. 3 ✓ “Treated×Post 0.179*” | p. 4 ✓ “Copilot increased commit output by approximately 20% (𝛽= 0.179, 𝑝= 0.016).” |
| E1_2 | supporting | Table 1, col Commits (log) Model 1, row Treated×Post | TWFE difference-in-differences model without time-varying controls, dependent variable is natural log of total commit counts |  |  |  |  |  |  | 720 | 0.369 † | 0.369 | difference_in_differences | log_points | 0.193 |  | 0.05 | † |  | language level | p. 3 ✓ “Treated×Post 0.369 †” |  |

*Why E1_1 is the main estimate:* quoted in the text as the main effect and uses the full set of controls

### E2 — In T1, Treat1 versus C1 on First-Time Contributors (log), at Post-Copilot

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 1, col First-Time Contributors (log) Model 2, row Treated×Post | TWFE difference-in-differences model with time-varying controls, dependent variable is natural log of first-time contributors |  |  |  |  |  |  | 663 | −0.029 | -0.029 | difference_in_differences | log_points | 0.07 |  | 1.0 |  |  | language level | p. 3 ✓ “Treated×Post −0.029” | p. 4 ✓ “Point estimates are consistently small and negative (𝛽 ranging from−0.029to −0.060)... The wild cluster bootstrap confirms this null with 𝑝= 1.000 for the full controls model.” |
| E2_2 | supporting | Table 1, col First-Time Contributors (log) Model 1, row Treated×Post | TWFE difference-in-differences model without time-varying controls, dependent variable is natural log of first-time contributors |  |  |  |  |  |  | 720 | −0.060 | -0.06 | difference_in_differences | log_points | 0.096 |  | 0.571 |  |  | language level | p. 3 ✓ “Treated×Post −0.060” | p. 4 ✓ “Point estimates are consistently small and negative (𝛽 ranging from−0.029to −0.060)” |

*Why E2_1 is the main estimate:* the full-sample estimate in the main-text table that carries the paper's preferred controls

### E3 — In T1, Treat1 versus C1 on Contributors per repository, for newcomers vs veterans, at Post-Copilot

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col Contributors OLS (log), row Treated×Newcomer×Post (𝛿) | Triple-difference model using OLS, dependent variable is natural log of contributor count |  |  |  |  |  |  | 9109 | −0.094 | -0.094 | difference_in_differences | log_points | 0.053 |  |  | >0.10 |  | language level | p. 4 ✓ “Treated×Newcomer×Post (𝛿) −0.094” | p. 4 ✓ “The DDD coefficient 𝛿 is uniformly small, negative, and statistically insignificant across all specifications (𝑝> 0.10in all models)” |
| E3_2 | robustness | Table 2, col Contributors Poisson, row Treated×Newcomer×Post (𝛿) | Triple-difference model using Poisson regression, dependent variable is count of contributors |  |  |  |  |  |  | 9109 | −0.063 | -0.063 | difference_in_differences | log_points | 0.068 |  |  | >0.10 |  | language level | p. 4 ✓ “Treated×Newcomer×Post (𝛿) −0.063” | p. 4 ✓ “The DDD coefficient 𝛿 is uniformly small, negative, and statistically insignificant across all specifications (𝑝> 0.10in all models)” |

*Why E3_1 is the main estimate:* first column of the table for this outcome (OLS)

### E4 — In T1, Treat1 versus C1 on Commits per repository, for newcomers vs veterans, at Post-Copilot

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 2, col Commits OLS (log), row Treated×Newcomer×Post (𝛿) | Triple-difference model using OLS, dependent variable is natural log of commit count |  |  |  |  |  |  | 9109 | −0.183 | -0.183 | difference_in_differences | log_points | 0.169 |  |  | >0.10 |  | language level | p. 4 ✓ “Treated×Newcomer×Post (𝛿) −0.183” | p. 4 ✓ “The DDD coefficient 𝛿 is uniformly small, negative, and statistically insignificant across all specifications (𝑝> 0.10in all models)” |
| E4_2 | robustness | Table 2, col Commits Poisson, row Treated×Newcomer×Post (𝛿) | Triple-difference model using Poisson regression, dependent variable is count of commits |  |  |  |  |  |  | 9109 | −0.089 | -0.089 | difference_in_differences | log_points | 0.202 |  |  | >0.10 |  | language level | p. 4 ✓ “Treated×Newcomer×Post (𝛿) −0.089” | p. 4 ✓ “The DDD coefficient 𝛿 is uniformly small, negative, and statistically insignificant across all specifications (𝑝> 0.10in all models)” |

*Why E4_1 is the main estimate:* first column of the table for this outcome (OLS)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 4 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 1 ✓) |
| experimental_design | "not_applicable" (p. 2 ✓) |
| unit_of_analysis | "other" [proposed: language-month] (p. 2 ✓) |
| data_source | ["online_platform_data"] (p. 2 ✓) |
| period_start_year | 2019 (p. 2 ✓) |
| period_start_month | 1 |
| period_end_year | 2023 (p. 2 ✓) |
| period_end_month | 12 |
| sample_size | 54539 (p. 2 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "entry_level" (p. 1 ✓) |
| focus_topic_secondary | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study uses observational platform data to analyze the impact of Copilot's availability on open-source output and new contributor entry." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Open-source development on GitHub" |
| task_label | "programming" (p. 2 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "The task consists of contributors making commits to public repositories." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control languages" |
| is_baseline | true |
| control_type | "other_ai" (p. 2 ✓) |
| sample_population | "Repositories and contributors using control languages" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "mixed" (p. 2 ✓) |
| sample_representativeness | "population_wide" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Less-supported languages (C, C++, Rust, Julia, Haskell) with sparser or more complex codebases" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "exposure" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treated languages" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Repositories and contributors using treated languages" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "mixed" (p. 2 ✓) |
| sample_representativeness | "population_wide" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Well-supported languages (Python, JavaScript, TypeScript, Go, Ruby) receiving substantially higher-quality suggestions from Copilot" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "GitHub Copilot" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "exposure" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 12 result row(s) (4 reference-arm rows, 8 marked main). Quotes found: 66/66.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Commits (log) | full sample | Post-Copilot | reference | ✓ |  |  |  |  |  |  | Table 1, col Commits (log) Model 2, row Treated×Post |
| T1 | T1 | C | Commits (log) | full sample | Post-Copilot | main | ✓ |  |  |  | 0.179* | 0.061 | * | Table 1, col Commits (log) Model 2, row Treated×Post |
| T1 | T1 | C | Commits (log) | full sample | Post-Copilot | supporting |  |  |  |  | 0.369 † | 0.193 | 0.05 | Table 1, col Commits (log) Model 1, row Treated×Post |
| T1 | C |  | First-Time Contributors (log) | full sample | Post-Copilot | reference | ✓ |  |  |  |  |  |  | Table 1, col First-Time Contributors (log) Model 2, row Treated×Post |
| T1 | T1 | C | First-Time Contributors (log) | full sample | Post-Copilot | main | ✓ |  |  |  | −0.029 | 0.07 | 1.0 | Table 1, col First-Time Contributors (log) Model 2, row Treated×Post |
| T1 | T1 | C | First-Time Contributors (log) | full sample | Post-Copilot | supporting |  |  |  |  | −0.060 | 0.096 | 0.571 | Table 1, col First-Time Contributors (log) Model 1, row Treated×Post |
| T1 | C |  | Contributors per repository | newcomers vs veterans | Post-Copilot | reference | ✓ |  |  |  |  |  |  | Table 2, col Contributors OLS (log), row Treated×Newcomer×Post (𝛿) |
| T1 | T1 | C | Contributors per repository | newcomers vs veterans | Post-Copilot | main | ✓ |  |  |  | −0.094 | 0.053 | >0.10 | Table 2, col Contributors OLS (log), row Treated×Newcomer×Post (𝛿) |
| T1 | T1 | C | Contributors per repository | newcomers vs veterans | Post-Copilot | robustness |  |  |  |  | −0.063 | 0.068 | >0.10 | Table 2, col Contributors Poisson, row Treated×Newcomer×Post (𝛿) |
| T1 | C |  | Commits per repository | newcomers vs veterans | Post-Copilot | reference | ✓ |  |  |  |  |  |  | Table 2, col Commits OLS (log), row Treated×Newcomer×Post (𝛿) |
| T1 | T1 | C | Commits per repository | newcomers vs veterans | Post-Copilot | main | ✓ |  |  |  | −0.183 | 0.169 | >0.10 | Table 2, col Commits OLS (log), row Treated×Newcomer×Post (𝛿) |
| T1 | T1 | C | Commits per repository | newcomers vs veterans | Post-Copilot | robustness |  |  |  |  | −0.089 | 0.202 | >0.10 | Table 2, col Commits Poisson, row Treated×Newcomer×Post (𝛿) |

### Checks: 0 failing, 30 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 663 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.061 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 720 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.193 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:p_value` number_on_page_not_in_quote: p_value = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 663 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 720 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.096 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:p_value` number_on_page_not_in_quote: p_value = 0.571 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 9109 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.053 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 9109 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.068 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 9109 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.169 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 9109 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.202 is on the cited page but not in the quote
- **warn** `estimates[E1_1]` number_not_in_source_row: p_value = 0.0 is not in the cited row “Treated×Post” nor its SE row
- **warn** `estimates[E1_2]` number_not_in_source_row: p_value = 0.05 is not in the cited row “Treated×Post” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: p_value = 1.0 is not in the cited row “Treated×Post” nor its SE row
- **warn** `estimates[E2_2]` number_not_in_source_row: p_value = 0.571 is not in the cited row “Treated×Post” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Log repo age” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Log active repos” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “Log cum. contributors” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[8]` exhibit_row_unreferenced: row “Pct. young repos” of Table 1 carries coefficients but no estimate cites it
- **info** `estimates[E1_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E1_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E2_1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E2_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 4 of 4
- estimands: 4 in both runs, 0 only here, 0 only in r2
- estimates: 8 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
