# Split extraction, a trial — The Heterogeneous Productivity Effects of Generative AI (6e50e8745e1b)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 148,103 input and 87,170 output tokens, about $1.34. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | GitHub user-level output | Output on GitHub by software developers, measured at the user-day level. | GitHub users in Italy and control countries | p. 7 ✓ “We access individual-level, real-time activity data from the GitHub Archive for GitHub users in Italy (treatment) and Austria, France, and Spain (control) in the week prior to and that immediately after the ChatGPT ban in Italy” |
| T2 | GitHub repository-user-level output | Output on GitHub measured at the repository-user-day level. | GitHub users working on multiple repositories | p. 12 ✓ “For a subset of users working on multiple repositories, we construct a new panel dataset at the user–repository–day level (Section D in the appendix).” |
| T3 | PyPI Repository contributors' output | Output on official Python package repositories. | Contributors to PyPI repositories | p. 12 ✓ “we find additional support for the negative effect of the ban on experienced users when conditioning on programming language and restrict our attention to highly complex official package repositories (Table D.3).” |
| T4 | Adaptation to ChatGPT Ban | Usage of circumvention tools to bypass the ban. | Internet users in Italy | p. 23 ✓ “We collect daily data on the number of Google searches on the topic of “Virtual Private Networks” from Google Trends and on the number of users of TOR” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4 | yes | no_ai_after | ChatGPT ban | Blocked use of the ChatGPT chatbot. | GitHub and internet users in Italy after April 1, 2023. |  |  | p. 5 ✓ “On April 1, 2023, the Italian data protection authority (Garante per la protezione dei dati personali) blocked use of the ChatGPT chatbot, citing privacy concerns” |
| T1 | T1, T2, T3, T4 |  |  | Access to ChatGPT | Access to generative artificial intelligence (AI) tools. | GitHub and internet users with access to ChatGPT. |  |  | p. 2 ✓ “The public release of OpenAI’s ChatGPT provided near universal 1 access to generative artificial intelligence (AI) tools at no or very low cost” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Output | binary indicator | up | performance | output_count | productivity_time | worker | binary indicator that equals 1 if one of the actions in a category is recorded for the user on a given day | p. 7 ✓ “aggregate Output limited to “productive” actions” |
| O2 | Output (Shen, 2023) | binary indicator | up | performance | output_count | productivity_time | worker | binary indicator that equals 1 if one of the actions in a category is recorded | p. 7 ✓ “aggregate Output as defined by Shen (2023)” |
| O3 | Output (Holub & Thies, 2023) | binary indicator | up | performance | output_count | productivity_time | worker | binary indicator that equals 1 if one of the actions in a category is recorded | p. 7 ✓ “aggregate Output as defined by Holub and Thies (2023)” |
| O4 | Issue closed | binary indicator | up | performance | output_count | productivity_time | worker | binary indicator that equals 1 if one of the actions in a category is recorded | p. 25 ✓ “Issues closed # Issues closed [ IssuesEvent$.action == ’closed’ ]” |
| O5 | PR merge ratio | ratio | up | performance | pass_rate | productivity_quality | worker | Closed pull requests that were merged divided by Pull Requests closed | p. 7 ✓ “Pull request (PR) merge ratio quantifying how many of a user’s suggested code edits were accepted by the repository (project) owners.” |
| O6 | PR opened | binary indicator | up | performance | output_count | productivity_time | worker | binary indicator that equals 1 if one of the actions in a category is recorded | p. 7 ✓ “comprises PR opened, Avg. lines added per opened PR” |
| O7 | Avg. lines added per opened PR | log lines | neutral | performance | other | productivity_time | output | log plus one transformation is applied to Avg. lines added per PR | p. 26 ✓ “Average # lines added per opened pull request” |
| O8 | Avg. lines added per merged PR | log lines | neutral | performance | other | productivity_time | output | log plus one transformation is applied to Avg. lines added per PR | p. 26 ✓ “Average # lines added per merged pull request” |
| O9 | Easy issue closed | binary indicator | up | performance | output_count | productivity_time | worker | binary indicator that equals 1 if one of the actions in a category is recorded | p. 26 ✓ “Easy issue closed # Easy issues closed [ IssuesEvent$.action == ’closed’ ]” |
| O10 | Interactive Activity | binary indicator | up | performance | output_count | productivity_time | worker | binary indicator that equals 1 if one of the actions in a category is recorded | p. 26 ✓ “# Comments on issues [ IssueCommentEvent]+ # Comments on pull requests” |
| O_vpn | VPN searches | share of web searches | neutral | behaviour |  | adoption_usage | worker | aggregated from Google Trends | p. 23 ✓ “daily data on the number of Google searches on the topic of “Virtual Private Networks” from Google Trends” |
| O_tor | TOR bridge users | log count | neutral | behaviour |  | adoption_usage | worker | aggregated from TOR Metrics | p. 45 ✓ “dard” TOR relays and of TOR bridge relays to examine whether there were changes in the use of, in particular, TOR bridge relays” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O1_full | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O2_full | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Output (Shen, 2023), for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O3_full | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Output (Holub & Thies, 2023), for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O4_full | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Issue closed, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O5_full | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on PR merge ratio, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O6_full | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on PR opened, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O7_full | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Avg. lines added per opened PR, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O8_full | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Avg. lines added per merged PR, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O9_full | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Easy issue closed, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O10_full | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | In Task_1, Access to ChatGPT versus ChatGPT ban on Interactive Activity, for full sample | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O1_less | T1 | T1 vs C | O1 | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8, Figure 1 | In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Less experienced | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O1_exp | T1 | T1 vs C | O1 | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8, Figure C.4 | In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Experienced | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T1_O1_pkg | T1 | T1 vs C | O1 | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8, Figure C.5 | In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Pkg. contributor | p. 10 ✓ “Table 1 presents our baseline DID model estimates for the coefficient of interest bβ.” |
| E_T2_O1_full | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table D.2 | In Task_2, Access to ChatGPT versus ChatGPT ban on Output, for full sample | p. 12 ✓ “The results in Table D.2 largely confirm the patterns from our baseline, user-level, analysis.” |
| E_T3_O1_exp | T3 | T1 vs C | O1 | Experienced |  | ai_vs_no_ai |  | Table D.3 | In Task_3, Access to ChatGPT versus ChatGPT ban on Output, for Experienced | p. 12 ✓ “we find additional support for the negative effect of the ban on experienced users when conditioning on programming language and restrict our attention to highly complex official package repositories (Table D.3).” |
| E_T4_vpn | T4 | T1 vs C | O_vpn | full sample |  | ai_vs_no_ai |  | Figure E.2 | In Task_4, Access to ChatGPT versus ChatGPT ban on VPN searches, for full sample | p. 23 ✓ “To estimate the average treatment effect of the ChatGPT ban on users from Italy, we apply the generalized synthetic control method proposed by Xu (2017).” |
| E_T4_tor | T4 | T1 vs C | O_tor | full sample |  | ai_vs_no_ai |  | Figure E.2 | In Task_4, Access to ChatGPT versus ChatGPT ban on TOR bridge users, for full sample | p. 24 ✓ “To investigate whether the ban actually led to behavioral changes among Italian users, we look at an alternative outcome: the log number of TOR users.” |

## b. The exhibits as printed

### Table 1 (p. 20) — Table 1: Effect of ChatGPT Ban on GitHub Output

Cells found on the page: 60/60 (table_cells).

**Panel A: Output Quantity and Quality**

**A: Output Quantity and Quality**
|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0062 | 0.0102 | 0.0090 | -0.0045** | 0.0045 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0076) | (0.0075) | (0.0080) | (0.0022) | (0.0030) |
| Overall (N = 290,864) Dep. var. mean | 0.2314 | 0.2283 | 0.2624 | 0.0142 | 0.0359 |
| Less experienced (N = 149,680) Treated×Post | 0.0193* | 0.0216** | 0.0203* | -0.0017 | 0.0118*** |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0107) | (0.0107) | (0.0111) | (0.0023) | (0.0035) |
| Less experienced (N = 149,680) Dep. var. mean | 0.2339 | 0.2316 | 0.2519 | 0.0089 | 0.0258 |
| Experienced (N = 141,184) Treated ×Post | -0.0079 | -0.0020 | -0.0030 | -0.0077* | -0.0034 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0107) | (0.0106) | (0.0116) | (0.0039) | (0.0052) |
| Experienced (N = 141,184) Dep. var. mean | 0.2287 | 0.2249 | 0.2734 | 0.0198 | 0.0467 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.0181 | 0.0164 | 0.0270 | -0.0151* | 0.0113 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0205) | (0.0200) | (0.0215) | (0.0084) | (0.0104) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.2688 | 0.2644 | 0.3312 | 0.0267 | 0.0615 |

**Panel B: Task Choice and Complexity**

**B: Task Choice and Complexity**
|  | (1) PR opened | (2) Avg. lines added per opened PR | (3) Avg. lines added per merged PR | (4) Easy issue closed | (5) Interactive Activity |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0000 | -0.0039 | 0.0220 | -0.0004 | 0.0006 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0034) | (0.0148) | (0.0135) | (0.0004) | (0.0043) |
| Overall (N = 290,864) Dep. var. mean | 0.0402 | 0.1581 | 0.1439 | 0.0007 | 0.0637 |
| Less experienced (N = 149,680) Treated×Post | 0.0040 | 0.0211 | 0.0456*** | -0.0004 | 0.0037 |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0040) | (0.0186) | (0.0164) | (0.0004) | (0.0045) |
| Less experienced (N = 149,680) Dep. var. mean | 0.0315 | 0.1358 | 0.1148 | 0.0005 | 0.0340 |
| Experienced (N = 141,184) Treated ×Post | -0.0046 | -0.0324 | -0.0031 | -0.0003 | -0.0028 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0056) | (0.0237) | (0.0221) | (0.0008) | (0.0077) |
| Experienced (N = 141,184) Dep. var. mean | 0.0494 | 0.1817 | 0.1749 | 0.0009 | 0.0953 |
| Pkg. contributor (N = 47,328) Treated×Post | -0.0221* | -0.0933* | 0.0226 | -0.0021* | 0.0127 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0117) | (0.0477) | (0.0422) | (0.0011) | (0.0158) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.0661 | 0.2356 | 0.2210 | 0.0014 | 0.1393 |

*Notes:* All specifications include user–fixed effects, day-of-the-week–fixed effects, and a linear time trend for the control and treatment group. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Robust standard errors in parentheses are clustered on the user-level: *p <0.1, ** p <0.05, ***p <0.01.

### Table B.1 (p. 26) — Table B.1: Variable Definitions

Cells found on the page: 8/8 (table_cells).

**Panel A – Output Quantity**

**A – Output Quantity**
| Variable | Description |
|---|---|
| Events | Sum of all 15 GitHub event types, i.e., CommitCommentEvent, CreateEvent, DeleteEvent, ForkEvent, GollumEvent, IssuesEvent, IssueCommentEvent, MemberEvent, PublicEvent, PullRequestEvent, PullRequestReviewEvent, PullRequestReviewCommentEvent, PushEvent, ReleaseEvent, WatchEvent |
| Output | # Commits [ PushEvent$.size] + # Issues closed [IssuesEvent$.action == ’closed’ ]+ # Pull requests closed [PullRequestEvent$.action == ’closed’ ] + # Releases [ReleaseEvent] |
| Outputs (Shen, 2023) | # Commits [ PushEvent$.size] + # Pull requests [PullRequestEvent] |
| Outputs (Holub and Thies, 2023) | # Commits [ PushEvent$.size] + # Comments on issues [IssueCommentEvent]+ # Comments on pull requests [PullRequestReviewCommentEvent] + # Comments on commits [CommitCommentEvent] + # Pull requests [PullRequestEvent] + # Issues [ IssuesEvent] |
| Issues closed | # Issues closed [ IssuesEvent$.action == ’closed’ ] |
| Commits | # Commits [ PushEvent$.size] |

