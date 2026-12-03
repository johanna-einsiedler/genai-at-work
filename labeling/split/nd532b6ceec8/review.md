# Split extraction, a trial — Agentic Coding, Developer Exploration, and Software Security (nd532b6ceec8)

Four passes run 2026-12-03 05:32 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 148,306 input and 110,909 output tokens, about $1.63. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Developer GitHub activity | Developers engage in open-source software development activities on GitHub, including pushing code, creating original repositories, and forking existing projects. | Matched GitHub developers | p. 14 ✓ “Developers on GitHub engage in a range of observable activities, including pushing code, opening pull requests, creating issues, commenting on discussions, creating repositories, and forking existing projects.” |
| T2 | Repository Security | Repositories created by developers are evaluated for security practices and vulnerability state using the OpenSSF Scorecard framework. | Repositories created by matched developers | p. 17 ✓ “We use the OpenSSF Scorecard framework, an automated assessment maintained by the Open” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Matched Control | Matched control developers drawn from the same calendar period, acting as the untreated counterfactual. | Matched never-treated GitHub developers | 61056 | p. 4 ✓ “yielding 61,056 treated and 61,056 control developers observed monthly from January 2025 through March 2026.” | p. 18 ✓ “each treated developer is paired, at the month before first observed use, with a control developer drawn from the same calendar period and matched on pre-treatment activity” |
| T1 | T1, T2 |  |  | Claude Code | Claude Code, an AI coding agent that accepts goal-level instructions and executes tasks end to end. | Treated GitHub developers with observed Claude Code commit-message markers. | 61056 | p. 4 ✓ “yielding 61,056 treated and 61,056 control developers observed monthly from January 2025 through March 2026.” | p. 15 ✓ “We then identify developers’ Claude Code use through commit-message markers on GitHub.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_RepoInit | Repository initiation | log-transformed count | up | performance | output_count | productivity_time | worker | The number of new repositories a developer starts in a month, combining original repositories created and repositories forked. | p. 19 ✓ “The number of new repositories the developer initiated in a developer-month, counting original repositories created plus repositories forked” |
| O_Push | Push activity | log-transformed count | up | performance | output_count | productivity_time | worker | Total number of push events the developer made in a developer-month across all repositories. | p. 19 ✓ “The total number of push events the developer made in a developer-month across all repositories, own and other namespaces” |
| O_OrigRepo | Original repositories initiated | log-transformed count | up | performance | output_count | productivity_time | worker | Repository creation events for original repositories created by the developer. | p. 19 ✓ “Repository creation events for original repositories created by the developer” |
| O_ForkRepo | Forks created | log-transformed count | up | performance | output_count | productivity_time | worker | Fork events creating a copy of an existing upstream repository. | p. 19 ✓ “Fork events in which the developer creates a copy of an existing upstream repository” |
| O_OrigPush | Original-repository pushes | log-transformed count | up | performance | output_count | productivity_time | worker | Push events to developer-created repositories with no observed fork relationship. | p. 19 ✓ “Push events to developer-created repositories with no observed fork relationship” |
| O_ForkPush | Fork-repository pushes | log-transformed count | up | performance | output_count | productivity_time | worker | Push events to developer-created repositories linked to an upstream project. | p. 19 ✓ “Push events to developer-created repositories linked to an upstream project” |
| O_DiffRepo | Exploration minus exploitation difference in repository initiation | log points | neutral | behaviour |  | task_shift | worker | The difference between the treatment effect on original repositories created and the effect on forks created. | p. 23 ✓ “The exploration-minus-exploitation coefficient difference is 0.032 log points” |
| O_DiffPush | Exploration minus exploitation difference in push activity | log points | neutral | behaviour |  | task_shift | worker | The difference between the treatment effect on original-repository pushes and the effect on fork-repository pushes. | p. 23 ✗ “The contrast is much larger for push activity: the coefficient difference is 0.502 log points” |
| O_SecPol | Security policy score | score 0 to 10 | up | performance | rating | productivity_quality | output | OpenSSF Scorecard score for whether the repository publishes a recognized security-policy file and actionable reporting content. | p. 19 ✓ “Repository-level OpenSSF Scorecard score, reported from 0 to 10, for a recognized security-policy file and actionable reporting or disclosure content” |
| O_SAST | SAST check score | score 0 to 10 | up | performance | rating | productivity_quality | output | OpenSSF Scorecard score for detectable static application security testing configuration or supported static-analysis runs. | p. 19 ✓ “Repository-level OpenSSF Scorecard score, reported from 0 to 10, for detectable static application security testing configuration or supported static-analysis runs” |
| O_Vuln | Vulnerabilities check score | score 0 to 10 | up | performance | rating | productivity_quality | output | OpenSSF Scorecard score for known open or unpatched vulnerabilities in the repository or its dependencies. | p. 19 ✓ “Repository-level OpenSSF Scorecard score, reported from 0 to 10, for known open or unpatched vulnerabilities in the repository or its dependencies using OSV.dev” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_Full_null | T1 | T1 vs C | O_RepoInit | full sample |  | ai_vs_no_ai |  | Table 4 | In T_Activity, T_Claude versus C on Repository initiation, for full sample | p. 22 ✓ “agentic coding increases repository initiation by 7.4%” |
| E_O1_Full_months | T1 | T1 vs C | O_RepoInit | full sample | Months from treatment | ai_vs_no_ai |  | Figure 1, Figure B1 | In T_Activity, T_Claude versus C on Repository initiation, for full sample, at Months from treatment | p. 22 ✓ “the effect on repository initiation is front-loaded, spiking at treatment onset” |
| E_O1_Nov_null | T1 | T1 vs C | O_RepoInit | Novice |  | ai_vs_no_ai |  | Table 7 | In T_Activity, T_Claude versus C on Repository initiation, for Novice | p. 28 ✓ “Novice developers’ repository initiation rises by 11.1% after treatment” |
| E_O1_Exp_null | T1 | T1 vs C | O_RepoInit | Experienced |  | ai_vs_no_ai |  | Table 7 | In T_Activity, T_Claude versus C on Repository initiation, for Experienced | p. 28 ✓ “compared with 4.0% for experienced developers” |
| E_O1_NovExp_null | T1 | T1 vs C | O_RepoInit | Novice vs Experienced |  | interaction |  | Table 7 | In T_Activity, T_Claude versus C on Repository initiation, for Novice vs Experienced | p. 30 ✓ “contrasts are 0.066 log points for repository initiation” |
| E_O1_Nov_months | T1 | T1 vs C | O_RepoInit | Novice | Months from treatment | ai_vs_no_ai |  | Figure 4 | In T_Activity, T_Claude versus C on Repository initiation, for Novice, at Months from treatment | p. 31 ✓ “Figure 4 contrasts novice developers and experienced developers in their responses to agentic coding” |
| E_O1_Exp_months | T1 | T1 vs C | O_RepoInit | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 4 | In T_Activity, T_Claude versus C on Repository initiation, for Experienced, at Months from treatment | p. 31 ✓ “novice developers have significantly larger post-treatment increases in both repository initiation and push activity.” |
| E_O2_Full_null | T1 | T1 vs C | O_Push | full sample |  | ai_vs_no_ai |  | Table 4 | In T_Activity, T_Claude versus C on Push activity, for full sample | p. 22 ✓ “and push activity by 93.1%” |
| E_O2_Full_months | T1 | T1 vs C | O_Push | full sample | Months from treatment | ai_vs_no_ai |  | Figure 1, Figure B1 | In T_Activity, T_Claude versus C on Push activity, for full sample, at Months from treatment | p. 22 ✓ “the estimated effect on push activity rises sharply and then settles at a stable positive level” |
| E_O2_Nov_null | T1 | T1 vs C | O_Push | Novice |  | ai_vs_no_ai |  | Table 7 | In T_Activity, T_Claude versus C on Push activity, for Novice | p. 28 ✓ “novice developers’ push activity rises by 120.1%” |
| E_O2_Exp_null | T1 | T1 vs C | O_Push | Experienced |  | ai_vs_no_ai |  | Table 7 | In T_Activity, T_Claude versus C on Push activity, for Experienced | p. 28 ✓ “compared with 70.7% for experienced developers” |
| E_O2_NovExp_null | T1 | T1 vs C | O_Push | Novice vs Experienced |  | interaction |  | Table 7 | In T_Activity, T_Claude versus C on Push activity, for Novice vs Experienced | p. 28 ✓ “and 0.254 log points for push activity” |
| E_O2_Nov_months | T1 | T1 vs C | O_Push | Novice | Months from treatment | ai_vs_no_ai |  | Figure 4 | In T_Activity, T_Claude versus C on Push activity, for Novice, at Months from treatment | p. 33 ✓ “Figure 4: Dynamic Heterogeneous Effects on Overall Developer Activity by Developer Experience” |
| E_O2_Exp_months | T1 | T1 vs C | O_Push | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 4 | In T_Activity, T_Claude versus C on Push activity, for Experienced, at Months from treatment | p. 33 ✗ “Event-study plots for repository initiation and push activity by novice and experienced developers.” |
| E_O3_Full_null | T1 | T1 vs C | O_OrigRepo | full sample |  | ai_vs_no_ai |  | Table 5 | In T_Activity, T_Claude versus C on Original repositories initiated, for full sample | p. 23 ✓ “agentic coding increases original-repository creation by 5.3%” |
| E_O3_Full_months | T1 | T1 vs C | O_OrigRepo | full sample | Months from treatment | ai_vs_no_ai |  | Figure 2, Figure B2 | In T_Activity, T_Claude versus C on Original repositories initiated, for full sample, at Months from treatment | p. 24 ✓ “original-repository creation and original-repository pushes rise more than the corresponding fork outcomes.” |
| E_O3_Nov_null | T1 | T1 vs C | O_OrigRepo | Novice |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Original repositories initiated, for Novice | p. 29 ✓ “original-repository creation increases by 8.8% for novice developers” |
| E_O3_Exp_null | T1 | T1 vs C | O_OrigRepo | Experienced |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Original repositories initiated, for Experienced | p. 29 ✓ “and by 2.2% for experienced developers” |
| E_O3_NovExp_null | T1 | T1 vs C | O_OrigRepo | Novice vs Experienced |  | interaction |  | Table 8 | In T_Activity, T_Claude versus C on Original repositories initiated, for Novice vs Experienced | p. 29 ✓ “The novice-experienced contrast is 0.062 log points for original-repository creation” |
| E_O3_Nov_months | T1 | T1 vs C | O_OrigRepo | Novice | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Original repositories initiated, for Novice, at Months from treatment | p. 31 ✓ “Figure 5 also reports both the repository-initiation and push-activity comparisons.” |
| E_O3_Exp_months | T1 | T1 vs C | O_OrigRepo | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Original repositories initiated, for Experienced, at Months from treatment | p. 31 ✓ “The event-study path for repository-initiation in comparison to push-activities (particularly for experienced developers) should be read as a flow response.” |
| E_O4_Full_null | T1 | T1 vs C | O_ForkRepo | full sample |  | ai_vs_no_ai |  | Table 5 | In T_Activity, T_Claude versus C on Forks created, for full sample | p. 23 ✓ “while fork creation rises by 2.0%” |
| E_O4_Full_months | T1 | T1 vs C | O_ForkRepo | full sample | Months from treatment | ai_vs_no_ai |  | Figure 2, Figure B2 | In T_Activity, T_Claude versus C on Forks created, for full sample, at Months from treatment | p. 24 ✓ “Figure 2: Dynamic Effects of Agentic Coding on Developer Exploration vs. Exploitation” |
| E_O4_Nov_null | T1 | T1 vs C | O_ForkRepo | Novice |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Forks created, for Novice | p. 29 ✓ “Novice 0.084*** 0.026***” |
| E_O4_Exp_null | T1 | T1 vs C | O_ForkRepo | Experienced |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Forks created, for Experienced | p. 29 ✓ “Experienced 0.022*** 0.015***” |
| E_O4_NovExp_null | T1 | T1 vs C | O_ForkRepo | Novice vs Experienced |  | interaction |  | Table 8 | In T_Activity, T_Claude versus C on Forks created, for Novice vs Experienced | p. 29 ✓ “For fork creation, the corresponding contrast is 0.011 log points” |
| E_O4_Nov_months | T1 | T1 vs C | O_ForkRepo | Novice | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Forks created, for Novice, at Months from treatment | p. 31 ✓ “Original-repository initiation is front-loaded around treatment onset” |
| E_O4_Exp_months | T1 | T1 vs C | O_ForkRepo | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Forks created, for Experienced, at Months from treatment | p. 31 ✓ “while original-repository push activity remains positive afterward.” |
| E_O5_Full_null | T1 | T1 vs C | O_OrigPush | full sample |  | ai_vs_no_ai |  | Table 5 | In T_Activity, T_Claude versus C on Original-repository pushes, for full sample | p. 23 ✓ “original-repository pushes increase by 72.6%” |
| E_O5_Full_months | T1 | T1 vs C | O_OrigPush | full sample | Months from treatment | ai_vs_no_ai |  | Figure 2, Figure B2 | In T_Activity, T_Claude versus C on Original-repository pushes, for full sample, at Months from treatment | p. 24 ✓ “The effect on original-repository pushes rises sharply at treatment onset” |
| E_O5_Nov_null | T1 | T1 vs C | O_OrigPush | Novice |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Original-repository pushes, for Novice | p. 29 ✓ “original-repository pushes increase by 93.3% for novice developers” |
| E_O5_Exp_null | T1 | T1 vs C | O_OrigPush | Experienced |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Original-repository pushes, for Experienced | p. 29 ✓ “and by 54.8% for experienced developers” |
| E_O5_NovExp_null | T1 | T1 vs C | O_OrigPush | Novice vs Experienced |  | interaction |  | Table 8 | In T_Activity, T_Claude versus C on Original-repository pushes, for Novice vs Experienced | p. 29 ✓ “The novice-experienced contrast is 0.222 log points for original-repository pushes” |
| E_O5_Nov_months | T1 | T1 vs C | O_OrigPush | Novice | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Original-repository pushes, for Novice, at Months from treatment | p. 33 ✓ “Figure 5: Dynamic Heterogeneous Effects on Exploration vs. Exploitation by Developer Experience” |
| E_O5_Exp_months | T1 | T1 vs C | O_OrigPush | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Original-repository pushes, for Experienced, at Months from treatment | p. 33 ✗ “Event-study plots for exploration and exploitation by developer experience.” |
| E_O6_Full_null | T1 | T1 vs C | O_ForkPush | full sample |  | ai_vs_no_ai |  | Table 5 | In T_Activity, T_Claude versus C on Fork-repository pushes, for full sample | p. 23 ✓ “whereas fork-repository pushes rise by 4.5%” |
| E_O6_Full_months | T1 | T1 vs C | O_ForkPush | full sample | Months from treatment | ai_vs_no_ai |  | Figure 2, Figure B2 | In T_Activity, T_Claude versus C on Fork-repository pushes, for full sample, at Months from treatment | p. 24 ✓ “agentic coding mainly expands self-initiated project work rather than activity in forks” |
| E_O6_Nov_null | T1 | T1 vs C | O_ForkPush | Novice |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Fork-repository pushes, for Novice | p. 29 ✓ “Developer-month push activity Novice 0.659*** 0.051***” |
| E_O6_Exp_null | T1 | T1 vs C | O_ForkPush | Experienced |  | ai_vs_no_ai |  | Table 8 | In T_Activity, T_Claude versus C on Fork-repository pushes, for Experienced | p. 25 ✓ “Developer-month push activity Exploration0.052” |
| E_O6_NovExp_null | T1 | T1 vs C | O_ForkPush | Novice vs Experienced |  | interaction |  | Table 8 | In T_Activity, T_Claude versus C on Fork-repository pushes, for Novice vs Experienced | p. 29 ✓ “For fork-repository pushes, the corresponding contrast is 0.012 log points” |
| E_O6_Nov_months | T1 | T1 vs C | O_ForkPush | Novice | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Fork-repository pushes, for Novice, at Months from treatment | p. 33 ✓ “Novice vs. Experienced: Developer-Month Push Activity” |
| E_O6_Exp_months | T1 | T1 vs C | O_ForkPush | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 5 | In T_Activity, T_Claude versus C on Fork-repository pushes, for Experienced, at Months from treatment | p. 32 ✓ “Novice: exploitation” |
| E_O7_Full_null | T1 | T1 vs C | O_DiffRepo | full sample |  | ai_vs_no_ai |  | Table 5 | In T_Activity, T_Claude versus C on Exploration minus exploitation difference in repository initiation, for full sample | p. 23 ✓ “The exploration-minus-exploitation coefficient difference is 0.032 log points” |
| E_O8_Full_null | T1 | T1 vs C | O_DiffPush | full sample |  | ai_vs_no_ai |  | Table 5 | In T_Activity, T_Claude versus C on Exploration minus exploitation difference in push activity, for full sample | p. 23 ✗ “The contrast is much larger for push activity: the coefficient difference is 0.502 log points” |
| E_O9_Full_null | T2 | T1 vs C | O_SecPol | full sample |  | ai_vs_no_ai |  | Table 6 | In T_Security, T_Claude versus C on Security policy score, for full sample | p. 26 ✓ “The security-policy score rises by 0.042 points” |
| E_O9_Full_months | T2 | T1 vs C | O_SecPol | full sample | Months from treatment | ai_vs_no_ai |  | Figure 3, Figure B3 | In T_Security, T_Claude versus C on Security policy score, for full sample, at Months from treatment | p. 26 ✓ “the two security-practice measures, security policy and static analysis, move upward after treatment onset.” |
| E_O9_Nov_null | T2 | T1 vs C | O_SecPol | Novice |  | ai_vs_no_ai |  | Table 9 | In T_Security, T_Claude versus C on Security policy score, for Novice | p. 30 ✓ “For novice developers, the security-policy score rises by 0.056 points” |
| E_O9_Exp_null | T2 | T1 vs C | O_SecPol | Experienced |  | ai_vs_no_ai |  | Table 9 | In T_Security, T_Claude versus C on Security policy score, for Experienced | p. 30 ✓ “For experienced developers, the corresponding estimates are 0.031 and 0.057 points.” |
| E_O9_NovExp_null | T2 | T1 vs C | O_SecPol | Novice vs Experienced |  | interaction |  | Table 9 | In T_Security, T_Claude versus C on Security policy score, for Novice vs Experienced | p. 30 ✓ “The novice-experienced differences in these two practice measures are small and statistically insignificant.” |
| E_O9_Nov_months | T2 | T1 vs C | O_SecPol | Novice | Months from treatment | ai_vs_no_ai |  | Figure 6 | In T_Security, T_Claude versus C on Security policy score, for Novice, at Months from treatment | p. 31 ✓ “The security outcome plots show similar positive security practice effects for novice and experienced developers” |
| E_O9_Exp_months | T2 | T1 vs C | O_SecPol | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 6 | In T_Security, T_Claude versus C on Security policy score, for Experienced, at Months from treatment | p. 34 ✓ “Figure 6: Dynamic Heterogeneous Effects on Security Practice and Security State by Developer Experience” |
| E_O10_Full_null | T2 | T1 vs C | O_SAST | full sample |  | ai_vs_no_ai |  | Table 6 | In T_Security, T_Claude versus C on SAST check score, for full sample | p. 27 ✓ “and the SAST score rises by 0.057 points” |
| E_O10_Full_months | T2 | T1 vs C | O_SAST | full sample | Months from treatment | ai_vs_no_ai |  | Figure 3, Figure B3 | In T_Security, T_Claude versus C on SAST check score, for full sample, at Months from treatment | p. 26 ✓ “Panels (a) and (b) show that the two security-practice measures, security policy and static analysis, move upward” |
| E_O10_Nov_null | T2 | T1 vs C | O_SAST | Novice |  | ai_vs_no_ai |  | Table 9 | In T_Security, T_Claude versus C on SAST check score, for Novice | p. 30 ✓ “and the SAST score rises by 0.055 points.” |
| E_O10_Exp_null | T2 | T1 vs C | O_SAST | Experienced |  | ai_vs_no_ai |  | Table 9 | In T_Security, T_Claude versus C on SAST check score, for Experienced | p. 30 ✓ “Experienced 0.031** 0.057***” |
| E_O10_NovExp_null | T2 | T1 vs C | O_SAST | Novice vs Experienced |  | interaction |  | Table 9 | In T_Security, T_Claude versus C on SAST check score, for Novice vs Experienced | p. 30 ✓ “∆ bβN−E 0.025 -0.002” |
| E_O10_Nov_months | T2 | T1 vs C | O_SAST | Novice | Months from treatment | ai_vs_no_ai |  | Figure 6 | In T_Security, T_Claude versus C on SAST check score, for Novice, at Months from treatment | p. 34 ✗ “Event-study plots for security practice and security state outcomes by novice vs. experienced developers.” |
| E_O10_Exp_months | T2 | T1 vs C | O_SAST | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 6 | In T_Security, T_Claude versus C on SAST check score, for Experienced, at Months from treatment | p. 34 ✓ “Novice vs. Experienced: SAST check” |
| E_O11_Full_null | T2 | T1 vs C | O_Vuln | full sample |  | ai_vs_no_ai |  | Table 6 | In T_Security, T_Claude versus C on Vulnerabilities check score, for full sample | p. 27 ✓ “Its score falls by 0.620 points” |
| E_O11_Full_months | T2 | T1 vs C | O_Vuln | full sample | Months from treatment | ai_vs_no_ai |  | Figure 3, Figure B3 | In T_Security, T_Claude versus C on Vulnerabilities check score, for full sample, at Months from treatment | p. 26 ✓ “Panel (c) shows that the vulnerability-check score moves downward.” |
| E_O11_Nov_null | T2 | T1 vs C | O_Vuln | Novice |  | ai_vs_no_ai |  | Table 9 | In T_Security, T_Claude versus C on Vulnerabilities check score, for Novice | p. 30 ✓ “Repositories created after novice developers begin using Claude Code have a 0.971-point lower vulnerability-check score” |
| E_O11_Exp_null | T2 | T1 vs C | O_Vuln | Experienced |  | ai_vs_no_ai |  | Table 9 | In T_Security, T_Claude versus C on Vulnerabilities check score, for Experienced | p. 30 ✓ “compared with a 0.392-point lower score for experienced developers.” |
| E_O11_NovExp_null | T2 | T1 vs C | O_Vuln | Novice vs Experienced |  | interaction |  | Table 9 | In T_Security, T_Claude versus C on Vulnerabilities check score, for Novice vs Experienced | p. 30 ✓ “The novice-experienced difference is -0.579 points” |
| E_O11_Nov_months | T2 | T1 vs C | O_Vuln | Novice | Months from treatment | ai_vs_no_ai |  | Figure 6 | In T_Security, T_Claude versus C on Vulnerabilities check score, for Novice, at Months from treatment | p. 31 ✓ “but a significantly larger decline in security state for novice developers, based on vulnerability checks.” |
| E_O11_Exp_months | T2 | T1 vs C | O_Vuln | Experienced | Months from treatment | ai_vs_no_ai |  | Figure 6 | In T_Security, T_Claude versus C on Vulnerabilities check score, for Experienced, at Months from treatment | p. 34 ✓ “Novice vs. Experienced: Vulnerabilities check” |

