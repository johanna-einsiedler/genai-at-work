# Split extraction, a trial — The Unintended Consequences of Censoring Digital Technology - Evidence from Italy's ChatGPT Ban (dc77e76459a1)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 67,374 input and 78,744 output tokens, about $1.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | GitHub Output | Software and code developers' activity on GitHub, including releases, pushes, pulls, and issues, around the time of the ChatGPT ban in Italy. | GitHub users in Italy, Austria, and France. | p. 4 ✓ “public GitHub repositories provide a direct, real-time measurement of labor activity of software and code developers for millions of software and code developers worldwide” |
| T2 | Google Search of VPN | Country-level daily Google searches for Virtual Private Networks around the time of the ChatGPT ban. | 25 countries in the European Union. | p. 6 ✓ “we obtain the number of Google searches on the topic of “Virtual Private Networks”.” |
| T3 | Tor Usage | Country-level daily usage of Tor standard relays and Tor bridge relays around the time of the ChatGPT ban. | 25 countries in the European Union. | p. 6 ✓ “we download information on the number of users of Tor, an open-source software for enabling anonymous communication.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Italian GitHub users after the ban | ChatGPT was blocked by the Italian data protection authority. | GitHub users in Italy after April 1st 2023. |  |  | p. 3 ✓ “On April 1st 2023, the Italian data protection authority (Garante per la protezione dei dati personali) has blocked the use of the ChatGPT chatbot” |
| T1 | T1 |  |  | GitHub users with access to ChatGPT | Access to ChatGPT without the ban. | GitHub users in Italy before the ban, and in Austria and France. |  |  | p. 4 ✓ “We access individual, real-time activity data from GitHub users in Italy (treatment), Austria and France (control) in the weeks prior and immediately after the ChatGPT ban in Italy” |
| C2 | T2, T3 | yes | no_ai_after | Italy after the ChatGPT ban | The period in Italy when ChatGPT was banned. | Internet users in Italy. |  |  | p. 6 ✓ “focus on the period after the release of ChatGPT-4 on 13 March 2023 until the end of the work week after the ban on 7 April 2023.” |
| T2 | T2, T3 |  |  | Unbanned access to ChatGPT | Access to ChatGPT (counterfactual without ban). | Internet users in Italy before the ban and in other EU countries. |  |  | p. 9 ✓ “The counterfactual for the treated unit (Italy) is estimated using an interactive fixed effects model.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Release | indicator | up | performance | output_count | productivity_time | worker | recorded by GitHub | p. 5 ✓ “we create an indicator variable that switches to one if the user has recorded at least one release event during the respective time period” |
| O2 | Events | log count | up | performance | output_count | productivity_time | worker | recorded by GitHub | p. 5 ✓ “We also use the (log of) number of total GitHub events by a user, Events” |
| O3 | Output | count | up | performance | output_count | productivity_time | worker | recorded by GitHub | p. 5 ✓ “an aggregate Output measure based on Holub and Thies (2023), which is the sum of Push, Pull Requests, Pull Request Comments, Commit Comments, Create, and Issues.” |
| O4 | PushPull | count | up | performance | output_count | productivity_time | worker | recorded by GitHub | p. 5 ✓ “the sum of Push and Pull events, PushPull” |
| O5 | Gollum | indicator | neutral | performance |  | other | worker | recorded by GitHub | p. 9 ✓ “For those type of activities we would not expect an systematic impact of the ban of” |
| O6 | Member | indicator | neutral | performance |  | other | worker | recorded by GitHub | p. 8 ✓ “The result in Table A.2 show that the implementation has basically a null effect on those activities.” |
| O7 | Public | indicator | neutral | performance |  | other | worker | recorded by GitHub | p. 8 ✓ “While ChatGPT can have effects on GitHub events that require some productive activities” |
| O8 | Google searches on VPN | proportion of searches | neutral | behaviour |  | other | worker | Google Trends data | p. 6 ✓ “First, we obtain the number of Google searches on the topic of “Virtual Private Networks”.” |
| O9 | Standard Tor relay users | log count | neutral | behaviour |  | other | worker | Tor Metrics | p. 6 ✓ “we collect the number of users of “standard” Tor relays” |
| O10 | Tor bridge relay users | log count | neutral | behaviour |  | other | worker | Tor Metrics | p. 6 ✓ “and of Tor bridge relays. The latter are not listed publicly and, therefore, more difficult to identify for firewalls” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O2 | Users with Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users with Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E2 | T1 | T1 vs C | O1 | Users with Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users with Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E3 | T1 | T1 vs C | O3 | Users with Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users with Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E4 | T1 | T1 vs C | O4 | Users with Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users with Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E5 | T1 | T1 vs C | O2 | Users w/o Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users w/o Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E6 | T1 | T1 vs C | O1 | Users w/o Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users w/o Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E7 | T1 | T1 vs C | O3 | Users w/o Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users w/o Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E8 | T1 | T1 vs C | O4 | Users w/o Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users w/o Affiliation, at Post 03/04.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E9 | T1 | T1 vs C | O2 | Users with Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users with Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E10 | T1 | T1 vs C | O1 | Users with Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users with Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E11 | T1 | T1 vs C | O3 | Users with Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users with Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E12 | T1 | T1 vs C | O4 | Users with Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users with Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E13 | T1 | T1 vs C | O2 | Users w/o Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users w/o Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E14 | T1 | T1 vs C | O1 | Users w/o Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users w/o Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E15 | T1 | T1 vs C | O3 | Users w/o Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users w/o Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E16 | T1 | T1 vs C | O4 | Users w/o Affiliation | Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users w/o Affiliation, at Post 05/06/11.04 | p. 7 ✓ “The results are presented in Table 1.” |
| E17 | T1 | T1 vs C | O2 | Profile created prior 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Profile created prior 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E18 | T1 | T1 vs C | O1 | Profile created prior 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Profile created prior 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E19 | T1 | T1 vs C | O3 | Profile created prior 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Profile created prior 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E20 | T1 | T1 vs C | O4 | Profile created prior 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Profile created prior 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E21 | T1 | T1 vs C | O2 | Profile created after 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Profile created after 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E22 | T1 | T1 vs C | O1 | Profile created after 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Profile created after 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E23 | T1 | T1 vs C | O3 | Profile created after 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Profile created after 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E24 | T1 | T1 vs C | O4 | Profile created after 2016 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Profile created after 2016, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E25 | T1 | T1 vs C | O2 | GitHub Followers <= 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for GitHub Followers <= 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E26 | T1 | T1 vs C | O1 | GitHub Followers <= 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for GitHub Followers <= 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E27 | T1 | T1 vs C | O3 | GitHub Followers <= 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for GitHub Followers <= 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E28 | T1 | T1 vs C | O4 | GitHub Followers <= 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for GitHub Followers <= 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E29 | T1 | T1 vs C | O2 | GitHub Followers > 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for GitHub Followers > 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E30 | T1 | T1 vs C | O1 | GitHub Followers > 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for GitHub Followers > 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E31 | T1 | T1 vs C | O3 | GitHub Followers > 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for GitHub Followers > 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E32 | T1 | T1 vs C | O4 | GitHub Followers > 15 | Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for GitHub Followers > 15, at Post 03/04.04 | p. 7 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E33 | T1 | T1 vs C | O5 | Users with Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Gollum, for Users with Affiliation, at Post 03/04.04 | p. 8 ✓ “In Table A.2 we report the result of a placebo test.” |
| E34 | T1 | T1 vs C | O6 | Users with Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Member, for Users with Affiliation, at Post 03/04.04 | p. 8 ✓ “In Table A.2 we report the result of a placebo test.” |
| E35 | T1 | T1 vs C | O7 | Users with Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Public, for Users with Affiliation, at Post 03/04.04 | p. 8 ✓ “In Table A.2 we report the result of a placebo test.” |
| E36 | T1 | T1 vs C | O5 | Users w/o Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Gollum, for Users w/o Affiliation, at Post 03/04.04 | p. 8 ✓ “In Table A.2 we report the result of a placebo test.” |
| E37 | T1 | T1 vs C | O6 | Users w/o Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Member, for Users w/o Affiliation, at Post 03/04.04 | p. 8 ✓ “In Table A.2 we report the result of a placebo test.” |
| E38 | T1 | T1 vs C | O7 | Users w/o Affiliation | Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Public, for Users w/o Affiliation, at Post 03/04.04 | p. 8 ✓ “In Table A.2 we report the result of a placebo test.” |
| E39 | T1 | T1 vs C | O1 | full sample | event study | ai_vs_no_ai |  | Figure 1 | In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, at event study | p. 7 ✓ “The results are presented in Figure 1 showing a statistically significant drop in release likelihood in the two first business days after the ChatGPT ban was initiated.” |
| E40 | T2 | T2 vs C2 | O8 | full sample | event study | ai_vs_no_ai |  | Figure 2 | In Task 2, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Google searches on VPN, at event study | p. 10 ✓ “Figure 2 presents the effect of the ChatGPT ban on the number of Google queries on the topic of VPNs.” |
| E41 | T2 | T2 vs C2 | O8 | full sample | workweek average | ai_vs_no_ai |  | Figure 2 | In Task 2, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Google searches on VPN, at workweek average | p. 10 ✓ “Figure 2 presents the effect of the ChatGPT ban on the number of Google queries on the topic of VPNs.” |
| E42 | T3 | T2 vs C2 | O9 | full sample | event study | ai_vs_no_ai |  | Figure 3 | In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Standard Tor relay users, at event study | p. 10 ✓ “The results for Tor relay (top panel) and Tor bridge users (bottom panel) are presented in Figure 3.” |
| E43 | T3 | T2 vs C2 | O10 | full sample | event study | ai_vs_no_ai |  | Figure 3 | In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Tor bridge relay users, at event study | p. 10 ✓ “The results for Tor relay (top panel) and Tor bridge users (bottom panel) are presented in Figure 3.” |
| E44 | T3 | T2 vs C2 | O9 | full sample | workweek average | ai_vs_no_ai |  | Figure 3 | In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Standard Tor relay users, at workweek average | p. 10 ✓ “The results for Tor relay (top panel) and Tor bridge users (bottom panel) are presented in Figure 3.” |
| E45 | T3 | T2 vs C2 | O10 | full sample | workweek average | ai_vs_no_ai |  | Figure 3 | In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Tor bridge relay users, at workweek average | p. 10 ✓ “The results for Tor relay (top panel) and Tor bridge users (bottom panel) are presented in Figure 3.” |

