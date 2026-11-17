# Split extraction, a trial — The Heterogeneous Productivity Effects of Generative AI (6e50e8745e1b)

Four passes run 2026-11-17 13:59 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 533,156 input and 317,879 output tokens, about $4.88. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | GitHub User-Level Analysis | Analysis of ChatGPT ban effect on user output. Excludes placebo tests in prior weeks. | GitHub users in Italy, Austria, France, and Spain | p. 8 ✓ “We access individual-level, real-time activity data from the GitHub Archive for GitHub users in Italy” |
| T2 | GitHub Repository-User-Level Analysis | Analysis of the ChatGPT ban effect on user output within specific repositories. | GitHub users working on multiple repositories | p. 13 ✓ “For a subset of users working on multiple repositories, we construct a new panel dataset at the user–repository–day level” |
| T3 | Country-level VPN and TOR usage | Analysis of the effect of the ChatGPT ban on VPN queries and TOR usage. | Internet users in 25 European Union countries | p. 24 ✓ “We collect daily data on the number of Google searches on the topic of “Virtual Private Networks” from Google Trends” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_after | ChatGPT ban | No access to ChatGPT due to ban | GitHub users in Italy post-ban |  |  | p. 4 ✓ “Italy’s sudden announcement of a ChatGPT ban as a natural experiment to examine the ban’s short-run effects” |
| T1 | T1, T2 |  |  | ChatGPT access | Access to ChatGPT | GitHub users in Austria, France, Spain, and Italy pre-ban | 36358 | p. 28 ✓ “Overall (N = 36,358)” | p. 8 ✓ “GitHub users in Italy (treatment) and Austria, France, and Spain (control) in the week prior to and that immediately after the ChatGPT ban” |
| C2 | T3 | yes | no_ai_after | ChatGPT ban (Country) | Subject to ChatGPT ban | Internet users in Italy post-ban |  |  | p. 24 ✓ “To estimate the average treatment effect of the ChatGPT ban on users from Italy” |
| T2 | T3 |  |  | ChatGPT access (Country) | Access to ChatGPT | Internet users in 24 EU control countries | 25 | p. 24 ✓ “all 25 countries in the European Union” | p. 24 ✓ “for all 25 countries in the European Union” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_out | Output | indicator | up | performance | output_count | productivity_time | worker | indicator for productive actions | p. 8 ✓ “aggregate Output limited to 'productive' actions” |
| o_out_sh | Output (Shen, 2023) | indicator | up | performance | output_count | productivity_time | worker | indicator for output actions | p. 8 ✓ “aggregate Output as defined by Shen (2023)” |
| o_out_ht | Output (Holub & Thies, 2023) | indicator | up | performance | output_count | productivity_time | worker | indicator for output actions | p. 8 ✓ “aggregate Output as defined by Holub and Thies (2023)” |
| o_iss | Issue closed | indicator | up | performance | output_count | productivity_time | worker | indicator for issue closed | p. 4 ✓ “resolving issues and debugging” |
| o_prm_r | PR merge ratio | ratio | up | performance | pass_rate | productivity_quality | output | merged PRs divided by closed PRs | p. 9 ✓ “PR merge ratio quantifying how many of a user’s suggested code edits were accepted” |
| o_pro | PR opened | indicator | up | performance | output_count | productivity_time | worker | indicator for PR opened | p. 9 ✗ “The second group gauges task choice and complexity and comprises PR opened” |
| o_ala_o | Avg. lines added per opened PR | log count | neutral | performance | other | other | output | average lines added per opened PR | p. 9 ✓ “Avg. lines added per opened PR” |
| o_ala_m | Avg. lines added per merged PR | log count | neutral | performance | other | other | output | average lines added per merged PR | p. 9 ✓ “Avg. lines added per merged PR” |
| o_esi | Easy issue closed | indicator | up | performance | output_count | productivity_time | worker | indicator for easy issue closed | p. 10 ✓ “Easy issue closed” |
| o_int | Interactive Activity | indicator | up | performance | output_count | productivity_time | worker | indicator for interactive activity | p. 10 ✓ “Interactive activity” |
| o_any | Any Event | indicator | up | performance | output_count | productivity_time | worker | indicator for any event | p. 11 ✓ “alternative measures for output quantity (Any Event and Commit)” |
| o_com | Commit | indicator | up | performance | output_count | productivity_time | worker | indicator for commit | p. 11 ✓ “alternative measures for output quantity (Any Event and Commit)” |
| o_prm | PR merged | indicator | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | indicator for PR merged | p. 11 ✓ “output quality (PR merged and PR merge ratio (Holub and Thies, 2023))” |
| o_prm_r_ht | PR merge ratio (Holub & Thies, 2023) | ratio | up | performance | pass_rate | productivity_quality | output | merged PRs / opened PRs | p. 11 ✓ “output quality (PR merged and PR merge ratio (Holub and Thies, 2023))” |
| o_afe_m | Avg. files edited per merged PR | log count | neutral | performance | other | other | output | average files edited per merged PR | p. 11 ✓ “task complexity (Avg. files edited per merged PR)” |
| o_out_i | Outputs (Intensive) | log count | up | performance | output_count | productivity_time | worker | continuous count of outputs | p. 11 ✓ “qualitatively stable at the intensive margin when we use continuous outcome variables” |
| o_out_sh_i | Outputs (Shen, 2023) (Intensive) | log count | up | performance | output_count | productivity_time | worker | continuous count of outputs | p. 11 ✓ “qualitatively stable at the intensive margin when we use continuous outcome variables” |
| o_out_ht_i | Outputs (Holub & Thies, 2023) (Intensive) | log count | up | performance | output_count | productivity_time | worker | continuous count of outputs | p. 11 ✓ “qualitatively stable at the intensive margin when we use continuous outcome variables” |
| o_prm_i | PRs merged (Intensive) | log count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | continuous count of merged PRs | p. 11 ✓ “qualitatively stable at the intensive margin when we use continuous outcome variables” |
| o_pro_i | PRs opened (Intensive) | log count | up | performance | output_count | productivity_time | worker | continuous count of opened PRs | p. 11 ✓ “qualitatively stable at the intensive margin when we use continuous outcome variables” |
| o_wh_a | “Work” hours (Any Activity) | hours | neutral | behaviour |  | other | worker | time between first and last activity | p. 8 ✓ “ensure that the ban did not affect developers’ working hours” |
| o_fa_a | First activity (Any Activity) | hour | neutral | behaviour |  | other | worker | clock hour of first activity | p. 39 ✓ “First activity” |
| o_la_a | Last activity (Any Activity) | hour | neutral | behaviour |  | other | worker | clock hour of last activity | p. 39 ✓ “Last activity” |
| o_ua10_a | Unusual activity (10th %tile) (Any Activity) | indicator | down | behaviour |  | other | worker | activity outside typical hours | p. 39 ✓ “Unusual activity (10th %tile)” |
| o_ua25_a | Unusual activity (25th %tile) (Any Activity) | indicator | down | behaviour |  | other | worker | activity outside typical hours | p. 39 ✓ “Unusual activity (25th %tile)” |
| o_wh_p | “Work” hours (Productive Activities) | hours | neutral | behaviour |  | other | worker | time between first and last productive activity | p. 39 ✓ “Productive Activities” |
| o_fa_p | First activity (Productive Activities) | hour | neutral | behaviour |  | other | worker | clock hour of first productive activity | p. 39 ✓ “First activity” |
| o_la_p | Last activity (Productive Activities) | hour | neutral | behaviour |  | other | worker | clock hour of last productive activity | p. 39 ✓ “Last activity” |
| o_ua10_p | Unusual activity (10th %tile) (Productive Activities) | indicator | down | behaviour |  | other | worker | productive activity outside typical hours | p. 39 ✓ “Unusual activity (10th %tile)” |
| o_ua25_p | Unusual activity (25th %tile) (Productive Activities) | indicator | down | behaviour |  | other | worker | productive activity outside typical hours | p. 39 ✓ “Unusual activity (25th %tile)” |
| o_vpn | Google searches for VPN services | percentage points | neutral | behaviour |  | adoption_usage | worker | Google Trends query share | p. 24 ✓ “number of Google queries on the topic of VPNs” |
| o_tor | TOR bridge relay users | log count | neutral | behaviour |  | adoption_usage | worker | TOR Metrics user count | p. 24 ✓ “average treatment effect on the number of Italian TOR bridge users” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o_out | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8, Figure C.6 | T1_AI vs C1 on Output, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e2 | T1 | T1 vs C | o_out | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e3 | T1 | T1 vs C | o_out | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e4 | T1 | T1 vs C | o_out | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e5 | T1 | T1 vs C | o_out_sh | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Shen, 2023), for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e6 | T1 | T1 vs C | o_out_sh | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Shen, 2023), for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e7 | T1 | T1 vs C | o_out_sh | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Shen, 2023), for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e8 | T1 | T1 vs C | o_out_sh | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Shen, 2023), for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e9 | T1 | T1 vs C | o_out_ht | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e10 | T1 | T1 vs C | o_out_ht | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e11 | T1 | T1 vs C | o_out_ht | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e12 | T1 | T1 vs C | o_out_ht | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e13 | T1 | T1 vs C | o_iss | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Issue closed, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e14 | T1 | T1 vs C | o_iss | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Issue closed, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e15 | T1 | T1 vs C | o_iss | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Issue closed, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e16 | T1 | T1 vs C | o_iss | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Issue closed, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e17 | T1 | T1 vs C | o_prm_r | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR merge ratio, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e18 | T1 | T1 vs C | o_prm_r | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR merge ratio, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e19 | T1 | T1 vs C | o_prm_r | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR merge ratio, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e20 | T1 | T1 vs C | o_prm_r | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR merge ratio, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e21 | T1 | T1 vs C | o_pro | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR opened, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e22 | T1 | T1 vs C | o_pro | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR opened, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e23 | T1 | T1 vs C | o_pro | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR opened, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e24 | T1 | T1 vs C | o_pro | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on PR opened, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e25 | T1 | T1 vs C | o_ala_o | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per opened PR, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e26 | T1 | T1 vs C | o_ala_o | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per opened PR, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e27 | T1 | T1 vs C | o_ala_o | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per opened PR, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e28 | T1 | T1 vs C | o_ala_o | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per opened PR, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e29 | T1 | T1 vs C | o_ala_m | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per merged PR, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e30 | T1 | T1 vs C | o_ala_m | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per merged PR, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e31 | T1 | T1 vs C | o_ala_m | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per merged PR, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e32 | T1 | T1 vs C | o_ala_m | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Avg. lines added per merged PR, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e33 | T1 | T1 vs C | o_esi | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Easy issue closed, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e34 | T1 | T1 vs C | o_esi | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Easy issue closed, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e35 | T1 | T1 vs C | o_esi | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Easy issue closed, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e36 | T1 | T1 vs C | o_esi | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Easy issue closed, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e37 | T1 | T1 vs C | o_int | Overall |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Interactive Activity, for Overall | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e38 | T1 | T1 vs C | o_int | Less experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Interactive Activity, for Less experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e39 | T1 | T1 vs C | o_int | Experienced |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Interactive Activity, for Experienced | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e40 | T1 | T1 vs C | o_int | Pkg. contributor |  | ai_vs_no_ai |  | Table 1, Table C.2, Table C.3, Table C.8 | T1_AI vs C1 on Interactive Activity, for Pkg. contributor | p. 11 ✓ “Table 1 presents our baseline DID model estimates” |
| e41 | T1 | T1 vs C | o_any | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Any Event, for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e42 | T1 | T1 vs C | o_any | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Any Event, for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e43 | T1 | T1 vs C | o_any | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Any Event, for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e44 | T1 | T1 vs C | o_any | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Any Event, for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e45 | T1 | T1 vs C | o_com | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Commit, for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e46 | T1 | T1 vs C | o_com | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Commit, for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e47 | T1 | T1 vs C | o_com | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Commit, for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e48 | T1 | T1 vs C | o_com | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Commit, for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e49 | T1 | T1 vs C | o_prm | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merged, for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e50 | T1 | T1 vs C | o_prm | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merged, for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e51 | T1 | T1 vs C | o_prm | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merged, for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e52 | T1 | T1 vs C | o_prm | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merged, for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e53 | T1 | T1 vs C | o_prm_r_ht | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e54 | T1 | T1 vs C | o_prm_r_ht | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e55 | T1 | T1 vs C | o_prm_r_ht | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e56 | T1 | T1 vs C | o_prm_r_ht | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e57 | T1 | T1 vs C | o_afe_m | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Avg. files edited per merged PR, for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e58 | T1 | T1 vs C | o_afe_m | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Avg. files edited per merged PR, for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e59 | T1 | T1 vs C | o_afe_m | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Avg. files edited per merged PR, for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e60 | T1 | T1 vs C | o_afe_m | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Avg. files edited per merged PR, for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e61 | T1 | T1 vs C | o_out_i | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Intensive), for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e62 | T1 | T1 vs C | o_out_i | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Intensive), for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e63 | T1 | T1 vs C | o_out_i | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Intensive), for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e64 | T1 | T1 vs C | o_out_i | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Intensive), for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e65 | T1 | T1 vs C | o_out_sh_i | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e66 | T1 | T1 vs C | o_out_sh_i | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e67 | T1 | T1 vs C | o_out_sh_i | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e68 | T1 | T1 vs C | o_out_sh_i | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e69 | T1 | T1 vs C | o_out_ht_i | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e70 | T1 | T1 vs C | o_out_ht_i | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e71 | T1 | T1 vs C | o_out_ht_i | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e72 | T1 | T1 vs C | o_out_ht_i | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e73 | T1 | T1 vs C | o_prm_i | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs merged (Intensive), for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e74 | T1 | T1 vs C | o_prm_i | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs merged (Intensive), for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e75 | T1 | T1 vs C | o_prm_i | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs merged (Intensive), for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e76 | T1 | T1 vs C | o_prm_i | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs merged (Intensive), for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e77 | T1 | T1 vs C | o_pro_i | Overall |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs opened (Intensive), for Overall | p. 11 ✓ “we consider a number of additional outcomes” |
| e78 | T1 | T1 vs C | o_pro_i | Less experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs opened (Intensive), for Less experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e79 | T1 | T1 vs C | o_pro_i | Experienced |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs opened (Intensive), for Experienced | p. 11 ✓ “we consider a number of additional outcomes” |
| e80 | T1 | T1 vs C | o_pro_i | Pkg. contributor |  | ai_vs_no_ai |  | Table C.4 | T1_AI vs C1 on PRs opened (Intensive), for Pkg. contributor | p. 11 ✓ “we consider a number of additional outcomes” |
| e81 | T1 | T1 vs C | o_wh_a | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Any Activity), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e82 | T1 | T1 vs C | o_wh_a | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Any Activity), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e83 | T1 | T1 vs C | o_wh_a | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Any Activity), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e84 | T1 | T1 vs C | o_wh_a | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Any Activity), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e85 | T1 | T1 vs C | o_fa_a | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Any Activity), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e86 | T1 | T1 vs C | o_fa_a | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Any Activity), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e87 | T1 | T1 vs C | o_fa_a | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Any Activity), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e88 | T1 | T1 vs C | o_fa_a | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Any Activity), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e89 | T1 | T1 vs C | o_la_a | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Any Activity), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e90 | T1 | T1 vs C | o_la_a | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Any Activity), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e91 | T1 | T1 vs C | o_la_a | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Any Activity), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e92 | T1 | T1 vs C | o_la_a | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Any Activity), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e93 | T1 | T1 vs C | o_ua10_a | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e94 | T1 | T1 vs C | o_ua10_a | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e95 | T1 | T1 vs C | o_ua10_a | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e96 | T1 | T1 vs C | o_ua10_a | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e97 | T1 | T1 vs C | o_ua25_a | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e98 | T1 | T1 vs C | o_ua25_a | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e99 | T1 | T1 vs C | o_ua25_a | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e100 | T1 | T1 vs C | o_ua25_a | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e101 | T1 | T1 vs C | o_wh_p | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Productive Activities), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e102 | T1 | T1 vs C | o_wh_p | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Productive Activities), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e103 | T1 | T1 vs C | o_wh_p | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Productive Activities), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e104 | T1 | T1 vs C | o_wh_p | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on “Work” hours (Productive Activities), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e105 | T1 | T1 vs C | o_fa_p | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Productive Activities), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e106 | T1 | T1 vs C | o_fa_p | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Productive Activities), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e107 | T1 | T1 vs C | o_fa_p | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Productive Activities), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e108 | T1 | T1 vs C | o_fa_p | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on First activity (Productive Activities), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e109 | T1 | T1 vs C | o_la_p | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Productive Activities), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e110 | T1 | T1 vs C | o_la_p | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Productive Activities), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e111 | T1 | T1 vs C | o_la_p | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Productive Activities), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e112 | T1 | T1 vs C | o_la_p | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Last activity (Productive Activities), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e113 | T1 | T1 vs C | o_ua10_p | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e114 | T1 | T1 vs C | o_ua10_p | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e115 | T1 | T1 vs C | o_ua10_p | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e116 | T1 | T1 vs C | o_ua10_p | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e117 | T1 | T1 vs C | o_ua25_p | Overall |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Overall | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e118 | T1 | T1 vs C | o_ua25_p | Less experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Less experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e119 | T1 | T1 vs C | o_ua25_p | Experienced |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Experienced | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e120 | T1 | T1 vs C | o_ua25_p | Pkg. contributor |  | ai_vs_no_ai |  | Table C.7 | T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Pkg. contributor | p. 40 ✓ “Table C.7: Effect of ChatGPT Ban on Working Activity” |
| e121 | T2 | T1 vs C | o_out | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e122 | T2 | T1 vs C | o_out | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e123 | T2 | T1 vs C | o_out | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e124 | T2 | T1 vs C | o_out | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e125 | T2 | T1 vs C | o_out_sh | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Shen, 2023), for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e126 | T2 | T1 vs C | o_out_sh | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Shen, 2023), for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e127 | T2 | T1 vs C | o_out_sh | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Shen, 2023), for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e128 | T2 | T1 vs C | o_out_sh | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Shen, 2023), for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e129 | T2 | T1 vs C | o_out_ht | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e130 | T2 | T1 vs C | o_out_ht | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e131 | T2 | T1 vs C | o_out_ht | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e132 | T2 | T1 vs C | o_out_ht | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Output (Holub & Thies, 2023), for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e133 | T2 | T1 vs C | o_iss | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Issue closed, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e134 | T2 | T1 vs C | o_iss | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Issue closed, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e135 | T2 | T1 vs C | o_iss | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Issue closed, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e136 | T2 | T1 vs C | o_iss | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Issue closed, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e137 | T2 | T1 vs C | o_prm_r | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR merge ratio, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e138 | T2 | T1 vs C | o_prm_r | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR merge ratio, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e139 | T2 | T1 vs C | o_prm_r | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR merge ratio, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e140 | T2 | T1 vs C | o_prm_r | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR merge ratio, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e141 | T2 | T1 vs C | o_pro | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR opened, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e142 | T2 | T1 vs C | o_pro | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR opened, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e143 | T2 | T1 vs C | o_pro | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR opened, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e144 | T2 | T1 vs C | o_pro | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on PR opened, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e145 | T2 | T1 vs C | o_ala_o | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per opened PR, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e146 | T2 | T1 vs C | o_ala_o | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per opened PR, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e147 | T2 | T1 vs C | o_ala_o | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per opened PR, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e148 | T2 | T1 vs C | o_ala_o | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per opened PR, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e149 | T2 | T1 vs C | o_ala_m | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per merged PR, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e150 | T2 | T1 vs C | o_ala_m | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per merged PR, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e151 | T2 | T1 vs C | o_ala_m | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per merged PR, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e152 | T2 | T1 vs C | o_ala_m | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Avg. lines added per merged PR, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e153 | T2 | T1 vs C | o_esi | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Easy issue closed, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e154 | T2 | T1 vs C | o_esi | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Easy issue closed, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e155 | T2 | T1 vs C | o_esi | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Easy issue closed, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e156 | T2 | T1 vs C | o_esi | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Easy issue closed, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e157 | T2 | T1 vs C | o_int | Overall |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Interactive Activity, for Overall | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e158 | T2 | T1 vs C | o_int | Less experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Interactive Activity, for Less experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e159 | T2 | T1 vs C | o_int | Experienced |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Interactive Activity, for Experienced | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e160 | T2 | T1 vs C | o_int | Pkg. contributor |  | ai_vs_no_ai |  | Table D.2 | T1_AI vs C1 on Interactive Activity, for Pkg. contributor | p. 12 ✓ “The results in Table D.2 largely confirm the patterns” |
| e161 | T2 | T1 vs C | o_out | PyPI Overall |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output, for PyPI Overall | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e162 | T2 | T1 vs C | o_out | PyPI Less experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output, for PyPI Less experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e163 | T2 | T1 vs C | o_out | PyPI Experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output, for PyPI Experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e164 | T2 | T1 vs C | o_out | PyPI Pkg. contributor |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output, for PyPI Pkg. contributor | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e165 | T2 | T1 vs C | o_out_sh | PyPI Overall |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Shen, 2023), for PyPI Overall | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e166 | T2 | T1 vs C | o_out_sh | PyPI Less experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Shen, 2023), for PyPI Less experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e167 | T2 | T1 vs C | o_out_sh | PyPI Experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Shen, 2023), for PyPI Experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e168 | T2 | T1 vs C | o_out_sh | PyPI Pkg. contributor |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Shen, 2023), for PyPI Pkg. contributor | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e169 | T2 | T1 vs C | o_out_ht | PyPI Overall |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Overall | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e170 | T2 | T1 vs C | o_out_ht | PyPI Less experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Less experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e171 | T2 | T1 vs C | o_out_ht | PyPI Experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e172 | T2 | T1 vs C | o_out_ht | PyPI Pkg. contributor |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Pkg. contributor | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e173 | T2 | T1 vs C | o_iss | PyPI Overall |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Issue closed, for PyPI Overall | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e174 | T2 | T1 vs C | o_iss | PyPI Less experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Issue closed, for PyPI Less experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e175 | T2 | T1 vs C | o_iss | PyPI Experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Issue closed, for PyPI Experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e176 | T2 | T1 vs C | o_iss | PyPI Pkg. contributor |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on Issue closed, for PyPI Pkg. contributor | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e177 | T2 | T1 vs C | o_prm_r | PyPI Overall |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on PR merge ratio, for PyPI Overall | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e178 | T2 | T1 vs C | o_prm_r | PyPI Less experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on PR merge ratio, for PyPI Less experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e179 | T2 | T1 vs C | o_prm_r | PyPI Experienced |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on PR merge ratio, for PyPI Experienced | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e180 | T2 | T1 vs C | o_prm_r | PyPI Pkg. contributor |  | ai_vs_no_ai |  | Table D.3 | T1_AI vs C1 on PR merge ratio, for PyPI Pkg. contributor | p. 12 ✓ “restrict our attention to highly complex official package repositories” |
| e181 | T3 | T2 vs C2 | o_vpn | Overall |  | ai_vs_no_ai |  | Figure E.2 | T3_AI vs C3 on Google searches for VPN services, for Overall | p. 24 ✓ “The top panel in Figure E.2 presents the effect” |
| e182 | T3 | T2 vs C2 | o_vpn | Overall | April 3 | ai_vs_no_ai |  |  | T3_AI vs C3 on Google searches for VPN services, for Overall, at April 3 | p. 24 ✓ “The estimated effect on April 3 is sizeable” |
| e183 | T3 | T2 vs C2 | o_tor | Overall |  | ai_vs_no_ai |  | Figure E.2 | T3_AI vs C3 on TOR bridge relay users, for Overall | p. 24 ✓ “average treatment effect on the number of Italian TOR bridge users is positive” |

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

### e1 — T1_AI vs C1 on Output, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e1_main | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2314 |  |  |  |  | 290864 | 0.0062 | 0.0062 | difference_in_differences |  | 0.0076 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e1_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post | DID with user FE and day-of-week FE |  | 0.2314 |  |  |  |  | 290864 | 0.0116*** | 0.0116 | difference_in_differences |  | 0.0043 |  |  |  |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0116*** 0.0128*** 0.0147*** -0.0005 0.0056” |  |
| e1_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.2314 |  |  |  |  | 290864 | 0.0062 | 0.0062 | difference_in_differences |  | 0.0076 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e1_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2314 |  |  |  |  | 290864 | 0.0062 | 0.0062 | difference_in_differences |  |  |  | 0.96 | [0.960] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |

*Why e1_main is the main estimate:* Main results table.

### e2 — T1_AI vs C1 on Output, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e2_main | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2339 |  |  |  |  | 149680 | 0.0193* | 0.0193 | difference_in_differences |  | 0.0107 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e2_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | DID with user FE and day-of-week FE |  | 0.2339 |  |  |  |  | 149680 | 0.0177*** | 0.0177 | difference_in_differences |  | 0.0061 |  |  |  |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0177*** 0.0177*** 0.0186*** 0.0027** 0.0095” |  |
| e2_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.2339 |  |  |  |  | 149680 | 0.0193* | 0.0193 | difference_in_differences |  | 0.0107 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e2_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2339 |  |  |  |  | 149680 | 0.0193* | 0.0193 | difference_in_differences |  |  |  | 0.179 | [0.179] |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |

*Why e2_main is the main estimate:* Main results table.

### e3 — T1_AI vs C1 on Output, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e3_main | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2287 |  |  |  |  | 141184 | -0.0079 | -0.0079 | difference_in_differences |  | 0.0107 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e3_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post | DID with user FE and day-of-week FE |  | 0.2287 |  |  |  |  | 141184 | 0.0052 | 0.0052 | difference_in_differences |  | 0.0059 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0052 0.0079 0.0108* -0.0043** 0.0013” |  |
| e3_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.2287 |  |  |  |  | 141184 | -0.0079 | -0.0079 | difference_in_differences |  | 0.0107 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e3_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 141,184) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2287 |  |  |  |  | 141184 | -0.0079 | -0.0079 | difference_in_differences |  |  |  | 0.96 | [0.960] |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |

*Why e3_main is the main estimate:* Main results table.

### e4 — T1_AI vs C1 on Output, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e4_main | main | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2688 |  |  |  |  | 47328 | 0.0181 | 0.0181 | difference_in_differences |  | 0.0205 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e4_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE and day-of-week FE |  | 0.2688 |  |  |  |  | 47328 | 0.0148 | 0.0148 | difference_in_differences |  | 0.0109 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post 0.0148 0.0150 0.0194* -0.0095** -0.0001” |  |
| e4_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.2688 |  |  |  |  | 47328 | 0.0181 | 0.0181 | difference_in_differences |  | 0.0205 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e4_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 47,328) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2688 |  |  |  |  | 47328 | 0.0181 | 0.0181 | difference_in_differences |  |  |  | 0.945 | [0.945] |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |

*Why e4_main is the main estimate:* Main results table.

### e5 — T1_AI vs C1 on Output (Shen, 2023), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e5_main | main | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2283 |  |  |  |  | 290864 | 0.0102 | 0.0102 | difference_in_differences |  | 0.0075 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e5_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post | DID with user FE and day-of-week FE |  | 0.2283 |  |  |  |  | 290864 | 0.0128*** | 0.0128 | difference_in_differences |  | 0.0042 |  |  |  |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0116*** 0.0128*** 0.0147*** -0.0005 0.0056” |  |
| e5_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.2283 |  |  |  |  | 290864 | 0.0102 | 0.0102 | difference_in_differences |  | 0.0075 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e5_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2283 |  |  |  |  | 290864 | 0.0102 | 0.0102 | difference_in_differences |  |  |  | 0.602 | [0.602] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |

*Why e5_main is the main estimate:* Main results table.

### e6 — T1_AI vs C1 on Output (Shen, 2023), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e6_main | main | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2316 |  |  |  |  | 149680 | 0.0216** | 0.0216 | difference_in_differences |  | 0.0107 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e6_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post | DID with user FE and day-of-week FE |  | 0.2316 |  |  |  |  | 149680 | 0.0177*** | 0.0177 | difference_in_differences |  | 0.0061 |  |  |  |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0177*** 0.0177*** 0.0186*** 0.0027** 0.0095” |  |
| e6_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.2316 |  |  |  |  | 149680 | 0.0216** | 0.0216 | difference_in_differences |  | 0.0107 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e6_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2316 |  |  |  |  | 149680 | 0.0216** | 0.0216 | difference_in_differences |  |  |  | 0.085 | [0.085] |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |

*Why e6_main is the main estimate:* Main results table.

### e7 — T1_AI vs C1 on Output (Shen, 2023), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e7_main | main | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2249 |  |  |  |  | 141184 | -0.0020 | -0.002 | difference_in_differences |  | 0.0106 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e7_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated ×Post | DID with user FE and day-of-week FE |  | 0.2249 |  |  |  |  | 141184 | 0.0079 | 0.0079 | difference_in_differences |  | 0.0059 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0052 0.0079 0.0108* -0.0043** 0.0013” |  |
| e7_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.2249 |  |  |  |  | 141184 | -0.0020 | -0.002 | difference_in_differences |  | 0.0106 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e7_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2249 |  |  |  |  | 141184 | -0.0020 | -0.002 | difference_in_differences |  |  |  | 0.999 | [0.999] |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |

*Why e7_main is the main estimate:* Main results table.

### e8 — T1_AI vs C1 on Output (Shen, 2023), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e8_main | main | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2644 |  |  |  |  | 47328 | 0.0164 | 0.0164 | difference_in_differences |  | 0.02 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e8_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE and day-of-week FE |  | 0.2644 |  |  |  |  | 47328 | 0.0150 | 0.015 | difference_in_differences |  | 0.0108 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post 0.0148 0.0150 0.0194* -0.0095** -0.0001” |  |
| e8_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.2644 |  |  |  |  | 47328 | 0.0164 | 0.0164 | difference_in_differences |  | 0.02 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e8_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2644 |  |  |  |  | 47328 | 0.0164 | 0.0164 | difference_in_differences |  |  |  | 0.96 | [0.960] |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |

*Why e8_main is the main estimate:* Main results table.

### e9 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e9_main | main | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2624 |  |  |  |  | 290864 | 0.0090 | 0.009 | difference_in_differences |  | 0.008 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e9_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | DID with user FE and day-of-week FE |  | 0.2624 |  |  |  |  | 290864 | 0.0147*** | 0.0147 | difference_in_differences |  | 0.0045 |  |  |  |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0116*** 0.0128*** 0.0147*** -0.0005 0.0056” |  |
| e9_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.2624 |  |  |  |  | 290864 | 0.0090 | 0.009 | difference_in_differences |  | 0.008 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e9_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2624 |  |  |  |  | 290864 | 0.0090 | 0.009 | difference_in_differences |  |  |  | 0.823 | [0.823] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |

*Why e9_main is the main estimate:* Main results table.

### e10 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e10_main | main | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2519 |  |  |  |  | 149680 | 0.0203* | 0.0203 | difference_in_differences |  | 0.0111 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e10_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post | DID with user FE and day-of-week FE |  | 0.2519 |  |  |  |  | 149680 | 0.0186*** | 0.0186 | difference_in_differences |  | 0.0062 |  |  |  |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0177*** 0.0177*** 0.0186*** 0.0027** 0.0095” |  |
| e10_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.2519 |  |  |  |  | 149680 | 0.0203* | 0.0203 | difference_in_differences |  | 0.0111 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e10_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2519 |  |  |  |  | 149680 | 0.0203* | 0.0203 | difference_in_differences |  |  |  | 0.157 | [0.157] |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |

*Why e10_main is the main estimate:* Main results table.

### e11 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e11_main | main | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.2734 |  |  |  |  | 141184 | -0.0030 | -0.003 | difference_in_differences |  | 0.0116 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e11_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated ×Post | DID with user FE and day-of-week FE |  | 0.2734 |  |  |  |  | 141184 | 0.0108* | 0.0108 | difference_in_differences |  | 0.0064 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0052 0.0079 0.0108* -0.0043** 0.0013” |  |
| e11_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.2734 |  |  |  |  | 141184 | -0.0030 | -0.003 | difference_in_differences |  | 0.0116 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e11_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.2734 |  |  |  |  | 141184 | -0.0030 | -0.003 | difference_in_differences |  |  |  | 0.998 | [0.998] |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |

*Why e11_main is the main estimate:* Main results table.

### e12 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e12_main | main | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.3312 |  |  |  |  | 47328 | 0.0270 | 0.027 | difference_in_differences |  | 0.0215 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e12_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE and day-of-week FE |  | 0.3312 |  |  |  |  | 47328 | 0.0194* | 0.0194 | difference_in_differences |  | 0.0115 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post 0.0148 0.0150 0.0194* -0.0095** -0.0001” |  |
| e12_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.3312 |  |  |  |  | 47328 | 0.0270 | 0.027 | difference_in_differences |  | 0.0215 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e12_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.3312 |  |  |  |  | 47328 | 0.0270 | 0.027 | difference_in_differences |  |  |  | 0.71 | [0.710] |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |

*Why e12_main is the main estimate:* Main results table.

### e13 — T1_AI vs C1 on Issue closed, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e13_main | main | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0142 |  |  |  |  | 290864 | -0.0045** | -0.0045 | difference_in_differences |  | 0.0022 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e13_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post | DID with user FE and day-of-week FE |  | 0.0142 |  |  |  |  | 290864 | -0.0005 | -0.0005 | difference_in_differences |  | 0.0011 |  |  |  |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0116*** 0.0128*** 0.0147*** -0.0005 0.0056” |  |
| e13_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.0142 |  |  |  |  | 290864 | -0.0045** | -0.0045 | difference_in_differences |  | 0.0022 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e13_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0142 |  |  |  |  | 290864 | -0.0045** | -0.0045 | difference_in_differences |  |  |  | 0.083 | [0.083] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |

*Why e13_main is the main estimate:* Main results table.

### e14 — T1_AI vs C1 on Issue closed, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e14_main | main | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0089 |  |  |  |  | 149680 | -0.0017 | -0.0017 | difference_in_differences |  | 0.0023 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e14_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post | DID with user FE and day-of-week FE |  | 0.0089 |  |  |  |  | 149680 | 0.0027** | 0.0027 | difference_in_differences |  | 0.0013 |  |  |  |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0177*** 0.0177*** 0.0186*** 0.0027** 0.0095” |  |
| e14_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.0089 |  |  |  |  | 149680 | -0.0017 | -0.0017 | difference_in_differences |  | 0.0023 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e14_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0089 |  |  |  |  | 149680 | -0.0017 | -0.0017 | difference_in_differences |  |  |  | 0.96 | [0.960] |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |

*Why e14_main is the main estimate:* Main results table.

### e15 — T1_AI vs C1 on Issue closed, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e15_main | main | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0198 |  |  |  |  | 141184 | -0.0077* | -0.0077 | difference_in_differences |  | 0.0039 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e15_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated ×Post | DID with user FE and day-of-week FE |  | 0.0198 |  |  |  |  | 141184 | -0.0043** | -0.0043 | difference_in_differences |  | 0.002 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0052 0.0079 0.0108* -0.0043** 0.0013” |  |
| e15_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.0198 |  |  |  |  | 141184 | -0.0077* | -0.0077 | difference_in_differences |  | 0.0039 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e15_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0198 |  |  |  |  | 141184 | -0.0077* | -0.0077 | difference_in_differences |  |  |  | 0.11 | [0.110] |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |

*Why e15_main is the main estimate:* Main results table.

### e16 — T1_AI vs C1 on Issue closed, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e16_main | main | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0267 |  |  |  |  | 47328 | -0.0151* | -0.0151 | difference_in_differences |  | 0.0084 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e16_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE and day-of-week FE |  | 0.0267 |  |  |  |  | 47328 | -0.0095** | -0.0095 | difference_in_differences |  | 0.004 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post 0.0148 0.0150 0.0194* -0.0095** -0.0001” |  |
| e16_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.0267 |  |  |  |  | 47328 | -0.0151* | -0.0151 | difference_in_differences |  | 0.0084 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e16_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0267 |  |  |  |  | 47328 | -0.0151* | -0.0151 | difference_in_differences |  |  |  | 0.179 | [0.179] |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |

*Why e16_main is the main estimate:* Main results table.

### e17 — T1_AI vs C1 on PR merge ratio, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e17_main | main | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0359 |  |  |  |  | 290864 | 0.0045 | 0.0045 | difference_in_differences |  | 0.003 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e17_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post | DID with user FE and day-of-week FE |  | 0.0359 |  |  |  |  | 290864 | 0.0056*** | 0.0056 | difference_in_differences |  | 0.0015 |  |  |  |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0116*** 0.0128*** 0.0147*** -0.0005 0.0056” |  |
| e17_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.0359 |  |  |  |  | 290864 | 0.0045 | 0.0045 | difference_in_differences |  | 0.003 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |
| e17_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0359 |  |  |  |  | 290864 | 0.0045 | 0.0045 | difference_in_differences |  |  |  | 0.426 | [0.426] |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0062 \| 0.0102 \| 0.0090 \| -0.0045** \| 0.0045 \|” |  |

*Why e17_main is the main estimate:* Main results table.

### e18 — T1_AI vs C1 on PR merge ratio, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e18_main | main | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0258 |  |  |  |  | 149680 | 0.0118*** | 0.0118 | difference_in_differences |  | 0.0035 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e18_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post | DID with user FE and day-of-week FE |  | 0.0258 |  |  |  |  | 149680 | 0.0095*** | 0.0095 | difference_in_differences |  | 0.0018 |  |  |  |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0177*** 0.0177*** 0.0186*** 0.0027** 0.0095” |  |
| e18_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.0258 |  |  |  |  | 149680 | 0.0118*** | 0.0118 | difference_in_differences |  | 0.0035 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |
| e18_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0258 |  |  |  |  | 149680 | 0.0118*** | 0.0118 | difference_in_differences |  |  |  | 0.0 | [0.000] |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0193* \| 0.0216** \| 0.0203* \| -0.0017 \| 0.0118*** \|” |  |

*Why e18_main is the main estimate:* Main results table.

### e19 — T1_AI vs C1 on PR merge ratio, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e19_main | main | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated ×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0467 |  |  |  |  | 141184 | -0.0034 | -0.0034 | difference_in_differences |  | 0.0052 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e19_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated ×Post | DID with user FE and day-of-week FE |  | 0.0467 |  |  |  |  | 141184 | 0.0013 | 0.0013 | difference_in_differences |  | 0.0025 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0052 0.0079 0.0108* -0.0043** 0.0013” |  |
| e19_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.0467 |  |  |  |  | 141184 | -0.0034 | -0.0034 | difference_in_differences |  | 0.0052 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |
| e19_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0467 |  |  |  |  | 141184 | -0.0034 | -0.0034 | difference_in_differences |  |  |  | 0.971 | [0.971] |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0079 \| -0.0020 \| -0.0030 \| -0.0077* \| -0.0034 \|” |  |

*Why e19_main is the main estimate:* Main results table.

### e20 — T1_AI vs C1 on PR merge ratio, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e20_main | main | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE, day-of-week FE, and linear time trend |  | 0.0615 |  |  |  |  | 47328 | 0.0113 | 0.0113 | difference_in_differences |  | 0.0104 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e20_rob1 | robustness | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post | DID with user FE and day-of-week FE |  | 0.0615 |  |  |  |  | 47328 | -0.0001 | -0.0001 | difference_in_differences |  | 0.0049 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post 0.0148 0.0150 0.0194* -0.0095** -0.0001” |  |
| e20_rob2 | robustness | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.0615 |  |  |  |  | 47328 | 0.0113 | 0.0113 | difference_in_differences |  | 0.0104 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |
| e20_rob3 | robustness | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post | DID adjusted for multiple hypothesis testing |  | 0.0615 |  |  |  |  | 47328 | 0.0113 | 0.0113 | difference_in_differences |  |  |  | 0.835 | [0.835] |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| 0.0181 \| 0.0164 \| 0.0270 \| -0.0151* \| 0.0113 \|” |  |

*Why e20_main is the main estimate:* Main results table.

### e21 — T1_AI vs C1 on PR opened, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e21_1 | main | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0402 |  |  |  |  | 290864 | 0.0000 | 0.0 | difference_in_differences |  | 0.0034 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e21_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post | DID without linear time-trends |  | 0.0402 |  |  |  |  | 290864 | 0.0035** | 0.0035 | difference_in_differences |  | 0.0017 |  |  | ** |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0035** 0.0180** 0.0249*** 0.0002 0.0011” |  |
| e21_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.0402 |  |  |  |  | 290864 | 0.0000 | 0.0 | difference_in_differences |  | 0.0034 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e21_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0402 |  |  |  |  | 290864 | 0.0000 | 0.0 | difference_in_differences |  |  |  | 0.999 |  |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |

*Why e21_1 is the main estimate:* Main text presents these as baseline results.

### e22 — T1_AI vs C1 on PR opened, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e22_1 | main | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0315 |  |  |  |  | 149680 | 0.0040 | 0.004 | difference_in_differences |  | 0.004 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e22_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post | DID without linear time-trends |  | 0.0315 |  |  |  |  | 149680 | 0.0056*** | 0.0056 | difference_in_differences |  | 0.0021 |  |  | *** |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0056*** 0.0322*** 0.0402*** 0.0002 0.0016” |  |
| e22_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.0315 |  |  |  |  | 149680 | 0.0040 | 0.004 | difference_in_differences |  | 0.004 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e22_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0315 |  |  |  |  | 149680 | 0.0040 | 0.004 | difference_in_differences |  |  |  | 0.898 |  |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |

*Why e22_1 is the main estimate:* Main text presents these as baseline results.

### e23 — T1_AI vs C1 on PR opened, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e23_1 | main | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0494 |  |  |  |  | 141184 | -0.0046 | -0.0046 | difference_in_differences |  | 0.0056 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e23_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated ×Post | DID without linear time-trends |  | 0.0494 |  |  |  |  | 141184 | 0.0012 | 0.0012 | difference_in_differences |  | 0.0029 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0012 0.0025 0.0079 0.0001 0.0004” |  |
| e23_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.0494 |  |  |  |  | 141184 | -0.0046 | -0.0046 | difference_in_differences |  | 0.0056 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e23_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0494 |  |  |  |  | 141184 | -0.0046 | -0.0046 | difference_in_differences |  |  |  | 0.96 |  |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |

*Why e23_1 is the main estimate:* Main text presents these as baseline results.

### e24 — T1_AI vs C1 on PR opened, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e24_1 | main | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0661 |  |  |  |  | 47328 | -0.0221* | -0.0221 | difference_in_differences |  | 0.0117 |  |  | * |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e24_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post | DID without linear time-trends |  | 0.0661 |  |  |  |  | 47328 | -0.0083 | -0.0083 | difference_in_differences |  | 0.0057 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post -0.0083 -0.0269 -0.0006 -0.0010* 0.0005” |  |
| e24_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.0661 |  |  |  |  | 47328 | -0.0221* | -0.0221 | difference_in_differences |  | 0.0117 |  |  | * |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e24_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0661 |  |  |  |  | 47328 | -0.0221* | -0.0221 | difference_in_differences |  |  |  | 0.132 | * |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |

*Why e24_1 is the main estimate:* Main text presents these as baseline results.

### e25 — T1_AI vs C1 on Avg. lines added per opened PR, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e25_1 | main | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.1581 |  |  |  |  | 290864 | -0.0039 | -0.0039 | difference_in_differences | log points | 0.0148 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e25_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post | DID without linear time-trends |  | 0.1581 |  |  |  |  | 290864 | 0.0180** | 0.018 | difference_in_differences | log points | 0.0078 |  |  | ** |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0035** 0.0180** 0.0249*** 0.0002 0.0011” |  |
| e25_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.1581 |  |  |  |  | 290864 | -0.0039 | -0.0039 | difference_in_differences | log points | 0.0148 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e25_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.1581 |  |  |  |  | 290864 | -0.0039 | -0.0039 | difference_in_differences | log points |  |  | 0.998 |  |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |

*Why e25_1 is the main estimate:* Main text presents these as baseline results.

### e26 — T1_AI vs C1 on Avg. lines added per opened PR, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e26_1 | main | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.1358 |  |  |  |  | 149680 | 0.0211 | 0.0211 | difference_in_differences | log points | 0.0186 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e26_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post | DID without linear time-trends |  | 0.1358 |  |  |  |  | 149680 | 0.0322*** | 0.0322 | difference_in_differences | log points | 0.01 |  |  | *** |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0056*** 0.0322*** 0.0402*** 0.0002 0.0016” |  |
| e26_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.1358 |  |  |  |  | 149680 | 0.0211 | 0.0211 | difference_in_differences | log points | 0.0186 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e26_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.1358 |  |  |  |  | 149680 | 0.0211 | 0.0211 | difference_in_differences | log points |  |  | 0.823 |  |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |

*Why e26_1 is the main estimate:* Main text presents these as baseline results.

### e27 — T1_AI vs C1 on Avg. lines added per opened PR, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e27_1 | main | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.1817 |  |  |  |  | 141184 | -0.0324 | -0.0324 | difference_in_differences | log points | 0.0237 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e27_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated ×Post | DID without linear time-trends |  | 0.1817 |  |  |  |  | 141184 | 0.0025 | 0.0025 | difference_in_differences | log points | 0.0121 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0012 0.0025 0.0079 0.0001 0.0004” |  |
| e27_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.1817 |  |  |  |  | 141184 | -0.0324 | -0.0324 | difference_in_differences | log points | 0.0237 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e27_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.1817 |  |  |  |  | 141184 | -0.0324 | -0.0324 | difference_in_differences | log points |  |  | 0.581 |  |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |

*Why e27_1 is the main estimate:* Main text presents these as baseline results.

### e28 — T1_AI vs C1 on Avg. lines added per opened PR, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e28_1 | main | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.2356 |  |  |  |  | 47328 | -0.0933* | -0.0933 | difference_in_differences | log points | 0.0477 |  |  | * |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e28_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post | DID without linear time-trends |  | 0.2356 |  |  |  |  | 47328 | -0.0269 | -0.0269 | difference_in_differences | log points | 0.024 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post -0.0083 -0.0269 -0.0006 -0.0010* 0.0005” |  |
| e28_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.2356 |  |  |  |  | 47328 | -0.0933* | -0.0933 | difference_in_differences | log points | 0.0477 |  |  | * |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e28_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.2356 |  |  |  |  | 47328 | -0.0933* | -0.0933 | difference_in_differences | log points |  |  | 0.109 | * |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |

*Why e28_1 is the main estimate:* Main text presents these as baseline results.

### e29 — T1_AI vs C1 on Avg. lines added per merged PR, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e29_1 | main | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.1439 |  |  |  |  | 290864 | 0.0220 | 0.022 | difference_in_differences | log points | 0.0135 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e29_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post | DID without linear time-trends |  | 0.1439 |  |  |  |  | 290864 | 0.0249*** | 0.0249 | difference_in_differences | log points | 0.007 |  |  | *** |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0035** 0.0180** 0.0249*** 0.0002 0.0011” |  |
| e29_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.1439 |  |  |  |  | 290864 | 0.0220 | 0.022 | difference_in_differences | log points | 0.0135 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e29_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.1439 |  |  |  |  | 290864 | 0.0220 | 0.022 | difference_in_differences | log points |  |  | 0.311 |  |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |

*Why e29_1 is the main estimate:* Main text presents these as baseline results.

### e30 — T1_AI vs C1 on Avg. lines added per merged PR, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e30_1 | main | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.1148 |  |  |  |  | 149680 | 0.0456*** | 0.0456 | difference_in_differences | log points | 0.0164 |  |  | *** |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e30_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post | DID without linear time-trends |  | 0.1148 |  |  |  |  | 149680 | 0.0402*** | 0.0402 | difference_in_differences | log points | 0.0087 |  |  | *** |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0056*** 0.0322*** 0.0402*** 0.0002 0.0016” |  |
| e30_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.1148 |  |  |  |  | 149680 | 0.0456*** | 0.0456 | difference_in_differences | log points | 0.0164 |  |  | *** |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e30_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.1148 |  |  |  |  | 149680 | 0.0456*** | 0.0456 | difference_in_differences | log points |  |  | 0.004 | *** |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |

*Why e30_1 is the main estimate:* Main text presents these as baseline results.

### e31 — T1_AI vs C1 on Avg. lines added per merged PR, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e31_1 | main | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.1749 |  |  |  |  | 141184 | -0.0031 | -0.0031 | difference_in_differences | log points | 0.0221 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e31_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated ×Post | DID without linear time-trends |  | 0.1749 |  |  |  |  | 141184 | 0.0079 | 0.0079 | difference_in_differences | log points | 0.0112 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0012 0.0025 0.0079 0.0001 0.0004” |  |
| e31_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.1749 |  |  |  |  | 141184 | -0.0031 | -0.0031 | difference_in_differences | log points | 0.0221 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e31_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.1749 |  |  |  |  | 141184 | -0.0031 | -0.0031 | difference_in_differences | log points |  |  | 0.999 |  |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |

*Why e31_1 is the main estimate:* Main text presents these as baseline results.

### e32 — T1_AI vs C1 on Avg. lines added per merged PR, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e32_1 | main | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.221 |  |  |  |  | 47328 | 0.0226 | 0.0226 | difference_in_differences | log points | 0.0422 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e32_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post | DID without linear time-trends |  | 0.221 |  |  |  |  | 47328 | -0.0006 | -0.0006 | difference_in_differences | log points | 0.0219 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post -0.0083 -0.0269 -0.0006 -0.0010* 0.0005” |  |
| e32_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.221 |  |  |  |  | 47328 | 0.0226 | 0.0226 | difference_in_differences | log points | 0.0422 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e32_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.221 |  |  |  |  | 47328 | 0.0226 | 0.0226 | difference_in_differences | log points |  |  | 0.989 |  |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |

*Why e32_1 is the main estimate:* Main text presents these as baseline results.