## b. The exhibits as printed

### Table 1 (p. 16) — Table 1: Measurement of Exploration and Exploitation

Cells found on the page: 0/0 (empty).

| Empirical comparison | Exploration: original-project work | Exploitation: fork-based work |
|---|---|---|
| Repository initiation | Original repositories created by the developer | Forks created by the developer from existing upstream repositories |
| Developer-month push activity | Pushes to developer-created original repositories | Pushes to developer-created forks |

*Notes:* Notes: Original repositories are developer-created repositories with no observed fork relationship. Forked repositories are developer-created copies that remain linked to upstream projects. Repository initiation is measured from GitHub repository-creation and fork records. Developer-month push activity is measured from push records linked to each repository’s fork status.

### Table 2 (p. 19) — Table 2: Variable Descriptions

Cells found on the page: 5/5 (table_cells).

| Variable | Description |
|---|---|
| Overall activity outcomes |  |
| Repository initiation | The number of new repositories the developer initiated in a developer-month, counting original repositories created plus repositories forked (log-transformed as log(1 + x)) |
| Push activity | The total number of push events the developer made in a developer-month across all repositories, own and other namespaces (log-transformed as log(1 + x)) |
| Exploration and exploitation outcomes |  |
| Original repositories initiated | Repository creation events for original repositories created by the developer |
| Forks created | Fork events in which the developer creates a copy of an existing upstream repository |
| Original-repository pushes | Push events to developer-created repositories with no observed fork relationship |
| Fork-repository pushes | Push events to developer-created repositories linked to an upstream project |
| Repository-level Scorecard outcomes |  |
| Security policy | Repository-level OpenSSF Scorecard score, reported from 0 to 10, for a recognized security-policy file and actionable reporting or disclosure content; higher means stronger measured security practice |
| SAST check | Repository-level OpenSSF Scorecard score, reported from 0 to 10, for detectable static application security testing configuration or supported static-analysis runs, such as repository workflows or recognized code-scanning checks; higher means stronger measured security practice |
| Vulnerabilities check | Repository-level OpenSSF Scorecard score, reported from 0 to 10, for known open or unpatched vulnerabilities in the repository or its dependencies using OSV.dev; higher means better security state and fewer observed unpatched vulnerabilities |