## b. The exhibits as printed

### Table 1 (p. 9) — The Effect of the ChatGPT Ban on GitHub Output

Cells found on the page: 60/60 (table_cells).

**Panel A: Pre 27/28.03 - Post 03/04.04**

**A: Pre 27/28.03 - Post 03/04.04**
|  | Events (1) | Release (2) | Output (3) | PushPull (4) | Events (5) | Release (6) | Output (7) | PushPull (8) |
|---|---|---|---|---|---|---|---|---|
| Treat×Post | 0.115 | -0.012** | -0.278 | -0.227 | 0.005 | -0.003 | 0.188 | 0.192 |
| Treat×Post (SE) | (0.109) | (0.005) | (0.295) | (0.207) | (0.120) | (0.005) | (0.221) | (0.189) |
| Post | 0.052 | 0.002 | 0.453*** | 0.323*** | -0.013 | 0.002 | 0.040 | 0.051 |
| Post (SE) | (0.053) | (0.002) | (0.123) | (0.094) | (0.060) | (0.002) | (0.119) | (0.101) |
| N | 18332 | 18332 | 18332 | 18332 | 14496 | 14496 | 14496 | 14496 |

**Panel B: Pre 27/28/29.03 - Post 05/06/11.04**

**B: Pre 27/28/29.03 - Post 05/06/11.04**
|  | Events (1) | Release (2) | Output (3) | PushPull (4) | Events (5) | Release (6) | Output (7) | PushPull (8) |
|---|---|---|---|---|---|---|---|---|
| Treat×Post | 0.048 | -0.003 | 0.135 | 0.073 | 0.003 | 0.000 | 0.067 | 0.058 |
| Treat×Post (SE) | (0.090) | (0.004) | (0.223) | (0.163) | (0.101) | (0.004) | (0.175) | (0.142) |
| Post | -0.217*** | -0.002 | -0.037 | -0.001 | -0.325*** | -0.000 | -0.112 | -0.069 |
| Post (SE) | (0.042) | (0.002) | (0.097) | (0.074) | (0.050) | (0.002) | (0.095) | (0.078) |
| N | 31983 | 31983 | 31983 | 31983 | 25368 | 25368 | 25368 | 25368 |