### e33 — T1_AI vs C1 on Easy issue closed, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e33_1 | main | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0007 |  |  |  |  | 290864 | -0.0004 | -0.0004 | difference_in_differences |  | 0.0004 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e33_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post | DID without linear time-trends |  | 0.0007 |  |  |  |  | 290864 | 0.0002 | 0.0002 | difference_in_differences |  | 0.0002 |  |  |  |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0035** 0.0180** 0.0249*** 0.0002 0.0011” |  |
| e33_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.0007 |  |  |  |  | 290864 | -0.0004 | -0.0004 | difference_in_differences |  | 0.0004 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e33_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0007 |  |  |  |  | 290864 | -0.0004 | -0.0004 | difference_in_differences |  |  |  | 0.956 |  |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |

*Why e33_1 is the main estimate:* Main text presents these as baseline results.

### e34 — T1_AI vs C1 on Easy issue closed, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e34_1 | main | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0005 |  |  |  |  | 149680 | -0.0004 | -0.0004 | difference_in_differences |  | 0.0004 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e34_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post | DID without linear time-trends |  | 0.0005 |  |  |  |  | 149680 | 0.0002 | 0.0002 | difference_in_differences |  | 0.0002 |  |  |  |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0056*** 0.0322*** 0.0402*** 0.0002 0.0016” |  |
| e34_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.0005 |  |  |  |  | 149680 | -0.0004 | -0.0004 | difference_in_differences |  | 0.0004 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e34_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0005 |  |  |  |  | 149680 | -0.0004 | -0.0004 | difference_in_differences |  |  |  | 0.823 |  |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |

*Why e34_1 is the main estimate:* Main text presents these as baseline results.

### e35 — T1_AI vs C1 on Easy issue closed, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e35_1 | main | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0009 |  |  |  |  | 141184 | -0.0003 | -0.0003 | difference_in_differences |  | 0.0008 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e35_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated ×Post | DID without linear time-trends |  | 0.0009 |  |  |  |  | 141184 | 0.0001 | 0.0001 | difference_in_differences |  | 0.0004 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0012 0.0025 0.0079 0.0001 0.0004” |  |
| e35_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.0009 |  |  |  |  | 141184 | -0.0003 | -0.0003 | difference_in_differences |  | 0.0008 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e35_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0009 |  |  |  |  | 141184 | -0.0003 | -0.0003 | difference_in_differences |  |  |  | 0.996 |  |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |

*Why e35_1 is the main estimate:* Main text presents these as baseline results.

### e36 — T1_AI vs C1 on Easy issue closed, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e36_1 | main | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0014 |  |  |  |  | 47328 | -0.0021* | -0.0021 | difference_in_differences |  | 0.0011 |  |  | * |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e36_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID without linear time-trends |  | 0.0014 |  |  |  |  | 47328 | -0.0010* | -0.001 | difference_in_differences |  | 0.0006 |  |  | * |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post -0.0083 -0.0269 -0.0006 -0.0010* 0.0005” |  |
| e36_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.0014 |  |  |  |  | 47328 | -0.0021* | -0.0021 | difference_in_differences |  | 0.0011 |  |  | * |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e36_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0014 |  |  |  |  | 47328 | -0.0021* | -0.0021 | difference_in_differences |  |  |  | 0.126 | * |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |

*Why e36_1 is the main estimate:* Main text presents these as baseline results.

### e37 — T1_AI vs C1 on Interactive Activity, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e37_1 | main | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0637 |  |  |  |  | 290864 | 0.0006 | 0.0006 | difference_in_differences |  | 0.0043 |  |  |  |  | user-level | p. 20 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e37_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post | DID without linear time-trends |  | 0.0637 |  |  |  |  | 290864 | 0.0011 | 0.0011 | difference_in_differences |  | 0.0022 |  |  |  |  | user-level | p. 32 ✓ “Overall Treated ×Post 0.0035** 0.0180** 0.0249*** 0.0002 0.0011” |  |
| e37_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post | DID with country-specific linear time-trends |  | 0.0637 |  |  |  |  | 290864 | 0.0006 | 0.0006 | difference_in_differences |  | 0.0043 |  |  |  |  | user-level | p. 34 ✓ “Overall (N = 290,864) Treated ×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |
| e37_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0637 |  |  |  |  | 290864 | 0.0006 | 0.0006 | difference_in_differences |  |  |  | 0.999 |  |  | user-level | p. 42 ✓ “Overall (N = 290,864) Treated×Post \| 0.0000 \| -0.0039 \| 0.0220 \| -0.0004 \| 0.0006” |  |

*Why e37_1 is the main estimate:* Main text presents these as baseline results.

### e38 — T1_AI vs C1 on Interactive Activity, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e38_1 | main | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.034 |  |  |  |  | 149680 | 0.0037 | 0.0037 | difference_in_differences |  | 0.0045 |  |  |  |  | user-level | p. 20 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e38_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post | DID without linear time-trends |  | 0.034 |  |  |  |  | 149680 | 0.0016 | 0.0016 | difference_in_differences |  | 0.0024 |  |  |  |  | user-level | p. 32 ✓ “Less experienced Treated×Post 0.0056*** 0.0322*** 0.0402*** 0.0002 0.0016” |  |
| e38_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post | DID with country-specific linear time-trends |  | 0.034 |  |  |  |  | 149680 | 0.0037 | 0.0037 | difference_in_differences |  | 0.0045 |  |  |  |  | user-level | p. 34 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |
| e38_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.034 |  |  |  |  | 149680 | 0.0037 | 0.0037 | difference_in_differences |  |  |  | 0.96 |  |  | user-level | p. 42 ✓ “Less experienced (N = 149,680) Treated×Post \| 0.0040 \| 0.0211 \| 0.0456*** \| -0.0004 \| 0.0037” |  |

*Why e38_1 is the main estimate:* Main text presents these as baseline results.

### e39 — T1_AI vs C1 on Interactive Activity, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e39_1 | main | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated ×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.0953 |  |  |  |  | 141184 | -0.0028 | -0.0028 | difference_in_differences |  | 0.0077 |  |  |  |  | user-level | p. 20 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e39_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated ×Post | DID without linear time-trends |  | 0.0953 |  |  |  |  | 141184 | 0.0004 | 0.0004 | difference_in_differences |  | 0.0039 |  |  |  |  | user-level | p. 32 ✓ “Experienced Treated ×Post 0.0012 0.0025 0.0079 0.0001 0.0004” |  |
| e39_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated ×Post | DID with country-specific linear time-trends |  | 0.0953 |  |  |  |  | 141184 | -0.0028 | -0.0028 | difference_in_differences |  | 0.0077 |  |  |  |  | user-level | p. 34 ✓ “Experienced (N = 141,184) Treated ×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |
| e39_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.0953 |  |  |  |  | 141184 | -0.0028 | -0.0028 | difference_in_differences |  |  |  | 0.996 |  |  | user-level | p. 42 ✓ “Experienced (N = 141,184) Treated×Post \| -0.0046 \| -0.0324 \| -0.0031 \| -0.0003 \| -0.0028” |  |

*Why e39_1 is the main estimate:* Main text presents these as baseline results.

### e40 — T1_AI vs C1 on Interactive Activity, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e40_1 | main | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post | DID with user and day-of-week fixed effects, and linear time trends |  | 0.1393 |  |  |  |  | 47328 | 0.0127 | 0.0127 | difference_in_differences |  | 0.0158 |  |  |  |  | user-level | p. 20 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e40_2 | robustness | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post | DID without linear time-trends |  | 0.1393 |  |  |  |  | 47328 | 0.0005 | 0.0005 | difference_in_differences |  | 0.0081 |  |  |  |  | user-level | p. 32 ✓ “Pkg. contributor Treated×Post -0.0083 -0.0269 -0.0006 -0.0010* 0.0005” |  |
| e40_3 | robustness | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post | DID with country-specific linear time-trends |  | 0.1393 |  |  |  |  | 47328 | 0.0127 | 0.0127 | difference_in_differences |  | 0.0158 |  |  |  |  | user-level | p. 34 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |
| e40_4 | robustness | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post | DID with Romano-Wolf adjusted p-values |  | 0.1393 |  |  |  |  | 47328 | 0.0127 | 0.0127 | difference_in_differences |  |  |  | 0.96 |  |  | user-level | p. 42 ✓ “Pkg. contributor (N = 47,328) Treated×Post \| -0.0221* \| -0.0933* \| 0.0226 \| -0.0021* \| 0.0127” |  |

*Why e40_1 is the main estimate:* Main text presents these as baseline results.

### e41 — T1_AI vs C1 on Any Event, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e41_table_c4 | main | Table C.4, panel A, col (1) Any Event, row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend |  | 0.3358 |  |  |  |  | 290864 | 0.0091 | 0.0091 | difference_in_differences |  | 0.009 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e41_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e42 — T1_AI vs C1 on Any Event, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e42_table_c4 | main | Table C.4, panel A, col (1) Any Event, row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.3191 |  |  |  |  | 149680 | 0.0282** | 0.0282 | difference_in_differences |  | 0.0124 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e42_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e43 — T1_AI vs C1 on Any Event, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e43_table_c4 | main | Table C.4, panel A, col (1) Any Event, row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.3534 |  |  |  |  | 141184 | -0.0116 | -0.0116 | difference_in_differences |  | 0.0133 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e43_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e44 — T1_AI vs C1 on Any Event, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e44_table_c4 | main | Table C.4, panel A, col (1) Any Event, row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.4088 |  |  |  |  | 47328 | 0.0311 | 0.0311 | difference_in_differences |  | 0.0233 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e44_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e45 — T1_AI vs C1 on Commit, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e45_table_c4 | main | Table C.4, panel A, col (2) Commit, row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend |  | 0.2215 |  |  |  |  | 290864 | 0.0084 | 0.0084 | difference_in_differences |  | 0.0075 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e45_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e46 — T1_AI vs C1 on Commit, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e46_table_c4 | main | Table C.4, panel A, col (2) Commit, row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.2272 |  |  |  |  | 149680 | 0.0220** | 0.022 | difference_in_differences |  | 0.0106 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e46_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e47 — T1_AI vs C1 on Commit, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e47_table_c4 | main | Table C.4, panel A, col (2) Commit, row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.2155 |  |  |  |  | 141184 | -0.0061 | -0.0061 | difference_in_differences |  | 0.0105 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e47_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e48 — T1_AI vs C1 on Commit, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e48_table_c4 | main | Table C.4, panel A, col (2) Commit, row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.2521 |  |  |  |  | 47328 | 0.0242 | 0.0242 | difference_in_differences |  | 0.0199 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e48_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e49 — T1_AI vs C1 on PR merged, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e49_table_c4 | main | Table C.4, panel A, col (3) PR merged, row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend |  | 0.0371 |  |  |  |  | 290864 | 0.0047 | 0.0047 | difference_in_differences |  | 0.0031 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e49_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e50 — T1_AI vs C1 on PR merged, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e50_table_c4 | main | Table C.4, panel A, col (3) PR merged, row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0265 |  |  |  |  | 149680 | 0.0118*** | 0.0118 | difference_in_differences |  | 0.0035 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e50_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e51 — T1_AI vs C1 on PR merged, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e51_table_c4 | main | Table C.4, panel A, col (3) PR merged, row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0483 |  |  |  |  | 141184 | -0.0029 | -0.0029 | difference_in_differences |  | 0.0053 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e51_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e52 — T1_AI vs C1 on PR merged, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e52_table_c4 | main | Table C.4, panel A, col (3) PR merged, row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0635 |  |  |  |  | 47328 | 0.0107 | 0.0107 | difference_in_differences |  | 0.0107 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e52_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e53 — T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e53_table_c4 | main | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend |  | 0.013 |  |  |  |  | 290864 | 0.0017 | 0.0017 | difference_in_differences |  | 0.0018 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e53_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e54 — T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e54_table_c4 | main | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0122 |  |  |  |  | 149680 | 0.0037 | 0.0037 | difference_in_differences |  | 0.0024 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e54_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e55 — T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e55_table_c4 | main | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0138 |  |  |  |  | 141184 | -0.0004 | -0.0004 | difference_in_differences |  | 0.0028 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e55_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e56 — T1_AI vs C1 on PR merge ratio (Holub & Thies, 2023), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e56_table_c4 | main | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0171 |  |  |  |  | 47328 | -0.0024 | -0.0024 | difference_in_differences |  | 0.005 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e56_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e57 — T1_AI vs C1 on Avg. files edited per merged PR, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e57_table_c4 | main | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend |  | 0.063 |  |  |  |  | 290864 | 0.0119** | 0.0119 | difference_in_differences |  | 0.006 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e57_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e58 — T1_AI vs C1 on Avg. files edited per merged PR, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e58_table_c4 | main | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0498 |  |  |  |  | 149680 | 0.0224*** | 0.0224 | difference_in_differences |  | 0.0074 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e58_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e59 — T1_AI vs C1 on Avg. files edited per merged PR, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e59_table_c4 | main | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0769 |  |  |  |  | 141184 | 0.0005 | 0.0005 | difference_in_differences |  | 0.0098 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e59_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e60 — T1_AI vs C1 on Avg. files edited per merged PR, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e60_table_c4 | main | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend |  | 0.0971 |  |  |  |  | 47328 | 0.0277 | 0.0277 | difference_in_differences |  | 0.0195 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e60_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e61 — T1_AI vs C1 on Outputs (Intensive), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e61_table_c4 | main | Table C.4, panel B, col (1) Outputs, row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.3706 |  |  |  |  | 290864 | 0.0122 | 0.0122 | difference_in_differences |  | 0.0145 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e61_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e62 — T1_AI vs C1 on Outputs (Intensive), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e62_table_c4 | main | Table C.4, panel B, col (1) Outputs, row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.3538 |  |  |  |  | 149680 | 0.0407** | 0.0407 | difference_in_differences |  | 0.019 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e62_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e63 — T1_AI vs C1 on Outputs (Intensive), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e63_table_c4 | main | Table C.4, panel B, col (1) Outputs, row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.3884 |  |  |  |  | 141184 | -0.0191 | -0.0191 | difference_in_differences |  | 0.0222 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e63_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e64 — T1_AI vs C1 on Outputs (Intensive), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e64_table_c4 | main | Table C.4, panel B, col (1) Outputs, row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.4802 |  |  |  |  | 47328 | -0.0002 | -0.0002 | difference_in_differences |  | 0.0445 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e64_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e65 — T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e65_table_c4 | main | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.3727 |  |  |  |  | 290864 | 0.0164 | 0.0164 | difference_in_differences |  | 0.0146 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e65_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e66 — T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e66_table_c4 | main | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.3545 |  |  |  |  | 149680 | 0.0464** | 0.0464 | difference_in_differences |  | 0.0191 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e66_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e67 — T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e67_table_c4 | main | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.3919 |  |  |  |  | 141184 | -0.0164 | -0.0164 | difference_in_differences |  | 0.0224 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e67_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e68 — T1_AI vs C1 on Outputs (Shen, 2023) (Intensive), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e68_table_c4 | main | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.4852 |  |  |  |  | 47328 | 0.0033 | 0.0033 | difference_in_differences |  | 0.0445 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e68_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e69 — T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e69_table_c4 | main | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.4215 |  |  |  |  | 290864 | 0.0180 | 0.018 | difference_in_differences |  | 0.0149 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e69_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e70 — T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e70_table_c4 | main | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.383 |  |  |  |  | 149680 | 0.0478** | 0.0478 | difference_in_differences |  | 0.0193 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e70_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e71 — T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e71_table_c4 | main | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.4624 |  |  |  |  | 141184 | -0.0144 | -0.0144 | difference_in_differences |  | 0.0231 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e71_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e72 — T1_AI vs C1 on Outputs (Holub & Thies, 2023) (Intensive), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e72_table_c4 | main | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.5865 |  |  |  |  | 47328 | 0.0313 | 0.0313 | difference_in_differences |  | 0.0454 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e72_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e73 — T1_AI vs C1 on PRs merged (Intensive), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e73_table_c4 | main | Table C.4, panel B, col (4) PRs merged, row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0347 |  |  |  |  | 290864 | 0.0053* | 0.0053 | difference_in_differences |  | 0.0032 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e73_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e74 — T1_AI vs C1 on PRs merged (Intensive), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e74_table_c4 | main | Table C.4, panel B, col (4) PRs merged, row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0247 |  |  |  |  | 149680 | 0.0144*** | 0.0144 | difference_in_differences |  | 0.0036 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e74_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e75 — T1_AI vs C1 on PRs merged (Intensive), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e75_table_c4 | main | Table C.4, panel B, col (4) PRs merged, row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0454 |  |  |  |  | 141184 | -0.0045 | -0.0045 | difference_in_differences |  | 0.0053 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e75_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e76 — T1_AI vs C1 on PRs merged (Intensive), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e76_table_c4 | main | Table C.4, panel B, col (4) PRs merged, row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0589 |  |  |  |  | 47328 | 0.0108 | 0.0108 | difference_in_differences |  | 0.0108 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e76_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e77 — T1_AI vs C1 on PRs opened (Intensive), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e77_table_c4 | main | Table C.4, panel B, col (5) PRs opened, row Overall (N = 290,864) Treated ×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0345 |  |  |  |  | 290864 | 0.0010 | 0.001 | difference_in_differences |  | 0.003 |  |  |  |  | user | p. 37 ✓ “Overall (N = 290,864) Treated ×Post” |  |

*Why e77_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e78 — T1_AI vs C1 on PRs opened (Intensive), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e78_table_c4 | main | Table C.4, panel B, col (5) PRs opened, row Less experienced (N = 149,680) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0276 |  |  |  |  | 149680 | 0.0041 | 0.0041 | difference_in_differences |  | 0.0035 |  |  |  |  | user | p. 37 ✓ “Less experienced (N = 149,680) Treated×Post” |  |

*Why e78_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e79 — T1_AI vs C1 on PRs opened (Intensive), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e79_table_c4 | main | Table C.4, panel B, col (5) PRs opened, row Experienced (N = 141,184) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0418 |  |  |  |  | 141184 | -0.0025 | -0.0025 | difference_in_differences |  | 0.0049 |  |  |  |  | user | p. 37 ✓ “Experienced (N = 141,184) Treated×Post” |  |

*Why e79_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e80 — T1_AI vs C1 on PRs opened (Intensive), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e80_table_c4 | main | Table C.4, panel B, col (5) PRs opened, row Pkg. contributor (N = 47,328) Treated×Post | user FE, day-of-week FE, linear time trend, log transformation |  | 0.0556 |  |  |  |  | 47328 | -0.0166* | -0.0166 | difference_in_differences |  | 0.0101 |  |  |  |  | user | p. 37 ✓ “Pkg. contributor (N = 47,328) Treated×Post” |  |

*Why e80_table_c4 is the main estimate:* Appendix table with alternative outcomes

### e81 — T1_AI vs C1 on “Work” hours (Any Activity), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e81_a | main | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.962 |  |  |  |  | 290864 | 0.0356 | 0.0356 | difference_in_differences | hours | 0.0497 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0356 -0.2048 -0.1933 0.0032 0.0053” |  |

*Why e81_a is the main estimate:* Only estimate available for this estimand.

### e82 — T1_AI vs C1 on “Work” hours (Any Activity), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e82_a | main | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.8479 |  |  |  |  | 149680 | 0.1344** | 0.1344 | difference_in_differences | hours | 0.0643 |  |  | ** |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1344** -0.2833 -0.0351 0.0083 0.0130” |  |

*Why e82_a is the main estimate:* Only estimate available for this estimand.

### e83 — T1_AI vs C1 on “Work” hours (Any Activity), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e83_a | main | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 1.0829 |  |  |  |  | 141184 | -0.0742 | -0.0742 | difference_in_differences | hours | 0.0772 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0742 -0.1427 -0.3592 -0.0026 -0.0029” |  |

*Why e83_a is the main estimate:* Only estimate available for this estimand.

### e84 — T1_AI vs C1 on “Work” hours (Any Activity), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e84_a | main | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 1.4032 |  |  |  |  | 47328 | 0.1684 | 0.1684 | difference_in_differences | hours | 0.1535 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.1684 -0.0484 -0.1477 0.0069 0.0226” |  |

*Why e84_a is the main estimate:* Only estimate available for this estimand.

### e85 — T1_AI vs C1 on First activity (Any Activity), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e85_a | main | Table C.7, panel A: Any Activity, col (2) First activity, row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 11.3925 |  |  |  |  | 290864 | -0.2048 | -0.2048 | difference_in_differences | hour | 0.1777 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0356 -0.2048 -0.1933 0.0032 0.0053” |  |

*Why e85_a is the main estimate:* Only estimate available for this estimand.

### e86 — T1_AI vs C1 on First activity (Any Activity), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e86_a | main | Table C.7, panel A: Any Activity, col (2) First activity, row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 11.7579 |  |  |  |  | 149680 | -0.2833 | -0.2833 | difference_in_differences | hour | 0.2543 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1344** -0.2833 -0.0351 0.0083 0.0130” |  |

*Why e86_a is the main estimate:* Only estimate available for this estimand.

### e87 — T1_AI vs C1 on First activity (Any Activity), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e87_a | main | Table C.7, panel A: Any Activity, col (2) First activity, row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 11.0537 |  |  |  |  | 141184 | -0.1427 | -0.1427 | difference_in_differences | hour | 0.2489 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0742 -0.1427 -0.3592 -0.0026 -0.0029” |  |

*Why e87_a is the main estimate:* Only estimate available for this estimand.

### e88 — T1_AI vs C1 on First activity (Any Activity), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e88_a | main | Table C.7, panel A: Any Activity, col (2) First activity, row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 10.8529 |  |  |  |  | 47328 | -0.0484 | -0.0484 | difference_in_differences | hour | 0.3616 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.1684 -0.0484 -0.1477 0.0069 0.0226” |  |

*Why e88_a is the main estimate:* Only estimate available for this estimand.

### e89 — T1_AI vs C1 on Last activity (Any Activity), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e89_a | main | Table C.7, panel A: Any Activity, col (3) Last activity, row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.5319 |  |  |  |  | 290864 | -0.1933 | -0.1933 | difference_in_differences | hour | 0.1784 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0356 -0.2048 -0.1933 0.0032 0.0053” |  |

*Why e89_a is the main estimate:* Only estimate available for this estimand.

### e90 — T1_AI vs C1 on Last activity (Any Activity), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e90_a | main | Table C.7, panel A: Any Activity, col (3) Last activity, row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.6761 |  |  |  |  | 149680 | -0.0351 | -0.0351 | difference_in_differences | hour | 0.2506 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1344** -0.2833 -0.0351 0.0083 0.0130” |  |

*Why e90_a is the main estimate:* Only estimate available for this estimand.

### e91 — T1_AI vs C1 on Last activity (Any Activity), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e91_a | main | Table C.7, panel A: Any Activity, col (3) Last activity, row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.3982 |  |  |  |  | 141184 | -0.3592 | -0.3592 | difference_in_differences | hour | 0.2543 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0742 -0.1427 -0.3592 -0.0026 -0.0029” |  |

*Why e91_a is the main estimate:* Only estimate available for this estimand.

### e92 — T1_AI vs C1 on Last activity (Any Activity), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e92_a | main | Table C.7, panel A: Any Activity, col (3) Last activity, row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.487 |  |  |  |  | 47328 | -0.1477 | -0.1477 | difference_in_differences | hour | 0.3987 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.1684 -0.0484 -0.1477 0.0069 0.0226” |  |

*Why e92_a is the main estimate:* Only estimate available for this estimand.

### e93 — T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e93_a | main | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0494 |  |  |  |  | 290864 | 0.0032 | 0.0032 | difference_in_differences |  | 0.0038 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0356 -0.2048 -0.1933 0.0032 0.0053” |  |

*Why e93_a is the main estimate:* Only estimate available for this estimand.

### e94 — T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e94_a | main | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0477 |  |  |  |  | 149680 | 0.0083 | 0.0083 | difference_in_differences |  | 0.0052 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1344** -0.2833 -0.0351 0.0083 0.0130” |  |

*Why e94_a is the main estimate:* Only estimate available for this estimand.

### e95 — T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e95_a | main | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0512 |  |  |  |  | 141184 | -0.0026 | -0.0026 | difference_in_differences |  | 0.0055 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0742 -0.1427 -0.3592 -0.0026 -0.0029” |  |

*Why e95_a is the main estimate:* Only estimate available for this estimand.

### e96 — T1_AI vs C1 on Unusual activity (10th %tile) (Any Activity), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e96_a | main | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0584 |  |  |  |  | 47328 | 0.0069 | 0.0069 | difference_in_differences |  | 0.0107 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.1684 -0.0484 -0.1477 0.0069 0.0226” |  |

*Why e96_a is the main estimate:* Only estimate available for this estimand.

### e97 — T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e97_a | main | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.1292 |  |  |  |  | 290864 | 0.0053 | 0.0053 | difference_in_differences |  | 0.0063 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0356 -0.2048 -0.1933 0.0032 0.0053” |  |

*Why e97_a is the main estimate:* Only estimate available for this estimand.

### e98 — T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e98_a | main | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.1196 |  |  |  |  | 149680 | 0.0130 | 0.013 | difference_in_differences |  | 0.0084 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1344** -0.2833 -0.0351 0.0083 0.0130” |  |

*Why e98_a is the main estimate:* Only estimate available for this estimand.

### e99 — T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e99_a | main | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.1395 |  |  |  |  | 141184 | -0.0029 | -0.0029 | difference_in_differences |  | 0.0094 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0742 -0.1427 -0.3592 -0.0026 -0.0029” |  |

