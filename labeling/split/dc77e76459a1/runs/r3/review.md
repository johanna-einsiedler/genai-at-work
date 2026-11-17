# Split extraction, a trial — The Unintended Consequences of Censoring Digital Technology - Evidence from Italy's ChatGPT Ban (dc77e76459a1)

Four passes run 2026-11-17 11:39 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 25,394 input and 14,122 output tokens, about $0.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | GitHub Developer Output | Analysis of the real-time activity data from GitHub users in Italy, Austria, and France to estimate the effect of the ChatGPT ban on software developers' output. | GitHub users in Italy, Austria, and France | p. 5 ✓ “We access individual, real-time activity data from GitHub users in Italy (treatment), Austria and France (control) in the weeks prior and immediately after the ChatGPT ban in Italy” |
| T2 | Adaptation to ChatGPT Ban | Analysis of daily data from Google Trends and Tor Metrics to examine how Italian internet users adapted to the ChatGPT ban using VPNs and Tor to circumvent it. | Internet users in Italy and other EU countries | p. 6 ✓ “To examine how Italian ChatGPT users adapt after the ban, we collect daily data from two sources Google Trends and Tor Metrics for all 25 countries in the European Union.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Italy Post-Ban (Reference) | No ChatGPT access due to the ban | Italian GitHub users |  |  | p. 4 ✓ “On April 1st 2023, the Italian data protection authority (Garante per la protezione dei dati personali) has blocked the use of the ChatGPT chatbot, citing privacy concerns.” |
| T1 | T1 |  |  | Italy Pre-Ban | Unrestricted access to ChatGPT | Italian GitHub users |  |  | p. 5 ✓ “We access individual, real-time activity data from GitHub users in Italy (treatment), Austria and France (control) in the weeks prior and immediately after the ChatGPT ban in Italy” |
| C2 | T2 | yes | no_ai_after | Italy Post-Ban (Reference) | No ChatGPT access due to the ban | Italian Internet users |  |  | p. 4 ✓ “On April 1st 2023, the Italian data protection authority (Garante per la protezione dei dati personali) has blocked the use of the ChatGPT chatbot, citing privacy concerns.” |
| T2 | T2 |  |  | Italy Pre-Ban | Unrestricted access to ChatGPT | Italian Internet users |  |  | p. 7 ✓ “We focus on the period after the release of ChatGPT-4 on 13 March 2023 until the end of the work week after the ban on 7 April 2023.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Release | Release likelihood | indicator | up | performance | output_count | productivity_time | worker | an indicator variable that switches to one if the user has recorded at least one release event during the respective time period | p. 6 ✓ “we create an indicator variable that switches to one if the user has recorded at least one release event during the respective time period (hour or day).” |
| O_Events | GitHub events | log number | up | performance | output_count | productivity_time | worker | the (log of) number of total GitHub events by a user | p. 6 ✓ “We also use the (log of) number of total GitHub events by a user, Events” |
| O_Output | Aggregate Output | count | up | performance | output_count | productivity_time | worker | the sum of Push, Pull Requests, Pull Request Comments, Commit Comments, Create, and Issues. | p. 6 ✓ “an aggregate Output measure based on Holub and Thies (2023), which is the sum of Push, Pull Requests, Pull Request Comments, Commit Comments, Create, and Issues.” |
| O_PushPull | Push and Pull events | count | up | performance | output_count | productivity_time | worker | the sum of Push and Pull events | p. 6 ✓ “the sum of Push and Pull events, PushPull” |
| O_Gollum | Gollum events | indicator | neutral | performance | output_count | productivity_time | worker | indicator variables that switch to one if an event of a specific type occurred | p. 16 ✓ “All outcome variables are indicator variables that switch to one if an event of a specific type occurred and zero otherwise.” |
| O_Member | Member events | indicator | neutral | performance | output_count | productivity_time | worker | indicator variables that switch to one if an event of a specific type occurred | p. 16 ✓ “All outcome variables are indicator variables that switch to one if an event of a specific type occurred and zero otherwise.” |
| O_Public | Public events | indicator | neutral | performance | output_count | productivity_time | worker | indicator variables that switch to one if an event of a specific type occurred | p. 16 ✓ “All outcome variables are indicator variables that switch to one if an event of a specific type occurred and zero otherwise.” |
| O_VPN | Google queries on the topic of VPNs | normalized share | neutral | behaviour |  | adoption_usage | worker | Google normalizes the number of searches by the total number of searches in the selected country | p. 7 ✓ “Google normalizes the number of searches by the total number of searches in the selected country and period and our outcome measure, therefore, is bounded between 0” |
| O_TorRelay | standard Tor relay users | log number | neutral | behaviour |  | adoption_usage | worker | We apply a log transformation to both user numbers. | p. 7 ✓ “we collect the number of users of “standard” Tor relays... We apply a log transformation to both user numbers.” |
| O_TorBridge | Tor bridge relay users | log number | neutral | behaviour |  | adoption_usage | worker | We apply a log transformation to both user numbers. | p. 7 ✓ “and of Tor bridge relays. The latter are not listed publicly and, therefore, more difficult to identify for firewalls... We apply a log transformation to both user numbers.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_Events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E2 | T1 | T1 vs C | O_Release | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E3 | T1 | T1 vs C | O_Output | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E4 | T1 | T1 vs C | O_PushPull | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E5 | T1 | T1 vs C | O_Events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E6 | T1 | T1 vs C | O_Release | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E7 | T1 | T1 vs C | O_Output | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E8 | T1 | T1 vs C | O_PushPull | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 7 ✓ “We then proceed and estimate a difference-in-differences specification that combines the Pre and Post period. The results are presented in Table 1.” |
| E9 | T1 | T1 vs C | O_Events | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E10 | T1 | T1 vs C | O_Release | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E11 | T1 | T1 vs C | O_Output | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E12 | T1 | T1 vs C | O_PushPull | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E13 | T1 | T1 vs C | O_Events | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E14 | T1 | T1 vs C | O_Release | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E15 | T1 | T1 vs C | O_Output | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E16 | T1 | T1 vs C | O_PushPull | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | ai_vs_no_ai |  | Table 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04 | p. 8 ✓ “Panel B contains results where the post period consists of the next three business days after the ban, Thursday, Friday (April 5th and 6th)7 as well as Monday (April 11th” |
| E17 | T1 | T1 vs C | O_Events | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E18 | T1 | T1 vs C | O_Release | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E19 | T1 | T1 vs C | O_Output | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E20 | T1 | T1 vs C | O_PushPull | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E21 | T1 | T1 vs C | O_Events | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E22 | T1 | T1 vs C | O_Release | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E23 | T1 | T1 vs C | O_Output | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E24 | T1 | T1 vs C | O_PushPull | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E25 | T1 | T1 vs C | O_Events | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E26 | T1 | T1 vs C | O_Release | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E27 | T1 | T1 vs C | O_Output | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E28 | T1 | T1 vs C | O_PushPull | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E29 | T1 | T1 vs C | O_Events | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E30 | T1 | T1 vs C | O_Release | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E31 | T1 | T1 vs C | O_Output | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E32 | T1 | T1 vs C | O_PushPull | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table 2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04 | p. 8 ✓ “Table 2 presents the results of a heterogeneity analysis using the sample of users with an organisational affiliation.” |
| E33 | T1 | T1 vs C | O_Gollum | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Gollum events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 9 ✓ “In Table A.2 we report the result of a placebo test.” |
| E34 | T1 | T1 vs C | O_Member | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Member events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 9 ✓ “In Table A.2 we report the result of a placebo test.” |
| E35 | T1 | T1 vs C | O_Public | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Public events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 9 ✓ “In Table A.2 we report the result of a placebo test.” |
| E36 | T1 | T1 vs C | O_Gollum | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Gollum events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 9 ✓ “In Table A.2 we report the result of a placebo test.” |
| E37 | T1 | T1 vs C | O_Member | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Member events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 9 ✓ “In Table A.2 we report the result of a placebo test.” |
| E38 | T1 | T1 vs C | O_Public | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | ai_vs_no_ai |  | Table A.2 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Public events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04 | p. 9 ✓ “In Table A.2 we report the result of a placebo test.” |
| E39 | T1 | T1 vs C | O_Release | full sample | daily event study | ai_vs_no_ai |  | Figure 1 | In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for full sample, at daily event study | p. 7 ✓ “The results are presented in Figure 1 showing a statistically significant drop in release likelihood in the two first business days after the ChatGPT ban was initiated.” |
| E40 | T2 | T2 vs C2 | O_VPN | full sample | daily event study | ai_vs_no_ai |  | Figure 2 | In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Google queries on the topic of VPNs, for full sample, at daily event study | p. 11 ✓ “Figure 2 presents the effect of the ChatGPT ban on the number of Google queries on the topic of VPNs.” |
| E41 | T2 | T2 vs C2 | O_VPN | full sample | average ATT over the workweek | ai_vs_no_ai |  | Figure 2 | In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Google queries on the topic of VPNs, for full sample, at average ATT over the workweek | p. 11 ✓ “Additionally, the average ATT over the workweek after the ChatGPT ban and its p-value (in parentheses) are presented.” |
| E42 | T2 | T2 vs C2 | O_TorRelay | full sample | daily event study | ai_vs_no_ai |  | Figure 3 | In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on standard Tor relay users, for full sample, at daily event study | p. 11 ✓ “The results for Tor relay (top panel) and Tor bridge users (bottom panel) are presented in Figure 3.” |
| E43 | T2 | T2 vs C2 | O_TorRelay | full sample | average ATT over the workweek | ai_vs_no_ai |  | Figure 3 | In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on standard Tor relay users, for full sample, at average ATT over the workweek | p. 12 ✓ “Additionally, the average ATT over the workweek after the ChatGPT ban and its p-value (in parentheses) are presented.” |
| E44 | T2 | T2 vs C2 | O_TorBridge | full sample | daily event study | ai_vs_no_ai |  | Figure 3 | In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Tor bridge relay users, for full sample, at daily event study | p. 11 ✓ “The results for Tor relay (top panel) and Tor bridge users (bottom panel) are presented in Figure 3.” |
| E45 | T2 | T2 vs C2 | O_TorBridge | full sample | average ATT over the workweek | ai_vs_no_ai |  | Figure 3 | In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Tor bridge relay users, for full sample, at average ATT over the workweek | p. 12 ✓ “Additionally, the average ATT over the workweek after the ChatGPT ban and its p-value (in parentheses) are presented.” |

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

### E1 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (1), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 18332 | 0.115 | 0.115 | difference_in_differences |  | 0.109 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_E1 is the main estimate:* The text focuses on Release likelihood as the main outcome.

### E2 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (2), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 18332 | -0.012** | -0.012 | difference_in_differences |  | 0.005 |  |  | ** |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” | p. 8 ✓ “Considering the mean of Release in the sample of 0.024, the point translates into an approx. 50% reduction in the likelihood that a developer will have a release event recorded on GitHub in the first two business days after the ban.” |

*Why est_E2 is the main estimate:* The text explicitly leads with and interprets this exact result as the main finding for productivity.

### E3 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (3), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 18332 | -0.278 | -0.278 | difference_in_differences |  | 0.295 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_E3 is the main estimate:* Other columns of the main table are supporting.

### E4 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (4), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 18332 | -0.227 | -0.227 | difference_in_differences |  | 0.207 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_E4 is the main estimate:* Other columns of the main table are supporting.

### E5 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (5), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 14496 | 0.005 | 0.005 | difference_in_differences |  | 0.12 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_E5 is the main estimate:* Other columns of the main table are supporting.

### E6 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (6), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 14496 | -0.003 | -0.003 | difference_in_differences |  | 0.005 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_E6 is the main estimate:* Other columns of the main table are supporting.

### E7 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (7), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 14496 | 0.188 | 0.188 | difference_in_differences |  | 0.221 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_E7 is the main estimate:* Other columns of the main table are supporting.

### E8 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (8), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 14496 | 0.192 | 0.192 | difference_in_differences |  | 0.189 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.115 \| -0.012** \| -0.278 \| -0.227 \| 0.005 \| -0.003 \| 0.188 \| 0.192 \|” |  |

*Why est_E8 is the main estimate:* Other columns of the main table are supporting.

### E9 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (1), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 31983 | 0.048 | 0.048 | difference_in_differences |  | 0.09 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E9 is the main estimate:* Alternative time horizon in Panel B.

### E10 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (2), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 31983 | -0.003 | -0.003 | difference_in_differences |  | 0.004 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E10 is the main estimate:* Alternative time horizon in Panel B.

### E11 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (3), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 31983 | 0.135 | 0.135 | difference_in_differences |  | 0.223 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E11 is the main estimate:* Alternative time horizon in Panel B.

### E12 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users with Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (4), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 31983 | 0.073 | 0.073 | difference_in_differences |  | 0.163 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E12 is the main estimate:* Alternative time horizon in Panel B.

### E13 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (5), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 25368 | 0.003 | 0.003 | difference_in_differences |  | 0.101 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E13 is the main estimate:* Alternative time horizon in Panel B.

### E14 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (6), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 25368 | 0.000 | 0.0 | difference_in_differences |  | 0.004 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E14 is the main estimate:* Alternative time horizon in Panel B.

### E15 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (7), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 25368 | 0.067 | 0.067 | difference_in_differences |  | 0.175 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E15 is the main estimate:* Alternative time horizon in Panel B.

### E16 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Users w/o Affiliation, at Pre 27/28/29.03 - Post 05/06/11.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (8), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 25368 | 0.058 | 0.058 | difference_in_differences |  | 0.142 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.048 \| -0.003 \| 0.135 \| 0.073 \| 0.003 \| 0.000 \| 0.067 \| 0.058 \|” |  |

*Why est_E16 is the main estimate:* Alternative time horizon in Panel B.

### E17 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (1), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 10192 | 0.068 | 0.068 | difference_in_differences |  | 0.144 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E17 is the main estimate:* Subsample heterogeneity analysis.

### E18 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (2), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 10192 | -0.015** | -0.015 | difference_in_differences |  | 0.007 |  |  | ** |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E18 is the main estimate:* Subsample heterogeneity analysis.

### E19 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (3), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 10192 | -0.131 | -0.131 | difference_in_differences |  | 0.461 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E19 is the main estimate:* Subsample heterogeneity analysis.

### E20 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Profile created prior 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (4), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 10192 | -0.082 | -0.082 | difference_in_differences |  | 0.293 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E20 is the main estimate:* Subsample heterogeneity analysis.

### E21 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (5), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 8728 | 0.157 | 0.157 | difference_in_differences |  | 0.16 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E21 is the main estimate:* Subsample heterogeneity analysis.

### E22 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (6), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 8728 | -0.008 | -0.008 | difference_in_differences |  | 0.006 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E22 is the main estimate:* Subsample heterogeneity analysis.

### E23 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (7), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 8728 | -0.457 | -0.457 | difference_in_differences |  | 0.326 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E23 is the main estimate:* Subsample heterogeneity analysis.

### E24 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for Profile created after 2016, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (8), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 8728 | -0.404 | -0.404 | difference_in_differences |  | 0.273 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.068 \| -0.015** \| -0.131 \| -0.082 \| 0.157 \| -0.008 \| -0.457 \| -0.404 \|” |  |

*Why est_E24 is the main estimate:* Subsample heterogeneity analysis.

### E25 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (1), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9532 | 0.092 | 0.092 | difference_in_differences |  | 0.158 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E25 is the main estimate:* Subsample heterogeneity analysis.

### E26 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (2), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9532 | -0.011** | -0.011 | difference_in_differences |  | 0.005 |  |  | ** |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E26 is the main estimate:* Subsample heterogeneity analysis.

### E27 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (3), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9532 | -0.879* | -0.879 | difference_in_differences |  | 0.461 |  |  | * |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E27 is the main estimate:* Subsample heterogeneity analysis.

### E28 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for GitHub Followers <= 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (4), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9532 | -0.601* | -0.601 | difference_in_differences |  | 0.322 |  |  | * |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E28 is the main estimate:* Subsample heterogeneity analysis.

### E29 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on GitHub events, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (5), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9388 | 0.131 | 0.131 | difference_in_differences |  | 0.143 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E29 is the main estimate:* Subsample heterogeneity analysis.

### E30 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (6), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9388 | -0.011 | -0.011 | difference_in_differences |  | 0.008 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E30 is the main estimate:* Subsample heterogeneity analysis.

### E31 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Aggregate Output, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (7), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9388 | 0.359 | 0.359 | difference_in_differences |  | 0.321 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E31 is the main estimate:* Subsample heterogeneity analysis.

### E32 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Push and Pull events, for GitHub Followers > 15, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32 | main | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (8), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 9388 | 0.158 | 0.158 | difference_in_differences |  | 0.228 |  |  |  |  | user-level | p. 9 ✓ “Treat×Post \| 0.092 \| -0.011** \| -0.879* \| -0.601* \| 0.131 \| -0.011 \| 0.359 \| 0.158 \|” |  |

*Why est_E32 is the main estimate:* Subsample heterogeneity analysis.

### E33 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Gollum events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (1), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 18332 | -0.001 | -0.001 | difference_in_differences |  | 0.002 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_E33 is the main estimate:* Placebo test for unrelated outcomes.

### E34 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Member events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (2), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 18332 | -0.001 | -0.001 | difference_in_differences |  | 0.003 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_E34 is the main estimate:* Placebo test for unrelated outcomes.

### E35 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Public events, for Users with Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (3), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 18332 | -0.000 | 0.0 | difference_in_differences |  | 0.003 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_E35 is the main estimate:* Placebo test for unrelated outcomes.

### E36 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Gollum events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (4), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 14496 | -0.001 | -0.001 | difference_in_differences |  | 0.002 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_E36 is the main estimate:* Placebo test for unrelated outcomes.

### E37 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Member events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (5), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 14496 | 0.000 | 0.0 | difference_in_differences |  | 0.004 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_E37 is the main estimate:* Placebo test for unrelated outcomes.

### E38 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Public events, for Users w/o Affiliation, at Pre 27/28.03 - Post 03/04.04

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38 | main | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (6), row Treat×Post | Difference-in-differences with user fixed effects |  |  |  |  |  |  | 14496 | -0.001 | -0.001 | difference_in_differences |  | 0.004 |  |  |  |  | user-level | p. 16 ✓ “Treat×Post \| -0.001 \| -0.001 \| -0.000 \| -0.001 \| 0.000 \| -0.001 \|” |  |

*Why est_E38 is the main estimate:* Placebo test for unrelated outcomes.

### E39 — In GitHub Developer Output, Italy Pre-Ban versus Italy Post-Ban (Reference) on Release likelihood, for full sample, at daily event study

*No estimate mapped.*

### E40 — In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Google queries on the topic of VPNs, for full sample, at daily event study

*No estimate mapped.*

### E41 — In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Google queries on the topic of VPNs, for full sample, at average ATT over the workweek

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41 | main | text | Interactive fixed effects model (generalized synthetic control) |  |  |  |  |  |  |  | 20.6 | 20.6 | other | percentage points |  |  |  |  |  |  | p. 11 ✓ “On average, the share of queries on VPNs was 20.6 percentage points higher in Italy over the workweek.” |  |

*Why est_E41 is the main estimate:* The text states this as the main ATT estimate for VPN queries over the workweek.

### E42 — In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on standard Tor relay users, for full sample, at daily event study

*No estimate mapped.*

### E43 — In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on standard Tor relay users, for full sample, at average ATT over the workweek

*No estimate mapped.*

### E44 — In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Tor bridge relay users, for full sample, at daily event study

*No estimate mapped.*

### E45 — In Adaptation to ChatGPT Ban, Italy Pre-Ban versus Italy Post-Ban (Reference) on Tor bridge relay users, for full sample, at average ATT over the workweek

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45 | main | text | Interactive fixed effects model (generalized synthetic control) |  |  |  |  |  |  |  | 9.4 | 9.4 | other | percentage points |  |  |  |  |  |  | p. 12 ✓ “for the entire workweek, with an increase in user numbers–on average–of about 9.4 percentage points” |  |

*Why est_E45 is the main estimate:* The text states this as the main ATT estimate for Tor bridge users over the workweek.

### Estimands without a number

- E39: Figure 1 provides a daily event study plot but no point estimates are printed.
- E40: Figure 2 provides a daily event study plot but no explicit values for each day are printed in the figure.
- E42: Figure 3 provides a daily event study plot but no point estimates are printed.
- E43: The text mentions a minor increase but prints no exact number for the average ATT of standard Tor relay users.
- E44: Figure 3 provides a daily event study plot but no explicit values for each day are printed in the figure.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Row 'Post': Time trend (Post-period effect) across all users
- Table 2, Row 'Post': Time trend (Post-period effect)
- Table A.2, Row 'Post': Time trend (Post-period effect) for placebo outcomes

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 13 ✓) |
| research_design | "natural_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 7 ✓) |
| experimental_design | "within_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["online_platform_data"] (p. 5 ✓) |
| period_start_year | 2023 (p. 5 ✓) |
| period_start_month | 3 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 4 |
| sample_size | 8193 (p. 16 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper uses a natural experiment (ban of ChatGPT in Italy) combined with a difference-in-differences design using neighboring countries as controls. For the purpose of the AI extraction framework, the pre-ban period in Italy is treated as the 'treatment' arm (with AI access) and the post-ban period as the 'reference' arm (no AI), capturing the effect of removing the technology." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "labor activity of software and code developers" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "The task encompasses pushing code and producing releases on GitHub. The ban on ChatGPT removed a tool developers were using for this task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Italy Post-Ban (Reference)" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 4 ✓) |
| sample_population | "GitHub users in Italy" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Italy"] (p. 5 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No ChatGPT access due to the ban" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Italy Pre-Ban" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "GitHub users in Italy" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Italy"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Unrestricted access to ChatGPT" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "searching for VPNs and using Tor" |
| task_label | "information_search" (p. 7 ✓) |
| soc_major_group | "not_applicable" (p. 2 ✗) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Measures how general internet users bypass censorship through VPNs and Tor tools." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Italy Post-Ban (Reference)" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 4 ✓) |
| sample_population | "Italian internet users" (p. 2 ✗) |
| sample_population_type | "general_population" (p. 2 ✗) |
| sample_expertise | "novice" (p. 2 ✗) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["Italy"] (p. 2 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "No ChatGPT access due to the ban" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Italy Pre-Ban" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "Italian internet users" (p. 2 ✗) |
| sample_population_type | "general_population" (p. 2 ✗) |
| sample_expertise | "novice" (p. 2 ✗) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["Italy"] (p. 2 ✗) |
| n_arm | null (p. 7 ✓) |
| arm_description | "Unrestricted access to ChatGPT" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

2 task(s), 4 arm(s), 80 result row(s) (40 reference-arm rows, 80 marked main). Quotes found: 179/189.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | GitHub events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (1), row Treat×Post |
| T1 | T1 | C | GitHub events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.115 | 0.109 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (1), row Treat×Post |
| T1 | C |  | Release likelihood | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (2), row Treat×Post |
| T1 | T1 | C | Release likelihood | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.012** | 0.005 | ** | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (2), row Treat×Post |
| T1 | C |  | Aggregate Output | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (3), row Treat×Post |
| T1 | T1 | C | Aggregate Output | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.278 | 0.295 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (3), row Treat×Post |
| T1 | C |  | Push and Pull events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (4), row Treat×Post |
| T1 | T1 | C | Push and Pull events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.227 | 0.207 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (4), row Treat×Post |
| T1 | C |  | GitHub events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (5), row Treat×Post |
| T1 | T1 | C | GitHub events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.005 | 0.12 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Events (5), row Treat×Post |
| T1 | C |  | Release likelihood | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (6), row Treat×Post |
| T1 | T1 | C | Release likelihood | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.003 | 0.005 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Release (6), row Treat×Post |
| T1 | C |  | Aggregate Output | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (7), row Treat×Post |
| T1 | T1 | C | Aggregate Output | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.188 | 0.221 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col Output (7), row Treat×Post |
| T1 | C |  | Push and Pull events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (8), row Treat×Post |
| T1 | T1 | C | Push and Pull events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.192 | 0.189 |  | Table 1, panel A: Pre 27/28.03 - Post 03/04.04, col PushPull (8), row Treat×Post |
| T1 | C |  | GitHub events | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (1), row Treat×Post |
| T1 | T1 | C | GitHub events | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | 0.048 | 0.09 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (1), row Treat×Post |
| T1 | C |  | Release likelihood | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (2), row Treat×Post |
| T1 | T1 | C | Release likelihood | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | -0.003 | 0.004 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (2), row Treat×Post |
| T1 | C |  | Aggregate Output | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (3), row Treat×Post |
| T1 | T1 | C | Aggregate Output | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | 0.135 | 0.223 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (3), row Treat×Post |
| T1 | C |  | Push and Pull events | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (4), row Treat×Post |
| T1 | T1 | C | Push and Pull events | Users with Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | 0.073 | 0.163 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (4), row Treat×Post |
| T1 | C |  | GitHub events | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (5), row Treat×Post |
| T1 | T1 | C | GitHub events | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | 0.003 | 0.101 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Events (5), row Treat×Post |
| T1 | C |  | Release likelihood | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (6), row Treat×Post |
| T1 | T1 | C | Release likelihood | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | 0.000 | 0.004 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Release (6), row Treat×Post |
| T1 | C |  | Aggregate Output | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (7), row Treat×Post |
| T1 | T1 | C | Aggregate Output | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | 0.067 | 0.175 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col Output (7), row Treat×Post |
| T1 | C |  | Push and Pull events | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | reference | ✓ |  |  |  |  |  |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (8), row Treat×Post |
| T1 | T1 | C | Push and Pull events | Users w/o Affiliation | Pre 27/28/29.03 - Post 05/06/11.04 | main | ✓ |  |  |  | 0.058 | 0.142 |  | Table 1, panel B: Pre 27/28/29.03 - Post 05/06/11.04, col PushPull (8), row Treat×Post |
| T1 | C |  | GitHub events | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (1), row Treat×Post |
| T1 | T1 | C | GitHub events | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.068 | 0.144 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (1), row Treat×Post |
| T1 | C |  | Release likelihood | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (2), row Treat×Post |
| T1 | T1 | C | Release likelihood | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.015** | 0.007 | ** | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (2), row Treat×Post |
| T1 | C |  | Aggregate Output | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (3), row Treat×Post |
| T1 | T1 | C | Aggregate Output | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.131 | 0.461 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (3), row Treat×Post |
| T1 | C |  | Push and Pull events | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (4), row Treat×Post |
| T1 | T1 | C | Push and Pull events | Profile created prior 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.082 | 0.293 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (4), row Treat×Post |
| T1 | C |  | GitHub events | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (5), row Treat×Post |
| T1 | T1 | C | GitHub events | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.157 | 0.16 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Events (5), row Treat×Post |
| T1 | C |  | Release likelihood | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (6), row Treat×Post |
| T1 | T1 | C | Release likelihood | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.008 | 0.006 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Release (6), row Treat×Post |
| T1 | C |  | Aggregate Output | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (7), row Treat×Post |
| T1 | T1 | C | Aggregate Output | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.457 | 0.326 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col Output (7), row Treat×Post |
| T1 | C |  | Push and Pull events | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (8), row Treat×Post |
| T1 | T1 | C | Push and Pull events | Profile created after 2016 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.404 | 0.273 |  | Table 2, panel Profile created prior 2016 (1-4) / Profile created after 2016 (5-8), col PushPull (8), row Treat×Post |
| T1 | C |  | GitHub events | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (1), row Treat×Post |
| T1 | T1 | C | GitHub events | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.092 | 0.158 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (1), row Treat×Post |
| T1 | C |  | Release likelihood | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (2), row Treat×Post |
| T1 | T1 | C | Release likelihood | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.011** | 0.005 | ** | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (2), row Treat×Post |
| T1 | C |  | Aggregate Output | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (3), row Treat×Post |
| T1 | T1 | C | Aggregate Output | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.879* | 0.461 | * | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (3), row Treat×Post |
| T1 | C |  | Push and Pull events | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (4), row Treat×Post |
| T1 | T1 | C | Push and Pull events | GitHub Followers <= 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.601* | 0.322 | * | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (4), row Treat×Post |
| T1 | C |  | GitHub events | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (5), row Treat×Post |
| T1 | T1 | C | GitHub events | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.131 | 0.143 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Events (5), row Treat×Post |
| T1 | C |  | Release likelihood | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (6), row Treat×Post |
| T1 | T1 | C | Release likelihood | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.011 | 0.008 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Release (6), row Treat×Post |
| T1 | C |  | Aggregate Output | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (7), row Treat×Post |
| T1 | T1 | C | Aggregate Output | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.359 | 0.321 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col Output (7), row Treat×Post |
| T1 | C |  | Push and Pull events | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (8), row Treat×Post |
| T1 | T1 | C | Push and Pull events | GitHub Followers > 15 | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.158 | 0.228 |  | Table 2, panel GitHub Followers ≤ 15 (1-4) / GitHub Followers > 15 (5-8), col PushPull (8), row Treat×Post |
| T1 | C |  | Gollum events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (1), row Treat×Post |
| T1 | T1 | C | Gollum events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.002 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (1), row Treat×Post |
| T1 | C |  | Member events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (2), row Treat×Post |
| T1 | T1 | C | Member events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.003 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (2), row Treat×Post |
| T1 | C |  | Public events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (3), row Treat×Post |
| T1 | T1 | C | Public events | Users with Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.000 | 0.003 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (3), row Treat×Post |
| T1 | C |  | Gollum events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (4), row Treat×Post |
| T1 | T1 | C | Gollum events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.002 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Gollum (4), row Treat×Post |
| T1 | C |  | Member events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (5), row Treat×Post |
| T1 | T1 | C | Member events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | 0.000 | 0.004 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Member (5), row Treat×Post |
| T1 | C |  | Public events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | reference | ✓ |  |  |  |  |  |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (6), row Treat×Post |
| T1 | T1 | C | Public events | Users w/o Affiliation | Pre 27/28.03 - Post 03/04.04 | main | ✓ |  |  |  | -0.001 | 0.004 |  | Table A.2, panel A: Pre 27/28.03 - Post 03/04.04, col Public (6), row Treat×Post |
| T2 | C2 |  | Google queries on the topic of VPNs | full sample | average ATT over the workweek | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Google queries on the topic of VPNs | full sample | average ATT over the workweek | main | ✓ |  |  |  | 20.6 |  |  | text |
| T2 | C2 |  | Tor bridge relay users | full sample | average ATT over the workweek | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | Tor bridge relay users | full sample | average ATT over the workweek | main | ✓ |  |  |  | 9.4 |  |  | text |

### Checks: 10 failing, 78 warnings

- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban by an increased use of VPN"
- **fail** `tasks[1].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban"
- **fail** `tasks[1].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban"
- **fail** `tasks[1].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban"
- **fail** `tasks[1].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 2): "Italy"
- **fail** `tasks[1].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban"
- **fail** `tasks[1].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban"
- **fail** `tasks[1].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 2): "how Italian internet users adapted to the ChatGPT ban"
- **fail** `tasks[1].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 2): "Italy"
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