*Notes:* Notes: All specifications include user fixed effects. Robust standard errors are clustered on the user-level in parentheses: *p<0.1, ** p<0.5, *** p<0.01.

### Table 2 (p. 9) — Heterogeneity Analysis

Cells found on the page: 60/60 (table_cells).

**Panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8)**

**Profile created prior 2016 (1-4) / Profile created after 2016 (5-8)**
|  | Events (1) | Release (2) | Output (3) | PushPull (4) | Events (5) | Release (6) | Output (7) | PushPull (8) |
|---|---|---|---|---|---|---|---|---|
| Treat×Post | 0.068 | -0.015** | -0.131 | -0.082 | 0.157 | -0.008 | -0.457 | -0.404 |
| Treat×Post (SE) | (0.144) | (0.007) | (0.461) | (0.293) | (0.160) | (0.006) | (0.326) | (0.273) |
| Post | 0.039 | 0.001 | 0.291* | 0.214 | 0.052 | 0.001 | 0.596*** | 0.420*** |
| Post (SE) | (0.068) | (0.004) | (0.170) | (0.130) | (0.080) | (0.003) | (0.165) | (0.125) |
| N | 10192 | 10192 | 10192 | 10192 | 8728 | 8728 | 8728 | 8728 |

**Panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8)**

**GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8)**
|  | Events (1) | Release (2) | Output (3) | PushPull (4) | Events (5) | Release (6) | Output (7) | PushPull (8) |
|---|---|---|---|---|---|---|---|---|
| Treat×Post | 0.092 | -0.011** | -0.879* | -0.601* | 0.131 | -0.011 | 0.359 | 0.158 |
| Treat×Post (SE) | (0.158) | (0.005) | (0.461) | (0.322) | (0.143) | (0.008) | (0.321) | (0.228) |
| Post | 0.052 | -0.004 | 0.619*** | 0.467*** | 0.038 | 0.007* | 0.243 | 0.150 |
| Post (SE) | (0.076) | (0.003) | (0.158) | (0.129) | (0.070) | (0.004) | (0.178) | (0.128) |
| N | 9532 | 9532 | 9532 | 9532 | 9388 | 9388 | 9388 | 9388 |

*Notes:* Notes: Only users with an organisational affiliation. Period Pre 27/28.03 - Post 03/04.04. Specifications include user fixed effects. Robust standard errors are clustered on the user-level in parentheses: *p<0.1, ** p<0.5, *** p<0.01.

### Table A.1 (p. 16) — Descriptive Statistics

Cells found on the page: 60/60 (table_cells).

| Variable | Control N | Control Mean | Treatment N | Treatment Mean | Diff & t-test N | Diff & t-test |
|---|---|---|---|---|---|---|
| # of followers | 6407 | 60.768 | 1786 | 55.699 | 8193 | 5.069 |
| # of followers (SE) |  | (1.19e+05) |  | (78776.127) |  |  |
| # of repositories | 6407 | 42.568 | 1786 | 39.597 | 8193 | 2.971 |
| # of repositories (SE) |  | (5616.802) |  | (3054.544) |  |  |
| Year GitHub profile created | 6407 | 2015.956 | 1786 | 2016.476 | 8193 | -0.520*** |
| Year GitHub profile created (SE) |  | (14.956) |  | (15.454) |  |  |
| Organisation (Y/N) | 6407 | 0.563 | 1786 | 0.540 | 8193 | 0.022* |
| Organisation (Y/N) (SE) |  | (0.246) |  | (0.249) |  |  |
| Pre Release | 6407 | 0.020 | 1786 | 0.023 | 8193 | -0.003 |
| Pre Release (SE) |  | (0.009) |  | (0.010) |  |  |
| Pre Events | 6407 | -1.050 | 1786 | -0.995 | 8193 | -0.056 |
| Pre Events (SE) |  | (5.358) |  | (5.232) |  |  |
| Pre Output | 6407 | 3.642 | 1786 | 3.475 | 8193 | 0.167 |
| Pre Output (SE) |  | (27.572) |  | (27.388) |  |  |
| Pre PushPull | 6407 | 2.587 | 1786 | 2.519 | 8193 | 0.067 |
| Pre PushPull (SE) |  | (15.012) |  | (14.806) |  |  |