*Why e99_a is the main estimate:* Only estimate available for this estimand.

### e100 — T1_AI vs C1 on Unusual activity (25th %tile) (Any Activity), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e100_a | main | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.1652 |  |  |  |  | 47328 | 0.0226 | 0.0226 | difference_in_differences |  | 0.018 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.1684 -0.0484 -0.1477 0.0069 0.0226” |  |

*Why e100_a is the main estimate:* Only estimate available for this estimand.

### e101 — T1_AI vs C1 on “Work” hours (Productive Activities), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e101_a | main | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.7395 |  |  |  |  | 290864 | 0.0346 | 0.0346 | difference_in_differences | hours | 0.0428 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0346 0.0159 0.0083 -0.0004 -0.0010” |  |

*Why e101_a is the main estimate:* Only estimate available for this estimand.

### e102 — T1_AI vs C1 on “Work” hours (Productive Activities), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e102_a | main | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.6884 |  |  |  |  | 149680 | 0.1200** | 0.12 | difference_in_differences | hours | 0.0567 |  |  | ** |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1200** -0.2090 -0.0059 0.0031 0.0082” |  |

*Why e102_a is the main estimate:* Only estimate available for this estimand.

### e103 — T1_AI vs C1 on “Work” hours (Productive Activities), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e103_a | main | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.7937 |  |  |  |  | 141184 | -0.0591 | -0.0591 | difference_in_differences | hours | 0.0651 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0591 0.2347 0.0107 -0.0043 -0.0110” |  |

*Why e103_a is the main estimate:* Only estimate available for this estimand.

### e104 — T1_AI vs C1 on “Work” hours (Productive Activities), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e104_a | main | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.9935 |  |  |  |  | 47328 | 0.0822 | 0.0822 | difference_in_differences | hours | 0.1296 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.0822 0.0431 -0.2626 -0.0041 0.0075” |  |

*Why e104_a is the main estimate:* Only estimate available for this estimand.

### e105 — T1_AI vs C1 on First activity (Productive Activities), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e105_a | main | Table C.7, panel B: Productive Activities, col (2) First activity, row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 11.4108 |  |  |  |  | 290864 | 0.0159 | 0.0159 | difference_in_differences | hour | 0.2032 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0346 0.0159 0.0083 -0.0004 -0.0010” |  |

*Why e105_a is the main estimate:* Only estimate available for this estimand.

### e106 — T1_AI vs C1 on First activity (Productive Activities), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e106_a | main | Table C.7, panel B: Productive Activities, col (2) First activity, row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 11.7987 |  |  |  |  | 149680 | -0.2090 | -0.209 | difference_in_differences | hour | 0.2848 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1200** -0.2090 -0.0059 0.0031 0.0082” |  |

*Why e106_a is the main estimate:* Only estimate available for this estimand.

### e107 — T1_AI vs C1 on First activity (Productive Activities), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e107_a | main | Table C.7, panel B: Productive Activities, col (2) First activity, row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 11.0049 |  |  |  |  | 141184 | 0.2347 | 0.2347 | difference_in_differences | hour | 0.2906 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0591 0.2347 0.0107 -0.0043 -0.0110” |  |

*Why e107_a is the main estimate:* Only estimate available for this estimand.

### e108 — T1_AI vs C1 on First activity (Productive Activities), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e108_a | main | Table C.7, panel B: Productive Activities, col (2) First activity, row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 10.8366 |  |  |  |  | 47328 | 0.0431 | 0.0431 | difference_in_differences | hour | 0.4233 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.0822 0.0431 -0.2626 -0.0041 0.0075” |  |

*Why e108_a is the main estimate:* Only estimate available for this estimand.

### e109 — T1_AI vs C1 on Last activity (Productive Activities), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e109_a | main | Table C.7, panel B: Productive Activities, col (3) Last activity, row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.6531 |  |  |  |  | 290864 | 0.0083 | 0.0083 | difference_in_differences | hour | 0.2017 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0346 0.0159 0.0083 -0.0004 -0.0010” |  |

*Why e109_a is the main estimate:* Only estimate available for this estimand.

### e110 — T1_AI vs C1 on Last activity (Productive Activities), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e110_a | main | Table C.7, panel B: Productive Activities, col (3) Last activity, row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.7975 |  |  |  |  | 149680 | -0.0059 | -0.0059 | difference_in_differences | hour | 0.2782 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1200** -0.2090 -0.0059 0.0031 0.0082” |  |

*Why e110_a is the main estimate:* Only estimate available for this estimand.

### e111 — T1_AI vs C1 on Last activity (Productive Activities), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e111_a | main | Table C.7, panel B: Productive Activities, col (3) Last activity, row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.5019 |  |  |  |  | 141184 | 0.0107 | 0.0107 | difference_in_differences | hour | 0.2937 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0591 0.2347 0.0107 -0.0043 -0.0110” |  |

*Why e111_a is the main estimate:* Only estimate available for this estimand.

### e112 — T1_AI vs C1 on Last activity (Productive Activities), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e112_a | main | Table C.7, panel B: Productive Activities, col (3) Last activity, row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 14.438 |  |  |  |  | 47328 | -0.2626 | -0.2626 | difference_in_differences | hour | 0.4664 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.0822 0.0431 -0.2626 -0.0041 0.0075” |  |

*Why e112_a is the main estimate:* Only estimate available for this estimand.

### e113 — T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e113_a | main | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0374 |  |  |  |  | 290864 | -0.0004 | -0.0004 | difference_in_differences |  | 0.0032 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0346 0.0159 0.0083 -0.0004 -0.0010” |  |

*Why e113_a is the main estimate:* Only estimate available for this estimand.

### e114 — T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e114_a | main | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0383 |  |  |  |  | 149680 | 0.0031 | 0.0031 | difference_in_differences |  | 0.0045 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1200** -0.2090 -0.0059 0.0031 0.0082” |  |

*Why e114_a is the main estimate:* Only estimate available for this estimand.

### e115 — T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e115_a | main | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0365 |  |  |  |  | 141184 | -0.0043 | -0.0043 | difference_in_differences |  | 0.0045 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0591 0.2347 0.0107 -0.0043 -0.0110” |  |

*Why e115_a is the main estimate:* Only estimate available for this estimand.

### e116 — T1_AI vs C1 on Unusual activity (10th %tile) (Productive Activities), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e116_a | main | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0416 |  |  |  |  | 47328 | -0.0041 | -0.0041 | difference_in_differences |  | 0.0086 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.0822 0.0431 -0.2626 -0.0041 0.0075” |  |

*Why e116_a is the main estimate:* Only estimate available for this estimand.

### e117 — T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e117_a | main | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Overall (N = 290,864) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0955 |  |  |  |  | 290864 | -0.0010 | -0.001 | difference_in_differences |  | 0.0053 |  |  |  |  | user | p. 39 ✓ “Overall Treated ×Post 0.0346 0.0159 0.0083 -0.0004 -0.0010” |  |

*Why e117_a is the main estimate:* Only estimate available for this estimand.

### e118 — T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e118_a | main | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Less experienced (N = 149,680) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0946 |  |  |  |  | 149680 | 0.0082 | 0.0082 | difference_in_differences |  | 0.0073 |  |  |  |  | user | p. 39 ✓ “Less experienced Treated×Post 0.1200** -0.2090 -0.0059 0.0031 0.0082” |  |

*Why e118_a is the main estimate:* Only estimate available for this estimand.

### e119 — T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e119_a | main | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Experienced (N = 141,184) Treated ×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.0965 |  |  |  |  | 141184 | -0.0110 | -0.011 | difference_in_differences |  | 0.0077 |  |  |  |  | user | p. 39 ✓ “Experienced Treated ×Post -0.0591 0.2347 0.0107 -0.0043 -0.0110” |  |

*Why e119_a is the main estimate:* Only estimate available for this estimand.

### e120 — T1_AI vs C1 on Unusual activity (25th %tile) (Productive Activities), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e120_a | main | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Pkg. contributor (N = 47,328) Treated×Post | User and day-of-the-week fixed effects, and a linear time trend |  | 0.1147 |  |  |  |  | 47328 | 0.0075 | 0.0075 | difference_in_differences |  | 0.015 |  |  |  |  | user | p. 39 ✓ “Pkg. contributor Treated×Post 0.0822 0.0431 -0.2626 -0.0041 0.0075” |  |

*Why e120_a is the main estimate:* Only estimate available for this estimand.

### e121 — T1_AI vs C1 on Output, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_121 | main | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0116 |  |  |  |  | 239912 | -0.0010 | -0.001 | difference_in_differences |  | 0.001 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post -0.0010 -0.0007 0.0029* -0.0007 -0.0002” |  |

*Why est_121 is the main estimate:* Only estimate of this estimand.

### e122 — T1_AI vs C1 on Output, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_122 | main | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.008 |  |  |  |  | 86200 | 0.0019 | 0.0019 | difference_in_differences |  | 0.0015 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019 0.0014 0.0047** 0.0007 0.0014” |  |

*Why est_122 is the main estimate:* Only estimate of this estimand.

### e123 — T1_AI vs C1 on Output, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_123 | main | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0136 |  |  |  |  | 153712 | -0.0027** | -0.0027 | difference_in_differences |  | 0.0014 |  |  | ** |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post -0.0027** -0.0019 0.0018 -0.0016** -0.0011” |  |

*Why est_123 is the main estimate:* Only estimate of this estimand.

### e124 — T1_AI vs C1 on Output, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_124 | main | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0171 |  |  |  |  | 63064 | -0.0036 | -0.0036 | difference_in_differences |  | 0.0025 |  |  |  |  | repositorytimesuser-level | p. 38 ✓ “Pkg. contributor Treated×Post 0.0326 0.0261 0.0225 0.0077 -0.0015” |  |

*Why est_124 is the main estimate:* Only estimate of this estimand.

### e125 — T1_AI vs C1 on Output (Shen, 2023), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_125 | main | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0108 |  |  |  |  | 239912 | -0.0007 | -0.0007 | difference_in_differences |  | 0.001 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post -0.0010 -0.0007 0.0029* -0.0007 -0.0002” |  |

*Why est_125 is the main estimate:* Only estimate of this estimand.

### e126 — T1_AI vs C1 on Output (Shen, 2023), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_126 | main | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0075 |  |  |  |  | 86200 | 0.0014 | 0.0014 | difference_in_differences |  | 0.0014 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019 0.0014 0.0047** 0.0007 0.0014” |  |

*Why est_126 is the main estimate:* Only estimate of this estimand.

### e127 — T1_AI vs C1 on Output (Shen, 2023), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_127 | main | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0128 |  |  |  |  | 153712 | -0.0019 | -0.0019 | difference_in_differences |  | 0.0013 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post -0.0027** -0.0019 0.0018 -0.0016** -0.0011” |  |

*Why est_127 is the main estimate:* Only estimate of this estimand.

### e128 — T1_AI vs C1 on Output (Shen, 2023), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_128 | main | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0163 |  |  |  |  | 63064 | -0.0021 | -0.0021 | difference_in_differences |  | 0.0024 |  |  |  |  | repositorytimesuser-level | p. 38 ✓ “Pkg. contributor Treated×Post 0.0326 0.0261 0.0225 0.0077 -0.0015” |  |

*Why est_128 is the main estimate:* Only estimate of this estimand.

### e129 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_129 | main | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0279 |  |  |  |  | 239912 | 0.0029* | 0.0029 | difference_in_differences |  | 0.0016 |  |  | * |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post -0.0010 -0.0007 0.0029* -0.0007 -0.0002” |  |

*Why est_129 is the main estimate:* Only estimate of this estimand.

### e130 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_130 | main | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0192 |  |  |  |  | 86200 | 0.0047** | 0.0047 | difference_in_differences |  | 0.0022 |  |  | ** |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019 0.0014 0.0047** 0.0007 0.0014” |  |

*Why est_130 is the main estimate:* Only estimate of this estimand.

### e131 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_131 | main | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0327 |  |  |  |  | 153712 | 0.0018 | 0.0018 | difference_in_differences |  | 0.0022 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post -0.0027** -0.0019 0.0018 -0.0016** -0.0011” |  |

*Why est_131 is the main estimate:* Only estimate of this estimand.

### e132 — T1_AI vs C1 on Output (Holub & Thies, 2023), for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_132 | main | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0405 |  |  |  |  | 63064 | 0.0011 | 0.0011 | difference_in_differences |  | 0.0036 |  |  |  |  | repositorytimesuser-level | p. 38 ✓ “Pkg. contributor Treated×Post 0.0326 0.0261 0.0225 0.0077 -0.0015” |  |

*Why est_132 is the main estimate:* Only estimate of this estimand.

### e133 — T1_AI vs C1 on Issue closed, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_133 | main | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0024 |  |  |  |  | 239912 | -0.0007 | -0.0007 | difference_in_differences |  | 0.0005 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post -0.0010 -0.0007 0.0029* -0.0007 -0.0002” |  |

*Why est_133 is the main estimate:* Only estimate of this estimand.

### e134 — T1_AI vs C1 on Issue closed, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_134 | main | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0014 |  |  |  |  | 86200 | 0.0007 | 0.0007 | difference_in_differences |  | 0.0006 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019 0.0014 0.0047** 0.0007 0.0014” |  |

*Why est_134 is the main estimate:* Only estimate of this estimand.

### e135 — T1_AI vs C1 on Issue closed, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_135 | main | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.003 |  |  |  |  | 153712 | -0.0016** | -0.0016 | difference_in_differences |  | 0.0007 |  |  | ** |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post -0.0027** -0.0019 0.0018 -0.0016** -0.0011” |  |

*Why est_135 is the main estimate:* Only estimate of this estimand.

### e136 — T1_AI vs C1 on Issue closed, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_136 | main | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0034 |  |  |  |  | 63064 | -0.0025** | -0.0025 | difference_in_differences |  | 0.0012 |  |  | ** |  | repositorytimesuser-level | p. 38 ✓ “Pkg. contributor Treated×Post 0.0326 0.0261 0.0225 0.0077 -0.0015” |  |

*Why est_136 is the main estimate:* Only estimate of this estimand.

### e137 — T1_AI vs C1 on PR merge ratio, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_137 | main | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.003 |  |  |  |  | 239912 | -0.0002 | -0.0002 | difference_in_differences |  | 0.0005 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post -0.0010 -0.0007 0.0029* -0.0007 -0.0002” |  |

*Why est_137 is the main estimate:* Only estimate of this estimand.

### e138 — T1_AI vs C1 on PR merge ratio, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_138 | main | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0013 |  |  |  |  | 86200 | 0.0014*** | 0.0014 | difference_in_differences |  | 0.0005 |  |  | *** |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019 0.0014 0.0047** 0.0007 0.0014” |  |

*Why est_138 is the main estimate:* Only estimate of this estimand.

### e139 — T1_AI vs C1 on PR merge ratio, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_139 | main | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0039 |  |  |  |  | 153712 | -0.0011 | -0.0011 | difference_in_differences |  | 0.0007 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post -0.0027** -0.0019 0.0018 -0.0016** -0.0011” |  |

*Why est_139 is the main estimate:* Only estimate of this estimand.

### e140 — T1_AI vs C1 on PR merge ratio, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_140 | main | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0047 |  |  |  |  | 63064 | 0.0001 | 0.0001 | difference_in_differences |  | 0.0011 |  |  |  |  | repositorytimesuser-level | p. 38 ✓ “Pkg. contributor Treated×Post 0.0326 0.0261 0.0225 0.0077 -0.0015” |  |

*Why est_140 is the main estimate:* Only estimate of this estimand.

### e141 — T1_AI vs C1 on PR opened, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_141 | main | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0054 |  |  |  |  | 239912 | 0.0008 | 0.0008 | difference_in_differences |  | 0.0007 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post 0.0008 0.0022 -0.0008 0.0001 0.0027” |  |

*Why est_141 is the main estimate:* Only estimate of this estimand.

### e142 — T1_AI vs C1 on PR opened, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_142 | main | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0041 |  |  |  |  | 86200 | 0.0019* | 0.0019 | difference_in_differences |  | 0.0011 |  |  | * |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019* 0.0059 0.0073*** 0.0000 0.0028” |  |

*Why est_142 is the main estimate:* Only estimate of this estimand.

### e143 — T1_AI vs C1 on PR opened, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_143 | main | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0061 |  |  |  |  | 153712 | 0.0001 | 0.0001 | difference_in_differences |  | 0.001 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post 0.0001 0.0002 -0.0058** 0.0001 0.0026” |  |

*Why est_143 is the main estimate:* Only estimate of this estimand.

### e144 — T1_AI vs C1 on PR opened, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_144 | main | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.008 |  |  |  |  | 63064 | 0.0003 | 0.0003 | difference_in_differences |  | 0.0016 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Pkg. contributor Treated×Post 0.0003 -0.0030 -0.0015 -0.0002 0.0031” |  |

*Why est_144 is the main estimate:* Only estimate of this estimand.

### e145 — T1_AI vs C1 on Avg. lines added per opened PR, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_145 | main | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.017 |  |  |  |  | 239912 | 0.0022 | 0.0022 | difference_in_differences | log points | 0.0027 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post 0.0008 0.0022 -0.0008 0.0001 0.0027” |  |

*Why est_145 is the main estimate:* Only estimate of this estimand.

### e146 — T1_AI vs C1 on Avg. lines added per opened PR, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_146 | main | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0134 |  |  |  |  | 86200 | 0.0059 | 0.0059 | difference_in_differences | log points | 0.0044 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019* 0.0059 0.0073*** 0.0000 0.0028” |  |

*Why est_146 is the main estimate:* Only estimate of this estimand.

### e147 — T1_AI vs C1 on Avg. lines added per opened PR, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_147 | main | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.019 |  |  |  |  | 153712 | 0.0002 | 0.0002 | difference_in_differences | log points | 0.0034 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post 0.0001 0.0002 -0.0058** 0.0001 0.0026” |  |

*Why est_147 is the main estimate:* Only estimate of this estimand.

### e148 — T1_AI vs C1 on Avg. lines added per opened PR, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_148 | main | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0238 |  |  |  |  | 63064 | -0.0030 | -0.003 | difference_in_differences | log points | 0.0058 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Pkg. contributor Treated×Post 0.0003 -0.0030 -0.0015 -0.0002 0.0031” |  |

*Why est_148 is the main estimate:* Only estimate of this estimand.

### e149 — T1_AI vs C1 on Avg. lines added per merged PR, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_149 | main | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0104 |  |  |  |  | 239912 | -0.0008 | -0.0008 | difference_in_differences | log points | 0.002 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post 0.0008 0.0022 -0.0008 0.0001 0.0027” |  |

*Why est_149 is the main estimate:* Only estimate of this estimand.

### e150 — T1_AI vs C1 on Avg. lines added per merged PR, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_150 | main | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0047 |  |  |  |  | 86200 | 0.0073*** | 0.0073 | difference_in_differences | log points | 0.0024 |  |  | *** |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019* 0.0059 0.0073*** 0.0000 0.0028” |  |

*Why est_150 is the main estimate:* Only estimate of this estimand.

### e151 — T1_AI vs C1 on Avg. lines added per merged PR, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_151 | main | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0135 |  |  |  |  | 153712 | -0.0058** | -0.0058 | difference_in_differences | log points | 0.0029 |  |  | ** |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post 0.0001 0.0002 -0.0058** 0.0001 0.0026” |  |

*Why est_151 is the main estimate:* Only estimate of this estimand.

### e152 — T1_AI vs C1 on Avg. lines added per merged PR, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_152 | main | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0153 |  |  |  |  | 63064 | -0.0015 | -0.0015 | difference_in_differences | log points | 0.0043 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Pkg. contributor Treated×Post 0.0003 -0.0030 -0.0015 -0.0002 0.0031” |  |

*Why est_152 is the main estimate:* Only estimate of this estimand.

### e153 — T1_AI vs C1 on Easy issue closed, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_153 | main | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0001 |  |  |  |  | 239912 | 0.0001 | 0.0001 | difference_in_differences |  | 0.0001 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post 0.0008 0.0022 -0.0008 0.0001 0.0027” |  |

*Why est_153 is the main estimate:* Only estimate of this estimand.

### e154 — T1_AI vs C1 on Easy issue closed, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_154 | main | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0 |  |  |  |  | 86200 | 0.0000 | 0.0 | difference_in_differences |  | 0.0 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019* 0.0059 0.0073*** 0.0000 0.0028” |  |

*Why est_154 is the main estimate:* Only estimate of this estimand.

### e155 — T1_AI vs C1 on Easy issue closed, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_155 | main | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0001 |  |  |  |  | 153712 | 0.0001 | 0.0001 | difference_in_differences |  | 0.0002 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post 0.0001 0.0002 -0.0058** 0.0001 0.0026” |  |

*Why est_155 is the main estimate:* Only estimate of this estimand.

### e156 — T1_AI vs C1 on Easy issue closed, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_156 | main | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0001 |  |  |  |  | 63064 | -0.0002 | -0.0002 | difference_in_differences |  | 0.0002 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Pkg. contributor Treated×Post 0.0003 -0.0030 -0.0015 -0.0002 0.0031” |  |

*Why est_156 is the main estimate:* Only estimate of this estimand.

### e157 — T1_AI vs C1 on Interactive Activity, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_157 | main | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 239,912) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0193 |  |  |  |  | 239912 | 0.0027** | 0.0027 | difference_in_differences |  | 0.0013 |  |  | ** |  | repositorytimesuser-level | p. 43 ✓ “Overall Treated ×Post 0.0008 0.0022 -0.0008 0.0001 0.0027” |  |

*Why est_157 is the main estimate:* Only estimate of this estimand.

### e158 — T1_AI vs C1 on Interactive Activity, for Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_158 | main | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 86,200) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0127 |  |  |  |  | 86200 | 0.0028 | 0.0028 | difference_in_differences |  | 0.0018 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Less experienced Treated×Post 0.0019* 0.0059 0.0073*** 0.0000 0.0028” |  |

*Why est_158 is the main estimate:* Only estimate of this estimand.

### e159 — T1_AI vs C1 on Interactive Activity, for Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_159 | main | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 153,712) Treated ×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.023 |  |  |  |  | 153712 | 0.0026 | 0.0026 | difference_in_differences |  | 0.0018 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Experienced Treated ×Post 0.0001 0.0002 -0.0058** 0.0001 0.0026” |  |

*Why est_159 is the main estimate:* Only estimate of this estimand.

### e160 — T1_AI vs C1 on Interactive Activity, for Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_160 | main | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 63,064) Treated×Post | DID with repository×user and day-of-the-week fixed effects |  | 0.0285 |  |  |  |  | 63064 | 0.0031 | 0.0031 | difference_in_differences |  | 0.0031 |  |  |  |  | repositorytimesuser-level | p. 43 ✓ “Pkg. contributor Treated×Post 0.0003 -0.0030 -0.0015 -0.0002 0.0031” |  |

*Why est_160 is the main estimate:* Only estimate of this estimand.

### e161 — T1_AI vs C1 on Output, for PyPI Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e161 | main | Table D.3, col (1) Output, row Overall (N = 33,512) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0078 |  |  |  |  | 33512 | -0.0042** | -0.0042 | difference_in_differences |  | 0.0021 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Overall (N = 33,512) Treated×Post” |  |

*Why est_e161 is the main estimate:* Appendix table

### e162 — T1_AI vs C1 on Output, for PyPI Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e162 | main | Table D.3, col (1) Output, row Less experienced (N = 12,784) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0055 |  |  |  |  | 12784 | -0.0004 | -0.0004 | difference_in_differences |  | 0.0029 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Less experienced Treated×Post” |  |

*Why est_e162 is the main estimate:* Appendix table

### e163 — T1_AI vs C1 on Output, for PyPI Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e163 | main | Table D.3, col (1) Output, row Experienced (N = 20,728) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0093 |  |  |  |  | 20728 | -0.0069** | -0.0069 | difference_in_differences |  | 0.0029 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Experienced (N = 20,728) Treated×Post” |  |

*Why est_e163 is the main estimate:* Appendix table

### e164 — T1_AI vs C1 on Output, for PyPI Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e164 | main | Table D.3, col (1) Output, row Pkg. contributor (N = 11,392) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0121 |  |  |  |  | 11392 | -0.0060 | -0.006 | difference_in_differences |  | 0.0042 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Pkg. contributor Treated×Post” |  |

*Why est_e164 is the main estimate:* Appendix table

### e165 — T1_AI vs C1 on Output (Shen, 2023), for PyPI Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e165 | main | Table D.3, col (2) Output (Shen, 2023), row Overall (N = 33,512) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0073 |  |  |  |  | 33512 | -0.0022 | -0.0022 | difference_in_differences |  | 0.0021 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Overall (N = 33,512) Treated×Post” |  |

*Why est_e165 is the main estimate:* Appendix table

### e166 — T1_AI vs C1 on Output (Shen, 2023), for PyPI Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e166 | main | Table D.3, col (2) Output (Shen, 2023), row Less experienced (N = 12,784) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0052 |  |  |  |  | 12784 | 0.0017 | 0.0017 | difference_in_differences |  | 0.0028 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Less experienced Treated×Post” |  |

*Why est_e166 is the main estimate:* Appendix table