**Panel B – Output Quality**

**B – Output Quality**
| Variable | Description |
|---|---|
| Pull Requests (PRs) merged | # Closed pull requests that were merged [PullRequestEvent$.pull request.merged == ’true’ & PullRequestEvent $.action == ’closed’ ] |
| PR merge ratio | ( # Closed pull requests that were merged [PullRequestEvent$.pull request.merged == ’true’ & PullRequestEvent $.action == ’closed’ ]) / (# Pull Requests closed [ PullRequestEvent$.action == ’closed’]) |
| PR merge ratio (Holub and Thies, 2023) | ( # Opened pull requests that were merged [PullRequest$.pull request.merged == ’true’ & PullRequestEvent$.action == ’closed’ & PullRequestEvent$.action == ’opened’ ]) / (# Pull Requests opened [ PullRequestEvent$.action == ’opened’]) |

**Panel C – Task Choice and Complexity**

**C – Task Choice and Complexity**
| Variable | Description |
|---|---|
| Pull Requests (PRs) opened | # Pull Requests opened [ PullRequestEvent$.action == ’opened’] |
| Avg. files edited per merged PR | Average # files edited per merged pull request [AVG(PullRequestEvent$.pull request.changed files) IF PullRequestEvent $.pull request.merged == ’true’ & PullRequestEvent $.action == ’closed’ ] |
| Avg. Lines added per merged PR | Average # lines added per merged pull request [AVG(PullRequestEvent$.pull request.additions) IF PullRequestEvent$.pull request.merged == ’true’ & PullRequestEvent $.action == ’closed’ ] |
| Avg. Lines added per opened PR | Average # lines added per opened pull request [AVG(PullRequestEvent$.pull request.additions) IF PullRequestEvent$.action == ’opened’ ] |
| Easy issue closed | # Easy issues closed [ IssuesEvent$.action == ’closed’] |
| Interactive Activity | # Comments on issues [ IssueCommentEvent]+ # Comments on pull requests [PullRequestReviewCommentEvent] + # Comments on commits [CommitCommentEvent] |

**Panel D – User Activity**

**D – User Activity**
| Variable | Description |
|---|---|
| “Work” hours | Time difference (in hours) between first and last activity (any or “prodctive”)] |
| First activity | Clock Hour of first activity (any or “prodctive”) |
| Last activity | Clock Hour of last activity (any or “prodctive”) |
| Unusual activity (10th %tile) | Dummy = 1 if activity (any or “prodctive”) before 6am (10th percentile of First activity ) or after 9pm (90th percentile of Last activity ) |
| Unusual activity (25th %tile) | Dummy = 1 if activity (any or “prodctive”) before 8am (25th percentile of First activity ) or after 7pm (75th percentile of Last activity ) |

*Notes:* The first column presents the variable name, and the second column provides a detailed description of how each variable is defined. The SQL Google BigQuery code to retrieve the required data is presented in brackets. The keywords to define an issue as “easy” are good first issues , good first bug, good-first, documentation, polish, cleanup, simple, easy, small, trivial, minor help wanted, junior job , newcomer, starter, beginner, newbie, novice, low hanging , low-hanging (cf. Holub and Thies, 2023). “Productive” user activity comprises the following events: PullRequestEvent, PullRequestReviewEvent, PullRequestReviewCommentEvent, PushEvent, ReleaseEvent, CreateEvent, IssueEvent.

### Table C.1 (p. 29) — Table C.1: Descriptive Statistics

Cells found on the page: 60/60 (table_cells).

**Panel A - User-Day–Level (N = 290,864)**

**A - User-Day–Level (N = 290,864)**
|  | Overall (N = 36,358) Mean | Overall (N = 36,358) SD | Less Experienced (N = 18,710) Mean | Less Experienced (N = 18,710) SD | Experienced (N = 17,648) Mean | Experienced (N = 17,648) SD | Pkg. contributor (N = 5,916) Mean | Pkg. contributor (N = 5,916) SD |
|---|---|---|---|---|---|---|---|---|
| Output | 0.2314 | 0.4217 | 0.2339 | 0.4233 | 0.2287 | 0.4200 | 0.2688 | 0.4433 |
| Output (Shen, 2023) | 0.2283 | 0.4198 | 0.2316 | 0.4218 | 0.2249 | 0.4175 | 0.2644 | 0.4410 |
| Output (Holub and Thies, 2023) | 0.2624 | 0.4399 | 0.2519 | 0.4341 | 0.2734 | 0.4457 | 0.3312 | 0.4706 |
| Issue closed | 0.0142 | 0.1183 | 0.0089 | 0.0938 | 0.0198 | 0.1394 | 0.0267 | 0.1611 |
| PR merge ratio | 0.0359 | 0.1846 | 0.0258 | 0.1572 | 0.0467 | 0.2092 | 0.0615 | 0.2381 |
| PR opened | 0.0402 | 0.1964 | 0.0315 | 0.1746 | 0.0494 | 0.2168 | 0.0661 | 0.2484 |
| Avg. lines added per opened PR | 0.1581 | 0.9003 | 0.1358 | 0.8648 | 0.1817 | 0.9359 | 0.2356 | 1.0474 |
| Avg. lines added per merged PR | 0.1439 | 0.8563 | 0.1148 | 0.7928 | 0.1749 | 0.9179 | 0.2210 | 1.0124 |
| Easy issue closed | 0.0007 | 0.0263 | 0.0005 | 0.0219 | 0.0009 | 0.0302 | 0.0014 | 0.0367 |
| Interactive Activity | 0.0637 | 0.2442 | 0.0340 | 0.1811 | 0.0953 | 0.2936 | 0.1393 | 0.3463 |

**Panel B - User–Level (N = 36,358)**

**B - User–Level (N = 36,358)**
|  | Mean | SD | Min | Median | Max |
|---|---|---|---|---|---|
| User creation year | 2016.55 | 3.77 | 2009 | 2017 | 2023 |
| Experienced | 0.49 | 0.50 | 0 | 0 | 1 |
| Pkg. contributions | 49.81 | 447.12 | 0 | 0 | 19638 |
| Pkg. owner | 0.05 | 0.22 | 0 | 0 | 1 |
| Followers | 29.49 | 203.22 | 0 | 6 | 17421 |
| Following | 19.67 | 185.41 | 0 | 5 | 28300 |
| Repositories | 29.90 | 54.53 | 0 | 17 | 3900 |
| Total events | 11.93 | 18.87 | 1 | 5 | 140 |

*Notes:* Panel A presents descriptive statistics for the baseline sample period Pre 27-30.03 – Post 03-06.04. The “Less experienced” sample includes all GitHub user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of unique GitHub user accounts for the entire baseline sample (“Overall”) and each of the subsamples is presented in parentheses below. A log plus one transformation is applied to Avg. lines added per PR (opened or merged). Panel B provides information on the individual characteristics of all GitHub user accounts in the baseline sample.

### Table C.2 (p. 33) — Table C.2: DID Specification without Linear Time-Trends

Cells found on the page: 60/60 (table_cells).

**Panel A: Output Quantity and Quality**

**A: Output Quantity and Quality**
|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0116*** | 0.0128*** | 0.0147*** | -0.0005 | 0.0056*** |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0043) | (0.0042) | (0.0045) | (0.0011) | (0.0015) |
| Overall (N = 290,864) Dep. var. mean | 0.2314 | 0.2283 | 0.2624 | 0.0142 | 0.0359 |
| Less experienced (N = 149,680) Treated×Post | 0.0177*** | 0.0177*** | 0.0186*** | 0.0027** | 0.0095*** |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0061) | (0.0061) | (0.0062) | (0.0013) | (0.0018) |
| Less experienced (N = 149,680) Dep. var. mean | 0.2339 | 0.2316 | 0.2519 | 0.0089 | 0.0258 |
| Experienced (N = 141,184) Treated ×Post | 0.0052 | 0.0079 | 0.0108* | -0.0043** | 0.0013 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0059) | (0.0059) | (0.0064) | (0.0020) | (0.0025) |
| Experienced (N = 141,184) Dep. var. mean | 0.2287 | 0.2249 | 0.2734 | 0.0198 | 0.0467 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.0148 | 0.0150 | 0.0194* | -0.0095** | -0.0001 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0109) | (0.0108) | (0.0115) | (0.0040) | (0.0049) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.2688 | 0.2644 | 0.3312 | 0.0267 | 0.0615 |

**Panel B: Task Choice and Complexity**

**B: Task Choice and Complexity**
|  | (1) PR opened | (2) Avg. lines added per opened PR | (3) Avg. lines added per merged PR | (4) Easy issue closed | (5) Interactive Activity |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0035** | 0.0180** | 0.0249*** | 0.0002 | 0.0011 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0017) | (0.0078) | (0.0070) | (0.0002) | (0.0022) |
| Overall (N = 290,864) Dep. var. mean | 0.0402 | 0.1581 | 0.1439 | 0.0007 | 0.0637 |
| Less experienced (N = 149,680) Treated×Post | 0.0056*** | 0.0322*** | 0.0402*** | 0.0002 | 0.0016 |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0021) | (0.0100) | (0.0087) | (0.0002) | (0.0024) |
| Less experienced (N = 149,680) Dep. var. mean | 0.0315 | 0.1358 | 0.1148 | 0.0005 | 0.0340 |
| Experienced (N = 141,184) Treated ×Post | 0.0012 | 0.0025 | 0.0079 | 0.0001 | 0.0004 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0029) | (0.0121) | (0.0112) | (0.0004) | (0.0039) |
| Experienced (N = 141,184) Dep. var. mean | 0.0494 | 0.1817 | 0.1749 | 0.0009 | 0.0953 |
| Pkg. contributor (N = 47,328) Treated×Post | -0.0083 | -0.0269 | -0.0006 | -0.0010* | 0.0005 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0057) | (0.0240) | (0.0219) | (0.0006) | (0.0081) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.0661 | 0.2356 | 0.2210 | 0.0014 | 0.1393 |

*Notes:* All specifications include user–fixed effects and day-of-the-week–fixed effects. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Robust standard errors in parentheses are clustered on the user-level: *p <0.1, **p <0.05, ***p <0.01.

### Table C.3 (p. 34) — Table C.3: DID Specification with Country-Specific Linear Time-Trends

Cells found on the page: 60/60 (table_cells).

**Panel A: Output Quantity and Quality**

**A: Output Quantity and Quality**
|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0062 | 0.0102 | 0.0090 | -0.0045** | 0.0045 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0076) | (0.0075) | (0.0080) | (0.0022) | (0.0030) |
| Overall (N = 290,864) Dep. var. mean | 0.2314 | 0.2283 | 0.2624 | 0.0142 | 0.0359 |
| Less experienced (N = 149,680) Treated×Post | 0.0193* | 0.0216** | 0.0203* | -0.0017 | 0.0118*** |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0107) | (0.0107) | (0.0111) | (0.0023) | (0.0035) |
| Less experienced (N = 149,680) Dep. var. mean | 0.2339 | 0.2316 | 0.2519 | 0.0089 | 0.0258 |
| Experienced (N = 141,184) Treated ×Post | -0.0079 | -0.0020 | -0.0030 | -0.0077* | -0.0034 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0107) | (0.0106) | (0.0116) | (0.0039) | (0.0052) |
| Experienced (N = 141,184) Dep. var. mean | 0.2287 | 0.2249 | 0.2734 | 0.0198 | 0.0467 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.0181 | 0.0164 | 0.0270 | -0.0151* | 0.0113 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0205) | (0.0200) | (0.0215) | (0.0084) | (0.0104) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.2688 | 0.2644 | 0.3312 | 0.0267 | 0.0615 |