### Table 3 (p. 20) — Table 3: Summary Statistics

Cells found on the page: 45/45 (table_cells).

| Variable | Obs. | Mean | SD | Min | Max |
|---|---|---|---|---|---|
| Overall activity outcomes |  |  |  |  |  |
| Repository initiation | 1 831 680 | 0.212 | 0.471 | 0.000 | 7.486 |
| Push activity | 1 831 680 | 1.133 | 1.449 | 0.000 | 12.688 |
| Exploration and exploitation outcomes |  |  |  |  |  |
| Original repositories initiated | 1 831 680 | 0.138 | 0.374 | 0.000 | 7.480 |
| Forks created | 1 831 680 | 0.087 | 0.313 | 0.000 | 7.217 |
| Original-repository pushes | 1 831 680 | 0.804 | 1.262 | 0.000 | 10.746 |
| Fork-repository pushes | 1 831 680 | 0.156 | 0.583 | 0.000 | 8.183 |
| Developer-month repository-security outcomes |  |  |  |  |  |
| Security policy | 195 969 | 0.097 | 0.886 | 0.000 | 10.000 |
| SAST check | 195 969 | 0.076 | 0.788 | 0.000 | 10.000 |
| Vulnerabilities check | 194 562 | 7.361 | 4.068 | 0.000 | 10.000 |

*Notes:* Notes: Monthly developer-activity variables are measured in the matched Claude Code sample over the January 2025 through March 2026 study window, with 1,831,680 observations. Security variables are collapsed to developer-by-creation-month cells, each the mean OpenSSF Scorecard score across the repositories a developer created that month, over scanned repositories only; observations are developer-month cells and counts vary because checks are defined only when the corresponding scan or check is available. All count outcomes are transformed as log(1 + x), so a coefficient of bβ corresponds to a (exp(bβ) − 1) × 100% proportional change in the underlying count.

### Table 4 (p. 23) — Table 4: The Effects of Agentic Coding on Overall Developer Activity

Cells found on the page: 6/6 (table_cells).

| Outcome | Repository initiation | Push activity |
|---|---|---|
| Agentic Coding | 0.071*** | 0.658*** |
| Agentic Coding (SE) | (0.001) | (0.005) |
| Developer FE | Yes | Yes |
| Time FE | Yes | Yes |
| Observations | 1 831 680 | 1 831 680 |

*Notes:* Notes: Standard errors in parentheses are clustered at the developer level. Estimates are average treatment effects on the treated from matrix completion models. Outcomes are log transformed as log(1 + x). + p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 5 (p. 25) — Table 5: The Effects of Agentic Coding on Developer Exploration vs. Exploitation

Cells found on the page: 14/14 (table_cells).

|  | Repository initiation | Developer-month push activity |
|---|---|---|
| Exploration | 0.052*** | 0.546*** |
| Exploration (SE) | (0.001) | (0.004) |
| Exploitation | 0.020*** | 0.044*** |
| Exploitation (SE) | (0.001) | (0.002) |
| ∆ bβE−X | 0.032*** | 0.502*** |
| ∆ bβE−X (SE) | (0.001) | (0.004) |
| Developer FE | Yes | Yes |
| Time FE | Yes | Yes |
| Observations | 1 831 680 | 1 831 680 |

*Notes:* Notes: Standard errors in parentheses are clustered at the developer level and are shown directly below coefficient estimates. Estimates are average treatment effects on the treated from matrix completion models. Outcomes are log transformed as log(1 + x). The difference row reports exploration minus exploitation coefficients; its standard errors are computed as p SE 2 E +SE 2 X from the two reported standard errors. + p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 6 (p. 27) — Table 6: The Effects of Agentic Coding on Repository-Level Security Performance

Cells found on the page: 9/9 (table_cells).

|  | Security policy | SAST check | Vulnerabilities check |
|---|---|---|---|
| Agentic Coding | 0.042*** | 0.057*** | −0.620*** |
| Agentic Coding (SE) | (0.009) | (0.007) | (0.037) |
| Developer FE | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes |
| Observations | 195 969 | 195 969 | 194 562 |

*Notes:* Notes: Standard errors in parentheses are clustered at the developer level. Estimates are average treatment effects on the treated from an unweighted matrix-completion estimator applied to an unbalanced developer-by-creation-month panel in which each cell is the mean OpenSSF Scorecard score across the repositories a developer created that month, with developer and creation-month fixed effects. The treatment indicator turns on for developer-months in or after the developer’s first observed Claude Code month; observations are developer-by-creation-month cells. Outcomes are OpenSSF Scorecard measures on the 0 to 10 scale. Security policy and SAST are security-practice checks; vulnerabilities is a security-state check. Higher scores are better; for the vulnerabilities check, higher means fewer known unpatched vulnerable dependencies. + p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 7 (p. 29) — Table 7: Heterogeneous Effects on Overall Developer Activity

Cells found on the page: 16/16 (table_cells).

| Group | Repository initiation | Push activity |
|---|---|---|
| Novice | 0.105*** | 0.789*** |
| Novice (SE) | (0.002) | (0.006) |
| Experienced | 0.039*** | 0.535*** |
| Experienced (SE) | (0.002) | (0.007) |
| ∆ bβN−E | 0.066*** | 0.254*** |
| ∆ bβN−E (SE) | (0.003) | (0.009) |
| Developer FE | Yes | Yes |
| Time FE | Yes | Yes |
| Novice observations | 929 100 | 929 100 |
| Experienced observations | 902 580 | 902 580 |

*Notes:* Notes: Standard errors in parentheses are clustered at the developer level and are shown directly below coefficient estimates. Estimates are average treatment effects on the treated from matrix completion models. Outcomes are log transformed as log(1 + x). ∆ bβN−E reports novice minus experienced coefficient differences; its standard errors are computed as p SE 2 N +SE 2 E from the two reported standard errors. + p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 8 (p. 30) — Table 8: Heterogeneous Effects on Exploration versus Exploitation

Cells found on the page: 28/28 (table_cells).

| Margin | Group | Exploration | Exploitation |
|---|---|---|---|
| Repository initiation | Novice | 0.084*** | 0.026*** |
| Repository initiation | Novice (SE) | (0.001) | (0.001) |
| Repository initiation | Experienced | 0.022*** | 0.015*** |
| Repository initiation | Experienced (SE) | (0.002) | (0.001) |
| Repository initiation | ∆ bβN−E | 0.062*** | 0.011*** |
| Repository initiation | ∆ bβN−E (SE) | (0.002) | (0.002) |
| Developer-month push activity | Novice | 0.659*** | 0.051*** |
| Developer-month push activity | Novice (SE) | (0.005) | (0.002) |
| Developer-month push activity | Experienced | 0.437*** | 0.039*** |
| Developer-month push activity | Experienced (SE) | (0.006) | (0.003) |
| Developer-month push activity | ∆ bβN−E | 0.222*** | 0.012*** |
| Developer-month push activity | ∆ bβN−E (SE) | (0.008) | (0.003) |
|  | Developer FE | Yes | Yes |
|  | Time FE | Yes | Yes |
|  | Novice observations | 929 100 | 929 100 |
|  | Experienced observations | 902 580 | 902 580 |

*Notes:* Notes: Standard errors in parentheses are clustered at the developer level and are shown directly below coefficient estimates. Estimates are average treatment effects on the treated from matrix completion models. Outcomes are log transformed as log(1 + x). Difference rows compare subgroup coefficients within each outcome column; their standard errors are computed as p SE 2 A +SE 2 B from the two reported standard errors. + p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 9 (p. 31) — Table 9: Heterogeneous Effects on Repository-Level Scorecard Measures

Cells found on the page: 24/24 (table_cells).

|  | Security policy | SAST check | Vulnerabilities check |
|---|---|---|---|
| Novice | 0.056*** | 0.055*** | −0.971*** |
| Novice (SE) | (0.015) | (0.013) | (0.057) |
| Experienced | 0.031** | 0.057*** | −0.392*** |
| Experienced (SE) | (0.011) | (0.011) | (0.046) |
| ∆ bβN−E | 0.025 | −0.002 | −0.579*** |
| ∆ bβN−E (SE) | (0.019) | (0.017) | (0.073) |
| Developer FE | Yes | Yes | Yes |
| Time FE | Yes | Yes | Yes |
| Novice obs. | 88 049 | 88 049 | 87 451 |
| Experienced obs. | 107 920 | 107 920 | 107 111 |