*Notes:* Notes: Descriptive Statistics. Author’s calculations based on GitHub activity data. Cross sectional data.

### Table A.2 (p. 16) — Placebo Test

Cells found on the page: 30/30 (table_cells).

**Panel A: Pre 27/28.03 - Post 03/04.04**

**A: Pre 27/28.03 - Post 03/04.04**
|  | Gollum (1) | Member (2) | Public (3) | Gollum (4) | Member (5) | Public (6) |
|---|---|---|---|---|---|---|
| Treat×Post | -0.001 | -0.001 | -0.000 | -0.001 | 0.000 | -0.001 |
| Treat×Post (SE) | (0.002) | (0.003) | (0.003) | (0.002) | (0.004) | (0.004) |
| Post | 0.001 | -0.000 | 0.001 | 0.002* | 0.000 | -0.000 |
| Post (SE) | (0.001) | (0.001) | (0.001) | (0.001) | (0.002) | (0.001) |
| N | 18332 | 18332 | 18332 | 14496 | 14496 | 14496 |

*Notes:* Notes: LPM estimates. All outcome variables are indicator variables that switch to one if an event of a specific type occurred and zero otherwise. Specifications include user fixed effects. Robust standard errors are clustered on the user-level in parentheses: *p<0.1, ** p<0.5, *** p<0.01.

### Figure 1 (p. 8) — The Effect of the ChatGpt ban on GitHub Releases

Notes: Black dots represent the coefficients from estimating the difference-in-Difference (DID) event study model from equation 1. 95% confidence intervals using robust standard errors clustered on the GitHub user-level are depicted. The horizontal axis label denotes the days before and after the ChatGPT ban was implemented. The last day prior to the ban, 31/03/23 is the left out period. The weekend days (01/02.04) after the ban was implemented are not included.

### Figure 2 (p. 11) — The Effect of the ChatGPT ban on Google Search of VPN

Notes: The dynamic treatment effects estimates for the generalized synthetic control method of Xu (2017) are depicted. The counterfactual for the treated unit (Italy) is estimated using an interactive fixed effects model. 95% confidence intervals using the parametric bootstrap procedure proposed by Xu (2017) are displayed. Additionally, the average ATT over the workweek after the ChatGPT ban and its p-value (in parentheses) are presented.

### Figure 3 (p. 12) — The Effect of the ChatGPT ban on Tor Usage

Notes: The dynamic treatment effects estimates for the generalized synthetic control method of Xu (2017) are depicted. The top panel presents the average treatment effect on the log number of "standard" Tor relay users in Italy. The bottom panel presents the ATT for Tor bridge relay users. The counterfactual for the treated unit (Italy) is estimated using an interactive fixed effects model. 95% confidence intervals using the parametric bootstrap procedure proposed by Xu (2017) are displayed. Additionally, the average ATT over the workweek after the ChatGPT ban and its p-value (in parentheses) are presented.

### Figure B.1 (p. 18) — GitHub Releases - Hourly Data March 27th – April 6th 2023

Shows the intradiurnal average hourly release likelihood between Italian GitHub users and users from control countries before and after the ban implementation.

### Figure B.2 (p. 19) — Panel Structure of Google Trends and Tor Data

Notes: Panel structure of data sets used in analysis in Section 5. Note that the panel structure is equivalent for the (i) Google trends and the (ii) Tor ("standard" and bridge relay) users data set.

### Numbers stated in the text

- p. 2 ✓ “We find that the ban of ChatGPT decreased output of Italian GitHub users by around 50% in the first two business days after the initiation of the ban.” — Decrease in output of Italian GitHub users
- p. 3 ✓ “Their results indicate that the introduction of LLMs could impact at least 10% of work tasks for about 80% of the US workforce, with roughly 19% of workers potentially experiencing at least a 50% impact.” — Potential labor market impact of LLMs
- p. 3 ✓ “Access to an LLM could result in a significant decrease in the time required to complete approximately 15% of all worker tasks in the US while maintaining the same level of quality.” — Time decrease for US worker tasks using LLMs
- p. 3 ✓ “This percentage increases to between 47 and 56% when incorporating software and tools developed on top of LLMs, suggesting that LLM-powered software could have substantial economic implications.” — Impact when incorporating LLM-powered software
- p. 8 ✓ “Considering the mean of Release in the sample of 0.024, the point translates into an approx. 50% reduction in the likelihood that a developer will have a release event recorded on GitHub in the first two business days after the ban.” — Reduction in developer release likelihood
- p. 11 ✓ “The estimated effect on April 3rd is sizeable: the share of searches on VPNs increases by 52.2 percentage points.” — Increase in VPN searches on April 3rd
- p. 11 ✓ “On average, the share of queries on VPNs was 20.6 percentage points higher in Italy over the workweek.” — Average increase in VPN queries in Italy
- p. 12 ✓ “for the entire workweek, with an increase in user numbers–on average–of about 9.4 percentage points” — Average increase in Tor bridge usage
- p. 13 ✓ “We compile high-frequency data on GitHub activity from over 8,000 users in Italy and other European countries to measure individual level output of software and code developers.” — Sample size of GitHub users
- p. 13 ✓ “We show that the sudden ban of ChatGPT decreased output by Italian users of around 50% in the first two days after the ban.” — Decrease in output by Italian users
- p. 13 ✓ “Using Google search trend and Tor data in a synthetic control design we find that searches for VPN increases by around 52 percentage points in the days after the ban while the usage of Tor bridges increases by 9.4 percentage points.” — Increase in VPN searches and Tor bridge usage