**Panel B: Task Choice and Complexity**

**B: Task Choice and Complexity**
|  | (1) PR opened | (2) Avg. lines added per opened PR | (3) Avg. lines added per merged PR | (4) Easy issue closed | (5) Interactive Activity |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0000 | -0.0039 | 0.0220 | -0.0004 | 0.0006 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0034) | (0.0148) | (0.0135) | (0.0004) | (0.0043) |
| Overall (N = 290,864) Dep. var. mean | 0.0402 | 0.1581 | 0.1439 | 0.0007 | 0.0637 |
| Less experienced (N = 149,680) Treated×Post | 0.0040 | 0.0211 | 0.0456*** | -0.0004 | 0.0037 |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0040) | (0.0186) | (0.0164) | (0.0004) | (0.0045) |
| Less experienced (N = 149,680) Dep. var. mean | 0.0315 | 0.1358 | 0.1148 | 0.0005 | 0.0340 |
| Experienced (N = 141,184) Treated ×Post | -0.0046 | -0.0324 | -0.0031 | -0.0003 | -0.0028 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0056) | (0.0237) | (0.0221) | (0.0008) | (0.0077) |
| Experienced (N = 141,184) Dep. var. mean | 0.0494 | 0.1817 | 0.1749 | 0.0009 | 0.0953 |
| Pkg. contributor (N = 47,328) Treated×Post | -0.0221* | -0.0933* | 0.0226 | -0.0021* | 0.0127 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0117) | (0.0477) | (0.0422) | (0.0011) | (0.0158) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.0661 | 0.2356 | 0.2210 | 0.0014 | 0.1393 |

*Notes:* All specifications include user–fixed effects, day-of-the-week–fixed effects and country-specific linear time trends. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Robust standard errors in parentheses are clustered on the user-level: *p <0.1, **p <0.05, ***p <0.01.

### Table C.4 (p. 37) — Table C.4: Alternative Outcomes

Cells found on the page: 60/60 (table_cells).

**Panel A: Additional Outcomes**

**A: Additional Outcomes**
|  | (1) Any Event | (2) Commit | (3) PR merged | (4) PR merge ratio (Holub & Thies, 2023) | (5) Avg. files edited per merged PR |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0091 | 0.0084 | 0.0047 | 0.0017 | 0.0119** |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0090) | (0.0075) | (0.0031) | (0.0018) | (0.0060) |
| Overall (N = 290,864) Dep. var. mean | 0.3358 | 0.2215 | 0.0371 | 0.0130 | 0.0630 |
| Less experienced (N = 149,680) Treated×Post | 0.0282** | 0.0220** | 0.0118*** | 0.0037 | 0.0224*** |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0124) | (0.0106) | (0.0035) | (0.0024) | (0.0074) |
| Less experienced (N = 149,680) Dep. var. mean | 0.3191 | 0.2272 | 0.0265 | 0.0122 | 0.0498 |
| Experienced (N = 141,184) Treated×Post | -0.0116 | -0.0061 | -0.0029 | -0.0004 | 0.0005 |
| Experienced (N = 141,184) Treated×Post (SE) | (0.0133) | (0.0105) | (0.0053) | (0.0028) | (0.0098) |
| Experienced (N = 141,184) Dep. var. mean | 0.3534 | 0.2155 | 0.0483 | 0.0138 | 0.0769 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.0311 | 0.0242 | 0.0107 | -0.0024 | 0.0277 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0233) | (0.0199) | (0.0107) | (0.0050) | (0.0195) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.4088 | 0.2521 | 0.0635 | 0.0171 | 0.0971 |

**Panel B: Intensive Margin**

**B: Intensive Margin**
|  | (1) Outputs | (2) Outputs (Shen, 2023) | (3) Outputs (Holub & Thies, 2023) | (4) PRs merged | (5) PRs opened |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0122 | 0.0164 | 0.0180 | 0.0053* | 0.0010 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0145) | (0.0146) | (0.0149) | (0.0032) | (0.0030) |
| Overall (N = 290,864) Dep. var. mean | 0.3706 | 0.3727 | 0.4215 | 0.0347 | 0.0345 |
| Less experienced (N = 149,680) Treated×Post | 0.0407** | 0.0464** | 0.0478** | 0.0144*** | 0.0041 |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0190) | (0.0191) | (0.0193) | (0.0036) | (0.0035) |
| Less experienced (N = 149,680) Dep. var. mean | 0.3538 | 0.3545 | 0.3830 | 0.0247 | 0.0276 |
| Experienced (N = 141,184) Treated×Post | -0.0191 | -0.0164 | -0.0144 | -0.0045 | -0.0025 |
| Experienced (N = 141,184) Treated×Post (SE) | (0.0222) | (0.0224) | (0.0231) | (0.0053) | (0.0049) |
| Experienced (N = 141,184) Dep. var. mean | 0.3884 | 0.3919 | 0.4624 | 0.0454 | 0.0418 |
| Pkg. contributor (N = 47,328) Treated×Post | -0.0002 | 0.0033 | 0.0313 | 0.0108 | -0.0166* |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0445) | (0.0445) | (0.0454) | (0.0108) | (0.0101) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.4802 | 0.4852 | 0.5865 | 0.0589 | 0.0556 |

*Notes:* All specifications include user–fixed effects, day-of-the-week–fixed effects, and a linear time trend for control and treatment group. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. files edited per PR and all intensive margin outcomes. Robust standard errors in parentheses are clustered on the user-level: *p <0.1, **p <0.05, ***p <0.01.

### Table C.5 (p. 38) — Table C.5: Placebo Effect in Calendar Week prior to ChatGPT Ban

Cells found on the page: 60/60 (table_cells).

**Panel A: Output Quantity and Quality**

**A: Output Quantity and Quality**
|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | -0.0010 | -0.0014 | -0.0052 | -0.0016 | -0.0070** |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0070) | (0.0069) | (0.0072) | (0.0022) | (0.0029) |
| Overall (N = 290,864) Dep. var. mean | 0.2164 | 0.2138 | 0.2444 | 0.0136 | 0.0347 |
| Less experienced (N = 149,680) Treated×Post | -0.0031 | -0.0028 | -0.0038 | -0.0021 | -0.0061* |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0097) | (0.0096) | (0.0099) | (0.0023) | (0.0033) |
| Less experienced (N = 149,680) Dep. var. mean | 0.2163 | 0.2144 | 0.2323 | 0.0083 | 0.0249 |
| Experienced (N = 141,184) Treated ×Post | 0.0004 | -0.0010 | -0.0078 | -0.0010 | -0.0076 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0100) | (0.0099) | (0.0106) | (0.0038) | (0.0049) |
| Experienced (N = 141,184) Dep. var. mean | 0.2164 | 0.2131 | 0.2573 | 0.0192 | 0.0452 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.0096 | 0.0094 | 0.0000 | -0.0012 | 0.0020 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0189) | (0.0185) | (0.0198) | (0.0082) | (0.0099) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.2627 | 0.2582 | 0.3208 | 0.0271 | 0.0604 |

**Panel B: Task Choice and Complexity**

**B: Task Choice and Complexity**
|  | (1) PR opened | (2) Avg. lines added per opened PR | (3) Avg. lines added per merged PR | (4) Easy issue closed | (5) Interactive Activity |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | -0.0043 | -0.0226 | -0.0206 | -0.0006 | -0.0044 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0032) | (0.0142) | (0.0131) | (0.0005) | (0.0039) |
| Overall (N = 290,864) Dep. var. mean | 0.0381 | 0.1509 | 0.1383 | 0.0006 | 0.0606 |
| Less experienced (N = 149,680) Treated×Post | -0.0069* | -0.0246 | -0.0308* | -0.0006 | -0.0027 |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0037) | (0.0178) | (0.0157) | (0.0005) | (0.0042) |
| Less experienced (N = 149,680) Dep. var. mean | 0.0300 | 0.1285 | 0.1087 | 0.0004 | 0.0315 |
| Experienced (N = 141,184) Treated ×Post | -0.0015 | -0.0213 | -0.0079 | -0.0007 | -0.0062 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0053) | (0.0228) | (0.0217) | (0.0009) | (0.0069) |
| Experienced (N = 141,184) Dep. var. mean | 0.0467 | 0.1747 | 0.1696 | 0.0009 | 0.0913 |
| Pkg. contributor (N = 47,328) Treated×Post | -0.0018 | -0.0397 | 0.0249 | -0.0021 | 0.0002 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.0107) | (0.0438) | (0.0427) | (0.0018) | (0.0149) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.0656 | 0.2366 | 0.2193 | 0.0012 | 0.1376 |

*Notes:* The placebo post-treatment period ranges from Mon 27 March 2023 to Thu 30 March 2023; the corresponding pre-treatment period is from Mon 20 March 2023 to Thu 23 March 2023. All specifications include user–fixed effects, day-of-the-week–fixed effects, and a linear time trend for control and treatment group. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Robust standard errors in parentheses are clustered on the user-level: *p <0.1, **p <0.05, ***p <0.01.

### Table C.6 (p. 39) — Table C.6: Placebo Effect in Calendar Week prior to Easter 2022

Cells found on the page: 60/60 (table_cells).

**Panel A: Output Quantity and Quality**

**A: Output Quantity and Quality**
|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 145,480) Treated ×Post | 0.0109 | 0.0100 | 0.0083 | -0.0008 | 0.0034 |
| Overall (N = 145,480) Treated ×Post (SE) | (0.0110) | (0.0109) | (0.0115) | (0.0037) | (0.0049) |
| Overall (N = 145,480) Dep. var. mean | 0.2492 | 0.2455 | 0.2872 | 0.0196 | 0.0424 |
| Less experienced (N = 58,400) Treated×Post | 0.0159 | 0.0152 | 0.0152 | -0.0051 | 0.0054 |
| Less experienced (N = 58,400) Treated×Post (SE) | (0.0174) | (0.0174) | (0.0179) | (0.0045) | (0.0061) |
| Less experienced (N = 58,400) Dep. var. mean | 0.2448 | 0.2424 | 0.2669 | 0.0114 | 0.0274 |
| Experienced (N = 87,080) Treated ×Post | 0.0079 | 0.0069 | 0.0037 | 0.0024 | 0.0023 |
| Experienced (N = 87,080) Treated ×Post (SE) | (0.0142) | (0.0141) | (0.0149) | (0.0054) | (0.0071) |
| Experienced (N = 87,080) Dep. var. mean | 0.2522 | 0.2475 | 0.3008 | 0.0252 | 0.0524 |
| Pkg. contributor (N = 35,680) Treated×Post | 0.0326 | 0.0261 | 0.0225 | 0.0077 | -0.0015 |
| Pkg. contributor (N = 35,680) Treated×Post (SE) | (0.0243) | (0.0240) | (0.0252) | (0.0103) | (0.0127) |
| Pkg. contributor (N = 35,680) Dep. var. mean | 0.2853 | 0.2800 | 0.3456 | 0.0311 | 0.0609 |

**Panel B: Task Choice and Complexity**