*Notes:* Notes: Standard errors in parentheses are clustered at the developer level and are shown directly below coefficient estimates. Estimates are average treatment effects on the treated from an unweighted matrix-completion estimator applied to an unbalanced developer-by-creation-month panel in which each cell is the mean OpenSSF Scorecard score across the repositories a developer created that month, with developer and creation-month fixed effects. ∆bβN−E reports novice minus experienced coefficient differences; its standard errors are computed as p SE 2 N +SE 2 E from the two reported standard errors. + p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table A1 (p. 43) — Table A1: Matching Balance on Pre-treatment Covariates

Cells found on the page: 48/48 (table_cells).

| Covariate | Before Matching: Treated Mean | Before Matching: Control Mean | Before Matching: SMD | After Matching: Treated Mean | After Matching: Control Mean | After Matching: SMD |
|---|---|---|---|---|---|---|
| Pushes | 2.184 | 1.717 | 0.284 | 2.174 | 2.136 | 0.022 |
| Pull requests opened | 0.589 | 0.262 | 0.372 | 0.586 | 0.576 | 0.010 |
| Issues opened | 0.268 | 0.099 | 0.297 | 0.264 | 0.260 | 0.006 |
| Total events | 2.867 | 2.173 | 0.407 | 2.855 | 2.802 | 0.030 |
| Repositories created | 0.575 | 0.487 | 0.127 | 0.572 | 0.565 | 0.011 |
| Branches created | 1.041 | 0.695 | 0.353 | 1.035 | 1.015 | 0.018 |
| Engaged repositories | 1.490 | 1.173 | 0.332 | 1.479 | 1.458 | 0.022 |
| Forks | 0.300 | 0.132 | 0.331 | 0.292 | 0.288 | 0.007 |

*Notes:* Notes: Covariates are three-month pre-treatment rolling sums transformed as log(1 + x). SMD denotes standardized mean difference. Values below 0.1 indicate negligible imbalance by conventional guidelines. The canonical matched sample uses one-to-one Mahalanobis matching without replacement and a one-standard-deviation caliper.

### Table C1 (p. 49) — Table C1: OpenSSF Scorecard Security Outcomes Reported in the Main Text

Cells found on the page: 3/3 (table_cells).

| Outcome | Manuscript category | Interpretation |
|---|---|---|
| Security policy | Security Practice | Score reported from 0 to 10 for whether the repository publishes a recognized security-policy file and whether the file includes reporting links, free-form text, and vulnerability-disclosure content. |
| SAST check | Security Practice | Score reported from 0 to 10 for whether the repository has detectable static application security testing configuration or supported static-analysis runs, such as repository workflows or recognized code-scanning checks. |
| Vulnerabilities check | Security State | Score reported from 0 to 10 based on OSV.dev queries for known open or unpatched vulnerabilities in the repository or its dependencies. A score of 10 means the check finds no such vulnerabilities; lower scores indicate more flagged vulnerabilities. |

*Notes:* Notes: All three outcomes are OpenSSF Scorecard scores reported from 0 to 10. Security policy and SAST check are reported as security-practice measures; the vulnerabilities check is reported as a security-state measure. Higher scores indicate stronger measured security performance; for the vulnerabilities check, higher means fewer known unpatched vulnerable dependencies.

### Figure 1 (p. 24) — Figure 1: Dynamic Effects of Agentic Coding on Overall Developer Activity

Event-study estimates of the dynamic effects of agentic coding on repository initiation and push activity.

### Figure 2 (p. 26) — Figure 2: Dynamic Effects of Agentic Coding on Developer Exploration vs. Exploitation

Event-study estimates of the dynamic effects of agentic coding on exploration and exploitation outcomes for repository initiation and push activity.

### Figure 3 (p. 28) — Figure 3: Dynamic Effects of Agentic Coding on Security Practice and Security State

Event-study estimates for security practice (Security Policy, SAST) and security state (Vulnerabilities).

### Figure 4 (p. 33) — Figure 4: Dynamic Heterogeneous Effects on Overall Developer Activity by Developer Experience

Event-study plots for repository initiation and push activity by novice and experienced developers.

### Figure 5 (p. 33) — Figure 5: Dynamic Heterogeneous Effects on Exploration vs. Exploitation by Developer Experience

Event-study plots for exploration and exploitation by developer experience.

### Figure 6 (p. 34) — Figure 6: Dynamic Heterogeneous Effects on Security Practice and Security State by Developer Experience

Event-study plots for security practice and security state outcomes by novice vs. experienced developers.

### Figure A1 (p. 44) — Figure A1: Standardized Mean Differences Before and After Matching

Standardized mean differences for pre-treatment covariates before and after matching.

### Figure B1 (p. 45) — Figure B1: Pre-treatment Event-study Diagnostics for Overall Developer Activity Outcomes

Event-study plots for repository initiation and push activity showing pre-treatment trends.

### Figure B2 (p. 46) — Figure B2: Pre-treatment Event-study Diagnostics for Exploration and Exploitation Outcomes

Event-study plots for exploration and exploitation outcomes showing pre-treatment trends.

### Figure B3 (p. 47) — Figure B3: Pre-treatment Event-study Diagnostics for Repository Security Outcomes

Event-study plots for repository security outcomes showing pre-treatment trends.

### Numbers stated in the text

- p. 3 ✓ “We study this question on GitHub, the leading platform for open-source software development, with more than 180 million developers and 630 million repositories as of 2025 (GitHub, 2025a).” — Number of developers and repositories on GitHub.
- p. 4 ✓ “Because developers who begin using AI coding agents may differ systematically from those who do not, we employ rolling-entry matching: each treated developer is paired, at the month before first observed use, with a control developer drawn from the same calendar period and matched on pre-treatment activity, yielding 61,056 treated and 61,056 control developers observed monthly from January 2025 through March 2026.” — Sample size of treated and control developers.
- p. 4 ✓ “First, agentic coding expands public GitHub activity: repository initiation rises by 7.4% and push activity by 93.1%.” — Increase in repository initiation and push activity due to agentic coding.
- p. 4 ✓ “The expansion concentrates in exploration: pushes to original repositories rise by 72.6%, against 4.5% for pushes to forks, so the added production appears in self-initiated projects rather than in extensions of inherited ones.” — Percentage increase in pushes to original repositories versus forks.
- p. 4 ✓ “Second, following the repositories these developers create reveals an asymmetric security pattern: repositories created after developers take up agentic coding score higher on construction-time security practice (security policy +0.042, static analysis +0.057) but lower on security state (the vulnerabilities check, −0.620).” — Changes in security policy, static analysis, and vulnerabilities check scores.
- p. 4 ✓ “Third, both patterns are steepest for the developers furthest from the traditional production threshold: novice developers increase original-repository pushes by 93.3%, against 54.8% for experienced developers, and the decline in security state is sharpest among novice developers (−0.971, against −0.392 for experienced developers)—the same group that explored the most.” — Effect of agentic coding on original-repository pushes and security state by developer experience.
- p. 6 ✓ “In a controlled programming experiment, developers using GitHub Copilot completed an HTTP-server task 55.8% faster than those without access to the tool (Peng et al., 2023).” — Productivity gain from GitHub Copilot in prior research.
- p. 6 ✓ “Three randomized controlled trials at Microsoft, Accenture, and a Fortune 100 firm report a 26.08% increase in completed tasks among developers using a coding assistant, while a field experiment at Ant Group finds that CodeFuse use increased code output by more than 50% (Cui et al., 2025; Gambacorta et al., 2024).” — Task completion and code output increases from coding assistants in prior studies.
- p. 7 ✓ “This production system is economically consequential: the estimated demand-side value of widely used OSS reaches $8.8 trillion, and a small share of developers accounts for most of that value (Hoffmann et al., 2024).” — Estimated demand-side value of widely used open-source software.
- p. 14 ✓ “In 2025, GitHub reported more than 180 million developers and 630 million repositories, including about 395 million public and open-source repositories (GitHub, 2025a).” — Number of developers and repositories on GitHub.
- p. 14 ✓ “Consistent with its direct, repository-level participation, recent empirical evidence reports that 83.8% of pull requests generated by Claude Code across 157 OSS projects were accepted by maintainers (Watanabe et al., 2025).” — Acceptance rate of pull requests generated by Claude Code in a prior study.
- p. 16 ✓ “Novice developers are matched treated developers with pre-2025 public pushes at or below the matched-treated median of 11 pushes; experienced developers are above that median.” — Median pre-2025 public pushes used to classify novice vs. experienced developers.
- p. 18 ✓ “Because the match is one-to-one, the final matched monthly activity panel contains 61,056 treated developers and 61,056 matched control developers.” — Sample size of treated and control developers in the matched monthly activity panel.
- p. 23 ✓ “Table 4 shows that agentic coding increases repository initiation by 7.4% (bβ = 0.071, p < 0.001) and push activity by 93.1% (bβ = 0.658, p < 0.001).” — Increase in repository initiation and push activity from agentic coding.
- p. 24 ✓ “For repository initiation, agentic coding increases original-repository creation by 5.3% (bβ = 0.052, p < 0.001), while fork creation rises by 2.0% (bβ = 0.020, p < 0.001).” — Effects of agentic coding on original-repository creation and fork creation.
- p. 24 ✓ “The exploration-minus-exploitation coefficient difference is 0.032 log points (p < 0.001), corresponding to an original-to-fork growth-factor ratio of 1.03.” — Difference between original-repository creation and fork creation effects.
- p. 24 ✓ “For developer-month push activity, original-repository pushes increase by 72.6% (bβ = 0.546, p < 0.001), whereas fork-repository pushes rise by 4.5% (bβ = 0.044, p < 0.001).” — Effects of agentic coding on original-repository pushes and fork-repository pushes.
- p. 25 ✗ “The contrast is much larger for push activity: the coefficient difference is 0.502 log points (p < 0.001), corresponding to an original-to-fork growth-factor ratio of 1.65.” — Difference between original-repository pushes and fork-repository pushes effects.
- p. 31 ✓ “thesecurity-policyscorerisesby0.056pointsandtheSASTscorerisesby0.055points.Forexperienced” — Increase in security-policy and SAST scores.
- p. 27 ✓ “Its score falls by 0.620 points (bβ = −0.620, p < 0.001).” — Decrease in the vulnerabilities check score.
- p. 28 ✓ “the activity outcomes are observed for every developer in every month of the balanced panel, whereas the collapsed security panel is unbalanced, with developers contributing cells only in months in which they create at least one scanned repository ( 195,969 versus 1,831,680 developer-month cells)...” — Observation counts for the balanced activity panel versus the unbalanced security panel.
- p. 29 ✓ “Novice developers’ repository initiation rises by 11.1% after treatment (bβ = 0.105, p < 0.001), compared with 4.0% for experienced developers (bβ = 0.039, p < 0.001).” — Increase in repository initiation by developer experience.
- p. 29 ✓ “The gap is even larger for push activity: novice developers’ push activity rises by 120.1% (bβ = 0.789, p < 0.001), compared with 70.7% for experienced developers (bβ = 0.535, p < 0.001).” — Increase in push activity by developer experience.
- p. 30 ✓ “The novice-experienced contrasts are 0.066 log points for repository initiation and 0.254 log points for push activity (p < 0.001 for both), corresponding to novice-to-experienced growth-factor ratios of 1.07 and 1.29.” — Difference in repository initiation and push activity effects between novice and experienced developers.
- p. 30 ✓ “For repository initiation, original-repository creation increases by 8.8% for novice developers ( bβ = 0.084, p < 0.001) and by 2.2% for experienced developers (bβ = 0.022, p < 0.001).” — Increase in original-repository creation by developer experience.
- p. 30 ✓ “The novice-experienced contrast is 0.062 log points for original-repository creation (p < 0.001), corresponding to a novice-to-experienced growth-factor ratio of 1.06.” — Difference in original-repository creation effect between novice and experienced developers.
- p. 30 ✓ “For fork creation, the corresponding contrast is 0.011 log points (p < 0.001), with a growth-factor ratio of 1.01.” — Difference in fork creation effect between novice and experienced developers.
- p. 30 ✓ “For developer-month push activity, original-repository pushes increase by 93.3% for novice developers (bβ = 0.659, p < 0.001) and by 54.8% for experienced developers (bβ = 0.437, p < 0.001).” — Increase in original-repository pushes by developer experience.
- p. 30 ✓ “The novice-experienced contrast is 0.222 log points for original-repository pushes (p < 0.001), corresponding to a growth-factor ratio of 1.25.” — Difference in original-repository pushes effect between novice and experienced developers.
- p. 30 ✓ “For fork-repository pushes, the corresponding contrast is 0.012 log points (p < 0.001), with” — Difference in fork-repository pushes effect between novice and experienced developers.
- p. 31 ✓ “For novice developers, the security-policy score rises by 0.056 points and the SAST score rises by 0.055 points.” — Effect of agentic coding on security-policy and SAST scores for novice developers.
- p. 31 ✓ “For experienced developers, the corresponding estimates are 0.031 and 0.057 points.” — Effect of agentic coding on security-policy and SAST scores for experienced developers.
- p. 31 ✓ “Repositories created after novice developers begin using Claude Code have a 0.971-point lower vulnerability-check score, compared with a 0.392-point lower score for experienced developers.” — Decline in vulnerability-check score for novice and experienced developers.
- p. 31 ✓ “The novice-experienced difference is -0.579 points (p < 0.001).” — Difference in vulnerability-check score decline between novice and experienced developers.
- p. 35 ✓ “Our first finding is that agentic coding raises overall developer activity, increasing repository initiation by 7.4% and push activity by 93.1%.” — Increase in repository initiation and push activity.
- p. 35 ✓ “The increase in repository initiation reflects more original-repository creation, which rises by 5.3%, alongside fork creation, which rises by 2.0%; the larger increase in original repositories points to more exploration of new projects rather than existing work inherited from upstream.” — Increase in original-repository and fork creation.
- p. 35 ✓ “The same pattern appears in push activity, with the increase concentrated in exploration rather than exploitation: pushes to original repositories rise by 72.6%, compared with 4.5% for pushes to forks.” — Increase in original-repository pushes versus fork pushes.
- p. 35 ✓ “Our second finding is that the repositories developers create after treatment exhibit a divergence between security practice and security state: scores rise on the two practice-related security checks, by 0.042 points for security policy and 0.057 points for static analysis, but fall on the security vulnerabilities check by 0.620 points.” — Changes in security practice and state scores.
- p. 35 ✓ “In repository initiation, novice developers raise original-repository creation by 8.8%, compared with 2.2% for experienced developers.” — Increase in original-repository creation by developer experience.
- p. 35 ✓ “The gap is sharper in push activity: novice developers raise original-repository pushes by 93.3%, compared with 54.8% for experienced developers.” — Increase in original-repository pushes by developer experience.
- p. 35 ✓ “The security-state decline follows the same pattern: the vulnerabilities check falls by 0.971 points for novice developers, compared with 0.392 points for experienced developers.” — Decline in vulnerabilities check score by developer experience.
- p. 36 ✓ “Agentic coding moves production toward exploratory work that developers originate for themselves: pushes to original repositories rise by 72.6% against 4.5% for forks, so the added activity is not distributed evenly across a developer’s existing portfolio but concentrated in the initiation of independent projects rather than the extension of inherited ones.” — Growth in original-repository pushes compared to fork pushes.