### e167 — T1_AI vs C1 on Output (Shen, 2023), for PyPI Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e167 | main | Table D.3, col (2) Output (Shen, 2023), row Experienced (N = 20,728) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0086 |  |  |  |  | 20728 | -0.0048* | -0.0048 | difference_in_differences |  | 0.0029 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Experienced (N = 20,728) Treated×Post” |  |

*Why est_e167 is the main estimate:* Appendix table

### e168 — T1_AI vs C1 on Output (Shen, 2023), for PyPI Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e168 | main | Table D.3, col (2) Output (Shen, 2023), row Pkg. contributor (N = 11,392) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0123 |  |  |  |  | 11392 | -0.0024 | -0.0024 | difference_in_differences |  | 0.0042 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Pkg. contributor Treated×Post” |  |

*Why est_e168 is the main estimate:* Appendix table

### e169 — T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e169 | main | Table D.3, col (3) Output (Holub & Thies, 2023), row Overall (N = 33,512) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0227 |  |  |  |  | 33512 | -0.0007 | -0.0007 | difference_in_differences |  | 0.004 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Overall (N = 33,512) Treated×Post” |  |

*Why est_e169 is the main estimate:* Appendix table

### e170 — T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e170 | main | Table D.3, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 12,784) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0173 |  |  |  |  | 12784 | 0.0027 | 0.0027 | difference_in_differences |  | 0.0057 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Less experienced Treated×Post” |  |

*Why est_e170 is the main estimate:* Appendix table

### e171 — T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e171 | main | Table D.3, col (3) Output (Holub & Thies, 2023), row Experienced (N = 20,728) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0261 |  |  |  |  | 20728 | -0.0031 | -0.0031 | difference_in_differences |  | 0.0056 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Experienced (N = 20,728) Treated×Post” |  |

*Why est_e171 is the main estimate:* Appendix table

### e172 — T1_AI vs C1 on Output (Holub & Thies, 2023), for PyPI Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e172 | main | Table D.3, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 11,392) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0364 |  |  |  |  | 11392 | 0.0057 | 0.0057 | difference_in_differences |  | 0.0082 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Pkg. contributor Treated×Post” |  |

*Why est_e172 is the main estimate:* Appendix table

### e173 — T1_AI vs C1 on Issue closed, for PyPI Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e173 | main | Table D.3, col (4) Issue closed, row Overall (N = 33,512) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0016 |  |  |  |  | 33512 | -0.0021** | -0.0021 | difference_in_differences |  | 0.0009 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Overall (N = 33,512) Treated×Post” |  |

*Why est_e173 is the main estimate:* Appendix table

### e174 — T1_AI vs C1 on Issue closed, for PyPI Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e174 | main | Table D.3, col (4) Issue closed, row Less experienced (N = 12,784) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0007 |  |  |  |  | 12784 | -0.0019* | -0.0019 | difference_in_differences |  | 0.001 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Less experienced Treated×Post” |  |

*Why est_e174 is the main estimate:* Appendix table

### e175 — T1_AI vs C1 on Issue closed, for PyPI Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e175 | main | Table D.3, col (4) Issue closed, row Experienced (N = 20,728) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0022 |  |  |  |  | 20728 | -0.0023* | -0.0023 | difference_in_differences |  | 0.0013 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Experienced (N = 20,728) Treated×Post” |  |

*Why est_e175 is the main estimate:* Appendix table

### e176 — T1_AI vs C1 on Issue closed, for PyPI Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e176 | main | Table D.3, col (4) Issue closed, row Pkg. contributor (N = 11,392) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0011 |  |  |  |  | 11392 | -0.0037** | -0.0037 | difference_in_differences |  | 0.0019 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Pkg. contributor Treated×Post” |  |

*Why est_e176 is the main estimate:* Appendix table

### e177 — T1_AI vs C1 on PR merge ratio, for PyPI Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e177 | main | Table D.3, col (5) PR merge ratio, row Overall (N = 33,512) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0016 |  |  |  |  | 33512 | -0.0011 | -0.0011 | difference_in_differences |  | 0.0007 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Overall (N = 33,512) Treated×Post” |  |

*Why est_e177 is the main estimate:* Appendix table

### e178 — T1_AI vs C1 on PR merge ratio, for PyPI Less experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e178 | main | Table D.3, col (5) PR merge ratio, row Less experienced (N = 12,784) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0003 |  |  |  |  | 12784 | 0.0004 | 0.0004 | difference_in_differences |  | 0.0007 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Less experienced Treated×Post” |  |

*Why est_e178 is the main estimate:* Appendix table

### e179 — T1_AI vs C1 on PR merge ratio, for PyPI Experienced

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e179 | main | Table D.3, col (5) PR merge ratio, row Experienced (N = 20,728) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.0023 |  |  |  |  | 20728 | -0.0021* | -0.0021 | difference_in_differences |  | 0.0011 |  |  |  |  | repositorytimesuser-level | p. 44 ✓ “Experienced (N = 20,728) Treated×Post” |  |

*Why est_e179 is the main estimate:* Appendix table

### e180 — T1_AI vs C1 on PR merge ratio, for PyPI Pkg. contributor

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e180 | main | Table D.3, col (5) PR merge ratio, row Pkg. contributor (N = 11,392) Treated×Post | DID with repository×user fixed effects and day-of-the-week fixed effects |  | 0.002 |  |  |  |  | 11392 | -0.0025 | -0.0025 | difference_in_differences |  | 0.0017 |  |  |  |  | repositorytimesuser-level | p. 20 ✓ “Pkg. contributor Treated×Post” |  |

*Why est_e180 is the main estimate:* Appendix table

### e181 — T3_AI vs C3 on Google searches for VPN services, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e181 | main | text | Generalized synthetic control method |  |  |  |  |  |  |  | 20.6 | 20.6 | other | percentage points |  |  |  |  |  |  | p. 24 ✓ “On average, the share of queries on VPNs was 20.6 percentage points higher in Italy over the workweek.” |  |

*Why est_e181 is the main estimate:* Text summarizing the main finding of Figure E.2

### e182 — T3_AI vs C3 on Google searches for VPN services, for Overall, at April 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e182 | main | text | Generalized synthetic control method |  |  |  |  |  |  |  | 52.2 | 52.2 | other | percentage points |  |  |  |  |  |  | p. 24 ✓ “The estimated effect on April 3 is sizeable: the share of searches on VPNs increases by 52.2 percentage points.” |  |

*Why est_e182 is the main estimate:* Text stating a specific daily estimate from Figure E.2

### e183 — T3_AI vs C3 on TOR bridge relay users, for Overall

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e183 | main | text | Generalized synthetic control method |  |  |  |  |  |  |  | 9.4 | 9.4 | other | percentage points |  |  |  |  |  |  | p. 24 ✓ “Usage of TOR bridges remained elevated for the entire workweek, with an increase in user numbers—on average—of approximately 9.4 percentage points.” |  |

*Why est_e183 is the main estimate:* Text summarizing the main finding of Figure E.2

### Effect estimates in the exhibits that belong to no estimand

- text, Page 4: Effect of ChatGPT ban on output-related activity of less experienced users over 2 days
- Table C.5, All Treated x Post rows in Panel A and B: Placebo effect in calendar week prior to ChatGPT ban
- Table C.6, All Treated x Post rows in Panel A and B: Placebo effect in calendar week prior to Easter 2022