**B: Task Choice and Complexity**
|  | (1) PR opened | (2) Avg. lines added per opened PR | (3) Avg. lines added per merged PR | (4) Easy issue closed | (5) Interactive Activity |
|---|---|---|---|---|---|
| Overall (N = 145,480) Treated ×Post | 0.0021 | 0.0240 | 0.0413* | 0.0000 | -0.0071 |
| Overall (N = 145,480) Treated ×Post (SE) | (0.0050) | (0.0232) | (0.0214) | (0.0005) | (0.0066) |
| Overall (N = 145,480) Dep. var. mean | 0.0446 | 0.1718 | 0.1593 | 0.0008 | 0.0845 |
| Less experienced (N = 58,400) Treated×Post | 0.0028 | 0.0171 | 0.0354 | -0.0003 | -0.0037 |
| Less experienced (N = 58,400) Treated×Post (SE) | (0.0067) | (0.0338) | (0.0271) | (0.0005) | (0.0081) |
| Less experienced (N = 58,400) Dep. var. mean | 0.0330 | 0.1382 | 0.1117 | 0.0006 | 0.0441 |
| Experienced (N = 87,080) Treated ×Post | 0.0018 | 0.0297 | 0.0472 | 0.0002 | -0.0095 |
| Experienced (N = 87,080) Treated ×Post (SE) | (0.0070) | (0.0315) | (0.0310) | (0.0008) | (0.0096) |
| Experienced (N = 87,080) Dep. var. mean | 0.0523 | 0.1943 | 0.1913 | 0.0010 | 0.1116 |
| Pkg. contributor (N = 35,680) Treated×Post | 0.0006 | 0.0170 | 0.0462 | -0.0010 | 0.0037 |
| Pkg. contributor (N = 35,680) Treated×Post (SE) | (0.0128) | (0.0572) | (0.0493) | (0.0012) | (0.0178) |
| Pkg. contributor (N = 35,680) Dep. var. mean | 0.0665 | 0.2376 | 0.2159 | 0.0014 | 0.1443 |

*Notes:* The placebo post-treatment period ranges from Mon 11 April 2022 to Thu 14 April 2022; the corresponding pre-treatment period is from Mon 4 April 2022 to Thu 7 April 2022. All specifications include user–fixed effects, day-of-the-week–fixed effects, and a linear time trend for control and treatment group. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Robust standard errors in parentheses are clustered on the user-level: *p <0.1, **p <0.05, ***p <0.01.

### Table C.7 (p. 40) — Table C.7: Effect of ChatGPT Ban on Working Activity

Cells found on the page: 60/60 (table_cells).

**Panel A: Any Activity**

**A: Any Activity**
|  | (1) “Work” hours | (2) First activity | (3) Last activity | (4) Unusual activity (10th %tile) | (5) Unusual activity (25th %tile) |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0356 | -0.2048 | -0.1933 | 0.0032 | 0.0053 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0497) | (0.1777) | (0.1784) | (0.0038) | (0.0063) |
| Overall (N = 290,864) Dep. var. mean | 0.9620 | 11.3925 | 14.5319 | 0.0494 | 0.1292 |
| Less experienced (N = 149,680) Treated×Post | 0.1344** | -0.2833 | -0.0351 | 0.0083 | 0.0130 |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0643) | (0.2543) | (0.2506) | (0.0052) | (0.0084) |
| Less experienced (N = 149,680) Dep. var. mean | 0.8479 | 11.7579 | 14.6761 | 0.0477 | 0.1196 |
| Experienced (N = 141,184) Treated ×Post | -0.0742 | -0.1427 | -0.3592 | -0.0026 | -0.0029 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0772) | (0.2489) | (0.2543) | (0.0055) | (0.0094) |
| Experienced (N = 141,184) Dep. var. mean | 1.0829 | 11.0537 | 14.3982 | 0.0512 | 0.1395 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.1684 | -0.0484 | -0.1477 | 0.0069 | 0.0226 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.1535) | (0.3616) | (0.3987) | (0.0107) | (0.0180) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 1.4032 | 10.8529 | 14.4870 | 0.0584 | 0.1652 |

**Panel B: Productive Activities**

**B: Productive Activities**
|  | (1) “Work” hours | (2) First activity | (3) Last activity | (4) Unusual activity (10th %tile) | (5) Unusual activity (25th %tile) |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated ×Post | 0.0346 | 0.0159 | 0.0083 | -0.0004 | -0.0010 |
| Overall (N = 290,864) Treated ×Post (SE) | (0.0428) | (0.2032) | (0.2017) | (0.0032) | (0.0053) |
| Overall (N = 290,864) Dep. var. mean | 0.7395 | 11.4108 | 14.6531 | 0.0374 | 0.0955 |
| Less experienced (N = 149,680) Treated×Post | 0.1200** | -0.2090 | -0.0059 | 0.0031 | 0.0082 |
| Less experienced (N = 149,680) Treated×Post (SE) | (0.0567) | (0.2848) | (0.2782) | (0.0045) | (0.0073) |
| Less experienced (N = 149,680) Dep. var. mean | 0.6884 | 11.7987 | 14.7975 | 0.0383 | 0.0946 |
| Experienced (N = 141,184) Treated ×Post | -0.0591 | 0.2347 | 0.0107 | -0.0043 | -0.0110 |
| Experienced (N = 141,184) Treated ×Post (SE) | (0.0651) | (0.2906) | (0.2937) | (0.0045) | (0.0077) |
| Experienced (N = 141,184) Dep. var. mean | 0.7937 | 11.0049 | 14.5019 | 0.0365 | 0.0965 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.0822 | 0.0431 | -0.2626 | -0.0041 | 0.0075 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | (0.1296) | (0.4233) | (0.4664) | (0.0086) | (0.0150) |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.9935 | 10.8366 | 14.4380 | 0.0416 | 0.1147 |

*Notes:* All specifications include user–fixed effects, day-of-the-week–fixed effects, and a linear time trend for control and treatment group. “Productive activities” comprise: PullRequestEvent, PullRequestReviewEvent, PullRequestReviewCommentEvent, PushEvent, ReleaseEvent, CreateEvent, IssueEvent. The number of observations is depicted in parentheses after each sample definition. For first and last activity only users with at least one activity on the day are included; the number of observations for the “overall”, “less experienced”, “experienced”, and “pkg. contributor” sample in Panel A, respectively, Panel B are 43,868, 40,672, 84,540, 17,802 and 30,717, 32,135, 62,852, 12,663. Robust standard errors in parentheses are clustered on the user-level: *p <0.1, **p <0.05, ***p <0.01.

### Table C.8 (p. 42) — Table C.8: Effect of ChatGPT Ban accounting for Multiple Hypothesis Testing

Cells found on the page: 60/60 (table_cells).

**Panel A: Output Quantity and Quality**

**A: Output Quantity and Quality**
|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated×Post | 0.0062 | 0.0102 | 0.0090 | -0.0045** | 0.0045 |
| Overall (N = 290,864) Treated×Post (SE) | [0.960] | [0.602] | [0.823] | [0.083] | [0.426] |
| Overall (N = 290,864) Dep. var. mean | 0.2314 | 0.2283 | 0.2624 | 0.0142 | 0.0359 |
| Less experienced (N = 149,680) Treated×Post | 0.0193* | 0.0216** | 0.0203* | -0.0017 | 0.0118*** |
| Less experienced (N = 149,680) Treated×Post (SE) | [0.179] | [0.085] | [0.157] | [0.960] | [0.000] |
| Less experienced (N = 149,680) Dep. var. mean | 0.2339 | 0.2316 | 0.2519 | 0.0089 | 0.0258 |
| Experienced (N = 141,184) Treated×Post | -0.0079 | -0.0020 | -0.0030 | -0.0077* | -0.0034 |
| Experienced (N = 141,184) Treated×Post (SE) | [0.960] | [0.999] | [0.998] | [0.110] | [0.971] |
| Experienced (N = 141,184) Dep. var. mean | 0.2287 | 0.2249 | 0.2734 | 0.0198 | 0.0467 |
| Pkg. contributor (N = 47,328) Treated×Post | 0.0181 | 0.0164 | 0.0270 | -0.0151* | 0.0113 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | [0.945] | [0.960] | [0.710] | [0.179] | [0.835] |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.2688 | 0.2644 | 0.3312 | 0.0267 | 0.0615 |

**Panel B: Task Choice and Complexity**

**B: Task Choice and Complexity**
|  | (1) PR opened | (2) Avg. lines added per opened PR | (3) Avg. lines added per merged PR | (4) Easy issue closed | (5) Interactive Activity |
|---|---|---|---|---|---|
| Overall (N = 290,864) Treated×Post | 0.0000 | -0.0039 | 0.0220 | -0.0004 | 0.0006 |
| Overall (N = 290,864) Treated×Post (SE) | [0.999] | [0.998] | [0.311] | [0.956] | [0.999] |
| Overall (N = 290,864) Dep. var. mean | 0.0402 | 0.1581 | 0.1439 | 0.0007 | 0.0637 |
| Less experienced (N = 149,680) Treated×Post | 0.0040 | 0.0211 | 0.0456*** | -0.0004 | 0.0037 |
| Less experienced (N = 149,680) Treated×Post (SE) | [0.898] | [0.823] | [0.004] | [0.823] | [0.960] |
| Less experienced (N = 149,680) Dep. var. mean | 0.0315 | 0.1358 | 0.1148 | 0.0005 | 0.0340 |
| Experienced (N = 141,184) Treated×Post | -0.0046 | -0.0324 | -0.0031 | -0.0003 | -0.0028 |
| Experienced (N = 141,184) Treated×Post (SE) | [0.960] | [0.581] | [0.999] | [0.996] | [0.996] |
| Experienced (N = 141,184) Dep. var. mean | 0.0494 | 0.1817 | 0.1749 | 0.0009 | 0.0953 |
| Pkg. contributor (N = 47,328) Treated×Post | -0.0221* | -0.0933* | 0.0226 | -0.0021* | 0.0127 |
| Pkg. contributor (N = 47,328) Treated×Post (SE) | [0.132] | [0.109] | [0.989] | [0.126] | [0.960] |
| Pkg. contributor (N = 47,328) Dep. var. mean | 0.0661 | 0.2356 | 0.2210 | 0.0014 | 0.1393 |

*Notes:* All specifications include user–fixed effects, day-of-the-week–fixed effects, and a linear time trend for the control and treatment group. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). The Romano–Wolf p-values adjusted for multiple hypothesis testing are presented in brackets and calculated with the resampled null distribution from 1000 bootstrap samples with the Stata command rwolf (Clarke et al., 2020). Robust standard errors are clustered on the user-level: *p <0.1, **p <0.05, ***p <0.01.

### Table D.1 (p. 43) — Table D.1: Descriptive Statistics

Cells found on the page: 60/60 (table_cells).

**Panel A - Repo-User-Day–Level (N = 239,912)**