## c. The estimates mapped to the estimands

### E1 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users with Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (1), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 18332 | 0.115 | 0.115 | difference_in_differences | log points | 0.109 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_1 is the main estimate:* Primary results table for this outcome and subgroup.

### E2 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users with Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (2), row Treat×Post | difference-in-differences, user fixed effects |  | 0.024 |  |  |  |  | 18332 | -0.012** | -0.012 | difference_in_differences | indicator | 0.005 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_2 is the main estimate:* Primary results table for this outcome and subgroup.

### E3 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users with Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (3), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 18332 | -0.278 | -0.278 | difference_in_differences | count | 0.295 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_3 is the main estimate:* Primary results table for this outcome and subgroup.

### E4 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users with Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (4), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 18332 | -0.227 | -0.227 | difference_in_differences | count | 0.207 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_4 is the main estimate:* Primary results table for this outcome and subgroup.

### E5 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users w/o Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (5), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 14496 | 0.005 | 0.005 | difference_in_differences | log points | 0.12 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_5 is the main estimate:* Primary results table for this outcome and subgroup.

### E6 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users w/o Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (6), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 14496 | -0.003 | -0.003 | difference_in_differences | indicator | 0.005 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_6 is the main estimate:* Primary results table for this outcome and subgroup.

### E7 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users w/o Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (7), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 14496 | 0.188 | 0.188 | difference_in_differences | count | 0.221 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_7 is the main estimate:* Primary results table for this outcome and subgroup.

### E8 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users w/o Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (8), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 14496 | 0.192 | 0.192 | difference_in_differences | count | 0.189 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_8 is the main estimate:* Primary results table for this outcome and subgroup.

### E9 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users with Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (1), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 31983 | 0.048 | 0.048 | difference_in_differences | log points | 0.09 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_9 is the main estimate:* Alternative horizon check (different period).

### E10 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users with Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (2), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 31983 | -0.003 | -0.003 | difference_in_differences | indicator | 0.004 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_10 is the main estimate:* Alternative horizon check (different period).

### E11 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users with Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (3), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 31983 | 0.135 | 0.135 | difference_in_differences | count | 0.223 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_11 is the main estimate:* Alternative horizon check (different period).

### E12 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users with Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (4), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 31983 | 0.073 | 0.073 | difference_in_differences | count | 0.163 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_12 is the main estimate:* Alternative horizon check (different period).

### E13 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Users w/o Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (5), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 25368 | 0.003 | 0.003 | difference_in_differences | log points | 0.101 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_13 is the main estimate:* Alternative horizon check (different period).

### E14 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Users w/o Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (6), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 25368 | 0.000 | 0.0 | difference_in_differences | indicator | 0.004 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_14 is the main estimate:* Alternative horizon check (different period).

### E15 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Users w/o Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (7), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 25368 | 0.067 | 0.067 | difference_in_differences | count | 0.175 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_15 is the main estimate:* Alternative horizon check (different period).

### E16 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Users w/o Affiliation, at Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (8), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 25368 | 0.058 | 0.058 | difference_in_differences | count | 0.142 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_16 is the main estimate:* Alternative horizon check (different period).

### E17 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Profile created prior 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (1), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 10192 | 0.068 | 0.068 | difference_in_differences | log points | 0.144 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_17 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E18 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Profile created prior 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (2), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 10192 | -0.015** | -0.015 | difference_in_differences | indicator | 0.007 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_18 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E19 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Profile created prior 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (3), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 10192 | -0.131 | -0.131 | difference_in_differences | count | 0.461 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_19 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E20 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Profile created prior 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (4), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 10192 | -0.082 | -0.082 | difference_in_differences | count | 0.293 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_20 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E21 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for Profile created after 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (5), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 8728 | 0.157 | 0.157 | difference_in_differences | log points | 0.16 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_21 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E22 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for Profile created after 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (6), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 8728 | -0.008 | -0.008 | difference_in_differences | indicator | 0.006 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_22 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E23 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for Profile created after 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (7), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 8728 | -0.457 | -0.457 | difference_in_differences | count | 0.326 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_23 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E24 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for Profile created after 2016, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (8), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 8728 | -0.404 | -0.404 | difference_in_differences | count | 0.273 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_24 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E25 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for GitHub Followers <= 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (1), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9532 | 0.092 | 0.092 | difference_in_differences | log points | 0.158 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_25 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E26 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for GitHub Followers <= 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (2), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9532 | -0.011** | -0.011 | difference_in_differences | indicator | 0.005 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_26 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E27 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for GitHub Followers <= 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (3), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9532 | -0.879* | -0.879 | difference_in_differences | count | 0.461 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_27 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E28 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for GitHub Followers <= 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (4), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9532 | -0.601* | -0.601 | difference_in_differences | count | 0.322 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_28 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E29 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Events, for GitHub Followers > 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (5), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9388 | 0.131 | 0.131 | difference_in_differences | log points | 0.143 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_29 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E30 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, for GitHub Followers > 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (6), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9388 | -0.011 | -0.011 | difference_in_differences | indicator | 0.008 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_30 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E31 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Output, for GitHub Followers > 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (7), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9388 | 0.359 | 0.359 | difference_in_differences | count | 0.321 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_31 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E32 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on PushPull, for GitHub Followers > 15, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (8), row Treat×Post | difference-in-differences, user fixed effects |  |  |  |  |  |  | 9388 | 0.158 | 0.158 | difference_in_differences | count | 0.228 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_32 is the main estimate:* Main estimate for this subgroup from the heterogeneity table.