## c. The estimates mapped to the estimands

### E_O1_Full_null — In T_Activity, T_Claude versus C on Repository initiation, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_Full_null_est1 | main | Table 4, col Repository initiation, row Agentic Coding | Matrix completion model with developer and time FE | 61056 | 0.212 | 0.471 | 61056 |  |  | 1831680 | 0.071*** | 0.071 | regression_coefficient | log points | 0.001 |  |  | *** |  | developer | p. 9 ✓ “agentic coding” | p. 23 ✓ “Table 4 shows that agentic coding increases repository initiation by 7.4% (bβ = 0.071, p < 0.001)” |

*Why E_O1_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O1_Full_months — In T_Activity, T_Claude versus C on Repository initiation, for full sample, at Months from treatment

*No estimate mapped.*

### E_O1_Nov_null — In T_Activity, T_Claude versus C on Repository initiation, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_Nov_null_est1 | main | Table 7, col Repository initiation, row Novice | Matrix completion model with developer and time FE |  | 0.212 | 0.471 |  |  |  | 929100 | 0.105*** | 0.105 | regression_coefficient | log points | 0.002 |  |  | *** |  | developer | p. 29 ✓ “Table 7 row Novice” | p. 29 ✓ “Novice developers’ repository initiation rises by 11.1% after treatment (bβ = 0.105, p < 0.001)” |

*Why E_O1_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O1_Exp_null — In T_Activity, T_Claude versus C on Repository initiation, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_Exp_null_est1 | main | Table 7, col Repository initiation, row Experienced | Matrix completion model with developer and time FE |  | 0.212 | 0.471 |  |  |  | 902580 | 0.039*** | 0.039 | regression_coefficient | log points | 0.002 |  |  | *** |  | developer | p. 29 ✓ “Table 7 row Experienced” | p. 29 ✓ “compared with 4.0% for experienced developers (bβ = 0.039, p < 0.001).” |

*Why E_O1_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O1_NovExp_null — In T_Activity, T_Claude versus C on Repository initiation, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_NovExp_null_est1 | main | Table 7, col Repository initiation, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.066*** | 0.066 | interaction | log points | 0.003 |  |  | *** |  | developer | p. 29 ✓ “Table 7 row ∆ bβN−E” | p. 30 ✓ “contrasts are 0.066 log points for repository initiation” |

*Why E_O1_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O1_Nov_months — In T_Activity, T_Claude versus C on Repository initiation, for Novice, at Months from treatment

*No estimate mapped.*

### E_O1_Exp_months — In T_Activity, T_Claude versus C on Repository initiation, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O2_Full_null — In T_Activity, T_Claude versus C on Push activity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O2_Full_null_est1 | main | Table 4, col Push activity, row Agentic Coding | Matrix completion model with developer and time FE | 61056 | 1.133 | 1.449 | 61056 |  |  | 1831680 | 0.658*** | 0.658 | regression_coefficient | log points | 0.005 |  |  | *** |  | developer | p. 9 ✓ “agentic coding” | p. 23 ✓ “and push activity by 93.1% (bβ = 0.658, p < 0.001).” |

*Why E_O2_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O2_Full_months — In T_Activity, T_Claude versus C on Push activity, for full sample, at Months from treatment

*No estimate mapped.*

### E_O2_Nov_null — In T_Activity, T_Claude versus C on Push activity, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O2_Nov_null_est1 | main | Table 7, col Push activity, row Novice | Matrix completion model with developer and time FE |  | 1.133 | 1.449 |  |  |  | 929100 | 0.789*** | 0.789 | regression_coefficient | log points | 0.006 |  |  | *** |  | developer | p. 29 ✓ “Table 7 row Novice” | p. 29 ✓ “novice developers’ push activity rises by 120.1% (bβ = 0.789, p < 0.001)” |

*Why E_O2_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O2_Exp_null — In T_Activity, T_Claude versus C on Push activity, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O2_Exp_null_est1 | main | Table 7, col Push activity, row Experienced | Matrix completion model with developer and time FE |  | 1.133 | 1.449 |  |  |  | 902580 | 0.535*** | 0.535 | regression_coefficient | log points | 0.007 |  |  | *** |  | developer | p. 29 ✓ “Table 7 row Experienced” | p. 29 ✓ “compared with 70.7% for experienced developers (bβ = 0.535, p < 0.001).” |

*Why E_O2_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O2_NovExp_null — In T_Activity, T_Claude versus C on Push activity, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O2_NovExp_null_est1 | main | Table 7, col Push activity, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.254*** | 0.254 | interaction | log points | 0.009 |  |  | *** |  | developer | p. 29 ✓ “Table 7 row ∆ bβN−E” | p. 30 ✓ “and 0.254 log points for push activity (p < 0.001 for both)” |

*Why E_O2_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O2_Nov_months — In T_Activity, T_Claude versus C on Push activity, for Novice, at Months from treatment

*No estimate mapped.*

### E_O2_Exp_months — In T_Activity, T_Claude versus C on Push activity, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O3_Full_null — In T_Activity, T_Claude versus C on Original repositories initiated, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O3_Full_null_est1 | main | Table 5, col Repository initiation, row Exploration | Matrix completion model with developer and time FE |  | 0.138 | 0.374 |  |  |  | 1831680 | 0.052*** | 0.052 | regression_coefficient | log points | 0.001 |  |  | *** |  | developer | p. 25 ✓ “Table 5 row Exploration” | p. 24 ✓ “agentic coding increases original-repository creation by 5.3% (bβ = 0.052, p < 0.001)” |

*Why E_O3_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O3_Full_months — In T_Activity, T_Claude versus C on Original repositories initiated, for full sample, at Months from treatment

*No estimate mapped.*

### E_O3_Nov_null — In T_Activity, T_Claude versus C on Original repositories initiated, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O3_Nov_null_est1 | main | Table 8, panel Repository initiation, col Exploration, row Novice | Matrix completion model with developer and time FE |  | 0.138 | 0.374 |  |  |  | 929100 | 0.084*** | 0.084 | regression_coefficient | log points | 0.001 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Novice” | p. 30 ✓ “original-repository creation increases by 8.8% for novice developers ( bβ = 0.084, p < 0.001)” |

*Why E_O3_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O3_Exp_null — In T_Activity, T_Claude versus C on Original repositories initiated, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O3_Exp_null_est1 | main | Table 8, panel Repository initiation, col Exploration, row Experienced | Matrix completion model with developer and time FE |  | 0.138 | 0.374 |  |  |  | 902580 | 0.022*** | 0.022 | regression_coefficient | log points | 0.002 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Experienced” | p. 30 ✓ “and by 2.2% for experienced developers (bβ = 0.022, p < 0.001).” |

*Why E_O3_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O3_NovExp_null — In T_Activity, T_Claude versus C on Original repositories initiated, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O3_NovExp_null_est1 | main | Table 8, panel Repository initiation, col Exploration, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.062*** | 0.062 | interaction | log points | 0.002 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row ∆ bβN−E” | p. 30 ✓ “The novice-experienced contrast is 0.062 log points for original-repository creation (p < 0.001)” |

*Why E_O3_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O3_Nov_months — In T_Activity, T_Claude versus C on Original repositories initiated, for Novice, at Months from treatment

*No estimate mapped.*

### E_O3_Exp_months — In T_Activity, T_Claude versus C on Original repositories initiated, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O4_Full_null — In T_Activity, T_Claude versus C on Forks created, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O4_Full_null_est1 | main | Table 5, col Repository initiation, row Exploitation | Matrix completion model with developer and time FE |  | 0.087 | 0.313 |  |  |  | 1831680 | 0.020*** | 0.02 | regression_coefficient | log points | 0.001 |  |  | *** |  | developer | p. 25 ✓ “Table 5 row Exploitation” | p. 24 ✓ “while fork creation rises by 2.0% (bβ = 0.020, p < 0.001).” |