**A - Repo-User-Day–Level (N = 239,912)**
|  | Overall (N = 4,627×11,938) Mean | Overall (N = 4,627×11,938) SD | Less experienced (N = 3,315×4,566) Mean | Less experienced (N = 3,315×4,566) SD | Experienced (N = 4,294×7,372) Mean | Experienced (N = 4,294×7,372) SD | Pkg. contributor (N = 3,006×2,902) Mean | Pkg. contributor (N = 3,006×2,902) SD |
|---|---|---|---|---|---|---|---|---|
| Output | 0.0116 | 0.1069 | 0.0080 | 0.0889 | 0.0136 | 0.1158 | 0.0171 | 0.1296 |
| Output (Shen, 2023) | 0.0108 | 0.1036 | 0.0075 | 0.0860 | 0.0128 | 0.1122 | 0.0163 | 0.1264 |
| Output (Holub and Thies, 2023) | 0.0279 | 0.1647 | 0.0192 | 0.1373 | 0.0327 | 0.1780 | 0.0405 | 0.1971 |
| Issue closed | 0.0024 | 0.0492 | 0.0014 | 0.0376 | 0.0030 | 0.0546 | 0.0034 | 0.0580 |
| PR merge ratio | 0.0030 | 0.0542 | 0.0013 | 0.0358 | 0.0039 | 0.0621 | 0.0047 | 0.0679 |
| PR opened | 0.0054 | 0.0734 | 0.0041 | 0.0641 | 0.0061 | 0.0780 | 0.0080 | 0.0890 |
| Avg. lines added per opened PR | 0.0170 | 0.2762 | 0.0134 | 0.2494 | 0.0190 | 0.2902 | 0.0238 | 0.3190 |
| Avg. lines added per merged PR | 0.0104 | 0.2167 | 0.0047 | 0.1483 | 0.0135 | 0.2469 | 0.0153 | 0.2541 |
| Easy issue closed | 0.0001 | 0.0094 | 0.0000 | 0.0034 | 0.0001 | 0.0114 | 0.0001 | 0.0089 |
| Interactive Activity | 0.0193 | 0.1377 | 0.0127 | 0.1120 | 0.0230 | 0.1500 | 0.0285 | 0.1663 |

**Panel B - User–Level (N = 11,938)**

**B - User–Level (N = 11,938)**
|  | Mean | SD | Min | Median | Max |
|---|---|---|---|---|---|
| User creation year | 2015.37 | 3.51 | 2009 | 2015 | 2023 |
| Experienced | 0.62 | 0.49 | 0 | 1 | 1 |
| Pkg. contributions | 78.06 | 563.84 | 0 | 0 | 19514 |
| Pkg. owner | 0.07 | 0.26 | 0 | 0 | 1 |
| Followers | 49.65 | 300.24 | 0 | 12 | 17421 |
| Following | 36.54 | 313.69 | 0 | 11 | 28300 |
| Repositories | 40.40 | 78.31 | 0 | 23 | 3900 |
| Total events | 2.89 | 7.47 | 0 | 1 | 98 |

*Notes:* Panel A presents descriptive statistics for the baseline sample period Pre 27-30.03 – Post 03-06.04. The “Less experienced” sample includes all GitHub user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of unique GitHub user accounts for the entire repository×user sample (“Overall”) and each of the subsamples is presented in parentheses below. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Panel B provides information on the individual characteristics of all GitHub user accounts in the repository×user sample.

### Table D.2 (p. 44) — Table D.2: Effect of ChatGPT Ban on GitHub Output at the Repository-Level

Cells found on the page: 60/60 (table_cells).

**Panel A: Output Quantity and Quality**

**A: Output Quantity and Quality**
|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 239,912) Treated ×Post | -0.0010 | -0.0007 | 0.0029* | -0.0007 | -0.0002 |
| Overall (N = 239,912) Treated ×Post (SE) | (0.0010) | (0.0010) | (0.0016) | (0.0005) | (0.0005) |
| Overall (N = 239,912) Dep. var. mean | 0.0116 | 0.0108 | 0.0279 | 0.0024 | 0.0030 |
| Less experienced (N = 86,200) Treated×Post | 0.0019 | 0.0014 | 0.0047** | 0.0007 | 0.0014*** |
| Less experienced (N = 86,200) Treated×Post (SE) | (0.0015) | (0.0014) | (0.0022) | (0.0006) | (0.0005) |
| Less experienced (N = 86,200) Dep. var. mean | 0.0080 | 0.0075 | 0.0192 | 0.0014 | 0.0013 |
| Experienced (N = 153,712) Treated ×Post | -0.0027** | -0.0019 | 0.0018 | -0.0016** | -0.0011 |
| Experienced (N = 153,712) Treated ×Post (SE) | (0.0014) | (0.0013) | (0.0022) | (0.0007) | (0.0007) |
| Experienced (N = 153,712) Dep. var. mean | 0.0136 | 0.0128 | 0.0327 | 0.0030 | 0.0039 |
| Pkg. contributor (N = 63,064) Treated×Post | -0.0036 | -0.0021 | 0.0011 | -0.0025** | 0.0001 |
| Pkg. contributor (N = 63,064) Treated×Post (SE) | (0.0025) | (0.0024) | (0.0036) | (0.0012) | (0.0011) |
| Pkg. contributor (N = 63,064) Dep. var. mean | 0.0171 | 0.0163 | 0.0405 | 0.0034 | 0.0047 |

**Panel B: Task Choice and Complexity**

**B: Task Choice and Complexity**
|  | (1) PR opened | (2) Avg. lines added per opened PR | (3) Avg. lines added per merged PR | (4) Easy issue closed | (5) Interactive Activity |
|---|---|---|---|---|---|
| Overall (N = 239,912) Treated ×Post | 0.0008 | 0.0022 | -0.0008 | 0.0001 | 0.0027** |
| Overall (N = 239,912) Treated ×Post (SE) | (0.0007) | (0.0027) | (0.0020) | (0.0001) | (0.0013) |
| Overall (N = 239,912) Dep. var. mean | 0.0054 | 0.0170 | 0.0104 | 0.0001 | 0.0193 |
| Less experienced (N = 86,200) Treated×Post | 0.0019* | 0.0059 | 0.0073*** | 0.0000 | 0.0028 |
| Less experienced (N = 86,200) Treated×Post (SE) | (0.0011) | (0.0044) | (0.0024) | (0.0000) | (0.0018) |
| Less experienced (N = 86,200) Dep. var. mean | 0.0041 | 0.0134 | 0.0047 | 0.0000 | 0.0127 |
| Experienced (N = 153,712) Treated ×Post | 0.0001 | 0.0002 | -0.0058** | 0.0001 | 0.0026 |
| Experienced (N = 153,712) Treated ×Post (SE) | (0.0010) | (0.0034) | (0.0029) | (0.0002) | (0.0018) |
| Experienced (N = 153,712) Dep. var. mean | 0.0061 | 0.0190 | 0.0135 | 0.0001 | 0.0230 |
| Pkg. contributor (N = 63,064) Treated×Post | 0.0003 | -0.0030 | -0.0015 | -0.0002 | 0.0031 |
| Pkg. contributor (N = 63,064) Treated×Post (SE) | (0.0016) | (0.0058) | (0.0043) | (0.0002) | (0.0031) |
| Pkg. contributor (N = 63,064) Dep. var. mean | 0.0080 | 0.0238 | 0.0153 | 0.0001 | 0.0285 |

*Notes:* All specifications include repository× user fixed effects and day-of-the-week–fixed effects. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Robust standard errors in parentheses are clustered on the repositorytimesuser-level: *p <0.1, **p <0.05, ***p <0.01.

### Table D.3 (p. 45) — Table D.3: Effect of ChatGPT Ban on PyPI Repository Contributors’ Output

Cells found on the page: 60/60 (table_cells).

|  | (1) Output | (2) Output (Shen, 2023) | (3) Output (Holub & Thies, 2023) | (4) Issue closed | (5) PR merge ratio |
|---|---|---|---|---|---|
| Overall (N = 33,512) Treated×Post | -0.0042** | -0.0022 | -0.0007 | -0.0021** | -0.0011 |
| Overall (N = 33,512) Treated×Post (SE) | (0.0021) | (0.0021) | (0.0040) | (0.0009) | (0.0007) |
| Overall (N = 33,512) Dep. var. mean | 0.0078 | 0.0073 | 0.0227 | 0.0016 | 0.0016 |
| Less experienced (N = 12,784) Treated×Post | -0.0004 | 0.0017 | 0.0027 | -0.0019* | 0.0004 |
| Less experienced (N = 12,784) Treated×Post (SE) | (0.0029) | (0.0028) | (0.0057) | (0.0010) | (0.0007) |
| Less experienced (N = 12,784) Dep. var. mean | 0.0055 | 0.0052 | 0.0173 | 0.0007 | 0.0003 |
| Experienced (N = 20,728) Treated×Post | -0.0069** | -0.0048* | -0.0031 | -0.0023* | -0.0021* |
| Experienced (N = 20,728) Treated×Post (SE) | (0.0029) | (0.0029) | (0.0056) | (0.0013) | (0.0011) |
| Experienced (N = 20,728) Dep. var. mean | 0.0093 | 0.0086 | 0.0261 | 0.0022 | 0.0023 |
| Pkg. contributor (N = 11,392) Treated×Post | -0.0060 | -0.0024 | 0.0057 | -0.0037** | -0.0025 |
| Pkg. contributor (N = 11,392) Treated×Post (SE) | (0.0042) | (0.0042) | (0.0082) | (0.0019) | (0.0017) |
| Pkg. contributor (N = 11,392) Dep. var. mean | 0.0121 | 0.0123 | 0.0364 | 0.0011 | 0.0020 |

*Notes:* All specifications include repository×user fixed effects and day-of-the-week–fixed effects. The “Less experienced” sample includes all Github user accounts created after or in 2017 (median), while the “Experienced” sample comprises all GitHub user accounts created before 2017. The “Pkg. contributor” sample comprises all GitHub user accounts that are the owner and/or contributor to a (analytical) programming package repository. The number of observations is depicted in parentheses after each sample definition. A log plus one transformation is applied to Avg. lines added per PR(opened or merged). Robust standard errors in parentheses are clustered on the repositorytimesuser-level: *p <0.1, **p <0.05, ***p <0.01.

### Figure 1 (p. 22) — Figure 1: Less Experienced Users – Event-Study Estimates

Event-study estimates across outcomes for 'less experienced' GitHub user accounts

### Figure A.1 (p. 24) — Figure A.1: Time Line

Timing of the events

### Figure B.1 (p. 25) — Figure B.1: GitHub User Profile

GitHub User Profile scrape example

### Figure C.1 (p. 30) — Figure C.1: Distribution of Output Quantities

Daily counts of each action type

### Figure C.2 (p. 31) — Figure C.2: Distribution of Activity across Hours of the Day in Italy Pre-/Post-ChatGPT–Ban

Distribution of activity in Italy

### Figure C.3 (p. 32) — Figure C.3: Distribution of Activity across Hours of the Day in Control Group Pre-/Post-ChatGPT–Ban

Distribution of activity in Control Group

### Figure C.4 (p. 35) — Figure C.4: Experienced Users – Event-Study Estimates

Event-study estimates for experienced users

### Figure C.5 (p. 36) — Figure C.5: Pkg. Contributors – Event-Study Estimates

Event-study estimates for pkg contributors

### Figure C.6 (p. 41) — Figure C.6: “Leave-One-Out” Analysis

Leave-One-Out estimates

### Figure E.1 (p. 47) — Figure E.1: Panel Structure of Google Trends and TOR Data

Panel Structure

### Figure E.2 (p. 48) — Figure E.2: Effect of ChatGPT Ban on Ban Circumvention Technology

Effect on VPN queries and TOR usage

### Numbers stated in the text