*Pass c was asked in 6 request(s) of 20, 20, 40, 40, 40, 23 estimands.*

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
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "not_stated" (p. 1 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["entry_level"] (p. 5 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Difference-in-differences exploiting the ChatGPT ban in Italy on GitHub users' productivity." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "GitHub User-Level Analysis" |
| task_label | "programming" (p. 8 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "User-level output quantity and quality on GitHub." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 4 ✓) |
| sample_population | "GitHub users in Italy" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No access to ChatGPT due to ban" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT access" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "GitHub users in Austria, France, and Spain" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Austria", "France", "Spain"] (p. 8 ✓) |
| n_arm | 36358 (p. 28 ✓) |
| arm_description | "Access to ChatGPT" (p. 8 ✓) |
| arm_notes | "Treatment arm includes pre-ban Italian users and the non-banned control countries." |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "GitHub Repository-User-Level Analysis" |
| task_label | "programming" (p. 7 ✓) |
| soc_major_group | "15" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Repository-level analysis evaluating output while holding project complexity constant." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 4 ✓) |
| sample_population | "subset of users working on multiple repositories" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["Italy"] (p. 8 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No access to ChatGPT due to ban" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT access" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "subset of users working on multiple repositories" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["Austria", "France", "Spain"] (p. 8 ✓) |
| n_arm | 36358 (p. 28 ✓) |
| arm_description | "Access to ChatGPT" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Country-level VPN and TOR usage" |
| task_label | "other" [proposed: Internet search and browsing behavior] (p. 23 ✓) |
| soc_major_group | "not_applicable" (p. 23 ✓) |
| task_structure | "open_ended" (p. 23 ✓) |
| task_embodiment | "remote" (p. 23 ✓) |
| task_notes | "Country-level metrics indicating adaptation and ban circumvention." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT ban (Country)" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 24 ✓) |
| sample_population | "Internet users in Italy" (p. 4 ✓) |
| sample_population_type | "general_population" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 23 ✓) |
| countries | ["Italy"] (p. 23 ✓) |
| n_arm | null (p. 24 ✓) |
| arm_description | "Subject to ChatGPT ban" (p. 24 ✓) |
| arm_notes | null |
| ai_model | null (p. 6 ✓) |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null (p. 6 ✓) |
| ai_measure | null (p. 6 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT access (Country)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "Internet users in 24 EU control countries" (p. 23 ✓) |
| sample_population_type | "general_population" (p. 23 ✓) |
| sample_expertise | "novice" (p. 23 ✓) |
| sample_representativeness | "population_wide" (p. 23 ✓) |
| countries | ["European Union"] (p. 23 ✓) |
| n_arm | 25 (p. 24 ✓) |
| arm_description | "Access to ChatGPT" (p. 24 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| is_agentic | false (p. 6 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 486 result row(s) (183 reference-arm rows, 366 marked main). Quotes found: 899/899.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Output | Overall |  | reference | ✓ |  | 0.2314 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | Overall |  | main | ✓ |  |  |  | 0.0062 | 0.0076 |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | Overall |  | robustness |  |  |  |  | 0.0116*** | 0.0043 |  | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | Overall |  | robustness |  |  |  |  | 0.0062 | 0.0076 |  | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output | Overall |  | robustness |  |  |  |  | 0.0062 |  | 0.96 | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Output | Less experienced |  | reference | ✓ |  | 0.2339 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | main | ✓ |  |  |  | 0.0193* | 0.0107 |  | Table 1, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | robustness |  |  |  |  | 0.0177*** | 0.0061 |  | Table C.2, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | robustness |  |  |  |  | 0.0193* | 0.0107 |  | Table C.3, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output | Less experienced |  | robustness |  |  |  |  | 0.0193* |  | 0.179 | Table C.8, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 149,680) Treated×Post |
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
| T1 | C |  | Output (Shen, 2023) | Overall |  | reference | ✓ |  | 0.2283 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Overall |  | main | ✓ |  |  |  | 0.0102 | 0.0075 |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Overall |  | robustness |  |  |  |  | 0.0128*** | 0.0042 |  | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Overall |  | robustness |  |  |  |  | 0.0102 | 0.0075 |  | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Overall |  | robustness |  |  |  |  | 0.0102 |  | 0.602 | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Output (Shen, 2023) | Less experienced |  | reference | ✓ |  | 0.2316 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Less experienced |  | main | ✓ |  |  |  | 0.0216** | 0.0107 |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Less experienced |  | robustness |  |  |  |  | 0.0177*** | 0.0061 |  | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Less experienced |  | robustness |  |  |  |  | 0.0216** | 0.0107 |  | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Less experienced |  | robustness |  |  |  |  | 0.0216** |  | 0.085 | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Output (Shen, 2023) | Experienced |  | reference | ✓ |  | 0.2249 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Experienced |  | main | ✓ |  |  |  | -0.0020 | 0.0106 |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Experienced |  | robustness |  |  |  |  | 0.0079 | 0.0059 |  | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Experienced |  | robustness |  |  |  |  | -0.0020 | 0.0106 |  | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Shen, 2023) | Experienced |  | robustness |  |  |  |  | -0.0020 |  | 0.999 | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Output (Shen, 2023) | Pkg. contributor |  | reference | ✓ |  | 0.2644 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0164 | 0.02 |  | Table 1, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Pkg. contributor |  | robustness |  |  |  |  | 0.0150 | 0.0108 |  | Table C.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Pkg. contributor |  | robustness |  |  |  |  | 0.0164 | 0.02 |  | Table C.3, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Shen, 2023) | Pkg. contributor |  | robustness |  |  |  |  | 0.0164 |  | 0.96 | Table C.8, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Output (Holub & Thies, 2023) | Overall |  | reference | ✓ |  | 0.2624 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Overall |  | main | ✓ |  |  |  | 0.0090 | 0.008 |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Overall |  | robustness |  |  |  |  | 0.0147*** | 0.0045 |  | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Overall |  | robustness |  |  |  |  | 0.0090 | 0.008 |  | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Overall |  | robustness |  |  |  |  | 0.0090 |  | 0.823 | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Output (Holub & Thies, 2023) | Less experienced |  | reference | ✓ |  | 0.2519 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Less experienced |  | main | ✓ |  |  |  | 0.0203* | 0.0111 |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Less experienced |  | robustness |  |  |  |  | 0.0186*** | 0.0062 |  | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Less experienced |  | robustness |  |  |  |  | 0.0203* | 0.0111 |  | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Less experienced |  | robustness |  |  |  |  | 0.0203* |  | 0.157 | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Output (Holub & Thies, 2023) | Experienced |  | reference | ✓ |  | 0.2734 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Experienced |  | main | ✓ |  |  |  | -0.0030 | 0.0116 |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Experienced |  | robustness |  |  |  |  | 0.0108* | 0.0064 |  | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Experienced |  | robustness |  |  |  |  | -0.0030 | 0.0116 |  | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Experienced |  | robustness |  |  |  |  | -0.0030 |  | 0.998 | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Output (Holub & Thies, 2023) | Pkg. contributor |  | reference | ✓ |  | 0.3312 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0270 | 0.0215 |  | Table 1, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Pkg. contributor |  | robustness |  |  |  |  | 0.0194* | 0.0115 |  | Table C.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Pkg. contributor |  | robustness |  |  |  |  | 0.0270 | 0.0215 |  | Table C.3, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Output (Holub & Thies, 2023) | Pkg. contributor |  | robustness |  |  |  |  | 0.0270 |  | 0.71 | Table C.8, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Issue closed | Overall |  | reference | ✓ |  | 0.0142 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | Overall |  | main | ✓ |  |  |  | -0.0045** | 0.0022 |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | Overall |  | robustness |  |  |  |  | -0.0005 | 0.0011 |  | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | Overall |  | robustness |  |  |  |  | -0.0045** | 0.0022 |  | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Issue closed | Overall |  | robustness |  |  |  |  | -0.0045** |  | 0.083 | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Issue closed | Less experienced |  | reference | ✓ |  | 0.0089 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Issue closed | Less experienced |  | main | ✓ |  |  |  | -0.0017 | 0.0023 |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Issue closed | Less experienced |  | robustness |  |  |  |  | 0.0027** | 0.0013 |  | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Issue closed | Less experienced |  | robustness |  |  |  |  | -0.0017 | 0.0023 |  | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Issue closed | Less experienced |  | robustness |  |  |  |  | -0.0017 |  | 0.96 | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Issue closed | Experienced |  | reference | ✓ |  | 0.0198 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Issue closed | Experienced |  | main | ✓ |  |  |  | -0.0077* | 0.0039 |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Issue closed | Experienced |  | robustness |  |  |  |  | -0.0043** | 0.002 |  | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Issue closed | Experienced |  | robustness |  |  |  |  | -0.0077* | 0.0039 |  | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Issue closed | Experienced |  | robustness |  |  |  |  | -0.0077* |  | 0.11 | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Issue closed | Pkg. contributor |  | reference | ✓ |  | 0.0267 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Issue closed | Pkg. contributor |  | main | ✓ |  |  |  | -0.0151* | 0.0084 |  | Table 1, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Issue closed | Pkg. contributor |  | robustness |  |  |  |  | -0.0095** | 0.004 |  | Table C.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Issue closed | Pkg. contributor |  | robustness |  |  |  |  | -0.0151* | 0.0084 |  | Table C.3, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Issue closed | Pkg. contributor |  | robustness |  |  |  |  | -0.0151* |  | 0.179 | Table C.8, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | PR merge ratio | Overall |  | reference | ✓ |  | 0.0359 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Overall |  | main | ✓ |  |  |  | 0.0045 | 0.003 |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Overall |  | robustness |  |  |  |  | 0.0056*** | 0.0015 |  | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Overall |  | robustness |  |  |  |  | 0.0045 | 0.003 |  | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Overall |  | robustness |  |  |  |  | 0.0045 |  | 0.426 | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | PR merge ratio | Less experienced |  | reference | ✓ |  | 0.0258 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR merge ratio | Less experienced |  | main | ✓ |  |  |  | 0.0118*** | 0.0035 |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR merge ratio | Less experienced |  | robustness |  |  |  |  | 0.0095*** | 0.0018 |  | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR merge ratio | Less experienced |  | robustness |  |  |  |  | 0.0118*** | 0.0035 |  | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR merge ratio | Less experienced |  | robustness |  |  |  |  | 0.0118*** |  | 0.0 | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | PR merge ratio | Experienced |  | reference | ✓ |  | 0.0467 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Experienced |  | main | ✓ |  |  |  | -0.0034 | 0.0052 |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Experienced |  | robustness |  |  |  |  | 0.0013 | 0.0025 |  | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Experienced |  | robustness |  |  |  |  | -0.0034 | 0.0052 |  | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR merge ratio | Experienced |  | robustness |  |  |  |  | -0.0034 |  | 0.971 | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | PR merge ratio | Pkg. contributor |  | reference | ✓ |  | 0.0615 |  |  |  |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR merge ratio | Pkg. contributor |  | main | ✓ |  |  |  | 0.0113 | 0.0104 |  | Table 1, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR merge ratio | Pkg. contributor |  | robustness |  |  |  |  | -0.0001 | 0.0049 |  | Table C.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR merge ratio | Pkg. contributor |  | robustness |  |  |  |  | 0.0113 | 0.0104 |  | Table C.3, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR merge ratio | Pkg. contributor |  | robustness |  |  |  |  | 0.0113 |  | 0.835 | Table C.8, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | PR opened | Overall |  | reference | ✓ |  | 0.0402 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | Overall |  | main | ✓ |  |  |  | 0.0000 | 0.0034 |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | Overall |  | robustness |  |  |  |  | 0.0035** | 0.0017 | ** | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | Overall |  | robustness |  |  |  |  | 0.0000 | 0.0034 |  | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR opened | Overall |  | robustness |  |  |  |  | 0.0000 |  | 0.999 | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | PR opened | Less experienced |  | reference | ✓ |  | 0.0315 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR opened | Less experienced |  | main | ✓ |  |  |  | 0.0040 | 0.004 |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR opened | Less experienced |  | robustness |  |  |  |  | 0.0056*** | 0.0021 | *** | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR opened | Less experienced |  | robustness |  |  |  |  | 0.0040 | 0.004 |  | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR opened | Less experienced |  | robustness |  |  |  |  | 0.0040 |  | 0.898 | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | PR opened | Experienced |  | reference | ✓ |  | 0.0494 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR opened | Experienced |  | main | ✓ |  |  |  | -0.0046 | 0.0056 |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR opened | Experienced |  | robustness |  |  |  |  | 0.0012 | 0.0029 |  | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR opened | Experienced |  | robustness |  |  |  |  | -0.0046 | 0.0056 |  | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | PR opened | Experienced |  | robustness |  |  |  |  | -0.0046 |  | 0.96 | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | PR opened | Pkg. contributor |  | reference | ✓ |  | 0.0661 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR opened | Pkg. contributor |  | main | ✓ |  |  |  | -0.0221* | 0.0117 | * | Table 1, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR opened | Pkg. contributor |  | robustness |  |  |  |  | -0.0083 | 0.0057 |  | Table C.2, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR opened | Pkg. contributor |  | robustness |  |  |  |  | -0.0221* | 0.0117 | * | Table C.3, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR opened | Pkg. contributor |  | robustness |  |  |  |  | -0.0221* |  | * | Table C.8, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Avg. lines added per opened PR | Overall |  | reference | ✓ |  | 0.1581 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Overall |  | main | ✓ |  |  |  | -0.0039 | 0.0148 |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Overall |  | robustness |  |  |  |  | 0.0180** | 0.0078 | ** | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Overall |  | robustness |  |  |  |  | -0.0039 | 0.0148 |  | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Overall |  | robustness |  |  |  |  | -0.0039 |  | 0.998 | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Avg. lines added per opened PR | Less experienced |  | reference | ✓ |  | 0.1358 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Less experienced |  | main | ✓ |  |  |  | 0.0211 | 0.0186 |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Less experienced |  | robustness |  |  |  |  | 0.0322*** | 0.01 | *** | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Less experienced |  | robustness |  |  |  |  | 0.0211 | 0.0186 |  | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Less experienced |  | robustness |  |  |  |  | 0.0211 |  | 0.823 | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Avg. lines added per opened PR | Experienced |  | reference | ✓ |  | 0.1817 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Experienced |  | main | ✓ |  |  |  | -0.0324 | 0.0237 |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Experienced |  | robustness |  |  |  |  | 0.0025 | 0.0121 |  | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Experienced |  | robustness |  |  |  |  | -0.0324 | 0.0237 |  | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Experienced |  | robustness |  |  |  |  | -0.0324 |  | 0.581 | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Avg. lines added per opened PR | Pkg. contributor |  | reference | ✓ |  | 0.2356 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Pkg. contributor |  | main | ✓ |  |  |  | -0.0933* | 0.0477 | * | Table 1, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Pkg. contributor |  | robustness |  |  |  |  | -0.0269 | 0.024 |  | Table C.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Pkg. contributor |  | robustness |  |  |  |  | -0.0933* | 0.0477 | * | Table C.3, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per opened PR | Pkg. contributor |  | robustness |  |  |  |  | -0.0933* |  | * | Table C.8, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Avg. lines added per merged PR | Overall |  | reference | ✓ |  | 0.1439 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Overall |  | main | ✓ |  |  |  | 0.0220 | 0.0135 |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Overall |  | robustness |  |  |  |  | 0.0249*** | 0.007 | *** | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Overall |  | robustness |  |  |  |  | 0.0220 | 0.0135 |  | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Overall |  | robustness |  |  |  |  | 0.0220 |  | 0.311 | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Avg. lines added per merged PR | Less experienced |  | reference | ✓ |  | 0.1148 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Less experienced |  | main | ✓ |  |  |  | 0.0456*** | 0.0164 | *** | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Less experienced |  | robustness |  |  |  |  | 0.0402*** | 0.0087 | *** | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Less experienced |  | robustness |  |  |  |  | 0.0456*** | 0.0164 | *** | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Less experienced |  | robustness |  |  |  |  | 0.0456*** |  | *** | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Avg. lines added per merged PR | Experienced |  | reference | ✓ |  | 0.1749 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Experienced |  | main | ✓ |  |  |  | -0.0031 | 0.0221 |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Experienced |  | robustness |  |  |  |  | 0.0079 | 0.0112 |  | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Experienced |  | robustness |  |  |  |  | -0.0031 | 0.0221 |  | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Experienced |  | robustness |  |  |  |  | -0.0031 |  | 0.999 | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Avg. lines added per merged PR | Pkg. contributor |  | reference | ✓ |  | 0.221 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Pkg. contributor |  | main | ✓ |  |  |  | 0.0226 | 0.0422 |  | Table 1, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Pkg. contributor |  | robustness |  |  |  |  | -0.0006 | 0.0219 |  | Table C.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Pkg. contributor |  | robustness |  |  |  |  | 0.0226 | 0.0422 |  | Table C.3, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. lines added per merged PR | Pkg. contributor |  | robustness |  |  |  |  | 0.0226 |  | 0.989 | Table C.8, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Easy issue closed | Overall |  | reference | ✓ |  | 0.0007 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Overall |  | main | ✓ |  |  |  | -0.0004 | 0.0004 |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Overall |  | robustness |  |  |  |  | 0.0002 | 0.0002 |  | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Overall |  | robustness |  |  |  |  | -0.0004 | 0.0004 |  | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Overall |  | robustness |  |  |  |  | -0.0004 |  | 0.956 | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Easy issue closed | Less experienced |  | reference | ✓ |  | 0.0005 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Easy issue closed | Less experienced |  | main | ✓ |  |  |  | -0.0004 | 0.0004 |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Easy issue closed | Less experienced |  | robustness |  |  |  |  | 0.0002 | 0.0002 |  | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Easy issue closed | Less experienced |  | robustness |  |  |  |  | -0.0004 | 0.0004 |  | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Easy issue closed | Less experienced |  | robustness |  |  |  |  | -0.0004 |  | 0.823 | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Easy issue closed | Experienced |  | reference | ✓ |  | 0.0009 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Experienced |  | main | ✓ |  |  |  | -0.0003 | 0.0008 |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Experienced |  | robustness |  |  |  |  | 0.0001 | 0.0004 |  | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Experienced |  | robustness |  |  |  |  | -0.0003 | 0.0008 |  | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Easy issue closed | Experienced |  | robustness |  |  |  |  | -0.0003 |  | 0.996 | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Easy issue closed | Pkg. contributor |  | reference | ✓ |  | 0.0014 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Easy issue closed | Pkg. contributor |  | main | ✓ |  |  |  | -0.0021* | 0.0011 | * | Table 1, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Easy issue closed | Pkg. contributor |  | robustness |  |  |  |  | -0.0010* | 0.0006 | * | Table C.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Easy issue closed | Pkg. contributor |  | robustness |  |  |  |  | -0.0021* | 0.0011 | * | Table C.3, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Easy issue closed | Pkg. contributor |  | robustness |  |  |  |  | -0.0021* |  | * | Table C.8, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Interactive Activity | Overall |  | reference | ✓ |  | 0.0637 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Overall |  | main | ✓ |  |  |  | 0.0006 | 0.0043 |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Overall |  | robustness |  |  |  |  | 0.0011 | 0.0022 |  | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Overall |  | robustness |  |  |  |  | 0.0006 | 0.0043 |  | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Overall |  | robustness |  |  |  |  | 0.0006 |  | 0.999 | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 290,864) Treated×Post |
| T1 | C |  | Interactive Activity | Less experienced |  | reference | ✓ |  | 0.034 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Interactive Activity | Less experienced |  | main | ✓ |  |  |  | 0.0037 | 0.0045 |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Interactive Activity | Less experienced |  | robustness |  |  |  |  | 0.0016 | 0.0024 |  | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Interactive Activity | Less experienced |  | robustness |  |  |  |  | 0.0037 | 0.0045 |  | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Interactive Activity | Less experienced |  | robustness |  |  |  |  | 0.0037 |  | 0.96 | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Interactive Activity | Experienced |  | reference | ✓ |  | 0.0953 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Experienced |  | main | ✓ |  |  |  | -0.0028 | 0.0077 |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Experienced |  | robustness |  |  |  |  | 0.0004 | 0.0039 |  | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Experienced |  | robustness |  |  |  |  | -0.0028 | 0.0077 |  | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Interactive Activity | Experienced |  | robustness |  |  |  |  | -0.0028 |  | 0.996 | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Interactive Activity | Pkg. contributor |  | reference | ✓ |  | 0.1393 |  |  |  |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Interactive Activity | Pkg. contributor |  | main | ✓ |  |  |  | 0.0127 | 0.0158 |  | Table 1, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Interactive Activity | Pkg. contributor |  | robustness |  |  |  |  | 0.0005 | 0.0081 |  | Table C.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Interactive Activity | Pkg. contributor |  | robustness |  |  |  |  | 0.0127 | 0.0158 |  | Table C.3, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Interactive Activity | Pkg. contributor |  | robustness |  |  |  |  | 0.0127 |  | 0.96 | Table C.8, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Any Event | Overall |  | reference | ✓ |  | 0.3358 |  |  |  |  | Table C.4, panel A, col (1) Any Event, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Any Event | Overall |  | main | ✓ |  |  |  | 0.0091 | 0.009 |  | Table C.4, panel A, col (1) Any Event, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Any Event | Less experienced |  | reference | ✓ |  | 0.3191 |  |  |  |  | Table C.4, panel A, col (1) Any Event, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Any Event | Less experienced |  | main | ✓ |  |  |  | 0.0282** | 0.0124 |  | Table C.4, panel A, col (1) Any Event, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Any Event | Experienced |  | reference | ✓ |  | 0.3534 |  |  |  |  | Table C.4, panel A, col (1) Any Event, row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | Any Event | Experienced |  | main | ✓ |  |  |  | -0.0116 | 0.0133 |  | Table C.4, panel A, col (1) Any Event, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Any Event | Pkg. contributor |  | reference | ✓ |  | 0.4088 |  |  |  |  | Table C.4, panel A, col (1) Any Event, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Any Event | Pkg. contributor |  | main | ✓ |  |  |  | 0.0311 | 0.0233 |  | Table C.4, panel A, col (1) Any Event, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Commit | Overall |  | reference | ✓ |  | 0.2215 |  |  |  |  | Table C.4, panel A, col (2) Commit, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Commit | Overall |  | main | ✓ |  |  |  | 0.0084 | 0.0075 |  | Table C.4, panel A, col (2) Commit, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Commit | Less experienced |  | reference | ✓ |  | 0.2272 |  |  |  |  | Table C.4, panel A, col (2) Commit, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Commit | Less experienced |  | main | ✓ |  |  |  | 0.0220** | 0.0106 |  | Table C.4, panel A, col (2) Commit, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Commit | Experienced |  | reference | ✓ |  | 0.2155 |  |  |  |  | Table C.4, panel A, col (2) Commit, row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | Commit | Experienced |  | main | ✓ |  |  |  | -0.0061 | 0.0105 |  | Table C.4, panel A, col (2) Commit, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Commit | Pkg. contributor |  | reference | ✓ |  | 0.2521 |  |  |  |  | Table C.4, panel A, col (2) Commit, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Commit | Pkg. contributor |  | main | ✓ |  |  |  | 0.0242 | 0.0199 |  | Table C.4, panel A, col (2) Commit, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | PR merged | Overall |  | reference | ✓ |  | 0.0371 |  |  |  |  | Table C.4, panel A, col (3) PR merged, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merged | Overall |  | main | ✓ |  |  |  | 0.0047 | 0.0031 |  | Table C.4, panel A, col (3) PR merged, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | PR merged | Less experienced |  | reference | ✓ |  | 0.0265 |  |  |  |  | Table C.4, panel A, col (3) PR merged, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR merged | Less experienced |  | main | ✓ |  |  |  | 0.0118*** | 0.0035 |  | Table C.4, panel A, col (3) PR merged, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | PR merged | Experienced |  | reference | ✓ |  | 0.0483 |  |  |  |  | Table C.4, panel A, col (3) PR merged, row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | PR merged | Experienced |  | main | ✓ |  |  |  | -0.0029 | 0.0053 |  | Table C.4, panel A, col (3) PR merged, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | PR merged | Pkg. contributor |  | reference | ✓ |  | 0.0635 |  |  |  |  | Table C.4, panel A, col (3) PR merged, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR merged | Pkg. contributor |  | main | ✓ |  |  |  | 0.0107 | 0.0107 |  | Table C.4, panel A, col (3) PR merged, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | PR merge ratio (Holub & Thies, 2023) | Overall |  | reference | ✓ |  | 0.013 |  |  |  |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PR merge ratio (Holub & Thies, 2023) | Overall |  | main | ✓ |  |  |  | 0.0017 | 0.0018 |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | PR merge ratio (Holub & Thies, 2023) | Less experienced |  | reference | ✓ |  | 0.0122 |  |  |  |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PR merge ratio (Holub & Thies, 2023) | Less experienced |  | main | ✓ |  |  |  | 0.0037 | 0.0024 |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | PR merge ratio (Holub & Thies, 2023) | Experienced |  | reference | ✓ |  | 0.0138 |  |  |  |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | PR merge ratio (Holub & Thies, 2023) | Experienced |  | main | ✓ |  |  |  | -0.0004 | 0.0028 |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | PR merge ratio (Holub & Thies, 2023) | Pkg. contributor |  | reference | ✓ |  | 0.0171 |  |  |  |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PR merge ratio (Holub & Thies, 2023) | Pkg. contributor |  | main | ✓ |  |  |  | -0.0024 | 0.005 |  | Table C.4, panel A, col (4) PR merge ratio (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Avg. files edited per merged PR | Overall |  | reference | ✓ |  | 0.063 |  |  |  |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Avg. files edited per merged PR | Overall |  | main | ✓ |  |  |  | 0.0119** | 0.006 |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Avg. files edited per merged PR | Less experienced |  | reference | ✓ |  | 0.0498 |  |  |  |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Avg. files edited per merged PR | Less experienced |  | main | ✓ |  |  |  | 0.0224*** | 0.0074 |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Avg. files edited per merged PR | Experienced |  | reference | ✓ |  | 0.0769 |  |  |  |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | Avg. files edited per merged PR | Experienced |  | main | ✓ |  |  |  | 0.0005 | 0.0098 |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Avg. files edited per merged PR | Pkg. contributor |  | reference | ✓ |  | 0.0971 |  |  |  |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Avg. files edited per merged PR | Pkg. contributor |  | main | ✓ |  |  |  | 0.0277 | 0.0195 |  | Table C.4, panel A, col (5) Avg. files edited per merged PR, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Outputs (Intensive) | Overall |  | reference | ✓ |  | 0.3706 |  |  |  |  | Table C.4, panel B, col (1) Outputs, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Outputs (Intensive) | Overall |  | main | ✓ |  |  |  | 0.0122 | 0.0145 |  | Table C.4, panel B, col (1) Outputs, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Outputs (Intensive) | Less experienced |  | reference | ✓ |  | 0.3538 |  |  |  |  | Table C.4, panel B, col (1) Outputs, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Outputs (Intensive) | Less experienced |  | main | ✓ |  |  |  | 0.0407** | 0.019 |  | Table C.4, panel B, col (1) Outputs, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Outputs (Intensive) | Experienced |  | reference | ✓ |  | 0.3884 |  |  |  |  | Table C.4, panel B, col (1) Outputs, row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | Outputs (Intensive) | Experienced |  | main | ✓ |  |  |  | -0.0191 | 0.0222 |  | Table C.4, panel B, col (1) Outputs, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Outputs (Intensive) | Pkg. contributor |  | reference | ✓ |  | 0.4802 |  |  |  |  | Table C.4, panel B, col (1) Outputs, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Outputs (Intensive) | Pkg. contributor |  | main | ✓ |  |  |  | -0.0002 | 0.0445 |  | Table C.4, panel B, col (1) Outputs, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Outputs (Shen, 2023) (Intensive) | Overall |  | reference | ✓ |  | 0.3727 |  |  |  |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Outputs (Shen, 2023) (Intensive) | Overall |  | main | ✓ |  |  |  | 0.0164 | 0.0146 |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Outputs (Shen, 2023) (Intensive) | Less experienced |  | reference | ✓ |  | 0.3545 |  |  |  |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Outputs (Shen, 2023) (Intensive) | Less experienced |  | main | ✓ |  |  |  | 0.0464** | 0.0191 |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Outputs (Shen, 2023) (Intensive) | Experienced |  | reference | ✓ |  | 0.3919 |  |  |  |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | Outputs (Shen, 2023) (Intensive) | Experienced |  | main | ✓ |  |  |  | -0.0164 | 0.0224 |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Outputs (Shen, 2023) (Intensive) | Pkg. contributor |  | reference | ✓ |  | 0.4852 |  |  |  |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Outputs (Shen, 2023) (Intensive) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0033 | 0.0445 |  | Table C.4, panel B, col (2) Outputs (Shen, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Outputs (Holub & Thies, 2023) (Intensive) | Overall |  | reference | ✓ |  | 0.4215 |  |  |  |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Outputs (Holub & Thies, 2023) (Intensive) | Overall |  | main | ✓ |  |  |  | 0.0180 | 0.0149 |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Outputs (Holub & Thies, 2023) (Intensive) | Less experienced |  | reference | ✓ |  | 0.383 |  |  |  |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Outputs (Holub & Thies, 2023) (Intensive) | Less experienced |  | main | ✓ |  |  |  | 0.0478** | 0.0193 |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Outputs (Holub & Thies, 2023) (Intensive) | Experienced |  | reference | ✓ |  | 0.4624 |  |  |  |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | Outputs (Holub & Thies, 2023) (Intensive) | Experienced |  | main | ✓ |  |  |  | -0.0144 | 0.0231 |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | Outputs (Holub & Thies, 2023) (Intensive) | Pkg. contributor |  | reference | ✓ |  | 0.5865 |  |  |  |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Outputs (Holub & Thies, 2023) (Intensive) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0313 | 0.0454 |  | Table C.4, panel B, col (3) Outputs (Holub & Thies, 2023), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | PRs merged (Intensive) | Overall |  | reference | ✓ |  | 0.0347 |  |  |  |  | Table C.4, panel B, col (4) PRs merged, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PRs merged (Intensive) | Overall |  | main | ✓ |  |  |  | 0.0053* | 0.0032 |  | Table C.4, panel B, col (4) PRs merged, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | PRs merged (Intensive) | Less experienced |  | reference | ✓ |  | 0.0247 |  |  |  |  | Table C.4, panel B, col (4) PRs merged, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PRs merged (Intensive) | Less experienced |  | main | ✓ |  |  |  | 0.0144*** | 0.0036 |  | Table C.4, panel B, col (4) PRs merged, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | PRs merged (Intensive) | Experienced |  | reference | ✓ |  | 0.0454 |  |  |  |  | Table C.4, panel B, col (4) PRs merged, row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | PRs merged (Intensive) | Experienced |  | main | ✓ |  |  |  | -0.0045 | 0.0053 |  | Table C.4, panel B, col (4) PRs merged, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | PRs merged (Intensive) | Pkg. contributor |  | reference | ✓ |  | 0.0589 |  |  |  |  | Table C.4, panel B, col (4) PRs merged, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PRs merged (Intensive) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0108 | 0.0108 |  | Table C.4, panel B, col (4) PRs merged, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | PRs opened (Intensive) | Overall |  | reference | ✓ |  | 0.0345 |  |  |  |  | Table C.4, panel B, col (5) PRs opened, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | PRs opened (Intensive) | Overall |  | main | ✓ |  |  |  | 0.0010 | 0.003 |  | Table C.4, panel B, col (5) PRs opened, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | PRs opened (Intensive) | Less experienced |  | reference | ✓ |  | 0.0276 |  |  |  |  | Table C.4, panel B, col (5) PRs opened, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | PRs opened (Intensive) | Less experienced |  | main | ✓ |  |  |  | 0.0041 | 0.0035 |  | Table C.4, panel B, col (5) PRs opened, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | PRs opened (Intensive) | Experienced |  | reference | ✓ |  | 0.0418 |  |  |  |  | Table C.4, panel B, col (5) PRs opened, row Experienced (N = 141,184) Treated×Post |
| T1 | T1 | C | PRs opened (Intensive) | Experienced |  | main | ✓ |  |  |  | -0.0025 | 0.0049 |  | Table C.4, panel B, col (5) PRs opened, row Experienced (N = 141,184) Treated×Post |
| T1 | C |  | PRs opened (Intensive) | Pkg. contributor |  | reference | ✓ |  | 0.0556 |  |  |  |  | Table C.4, panel B, col (5) PRs opened, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | PRs opened (Intensive) | Pkg. contributor |  | main | ✓ |  |  |  | -0.0166* | 0.0101 |  | Table C.4, panel B, col (5) PRs opened, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | “Work” hours (Any Activity) | Overall |  | reference | ✓ |  | 0.962 |  |  |  |  | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | “Work” hours (Any Activity) | Overall |  | main | ✓ |  |  |  | 0.0356 | 0.0497 |  | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | “Work” hours (Any Activity) | Less experienced |  | reference | ✓ |  | 0.8479 |  |  |  |  | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | “Work” hours (Any Activity) | Less experienced |  | main | ✓ |  |  |  | 0.1344** | 0.0643 | ** | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | “Work” hours (Any Activity) | Experienced |  | reference | ✓ |  | 1.0829 |  |  |  |  | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | “Work” hours (Any Activity) | Experienced |  | main | ✓ |  |  |  | -0.0742 | 0.0772 |  | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | “Work” hours (Any Activity) | Pkg. contributor |  | reference | ✓ |  | 1.4032 |  |  |  |  | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | “Work” hours (Any Activity) | Pkg. contributor |  | main | ✓ |  |  |  | 0.1684 | 0.1535 |  | Table C.7, panel A: Any Activity, col (1) “Work” hours, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | First activity (Any Activity) | Overall |  | reference | ✓ |  | 11.3925 |  |  |  |  | Table C.7, panel A: Any Activity, col (2) First activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | First activity (Any Activity) | Overall |  | main | ✓ |  |  |  | -0.2048 | 0.1777 |  | Table C.7, panel A: Any Activity, col (2) First activity, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | First activity (Any Activity) | Less experienced |  | reference | ✓ |  | 11.7579 |  |  |  |  | Table C.7, panel A: Any Activity, col (2) First activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | First activity (Any Activity) | Less experienced |  | main | ✓ |  |  |  | -0.2833 | 0.2543 |  | Table C.7, panel A: Any Activity, col (2) First activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | First activity (Any Activity) | Experienced |  | reference | ✓ |  | 11.0537 |  |  |  |  | Table C.7, panel A: Any Activity, col (2) First activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | First activity (Any Activity) | Experienced |  | main | ✓ |  |  |  | -0.1427 | 0.2489 |  | Table C.7, panel A: Any Activity, col (2) First activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | First activity (Any Activity) | Pkg. contributor |  | reference | ✓ |  | 10.8529 |  |  |  |  | Table C.7, panel A: Any Activity, col (2) First activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | First activity (Any Activity) | Pkg. contributor |  | main | ✓ |  |  |  | -0.0484 | 0.3616 |  | Table C.7, panel A: Any Activity, col (2) First activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Last activity (Any Activity) | Overall |  | reference | ✓ |  | 14.5319 |  |  |  |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Last activity (Any Activity) | Overall |  | main | ✓ |  |  |  | -0.1933 | 0.1784 |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Last activity (Any Activity) | Less experienced |  | reference | ✓ |  | 14.6761 |  |  |  |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Last activity (Any Activity) | Less experienced |  | main | ✓ |  |  |  | -0.0351 | 0.2506 |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Last activity (Any Activity) | Experienced |  | reference | ✓ |  | 14.3982 |  |  |  |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Last activity (Any Activity) | Experienced |  | main | ✓ |  |  |  | -0.3592 | 0.2543 |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | Last activity (Any Activity) | Pkg. contributor |  | reference | ✓ |  | 14.487 |  |  |  |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Last activity (Any Activity) | Pkg. contributor |  | main | ✓ |  |  |  | -0.1477 | 0.3987 |  | Table C.7, panel A: Any Activity, col (3) Last activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Unusual activity (10th %tile) (Any Activity) | Overall |  | reference | ✓ |  | 0.0494 |  |  |  |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Any Activity) | Overall |  | main | ✓ |  |  |  | 0.0032 | 0.0038 |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Unusual activity (10th %tile) (Any Activity) | Less experienced |  | reference | ✓ |  | 0.0477 |  |  |  |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Any Activity) | Less experienced |  | main | ✓ |  |  |  | 0.0083 | 0.0052 |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Unusual activity (10th %tile) (Any Activity) | Experienced |  | reference | ✓ |  | 0.0512 |  |  |  |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Any Activity) | Experienced |  | main | ✓ |  |  |  | -0.0026 | 0.0055 |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | Unusual activity (10th %tile) (Any Activity) | Pkg. contributor |  | reference | ✓ |  | 0.0584 |  |  |  |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Any Activity) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0069 | 0.0107 |  | Table C.7, panel A: Any Activity, col (4) Unusual activity (10th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Unusual activity (25th %tile) (Any Activity) | Overall |  | reference | ✓ |  | 0.1292 |  |  |  |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Any Activity) | Overall |  | main | ✓ |  |  |  | 0.0053 | 0.0063 |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Unusual activity (25th %tile) (Any Activity) | Less experienced |  | reference | ✓ |  | 0.1196 |  |  |  |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Any Activity) | Less experienced |  | main | ✓ |  |  |  | 0.0130 | 0.0084 |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Unusual activity (25th %tile) (Any Activity) | Experienced |  | reference | ✓ |  | 0.1395 |  |  |  |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Any Activity) | Experienced |  | main | ✓ |  |  |  | -0.0029 | 0.0094 |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | Unusual activity (25th %tile) (Any Activity) | Pkg. contributor |  | reference | ✓ |  | 0.1652 |  |  |  |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Any Activity) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0226 | 0.018 |  | Table C.7, panel A: Any Activity, col (5) Unusual activity (25th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | “Work” hours (Productive Activities) | Overall |  | reference | ✓ |  | 0.7395 |  |  |  |  | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | “Work” hours (Productive Activities) | Overall |  | main | ✓ |  |  |  | 0.0346 | 0.0428 |  | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | “Work” hours (Productive Activities) | Less experienced |  | reference | ✓ |  | 0.6884 |  |  |  |  | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | “Work” hours (Productive Activities) | Less experienced |  | main | ✓ |  |  |  | 0.1200** | 0.0567 | ** | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | “Work” hours (Productive Activities) | Experienced |  | reference | ✓ |  | 0.7937 |  |  |  |  | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | “Work” hours (Productive Activities) | Experienced |  | main | ✓ |  |  |  | -0.0591 | 0.0651 |  | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | “Work” hours (Productive Activities) | Pkg. contributor |  | reference | ✓ |  | 0.9935 |  |  |  |  | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | “Work” hours (Productive Activities) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0822 | 0.1296 |  | Table C.7, panel B: Productive Activities, col (1) “Work” hours, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | First activity (Productive Activities) | Overall |  | reference | ✓ |  | 11.4108 |  |  |  |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | First activity (Productive Activities) | Overall |  | main | ✓ |  |  |  | 0.0159 | 0.2032 |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | First activity (Productive Activities) | Less experienced |  | reference | ✓ |  | 11.7987 |  |  |  |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | First activity (Productive Activities) | Less experienced |  | main | ✓ |  |  |  | -0.2090 | 0.2848 |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | First activity (Productive Activities) | Experienced |  | reference | ✓ |  | 11.0049 |  |  |  |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | First activity (Productive Activities) | Experienced |  | main | ✓ |  |  |  | 0.2347 | 0.2906 |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | First activity (Productive Activities) | Pkg. contributor |  | reference | ✓ |  | 10.8366 |  |  |  |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | First activity (Productive Activities) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0431 | 0.4233 |  | Table C.7, panel B: Productive Activities, col (2) First activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Last activity (Productive Activities) | Overall |  | reference | ✓ |  | 14.6531 |  |  |  |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Last activity (Productive Activities) | Overall |  | main | ✓ |  |  |  | 0.0083 | 0.2017 |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Last activity (Productive Activities) | Less experienced |  | reference | ✓ |  | 14.7975 |  |  |  |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Last activity (Productive Activities) | Less experienced |  | main | ✓ |  |  |  | -0.0059 | 0.2782 |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Last activity (Productive Activities) | Experienced |  | reference | ✓ |  | 14.5019 |  |  |  |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Last activity (Productive Activities) | Experienced |  | main | ✓ |  |  |  | 0.0107 | 0.2937 |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | Last activity (Productive Activities) | Pkg. contributor |  | reference | ✓ |  | 14.438 |  |  |  |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Last activity (Productive Activities) | Pkg. contributor |  | main | ✓ |  |  |  | -0.2626 | 0.4664 |  | Table C.7, panel B: Productive Activities, col (3) Last activity, row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Unusual activity (10th %tile) (Productive Activities) | Overall |  | reference | ✓ |  | 0.0374 |  |  |  |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Productive Activities) | Overall |  | main | ✓ |  |  |  | -0.0004 | 0.0032 |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Unusual activity (10th %tile) (Productive Activities) | Less experienced |  | reference | ✓ |  | 0.0383 |  |  |  |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Productive Activities) | Less experienced |  | main | ✓ |  |  |  | 0.0031 | 0.0045 |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Unusual activity (10th %tile) (Productive Activities) | Experienced |  | reference | ✓ |  | 0.0365 |  |  |  |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Productive Activities) | Experienced |  | main | ✓ |  |  |  | -0.0043 | 0.0045 |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | Unusual activity (10th %tile) (Productive Activities) | Pkg. contributor |  | reference | ✓ |  | 0.0416 |  |  |  |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Unusual activity (10th %tile) (Productive Activities) | Pkg. contributor |  | main | ✓ |  |  |  | -0.0041 | 0.0086 |  | Table C.7, panel B: Productive Activities, col (4) Unusual activity (10th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | C |  | Unusual activity (25th %tile) (Productive Activities) | Overall |  | reference | ✓ |  | 0.0955 |  |  |  |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Productive Activities) | Overall |  | main | ✓ |  |  |  | -0.0010 | 0.0053 |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Overall (N = 290,864) Treated ×Post |
| T1 | C |  | Unusual activity (25th %tile) (Productive Activities) | Less experienced |  | reference | ✓ |  | 0.0946 |  |  |  |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Productive Activities) | Less experienced |  | main | ✓ |  |  |  | 0.0082 | 0.0073 |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Less experienced (N = 149,680) Treated×Post |
| T1 | C |  | Unusual activity (25th %tile) (Productive Activities) | Experienced |  | reference | ✓ |  | 0.0965 |  |  |  |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Productive Activities) | Experienced |  | main | ✓ |  |  |  | -0.0110 | 0.0077 |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Experienced (N = 141,184) Treated ×Post |
| T1 | C |  | Unusual activity (25th %tile) (Productive Activities) | Pkg. contributor |  | reference | ✓ |  | 0.1147 |  |  |  |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T1 | T1 | C | Unusual activity (25th %tile) (Productive Activities) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0075 | 0.015 |  | Table C.7, panel B: Productive Activities, col (5) Unusual activity (25th %tile), row Pkg. contributor (N = 47,328) Treated×Post |
| T2 | C |  | Output | Overall |  | reference | ✓ |  | 0.0116 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Output | Overall |  | main | ✓ |  |  |  | -0.0010 | 0.001 |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Output | Less experienced |  | reference | ✓ |  | 0.008 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Output | Less experienced |  | main | ✓ |  |  |  | 0.0019 | 0.0015 |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Output | Experienced |  | reference | ✓ |  | 0.0136 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Output | Experienced |  | main | ✓ |  |  |  | -0.0027** | 0.0014 | ** | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Output | Pkg. contributor |  | reference | ✓ |  | 0.0171 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Output | Pkg. contributor |  | main | ✓ |  |  |  | -0.0036 | 0.0025 |  | Table D.2, panel A: Output Quantity and Quality, col (1) Output, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Output (Shen, 2023) | Overall |  | reference | ✓ |  | 0.0108 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Output (Shen, 2023) | Overall |  | main | ✓ |  |  |  | -0.0007 | 0.001 |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Output (Shen, 2023) | Less experienced |  | reference | ✓ |  | 0.0075 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Output (Shen, 2023) | Less experienced |  | main | ✓ |  |  |  | 0.0014 | 0.0014 |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Output (Shen, 2023) | Experienced |  | reference | ✓ |  | 0.0128 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Output (Shen, 2023) | Experienced |  | main | ✓ |  |  |  | -0.0019 | 0.0013 |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Output (Shen, 2023) | Pkg. contributor |  | reference | ✓ |  | 0.0163 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Output (Shen, 2023) | Pkg. contributor |  | main | ✓ |  |  |  | -0.0021 | 0.0024 |  | Table D.2, panel A: Output Quantity and Quality, col (2) Output (Shen, 2023), row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | Overall |  | reference | ✓ |  | 0.0279 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | Overall |  | main | ✓ |  |  |  | 0.0029* | 0.0016 | * | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | Less experienced |  | reference | ✓ |  | 0.0192 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | Less experienced |  | main | ✓ |  |  |  | 0.0047** | 0.0022 | ** | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | Experienced |  | reference | ✓ |  | 0.0327 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | Experienced |  | main | ✓ |  |  |  | 0.0018 | 0.0022 |  | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | Pkg. contributor |  | reference | ✓ |  | 0.0405 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | Pkg. contributor |  | main | ✓ |  |  |  | 0.0011 | 0.0036 |  | Table D.2, panel A: Output Quantity and Quality, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Issue closed | Overall |  | reference | ✓ |  | 0.0024 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Issue closed | Overall |  | main | ✓ |  |  |  | -0.0007 | 0.0005 |  | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Issue closed | Less experienced |  | reference | ✓ |  | 0.0014 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Issue closed | Less experienced |  | main | ✓ |  |  |  | 0.0007 | 0.0006 |  | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Issue closed | Experienced |  | reference | ✓ |  | 0.003 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Issue closed | Experienced |  | main | ✓ |  |  |  | -0.0016** | 0.0007 | ** | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Issue closed | Pkg. contributor |  | reference | ✓ |  | 0.0034 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Issue closed | Pkg. contributor |  | main | ✓ |  |  |  | -0.0025** | 0.0012 | ** | Table D.2, panel A: Output Quantity and Quality, col (4) Issue closed, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | PR merge ratio | Overall |  | reference | ✓ |  | 0.003 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | PR merge ratio | Overall |  | main | ✓ |  |  |  | -0.0002 | 0.0005 |  | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | PR merge ratio | Less experienced |  | reference | ✓ |  | 0.0013 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | PR merge ratio | Less experienced |  | main | ✓ |  |  |  | 0.0014*** | 0.0005 | *** | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | PR merge ratio | Experienced |  | reference | ✓ |  | 0.0039 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | PR merge ratio | Experienced |  | main | ✓ |  |  |  | -0.0011 | 0.0007 |  | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | PR merge ratio | Pkg. contributor |  | reference | ✓ |  | 0.0047 |  |  |  |  | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | PR merge ratio | Pkg. contributor |  | main | ✓ |  |  |  | 0.0001 | 0.0011 |  | Table D.2, panel A: Output Quantity and Quality, col (5) PR merge ratio, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | PR opened | Overall |  | reference | ✓ |  | 0.0054 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | PR opened | Overall |  | main | ✓ |  |  |  | 0.0008 | 0.0007 |  | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | PR opened | Less experienced |  | reference | ✓ |  | 0.0041 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | PR opened | Less experienced |  | main | ✓ |  |  |  | 0.0019* | 0.0011 | * | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | PR opened | Experienced |  | reference | ✓ |  | 0.0061 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | PR opened | Experienced |  | main | ✓ |  |  |  | 0.0001 | 0.001 |  | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | PR opened | Pkg. contributor |  | reference | ✓ |  | 0.008 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | PR opened | Pkg. contributor |  | main | ✓ |  |  |  | 0.0003 | 0.0016 |  | Table D.2, panel B: Task Choice and Complexity, col (1) PR opened, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Avg. lines added per opened PR | Overall |  | reference | ✓ |  | 0.017 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Avg. lines added per opened PR | Overall |  | main | ✓ |  |  |  | 0.0022 | 0.0027 |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Avg. lines added per opened PR | Less experienced |  | reference | ✓ |  | 0.0134 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Avg. lines added per opened PR | Less experienced |  | main | ✓ |  |  |  | 0.0059 | 0.0044 |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Avg. lines added per opened PR | Experienced |  | reference | ✓ |  | 0.019 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Avg. lines added per opened PR | Experienced |  | main | ✓ |  |  |  | 0.0002 | 0.0034 |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Avg. lines added per opened PR | Pkg. contributor |  | reference | ✓ |  | 0.0238 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Avg. lines added per opened PR | Pkg. contributor |  | main | ✓ |  |  |  | -0.0030 | 0.0058 |  | Table D.2, panel B: Task Choice and Complexity, col (2) Avg. lines added per opened PR, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Avg. lines added per merged PR | Overall |  | reference | ✓ |  | 0.0104 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Avg. lines added per merged PR | Overall |  | main | ✓ |  |  |  | -0.0008 | 0.002 |  | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Avg. lines added per merged PR | Less experienced |  | reference | ✓ |  | 0.0047 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Avg. lines added per merged PR | Less experienced |  | main | ✓ |  |  |  | 0.0073*** | 0.0024 | *** | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Avg. lines added per merged PR | Experienced |  | reference | ✓ |  | 0.0135 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Avg. lines added per merged PR | Experienced |  | main | ✓ |  |  |  | -0.0058** | 0.0029 | ** | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Avg. lines added per merged PR | Pkg. contributor |  | reference | ✓ |  | 0.0153 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Avg. lines added per merged PR | Pkg. contributor |  | main | ✓ |  |  |  | -0.0015 | 0.0043 |  | Table D.2, panel B: Task Choice and Complexity, col (3) Avg. lines added per merged PR, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Easy issue closed | Overall |  | reference | ✓ |  | 0.0001 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Easy issue closed | Overall |  | main | ✓ |  |  |  | 0.0001 | 0.0001 |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Easy issue closed | Less experienced |  | reference | ✓ |  | 0.0 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Easy issue closed | Less experienced |  | main | ✓ |  |  |  | 0.0000 | 0.0 |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Easy issue closed | Experienced |  | reference | ✓ |  | 0.0001 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Easy issue closed | Experienced |  | main | ✓ |  |  |  | 0.0001 | 0.0002 |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Easy issue closed | Pkg. contributor |  | reference | ✓ |  | 0.0001 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Easy issue closed | Pkg. contributor |  | main | ✓ |  |  |  | -0.0002 | 0.0002 |  | Table D.2, panel B: Task Choice and Complexity, col (4) Easy issue closed, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Interactive Activity | Overall |  | reference | ✓ |  | 0.0193 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 239,912) Treated ×Post |
| T2 | T1 | C | Interactive Activity | Overall |  | main | ✓ |  |  |  | 0.0027** | 0.0013 | ** | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Overall (N = 239,912) Treated ×Post |
| T2 | C |  | Interactive Activity | Less experienced |  | reference | ✓ |  | 0.0127 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 86,200) Treated×Post |
| T2 | T1 | C | Interactive Activity | Less experienced |  | main | ✓ |  |  |  | 0.0028 | 0.0018 |  | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Less experienced (N = 86,200) Treated×Post |
| T2 | C |  | Interactive Activity | Experienced |  | reference | ✓ |  | 0.023 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 153,712) Treated ×Post |
| T2 | T1 | C | Interactive Activity | Experienced |  | main | ✓ |  |  |  | 0.0026 | 0.0018 |  | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Experienced (N = 153,712) Treated ×Post |
| T2 | C |  | Interactive Activity | Pkg. contributor |  | reference | ✓ |  | 0.0285 |  |  |  |  | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | T1 | C | Interactive Activity | Pkg. contributor |  | main | ✓ |  |  |  | 0.0031 | 0.0031 |  | Table D.2, panel B: Task Choice and Complexity, col (5) Interactive Activity, row Pkg. contributor (N = 63,064) Treated×Post |
| T2 | C |  | Output | PyPI Overall |  | reference | ✓ |  | 0.0078 |  |  |  |  | Table D.3, col (1) Output, row Overall (N = 33,512) Treated×Post |
| T2 | T1 | C | Output | PyPI Overall |  | main | ✓ |  |  |  | -0.0042** | 0.0021 |  | Table D.3, col (1) Output, row Overall (N = 33,512) Treated×Post |
| T2 | C |  | Output | PyPI Less experienced |  | reference | ✓ |  | 0.0055 |  |  |  |  | Table D.3, col (1) Output, row Less experienced (N = 12,784) Treated×Post |
| T2 | T1 | C | Output | PyPI Less experienced |  | main | ✓ |  |  |  | -0.0004 | 0.0029 |  | Table D.3, col (1) Output, row Less experienced (N = 12,784) Treated×Post |
| T2 | C |  | Output | PyPI Experienced |  | reference | ✓ |  | 0.0093 |  |  |  |  | Table D.3, col (1) Output, row Experienced (N = 20,728) Treated×Post |
| T2 | T1 | C | Output | PyPI Experienced |  | main | ✓ |  |  |  | -0.0069** | 0.0029 |  | Table D.3, col (1) Output, row Experienced (N = 20,728) Treated×Post |
| T2 | C |  | Output | PyPI Pkg. contributor |  | reference | ✓ |  | 0.0121 |  |  |  |  | Table D.3, col (1) Output, row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | T1 | C | Output | PyPI Pkg. contributor |  | main | ✓ |  |  |  | -0.0060 | 0.0042 |  | Table D.3, col (1) Output, row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | C |  | Output (Shen, 2023) | PyPI Overall |  | reference | ✓ |  | 0.0073 |  |  |  |  | Table D.3, col (2) Output (Shen, 2023), row Overall (N = 33,512) Treated×Post |
| T2 | T1 | C | Output (Shen, 2023) | PyPI Overall |  | main | ✓ |  |  |  | -0.0022 | 0.0021 |  | Table D.3, col (2) Output (Shen, 2023), row Overall (N = 33,512) Treated×Post |
| T2 | C |  | Output (Shen, 2023) | PyPI Less experienced |  | reference | ✓ |  | 0.0052 |  |  |  |  | Table D.3, col (2) Output (Shen, 2023), row Less experienced (N = 12,784) Treated×Post |
| T2 | T1 | C | Output (Shen, 2023) | PyPI Less experienced |  | main | ✓ |  |  |  | 0.0017 | 0.0028 |  | Table D.3, col (2) Output (Shen, 2023), row Less experienced (N = 12,784) Treated×Post |
| T2 | C |  | Output (Shen, 2023) | PyPI Experienced |  | reference | ✓ |  | 0.0086 |  |  |  |  | Table D.3, col (2) Output (Shen, 2023), row Experienced (N = 20,728) Treated×Post |
| T2 | T1 | C | Output (Shen, 2023) | PyPI Experienced |  | main | ✓ |  |  |  | -0.0048* | 0.0029 |  | Table D.3, col (2) Output (Shen, 2023), row Experienced (N = 20,728) Treated×Post |
| T2 | C |  | Output (Shen, 2023) | PyPI Pkg. contributor |  | reference | ✓ |  | 0.0123 |  |  |  |  | Table D.3, col (2) Output (Shen, 2023), row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | T1 | C | Output (Shen, 2023) | PyPI Pkg. contributor |  | main | ✓ |  |  |  | -0.0024 | 0.0042 |  | Table D.3, col (2) Output (Shen, 2023), row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | PyPI Overall |  | reference | ✓ |  | 0.0227 |  |  |  |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Overall (N = 33,512) Treated×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | PyPI Overall |  | main | ✓ |  |  |  | -0.0007 | 0.004 |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Overall (N = 33,512) Treated×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | PyPI Less experienced |  | reference | ✓ |  | 0.0173 |  |  |  |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 12,784) Treated×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | PyPI Less experienced |  | main | ✓ |  |  |  | 0.0027 | 0.0057 |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Less experienced (N = 12,784) Treated×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | PyPI Experienced |  | reference | ✓ |  | 0.0261 |  |  |  |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Experienced (N = 20,728) Treated×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | PyPI Experienced |  | main | ✓ |  |  |  | -0.0031 | 0.0056 |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Experienced (N = 20,728) Treated×Post |
| T2 | C |  | Output (Holub & Thies, 2023) | PyPI Pkg. contributor |  | reference | ✓ |  | 0.0364 |  |  |  |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | T1 | C | Output (Holub & Thies, 2023) | PyPI Pkg. contributor |  | main | ✓ |  |  |  | 0.0057 | 0.0082 |  | Table D.3, col (3) Output (Holub & Thies, 2023), row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | C |  | Issue closed | PyPI Overall |  | reference | ✓ |  | 0.0016 |  |  |  |  | Table D.3, col (4) Issue closed, row Overall (N = 33,512) Treated×Post |
| T2 | T1 | C | Issue closed | PyPI Overall |  | main | ✓ |  |  |  | -0.0021** | 0.0009 |  | Table D.3, col (4) Issue closed, row Overall (N = 33,512) Treated×Post |
| T2 | C |  | Issue closed | PyPI Less experienced |  | reference | ✓ |  | 0.0007 |  |  |  |  | Table D.3, col (4) Issue closed, row Less experienced (N = 12,784) Treated×Post |
| T2 | T1 | C | Issue closed | PyPI Less experienced |  | main | ✓ |  |  |  | -0.0019* | 0.001 |  | Table D.3, col (4) Issue closed, row Less experienced (N = 12,784) Treated×Post |
| T2 | C |  | Issue closed | PyPI Experienced |  | reference | ✓ |  | 0.0022 |  |  |  |  | Table D.3, col (4) Issue closed, row Experienced (N = 20,728) Treated×Post |
| T2 | T1 | C | Issue closed | PyPI Experienced |  | main | ✓ |  |  |  | -0.0023* | 0.0013 |  | Table D.3, col (4) Issue closed, row Experienced (N = 20,728) Treated×Post |
| T2 | C |  | Issue closed | PyPI Pkg. contributor |  | reference | ✓ |  | 0.0011 |  |  |  |  | Table D.3, col (4) Issue closed, row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | T1 | C | Issue closed | PyPI Pkg. contributor |  | main | ✓ |  |  |  | -0.0037** | 0.0019 |  | Table D.3, col (4) Issue closed, row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | C |  | PR merge ratio | PyPI Overall |  | reference | ✓ |  | 0.0016 |  |  |  |  | Table D.3, col (5) PR merge ratio, row Overall (N = 33,512) Treated×Post |
| T2 | T1 | C | PR merge ratio | PyPI Overall |  | main | ✓ |  |  |  | -0.0011 | 0.0007 |  | Table D.3, col (5) PR merge ratio, row Overall (N = 33,512) Treated×Post |
| T2 | C |  | PR merge ratio | PyPI Less experienced |  | reference | ✓ |  | 0.0003 |  |  |  |  | Table D.3, col (5) PR merge ratio, row Less experienced (N = 12,784) Treated×Post |
| T2 | T1 | C | PR merge ratio | PyPI Less experienced |  | main | ✓ |  |  |  | 0.0004 | 0.0007 |  | Table D.3, col (5) PR merge ratio, row Less experienced (N = 12,784) Treated×Post |
| T2 | C |  | PR merge ratio | PyPI Experienced |  | reference | ✓ |  | 0.0023 |  |  |  |  | Table D.3, col (5) PR merge ratio, row Experienced (N = 20,728) Treated×Post |
| T2 | T1 | C | PR merge ratio | PyPI Experienced |  | main | ✓ |  |  |  | -0.0021* | 0.0011 |  | Table D.3, col (5) PR merge ratio, row Experienced (N = 20,728) Treated×Post |
| T2 | C |  | PR merge ratio | PyPI Pkg. contributor |  | reference | ✓ |  | 0.002 |  |  |  |  | Table D.3, col (5) PR merge ratio, row Pkg. contributor (N = 11,392) Treated×Post |
| T2 | T1 | C | PR merge ratio | PyPI Pkg. contributor |  | main | ✓ |  |  |  | -0.0025 | 0.0017 |  | Table D.3, col (5) PR merge ratio, row Pkg. contributor (N = 11,392) Treated×Post |
| T3 | C2 |  | Google searches for VPN services | Overall |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T2 | C2 | Google searches for VPN services | Overall |  | main | ✓ |  |  |  | 20.6 |  |  | text |
| T3 | C2 |  | Google searches for VPN services | Overall | April 3 | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T2 | C2 | Google searches for VPN services | Overall | April 3 | main | ✓ |  |  |  | 52.2 |  |  | text |
| T3 | C2 |  | TOR bridge relay users | Overall |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T2 | C2 | TOR bridge relay users | Overall |  | main | ✓ |  |  |  | 9.4 |  |  | text |