*Why E_O4_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O4_Full_months — In T_Activity, T_Claude versus C on Forks created, for full sample, at Months from treatment

*No estimate mapped.*

### E_O4_Nov_null — In T_Activity, T_Claude versus C on Forks created, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O4_Nov_null_est1 | main | Table 8, panel Repository initiation, col Exploitation, row Novice | Matrix completion model with developer and time FE |  | 0.087 | 0.313 |  |  |  | 929100 | 0.026*** | 0.026 | regression_coefficient | log points | 0.001 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Novice” |  |

*Why E_O4_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O4_Exp_null — In T_Activity, T_Claude versus C on Forks created, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O4_Exp_null_est1 | main | Table 8, panel Repository initiation, col Exploitation, row Experienced | Matrix completion model with developer and time FE |  | 0.087 | 0.313 |  |  |  | 902580 | 0.015*** | 0.015 | regression_coefficient | log points | 0.001 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Experienced” |  |

*Why E_O4_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O4_NovExp_null — In T_Activity, T_Claude versus C on Forks created, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O4_NovExp_null_est1 | main | Table 8, panel Repository initiation, col Exploitation, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.011*** | 0.011 | interaction | log points | 0.002 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row ∆ bβN−E” | p. 30 ✓ “For fork creation, the corresponding contrast is 0.011 log points (p < 0.001)” |

*Why E_O4_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O4_Nov_months — In T_Activity, T_Claude versus C on Forks created, for Novice, at Months from treatment

*No estimate mapped.*

### E_O4_Exp_months — In T_Activity, T_Claude versus C on Forks created, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O5_Full_null — In T_Activity, T_Claude versus C on Original-repository pushes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O5_Full_null_est1 | main | Table 5, col Developer-month push activity, row Exploration | Matrix completion model with developer and time FE |  | 0.804 | 1.262 |  |  |  | 1831680 | 0.546*** | 0.546 | regression_coefficient | log points | 0.004 |  |  | *** |  | developer | p. 25 ✓ “Table 5 row Exploration” | p. 24 ✓ “original-repository pushes increase by 72.6% (bβ = 0.546, p < 0.001)” |

*Why E_O5_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O5_Full_months — In T_Activity, T_Claude versus C on Original-repository pushes, for full sample, at Months from treatment

*No estimate mapped.*

### E_O5_Nov_null — In T_Activity, T_Claude versus C on Original-repository pushes, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O5_Nov_null_est1 | main | Table 8, panel Developer-month push activity, col Exploration, row Novice | Matrix completion model with developer and time FE |  | 0.804 | 1.262 |  |  |  | 929100 | 0.659*** | 0.659 | regression_coefficient | log points | 0.005 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Novice” | p. 30 ✓ “original-repository pushes increase by 93.3% for novice developers (bβ = 0.659, p < 0.001)” |

*Why E_O5_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O5_Exp_null — In T_Activity, T_Claude versus C on Original-repository pushes, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O5_Exp_null_est1 | main | Table 8, panel Developer-month push activity, col Exploration, row Experienced | Matrix completion model with developer and time FE |  | 0.804 | 1.262 |  |  |  | 902580 | 0.437*** | 0.437 | regression_coefficient | log points | 0.006 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Experienced” | p. 30 ✓ “and by 54.8% for experienced developers (bβ = 0.437, p < 0.001).” |

*Why E_O5_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O5_NovExp_null — In T_Activity, T_Claude versus C on Original-repository pushes, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O5_NovExp_null_est1 | main | Table 8, panel Developer-month push activity, col Exploration, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.222*** | 0.222 | interaction | log points | 0.008 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row ∆ bβN−E” | p. 30 ✓ “The novice-experienced contrast is 0.222 log points for original-repository pushes (p < 0.001)” |

*Why E_O5_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O5_Nov_months — In T_Activity, T_Claude versus C on Original-repository pushes, for Novice, at Months from treatment

*No estimate mapped.*

### E_O5_Exp_months — In T_Activity, T_Claude versus C on Original-repository pushes, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O6_Full_null — In T_Activity, T_Claude versus C on Fork-repository pushes, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O6_Full_null_est1 | main | Table 5, col Developer-month push activity, row Exploitation | Matrix completion model with developer and time FE |  | 0.156 | 0.583 |  |  |  | 1831680 | 0.044*** | 0.044 | regression_coefficient | log points | 0.002 |  |  | *** |  | developer | p. 25 ✓ “Table 5 row Exploitation” | p. 24 ✓ “whereas fork-repository pushes rise by 4.5% (bβ = 0.044, p < 0.001).” |

*Why E_O6_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O6_Full_months — In T_Activity, T_Claude versus C on Fork-repository pushes, for full sample, at Months from treatment

*No estimate mapped.*

### E_O6_Nov_null — In T_Activity, T_Claude versus C on Fork-repository pushes, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O6_Nov_null_est1 | main | Table 8, panel Developer-month push activity, col Exploitation, row Novice | Matrix completion model with developer and time FE |  | 0.156 | 0.583 |  |  |  | 929100 | 0.051*** | 0.051 | regression_coefficient | log points | 0.002 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Novice” |  |

*Why E_O6_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O6_Exp_null — In T_Activity, T_Claude versus C on Fork-repository pushes, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O6_Exp_null_est1 | main | Table 8, panel Developer-month push activity, col Exploitation, row Experienced | Matrix completion model with developer and time FE |  | 0.156 | 0.583 |  |  |  | 902580 | 0.039*** | 0.039 | regression_coefficient | log points | 0.003 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row Experienced” |  |

*Why E_O6_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O6_NovExp_null — In T_Activity, T_Claude versus C on Fork-repository pushes, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O6_NovExp_null_est1 | main | Table 8, panel Developer-month push activity, col Exploitation, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.012*** | 0.012 | interaction | log points | 0.003 |  |  | *** |  | developer | p. 30 ✓ “Table 8 row ∆ bβN−E” | p. 30 ✓ “For fork-repository pushes, the corresponding contrast is 0.012 log points (p < 0.001)” |

*Why E_O6_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O6_Nov_months — In T_Activity, T_Claude versus C on Fork-repository pushes, for Novice, at Months from treatment

*No estimate mapped.*

### E_O6_Exp_months — In T_Activity, T_Claude versus C on Fork-repository pushes, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O7_Full_null — In T_Activity, T_Claude versus C on Exploration minus exploitation difference in repository initiation, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O7_Full_null_est1 | main | Table 5, col Repository initiation, row ∆ bβE−X | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.032*** | 0.032 | interaction | log points | 0.001 |  |  | *** |  | developer | p. 25 ✓ “Table 5 row ∆ bβE−X” | p. 24 ✓ “The exploration-minus-exploitation coefficient difference is 0.032 log points (p < 0.001)” |

*Why E_O7_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for this outcome difference.

### E_O8_Full_null — In T_Activity, T_Claude versus C on Exploration minus exploitation difference in push activity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O8_Full_null_est1 | main | Table 5, col Developer-month push activity, row ∆ bβE−X | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.502*** | 0.502 | interaction | log points | 0.004 |  |  | *** |  | developer | p. 25 ✓ “Table 5 row ∆ bβE−X” | p. 25 ✓ “difference is 0.502 log points (p < 0.001” |

*Why E_O8_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for this outcome difference.

### E_O9_Full_null — In T_Security, T_Claude versus C on Security policy score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_Full_null_est1 | main | Table 6, col Security policy, row Agentic Coding | Matrix completion model with developer and time FE |  | 0.097 | 0.886 |  |  |  | 195969 | 0.042*** | 0.042 | regression_coefficient | points | 0.009 |  |  | *** |  | developer | p. 9 ✓ “agentic coding” | p. 35 ✓ “scores rise on the two practice-related security checks, by 0.042 points for security policy” |

*Why E_O9_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O9_Full_months — In T_Security, T_Claude versus C on Security policy score, for full sample, at Months from treatment

*No estimate mapped.*

### E_O9_Nov_null — In T_Security, T_Claude versus C on Security policy score, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_Nov_null_est1 | main | Table 9, col Security policy, row Novice | Matrix completion model with developer and time FE |  | 0.097 | 0.886 |  |  |  | 88049 | 0.056*** | 0.056 | regression_coefficient | points | 0.015 |  |  | *** |  | developer | p. 31 ✓ “Table 9 row Novice” | p. 31 ✓ “For novice developers, the security-policy score rises by 0.056 points” |

*Why E_O9_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O9_Exp_null — In T_Security, T_Claude versus C on Security policy score, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_Exp_null_est1 | main | Table 9, col Security policy, row Experienced | Matrix completion model with developer and time FE |  | 0.097 | 0.886 |  |  |  | 107920 | 0.031** | 0.031 | regression_coefficient | points | 0.011 |  |  | ** |  | developer | p. 31 ✓ “Table 9 row Experienced” | p. 31 ✓ “For experienced developers, the corresponding estimates are 0.031” |

*Why E_O9_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O9_NovExp_null — In T_Security, T_Claude versus C on Security policy score, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_NovExp_null_est1 | main | Table 9, col Security policy, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | 0.025 | 0.025 | interaction | points | 0.019 |  |  |  |  | developer | p. 31 ✓ “Table 9 row ∆ bβN−E” |  |

*Why E_O9_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O9_Nov_months — In T_Security, T_Claude versus C on Security policy score, for Novice, at Months from treatment

*No estimate mapped.*

### E_O9_Exp_months — In T_Security, T_Claude versus C on Security policy score, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O10_Full_null — In T_Security, T_Claude versus C on SAST check score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O10_Full_null_est1 | main | Table 6, col SAST check, row Agentic Coding | Matrix completion model with developer and time FE |  | 0.076 | 0.788 |  |  |  | 195969 | 0.057*** | 0.057 | regression_coefficient | points | 0.007 |  |  | *** |  | developer | p. 9 ✓ “agentic coding” | p. 35 ✓ “and 0.057 points for static analysis” |

*Why E_O10_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O10_Full_months — In T_Security, T_Claude versus C on SAST check score, for full sample, at Months from treatment

*No estimate mapped.*

### E_O10_Nov_null — In T_Security, T_Claude versus C on SAST check score, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O10_Nov_null_est1 | main | Table 9, col SAST check, row Novice | Matrix completion model with developer and time FE |  | 0.076 | 0.788 |  |  |  | 88049 | 0.055*** | 0.055 | regression_coefficient | points | 0.013 |  |  | *** |  | developer | p. 31 ✓ “Table 9 row Novice” | p. 31 ✓ “and the SAST score rises by 0.055 points.” |

*Why E_O10_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O10_Exp_null — In T_Security, T_Claude versus C on SAST check score, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O10_Exp_null_est1 | main | Table 9, col SAST check, row Experienced | Matrix completion model with developer and time FE |  | 0.076 | 0.788 |  |  |  | 107920 | 0.057*** | 0.057 | regression_coefficient | points | 0.011 |  |  | *** |  | developer | p. 31 ✓ “Table 9 row Experienced” | p. 31 ✓ “and 0.057 points.” |

*Why E_O10_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O10_NovExp_null — In T_Security, T_Claude versus C on SAST check score, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O10_NovExp_null_est1 | main | Table 9, col SAST check, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | −0.002 | -0.002 | interaction | points | 0.017 |  |  |  |  | developer | p. 31 ✓ “Table 9 row ∆ bβN−E” |  |