- p. 4 ✓ “For this group of users, the likelihood that we observe any output-related activity on GitHub is approximately 10% higher for the two business days following the ban.” — Effect of ChatGPT ban on output-related activity of less experienced users
- p. 9 ✓ “Our final list of package contributors and owners comprises 483 , 855 unique GitHub user accounts, of which 5 , 916 are part of our baseline sample.” — Number of unique GitHub user accounts in the baseline sample
- p. 24 ✓ “The estimated effect on April 3 is sizeable: the share of searches on VPNs increases by 52.2 percentage points.” — Increase in share of searches on VPNs on April 3
- p. 24 ✓ “On average, the share of queries on VPNs was 20.6 percentage points higher in Italy over the workweek.” — Average increase in share of queries on VPNs in Italy
- p. 24 ✓ “Usage of TOR bridges remained elevated for the entire workweek, with an increase in user numbers—on average—of approximately 9.4 percentage points.” — Increase in TOR bridge users

## c. The estimates mapped to the estimands

### E_T1_O1_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O1_full_1 | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.2314 |  |  |  |  | 290864 | 0.0062 | 0.0062 | difference_in_differences | proportion | 0.0076 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O1_full_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.2314 |  |  |  |  | 290864 | 0.0116*** | 0.0116 | difference_in_differences | proportion | 0.0043 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O1_full_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.2314 |  |  |  |  | 290864 | 0.0062 | 0.0062 | difference_in_differences | proportion | 0.0076 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O1_full_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.2314 |  |  |  |  | 290864 | 0.0062 | 0.0062 | difference_in_differences | proportion |  |  | 0.96 | [0.960] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O1_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O2_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Output (Shen, 2023), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O2_full_1 | main | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.2283 |  |  |  |  | 290864 | 0.0102 | 0.0102 | difference_in_differences | proportion | 0.0075 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O2_full_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.2283 |  |  |  |  | 290864 | 0.0128*** | 0.0128 | difference_in_differences | proportion | 0.0042 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O2_full_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.2283 |  |  |  |  | 290864 | 0.0102 | 0.0102 | difference_in_differences | proportion | 0.0075 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O2_full_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.2283 |  |  |  |  | 290864 | 0.0102 | 0.0102 | difference_in_differences | proportion |  |  | 0.602 | [0.602] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O2_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O3_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Output (Holub & Thies, 2023), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O3_full_1 | main | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.2624 |  |  |  |  | 290864 | 0.0090 | 0.009 | difference_in_differences | proportion | 0.008 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O3_full_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.2624 |  |  |  |  | 290864 | 0.0147*** | 0.0147 | difference_in_differences | proportion | 0.0045 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O3_full_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.2624 |  |  |  |  | 290864 | 0.0090 | 0.009 | difference_in_differences | proportion | 0.008 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O3_full_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.2624 |  |  |  |  | 290864 | 0.0090 | 0.009 | difference_in_differences | proportion |  |  | 0.823 | [0.823] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O3_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O4_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Issue closed, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O4_full_1 | main | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.0142 |  |  |  |  | 290864 | -0.0045** | -0.0045 | difference_in_differences | proportion | 0.0022 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O4_full_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.0142 |  |  |  |  | 290864 | -0.0005 | -0.0005 | difference_in_differences | proportion | 0.0011 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O4_full_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.0142 |  |  |  |  | 290864 | -0.0045** | -0.0045 | difference_in_differences | proportion | 0.0022 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O4_full_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.0142 |  |  |  |  | 290864 | -0.0045** | -0.0045 | difference_in_differences | proportion |  |  | 0.083 | [0.083] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O4_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O5_full — In Task_1, Access to ChatGPT versus ChatGPT ban on PR merge ratio, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O5_full_1 | main | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.0359 |  |  |  |  | 290864 | 0.0045 | 0.0045 | difference_in_differences | proportion | 0.003 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O5_full_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.0359 |  |  |  |  | 290864 | 0.0056*** | 0.0056 | difference_in_differences | proportion | 0.0015 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O5_full_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.0359 |  |  |  |  | 290864 | 0.0045 | 0.0045 | difference_in_differences | proportion | 0.003 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O5_full_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.0359 |  |  |  |  | 290864 | 0.0045 | 0.0045 | difference_in_differences | proportion |  |  | 0.426 | [0.426] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O5_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O6_full — In Task_1, Access to ChatGPT versus ChatGPT ban on PR opened, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O6_full_1 | main | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.0402 |  |  |  |  | 290864 | 0.0000 | 0.0 | difference_in_differences | proportion | 0.0034 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O6_full_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.0402 |  |  |  |  | 290864 | 0.0035** | 0.0035 | difference_in_differences | proportion | 0.0017 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O6_full_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.0402 |  |  |  |  | 290864 | 0.0000 | 0.0 | difference_in_differences | proportion | 0.0034 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O6_full_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.0402 |  |  |  |  | 290864 | 0.0000 | 0.0 | difference_in_differences | proportion |  |  | 0.999 | [0.999] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O6_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O7_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Avg. lines added per opened PR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O7_full_1 | main | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.1581 |  |  |  |  | 290864 | -0.0039 | -0.0039 | difference_in_differences | log points | 0.0148 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O7_full_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.1581 |  |  |  |  | 290864 | 0.0180** | 0.018 | difference_in_differences | log points | 0.0078 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O7_full_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.1581 |  |  |  |  | 290864 | -0.0039 | -0.0039 | difference_in_differences | log points | 0.0148 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O7_full_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.1581 |  |  |  |  | 290864 | -0.0039 | -0.0039 | difference_in_differences | log points |  |  | 0.998 | [0.998] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O7_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O8_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Avg. lines added per merged PR, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O8_full_1 | main | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.1439 |  |  |  |  | 290864 | 0.0220 | 0.022 | difference_in_differences | log points | 0.0135 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O8_full_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.1439 |  |  |  |  | 290864 | 0.0249*** | 0.0249 | difference_in_differences | log points | 0.007 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O8_full_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.1439 |  |  |  |  | 290864 | 0.0220 | 0.022 | difference_in_differences | log points | 0.0135 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O8_full_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.1439 |  |  |  |  | 290864 | 0.0220 | 0.022 | difference_in_differences | log points |  |  | 0.311 | [0.311] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O8_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O9_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Easy issue closed, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O9_full_1 | main | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.0007 |  |  |  |  | 290864 | -0.0004 | -0.0004 | difference_in_differences | proportion | 0.0004 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O9_full_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.0007 |  |  |  |  | 290864 | 0.0002 | 0.0002 | difference_in_differences | proportion | 0.0002 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O9_full_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.0007 |  |  |  |  | 290864 | -0.0004 | -0.0004 | difference_in_differences | proportion | 0.0004 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O9_full_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.0007 |  |  |  |  | 290864 | -0.0004 | -0.0004 | difference_in_differences | proportion |  |  | 0.956 | [0.956] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O9_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O10_full — In Task_1, Access to ChatGPT versus ChatGPT ban on Interactive Activity, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O10_full_1 | main | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.0637 |  |  |  |  | 290864 | 0.0006 | 0.0006 | difference_in_differences | proportion | 0.0043 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O10_full_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.0637 |  |  |  |  | 290864 | 0.0011 | 0.0011 | difference_in_differences | proportion | 0.0022 |  |  |  |  | user-level | p. 33 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O10_full_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.0637 |  |  |  |  | 290864 | 0.0006 | 0.0006 | difference_in_differences | proportion | 0.0043 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post” |  |
| E_T1_O10_full_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.0637 |  |  |  |  | 290864 | 0.0006 | 0.0006 | difference_in_differences | proportion |  |  | 0.999 | [0.999] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post” |  |

*Why E_T1_O10_full_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O1_less — In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O1_less_1 | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.2339 |  |  |  |  | 149680 | 0.0193* | 0.0193 | difference_in_differences | proportion | 0.0107 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post” |  |
| E_T1_O1_less_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | Difference-in-differences without linear time-trends |  | 0.2339 |  |  |  |  | 149680 | 0.0177*** | 0.0177 | difference_in_differences | proportion | 0.0061 |  |  |  |  | user-level | p. 33 ✓ “Less experienced (N = 149,680) Treated×Post” |  |
| E_T1_O1_less_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | Difference-in-differences with country-specific linear time-trends |  | 0.2339 |  |  |  |  | 149680 | 0.0193* | 0.0193 | difference_in_differences | proportion | 0.0107 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post” |  |
| E_T1_O1_less_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.2339 |  |  |  |  | 149680 | 0.0193* | 0.0193 | difference_in_differences | proportion |  |  | 0.179 | [0.179] |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post” |  |
| E_T1_O1_less_5 | supporting | text | Difference in output-related activity likelihood for the two business days following the ban |  |  |  |  |  |  |  | 10 | 10.0 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “For this group of users, the likelihood that we observe any output-related activity on GitHub is approximately 10% higher for the two business days following the ban.” |  |

*Why E_T1_O1_less_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O1_exp — In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O1_exp_1 | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.2287 |  |  |  |  | 141184 | -0.0079 | -0.0079 | difference_in_differences | proportion | 0.0107 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post” |  |
| E_T1_O1_exp_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post | Difference-in-differences without linear time-trends |  | 0.2287 |  |  |  |  | 141184 | 0.0052 | 0.0052 | difference_in_differences | proportion | 0.0059 |  |  |  |  | user-level | p. 33 ✓ “Experienced (N = 141,184) Treated ×Post” |  |
| E_T1_O1_exp_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post | Difference-in-differences with country-specific linear time-trends |  | 0.2287 |  |  |  |  | 141184 | -0.0079 | -0.0079 | difference_in_differences | proportion | 0.0107 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post” |  |
| E_T1_O1_exp_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.2287 |  |  |  |  | 141184 | -0.0079 | -0.0079 | difference_in_differences | proportion |  |  | 0.96 | [0.960] |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why E_T1_O1_exp_1 is the main estimate:* Main text table with the preferred specification.

### E_T1_O1_pkg — In Task_1, Access to ChatGPT versus ChatGPT ban on Output, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_O1_pkg_1 | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | Difference-in-differences with user fixed effects, day-of-the-week fixed effects, and a linear time trend |  | 0.2688 |  |  |  |  | 47328 | 0.0181 | 0.0181 | difference_in_differences | proportion | 0.0205 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |
| E_T1_O1_pkg_2 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | Difference-in-differences without linear time-trends |  | 0.2688 |  |  |  |  | 47328 | 0.0148 | 0.0148 | difference_in_differences | proportion | 0.0109 |  |  |  |  | user-level | p. 33 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |
| E_T1_O1_pkg_3 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | Difference-in-differences with country-specific linear time-trends |  | 0.2688 |  |  |  |  | 47328 | 0.0181 | 0.0181 | difference_in_differences | proportion | 0.0205 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |
| E_T1_O1_pkg_4 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | Difference-in-differences accounting for Multiple Hypothesis Testing |  | 0.2688 |  |  |  |  | 47328 | 0.0181 | 0.0181 | difference_in_differences | proportion |  |  | 0.945 | [0.945] |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why E_T1_O1_pkg_1 is the main estimate:* Main text table with the preferred specification.

### E_T2_O1_full — In Task_2, Access to ChatGPT versus ChatGPT ban on Output, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T2_O1_full_1 | main | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 239,912) Treated ×Post | Difference-in-differences with repository x user fixed effects and day-of-the-week fixed effects |  | 0.0116 |  |  |  |  | 239912 | -0.0010 | -0.001 | difference_in_differences | proportion | 0.001 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall (N = 239,912) Treated ×Post” |  |

*Why E_T2_O1_full_1 is the main estimate:* Main table for the repository-user-level task.

### E_T3_O1_exp — In Task_3, Access to ChatGPT versus ChatGPT ban on Output, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T3_O1_exp_1 | main | Table D.3, col (1) Output, row Experienced (N = 20,728) Treated×Post | Difference-in-differences with repository x user fixed effects and day-of-the-week fixed effects |  | 0.0093 |  |  |  |  | 20728 | -0.0069** | -0.0069 | difference_in_differences | proportion | 0.0029 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Experienced (N = 20,728) Treated×Post” |  |