### E33 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Gollum, for Users with Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (1), row Treat×Post | Linear Probability Model, user fixed effects |  |  |  |  |  |  | 18332 | -0.001 | -0.001 | difference_in_differences | indicator | 0.002 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_33 is the main estimate:* Placebo test.

### E34 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Member, for Users with Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (2), row Treat×Post | Linear Probability Model, user fixed effects |  |  |  |  |  |  | 18332 | -0.001 | -0.001 | difference_in_differences | indicator | 0.003 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_34 is the main estimate:* Placebo test.

### E35 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Public, for Users with Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (3), row Treat×Post | Linear Probability Model, user fixed effects |  |  |  |  |  |  | 18332 | -0.000 | 0.0 | difference_in_differences | indicator | 0.003 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_35 is the main estimate:* Placebo test.

### E36 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Gollum, for Users w/o Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (4), row Treat×Post | Linear Probability Model, user fixed effects |  |  |  |  |  |  | 14496 | -0.001 | -0.001 | difference_in_differences | indicator | 0.002 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_36 is the main estimate:* Placebo test.

### E37 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Member, for Users w/o Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (5), row Treat×Post | Linear Probability Model, user fixed effects |  |  |  |  |  |  | 14496 | 0.000 | 0.0 | difference_in_differences | indicator | 0.004 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_37 is the main estimate:* Placebo test.

### E38 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Public, for Users w/o Affiliation, at Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (6), row Treat×Post | Linear Probability Model, user fixed effects |  |  |  |  |  |  | 14496 | -0.001 | -0.001 | difference_in_differences | indicator | 0.004 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_38 is the main estimate:* Placebo test.

### E39 — In Task 1, GitHub users with access to ChatGPT versus Italian GitHub users after the ban on Release, at event study

*No estimate mapped.*

### E40 — In Task 2, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Google searches on VPN, at event study

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | text | generalized synthetic control method |  |  |  |  |  |  |  | 52.2 | 52.2 | other | percentage points |  |  |  |  |  |  | p. 11 ✓ “The estimated effect on April 3rd is sizeable: the share of searches on VPNs increases by 52.2 percentage points.” |  |

*Why est_39 is the main estimate:* Text states a specific day's point estimate from the event study.

### E41 — In Task 2, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Google searches on VPN, at workweek average

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | text | generalized synthetic control method |  |  |  |  |  |  |  | 20.6 | 20.6 | other | percentage points |  |  |  |  |  |  | p. 11 ✓ “On average, the share of queries on VPNs was 20.6 percentage points higher in Italy over the workweek.” |  |

*Why est_40 is the main estimate:* Text provides the average effect for the workweek.

### E42 — In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Standard Tor relay users, at event study

*No estimate mapped.*

### E43 — In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Tor bridge relay users, at event study

*No estimate mapped.*

### E44 — In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Standard Tor relay users, at workweek average

*No estimate mapped.*

### E45 — In Task 3, Unbanned access to ChatGPT versus Italy after the ChatGPT ban on Tor bridge relay users, at workweek average

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | text | generalized synthetic control method |  |  |  |  |  |  |  | 9.4 | 9.4 | other | percentage points |  |  |  |  |  |  | p. 12 ✓ “for the entire workweek, with an increase in user numbers–on average–of about 9.4 percentage points” |  |

*Why est_41 is the main estimate:* Text provides the average effect for the workweek.

### Estimands without a number