*Why E_O10_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O10_Nov_months — In T_Security, T_Claude versus C on SAST check score, for Novice, at Months from treatment

*No estimate mapped.*

### E_O10_Exp_months — In T_Security, T_Claude versus C on SAST check score, for Experienced, at Months from treatment

*No estimate mapped.*

### E_O11_Full_null — In T_Security, T_Claude versus C on Vulnerabilities check score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O11_Full_null_est1 | main | Table 6, col Vulnerabilities check, row Agentic Coding | Matrix completion model with developer and time FE |  | 7.361 | 4.068 |  |  |  | 194562 | −0.620*** | -0.62 | regression_coefficient | points | 0.037 |  |  | *** |  | developer | p. 9 ✓ “agentic coding” | p. 27 ✓ “Its score falls by 0.620 points (bβ = −0.620, p < 0.001).” |

*Why E_O11_Full_null_est1 is the main estimate:* Main text table providing the primary estimate for the full sample.

### E_O11_Full_months — In T_Security, T_Claude versus C on Vulnerabilities check score, for full sample, at Months from treatment

*No estimate mapped.*

### E_O11_Nov_null — In T_Security, T_Claude versus C on Vulnerabilities check score, for Novice

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O11_Nov_null_est1 | main | Table 9, col Vulnerabilities check, row Novice | Matrix completion model with developer and time FE |  | 7.361 | 4.068 |  |  |  | 87451 | −0.971*** | -0.971 | regression_coefficient | points | 0.057 |  |  | *** |  | developer | p. 31 ✓ “Table 9 row Novice” | p. 31 ✓ “Repositories created after novice developers begin using Claude Code have a 0.971-point lower vulnerability-check score” |

*Why E_O11_Nov_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O11_Exp_null — In T_Security, T_Claude versus C on Vulnerabilities check score, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O11_Exp_null_est1 | main | Table 9, col Vulnerabilities check, row Experienced | Matrix completion model with developer and time FE |  | 7.361 | 4.068 |  |  |  | 107111 | −0.392*** | -0.392 | regression_coefficient | points | 0.046 |  |  | *** |  | developer | p. 31 ✓ “Table 9 row Experienced” | p. 31 ✓ “compared with a 0.392-point lower score for experienced developers.” |

*Why E_O11_Exp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup.

### E_O11_NovExp_null — In T_Security, T_Claude versus C on Vulnerabilities check score, for Novice vs Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O11_NovExp_null_est1 | main | Table 9, col Vulnerabilities check, row ∆ bβN−E | Matrix completion model with developer and time FE |  |  |  |  |  |  |  | −0.579*** | -0.579 | interaction | points | 0.073 |  |  | *** |  | developer | p. 31 ✓ “Table 9 row ∆ bβN−E” | p. 31 ✓ “The novice-experienced difference is -0.579 points (p < 0.001).” |

*Why E_O11_NovExp_null_est1 is the main estimate:* Main text table providing the primary estimate for the subgroup difference.

### E_O11_Nov_months — In T_Security, T_Claude versus C on Vulnerabilities check score, for Novice, at Months from treatment

*No estimate mapped.*

### E_O11_Exp_months — In T_Security, T_Claude versus C on Vulnerabilities check score, for Experienced, at Months from treatment

*No estimate mapped.*

### Estimands without a number