*Why E_T3_O1_exp_1 is the main estimate:* Main table for PyPI repository contributors' output task.

### E_T4_vpn — In Task_4, Access to ChatGPT versus ChatGPT ban on VPN searches, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_vpn_1 | main | text | Generalized synthetic control ATT over the workweek |  |  |  |  |  |  |  | 20.6 | 20.6 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 24 ✓ “On average, the share of queries on VPNs was 20.6 percentage points higher in Italy over the workweek.” |  |
| E_T4_vpn_2 | supporting | text | Generalized synthetic control ATT for a specific date (April 3) |  |  |  |  |  |  |  | 52.2 | 52.2 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 24 ✓ “The estimated effect on April 3 is sizeable: the share of searches on VPNs increases by 52.2 percentage points.” |  |

*Why E_T4_vpn_1 is the main estimate:* Average text estimate describing the effect of the ban over the entire workweek.

### E_T4_tor — In Task_4, Access to ChatGPT versus ChatGPT ban on TOR bridge users, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T4_tor_1 | main | text | Generalized synthetic control ATT over the workweek |  |  |  |  |  |  |  | 9.4 | 9.4 | difference_in_differences | percentage points |  |  |  |  |  |  | p. 24 ✓ “Usage of TOR bridges remained elevated for the entire workweek, with an increase in user numbers—on average—of approximately 9.4 percentage points.” |  |