- E39: Figure 1 is an event study graph but the values are not printed as numbers.
- E42: Figure 3 is an event study graph but the values are not printed as numbers.
- E43: Figure 3 is an event study graph but the values are not printed as numbers.
- E44: The text states it shows a minor increase but no number is printed.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 7 ✓) |
| experimental_design | "within_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 13 ✓) |
| data_source | ["online_platform_data", "other"] [proposed: Google Trends and Tor Metrics] (p. 5 ✓) |
| period_start_year | 2023 (p. 5 ✓) |
| period_start_month | 3 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 8193 (p. 16 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| preregistration_id | null (p. 2 ✓) |
| also_reported_in | null (p. 2 ✓) |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper uses an observational natural experiment comparing GitHub users in Italy (treatment) to those in Austria and France (control) before and after the sudden ban on ChatGPT." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "GitHub Output" |
| task_label | "programming" (p. 13 ✓) |
| soc_major_group | "15" (p. 13 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Analyzes the frequency of software releases, pushes, pulls, and issues by GitHub users." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Italian GitHub users after the ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 3 ✓) |
| sample_population | "GitHub users in Italy" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Italy"] (p. 5 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "ChatGPT was blocked by the Italian data protection authority." (p. 3 ✓) |
| arm_notes | "This group consists of users in Italy during the period when ChatGPT was blocked." |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GitHub users with access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "GitHub users in Austria and France" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Italy", "Austria", "France"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to ChatGPT without the ban." (p. 4 ✓) |
| arm_notes | "Users who did not face the ban, including Italian users pre-ban and other European users throughout the period." |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Google Search of VPN" |
| task_label | null (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | null (p. 7 ✓) |
| task_embodiment | null (p. 7 ✓) |
| task_notes | "This measures the aggregate search behavior on Google for VPNs, not a structured work task." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Italy after the ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 6 ✓) |
| sample_population | "users from Italy" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "not_applicable" (p. 10 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["Italy"] (p. 10 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "The period in Italy when ChatGPT was banned." (p. 6 ✓) |
| arm_notes | "Country level data so n_arm is null." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Unbanned access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "all 25 countries in the European Union." (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["Italy", "Austria", "France", "European Union"] (p. 6 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Access to ChatGPT (counterfactual without ban)." (p. 9 ✓) |
| arm_notes | "Country level counterfactual." |
| ai_model | "ChatGPT" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Tor Usage" |
| task_label | null (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | null (p. 7 ✓) |
| task_embodiment | null (p. 7 ✓) |
| task_notes | "Country-level Tor usage metrics, not a work task." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Italy after the ChatGPT ban" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 6 ✓) |
| sample_population | "users from Italy" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "not_applicable" (p. 10 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["Italy"] (p. 10 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "The period in Italy when ChatGPT was banned." (p. 6 ✓) |
| arm_notes | "Country level data so n_arm is null." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Unbanned access to ChatGPT" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "all 25 countries in the European Union." (p. 6 ✓) |
| sample_population_type | "general_population" (p. 6 ✓) |
| sample_expertise | "not_applicable" (p. 6 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["Italy", "Austria", "France", "European Union"] (p. 6 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Access to ChatGPT (counterfactual without ban)." (p. 9 ✓) |
| arm_notes | "Country level counterfactual." |
| ai_model | "ChatGPT" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "optional" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

## The assembled record and its checks

3 task(s), 6 arm(s), 82 result row(s) (41 reference-arm rows, 82 marked main). Quotes found: 241/241.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Events | Users with Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (1), row Treat×Post |
| T1 | T1 | C | Events | Users with Affiliation | Post 03/04.04 | main | ✓ |  |  |  | 0.115 | 0.109 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (1), row Treat×Post |
| T1 | C |  | Release | Users with Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (2), row Treat×Post |
| T1 | T1 | C | Release | Users with Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.012** | 0.005 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (2), row Treat×Post |
| T1 | C |  | Output | Users with Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (3), row Treat×Post |
| T1 | T1 | C | Output | Users with Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.278 | 0.295 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (3), row Treat×Post |
| T1 | C |  | PushPull | Users with Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (4), row Treat×Post |
| T1 | T1 | C | PushPull | Users with Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.227 | 0.207 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (4), row Treat×Post |
| T1 | C |  | Events | Users w/o Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (5), row Treat×Post |
| T1 | T1 | C | Events | Users w/o Affiliation | Post 03/04.04 | main | ✓ |  |  |  | 0.005 | 0.12 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (5), row Treat×Post |
| T1 | C |  | Release | Users w/o Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (6), row Treat×Post |
| T1 | T1 | C | Release | Users w/o Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.003 | 0.005 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (6), row Treat×Post |
| T1 | C |  | Output | Users w/o Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (7), row Treat×Post |
| T1 | T1 | C | Output | Users w/o Affiliation | Post 03/04.04 | main | ✓ |  |  |  | 0.188 | 0.221 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (7), row Treat×Post |
| T1 | C |  | PushPull | Users w/o Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (8), row Treat×Post |
| T1 | T1 | C | PushPull | Users w/o Affiliation | Post 03/04.04 | main | ✓ |  |  |  | 0.192 | 0.189 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (8), row Treat×Post |
| T1 | C |  | Events | Users with Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (1), row Treat×Post |
| T1 | T1 | C | Events | Users with Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | 0.048 | 0.09 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (1), row Treat×Post |
| T1 | C |  | Release | Users with Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (2), row Treat×Post |
| T1 | T1 | C | Release | Users with Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | -0.003 | 0.004 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (2), row Treat×Post |
| T1 | C |  | Output | Users with Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (3), row Treat×Post |
| T1 | T1 | C | Output | Users with Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | 0.135 | 0.223 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (3), row Treat×Post |
| T1 | C |  | PushPull | Users with Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (4), row Treat×Post |
| T1 | T1 | C | PushPull | Users with Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | 0.073 | 0.163 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (4), row Treat×Post |
| T1 | C |  | Events | Users w/o Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (5), row Treat×Post |
| T1 | T1 | C | Events | Users w/o Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | 0.003 | 0.101 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (5), row Treat×Post |
| T1 | C |  | Release | Users w/o Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (6), row Treat×Post |
| T1 | T1 | C | Release | Users w/o Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | 0.000 | 0.004 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (6), row Treat×Post |
| T1 | C |  | Output | Users w/o Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (7), row Treat×Post |
| T1 | T1 | C | Output | Users w/o Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | 0.067 | 0.175 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (7), row Treat×Post |
| T1 | C |  | PushPull | Users w/o Affiliation | Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (8), row Treat×Post |
| T1 | T1 | C | PushPull | Users w/o Affiliation | Post 05/06/11.04 | main | ✓ |  |  |  | 0.058 | 0.142 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (8), row Treat×Post |
| T1 | C |  | Events | Profile created prior 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (1), row Treat×Post |
| T1 | T1 | C | Events | Profile created prior 2016 | Post 03/04.04 | main | ✓ |  |  |  | 0.068 | 0.144 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (1), row Treat×Post |
| T1 | C |  | Release | Profile created prior 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (2), row Treat×Post |
| T1 | T1 | C | Release | Profile created prior 2016 | Post 03/04.04 | main | ✓ |  |  |  | -0.015** | 0.007 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (2), row Treat×Post |
| T1 | C |  | Output | Profile created prior 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (3), row Treat×Post |
| T1 | T1 | C | Output | Profile created prior 2016 | Post 03/04.04 | main | ✓ |  |  |  | -0.131 | 0.461 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (3), row Treat×Post |
| T1 | C |  | PushPull | Profile created prior 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (4), row Treat×Post |
| T1 | T1 | C | PushPull | Profile created prior 2016 | Post 03/04.04 | main | ✓ |  |  |  | -0.082 | 0.293 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (4), row Treat×Post |
| T1 | C |  | Events | Profile created after 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (5), row Treat×Post |
| T1 | T1 | C | Events | Profile created after 2016 | Post 03/04.04 | main | ✓ |  |  |  | 0.157 | 0.16 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (5), row Treat×Post |
| T1 | C |  | Release | Profile created after 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (6), row Treat×Post |
| T1 | T1 | C | Release | Profile created after 2016 | Post 03/04.04 | main | ✓ |  |  |  | -0.008 | 0.006 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (6), row Treat×Post |
| T1 | C |  | Output | Profile created after 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (7), row Treat×Post |
| T1 | T1 | C | Output | Profile created after 2016 | Post 03/04.04 | main | ✓ |  |  |  | -0.457 | 0.326 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (7), row Treat×Post |
| T1 | C |  | PushPull | Profile created after 2016 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (8), row Treat×Post |
| T1 | T1 | C | PushPull | Profile created after 2016 | Post 03/04.04 | main | ✓ |  |  |  | -0.404 | 0.273 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (8), row Treat×Post |
| T1 | C |  | Events | GitHub Followers <= 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (1), row Treat×Post |
| T1 | T1 | C | Events | GitHub Followers <= 15 | Post 03/04.04 | main | ✓ |  |  |  | 0.092 | 0.158 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (1), row Treat×Post |
| T1 | C |  | Release | GitHub Followers <= 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (2), row Treat×Post |
| T1 | T1 | C | Release | GitHub Followers <= 15 | Post 03/04.04 | main | ✓ |  |  |  | -0.011** | 0.005 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (2), row Treat×Post |
| T1 | C |  | Output | GitHub Followers <= 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (3), row Treat×Post |
| T1 | T1 | C | Output | GitHub Followers <= 15 | Post 03/04.04 | main | ✓ |  |  |  | -0.879* | 0.461 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (3), row Treat×Post |
| T1 | C |  | PushPull | GitHub Followers <= 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (4), row Treat×Post |
| T1 | T1 | C | PushPull | GitHub Followers <= 15 | Post 03/04.04 | main | ✓ |  |  |  | -0.601* | 0.322 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (4), row Treat×Post |
| T1 | C |  | Events | GitHub Followers > 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (5), row Treat×Post |
| T1 | T1 | C | Events | GitHub Followers > 15 | Post 03/04.04 | main | ✓ |  |  |  | 0.131 | 0.143 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (5), row Treat×Post |
| T1 | C |  | Release | GitHub Followers > 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (6), row Treat×Post |
| T1 | T1 | C | Release | GitHub Followers > 15 | Post 03/04.04 | main | ✓ |  |  |  | -0.011 | 0.008 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (6), row Treat×Post |
| T1 | C |  | Output | GitHub Followers > 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (7), row Treat×Post |
| T1 | T1 | C | Output | GitHub Followers > 15 | Post 03/04.04 | main | ✓ |  |  |  | 0.359 | 0.321 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (7), row Treat×Post |
| T1 | C |  | PushPull | GitHub Followers > 15 | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (8), row Treat×Post |
| T1 | T1 | C | PushPull | GitHub Followers > 15 | Post 03/04.04 | main | ✓ |  |  |  | 0.158 | 0.228 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (8), row Treat×Post |
| T1 | C |  | Gollum | Users with Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (1), row Treat×Post |
| T1 | T1 | C | Gollum | Users with Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.002 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (1), row Treat×Post |
| T1 | C |  | Member | Users with Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (2), row Treat×Post |
| T1 | T1 | C | Member | Users with Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.003 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (2), row Treat×Post |
| T1 | C |  | Public | Users with Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (3), row Treat×Post |
| T1 | T1 | C | Public | Users with Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.000 | 0.003 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (3), row Treat×Post |
| T1 | C |  | Gollum | Users w/o Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (4), row Treat×Post |
| T1 | T1 | C | Gollum | Users w/o Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.002 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (4), row Treat×Post |
| T1 | C |  | Member | Users w/o Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (5), row Treat×Post |
| T1 | T1 | C | Member | Users w/o Affiliation | Post 03/04.04 | main | ✓ |  |  |  | 0.000 | 0.004 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (5), row Treat×Post |
| T1 | C |  | Public | Users w/o Affiliation | Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (6), row Treat×Post |
| T1 | T1 | C | Public | Users w/o Affiliation | Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.004 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (6), row Treat×Post |
| T2 | C2 |  | Google searches on VPN | full sample | event study | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Google searches on VPN | full sample | event study | main | ✓ |  |  |  | 52.2 |  |  | text |
| T2 | C2 |  | Google searches on VPN | full sample | workweek average | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Google searches on VPN | full sample | workweek average | main | ✓ |  |  |  | 20.6 |  |  | text |
| T3 | C2 |  | Tor bridge relay users | full sample | workweek average | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T2 | C2 | Tor bridge relay users | full sample | workweek average | main | ✓ |  |  |  | 9.4 |  |  | text |

### Checks: 0 failing, 120 warnings

- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 18332 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 18332 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 18332 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.295 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 18332 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.207 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 14496 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 14496 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 14496 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.221 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 14496 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.189 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 31983 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 31983 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 31983 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.223 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 31983 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.163 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 25368 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.101 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 25368 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.004 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 25368 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.175 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 25368 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.142 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 10192 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.144 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 10192 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.007 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 10192 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.461 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 10192 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.293 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 8728 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 8728 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 8728 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.326 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 8728 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.273 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 9532 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 9532 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.005 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 9532 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.461 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 9532 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.322 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 9388 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.143 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 9388 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 9388 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.321 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:n_obs` number_on_page_not_in_quote: n_obs = 9388 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 4 of 4; outcomes 10 of 10
- estimands: 45 in both runs, 0 only here, 0 only in r2
- estimates: 41 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 12/12, arms 48/48
- design cells over 0 runs and the primary: 73 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