- E_O1_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O1_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O1_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O2_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O2_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O2_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O3_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O3_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O3_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O4_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O4_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O4_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O5_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O5_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O5_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O6_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O6_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O6_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O9_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O9_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O9_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O10_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O10_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O10_Exp_months: Event-study figures plot point estimates without printing the numeric values
- E_O11_Full_months: Event-study figures plot point estimates without printing the numeric values
- E_O11_Nov_months: Event-study figures plot point estimates without printing the numeric values
- E_O11_Exp_months: Event-study figures plot point estimates without printing the numeric values

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "observational" (p. 4 ✓) |
| identification_strategy | "matching" (p. 18 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["online_platform_data"] (p. 16 ✓) |
| period_start_year | 2025 (p. 16 ✓) |
| period_start_month | 1 |
| period_end_year | 2026 (p. 16 ✓) |
| period_end_month | 3 |
| sample_size | 122112 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Developer GitHub activity" |
| task_label | "programming" (p. 15 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "The activity is evaluated longitudinally over a developer-month observational panel." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Matched Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 18 ✓) |
| sample_population | "matched control developers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | 61056 (p. 4 ✓) |
| arm_description | "Matched control developers drawn from the same calendar period, acting as the untreated counterfactual." (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Claude Code" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "treated developers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | 61056 (p. 4 ✓) |
| arm_description | "Claude Code, an AI coding agent that accepts goal-level instructions and executes tasks end to end." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 15 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 2 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | true (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Repository Security Evaluation" |
| task_label | "programming" (p. 3 ✓) |
| soc_major_group | "15" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "Task evaluates the security states and policies of repositories created by the tracked developers." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Matched Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 18 ✓) |
| sample_population | "matched control developers" (p. 20 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 20 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | 61056 (p. 4 ✓) |
| arm_description | "Matched control developers drawn from the same calendar period, acting as the untreated counterfactual." (p. 18 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Claude Code" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "treated developers" (p. 25 ✓) |
| sample_population_type | "professionals_in_domain" (p. 15 ✓) |
| sample_expertise | "expert" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | 61056 (p. 4 ✓) |
| arm_description | "Claude Code, an AI coding agent that accepts goal-level instructions and executes tasks end to end." (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Claude Code" (p. 15 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 2 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | true (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 76 result row(s) (38 reference-arm rows, 76 marked main). Quotes found: 183/183.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Repository initiation | full sample |  | reference | ✓ | 61056 |  | 0.471 |  |  |  | Table 4, col Repository initiation, row Agentic Coding |
| T1 | T1 | C | Repository initiation | full sample |  | main | ✓ | 61056 |  |  | 0.071*** | 0.001 | *** | Table 4, col Repository initiation, row Agentic Coding |
| T1 | C |  | Repository initiation | Novice |  | reference | ✓ |  |  | 0.471 |  |  |  | Table 7, col Repository initiation, row Novice |
| T1 | T1 | C | Repository initiation | Novice |  | main | ✓ |  |  |  | 0.105*** | 0.002 | *** | Table 7, col Repository initiation, row Novice |
| T1 | C |  | Repository initiation | Experienced |  | reference | ✓ |  |  | 0.471 |  |  |  | Table 7, col Repository initiation, row Experienced |
| T1 | T1 | C | Repository initiation | Experienced |  | main | ✓ |  |  |  | 0.039*** | 0.002 | *** | Table 7, col Repository initiation, row Experienced |
| T1 | C |  | Repository initiation | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Repository initiation, row ∆ bβN−E |
| T1 | T1 | C | Repository initiation | Novice vs Experienced |  | main | ✓ |  |  |  | 0.066*** | 0.003 | *** | Table 7, col Repository initiation, row ∆ bβN−E |
| T1 | C |  | Push activity | full sample |  | reference | ✓ | 61056 |  | 1.449 |  |  |  | Table 4, col Push activity, row Agentic Coding |
| T1 | T1 | C | Push activity | full sample |  | main | ✓ | 61056 |  |  | 0.658*** | 0.005 | *** | Table 4, col Push activity, row Agentic Coding |
| T1 | C |  | Push activity | Novice |  | reference | ✓ |  |  | 1.449 |  |  |  | Table 7, col Push activity, row Novice |
| T1 | T1 | C | Push activity | Novice |  | main | ✓ |  |  |  | 0.789*** | 0.006 | *** | Table 7, col Push activity, row Novice |
| T1 | C |  | Push activity | Experienced |  | reference | ✓ |  |  | 1.449 |  |  |  | Table 7, col Push activity, row Experienced |
| T1 | T1 | C | Push activity | Experienced |  | main | ✓ |  |  |  | 0.535*** | 0.007 | *** | Table 7, col Push activity, row Experienced |
| T1 | C |  | Push activity | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 7, col Push activity, row ∆ bβN−E |
| T1 | T1 | C | Push activity | Novice vs Experienced |  | main | ✓ |  |  |  | 0.254*** | 0.009 | *** | Table 7, col Push activity, row ∆ bβN−E |
| T1 | C |  | Original repositories initiated | full sample |  | reference | ✓ |  |  | 0.374 |  |  |  | Table 5, col Repository initiation, row Exploration |
| T1 | T1 | C | Original repositories initiated | full sample |  | main | ✓ |  |  |  | 0.052*** | 0.001 | *** | Table 5, col Repository initiation, row Exploration |
| T1 | C |  | Original repositories initiated | Novice |  | reference | ✓ |  |  | 0.374 |  |  |  | Table 8, panel Repository initiation, col Exploration, row Novice |
| T1 | T1 | C | Original repositories initiated | Novice |  | main | ✓ |  |  |  | 0.084*** | 0.001 | *** | Table 8, panel Repository initiation, col Exploration, row Novice |
| T1 | C |  | Original repositories initiated | Experienced |  | reference | ✓ |  |  | 0.374 |  |  |  | Table 8, panel Repository initiation, col Exploration, row Experienced |
| T1 | T1 | C | Original repositories initiated | Experienced |  | main | ✓ |  |  |  | 0.022*** | 0.002 | *** | Table 8, panel Repository initiation, col Exploration, row Experienced |
| T1 | C |  | Original repositories initiated | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Repository initiation, col Exploration, row ∆ bβN−E |
| T1 | T1 | C | Original repositories initiated | Novice vs Experienced |  | main | ✓ |  |  |  | 0.062*** | 0.002 | *** | Table 8, panel Repository initiation, col Exploration, row ∆ bβN−E |
| T1 | C |  | Forks created | full sample |  | reference | ✓ |  |  | 0.313 |  |  |  | Table 5, col Repository initiation, row Exploitation |
| T1 | T1 | C | Forks created | full sample |  | main | ✓ |  |  |  | 0.020*** | 0.001 | *** | Table 5, col Repository initiation, row Exploitation |
| T1 | C |  | Forks created | Novice |  | reference | ✓ |  |  | 0.313 |  |  |  | Table 8, panel Repository initiation, col Exploitation, row Novice |
| T1 | T1 | C | Forks created | Novice |  | main | ✓ |  |  |  | 0.026*** | 0.001 | *** | Table 8, panel Repository initiation, col Exploitation, row Novice |
| T1 | C |  | Forks created | Experienced |  | reference | ✓ |  |  | 0.313 |  |  |  | Table 8, panel Repository initiation, col Exploitation, row Experienced |
| T1 | T1 | C | Forks created | Experienced |  | main | ✓ |  |  |  | 0.015*** | 0.001 | *** | Table 8, panel Repository initiation, col Exploitation, row Experienced |
| T1 | C |  | Forks created | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Repository initiation, col Exploitation, row ∆ bβN−E |
| T1 | T1 | C | Forks created | Novice vs Experienced |  | main | ✓ |  |  |  | 0.011*** | 0.002 | *** | Table 8, panel Repository initiation, col Exploitation, row ∆ bβN−E |
| T1 | C |  | Original-repository pushes | full sample |  | reference | ✓ |  |  | 1.262 |  |  |  | Table 5, col Developer-month push activity, row Exploration |
| T1 | T1 | C | Original-repository pushes | full sample |  | main | ✓ |  |  |  | 0.546*** | 0.004 | *** | Table 5, col Developer-month push activity, row Exploration |
| T1 | C |  | Original-repository pushes | Novice |  | reference | ✓ |  |  | 1.262 |  |  |  | Table 8, panel Developer-month push activity, col Exploration, row Novice |
| T1 | T1 | C | Original-repository pushes | Novice |  | main | ✓ |  |  |  | 0.659*** | 0.005 | *** | Table 8, panel Developer-month push activity, col Exploration, row Novice |
| T1 | C |  | Original-repository pushes | Experienced |  | reference | ✓ |  |  | 1.262 |  |  |  | Table 8, panel Developer-month push activity, col Exploration, row Experienced |
| T1 | T1 | C | Original-repository pushes | Experienced |  | main | ✓ |  |  |  | 0.437*** | 0.006 | *** | Table 8, panel Developer-month push activity, col Exploration, row Experienced |
| T1 | C |  | Original-repository pushes | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Developer-month push activity, col Exploration, row ∆ bβN−E |
| T1 | T1 | C | Original-repository pushes | Novice vs Experienced |  | main | ✓ |  |  |  | 0.222*** | 0.008 | *** | Table 8, panel Developer-month push activity, col Exploration, row ∆ bβN−E |
| T1 | C |  | Fork-repository pushes | full sample |  | reference | ✓ |  |  | 0.583 |  |  |  | Table 5, col Developer-month push activity, row Exploitation |
| T1 | T1 | C | Fork-repository pushes | full sample |  | main | ✓ |  |  |  | 0.044*** | 0.002 | *** | Table 5, col Developer-month push activity, row Exploitation |
| T1 | C |  | Fork-repository pushes | Novice |  | reference | ✓ |  |  | 0.583 |  |  |  | Table 8, panel Developer-month push activity, col Exploitation, row Novice |
| T1 | T1 | C | Fork-repository pushes | Novice |  | main | ✓ |  |  |  | 0.051*** | 0.002 | *** | Table 8, panel Developer-month push activity, col Exploitation, row Novice |
| T1 | C |  | Fork-repository pushes | Experienced |  | reference | ✓ |  |  | 0.583 |  |  |  | Table 8, panel Developer-month push activity, col Exploitation, row Experienced |
| T1 | T1 | C | Fork-repository pushes | Experienced |  | main | ✓ |  |  |  | 0.039*** | 0.003 | *** | Table 8, panel Developer-month push activity, col Exploitation, row Experienced |
| T1 | C |  | Fork-repository pushes | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 8, panel Developer-month push activity, col Exploitation, row ∆ bβN−E |
| T1 | T1 | C | Fork-repository pushes | Novice vs Experienced |  | main | ✓ |  |  |  | 0.012*** | 0.003 | *** | Table 8, panel Developer-month push activity, col Exploitation, row ∆ bβN−E |
| T1 | C |  | Exploration minus exploitation difference in repository initiation | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Repository initiation, row ∆ bβE−X |
| T1 | T1 | C | Exploration minus exploitation difference in repository initiation | full sample |  | main | ✓ |  |  |  | 0.032*** | 0.001 | *** | Table 5, col Repository initiation, row ∆ bβE−X |
| T1 | C |  | Exploration minus exploitation difference in push activity | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col Developer-month push activity, row ∆ bβE−X |
| T1 | T1 | C | Exploration minus exploitation difference in push activity | full sample |  | main | ✓ |  |  |  | 0.502*** | 0.004 | *** | Table 5, col Developer-month push activity, row ∆ bβE−X |
| T2 | C |  | Security policy score | full sample |  | reference | ✓ |  |  | 0.886 |  |  |  | Table 6, col Security policy, row Agentic Coding |
| T2 | T1 | C | Security policy score | full sample |  | main | ✓ |  |  |  | 0.042*** | 0.009 | *** | Table 6, col Security policy, row Agentic Coding |
| T2 | C |  | Security policy score | Novice |  | reference | ✓ |  |  | 0.886 |  |  |  | Table 9, col Security policy, row Novice |
| T2 | T1 | C | Security policy score | Novice |  | main | ✓ |  |  |  | 0.056*** | 0.015 | *** | Table 9, col Security policy, row Novice |
| T2 | C |  | Security policy score | Experienced |  | reference | ✓ |  |  | 0.886 |  |  |  | Table 9, col Security policy, row Experienced |
| T2 | T1 | C | Security policy score | Experienced |  | main | ✓ |  |  |  | 0.031** | 0.011 | ** | Table 9, col Security policy, row Experienced |
| T2 | C |  | Security policy score | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Security policy, row ∆ bβN−E |
| T2 | T1 | C | Security policy score | Novice vs Experienced |  | main | ✓ |  |  |  | 0.025 | 0.019 |  | Table 9, col Security policy, row ∆ bβN−E |
| T2 | C |  | SAST check score | full sample |  | reference | ✓ |  |  | 0.788 |  |  |  | Table 6, col SAST check, row Agentic Coding |
| T2 | T1 | C | SAST check score | full sample |  | main | ✓ |  |  |  | 0.057*** | 0.007 | *** | Table 6, col SAST check, row Agentic Coding |
| T2 | C |  | SAST check score | Novice |  | reference | ✓ |  |  | 0.788 |  |  |  | Table 9, col SAST check, row Novice |
| T2 | T1 | C | SAST check score | Novice |  | main | ✓ |  |  |  | 0.055*** | 0.013 | *** | Table 9, col SAST check, row Novice |
| T2 | C |  | SAST check score | Experienced |  | reference | ✓ |  |  | 0.788 |  |  |  | Table 9, col SAST check, row Experienced |
| T2 | T1 | C | SAST check score | Experienced |  | main | ✓ |  |  |  | 0.057*** | 0.011 | *** | Table 9, col SAST check, row Experienced |
| T2 | C |  | SAST check score | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 9, col SAST check, row ∆ bβN−E |
| T2 | T1 | C | SAST check score | Novice vs Experienced |  | main | ✓ |  |  |  | −0.002 | 0.017 |  | Table 9, col SAST check, row ∆ bβN−E |
| T2 | C |  | Vulnerabilities check score | full sample |  | reference | ✓ |  |  | 4.068 |  |  |  | Table 6, col Vulnerabilities check, row Agentic Coding |
| T2 | T1 | C | Vulnerabilities check score | full sample |  | main | ✓ |  |  |  | −0.620*** | 0.037 | *** | Table 6, col Vulnerabilities check, row Agentic Coding |
| T2 | C |  | Vulnerabilities check score | Novice |  | reference | ✓ |  |  | 4.068 |  |  |  | Table 9, col Vulnerabilities check, row Novice |
| T2 | T1 | C | Vulnerabilities check score | Novice |  | main | ✓ |  |  |  | −0.971*** | 0.057 | *** | Table 9, col Vulnerabilities check, row Novice |
| T2 | C |  | Vulnerabilities check score | Experienced |  | reference | ✓ |  |  | 4.068 |  |  |  | Table 9, col Vulnerabilities check, row Experienced |
| T2 | T1 | C | Vulnerabilities check score | Experienced |  | main | ✓ |  |  |  | −0.392*** | 0.046 | *** | Table 9, col Vulnerabilities check, row Experienced |
| T2 | C |  | Vulnerabilities check score | Novice vs Experienced |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Vulnerabilities check, row ∆ bβN−E |
| T2 | T1 | C | Vulnerabilities check score | Novice vs Experienced |  | main | ✓ |  |  |  | −0.579*** | 0.073 | *** | Table 9, col Vulnerabilities check, row ∆ bβN−E |

### Checks: 35 failing, 167 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 122112 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 0.471 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 0.471 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 0.471 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 1.449 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 1.449 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 1.449 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 0.374 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 0.374 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 0.374 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 0.313 does not appear in its quote
- **fail** `tasks[0].results[26].stats:sd` number_not_in_quote: sd = 0.313 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.026 does not appear in its quote
- **fail** `tasks[0].results[28].stats:sd` number_not_in_quote: sd = 0.313 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = 0.015 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 1.262 does not appear in its quote
- **fail** `tasks[0].results[34].stats:sd` number_not_in_quote: sd = 1.262 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 1.262 does not appear in its quote
- **fail** `tasks[0].results[40].stats:sd` number_not_in_quote: sd = 0.583 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 0.583 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.051 does not appear in its quote
- **fail** `tasks[0].results[44].stats:sd` number_not_in_quote: sd = 0.583 does not appear in its quote
- **fail** `tasks[0].results[45].effect:effect_value` number_not_in_quote: effect_value = 0.039 does not appear in its quote
- **fail** `tasks[1].results[0].stats:sd` number_not_in_quote: sd = 0.886 does not appear in its quote
- **fail** `tasks[1].results[1].effect:se` number_not_in_quote: se = 0.009 does not appear in its quote
- **fail** `tasks[1].results[2].stats:sd` number_not_in_quote: sd = 0.886 does not appear in its quote
- **fail** `tasks[1].results[4].stats:sd` number_not_in_quote: sd = 0.886 does not appear in its quote
- **fail** `tasks[1].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.025 does not appear in its quote
- **fail** `tasks[1].results[8].stats:sd` number_not_in_quote: sd = 0.788 does not appear in its quote
- **fail** `tasks[1].results[10].stats:sd` number_not_in_quote: sd = 0.788 does not appear in its quote
- **fail** `tasks[1].results[12].stats:sd` number_not_in_quote: sd = 0.788 does not appear in its quote
- **fail** `tasks[1].results[15].effect:effect_value` number_not_in_quote: effect_value = -0.002 does not appear in its quote
- **fail** `tasks[1].results[16].stats:sd` number_not_in_quote: sd = 4.068 does not appear in its quote
- **fail** `tasks[1].results[18].stats:sd` number_not_in_quote: sd = 4.068 does not appear in its quote
- **fail** `tasks[1].results[20].stats:sd` number_not_in_quote: sd = 4.068 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` n_not_in_quote: n = 61056 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].stats:n` n_not_in_quote: n = 61056 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 1831680 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 929100 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 902580 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` n_not_in_quote: n = 61056 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].stats:n` n_not_in_quote: n = 61056 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 1831680 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 929100 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 902580 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.009 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 1831680 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 929100 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 902580 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 1831680 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 929100 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 902580 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 1831680 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 929100 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 902580 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` n_not_in_quote: n_obs = 1831680 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` n_not_in_quote: n_obs = 929100 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.002 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` n_not_in_quote: n_obs = 902580 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` n_not_in_quote: n_obs = 195969 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[3].effect:n_obs` n_not_in_quote: n_obs = 88049 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` n_not_in_quote: n_obs = 107920 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[1].results[7].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 195969 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[1].results[11].effect:n_obs` n_not_in_quote: n_obs = 88049 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[11].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[1].results[13].effect:n_obs` n_not_in_quote: n_obs = 107920 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[13].effect:se` number_on_page_not_in_quote: se = 0.011 is on the cited page but not in the quote
- **warn** `tasks[1].results[15].effect:se` number_on_page_not_in_quote: se = 0.017 is on the cited page but not in the quote
- **warn** `tasks[1].results[17].effect:n_obs` n_not_in_quote: n_obs = 194562 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[17].effect:se` number_on_page_not_in_quote: se = 0.037 is on the cited page but not in the quote
- **warn** `tasks[1].results[19].effect:n_obs` n_not_in_quote: n_obs = 87451 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[19].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 2 of 2; outcomes 11 of 11
- estimands: 65 in both runs, 0 only here, 0 only in r2
- estimates: 38 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 32/32
- design cells over 0 runs and the primary: 53 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