*Why E_T4_tor_1 is the main estimate:* Only text estimate providing a specific number for this task.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Rows 'Less experienced', 'Experienced', 'Pkg. contributor' in columns (2) through (5) of Panel A and columns (1) through (5) of Panel B: Effect of ChatGPT ban on outcomes O2-O10 for subgroups Less experienced, Experienced, Pkg. contributor
- Table C.2, Rows 'Less experienced', 'Experienced', 'Pkg. contributor' in all columns except (1) Output: Effect of ChatGPT ban on outcomes O2-O10 for subgroups Less experienced, Experienced, Pkg. contributor
- Table C.3, Rows 'Less experienced', 'Experienced', 'Pkg. contributor' in all columns except (1) Output: Effect of ChatGPT ban on outcomes O2-O10 for subgroups Less experienced, Experienced, Pkg. contributor
- Table C.8, Rows 'Less experienced', 'Experienced', 'Pkg. contributor' in all columns except (1) Output: Effect of ChatGPT ban on outcomes O2-O10 for subgroups Less experienced, Experienced, Pkg. contributor
- Table C.4, All treatment effect rows ('Treated x Post') in all columns of Panel A and Panel B: Effect of ChatGPT ban on alternative and intensive margin outcomes for all subgroups
- Table C.5, All treatment effect rows ('Treated x Post') in all columns of Panel A and Panel B: Placebo effect of ChatGPT ban in calendar week prior to ban for all outcomes and subgroups
- Table C.6, All treatment effect rows ('Treated x Post') in all columns of Panel A and Panel B: Placebo effect of ChatGPT ban in calendar week prior to Easter 2022 for all outcomes and subgroups
- Table C.7, All treatment effect rows ('Treated x Post') in all columns of Panel A and Panel B: Effect of ChatGPT ban on working activity outcomes for all subgroups
- Table D.2, Row 'Overall' in all columns except (1) Output; rows 'Less experienced', 'Experienced', 'Pkg. contributor' in all columns: Effect of ChatGPT ban on outcomes O2-O10 for full sample, and O1-O10 for other subgroups in repository-level analysis
- Table D.3, Rows 'Overall', 'Less experienced', 'Pkg. contributor' in all columns; row 'Experienced' in columns (2) through (5): Effect of ChatGPT ban on outcomes O1-O10 for overall, less experienced, and pkg. contributor, and O2-O10 for experienced in PyPI repository analysis

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "difference_in_differences" (p. 10 ✓) |
| experimental_design | "within_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["online_platform_data"] (p. 8 ✓) |
| period_start_year | 2023 (p. 8 ✓) |
| period_start_month | 3 |
| period_end_year | 2023 (p. 8 ✓) |
| period_end_month | 4 |
| sample_size | 36358 (p. 28 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| preregistration_id | null |
| also_reported_in | "The Unintended Consequences of Censoring Digital Technology – Evidence from Italy’s ChatGPT Ban" (p. 1 ✓) |
| incentivized | "no" (p. 4 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["inequality"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The paper uses a natural experiment setting (the sudden ban of ChatGPT in Italy) to evaluate its effect on developer productivity." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "GitHub user-level output" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task 1 focuses on aggregated user-level activity across their repositories on GitHub." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 5 ✓) |
| sample_population | "GitHub users in Italy" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Blocked use of the ChatGPT chatbot." (p. 5 ✓) |
| arm_notes | "Represents the period/group where access to ChatGPT was banned by the Italian government." |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "GitHub users in Austria, France, and Spain and pre-ban Italy" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Austria", "France", "Italy", "Spain"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Access to generative artificial intelligence (AI) tools." (p. 2 ✓) |
| arm_notes | "Represents users who still have regular access to ChatGPT, either before the ban or in control countries." |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "GitHub repository-user-level output" |
| task_label | "programming" (p. 12 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task 2 repeats the programming analysis but at the repository-user-day level to include repository fixed effects." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 5 ✓) |
| sample_population | "GitHub users in Italy" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Blocked use of the ChatGPT chatbot." (p. 5 ✓) |
| arm_notes | "Represents the period/group where access to ChatGPT was banned." |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "GitHub users in Austria, France, and Spain and pre-ban Italy" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Austria", "France", "Italy", "Spain"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Access to generative artificial intelligence (AI) tools." (p. 2 ✓) |
| arm_notes | "Represents users who have regular access to ChatGPT." |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "PyPI Repository contributors' output" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Task 3 focuses strictly on highly complex official python package repositories." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 5 ✓) |
| sample_population | "GitHub users in Italy" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Blocked use of the ChatGPT chatbot." (p. 5 ✓) |
| arm_notes | "Represents the period/group where access to ChatGPT was banned." |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "GitHub users in Austria, France, and Spain and pre-ban Italy" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "mixed" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Austria", "France", "Italy", "Spain"] (p. 8 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Access to generative artificial intelligence (AI) tools." (p. 2 ✓) |
| arm_notes | "Represents users who have regular access to ChatGPT." |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Adaptation to ChatGPT Ban" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 24 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Task 4 captures the behavioral adaptation to the AI ban in Italy (using search trends and TOR user counts), rather than a specific work task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 5 ✓) |
| sample_population | "Internet users in Italy" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 24 ✓) |
| sample_expertise | "mixed" (p. 14 ✓) |
| sample_representativeness | "population_wide" (p. 24 ✓) |
| countries | ["Italy"] (p. 14 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Blocked use of the ChatGPT chatbot." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Internet users across the EU" (p. 24 ✓) |
| sample_population_type | "general_population" (p. 24 ✓) |
| sample_expertise | "mixed" (p. 24 ✓) |
| sample_representativeness | "population_wide" (p. 24 ✓) |
| countries | ["European Union"] (p. 24 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Access to generative artificial intelligence (AI) tools." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

## The assembled record and its checks

4 task(s), 8 arm(s), 75 result row(s) (17 reference-arm rows, 34 marked main). Quotes found: 265/265.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Output | full sample |  | reference | ✓ |  | 0.2314 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | full sample |  | main | ✓ |  |  |  | 0.0062 | 0.0076 |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | full sample |  | robustness |  |  |  |  | 0.0116*** | 0.0043 |  | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | full sample |  | robustness |  |  |  |  | 0.0062 | 0.0076 |  | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | full sample |  | robustness |  |  |  |  | 0.0062 |  | 0.96 | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Output (Shen, 2023) | full sample |  | reference | ✓ |  | 0.2283 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | full sample |  | main | ✓ |  |  |  | 0.0102 | 0.0075 |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | full sample |  | robustness |  |  |  |  | 0.0128*** | 0.0042 |  | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | full sample |  | robustness |  |  |  |  | 0.0102 | 0.0075 |  | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | full sample |  | robustness |  |  |  |  | 0.0102 |  | 0.602 | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Output (Holub & Thies, 2023) | full sample |  | reference | ✓ |  | 0.2624 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | full sample |  | main | ✓ |  |  |  | 0.0090 | 0.008 |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | full sample |  | robustness |  |  |  |  | 0.0147*** | 0.0045 |  | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | full sample |  | robustness |  |  |  |  | 0.0090 | 0.008 |  | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | full sample |  | robustness |  |  |  |  | 0.0090 |  | 0.823 | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Issue closed | full sample |  | reference | ✓ |  | 0.0142 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | full sample |  | main | ✓ |  |  |  | -0.0045** | 0.0022 |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | full sample |  | robustness |  |  |  |  | -0.0005 | 0.0011 |  | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | full sample |  | robustness |  |  |  |  | -0.0045** | 0.0022 |  | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | full sample |  | robustness |  |  |  |  | -0.0045** |  | 0.083 | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | PR merge ratio | full sample |  | reference | ✓ |  | 0.0359 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | full sample |  | main | ✓ |  |  |  | 0.0045 | 0.003 |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | full sample |  | robustness |  |  |  |  | 0.0056*** | 0.0015 |  | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | full sample |  | robustness |  |  |  |  | 0.0045 | 0.003 |  | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | full sample |  | robustness |  |  |  |  | 0.0045 |  | 0.426 | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | PR opened | full sample |  | reference | ✓ |  | 0.0402 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | full sample |  | main | ✓ |  |  |  | 0.0000 | 0.0034 |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | full sample |  | robustness |  |  |  |  | 0.0035** | 0.0017 |  | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | full sample |  | robustness |  |  |  |  | 0.0000 | 0.0034 |  | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | full sample |  | robustness |  |  |  |  | 0.0000 |  | 0.999 | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Avg. lines added per opened PR | full sample |  | reference | ✓ |  | 0.1581 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | full sample |  | main | ✓ |  |  |  | -0.0039 | 0.0148 |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | full sample |  | robustness |  |  |  |  | 0.0180** | 0.0078 |  | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | full sample |  | robustness |  |  |  |  | -0.0039 | 0.0148 |  | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | full sample |  | robustness |  |  |  |  | -0.0039 |  | 0.998 | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Avg. lines added per merged PR | full sample |  | reference | ✓ |  | 0.1439 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | full sample |  | main | ✓ |  |  |  | 0.0220 | 0.0135 |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | full sample |  | robustness |  |  |  |  | 0.0249*** | 0.007 |  | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | full sample |  | robustness |  |  |  |  | 0.0220 | 0.0135 |  | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | full sample |  | robustness |  |  |  |  | 0.0220 |  | 0.311 | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Easy issue closed | full sample |  | reference | ✓ |  | 0.0007 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | full sample |  | main | ✓ |  |  |  | -0.0004 | 0.0004 |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | full sample |  | robustness |  |  |  |  | 0.0002 | 0.0002 |  | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | full sample |  | robustness |  |  |  |  | -0.0004 | 0.0004 |  | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | full sample |  | robustness |  |  |  |  | -0.0004 |  | 0.956 | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Interactive Activity | full sample |  | reference | ✓ |  | 0.0637 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | full sample |  | main | ✓ |  |  |  | 0.0006 | 0.0043 |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | full sample |  | robustness |  |  |  |  | 0.0011 | 0.0022 |  | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | full sample |  | robustness |  |  |  |  | 0.0006 | 0.0043 |  | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | full sample |  | robustness |  |  |  |  | 0.0006 |  | 0.999 | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Output | Less experienced |  | reference | ✓ |  | 0.2339 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | main | ✓ |  |  |  | 0.0193* | 0.0107 |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | robustness |  |  |  |  | 0.0177*** | 0.0061 |  | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | robustness |  |  |  |  | 0.0193* | 0.0107 |  | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | robustness |  |  |  |  | 0.0193* |  | 0.179 | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | supporting |  |  |  |  | 10 |  |  | text |
| T1 | C |  | Output | Experienced |  | reference | ✓ |  | 0.2287 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output | Experienced |  | main | ✓ |  |  |  | -0.0079 | 0.0107 |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output | Experienced |  | robustness |  |  |  |  | 0.0052 | 0.0059 |  | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output | Experienced |  | robustness |  |  |  |  | -0.0079 | 0.0107 |  | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output | Experienced |  | robustness |  |  |  |  | -0.0079 |  | 0.96 | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Output | Pkg. contributor |  | reference | ✓ |  | 0.2688 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output | Pkg. contributor |  | main | ✓ |  |  |  | 0.0181 | 0.0205 |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output | Pkg. contributor |  | robustness |  |  |  |  | 0.0148 | 0.0109 |  | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output | Pkg. contributor |  | robustness |  |  |  |  | 0.0181 | 0.0205 |  | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output | Pkg. contributor |  | robustness |  |  |  |  | 0.0181 |  | 0.945 | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post |
| T2 | C |  | Output | full sample |  | reference | ✓ |  | 0.0116 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Output | full sample |  | main | ✓ |  |  |  | -0.0010 | 0.001 |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 239,912) Treated ×Post |
| T3 | C |  | Output | Experienced |  | reference | ✓ |  | 0.0093 |  |  |  |  | Table D.3, col (1) Output, row Experienced (N = 20,728) Treated×Post |
| T3 | T1 | C | Output | Experienced |  | main | ✓ |  |  |  | -0.0069** | 0.0029 |  | Table D.3, col (1) Output, row Experienced (N = 20,728) Treated×Post |
| T4 | C |  | VPN searches | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | VPN searches | full sample |  | main | ✓ |  |  |  | 20.6 |  |  | text |
| T4 | T1 | C | VPN searches | full sample |  | supporting |  |  |  |  | 52.2 |  |  | text |
| T4 | C |  | TOR bridge users | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | TOR bridge users | full sample |  | main | ✓ |  |  |  | 9.4 |  |  | text |

### Checks: 70 failing, 177 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.2314 does not appear in its quote
- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = -0.0062 does not appear in its quote
- **fail** `tasks[0].results[2].effect:effect_value` number_not_in_quote: effect_value = -0.0116 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = -0.0062 does not appear in its quote
- **fail** `tasks[0].results[4].effect:effect_value` number_not_in_quote: effect_value = -0.0062 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.2283 does not appear in its quote
- **fail** `tasks[0].results[6].effect:effect_value` number_not_in_quote: effect_value = -0.0102 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = -0.0128 does not appear in its quote
- **fail** `tasks[0].results[8].effect:effect_value` number_not_in_quote: effect_value = -0.0102 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = -0.0102 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.2624 does not appear in its quote
- **fail** `tasks[0].results[11].effect:effect_value` number_not_in_quote: effect_value = -0.009 does not appear in its quote
- **fail** `tasks[0].results[12].effect:effect_value` number_not_in_quote: effect_value = -0.0147 does not appear in its quote
- **fail** `tasks[0].results[13].effect:effect_value` number_not_in_quote: effect_value = -0.009 does not appear in its quote
- **fail** `tasks[0].results[14].effect:effect_value` number_not_in_quote: effect_value = -0.009 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.0142 does not appear in its quote
- **fail** `tasks[0].results[16].effect:effect_value` number_not_in_quote: effect_value = 0.0045 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = 0.0005 does not appear in its quote
- **fail** `tasks[0].results[18].effect:effect_value` number_not_in_quote: effect_value = 0.0045 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = 0.0045 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.0359 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = -0.0045 does not appear in its quote
- **fail** `tasks[0].results[22].effect:effect_value` number_not_in_quote: effect_value = -0.0056 does not appear in its quote
- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = -0.0045 does not appear in its quote
- **fail** `tasks[0].results[24].effect:effect_value` number_not_in_quote: effect_value = -0.0045 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 0.0402 does not appear in its quote
- **fail** `tasks[0].results[26].effect:effect_value` number_not_in_quote: effect_value = -0.0 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = -0.0035 does not appear in its quote
- **fail** `tasks[0].results[28].effect:effect_value` number_not_in_quote: effect_value = -0.0 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = -0.0 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.1581 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.0039 does not appear in its quote
- **fail** `tasks[0].results[32].effect:effect_value` number_not_in_quote: effect_value = -0.018 does not appear in its quote
- **fail** `tasks[0].results[33].effect:effect_value` number_not_in_quote: effect_value = 0.0039 does not appear in its quote
- **fail** `tasks[0].results[34].effect:effect_value` number_not_in_quote: effect_value = 0.0039 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 0.1439 does not appear in its quote
- **fail** `tasks[0].results[36].effect:effect_value` number_not_in_quote: effect_value = -0.022 does not appear in its quote
- **fail** `tasks[0].results[37].effect:effect_value` number_not_in_quote: effect_value = -0.0249 does not appear in its quote
- **fail** `tasks[0].results[38].effect:effect_value` number_not_in_quote: effect_value = -0.022 does not appear in its quote
- **fail** `tasks[0].results[39].effect:effect_value` number_not_in_quote: effect_value = -0.022 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 0.0007 does not appear in its quote
- **fail** `tasks[0].results[41].effect:effect_value` number_not_in_quote: effect_value = 0.0004 does not appear in its quote
- **fail** `tasks[0].results[42].effect:effect_value` number_not_in_quote: effect_value = -0.0002 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = 0.0004 does not appear in its quote
- **fail** `tasks[0].results[44].effect:effect_value` number_not_in_quote: effect_value = 0.0004 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 0.0637 does not appear in its quote
- **fail** `tasks[0].results[46].effect:effect_value` number_not_in_quote: effect_value = -0.0006 does not appear in its quote
- **fail** `tasks[0].results[47].effect:effect_value` number_not_in_quote: effect_value = -0.0011 does not appear in its quote
- **fail** `tasks[0].results[48].effect:effect_value` number_not_in_quote: effect_value = -0.0006 does not appear in its quote
- **fail** `tasks[0].results[49].effect:effect_value` number_not_in_quote: effect_value = -0.0006 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 0.2339 does not appear in its quote
- **fail** `tasks[0].results[51].effect:effect_value` number_not_in_quote: effect_value = -0.0193 does not appear in its quote
- **fail** `tasks[0].results[52].effect:effect_value` number_not_in_quote: effect_value = -0.0177 does not appear in its quote
- **fail** `tasks[0].results[53].effect:effect_value` number_not_in_quote: effect_value = -0.0193 does not appear in its quote
- **fail** `tasks[0].results[54].effect:effect_value` number_not_in_quote: effect_value = -0.0193 does not appear in its quote
- **fail** `tasks[0].results[55].effect:effect_value` number_not_in_quote: effect_value = -9.090909090909092 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 0.2287 does not appear in its quote
- **fail** `tasks[0].results[57].effect:effect_value` number_not_in_quote: effect_value = 0.0079 does not appear in its quote
- **fail** `tasks[0].results[58].effect:effect_value` number_not_in_quote: effect_value = -0.0052 does not appear in its quote
- **fail** `tasks[0].results[59].effect:effect_value` number_not_in_quote: effect_value = 0.0079 does not appear in its quote
- **fail** `tasks[0].results[60].effect:effect_value` number_not_in_quote: effect_value = 0.0079 does not appear in its quote
- **fail** `tasks[0].results[61].stats:mean` number_not_in_quote: mean = 0.2688 does not appear in its quote
- **fail** `tasks[0].results[62].effect:effect_value` number_not_in_quote: effect_value = -0.0181 does not appear in its quote
- **fail** `tasks[0].results[63].effect:effect_value` number_not_in_quote: effect_value = -0.0148 does not appear in its quote
- **fail** `tasks[0].results[64].effect:effect_value` number_not_in_quote: effect_value = -0.0181 does not appear in its quote
- **fail** `tasks[0].results[65].effect:effect_value` number_not_in_quote: effect_value = -0.0181 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.0116 does not appear in its quote
- **fail** `tasks[1].results[1].effect:effect_value` number_not_in_quote: effect_value = 0.001 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.0093 does not appear in its quote
- **fail** `tasks[2].results[1].effect:effect_value` number_not_in_quote: effect_value = 0.0069 does not appear in its quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0076 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0043 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0076 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:p_value` number_on_page_not_in_quote: p_value = 0.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0075 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0042 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0075 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.602 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.0045 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:p_value` number_on_page_not_in_quote: p_value = 0.823 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0022 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0011 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0022 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.083 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.0015 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:p_value` number_on_page_not_in_quote: p_value = 0.426 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.0034 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.0017 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.0034 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.999 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.0148 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.0078 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.0148 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:p_value` number_on_page_not_in_quote: p_value = 0.998 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.0135 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.0135 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:p_value` number_on_page_not_in_quote: p_value = 0.311 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.0002 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.0004 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:p_value` number_on_page_not_in_quote: p_value = 0.956 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.0043 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.0022 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.0043 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:p_value` number_on_page_not_in_quote: p_value = 0.999 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.0061 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:p_value` number_on_page_not_in_quote: p_value = 0.179 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.0059 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:p_value` number_on_page_not_in_quote: p_value = 0.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:se` number_on_page_not_in_quote: se = 0.0205 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.0109 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:se` number_on_page_not_in_quote: se = 0.0205 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:p_value` number_on_page_not_in_quote: p_value = 0.945 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.001 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:se` number_on_page_not_in_quote: se = 0.0029 is on the cited page but not in the quote
- **warn** `estimates[E_T1_O1_full_1]` number_not_in_source_row: mean_ref = 0.2314 is not in the cited row “Overall (N = 290,864) Treated ×Post” nor its SE row
- **warn** `estimates[E_T1_O1_full_2]` number_not_in_source_row: mean_ref = 0.2314 is not in the cited row “Overall (N = 290,864) Treated ×Post” nor its SE row
- **warn** `estimates[E_T1_O1_full_3]` number_not_in_source_row: mean_ref = 0.2314 is not in the cited row “Overall (N = 290,864) Treated ×Post” nor its SE row
- **warn** `estimates[E_T1_O1_full_4]` number_not_in_source_row: mean_ref = 0.2314 is not in the cited row “Overall (N = 290,864) Treated×Post” nor its SE row
- **warn** `estimates[E_T1_O2_full_1]` number_not_in_source_row: mean_ref = 0.2283 is not in the cited row “Overall (N = 290,864) Treated ×Post” nor its SE row
- **warn** `estimates[E_T1_O2_full_2]` number_not_in_source_row: mean_ref = 0.2283 is not in the cited row “Overall (N = 290,864) Treated ×Post” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 2 of 2; outcomes 12 of 12
- estimands: 17 in both runs, 0 only here, 0 only in r2
- estimates: 58 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 16/16, arms 50/64
- design cells over 0 runs and the primary: 77 agree, 17 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[1].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[1].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[1].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[1].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[2].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[2].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[3].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[3].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also mixed (1)
- `tasks[3].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also mixed (1)