### Checks: 264 failing, 818 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.2314 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 0.2339 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.2287 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 0.2688 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.2283 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 0.2316 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.2249 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 0.2644 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 0.2624 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 0.2519 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 0.2734 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 0.3312 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 0.0142 does not appear in its quote
- **fail** `tasks[0].results[65].stats:mean` number_not_in_quote: mean = 0.0089 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 0.0198 does not appear in its quote
- **fail** `tasks[0].results[75].stats:mean` number_not_in_quote: mean = 0.0267 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 0.0359 does not appear in its quote
- **fail** `tasks[0].results[85].stats:mean` number_not_in_quote: mean = 0.0258 does not appear in its quote
- **fail** `tasks[0].results[90].stats:mean` number_not_in_quote: mean = 0.0467 does not appear in its quote
- **fail** `tasks[0].results[95].stats:mean` number_not_in_quote: mean = 0.0615 does not appear in its quote
- **fail** `tasks[0].results[100].stats:mean` number_not_in_quote: mean = 0.0402 does not appear in its quote
- **fail** `tasks[0].results[105].stats:mean` number_not_in_quote: mean = 0.0315 does not appear in its quote
- **fail** `tasks[0].results[110].stats:mean` number_not_in_quote: mean = 0.0494 does not appear in its quote
- **fail** `tasks[0].results[115].stats:mean` number_not_in_quote: mean = 0.0661 does not appear in its quote
- **fail** `tasks[0].results[120].stats:mean` number_not_in_quote: mean = 0.1581 does not appear in its quote
- **fail** `tasks[0].results[125].stats:mean` number_not_in_quote: mean = 0.1358 does not appear in its quote
- **fail** `tasks[0].results[130].stats:mean` number_not_in_quote: mean = 0.1817 does not appear in its quote
- **fail** `tasks[0].results[135].stats:mean` number_not_in_quote: mean = 0.2356 does not appear in its quote
- **fail** `tasks[0].results[140].stats:mean` number_not_in_quote: mean = 0.1439 does not appear in its quote
- **fail** `tasks[0].results[145].stats:mean` number_not_in_quote: mean = 0.1148 does not appear in its quote
- **fail** `tasks[0].results[150].stats:mean` number_not_in_quote: mean = 0.1749 does not appear in its quote
- **fail** `tasks[0].results[155].stats:mean` number_not_in_quote: mean = 0.221 does not appear in its quote
- **fail** `tasks[0].results[160].stats:mean` number_not_in_quote: mean = 0.0007 does not appear in its quote
- **fail** `tasks[0].results[165].stats:mean` number_not_in_quote: mean = 0.0005 does not appear in its quote
- **fail** `tasks[0].results[170].stats:mean` number_not_in_quote: mean = 0.0009 does not appear in its quote
- **fail** `tasks[0].results[175].stats:mean` number_not_in_quote: mean = 0.0014 does not appear in its quote
- **fail** `tasks[0].results[180].stats:mean` number_not_in_quote: mean = 0.0637 does not appear in its quote
- **fail** `tasks[0].results[185].stats:mean` number_not_in_quote: mean = 0.034 does not appear in its quote
- **fail** `tasks[0].results[190].stats:mean` number_not_in_quote: mean = 0.0953 does not appear in its quote
- **fail** `tasks[0].results[195].stats:mean` number_not_in_quote: mean = 0.1393 does not appear in its quote
- **fail** `tasks[0].results[200].stats:mean` number_not_in_quote: mean = 0.3358 does not appear in its quote
- **fail** `tasks[0].results[201].effect:effect_value` number_not_in_quote: effect_value = -0.0091 does not appear in its quote
- **fail** `tasks[0].results[202].stats:mean` number_not_in_quote: mean = 0.3191 does not appear in its quote
- **fail** `tasks[0].results[203].effect:effect_value` number_not_in_quote: effect_value = -0.0282 does not appear in its quote
- **fail** `tasks[0].results[204].stats:mean` number_not_in_quote: mean = 0.3534 does not appear in its quote
- **fail** `tasks[0].results[205].effect:effect_value` number_not_in_quote: effect_value = 0.0116 does not appear in its quote
- **fail** `tasks[0].results[206].stats:mean` number_not_in_quote: mean = 0.4088 does not appear in its quote
- **fail** `tasks[0].results[207].effect:effect_value` number_not_in_quote: effect_value = -0.0311 does not appear in its quote
- **fail** `tasks[0].results[208].stats:mean` number_not_in_quote: mean = 0.2215 does not appear in its quote
- **fail** `tasks[0].results[209].effect:effect_value` number_not_in_quote: effect_value = -0.0084 does not appear in its quote
- **fail** `tasks[0].results[210].stats:mean` number_not_in_quote: mean = 0.2272 does not appear in its quote
- **fail** `tasks[0].results[211].effect:effect_value` number_not_in_quote: effect_value = -0.022 does not appear in its quote
- **fail** `tasks[0].results[212].stats:mean` number_not_in_quote: mean = 0.2155 does not appear in its quote
- **fail** `tasks[0].results[213].effect:effect_value` number_not_in_quote: effect_value = 0.0061 does not appear in its quote
- **fail** `tasks[0].results[214].stats:mean` number_not_in_quote: mean = 0.2521 does not appear in its quote
- **fail** `tasks[0].results[215].effect:effect_value` number_not_in_quote: effect_value = -0.0242 does not appear in its quote
- **fail** `tasks[0].results[216].stats:mean` number_not_in_quote: mean = 0.0371 does not appear in its quote
- **fail** `tasks[0].results[217].effect:effect_value` number_not_in_quote: effect_value = -0.0047 does not appear in its quote
- **fail** `tasks[0].results[218].stats:mean` number_not_in_quote: mean = 0.0265 does not appear in its quote
- **fail** `tasks[0].results[219].effect:effect_value` number_not_in_quote: effect_value = -0.0118 does not appear in its quote
- **fail** `tasks[0].results[220].stats:mean` number_not_in_quote: mean = 0.0483 does not appear in its quote
- **fail** `tasks[0].results[221].effect:effect_value` number_not_in_quote: effect_value = 0.0029 does not appear in its quote
- **fail** `tasks[0].results[222].stats:mean` number_not_in_quote: mean = 0.0635 does not appear in its quote
- **fail** `tasks[0].results[223].effect:effect_value` number_not_in_quote: effect_value = -0.0107 does not appear in its quote
- **fail** `tasks[0].results[224].stats:mean` number_not_in_quote: mean = 0.013 does not appear in its quote
- **fail** `tasks[0].results[225].effect:effect_value` number_not_in_quote: effect_value = -0.0017 does not appear in its quote
- **fail** `tasks[0].results[226].stats:mean` number_not_in_quote: mean = 0.0122 does not appear in its quote
- **fail** `tasks[0].results[227].effect:effect_value` number_not_in_quote: effect_value = -0.0037 does not appear in its quote
- **fail** `tasks[0].results[228].stats:mean` number_not_in_quote: mean = 0.0138 does not appear in its quote
- **fail** `tasks[0].results[229].effect:effect_value` number_not_in_quote: effect_value = 0.0004 does not appear in its quote
- **fail** `tasks[0].results[230].stats:mean` number_not_in_quote: mean = 0.0171 does not appear in its quote
- **fail** `tasks[0].results[231].effect:effect_value` number_not_in_quote: effect_value = 0.0024 does not appear in its quote
- **fail** `tasks[0].results[232].stats:mean` number_not_in_quote: mean = 0.063 does not appear in its quote
- **fail** `tasks[0].results[233].effect:effect_value` number_not_in_quote: effect_value = -0.0119 does not appear in its quote
- **fail** `tasks[0].results[234].stats:mean` number_not_in_quote: mean = 0.0498 does not appear in its quote
- **fail** `tasks[0].results[235].effect:effect_value` number_not_in_quote: effect_value = -0.0224 does not appear in its quote
- **fail** `tasks[0].results[236].stats:mean` number_not_in_quote: mean = 0.0769 does not appear in its quote
- **fail** `tasks[0].results[237].effect:effect_value` number_not_in_quote: effect_value = -0.0005 does not appear in its quote
- **fail** `tasks[0].results[238].stats:mean` number_not_in_quote: mean = 0.0971 does not appear in its quote
- **fail** `tasks[0].results[239].effect:effect_value` number_not_in_quote: effect_value = -0.0277 does not appear in its quote
- **fail** `tasks[0].results[240].stats:mean` number_not_in_quote: mean = 0.3706 does not appear in its quote
- **fail** `tasks[0].results[241].effect:effect_value` number_not_in_quote: effect_value = -0.0122 does not appear in its quote
- **fail** `tasks[0].results[242].stats:mean` number_not_in_quote: mean = 0.3538 does not appear in its quote
- **fail** `tasks[0].results[243].effect:effect_value` number_not_in_quote: effect_value = -0.0407 does not appear in its quote
- **fail** `tasks[0].results[244].stats:mean` number_not_in_quote: mean = 0.3884 does not appear in its quote
- **fail** `tasks[0].results[245].effect:effect_value` number_not_in_quote: effect_value = 0.0191 does not appear in its quote
- **fail** `tasks[0].results[246].stats:mean` number_not_in_quote: mean = 0.4802 does not appear in its quote
- **fail** `tasks[0].results[247].effect:effect_value` number_not_in_quote: effect_value = 0.0002 does not appear in its quote
- **fail** `tasks[0].results[248].stats:mean` number_not_in_quote: mean = 0.3727 does not appear in its quote
- **fail** `tasks[0].results[249].effect:effect_value` number_not_in_quote: effect_value = -0.0164 does not appear in its quote
- **fail** `tasks[0].results[250].stats:mean` number_not_in_quote: mean = 0.3545 does not appear in its quote
- **fail** `tasks[0].results[251].effect:effect_value` number_not_in_quote: effect_value = -0.0464 does not appear in its quote
- **fail** `tasks[0].results[252].stats:mean` number_not_in_quote: mean = 0.3919 does not appear in its quote
- **fail** `tasks[0].results[253].effect:effect_value` number_not_in_quote: effect_value = 0.0164 does not appear in its quote
- **fail** `tasks[0].results[254].stats:mean` number_not_in_quote: mean = 0.4852 does not appear in its quote
- **fail** `tasks[0].results[255].effect:effect_value` number_not_in_quote: effect_value = -0.0033 does not appear in its quote
- **fail** `tasks[0].results[256].stats:mean` number_not_in_quote: mean = 0.4215 does not appear in its quote
- **fail** `tasks[0].results[257].effect:effect_value` number_not_in_quote: effect_value = -0.018 does not appear in its quote
- **fail** `tasks[0].results[258].stats:mean` number_not_in_quote: mean = 0.383 does not appear in its quote
- **fail** `tasks[0].results[259].effect:effect_value` number_not_in_quote: effect_value = -0.0478 does not appear in its quote
- **fail** `tasks[0].results[260].stats:mean` number_not_in_quote: mean = 0.4624 does not appear in its quote
- **fail** `tasks[0].results[261].effect:effect_value` number_not_in_quote: effect_value = 0.0144 does not appear in its quote
- **fail** `tasks[0].results[262].stats:mean` number_not_in_quote: mean = 0.5865 does not appear in its quote
- **fail** `tasks[0].results[263].effect:effect_value` number_not_in_quote: effect_value = -0.0313 does not appear in its quote
- **fail** `tasks[0].results[264].stats:mean` number_not_in_quote: mean = 0.0347 does not appear in its quote
- **fail** `tasks[0].results[265].effect:effect_value` number_not_in_quote: effect_value = -0.0053 does not appear in its quote
- **fail** `tasks[0].results[266].stats:mean` number_not_in_quote: mean = 0.0247 does not appear in its quote
- **fail** `tasks[0].results[267].effect:effect_value` number_not_in_quote: effect_value = -0.0144 does not appear in its quote
- **fail** `tasks[0].results[268].stats:mean` number_not_in_quote: mean = 0.0454 does not appear in its quote
- **fail** `tasks[0].results[269].effect:effect_value` number_not_in_quote: effect_value = 0.0045 does not appear in its quote
- **fail** `tasks[0].results[270].stats:mean` number_not_in_quote: mean = 0.0589 does not appear in its quote
- **fail** `tasks[0].results[271].effect:effect_value` number_not_in_quote: effect_value = -0.0108 does not appear in its quote
- **fail** `tasks[0].results[272].stats:mean` number_not_in_quote: mean = 0.0345 does not appear in its quote
- **fail** `tasks[0].results[273].effect:effect_value` number_not_in_quote: effect_value = -0.001 does not appear in its quote
- **fail** `tasks[0].results[274].stats:mean` number_not_in_quote: mean = 0.0276 does not appear in its quote
- **fail** `tasks[0].results[275].effect:effect_value` number_not_in_quote: effect_value = -0.0041 does not appear in its quote
- **fail** `tasks[0].results[276].stats:mean` number_not_in_quote: mean = 0.0418 does not appear in its quote
- **fail** `tasks[0].results[277].effect:effect_value` number_not_in_quote: effect_value = 0.0025 does not appear in its quote
- **fail** `tasks[0].results[278].stats:mean` number_not_in_quote: mean = 0.0556 does not appear in its quote
- **fail** `tasks[0].results[279].effect:effect_value` number_not_in_quote: effect_value = 0.0166 does not appear in its quote
- **fail** `tasks[0].results[280].stats:mean` number_not_in_quote: mean = 0.962 does not appear in its quote
- **fail** `tasks[0].results[282].stats:mean` number_not_in_quote: mean = 0.8479 does not appear in its quote
- **fail** `tasks[0].results[284].stats:mean` number_not_in_quote: mean = 1.0829 does not appear in its quote
- **fail** `tasks[0].results[286].stats:mean` number_not_in_quote: mean = 1.4032 does not appear in its quote
- **fail** `tasks[0].results[288].stats:mean` number_not_in_quote: mean = 11.3925 does not appear in its quote
- **fail** `tasks[0].results[290].stats:mean` number_not_in_quote: mean = 11.7579 does not appear in its quote
- **fail** `tasks[0].results[292].stats:mean` number_not_in_quote: mean = 11.0537 does not appear in its quote
- **fail** `tasks[0].results[294].stats:mean` number_not_in_quote: mean = 10.8529 does not appear in its quote
- **fail** `tasks[0].results[296].stats:mean` number_not_in_quote: mean = 14.5319 does not appear in its quote
- **fail** `tasks[0].results[298].stats:mean` number_not_in_quote: mean = 14.6761 does not appear in its quote
- **fail** `tasks[0].results[300].stats:mean` number_not_in_quote: mean = 14.3982 does not appear in its quote
- **fail** `tasks[0].results[302].stats:mean` number_not_in_quote: mean = 14.487 does not appear in its quote
- **fail** `tasks[0].results[304].stats:mean` number_not_in_quote: mean = 0.0494 does not appear in its quote
- **fail** `tasks[0].results[306].stats:mean` number_not_in_quote: mean = 0.0477 does not appear in its quote
- **fail** `tasks[0].results[308].stats:mean` number_not_in_quote: mean = 0.0512 does not appear in its quote
- **fail** `tasks[0].results[310].stats:mean` number_not_in_quote: mean = 0.0584 does not appear in its quote
- **fail** `tasks[0].results[312].stats:mean` number_not_in_quote: mean = 0.1292 does not appear in its quote
- **fail** `tasks[0].results[314].stats:mean` number_not_in_quote: mean = 0.1196 does not appear in its quote
- **fail** `tasks[0].results[316].stats:mean` number_not_in_quote: mean = 0.1395 does not appear in its quote
- **fail** `tasks[0].results[318].stats:mean` number_not_in_quote: mean = 0.1652 does not appear in its quote
- **fail** `tasks[0].results[320].stats:mean` number_not_in_quote: mean = 0.7395 does not appear in its quote
- **fail** `tasks[0].results[322].stats:mean` number_not_in_quote: mean = 0.6884 does not appear in its quote
- **fail** `tasks[0].results[324].stats:mean` number_not_in_quote: mean = 0.7937 does not appear in its quote
- **fail** `tasks[0].results[326].stats:mean` number_not_in_quote: mean = 0.9935 does not appear in its quote
- **fail** `tasks[0].results[328].stats:mean` number_not_in_quote: mean = 11.4108 does not appear in its quote
- **fail** `tasks[0].results[330].stats:mean` number_not_in_quote: mean = 11.7987 does not appear in its quote
- **fail** `tasks[0].results[332].stats:mean` number_not_in_quote: mean = 11.0049 does not appear in its quote
- **fail** `tasks[0].results[334].stats:mean` number_not_in_quote: mean = 10.8366 does not appear in its quote
- **fail** `tasks[0].results[336].stats:mean` number_not_in_quote: mean = 14.6531 does not appear in its quote
- **fail** `tasks[0].results[338].stats:mean` number_not_in_quote: mean = 14.7975 does not appear in its quote
- **fail** `tasks[0].results[340].stats:mean` number_not_in_quote: mean = 14.5019 does not appear in its quote
- **fail** `tasks[0].results[342].stats:mean` number_not_in_quote: mean = 14.438 does not appear in its quote
- **fail** `tasks[0].results[344].stats:mean` number_not_in_quote: mean = 0.0374 does not appear in its quote
- **fail** `tasks[0].results[346].stats:mean` number_not_in_quote: mean = 0.0383 does not appear in its quote
- **fail** `tasks[0].results[348].stats:mean` number_not_in_quote: mean = 0.0365 does not appear in its quote
- **fail** `tasks[0].results[350].stats:mean` number_not_in_quote: mean = 0.0416 does not appear in its quote
- **fail** `tasks[0].results[352].stats:mean` number_not_in_quote: mean = 0.0955 does not appear in its quote
- **fail** `tasks[0].results[354].stats:mean` number_not_in_quote: mean = 0.0946 does not appear in its quote
- **fail** `tasks[0].results[356].stats:mean` number_not_in_quote: mean = 0.0965 does not appear in its quote
- **fail** `tasks[0].results[358].stats:mean` number_not_in_quote: mean = 0.1147 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.0116 does not appear in its quote
- **fail** `tasks[1].results[2].stats:mean` number_not_in_quote: mean = 0.008 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 0.0136 does not appear in its quote
- **fail** `tasks[1].results[6].stats:mean` number_not_in_quote: mean = 0.0171 does not appear in its quote
- **fail** `tasks[1].results[7].effect:effect_value` number_not_in_quote: effect_value = 0.0036 does not appear in its quote
- **fail** `tasks[1].results[8].stats:mean` number_not_in_quote: mean = 0.0108 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = 0.0075 does not appear in its quote
- **fail** `tasks[1].results[12].stats:mean` number_not_in_quote: mean = 0.0128 does not appear in its quote
- **fail** `tasks[1].results[14].stats:mean` number_not_in_quote: mean = 0.0163 does not appear in its quote
- **fail** `tasks[1].results[15].effect:effect_value` number_not_in_quote: effect_value = 0.0021 does not appear in its quote
- **fail** `tasks[1].results[16].stats:mean` number_not_in_quote: mean = 0.0279 does not appear in its quote
- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = 0.0192 does not appear in its quote
- **fail** `tasks[1].results[20].stats:mean` number_not_in_quote: mean = 0.0327 does not appear in its quote
- **fail** `tasks[1].results[22].stats:mean` number_not_in_quote: mean = 0.0405 does not appear in its quote
- **fail** `tasks[1].results[23].effect:effect_value` number_not_in_quote: effect_value = -0.0011 does not appear in its quote
- **fail** `tasks[1].results[24].stats:mean` number_not_in_quote: mean = 0.0024 does not appear in its quote
- **fail** `tasks[1].results[28].stats:mean` number_not_in_quote: mean = 0.003 does not appear in its quote
- **fail** `tasks[1].results[30].stats:mean` number_not_in_quote: mean = 0.0034 does not appear in its quote
- **fail** `tasks[1].results[31].effect:effect_value` number_not_in_quote: effect_value = 0.0025 does not appear in its quote
- **fail** `tasks[1].results[32].stats:mean` number_not_in_quote: mean = 0.003 does not appear in its quote
- **fail** `tasks[1].results[34].stats:mean` number_not_in_quote: mean = 0.0013 does not appear in its quote
- **fail** `tasks[1].results[36].stats:mean` number_not_in_quote: mean = 0.0039 does not appear in its quote
- **fail** `tasks[1].results[38].stats:mean` number_not_in_quote: mean = 0.0047 does not appear in its quote
- **fail** `tasks[1].results[39].effect:effect_value` number_not_in_quote: effect_value = -0.0001 does not appear in its quote
- **fail** `tasks[1].results[40].stats:mean` number_not_in_quote: mean = 0.0054 does not appear in its quote
- **fail** `tasks[1].results[42].stats:mean` number_not_in_quote: mean = 0.0041 does not appear in its quote
- **fail** `tasks[1].results[44].stats:mean` number_not_in_quote: mean = 0.0061 does not appear in its quote
- **fail** `tasks[1].results[46].stats:mean` number_not_in_quote: mean = 0.008 does not appear in its quote
- **fail** `tasks[1].results[48].stats:mean` number_not_in_quote: mean = 0.017 does not appear in its quote
- **fail** `tasks[1].results[50].stats:mean` number_not_in_quote: mean = 0.0134 does not appear in its quote
- **fail** `tasks[1].results[52].stats:mean` number_not_in_quote: mean = 0.019 does not appear in its quote
- **fail** `tasks[1].results[54].stats:mean` number_not_in_quote: mean = 0.0238 does not appear in its quote
- **fail** `tasks[1].results[56].stats:mean` number_not_in_quote: mean = 0.0104 does not appear in its quote
- **fail** `tasks[1].results[58].stats:mean` number_not_in_quote: mean = 0.0047 does not appear in its quote
- **fail** `tasks[1].results[60].stats:mean` number_not_in_quote: mean = 0.0135 does not appear in its quote
- **fail** `tasks[1].results[62].stats:mean` number_not_in_quote: mean = 0.0153 does not appear in its quote
- **fail** `tasks[1].results[70].stats:mean` number_not_in_quote: mean = 0.0001 does not appear in its quote
- **fail** `tasks[1].results[72].stats:mean` number_not_in_quote: mean = 0.0193 does not appear in its quote
- **fail** `tasks[1].results[74].stats:mean` number_not_in_quote: mean = 0.0127 does not appear in its quote
- **fail** `tasks[1].results[76].stats:mean` number_not_in_quote: mean = 0.023 does not appear in its quote
- **fail** `tasks[1].results[78].stats:mean` number_not_in_quote: mean = 0.0285 does not appear in its quote
- **fail** `tasks[1].results[80].stats:mean` number_not_in_quote: mean = 0.0078 does not appear in its quote
- **fail** `tasks[1].results[81].effect:effect_value` number_not_in_quote: effect_value = 0.0042 does not appear in its quote
- **fail** `tasks[1].results[82].stats:mean` number_not_in_quote: mean = 0.0055 does not appear in its quote
- **fail** `tasks[1].results[83].effect:effect_value` number_not_in_quote: effect_value = 0.0004 does not appear in its quote
- **fail** `tasks[1].results[84].stats:mean` number_not_in_quote: mean = 0.0093 does not appear in its quote
- **fail** `tasks[1].results[85].effect:effect_value` number_not_in_quote: effect_value = 0.0069 does not appear in its quote
- **fail** `tasks[1].results[86].stats:mean` number_not_in_quote: mean = 0.0121 does not appear in its quote
- **fail** `tasks[1].results[87].effect:effect_value` number_not_in_quote: effect_value = 0.006 does not appear in its quote
- **fail** `tasks[1].results[88].stats:mean` number_not_in_quote: mean = 0.0073 does not appear in its quote
- **fail** `tasks[1].results[89].effect:effect_value` number_not_in_quote: effect_value = 0.0022 does not appear in its quote
- **fail** `tasks[1].results[90].stats:mean` number_not_in_quote: mean = 0.0052 does not appear in its quote
- **fail** `tasks[1].results[91].effect:effect_value` number_not_in_quote: effect_value = -0.0017 does not appear in its quote
- **fail** `tasks[1].results[92].stats:mean` number_not_in_quote: mean = 0.0086 does not appear in its quote
- **fail** `tasks[1].results[93].effect:effect_value` number_not_in_quote: effect_value = 0.0048 does not appear in its quote
- **fail** `tasks[1].results[94].stats:mean` number_not_in_quote: mean = 0.0123 does not appear in its quote
- **fail** `tasks[1].results[95].effect:effect_value` number_not_in_quote: effect_value = 0.0024 does not appear in its quote
- **fail** `tasks[1].results[96].stats:mean` number_not_in_quote: mean = 0.0227 does not appear in its quote
- **fail** `tasks[1].results[97].effect:effect_value` number_not_in_quote: effect_value = 0.0007 does not appear in its quote
- **fail** `tasks[1].results[98].stats:mean` number_not_in_quote: mean = 0.0173 does not appear in its quote
- **fail** `tasks[1].results[99].effect:effect_value` number_not_in_quote: effect_value = -0.0027 does not appear in its quote
- **fail** `tasks[1].results[100].stats:mean` number_not_in_quote: mean = 0.0261 does not appear in its quote
- **fail** `tasks[1].results[101].effect:effect_value` number_not_in_quote: effect_value = 0.0031 does not appear in its quote
- **fail** `tasks[1].results[102].stats:mean` number_not_in_quote: mean = 0.0364 does not appear in its quote
- **fail** `tasks[1].results[103].effect:effect_value` number_not_in_quote: effect_value = -0.0057 does not appear in its quote
- **fail** `tasks[1].results[104].stats:mean` number_not_in_quote: mean = 0.0016 does not appear in its quote
- **fail** `tasks[1].results[105].effect:effect_value` number_not_in_quote: effect_value = 0.0021 does not appear in its quote
- **fail** `tasks[1].results[106].stats:mean` number_not_in_quote: mean = 0.0007 does not appear in its quote
- **fail** `tasks[1].results[107].effect:effect_value` number_not_in_quote: effect_value = 0.0019 does not appear in its quote
- **fail** `tasks[1].results[108].stats:mean` number_not_in_quote: mean = 0.0022 does not appear in its quote
- **fail** `tasks[1].results[109].effect:effect_value` number_not_in_quote: effect_value = 0.0023 does not appear in its quote
- **fail** `tasks[1].results[110].stats:mean` number_not_in_quote: mean = 0.0011 does not appear in its quote
- **fail** `tasks[1].results[111].effect:effect_value` number_not_in_quote: effect_value = 0.0037 does not appear in its quote
- **fail** `tasks[1].results[112].stats:mean` number_not_in_quote: mean = 0.0016 does not appear in its quote
- **fail** `tasks[1].results[113].effect:effect_value` number_not_in_quote: effect_value = 0.0011 does not appear in its quote
- **fail** `tasks[1].results[114].stats:mean` number_not_in_quote: mean = 0.0003 does not appear in its quote
- **fail** `tasks[1].results[115].effect:effect_value` number_not_in_quote: effect_value = -0.0004 does not appear in its quote
- **fail** `tasks[1].results[116].stats:mean` number_not_in_quote: mean = 0.0023 does not appear in its quote
- **fail** `tasks[1].results[117].effect:effect_value` number_not_in_quote: effect_value = 0.0021 does not appear in its quote
- **fail** `tasks[1].results[118].stats:mean` number_not_in_quote: mean = 0.002 does not appear in its quote
- **fail** `tasks[1].results[119].effect:effect_value` number_not_in_quote: effect_value = 0.0025 does not appear in its quote
- **fail** `estimates[e69_table_c4]` source_cell_mismatch: effect 0.018 is not printed in the cited cell “0.0017” (Table C.4, row “Overall (N = 290,864) Treated ×Post”, column “(3) Outputs (Holub & Thies, 2023)”)
- **fail** `estimates[e70_table_c4]` source_cell_mismatch: effect 0.0478 is not printed in the cited cell “0.0037” (Table C.4, row “Less experienced (N = 149,680) Treated×Post”, column “(3) Outputs (Holub & Thies, 2023)”)
- **fail** `estimates[e71_table_c4]` source_cell_mismatch: effect -0.0144 is not printed in the cited cell “-0.0004” (Table C.4, row “Experienced (N = 141,184) Treated×Post”, column “(3) Outputs (Holub & Thies, 2023)”)
- **fail** `estimates[e72_table_c4]` source_cell_mismatch: effect 0.0313 is not printed in the cited cell “-0.0024” (Table C.4, row “Pkg. contributor (N = 47,328) Treated×Post”, column “(3) Outputs (Holub & Thies, 2023)”)
- **fail** `estimates[e73_table_c4]` source_cell_mismatch: effect 0.0053 is not printed in the cited cell “0.0047” (Table C.4, row “Overall (N = 290,864) Treated ×Post”, column “(4) PRs merged”)
- **fail** `estimates[e74_table_c4]` source_cell_mismatch: effect 0.0144 is not printed in the cited cell “0.0118***” (Table C.4, row “Less experienced (N = 149,680) Treated×Post”, column “(4) PRs merged”)
- **fail** `estimates[e75_table_c4]` source_cell_mismatch: effect -0.0045 is not printed in the cited cell “-0.0029” (Table C.4, row “Experienced (N = 141,184) Treated×Post”, column “(4) PRs merged”)
- **fail** `estimates[e76_table_c4]` source_cell_mismatch: effect 0.0108 is not printed in the cited cell “0.0107” (Table C.4, row “Pkg. contributor (N = 47,328) Treated×Post”, column “(4) PRs merged”)
- **fail** `estimates[e49_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 0, column 3): e49_table_c4, e73_table_c4
- **fail** `estimates[e50_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 3, column 3): e50_table_c4, e74_table_c4
- **fail** `estimates[e51_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 6, column 3): e51_table_c4, e75_table_c4
- **fail** `estimates[e52_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 9, column 3): e52_table_c4, e76_table_c4
- **fail** `estimates[e53_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 0, column 4): e53_table_c4, e69_table_c4
- **fail** `estimates[e54_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 3, column 4): e54_table_c4, e70_table_c4
- **fail** `estimates[e55_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 6, column 4): e55_table_c4, e71_table_c4
- **fail** `estimates[e56_table_c4]` duplicate_source_cell: 2 estimates cite the same cell (Table C.4, row 9, column 4): e56_table_c4, e72_table_c4
- **fail** `estimates[e69_table_c4]` se_differs_from_table: se 0.0149 but the table prints “(0.0018)”
- **fail** `estimates[e70_table_c4]` se_differs_from_table: se 0.0193 but the table prints “(0.0024)”
- **fail** `estimates[e71_table_c4]` se_differs_from_table: se 0.0231 but the table prints “(0.0028)”
- **fail** `estimates[e72_table_c4]` se_differs_from_table: se 0.0454 but the table prints “(0.0050)”
- **fail** `estimates[e73_table_c4]` se_differs_from_table: se 0.0032 but the table prints “(0.0031)”
- **fail** `estimates[e74_table_c4]` se_differs_from_table: se 0.0036 but the table prints “(0.0035)”
- **fail** `estimates[e76_table_c4]` se_differs_from_table: se 0.0108 but the table prints “(0.0107)”
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.0076 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 290864 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.0043 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.0076 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:p_value` number_on_page_not_in_quote: p_value = 0.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 149680 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.0061 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:p_value` number_on_page_not_in_quote: p_value = 0.179 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 141184 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.0059 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:p_value` number_on_page_not_in_quote: p_value = 0.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.0205 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 47328 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.0109 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0205 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.945 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.0075 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 290864 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.0042 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.0075 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:p_value` number_on_page_not_in_quote: p_value = 0.602 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 149680 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.0061 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.0107 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:p_value` number_on_page_not_in_quote: p_value = 0.085 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.0106 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 141184 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.0059 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.0106 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:p_value` number_on_page_not_in_quote: p_value = 0.999 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 47328 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.0108 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:p_value` number_on_page_not_in_quote: p_value = 0.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 290864 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.0045 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:p_value` number_on_page_not_in_quote: p_value = 0.823 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.0111 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 149680 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.0062 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.0111 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:p_value` number_on_page_not_in_quote: p_value = 0.157 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.0116 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 141184 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.0064 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.0116 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:p_value` number_on_page_not_in_quote: p_value = 0.998 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:se` number_on_page_not_in_quote: se = 0.0215 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 47328 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.0115 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.0215 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:p_value` number_on_page_not_in_quote: p_value = 0.71 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 4 of 4; outcomes 32 of 32
- estimands: 183 in both runs, 0 only here, 0 only in r2
- estimates: 303 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 11/12, arms 48/48
- design cells over 0 runs and the primary: 72 agree, 1 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: 3 readings, no majority: ('entry_level',) (1), ('inequality',) (1), () (1)
- `tasks[2].task_label`: 'other' by 2 of 3 readings; also information_search (1)
