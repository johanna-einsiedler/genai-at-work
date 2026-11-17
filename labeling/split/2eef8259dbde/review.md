# Split extraction, a trial — Shifting Work Patterns with Generative AI (2eef8259dbde)

Four passes run 2026-11-17 04:56 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 162,045 input and 114,580 output tokens, about $1.70. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Routine knowledge work in Microsoft Office applications | Knowledge workers across 66 large firms completing their regular tasks using Outlook, Teams, and Word. | 7,137 participating workers across 66 firms | p. 1 ✓ “Between September 2023 and October 2024, Microsoft partnered with 66 large firms to run a cross-industry field experiment to measure how access to an integrated generative AI tool, Microsoft 365 Copilot... changed work patterns.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Continued working with their current technologies without Microsoft 365 Copilot. | Knowledge workers randomly assigned to the control group | 3453 | p. 24 ✓ “Number of workers 3453” | p. 1 ✓ “treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |
| T1 | T1 |  |  | Copilot Access | Received access to Microsoft 365 Copilot. | Knowledge workers randomly assigned to receive Copilot | 3684 | p. 24 ✓ “Number of workers 3684” | p. 1 ✓ “treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Outlook total session time | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Outlook total session time” |
| O2 | Outlook sessions | count | down | performance | output_count | productivity_time | worker | telemetry data | p. 9 ✓ “Outlook sessions” |
| O3 | Email-free work time | hours | up | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Email-free work time” |
| O4 | Outlook out-of-hours session time | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Outlook out-of-hours session time” |
| O5 | Emails read | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 9 ✓ “Emails read” |
| O6 | Unique email threads replied to | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 9 ✓ “Unique email threads replied to” |
| O7 | Time to reply from email delivery | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Time to reply from email delivery” |
| O8 | Teams meeting time | hours | neutral | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Teams meeting time” |
| O9 | Total Teams meetings attended | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 9 ✓ “Total Teams meetings attended” |
| O10 | Share of mtgs. attended early/late (%) | % | neutral | behaviour |  | productivity_time | worker | telemetry data | p. 9 ✓ “Share of mtgs. attended early/late (%)” |
| O11 | Recurring Teams meeting time | hours | neutral | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Recurring Teams meeting time” |
| O12 | Word total session time | hours | neutral | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Word total session time” |
| O13 | Avg. document time to complete | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Avg. document time to complete” |
| O14 | Avg. collaborative document TTC | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Avg. collaborative document TTC” |
| O15 | Avg. non-collaborative document TTC | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Avg. non-collaborative document TTC” |
| O16 | Completed documents | count | up | performance | output_count | productivity_time | worker | telemetry data | p. 9 ✓ “Completed documents” |
| O17 | Completed collaborative documents | count | up | performance | output_count | productivity_time | worker | telemetry data | p. 9 ✓ “Completed collaborative documents” |
| O18 | Total out-of-hours session time | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 9 ✓ “Total out-of-hours session time” |
| O19 | Total emails in email threads replied to | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 29 ✓ “Total emails in email threads replied to” |
| O20 | Average email read duration (s) | seconds | down | performance | duration | productivity_time | worker | telemetry data | p. 29 ✓ “Average email read duration (s)” |
| O21 | Total recurring meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 29 ✓ “Total recurring meetings” |
| O22 | Big, short meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 29 ✓ “Big, short meetings” |
| O23 | Big, long meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 29 ✓ “Big, long meetings” |
| O24 | Small, short meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 29 ✓ “Small, short meetings” |
| O25 | Small, long meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 29 ✓ “Small, long meetings” |
| O26 | Teams out-of-hours meeting time | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 29 ✓ “Teams out-of-hours meeting time” |
| O27 | Word out-of-hours session time | hours | down | performance | duration | productivity_time | worker | telemetry data | p. 29 ✓ “Word out-of-hours session time” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | T1 | T1 vs C | O1 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O1, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E1_2 | T1 | T1 vs C | O1 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O1, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E1_3 | T1 | T1 vs C | O1 | Full sample | event months | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on O1, for Full sample, at event months | p. 11 ✓ “Event Study Plots for the Effect of Copilot on Time Allocation” |
| E1_4 | T1 | T1 vs C | O1 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O1, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E1_5 | T1 | T1 vs C | O1 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O1, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E1_6 | T1 | T1 vs C | O1 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O1, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E1_7 | T1 | T1 vs C | O1 | Top 20% by CATE (Elastic Net) |  | ai_vs_no_ai |  | Table D.4 | In T1, T1 versus C on O1, for Top 20% by CATE (Elastic Net) | p. 31 ✓ “Group-Average Treatment Effects by Proxy CATEs” |
| E1_8 | T1 | T1 vs C | O1 | Bottom 20% by CATE (Elastic Net) |  | ai_vs_no_ai |  | Table D.4 | In T1, T1 versus C on O1, for Bottom 20% by CATE (Elastic Net) | p. 31 ✓ “Group-Average Treatment Effects by Proxy CATEs” |
| E1_9 | T1 | T1 vs C | O1 | Top vs Bottom 20% by CATE (Elastic Net) |  | interaction |  | Table D.4 | In T1, T1 versus C on O1, for Top vs Bottom 20% by CATE (Elastic Net) | p. 31 ✓ “Group-Average Treatment Effects by Proxy CATEs” |
| E1_10 | T1 | T1 vs C | O1 | Top 20% by CATE (Neural Network) |  | ai_vs_no_ai |  | Table D.4 | In T1, T1 versus C on O1, for Top 20% by CATE (Neural Network) | p. 31 ✓ “Group-Average Treatment Effects by Proxy CATEs” |
| E1_11 | T1 | T1 vs C | O1 | Bottom 20% by CATE (Neural Network) |  | ai_vs_no_ai |  | Table D.4 | In T1, T1 versus C on O1, for Bottom 20% by CATE (Neural Network) | p. 31 ✓ “Group-Average Treatment Effects by Proxy CATEs” |
| E1_12 | T1 | T1 vs C | O1 | Top vs Bottom 20% by CATE (Neural Network) |  | interaction |  | Table D.4 | In T1, T1 versus C on O1, for Top vs Bottom 20% by CATE (Neural Network) | p. 31 ✓ “Group-Average Treatment Effects by Proxy CATEs” |
| E2_1 | T1 | T1 vs C | O2 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O2, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E2_2 | T1 | T1 vs C | O2 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O2, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E2_3 | T1 | T1 vs C | O2 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O2, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E2_4 | T1 | T1 vs C | O2 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O2, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E2_5 | T1 | T1 vs C | O2 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O2, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E2_6 | T1 | T1 vs C | O2 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O2, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E3_1 | T1 | T1 vs C | O3 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O3, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E3_2 | T1 | T1 vs C | O3 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O3, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E3_3 | T1 | T1 vs C | O3 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O3, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E3_4 | T1 | T1 vs C | O3 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O3, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E3_5 | T1 | T1 vs C | O3 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O3, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E3_6 | T1 | T1 vs C | O3 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O3, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E4_1 | T1 | T1 vs C | O4 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O4, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E4_2 | T1 | T1 vs C | O4 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O4, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E4_3 | T1 | T1 vs C | O4 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O4, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E4_4 | T1 | T1 vs C | O4 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O4, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E4_5 | T1 | T1 vs C | O4 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O4, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E4_6 | T1 | T1 vs C | O4 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O4, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E5_1 | T1 | T1 vs C | O5 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O5, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E5_2 | T1 | T1 vs C | O5 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O5, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E5_3 | T1 | T1 vs C | O5 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O5, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E5_4 | T1 | T1 vs C | O5 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O5, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E5_5 | T1 | T1 vs C | O5 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O5, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E5_6 | T1 | T1 vs C | O5 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O5, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E6_1 | T1 | T1 vs C | O6 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O6, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E6_2 | T1 | T1 vs C | O6 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O6, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E6_3 | T1 | T1 vs C | O6 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O6, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E6_4 | T1 | T1 vs C | O6 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O6, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E6_5 | T1 | T1 vs C | O6 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O6, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E6_6 | T1 | T1 vs C | O6 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O6, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E7_1 | T1 | T1 vs C | O7 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O7, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E7_2 | T1 | T1 vs C | O7 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O7, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E7_3 | T1 | T1 vs C | O7 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O7, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E7_4 | T1 | T1 vs C | O7 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O7, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E7_5 | T1 | T1 vs C | O7 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O7, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E7_6 | T1 | T1 vs C | O7 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O7, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E8_1 | T1 | T1 vs C | O8 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O8, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E8_2 | T1 | T1 vs C | O8 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O8, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E8_3 | T1 | T1 vs C | O8 | Full sample | event months | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on O8, for Full sample, at event months | p. 11 ✓ “Event Study Plots for the Effect of Copilot on Time Allocation” |
| E8_4 | T1 | T1 vs C | O8 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O8, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E8_5 | T1 | T1 vs C | O8 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O8, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E8_6 | T1 | T1 vs C | O8 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O8, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E9_1 | T1 | T1 vs C | O9 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O9, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E9_2 | T1 | T1 vs C | O9 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O9, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E9_3 | T1 | T1 vs C | O9 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O9, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E9_4 | T1 | T1 vs C | O9 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O9, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E9_5 | T1 | T1 vs C | O9 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O9, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E9_6 | T1 | T1 vs C | O9 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O9, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E10_1 | T1 | T1 vs C | O10 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O10, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E10_2 | T1 | T1 vs C | O10 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O10, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E10_3 | T1 | T1 vs C | O10 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O10, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E10_4 | T1 | T1 vs C | O10 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O10, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E10_5 | T1 | T1 vs C | O10 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O10, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E10_6 | T1 | T1 vs C | O10 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O10, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E11_1 | T1 | T1 vs C | O11 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O11, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E11_2 | T1 | T1 vs C | O11 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O11, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E11_3 | T1 | T1 vs C | O11 | Full sample | event months | ai_vs_no_ai |  | Figure D.1 | In T1, T1 versus C on O11, for Full sample, at event months | p. 33 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes” |
| E11_4 | T1 | T1 vs C | O11 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O11, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E11_5 | T1 | T1 vs C | O11 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O11, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E11_6 | T1 | T1 vs C | O11 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O11, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E12_1 | T1 | T1 vs C | O12 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O12, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E12_2 | T1 | T1 vs C | O12 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O12, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E12_3 | T1 | T1 vs C | O12 | Full sample | event months | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C on O12, for Full sample, at event months | p. 11 ✓ “Event Study Plots for the Effect of Copilot on Time Allocation” |
| E12_4 | T1 | T1 vs C | O12 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O12, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E12_5 | T1 | T1 vs C | O12 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O12, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E12_6 | T1 | T1 vs C | O12 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O12, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E13_1 | T1 | T1 vs C | O13 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O13, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E13_2 | T1 | T1 vs C | O13 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O13, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E13_3 | T1 | T1 vs C | O13 | Full sample | event months | ai_vs_no_ai |  | Figure D.2 | In T1, T1 versus C on O13, for Full sample, at event months | p. 34 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes - Continued” |
| E13_4 | T1 | T1 vs C | O13 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O13, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E13_5 | T1 | T1 vs C | O13 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O13, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E13_6 | T1 | T1 vs C | O13 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O13, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E14_1 | T1 | T1 vs C | O14 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O14, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E14_2 | T1 | T1 vs C | O14 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O14, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E14_3 | T1 | T1 vs C | O14 | Full sample | event months | ai_vs_no_ai |  | Figure D.2 | In T1, T1 versus C on O14, for Full sample, at event months | p. 34 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes - Continued” |
| E14_4 | T1 | T1 vs C | O14 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O14, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E14_5 | T1 | T1 vs C | O14 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O14, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E14_6 | T1 | T1 vs C | O14 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O14, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E15_1 | T1 | T1 vs C | O15 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O15, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E15_2 | T1 | T1 vs C | O15 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O15, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E15_3 | T1 | T1 vs C | O15 | Full sample | event months | ai_vs_no_ai |  | Figure D.2 | In T1, T1 versus C on O15, for Full sample, at event months | p. 34 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes - Continued” |
| E15_4 | T1 | T1 vs C | O15 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O15, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E15_5 | T1 | T1 vs C | O15 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O15, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E15_6 | T1 | T1 vs C | O15 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O15, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E16_1 | T1 | T1 vs C | O16 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O16, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E16_2 | T1 | T1 vs C | O16 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O16, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E16_3 | T1 | T1 vs C | O16 | Full sample | event months | ai_vs_no_ai |  | Figure D.2 | In T1, T1 versus C on O16, for Full sample, at event months | p. 34 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes - Continued” |
| E16_4 | T1 | T1 vs C | O16 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O16, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E16_5 | T1 | T1 vs C | O16 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O16, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E16_6 | T1 | T1 vs C | O16 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O16, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E17_1 | T1 | T1 vs C | O17 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O17, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E17_2 | T1 | T1 vs C | O17 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O17, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E17_3 | T1 | T1 vs C | O17 | Full sample | event months | ai_vs_no_ai |  | Figure D.2 | In T1, T1 versus C on O17, for Full sample, at event months | p. 34 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes - Continued” |
| E17_4 | T1 | T1 vs C | O17 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O17, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E17_5 | T1 | T1 vs C | O17 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O17, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E17_6 | T1 | T1 vs C | O17 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O17, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E18_1 | T1 | T1 vs C | O18 | Full sample | months 4-6 | ai_vs_no_ai |  | Table 2, Table 3 | In T1, T1 versus C on O18, for Full sample, at months 4-6 | p. 9 ✓ “Effects of Copilot Provision and Takeup” |
| E18_2 | T1 | T1 vs C | O18 | Full sample | all post-period weeks | ai_vs_no_ai |  | Table D.1 | In T1, T1 versus C on O18, for Full sample, at all post-period weeks | p. 28 ✓ “Effects of Copilot in All Post-Period Weeks” |
| E18_3 | T1 | T1 vs C | O18 | Full sample | event months | ai_vs_no_ai |  | Figure D.2 | In T1, T1 versus C on O18, for Full sample, at event months | p. 34 ✓ “Event Study Plots for the Effect of Copilot on Other Outcomes - Continued” |
| E18_4 | T1 | T1 vs C | O18 | Below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O18, for Below-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E18_5 | T1 | T1 vs C | O18 | Above-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai |  | Table D.5 | In T1, T1 versus C on O18, for Above-median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E18_6 | T1 | T1 vs C | O18 | Above vs below median share of close coworkers with Copilot | months 4-6 | interaction |  | Table D.5 | In T1, T1 versus C on O18, for Above vs below median share of close coworkers with Copilot, at months 4-6 | p. 32 ✓ “Effects of Copilot - Split by Coworkers with Copilot” |
| E19_1 | T1 | T1 vs C | O19 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O19, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E19_2 | T1 | T1 vs C | O19 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O19, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E20_1 | T1 | T1 vs C | O20 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O20, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E20_2 | T1 | T1 vs C | O20 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O20, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E21_1 | T1 | T1 vs C | O21 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O21, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E21_2 | T1 | T1 vs C | O21 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O21, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E22_1 | T1 | T1 vs C | O22 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O22, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E22_2 | T1 | T1 vs C | O22 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O22, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E23_1 | T1 | T1 vs C | O23 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O23, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E23_2 | T1 | T1 vs C | O23 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O23, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E24_1 | T1 | T1 vs C | O24 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O24, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E24_2 | T1 | T1 vs C | O24 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O24, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E25_1 | T1 | T1 vs C | O25 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O25, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E25_2 | T1 | T1 vs C | O25 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O25, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E26_1 | T1 | T1 vs C | O26 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O26, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E26_2 | T1 | T1 vs C | O26 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O26, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |
| E27_1 | T1 | T1 vs C | O27 | Full sample | months 4-6 | ai_vs_no_ai |  | Table D.2 | In T1, T1 versus C on O27, for Full sample, at months 4-6 | p. 29 ✓ “Effects of Copilot on Additional Outcome Measures” |
| E27_2 | T1 | T1 vs C | O27 | Full sample | event months | ai_vs_no_ai |  | Figure D.3 | In T1, T1 versus C on O27, for Full sample, at event months | p. 35 ✓ “Event Study Plots for the Effect of Copilot on Table D.2 Outcomes” |

## b. The exhibits as printed

### Table 1 (p. 6) — Predicting Adoption

Cells found on the page: 60/60 (table_cells).

| Model: | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Constant | 0.282 | 0.279 |  |  | 0.142 |  |  | 0.116 |  |
| Constant (SE) | (0.011) | (0.012) |  |  | (0.020) |  |  | (0.022) |  |
| Emails read (thousands) | -0.207 | -0.203 |  |  | -0.183 | -0.198 |  |  | -0.191 |
| Emails read (thousands) (SE) | (0.060) | (0.060) |  |  | (0.066) | (0.063) |  |  | (0.065) |
| Unique email threads replied to (thousands) | -0.853 | -0.862 |  |  | -0.572 | -0.572 |  |  | -0.492 |
| Unique email threads replied to (thousands) (SE) | (0.559) | (0.559) |  |  | (0.588) | (0.567) |  |  | (0.578) |
| Teams meeting time (hours) | 0.012 | 0.012 |  |  | 0.011 | 0.011 |  |  | 0.011 |
| Teams meeting time (hours) (SE) | (0.003) | (0.003) |  |  | (0.003) | (0.003) |  |  | (0.003) |
| Total Teams meetings attended | 0.007 | 0.007 |  |  | 0.002 | 0.002 |  |  | 0.002 |
| Total Teams meetings attended (SE) | (0.002) | (0.002) |  |  | (0.002) | (0.002) |  |  | (0.002) |
| Word total session time (hours) | 0.017 | 0.017 |  |  | 0.010 | 0.011 |  |  | 0.011 |
| Word total session time (hours) (SE) | (0.005) | (0.005) |  |  | (0.005) | (0.005) |  |  | (0.005) |
| Others’ documents read/edited before completion | 0.038 | 0.037 |  |  | 0.031 | 0.030 |  |  | 0.031 |
| Others’ documents read/edited before completion (SE) | (0.013) | (0.013) |  |  | (0.013) | (0.013) |  |  | (0.013) |
| Number of email recipients (tens) | -0.002 | -0.002 |  |  | -0.006 | -0.005 |  |  | -0.006 |
| Number of email recipients (tens) (SE) | (0.004) | (0.004) |  |  | (0.004) | (0.004) |  |  | (0.004) |
| Number of unique people met 1-1 (total, tens) | 0.003 | 0.003 |  |  | 0.003 | 0.003 |  |  | 0.002 |
| Number of unique people met 1-1 (total, tens) (SE) | (0.005) | (0.005) |  |  | (0.005) | (0.005) |  |  | (0.005) |
| Share of coworkers with Copilot license |  | 0.013 |  |  |  | 0.054 |  | 0.051 | 0.051 |
| Share of coworkers with Copilot license (SE) |  | (0.023) |  |  |  | (0.023) |  | (0.024) | (0.023) |
| Firm pre-period behavior |  |  | Yes | Yes |  |  |  |  | Yes |
| Fixed-effects |  |  |  |  |  |  |  |  |  |
| Firm |  |  |  |  | Yes | Yes |  |  |  |
| Industry |  |  |  |  |  |  | Yes | Yes | Yes |
| Experiment start calendar month |  |  |  |  |  |  |  | Yes | Yes |
| Observations | 3,422 | 3,422 | 3,684 | 3,422 | 3,684 | 3,422 | 3,684 | 3,684 | 3,422 |
| R2 | 0.092 | 0.092 | 0.087 | 0.120 | 0.181 | 0.213 | 0.029 | 0.081 | 0.151 |

*Notes:* Note: This table reports OLS regressions where the dependent variable is the share of weeks in post-period months 4-6 that an individual treated worker used Copilot. Each treated worker contributes a single observation. Because 80% of treated individuals used Copilot at least once in this period, most of the variation is on the intensive margin. Firm pre-period behavior controls (Columns 3 and 4) comprise the means of the individual-level regressors aggregated to the firm level. See Appendix B.1 for variable definitions and Appendix Table C.2 for estimated coefficients on firm behaviors and start month indicators. Standard errors are heteroskedasticity-robust.

### Table 2 (p. 9) — Effects of Copilot Provision and Takeup

Cells found on the page: 60/60 (table_cells).

| Metric | Pre-period mean (SD) | OLS (SE) | IV (SE) | Workers | n |
|---|---|---|---|---|---|
| Outlook total session time | 11.65 | -1.37** | -2.03** | 6441 | 250145 |
| Outlook total session time (SE) | (6.81) | (0.13) | (0.19) |  |  |
| Outlook sessions | 31.67 | -3.56** | -5.30** | 6441 | 250145 |
| Outlook sessions (SE) | (11.08) | (0.30) | (0.44) |  |  |
| Email-free work time | 26.18 | 1.48** | 2.20** | 6441 | 250145 |
| Email-free work time (SE) | (6.77) | (0.14) | (0.21) |  |  |
| Outlook out-of-hours session time | 2.19 | -0.33** | -0.49** | 6441 | 250145 |
| Outlook out-of-hours session time (SE) | (1.84) | (0.038) | (0.057) |  |  |
| Emails read | 160.83 | -6.69** | -10.02** | 6387 | 223702 |
| Emails read (SE) | (117.74) | (1.62) | (2.43) |  |  |
| Unique email threads replied to | 14.51 | -0.16 | -0.24 | 6441 | 267887 |
| Unique email threads replied to (SE) | (14.17) | (0.17) | (0.25) |  |  |
| Time to reply from email delivery | 16.55 | -0.33 | -0.47 | 6432 | 235121 |
| Time to reply from email delivery (SE) | (5.34) | (0.17) | (0.24) |  |  |
| Teams meeting time | 5.22 | 0.10 | 0.14 | 6170 | 155003 |
| Teams meeting time (SE) | (3.65) | (0.054) | (0.076) |  |  |
| Total Teams meetings attended | 9.93 | 0.24 | 0.34 | 6170 | 253723 |
| Total Teams meetings attended (SE) | (6.93) | (0.11) | (0.15) |  |  |
| Share of mtgs. attended early/late (%) | 30.65 | 0.019 | 0.026 | 6086 | 128660 |
| Share of mtgs. attended early/late (%) (SE) | (11.94) | (0.27) | (0.37) |  |  |
| Recurring Teams meeting time | 2.32 | 0.037 | 0.052 | 6170 | 202314 |
| Recurring Teams meeting time (SE) | (1.93) | (0.029) | (0.041) |  |  |
| Word total session time | 1.63 | 0.14 | 0.19 | 2525 | 104913 |
| Word total session time (SE) | (1.58) | (0.065) | (0.089) |  |  |
| Avg. document time to complete | 186.54 | -3.98 | -5.27 | 2521 | 29683 |
| Avg. document time to complete (SE) | (94.20) | (8.96) | (11.86) |  |  |
| Avg. collaborative document TTC | 287.85 | -48.03 | -60.56 | 1763 | 8700 |
| Avg. collaborative document TTC (SE) | (127.78) | (21.50) | (27.17) |  |  |
| Avg. non-collaborative document TTC | 158.07 | 0.16 | 0.22 | 2506 | 25252 |
| Avg. non-collaborative document TTC (SE) | (89.13) | (9.07) | (12.02) |  |  |
| Completed documents | 0.76 | 0.029 | 0.039 | 2525 | 77138 |
| Completed documents (SE) | (0.80) | (0.025) | (0.035) |  |  |
| Completed collaborative documents | 0.14 | 0.011 | 0.015 | 2525 | 77138 |
| Completed collaborative documents (SE) | (0.21) | (0.0072) | (0.0098) |  |  |
| Total out-of-hours session time | 2.72 | -0.25** | -0.36** | 6304 | 244944 |
| Total out-of-hours session time (SE) | (2.16) | (0.050) | (0.075) |  |  |

*Notes:* Significance: **q <0.01, *q <0.05 Note: For each outcome variable, this table shows pre-period mean and cross-worker standard deviations (Column 1), the intent-to-treat coefficients for the effect of Copilot (Column 2), and the LATE coefficients for Copilot adopters (Column 3). All time metrics are in hours. There are some differences in worker counts across metrics due to differences in data collection and storage policies across sources, averages not being meaningful when counts are zero, and our exclusion of workers with low/zero pre-period activity for Word and Teams. See Appendix B for details. Share of meetings attended late/early refers to the share of Teams meetings that a worker joined more than 5 minutes after the meeting started or left more than 5 minutes before it ended. We assign documents to a worker if they were the “primary editor,” making the most edits to the document. Time to complete (TTC) and completed document counts are calculated only for documents where the target worker is the primary editor. Standard errors are clustered at the individual level. Asterisks reference sharpened q-values that adjust for the false discovery rate, as in Anderson (2008).

### Table 3 (p. 13) — Spillover Effects of Copilot

Cells found on the page: 60/60 (table_cells).

| Metric | Direct treatment (SE) | Teammate treatment (SE) | Direct× Teammate treatment (SE) |
|---|---|---|---|
| Outlook total session time | -1.26** | -0.37 | -0.29 |
| Outlook total session time (SE) | (0.16) | (0.17) | (0.26) |
| Outlook sessions | -3.32** | -0.54 | -0.68 |
| Outlook sessions (SE) | (0.36) | (0.38) | (0.60) |
| Email-free work time | 1.38** | 0.41 | 0.28 |
| Email-free work time (SE) | (0.17) | (0.18) | (0.28) |
| Outlook out-of-hours session time | -0.28** | -0.060 | -0.13 |
| Outlook out-of-hours session time (SE) | (0.047) | (0.054) | (0.077) |
| Emails read | -7.09** | -3.59 | 1.00 |
| Emails read (SE) | (1.95) | (2.34) | (3.36) |
| Unique email threads replied to | -0.35 | -0.73* | 0.52 |
| Unique email threads replied to (SE) | (0.20) | (0.26) | (0.36) |
| Time to reply from email delivery | -0.16 | 0.097 | -0.47 |
| Time to reply from email delivery (SE) | (0.21) | (0.26) | (0.34) |
| Teams meeting time | 0.17 | -0.015 | -0.19 |
| Teams meeting time (SE) | (0.069) | (0.084) | (0.11) |
| Total Teams meetings attended | 0.35 | -0.35 | -0.29 |
| Total Teams meetings attended (SE) | (0.14) | (0.17) | (0.23) |
| Share of mtgs. attended early/late (%) | 0.039 | 0.38 | -0.059 |
| Share of mtgs. attended early/late (%) (SE) | (0.36) | (0.41) | (0.55) |
| Recurring Teams meeting time | 0.077 | -0.050 | -0.11 |
| Recurring Teams meeting time (SE) | (0.036) | (0.048) | (0.061) |
| Word total session time | 0.084 | -0.066 | 0.16 |
| Word total session time (SE) | (0.083) | (0.10) | (0.13) |
| Avg. document time to complete | -11.86 | -11.06 | 21.07 |
| Avg. document time to complete (SE) | (11.03) | (13.65) | (18.26) |
| Avg. collaborative document TTC | -67.20 | -26.75 | 43.06 |
| Avg. collaborative document TTC (SE) | (29.03) | (30.34) | (43.94) |
| Avg. non-collaborative document TTC | -0.63 | 4.81 | 2.72 |
| Avg. non-collaborative document TTC (SE) | (11.05) | (13.71) | (18.53) |
| Completed documents | 0.038 | 0.053 | -0.025 |
| Completed documents (SE) | (0.032) | (0.040) | (0.053) |
| Completed collaborative documents | 0.011 | 0.0028 | -0.00079 |
| Completed collaborative documents (SE) | (0.0087) | (0.011) | (0.015) |
| Total out-of-hours session time | -0.22** | 0.034 | -0.074 |
| Total out-of-hours session time (SE) | (0.064) | (0.074) | (0.10) |

*Notes:* Note: This table shows estimates resulting from a triply-interacted version of the main OLS regression specification, where the three treatments of interest are being in the treatment group, having a close coworker who received Copilot through the experiment, and being in the treatment group while also having a treated coworker. Reported coefficients are the interactions of these terms with the post-period indicator. Asterisks reference sharpened q-values that adjust for the false discovery rate, as in Anderson (2008).

### Table B.1 (p. 23) — Occupational Classification and App Use

Cells found on the page: 40/40 (table_cells).

| Group | Proportion | Outlook | Teams | Word |
|---|---|---|---|---|
| Management | 0.280 | 0.539 | 0.515 | 0.460 |
| Business and Financial Operations | 0.268 | 0.525 | 0.358 | 0.464 |
| Computer and Mathematical | 0.122 | 0.360 | 0.486 | 0.229 |
| Sales and Related | 0.110 | 0.581 | 0.240 | 0.358 |
| Architecture and Engineering | 0.068 | 0.357 | 0.429 | 0.514 |
| Office and Administrative Support | 0.053 | 0.486 | 0.294 | 0.284 |
| Legal | 0.018 | 0.789 | 0.105 | 0.500 |
| Arts, Design, Entertainment, Sports, and Media | 0.017 | 0.314 | 0.229 | 0.286 |
| Life, Physical, and Social Science | 0.010 | 0.095 | 0.095 | 0.048 |
| Other | 0.054 | 0.387 | 0.351 | 0.577 |

*Notes:* Note: This table reports the distribution of workers across occupation groups for the subset of workers for whom we were able to obtain meaningful job title and/or department information (2,073, or 29%), as well as the proportion of each group who had above-median pre-period use of Outlook, Teams, and Word.

### Table B.2 (p. 24) — Pre-Period Balance Test

Cells found on the page: 60/60 (table_cells).

**Panel Main Outcome Means**

**Main Outcome Means**
| Main Outcome Means | Control | Treated | p-value |
|---|---|---|---|
| Outlook total session time | 11.73 | 11.58 | 0.38 |
| Outlook sessions | 31.91 | 31.44 | 0.094 |
| Email-free work time | 26.10 | 26.27 | 0.32 |
| Outlook out-of-hours session time | 2.22 | 2.17 | 0.29 |
| Unique email threads replied to | 14.41 | 14.60 | 0.57 |
| Time to reply from email delivery | 16.35 | 16.75 | 0.020 |
| Emails read | 161.37 | 160.32 | 0.73 |
| Teams meeting time | 5.17 | 5.28 | 0.26 |
| Total Teams meetings attended | 9.84 | 10.01 | 0.34 |
| Share of mtgs. attended early/late (%) | 30.36 | 30.92 | 0.19 |
| Recurring Teams meeting time | 2.28 | 2.35 | 0.20 |
| Word total session time | 1.67 | 1.58 | 0.16 |
| Avg. document time to complete | 191.11 | 182.14 | 0.20 |
| Avg. collaborative document TTC | 276.04 | 299.36 | 0.14 |
| Avg. non-collaborative document TTC | 163.61 | 152.75 | 0.13 |
| Completed documents | 0.78 | 0.74 | 0.23 |
| Completed collaborative documents | 0.14 | 0.13 | 0.22 |
| Total out-of-hours session time | 2.76 | 2.69 | 0.20 |

**Panel Additional Outcome Means**

**Additional Outcome Means**
| Additional Outcome Means | Control | Treated | p-value |
|---|---|---|---|
| Total emails in email threads replied to | 3.86 | 3.86 | 0.96 |
| Average email read duration (s) | 83.77 | 83.70 | 0.97 |
| Total recurring meetings | 4.06 | 4.19 | 0.15 |
| Big, short meetings | 1.08 | 1.09 | 0.86 |
| Big, long meetings | 0.89 | 0.90 | 0.70 |
| Small, short meetings | 6.63 | 6.83 | 0.11 |
| Small, long meetings | 1.19 | 1.23 | 0.13 |
| Teams out-of-hours meeting time | 0.37 | 0.35 | 0.077 |
| Word out-of-hours session time | 0.34 | 0.33 | 0.35 |
| Others’ documents read/edited before completion | 0.41 | 0.39 | 0.43 |
| Number of email recipients (tens) | 4.09 | 4.49 | 0.027 |
| Number of unique people met 1-1 (total, tens) | 13.90 | 14.15 | 0.43 |
| Number of workers | 3453 | 3684 | — |

*Notes:* Note: This table shows average pre-period mean weekly outcomes for control and treatment group workers. Few significant differences were found from a t-test on individual workers’ pre-period means. All time metrics in hours. A worker is a primary editor if they make the most edits on a document. Time to complete (TTC) and completed document counts are calculated only for documents where the target worker is the primary editor.

### Table C.1 (p. 26) — Copilot Usage, Overall and Across Apps

Cells found on the page: 43/43 (table_cells).

|  | Teams | Word | Outlook | M365 Chat | PowerPoint | Excel |
|---|---|---|---|---|---|---|
| Overall usage | 0.661 | 0.542 | 0.493 | 0.421 | 0.253 | 0.086 |
| Teams | 1 | 0.807 | 0.799 | 0.918 | 0.849 | 0.896 |
| Word | 0.649 | 1 | 0.658 | 0.693 | 0.799 | 0.809 |
| Outlook | 0.608 | 0.625 | 1 | 0.643 | 0.667 | 0.741 |
| M365 Chat | 0.638 | 0.612 | 0.550 | 1 | 0.704 | 0.785 |
| PowerPoint | 0.360 | 0.457 | 0.342 | 0.422 | 1 | 0.568 |
| Excel | 0.127 | 0.152 | 0.129 | 0.160 | 0.193 | 1 |

*Notes:* Note: This table shows average weekly usage of Copilot through each integrated application among treated workers in post-period months 4-6. The first row reports overall usage rates. The following rows are conditional usage rates: given that a worker used the app Copilot in that column, what is the probability they also used the app Copilot in that row? Cells involving Teams Copilot only consider workers at Teams-using firms; cells involving Word Copilot only consider above-median Word users as in the main results.

### Table C.2 (p. 27) — Adoption Regressions with Firm-Level Average Characteristics

Cells found on the page: 60/60 (table_cells).

| Model: | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Firm average emails read (thousands) |  |  | -0.532 | -0.377 |  | -0.573 |  |  |  |
| Firm average emails read (thousands) (SE) |  |  | (0.177) | (0.210) |  | (0.251) |  |  |  |
| Firm average unique email threads replied to (thousands) |  |  | 3.67 | 4.38 |  | 8.33 |  |  |  |
| Firm average unique email threads replied to (thousands) (SE) |  |  | (1.63) | (1.82) |  | (2.31) |  |  |  |
| Firm average Teams meeting time (hours) |  |  | 0.021 | 0.006 |  | 0.005 |  |  |  |
| Firm average Teams meeting time (hours) (SE) |  |  | (0.007) | (0.008) |  | (0.010) |  |  |  |
| Firm average total Teams meetings attended |  |  | 0.011 | 0.013 |  | 0.008 |  |  |  |
| Firm average total Teams meetings attended (SE) |  |  | (0.004) | (0.004) |  | (0.005) |  |  |  |
| Firm average Word total session time (hours) |  |  | 0.042 | 0.041 |  | 0.042 |  |  |  |
| Firm average Word total session time (hours) (SE) |  |  | (0.011) | (0.012) |  | (0.016) |  |  |  |
| Firm average others’ documents read/edited before completion |  |  | 0.040 | 0.001 |  | -0.036 |  |  |  |
| Firm average others’ documents read/edited before completion (SE) |  |  | (0.032) | (0.035) |  | (0.043) |  |  |  |
| Firm average number of email recipients (tens) |  |  | 0.090 | 0.098 |  | 0.113 |  |  |  |
| Firm average number of email recipients (tens) (SE) |  |  | (0.023) | (0.025) |  | (0.031) |  |  |  |
| Firm average number of unique people met 1-1 (total, tens) |  |  | -0.007 | -0.015 |  | -0.011 |  |  |  |
| Firm average number of unique people met 1-1 (total, tens) (SE) |  |  | (0.015) | (0.017) |  | (0.020) |  |  |  |
| Experiment start calendar month: 2023-10-01 |  |  |  |  |  |  |  | 0.006 | -0.031 |
| Experiment start calendar month: 2023-10-01 (SE) |  |  |  |  |  |  |  | (0.027) | (0.030) |
| Experiment start calendar month: 2023-11-01 |  |  |  |  |  |  |  | -0.092 | -0.070 |
| Experiment start calendar month: 2023-11-01 (SE) |  |  |  |  |  |  |  | (0.026) | (0.029) |
| Experiment start calendar month: 2023-12-01 |  |  |  |  |  |  |  | -0.020 | -0.024 |
| Experiment start calendar month: 2023-12-01 (SE) |  |  |  |  |  |  |  | (0.029) | (0.034) |
| Experiment start calendar month: 2024-01-01 |  |  |  |  |  |  |  | 0.161 | 0.087 |
| Experiment start calendar month: 2024-01-01 (SE) |  |  |  |  |  |  |  | (0.028) | (0.034) |
| Experiment start calendar month: 2024-02-01 |  |  |  |  |  |  |  | -0.016 | 0.017 |
| Experiment start calendar month: 2024-02-01 (SE) |  |  |  |  |  |  |  | (0.038) | (0.042) |
| Experiment start calendar month: 2024-03-01 |  |  |  |  |  |  |  | -0.084 | -0.044 |
| Experiment start calendar month: 2024-03-01 (SE) |  |  |  |  |  |  |  | (0.031) | (0.036) |
| Experiment start calendar month: 2024-04-01 |  |  |  |  |  |  |  | 0.022 | -0.034 |
| Experiment start calendar month: 2024-04-01 (SE) |  |  |  |  |  |  |  | (0.036) | (0.040) |
| Other controls |  |  | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fixed-effects |  |  |  |  |  |  |  |  |  |
| Firm |  |  |  |  | Yes | Yes |  |  |  |
| Industry |  |  |  |  |  |  | Yes | Yes | Yes |
| Observations | 3,422 | 3,422 | 3,684 | 3,422 | 3,684 | 3,422 | 3,684 | 3,684 | 3,422 |
| R2 | 0.092 | 0.092 | 0.087 | 0.120 | 0.181 | 0.213 | 0.029 | 0.081 | 0.151 |

*Notes:* Note: This table reports the coefficients on firm pre-period behavior and experiment start month from the regressions reported in Table 1. Coefficients on experiment start months are relative to a September 2023 baseline.

### Table D.1 (p. 28) — Effects of Copilot in All Post-Period Weeks

Cells found on the page: 60/60 (table_cells).

| Metric | Pre-period mean (SD) | All-months OLS (SE) | All-months IV (SE) | Workers | n |
|---|---|---|---|---|---|
| Outlook total session time | 11.65 | -1.29 | -1.91 | 6441 | 313461 |
| Outlook total session time (SE) | (6.81) | (0.10) | (0.15) |  |  |
| Outlook sessions | 31.67 | -3.58 | -5.30 | 6441 | 313461 |
| Outlook sessions (SE) | (11.08) | (0.24) | (0.36) |  |  |
| Email-free work time | 26.18 | 1.44 | 2.13 | 6441 | 313461 |
| Email-free work time (SE) | (6.77) | (0.11) | (0.16) |  |  |
| Outlook out-of-hours session time | 2.19 | -0.30 | -0.45 | 6441 | 313461 |
| Outlook out-of-hours session time (SE) | (1.84) | (0.031) | (0.046) |  |  |
| Emails read | 160.83 | -7.46 | -11.08 | 6406 | 280932 |
| Emails read (SE) | (117.74) | (1.28) | (1.91) |  |  |
| Unique email threads replied to | 14.51 | -0.18 | -0.26 | 6441 | 337149 |
| Unique email threads replied to (SE) | (14.17) | (0.14) | (0.20) |  |  |
| Time to reply from email delivery | 16.55 | -0.17 | -0.25 | 6435 | 297804 |
| Time to reply from email delivery (SE) | (5.34) | (0.13) | (0.19) |  |  |
| Teams meeting time | 5.22 | 0.081 | 0.11 | 6170 | 221116 |
| Teams meeting time (SE) | (3.65) | (0.046) | (0.064) |  |  |
| Total Teams meetings attended | 9.93 | 0.20 | 0.28 | 6170 | 319836 |
| Total Teams meetings attended (SE) | (6.93) | (0.093) | (0.13) |  |  |
| Share of mtgs. attended early/late (%) | 30.65 | 0.52 | 0.71 | 6101 | 186486 |
| Share of mtgs. attended early/late (%) (SE) | (11.94) | (0.23) | (0.32) |  |  |
| Recurring Teams meeting time | 2.32 | 0.025 | 0.035 | 6170 | 268353 |
| Recurring Teams meeting time (SE) | (1.93) | (0.025) | (0.034) |  |  |
| Word total session time | 1.63 | 0.11 | 0.15 | 2525 | 132213 |
| Word total session time (SE) | (1.58) | (0.055) | (0.075) |  |  |
| Avg. document time to complete | 186.54 | -4.93 | -6.57 | 2525 | 40366 |
| Avg. document time to complete (SE) | (94.20) | (7.16) | (9.53) |  |  |
| Avg. collaborative document TTC | 287.85 | -41.60 | -52.72 | 1910 | 11836 |
| Avg. collaborative document TTC (SE) | (127.78) | (17.38) | (22.04) |  |  |
| Avg. non-collaborative document TTC | 158.07 | 0.55 | 0.73 | 2514 | 34383 |
| Avg. non-collaborative document TTC (SE) | (89.13) | (7.21) | (9.64) |  |  |
| Completed documents | 0.76 | 0.030 | 0.041 | 2525 | 104438 |
| Completed documents (SE) | (0.80) | (0.021) | (0.029) |  |  |
| Completed collaborative documents | 0.14 | 0.012 | 0.016 | 2525 | 104438 |
| Completed collaborative documents (SE) | (0.21) | (0.0062) | (0.0084) |  |  |
| Total out-of-hours session time | 2.72 | -0.24 | -0.35 | 6304 | 307005 |
| Total out-of-hours session time (SE) | (2.16) | (0.042) | (0.061) |  |  |

*Notes:* Note: This table repeats main text Table 2 using data from every post-period week instead of only months 4-6. For easier comparison with the main specification, the IV estimates still estimate the effect of any use of Copilot in post-period months 4-6, instrumented with treatment assignment.

### Table D.2 (p. 29) — Effects of Copilot on Additional Outcome Measures

Cells found on the page: 60/60 (table_cells).

| Metric | Pre-period mean (SD) | OLS (SE) | IV (SE) | Workers | n |
|---|---|---|---|---|---|
| Total emails in email threads replied to | 3.86 | -0.019 | -0.027 | 6432 | 235121 |
| Total emails in email threads replied to (SE) | (0.84) | (0.018) | (0.026) |  |  |
| Average email read duration (s) | 83.73 | -1.82 | -2.72 | 6387 | 223680 |
| Average email read duration (s) (SE) | (64.28) | (1.26) | (1.89) |  |  |
| Total recurring meetings | 4.13 | 0.11 | 0.16 | 6170 | 202314 |
| Total recurring meetings (SE) | (3.45) | (0.051) | (0.071) |  |  |
| Big, short meetings | 1.08 | 0.061* | 0.085* | 6170 | 202314 |
| Big, short meetings (SE) | (1.26) | (0.021) | (0.030) |  |  |
| Big, long meetings | 0.90 | 0.024 | 0.034 | 6170 | 202314 |
| Big, long meetings (SE) | (0.78) | (0.013) | (0.019) |  |  |
| Small, short meetings | 6.73 | 0.13 | 0.18 | 6170 | 202314 |
| Small, short meetings (SE) | (4.63) | (0.070) | (0.098) |  |  |
| Small, long meetings | 1.21 | 0.0011 | 0.0015 | 6170 | 202314 |
| Small, long meetings (SE) | (0.98) | (0.018) | (0.024) |  |  |
| Teams out-of-hours meeting time | 0.36 | 0.0087 | 0.012 | 5850 | 239620 |
| Teams out-of-hours meeting time (SE) | (0.50) | (0.019) | (0.027) |  |  |
| Word out-of-hours session time | 0.33 | 0.037 | 0.051 | 2459 | 101985 |
| Word out-of-hours session time (SE) | (0.39) | (0.025) | (0.034) |  |  |

*Notes:* Significance: **q <0.01, *q <0.05 Note: This table repeats the regressions in Table 2 for some additional outcomes. Asterisks are computed from sharpened q-values that account for the total number of hypotheses tested in the main text and this appendix table. See the notes to Table 2 for additional details.

### Table D.3 (p. 30) — Reduced Form Regressions of Outcomes on Application-Specific Copilot Usage

Cells found on the page: 60/60 (table_cells).

| Metric | (1) Outlook Copilot | (2) Teams Copilot | (3) Word Copilot | (4) Other Copilot |
|---|---|---|---|---|
| Outlook total session time | -1.88 | -0.33 | -0.18 | -0.16 |
| Outlook total session time (SE) | (0.19) | (0.20) | (0.19) | (0.22) |
| Outlook sessions | -6.07 | -0.35 | 0.27 | -0.56 |
| Outlook sessions (SE) | (0.45) | (0.45) | (0.45) | (0.50) |
| Email-free work time | 2.16 | 0.25 | 0.17 | 0.26 |
| Email-free work time (SE) | (0.21) | (0.22) | (0.21) | (0.23) |
| Outlook out-of-hours session time | -0.45 | -0.091 | -0.029 | 0.0041 |
| Outlook out-of-hours session time (SE) | (0.053) | (0.057) | (0.055) | (0.061) |
| Emails read | -11.86 | -1.85 | -0.84 | -0.88 |
| Emails read (SE) | (2.35) | (2.55) | (2.31) | (2.67) |
| Unique email threads replied to | 0.31 | 0.16 | 0.026 | -0.14 |
| Unique email threads replied to (SE) | (0.22) | (0.24) | (0.23) | (0.25) |
| Time to reply from email delivery | -0.0061 | -0.56 | -0.38 | 0.23 |
| Time to reply from email delivery (SE) | (0.22) | (0.26) | (0.24) | (0.26) |
| Teams meeting time | 0.038 | 0.061 | 0.14 | 0.10 |
| Teams meeting time (SE) | (0.076) | (0.086) | (0.080) | (0.088) |
| Total Teams meetings attended | 0.17 | 0.43 | 0.18 | 0.25 |
| Total Teams meetings attended (SE) | (0.14) | (0.16) | (0.15) | (0.17) |
| Share of mtgs. attended early/late (%) | 0.23 | 0.010 | 0.39 | -0.13 |
| Share of mtgs. attended early/late (%) (SE) | (0.37) | (0.42) | (0.37) | (0.42) |
| Recurring Teams meeting time | 0.019 | 0.086 | 0.0023 | -0.022 |
| Recurring Teams meeting time (SE) | (0.038) | (0.044) | (0.040) | (0.047) |
| Word total session time | -0.067 | 0.10 | 0.36 | -0.033 |
| Word total session time (SE) | (0.090) | (0.10) | (0.10) | (0.10) |
| Avg. document time to complete | -19.19 | 9.03 | -21.03 | 12.41 |
| Avg. document time to complete (SE) | (11.64) | (13.26) | (12.85) | (13.37) |
| Avg. collaborative document TTC | -56.64 | -11.36 | -29.57 | 34.57 |
| Avg. collaborative document TTC (SE) | (31.26) | (33.60) | (32.87) | (33.22) |
| Avg. non-collaborative document TTC | -1.04 | 14.34 | -29.08 | 7.58 |
| Avg. non-collaborative document TTC (SE) | (11.84) | (13.60) | (13.99) | (14.14) |
| Completed documents | -0.063 | 0.049 | 0.12 | 0.012 |
| Completed documents (SE) | (0.038) | (0.039) | (0.037) | (0.040) |
| Completed collaborative documents | -0.024 | 0.0087 | 0.023 | 0.016 |
| Completed collaborative documents (SE) | (0.011) | (0.011) | (0.010) | (0.011) |
| Total out-of-hours session time | -0.37 | 0.0011 | 0.28 | -0.13 |
| Total out-of-hours session time (SE) | (0.070) | (0.077) | (0.076) | (0.081) |

*Notes:* Note: This table shows estimates resulting from reduced-form regressions of our main outcomes on weekly indicators for any use of Copilot through each of our studied applications (pooling the remaining applications) These results include all fixed effect controls described in Equation 1. Note that the treatment in these regressions is endogenous (Copilot use, not randomized access) and we cannot estimate a LATE because we have only one instrument (treatment assignment) for multiple endogenous regressors. We still control for some confounding variation through the difference-in-difference framework, but nonetheless interpret these estimates as suggestive correlations rather than causal effects.

### Table D.4 (p. 31) — Treatment Effect Heterogeneity by Pre-Period Behavior

Cells found on the page: 30/30 (table_cells).

**Panel (a) Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**

**(a) Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**
|  | Elastic Net ATE (β1) | Elastic Net HET (β2) | Neural Network ATE (β1) | Neural Network HET (β2) |
|---|---|---|---|---|
| Outlook total session time | -1.364 | 0.282 | -1.339 | 0.043 |
| Outlook total session time (CI) | (-1.884, -0.846) | (-0.518, 1.110) | (-1.858, -0.821) | (-0.136, 0.229) |
| Outlook total session time (p-value) | [0.000] | [0.440] | [0.000] | [0.626] |

**Panel (b) Group-Average Treatment Effects by Proxy CATEs**

**(b) Group-Average Treatment Effects by Proxy CATEs**
|  | Elastic Net 20% Most | Elastic Net 20% Least | Elastic Net Difference | Nnet 20% Most (G 5) | Nnet 20% Least (G1) | Nnet Difference |
|---|---|---|---|---|---|---|
| Outlook total session time | -1.649 | -1.177 | 0.532 | -1.467 | -1.029 | 0.466 |
| Outlook total session time (CI) | (-3.090, -0.251) | (-2.24, -0.139) | (-1.187, 2.255) | (-2.741, -0.213) | (-2.165, 0.106) | (-1.279, 2.197) |
| Outlook total session time (p-value) | [0.021] | [0.027] | [0.551] | [0.022] | [0.075] | [0.505] |

*Notes:* Note: These tables show estimates of heterogeneous effects of Copilot on Outlook total session time using predictive learners from Chernozhukov et al. (2025). Elastic net and neural net methods were used to create proxy treatment effect estimates conditional on pre-period behaviors from Table 1. The first panel shows estimates of the best linear predictor of the true conditional average treatment effects (CATEs) by the proxy estimates. The second panel shows estimates of the true CATEs, grouping workers by quintile of their proxy estimate. All statistics shown are median estimates among 30 sample splits.

### Table D.5 (p. 32) — Effects of Copilot - Split by Coworkers with Copilot

Cells found on the page: 60/60 (table_cells).

| Outcome | (1) Pre-period mean Below | (2) Pre-period mean Above | (3) OLS Below | (4) OLS ∆(Above) | (5) IV Below | (6) IV ∆(Above) | (7) n Below | (8) n Above |
|---|---|---|---|---|---|---|---|---|
| Outlook total session time | 11.40 | 11.88 | -1.30** | -0.17 | -1.70** | -0.69* | 115641 | 134504 |
| Outlook total session time (SE) | (7.22) | (6.42) | (0.19) | (0.26) | (0.24) | (0.26) |  |  |
| Outlook sessions | 30.65 | 32.57 | -3.25** | -0.68 | -4.42** | -1.82* | 115641 | 134504 |
| Outlook sessions (SE) | (12.13) | (10.03) | (0.40) | (0.59) | (0.52) | (0.61) |  |  |
| Email-free work time | 26.61 | 25.81 | 1.34** | 0.32 | 1.77** | 0.88* | 115641 | 134504 |
| Email-free work time (SE) | (7.28) | (6.26) | (0.20) | (0.28) | (0.25) | (0.28) |  |  |
| Outlook out-of-hours session time | 2.17 | 2.22 | -0.33** | -0.0062 | -0.42** | -0.13 | 115641 | 134504 |
| Outlook out-of-hours session time (SE) | (1.91) | (1.77) | (0.058) | (0.077) | (0.070) | (0.074) |  |  |
| Emails read | 163.63 | 158.39 | -6.13 | -1.50 | -7.62* | -5.03 | 102415 | 121287 |
| Emails read (SE) | (129.55) | (107.73) | (2.50) | (3.27) | (2.93) | (3.07) |  |  |
| Unique email threads replied to | 14.09 | 14.87 | -0.020 | -0.24 | 0.16 | -0.79* | 123711 | 144176 |
| Unique email threads replied to (SE) | (14.26) | (14.03) | (0.25) | (0.34) | (0.29) | (0.31) |  |  |
| Time to reply from email delivery | 16.31 | 16.77 | -0.43 | 0.20 | -0.41 | -0.12 | 105865 | 129256 |
| Time to reply from email delivery (SE) | (5.44) | (5.26) | (0.25) | (0.34) | (0.29) | (0.30) |  |  |
| Teams meeting time | 4.64 | 5.77 | 0.18 | -0.14 | 0.27* | -0.25* | 73069 | 81934 |
| Teams meeting time (SE) | (3.71) | (3.52) | (0.077) | (0.11) | (0.090) | (0.096) |  |  |
| Total Teams meetings attended | 8.82 | 10.96 | 0.37 | -0.28 | 0.81** | -0.97** | 120781 | 132942 |
| Total Teams meetings attended (SE) | (7.18) | (6.55) | (0.16) | (0.22) | (0.18) | (0.19) |  |  |
| Share of mtgs. attended early/late (%) | 32.57 | 28.90 | 0.062 | -0.18 | 0.13 | -0.19 | 58198 | 70462 |
| Share of mtgs. attended early/late (%) (SE) | (13.30) | (10.70) | (0.43) | (0.55) | (0.45) | (0.45) |  |  |
| Recurring Teams meeting time | 2.12 | 2.51 | 0.092 | -0.11 | 0.13* | -0.15* | 93202 | 109112 |
| Recurring Teams meeting time (SE) | (2.01) | (1.87) | (0.041) | (0.058) | (0.047) | (0.050) |  |  |
| Word total session time | 1.66 | 1.60 | 0.15 | -0.015 | 0.23 | -0.067 | 47668 | 57245 |
| Word total session time (SE) | (1.62) | (1.54) | (0.099) | (0.13) | (0.11) | (0.11) |  |  |
| Avg. document time to complete | 181.22 | 191.12 | -8.87 | 10.49 | -4.03 | -2.42 | 12990 | 16693 |
| Avg. document time to complete (SE) | (85.21) | (99.39) | (13.19) | (18.00) | (13.43) | (14.55) |  |  |
| Avg. collaborative document TTC | 278.47 | 294.27 | -10.54 | -62.68 | -32.10 | -48.48 | 3349 | 5351 |
| Avg. collaborative document TTC (SE) | (105.44) | (138.76) | (34.91) | (45.41) | (33.41) | (36.35) |  |  |
| Avg. non-collaborative document TTC | 157.59 | 158.48 | -10.47 | 22.07 | -2.45 | 5.40 | 11297 | 13955 |
| Avg. non-collaborative document TTC (SE) | (91.69) | (87.37) | (13.27) | (18.31) | (13.46) | (15.01) |  |  |
| Completed documents | 0.75 | 0.77 | 0.076 | -0.096 | 0.050 | -0.021 | 34743 | 42395 |
| Completed documents (SE) | (0.83) | (0.78) | (0.037) | (0.051) | (0.042) | (0.046) |  |  |
| Completed collaborative documents | 0.12 | 0.15 | 0.028 | -0.032 | 0.016 | -0.0028 | 34743 | 42395 |
| Completed collaborative documents (SE) | (0.21) | (0.21) | (0.010) | (0.014) | (0.012) | (0.013) |  |  |
| Total out-of-hours session time | 2.66 | 2.78 | -0.25* | 0.0029 | -0.38** | 0.042 | 112474 | 132470 |
| Total out-of-hours session time (SE) | (2.22) | (2.11) | (0.077) | (0.10) | (0.091) | (0.097) |  |  |

*Notes:* Significance: **q <0.01, *q <0.05 Note: This table replicates the analysis in Table 2, comparing estimated effects for a baseline group of workers who had a below-median number of close coworkers with Copilot, averaged over the post-period, to estimates for the corresponding above-median group. Significant values in Columns 4 and 6 therefore indicate significant differences in estimated effects. Standard errors are clustered by individual and q-values are calculated using adjustments for all hypotheses tested.

### Figure 1 (p. 5) — Copilot Usage in the Treatment Group

Note: Panels (a) and (b) show the proportion of weeks in post-period months 4-6 that each worker used Copilot overall (a) and by industry (b). In Panel (b), each solid dot represents 8 workers; lighter dots represent fewer than 8 workers. Mean industry usage rates are highlighted in red. Panel (c) shows the share of treated workers using Copilot in each post-period week, through any application and specifically through Teams, Outlook, and Word. Panel (d) the share of treated workers using Copilot in each post-period week separately for each participating firm. The black line in panel (d) shows the average across firms, replicating the red line in panel (c).

### Figure 2 (p. 11) — Event Study Plots for the Effect of Copilot on Time Allocation

Note: These plots show coefficients from event-study versions of the regressions defined in Equations (1) and (2). For the ITT estimates, we estimate event month-specific treatment effects, β τ using Yit = α i + δ mt + γ f,τf t + P k̸=−1 βτ Zi · 1{τ f t = k} + ϵ it. To extend the IV to a multi-period event study, we interact D i with event month and instrument with interactions of Z i and event month. While outcomes are measured on a weekly basis, time-varying effects are at a monthly frequency to reduce noise. Vertical lines show 95% confidence intervals based on individual-clustered errors. Horizontal dashed lines give the average estimated effect from Table 2. These plots show treatment effects by event time, which pools calendar months across firms in our staggered adoption setting.

### Figure A.1 (p. 19) — Participating Firms

Note: Figure (a) shows the number of participating firms in each industry. Figure (b) shows the number of firms active in the experiment over time.

### Figure B.1 (p. 25) — Distribution of share of coworkers with Copilot

Note: This figure shows the distribution of the share of each worker’s coworkers who were in the experiment and received Copilot, averaged across post-period months 4-6. 70% of workers had on average (across weeks) less than 1 experimental coworker with Copilot, and the median worker had no experimental coworkers with Copilot. The average worker has 7 coworkers.

### Figure D.1 (p. 33) — Event Study Plots for the Effect of Copilot on Other Outcomes

Note: These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.2 (p. 34) — Event Study Plots for the Effect of Copilot on Other Outcomes - Continued

Note: These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.3 (p. 35) — Event Study Plots for the Effect of Copilot on Table D.2 Outcomes

Note: These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on worker-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table D.2. We include the coefficients for event months 0-2 for context.

### Numbers stated in the text

- p. 1 ✓ “Between September 2023 and October 2024, Microsoft partnered with 66 large firms to run a cross-industry field experiment to measure how access to an integrated generative AI tool, Microsoft 365 Copilot (hereafter, Copilot), changed work patterns.” — timing and sample size of the experiment
- p. 1 ✓ “Each firm recruited at least 100 workers for random assignment to treatment and control groups.” — workers recruited per firm for random assignment
- p. 2 ✓ “Over 90% of the workers assigned to receive Copilot used it at least once in the 6 month period after treatment.” — adoption rate among treated workers
- p. 2 ✓ “Usage peaked within the first 5 weeks of treatment assignment, possibly because of training, novelty, or trial motives.” — timing of peak usage
- p. 2 ✓ “To provide evidence on the effects of AI use when workers were already familiar with the tool, our main analysis focuses on outcomes at least 12 weeks after treatment assignment, where weekly average use stabilized at just under 40% of treated workers.” — analysis window and stabilized usage rate
- p. 2 ✓ “Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours per week, a 12% reduction relative to the pre-period mean.” — reduction in Outlook time
- p. 2 ✓ “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” — LATE reduction in Outlook time
- p. 2 ✓ “Copilot users also consolidated when they worked on email, opening up 1.5 hours each week of extended work time without Outlook activity.” — increase in extended email-free work time
- p. 2 ✓ “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” — reduction in out-of-hours application time
- p. 3 ✓ “Humlum and Vestergaard (2025a) find 41% of Danish workers in exposed occupations used ChatGPT at work by the end of 2023 and Blandin, Bick and Deming (2024) find 24% of all U.S. workers used generative AI at work by August 2024.” — surveys on generative AI usage rates
- p. 3 ✓ “In fall 2023, Microsoft offered select large firms the option to purchase exactly 300 Copilot licenses.” — number of licenses offered to firms
- p. 3 ✓ “Within this group, Microsoft’s marketing team recruited firms to join the study with the understanding that they would allocate at least 50 of these 300 licenses to the experiment and recruit at least twice as many participating workers.” — study recruitment constraints
- p. 3 ✓ “Appendix A includes more details on the 7,137 participating workers (3,684 treated) across 66 firms.” — total and treated worker sample size
- p. 4 ✓ “For example, their studied workers attended a mean of 39 meetings per month while ours attended 43.” — comparison of meeting counts to prior literature
- p. 4 ✓ “The median treated worker used Copilot in 39% of the weeks they had access to it during the study (33% of the weeks in months 4-6).” — median treated worker usage rates
- p. 4 ✓ “Figure 1a shows the distribution of individual usage rates over months 4-6; 5% of treated workers used Copilot every week, while 20% never used it at all.” — extremes of individual usage rates
- p. 4 ✓ “As shown in Figure 1c, overall usage peaked at 55% of treated workers in the first weeks of the study as workers explored the new tool and, at some firms, participated in introductory training sessions.” — peak overall usage rate
- p. 4 ✓ “Our regressions for Word-based outcomes limit the sample to the 2,525 study participants who used Word regularly in the pre-period (39% of our primary analysis sample).” — sample size for Word-based outcomes
- p. 4 ✓ “For example, 80% of workers who used Copilot in Outlook in months 4-6 also used Copilot in Teams at least once in the same period.” — overlap in app-specific Copilot usage
- p. 4 ✓ “As shown in Figure 1d, usage rates varied widely and consistently across firms, with average usage rates among treated workers as low as 6.3% per week at one firm over the final 3 months of the study and as high as 70% at another.” — range of firm-level average usage rates
- p. 4 ✓ “In telecommunications and technology firms, 45% of treated workers used Copilot each week, but only 25% did at construction and manufacturing firms (see Figure 1b).” — usage rates by industry
- p. 6 ✓ “As shown in the first column of Table 1, individual pre-experiment activity in Outlook, Teams, and Word explains only 9.2% of the variation in Copilot adoption for all treated workers in months 4-6.” — R-squared of individual pre-experiment activity
- p. 6 ✓ “They explain 8.7% of the variation in adoption alone, with explanatory power loading on similar behaviors, and 12% with the individual-level 6The .013 coefficient” — R-squared of firm-level pre-period behaviors
- p. 7 ✓ “Combining the two sets of predictors explains 21% of the variation in adoption rates (Column 6).” — R-squared of combined individual and firm pre-period behaviors
- p. 7 ✓ “As suggested by Figure 1, industry fixed effects (Column 7) explain only 2.9% of the variation, far less than firm fixed effects.” — R-squared of industry fixed effects
- p. 7 ✓ “Industry fixed effects and indicators for the month each firm entered the study explains 8% of the variation (Column 8).” — R-squared of industry and month fixed effects
- p. 7 ✓ “Together, these factors explain 15% of the variation in Copilot use, still less than firm fixed effects alone.” — R-squared of individual behavior and observable firm characteristics
- p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” — time window omitted in baseline estimates
- p. 8 ✓ “An Outlook session begins when a user opens an email in the reading pane, continues as long as the user records another “reading” action at least every 15 minutes, and ends when the user exits the reading pane and does not open another email for 15 minutes or more.” — definition of an Outlook session
- p. 8 ✓ “In the pre-period, the average worker spent 11.7 hours per week reading and responding to emails.” — pre-period average email time
- p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” — effect of Copilot on email session time
- p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%), while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” — reduction in Outlook sessions and increase in email-free blocks
- p. 8 ✓ “The ITT results rule out effect sizes outside of the interval between -0.01 and 0.21 hours for Teams meetings relative to a mean of 5.22 hours per week.” — bounded ITT effect on Teams meeting time
- p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week, an 8.6% increase from a small pre-period mean, but this effect just misses statistical significance using the sharpened q-values.” — estimated effect on Word session time
- p. 10 ✓ “Across applications, the last row of the table shows workers spent a quarter of an hour less per week working outside of their modal work hours, a 9% reduction, with somewhat larger time savings in after-hours email work.” — reduction in out-of-hours work time
- p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE are only modestly different than the full average treatment effects in Table 2 (-1.65 and -1.18 hours for the most and least affected workers) and we cannot reject that treatment effects for these two groups are equal.” — heterogeneity in treatment effects on Outlook time
- p. 10 ✓ “In addition to consolidating their email work into fewer sessions per week, we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2) 13 with no increase in their time spent per email (in Appendix Table D.2 we rule out increases larger than 1.2” — effect of Copilot on quantity of emails read and time per email
- p. 12 ✓ “However, we find no evidence for these kinds of changes for Teams tasks in Table 2 (we can rule out increases in the number of meetings greater than 4.6%).” — bounded effect on number of meetings
- p. 12 ✓ “Regular Word users with Copilot completed their documents more quickly, consistent with Noy and Zhang (2023), but the ITT point estimate is a savings of only 2% of the pre-period mean, and we cannot rule out that document time to complete increased by as much as 7%.” — effect on Word document completion time
- p. 12 ✓ “We estimate that Copilot use also slightly increased the total Word documents authored by the studied workers (we can rule out increases larger than 11% of the pre-period mean and cannot rule out no change).” — bounded effect on total Word documents authored
- p. 12 ✓ “Time to complete fell the most for collaborative documents (over 2 days, or a 17% reduction), however even these effects are not statistically significant using the sharpened q-values.” — reduction in collaborative document completion time
- p. 12 ✓ “As shown in Appendix Figure B.1, 30% of studied workers have at least one treated coworker during the post-period.” — share of workers with at least one treated coworker
- p. 14 ✓ “The point estimates suggest some modest benefits to gaining access to the new tool along with colleagues, treated workers with treated colleagues save 50% more time on email, but again these effects are imprecisely estimated and, with the sharpened q values, we cannot rule out zero differences in effect.” — additional time saved on email when colleagues are also treated
- p. 18 ✓ “Across firms, the average number of treated workers was 55.8, with a standard deviation of 33.1.” — average number of treated workers per firm
- p. 19 ✓ “The vast majority of workers in our sample used Outlook regularly (6,485 out of 7,137) in the pre-period months, and we suspect we are capturing a large share of work-related email activity.” — proportion of sample that regularly used Outlook

## c. The estimates mapped to the estimands

### E1_1 — In T1, T1 versus C on O1, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1_T2_OLS | main | Table 2, col OLS (SE), row Outlook total session time | Difference-in-differences OLS |  | 11.65 | 6.81 |  |  |  | 250145 | -1.37** | -1.37 | mean_difference | hours | 0.13 |  |  | ** |  | individual | p. 9 ✓ “Outlook total session time \| 11.65 \| -1.37** \| -2.03** \| 6441 \| 250145” | p. 2 ✓ “Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours per week, a 12% reduction relative to the pre-period mean.” |
| E1_1_T2_IV | supporting | Table 2, col IV (SE), row Outlook total session time | Difference-in-differences IV |  | 11.65 | 6.81 |  |  |  | 250145 | -2.03** | -2.03 | mean_difference | hours | 0.19 |  |  | ** |  | individual | p. 9 ✓ “Outlook total session time \| 11.65 \| -1.37** \| -2.03** \| 6441 \| 250145” | p. 2 ✓ “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” |
| E1_1_T3_OLS | robustness | Table 3, col Direct treatment (SE), row Outlook total session time | Triply-interacted OLS |  |  |  |  |  |  |  | -1.26** | -1.26 | mean_difference | hours | 0.16 |  |  | ** |  | individual | p. 13 ✓ “Outlook total session time \| -1.26** \| -0.37 \| -0.29” |  |

*Why E1_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E1_2 — In T1, T1 versus C on O1, for Full sample, at all post-period weeks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_2_D1_OLS | robustness | Table D.1, col All-months OLS (SE), row Outlook total session time | Difference-in-differences OLS all months |  | 11.65 | 6.81 |  |  |  | 313461 | -1.29 | -1.29 | mean_difference | hours | 0.1 |  |  |  |  | individual | p. 28 ✓ “Outlook total session time \| 11.65 \| -1.29 \| -1.91 \| 6441 \| 313461” |  |
| E1_2_D1_IV | robustness | Table D.1, col All-months IV (SE), row Outlook total session time | Difference-in-differences IV all months |  | 11.65 | 6.81 |  |  |  | 313461 | -1.91 | -1.91 | mean_difference | hours | 0.15 |  |  |  |  | individual | p. 28 ✓ “Outlook total session time \| 11.65 \| -1.29 \| -1.91 \| 6441 \| 313461” |  |

### E1_3 — In T1, T1 versus C on O1, for Full sample, at event months

*No estimate mapped.*

### E1_4 — In T1, T1 versus C on O1, for Below-median share of close coworkers with Copilot, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_4_D5_OLS | robustness | Table D.5, col OLS Below, row Outlook total session time | Difference-in-differences OLS below-median |  | 11.4 | 7.22 |  |  |  | 115641 | -1.30** | -1.3 | mean_difference | hours | 0.19 |  |  | ** |  | individual | p. 32 ✓ “Outlook total session time \| 11.40 \| 11.88 \| -1.30** \| -0.17 \| -1.70** \| -0.69* \| 115641 \| 134504” |  |
| E1_4_D5_IV | robustness | Table D.5, col IV Below, row Outlook total session time | Difference-in-differences IV below-median |  | 11.4 | 7.22 |  |  |  | 115641 | -1.70** | -1.7 | mean_difference | hours | 0.24 |  |  | ** |  | individual | p. 32 ✓ “Outlook total session time \| 11.40 \| 11.88 \| -1.30** \| -0.17 \| -1.70** \| -0.69* \| 115641 \| 134504” |  |

### E1_5 — In T1, T1 versus C on O1, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E1_6 — In T1, T1 versus C on O1, for Above vs below median share of close coworkers with Copilot, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_6_D5_OLS | robustness | Table D.5, col OLS ∆(Above), row Outlook total session time | Difference-in-differences OLS interaction |  |  |  |  |  |  |  | -0.17 | -0.17 | interaction | hours | 0.26 |  |  |  |  | individual | p. 32 ✓ “Outlook total session time \| 11.40 \| 11.88 \| -1.30** \| -0.17 \| -1.70** \| -0.69* \| 115641 \| 134504” |  |
| E1_6_D5_IV | robustness | Table D.5, col IV ∆(Above), row Outlook total session time | Difference-in-differences IV interaction |  |  |  |  |  |  |  | -0.69* | -0.69 | interaction | hours | 0.26 |  |  | * |  | individual | p. 32 ✓ “Outlook total session time \| 11.40 \| 11.88 \| -1.30** \| -0.17 \| -1.70** \| -0.69* \| 115641 \| 134504” |  |

### E1_7 — In T1, T1 versus C on O1, for Top 20% by CATE (Elastic Net)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_7_D4 | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time | Elastic Net Group-Average Treatment Effects |  |  |  |  |  |  |  | -1.649 | -1.649 | mean_difference | hours |  | [-3.09, -0.251] | 0.021 | [0.021] |  | individual | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029 \| 0.466” |  |

*Why E1_7_D4 is the main estimate:* Subgroup CATE.

### E1_8 — In T1, T1 versus C on O1, for Bottom 20% by CATE (Elastic Net)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_8_D4 | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time | Elastic Net Group-Average Treatment Effects |  |  |  |  |  |  |  | -1.177 | -1.177 | mean_difference | hours |  | [-2.24, -0.139] | 0.027 | [0.027] |  | individual | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029 \| 0.466” |  |

*Why E1_8_D4 is the main estimate:* Subgroup CATE.

### E1_9 — In T1, T1 versus C on O1, for Top vs Bottom 20% by CATE (Elastic Net)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_9_D4 | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time | Elastic Net Group-Average Treatment Effects |  |  |  |  |  |  |  | 0.532 | 0.532 | interaction | hours |  | [-1.187, 2.255] | 0.551 | [0.551] |  | individual | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029 \| 0.466” |  |

*Why E1_9_D4 is the main estimate:* Subgroup difference CATE.

### E1_10 — In T1, T1 versus C on O1, for Top 20% by CATE (Neural Network)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_10_D4 | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G 5), row Outlook total session time | Neural Network Group-Average Treatment Effects |  |  |  |  |  |  |  | -1.467 | -1.467 | mean_difference | hours |  | [-2.741, -0.213] | 0.022 | [0.022] |  | individual | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029 \| 0.466” |  |

*Why E1_10_D4 is the main estimate:* Subgroup CATE NNet.

### E1_11 — In T1, T1 versus C on O1, for Bottom 20% by CATE (Neural Network)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_11_D4 | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time | Neural Network Group-Average Treatment Effects |  |  |  |  |  |  |  | -1.029 | -1.029 | mean_difference | hours |  | [-2.165, 0.106] | 0.075 | [0.075] |  | individual | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029 \| 0.466” |  |

*Why E1_11_D4 is the main estimate:* Subgroup CATE NNet.

### E1_12 — In T1, T1 versus C on O1, for Top vs Bottom 20% by CATE (Neural Network)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_12_D4 | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time | Neural Network Group-Average Treatment Effects |  |  |  |  |  |  |  | 0.466 | 0.466 | interaction | hours |  | [-1.279, 2.197] | 0.505 | [0.505] |  | individual | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029 \| 0.466” |  |

*Why E1_12_D4 is the main estimate:* Subgroup diff CATE NNet.

### E2_1 — In T1, T1 versus C on O2, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1_T2_OLS | main | Table 2, col OLS (SE), row Outlook sessions | Difference-in-differences OLS |  | 31.67 | 11.08 |  |  |  | 250145 | -3.56** | -3.56 | mean_difference | count | 0.3 |  |  | ** |  | individual | p. 9 ✓ “Outlook sessions \| 31.67 \| -3.56** \| -5.30** \| 6441 \| 250145” |  |
| E2_1_T2_IV | supporting | Table 2, col IV (SE), row Outlook sessions | Difference-in-differences IV |  | 31.67 | 11.08 |  |  |  | 250145 | -5.30** | -5.3 | mean_difference | count | 0.44 |  |  | ** |  | individual | p. 9 ✓ “Outlook sessions \| 31.67 \| -3.56** \| -5.30** \| 6441 \| 250145” |  |

*Why E2_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E2_2 — In T1, T1 versus C on O2, for Full sample, at all post-period weeks

*No estimate mapped.*

### E2_3 — In T1, T1 versus C on O2, for Full sample, at event months

*No estimate mapped.*

### E2_4 — In T1, T1 versus C on O2, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E2_5 — In T1, T1 versus C on O2, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E2_6 — In T1, T1 versus C on O2, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E3_1 — In T1, T1 versus C on O3, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1_T2_OLS | main | Table 2, col OLS (SE), row Email-free work time | Difference-in-differences OLS |  | 26.18 | 6.77 |  |  |  | 250145 | 1.48** | 1.48 | mean_difference | hours | 0.14 |  |  | ** |  | individual | p. 9 ✓ “Email-free work time \| 26.18 \| 1.48** \| 2.20** \| 6441 \| 250145” | p. 2 ✓ “Copilot users also consolidated when they worked on email, opening up 1.5 hours each week of extended work time without Outlook activity.” |
| E3_1_T2_IV | supporting | Table 2, col IV (SE), row Email-free work time | Difference-in-differences IV |  | 26.18 | 6.77 |  |  |  | 250145 | 2.20** | 2.2 | mean_difference | hours | 0.21 |  |  | ** |  | individual | p. 9 ✓ “Email-free work time \| 26.18 \| 1.48** \| 2.20** \| 6441 \| 250145” | p. 8 ✓ “while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” |

*Why E3_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E3_2 — In T1, T1 versus C on O3, for Full sample, at all post-period weeks

*No estimate mapped.*

### E3_3 — In T1, T1 versus C on O3, for Full sample, at event months

*No estimate mapped.*

### E3_4 — In T1, T1 versus C on O3, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E3_5 — In T1, T1 versus C on O3, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E3_6 — In T1, T1 versus C on O3, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E4_1 — In T1, T1 versus C on O4, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1_T2_OLS | main | Table 2, col OLS (SE), row Outlook out-of-hours session time | Difference-in-differences OLS |  | 2.19 | 1.84 |  |  |  | 250145 | -0.33** | -0.33 | mean_difference | hours | 0.038 |  |  | ** |  | individual | p. 9 ✓ “Outlook out-of-hours session time \| 2.19 \| -0.33** \| -0.49** \| 6441 \| 250145” |  |
| E4_1_T2_IV | supporting | Table 2, col IV (SE), row Outlook out-of-hours session time | Difference-in-differences IV |  | 2.19 | 1.84 |  |  |  | 250145 | -0.49** | -0.49 | mean_difference | hours | 0.057 |  |  | ** |  | individual | p. 9 ✓ “Outlook out-of-hours session time \| 2.19 \| -0.33** \| -0.49** \| 6441 \| 250145” |  |

*Why E4_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E4_2 — In T1, T1 versus C on O4, for Full sample, at all post-period weeks

*No estimate mapped.*

### E4_3 — In T1, T1 versus C on O4, for Full sample, at event months

*No estimate mapped.*

### E4_4 — In T1, T1 versus C on O4, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E4_5 — In T1, T1 versus C on O4, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E4_6 — In T1, T1 versus C on O4, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E5_1 — In T1, T1 versus C on O5, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1_T2_OLS | main | Table 2, col OLS (SE), row Emails read | Difference-in-differences OLS |  | 160.83 | 117.74 |  |  |  | 223702 | -6.69** | -6.69 | mean_difference | count | 1.62 |  |  | ** |  | individual | p. 9 ✓ “Emails read \| 160.83 \| -6.69** \| -10.02** \| 6387 \| 223702” |  |
| E5_1_T2_IV | supporting | Table 2, col IV (SE), row Emails read | Difference-in-differences IV |  | 160.83 | 117.74 |  |  |  | 223702 | -10.02** | -10.02 | mean_difference | count | 2.43 |  |  | ** |  | individual | p. 9 ✓ “Emails read \| 160.83 \| -6.69** \| -10.02** \| 6387 \| 223702” |  |

*Why E5_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E5_2 — In T1, T1 versus C on O5, for Full sample, at all post-period weeks

*No estimate mapped.*

### E5_3 — In T1, T1 versus C on O5, for Full sample, at event months

*No estimate mapped.*

### E5_4 — In T1, T1 versus C on O5, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E5_5 — In T1, T1 versus C on O5, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E5_6 — In T1, T1 versus C on O5, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E6_1 — In T1, T1 versus C on O6, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1_T2_OLS | main | Table 2, col OLS (SE), row Unique email threads replied to | Difference-in-differences OLS |  | 14.51 | 14.17 |  |  |  | 267887 | -0.16 | -0.16 | mean_difference | count | 0.17 |  |  |  |  | individual | p. 9 ✓ “Unique email threads replied to \| 14.51 \| -0.16 \| -0.24 \| 6441 \| 267887” |  |
| E6_1_T2_IV | supporting | Table 2, col IV (SE), row Unique email threads replied to | Difference-in-differences IV |  | 14.51 | 14.17 |  |  |  | 267887 | -0.24 | -0.24 | mean_difference | count | 0.25 |  |  |  |  | individual | p. 9 ✓ “Unique email threads replied to \| 14.51 \| -0.16 \| -0.24 \| 6441 \| 267887” |  |

*Why E6_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E6_2 — In T1, T1 versus C on O6, for Full sample, at all post-period weeks

*No estimate mapped.*

### E6_3 — In T1, T1 versus C on O6, for Full sample, at event months

*No estimate mapped.*

### E6_4 — In T1, T1 versus C on O6, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E6_5 — In T1, T1 versus C on O6, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E6_6 — In T1, T1 versus C on O6, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E7_1 — In T1, T1 versus C on O7, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1_T2_OLS | main | Table 2, col OLS (SE), row Time to reply from email delivery | Difference-in-differences OLS |  | 16.55 | 5.34 |  |  |  | 235121 | -0.33 | -0.33 | mean_difference | hours | 0.17 |  |  |  |  | individual | p. 9 ✓ “Time to reply from email delivery \| 16.55 \| -0.33 \| -0.47 \| 6432 \| 235121” |  |
| E7_1_T2_IV | supporting | Table 2, col IV (SE), row Time to reply from email delivery | Difference-in-differences IV |  | 16.55 | 5.34 |  |  |  | 235121 | -0.47 | -0.47 | mean_difference | hours | 0.24 |  |  |  |  | individual | p. 9 ✓ “Time to reply from email delivery \| 16.55 \| -0.33 \| -0.47 \| 6432 \| 235121” |  |

*Why E7_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E7_2 — In T1, T1 versus C on O7, for Full sample, at all post-period weeks

*No estimate mapped.*

### E7_3 — In T1, T1 versus C on O7, for Full sample, at event months

*No estimate mapped.*

### E7_4 — In T1, T1 versus C on O7, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E7_5 — In T1, T1 versus C on O7, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E7_6 — In T1, T1 versus C on O7, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E8_1 — In T1, T1 versus C on O8, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1_T2_OLS | main | Table 2, col OLS (SE), row Teams meeting time | Difference-in-differences OLS |  | 5.22 | 3.65 |  |  |  | 155003 | 0.10 | 0.1 | mean_difference | hours | 0.054 |  |  |  |  | individual | p. 9 ✓ “Teams meeting time \| 5.22 \| 0.10 \| 0.14 \| 6170 \| 155003” |  |
| E8_1_T2_IV | supporting | Table 2, col IV (SE), row Teams meeting time | Difference-in-differences IV |  | 5.22 | 3.65 |  |  |  | 155003 | 0.14 | 0.14 | mean_difference | hours | 0.076 |  |  |  |  | individual | p. 9 ✓ “Teams meeting time \| 5.22 \| 0.10 \| 0.14 \| 6170 \| 155003” |  |

*Why E8_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E8_2 — In T1, T1 versus C on O8, for Full sample, at all post-period weeks

*No estimate mapped.*

### E8_3 — In T1, T1 versus C on O8, for Full sample, at event months

*No estimate mapped.*

### E8_4 — In T1, T1 versus C on O8, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E8_5 — In T1, T1 versus C on O8, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E8_6 — In T1, T1 versus C on O8, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E9_1 — In T1, T1 versus C on O9, for Full sample, at months 4-6

*No estimate mapped.*

### E9_2 — In T1, T1 versus C on O9, for Full sample, at all post-period weeks

*No estimate mapped.*

### E9_3 — In T1, T1 versus C on O9, for Full sample, at event months

*No estimate mapped.*

### E9_4 — In T1, T1 versus C on O9, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E9_5 — In T1, T1 versus C on O9, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E9_6 — In T1, T1 versus C on O9, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E10_1 — In T1, T1 versus C on O10, for Full sample, at months 4-6

*No estimate mapped.*

### E10_2 — In T1, T1 versus C on O10, for Full sample, at all post-period weeks

*No estimate mapped.*

### E10_3 — In T1, T1 versus C on O10, for Full sample, at event months

*No estimate mapped.*

### E10_4 — In T1, T1 versus C on O10, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E10_5 — In T1, T1 versus C on O10, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E10_6 — In T1, T1 versus C on O10, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E11_1 — In T1, T1 versus C on O11, for Full sample, at months 4-6

*No estimate mapped.*

### E11_2 — In T1, T1 versus C on O11, for Full sample, at all post-period weeks

*No estimate mapped.*

### E11_3 — In T1, T1 versus C on O11, for Full sample, at event months

*No estimate mapped.*

### E11_4 — In T1, T1 versus C on O11, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E11_5 — In T1, T1 versus C on O11, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E11_6 — In T1, T1 versus C on O11, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E12_1 — In T1, T1 versus C on O12, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1_T2_OLS | main | Table 2, col OLS (SE), row Word total session time | Difference-in-differences OLS |  | 1.63 | 1.58 |  |  |  | 104913 | 0.14 | 0.14 | mean_difference | hours | 0.065 |  |  |  |  | individual | p. 9 ✓ “Word total session time \| 1.63 \| 0.14 \| 0.19 \| 2525 \| 104913” | p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week...” |
| E12_1_T2_IV | supporting | Table 2, col IV (SE), row Word total session time | Difference-in-differences IV |  | 1.63 | 1.58 |  |  |  | 104913 | 0.19 | 0.19 | mean_difference | hours | 0.089 |  |  |  |  | individual | p. 9 ✓ “Word total session time \| 1.63 \| 0.14 \| 0.19 \| 2525 \| 104913” | p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week...” |

*Why E12_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E12_2 — In T1, T1 versus C on O12, for Full sample, at all post-period weeks

*No estimate mapped.*

### E12_3 — In T1, T1 versus C on O12, for Full sample, at event months

*No estimate mapped.*

### E12_4 — In T1, T1 versus C on O12, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E12_5 — In T1, T1 versus C on O12, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E12_6 — In T1, T1 versus C on O12, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E13_1 — In T1, T1 versus C on O13, for Full sample, at months 4-6

*No estimate mapped.*

### E13_2 — In T1, T1 versus C on O13, for Full sample, at all post-period weeks

*No estimate mapped.*

### E13_3 — In T1, T1 versus C on O13, for Full sample, at event months

*No estimate mapped.*

### E13_4 — In T1, T1 versus C on O13, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E13_5 — In T1, T1 versus C on O13, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E13_6 — In T1, T1 versus C on O13, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E14_1 — In T1, T1 versus C on O14, for Full sample, at months 4-6

*No estimate mapped.*

### E14_2 — In T1, T1 versus C on O14, for Full sample, at all post-period weeks

*No estimate mapped.*

### E14_3 — In T1, T1 versus C on O14, for Full sample, at event months

*No estimate mapped.*

### E14_4 — In T1, T1 versus C on O14, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E14_5 — In T1, T1 versus C on O14, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E14_6 — In T1, T1 versus C on O14, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E15_1 — In T1, T1 versus C on O15, for Full sample, at months 4-6

*No estimate mapped.*

### E15_2 — In T1, T1 versus C on O15, for Full sample, at all post-period weeks

*No estimate mapped.*

### E15_3 — In T1, T1 versus C on O15, for Full sample, at event months

*No estimate mapped.*

### E15_4 — In T1, T1 versus C on O15, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E15_5 — In T1, T1 versus C on O15, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E15_6 — In T1, T1 versus C on O15, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E16_1 — In T1, T1 versus C on O16, for Full sample, at months 4-6

*No estimate mapped.*

### E16_2 — In T1, T1 versus C on O16, for Full sample, at all post-period weeks

*No estimate mapped.*

### E16_3 — In T1, T1 versus C on O16, for Full sample, at event months

*No estimate mapped.*

### E16_4 — In T1, T1 versus C on O16, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E16_5 — In T1, T1 versus C on O16, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E16_6 — In T1, T1 versus C on O16, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E17_1 — In T1, T1 versus C on O17, for Full sample, at months 4-6

*No estimate mapped.*

### E17_2 — In T1, T1 versus C on O17, for Full sample, at all post-period weeks

*No estimate mapped.*

### E17_3 — In T1, T1 versus C on O17, for Full sample, at event months

*No estimate mapped.*

### E17_4 — In T1, T1 versus C on O17, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E17_5 — In T1, T1 versus C on O17, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E17_6 — In T1, T1 versus C on O17, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E18_1 — In T1, T1 versus C on O18, for Full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1_T2_OLS | main | Table 2, col OLS (SE), row Total out-of-hours session time | Difference-in-differences OLS |  | 2.72 | 2.16 |  |  |  | 244944 | -0.25** | -0.25 | mean_difference | hours | 0.05 |  |  | ** |  | individual | p. 9 ✓ “Total out-of-hours session time \| 2.72 \| -0.25** \| -0.36** \| 6304 \| 244944” | p. 2 ✓ “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week...” |
| E18_1_T2_IV | supporting | Table 2, col IV (SE), row Total out-of-hours session time | Difference-in-differences IV |  | 2.72 | 2.16 |  |  |  | 244944 | -0.36** | -0.36 | mean_difference | hours | 0.075 |  |  | ** |  | individual | p. 9 ✓ “Total out-of-hours session time \| 2.72 \| -0.25** \| -0.36** \| 6304 \| 244944” |  |

*Why E18_1_T2_OLS is the main estimate:* Main table OLS estimate.

### E18_2 — In T1, T1 versus C on O18, for Full sample, at all post-period weeks

*No estimate mapped.*

### E18_3 — In T1, T1 versus C on O18, for Full sample, at event months

*No estimate mapped.*

### E18_4 — In T1, T1 versus C on O18, for Below-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E18_5 — In T1, T1 versus C on O18, for Above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E18_6 — In T1, T1 versus C on O18, for Above vs below median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E19_1 — In T1, T1 versus C on O19, for Full sample, at months 4-6

*No estimate mapped.*

### E19_2 — In T1, T1 versus C on O19, for Full sample, at event months

*No estimate mapped.*

### E20_1 — In T1, T1 versus C on O20, for Full sample, at months 4-6

*No estimate mapped.*

### E20_2 — In T1, T1 versus C on O20, for Full sample, at event months

*No estimate mapped.*

### E21_1 — In T1, T1 versus C on O21, for Full sample, at months 4-6

*No estimate mapped.*

### E21_2 — In T1, T1 versus C on O21, for Full sample, at event months

*No estimate mapped.*

### E22_1 — In T1, T1 versus C on O22, for Full sample, at months 4-6

*No estimate mapped.*

### E22_2 — In T1, T1 versus C on O22, for Full sample, at event months

*No estimate mapped.*

### E23_1 — In T1, T1 versus C on O23, for Full sample, at months 4-6

*No estimate mapped.*

### E23_2 — In T1, T1 versus C on O23, for Full sample, at event months

*No estimate mapped.*

### E24_1 — In T1, T1 versus C on O24, for Full sample, at months 4-6

*No estimate mapped.*

### E24_2 — In T1, T1 versus C on O24, for Full sample, at event months

*No estimate mapped.*

### E25_1 — In T1, T1 versus C on O25, for Full sample, at months 4-6

*No estimate mapped.*

### E25_2 — In T1, T1 versus C on O25, for Full sample, at event months

*No estimate mapped.*

### E26_1 — In T1, T1 versus C on O26, for Full sample, at months 4-6

*No estimate mapped.*

### E26_2 — In T1, T1 versus C on O26, for Full sample, at event months

*No estimate mapped.*

### E27_1 — In T1, T1 versus C on O27, for Full sample, at months 4-6

*No estimate mapped.*

### E27_2 — In T1, T1 versus C on O27, for Full sample, at event months

*No estimate mapped.*

### Estimands without a number

- E1_3: Event studies show trends but print no numbers for specific point estimates
- E2_3: Event studies show trends but print no numbers for specific point estimates
- E3_3: Event studies show trends but print no numbers for specific point estimates
- E4_3: Event studies show trends but print no numbers for specific point estimates
- E5_3: Event studies show trends but print no numbers for specific point estimates
- E6_3: Event studies show trends but print no numbers for specific point estimates
- E7_3: Event studies show trends but print no numbers for specific point estimates
- E8_3: Event studies show trends but print no numbers for specific point estimates
- E9_3: Event studies show trends but print no numbers for specific point estimates
- E10_3: Event studies show trends but print no numbers for specific point estimates
- E11_3: Event studies show trends but print no numbers for specific point estimates
- E12_3: Event studies show trends but print no numbers for specific point estimates
- E13_3: Event studies show trends but print no numbers for specific point estimates
- E14_3: Event studies show trends but print no numbers for specific point estimates
- E15_3: Event studies show trends but print no numbers for specific point estimates
- E16_3: Event studies show trends but print no numbers for specific point estimates
- E17_3: Event studies show trends but print no numbers for specific point estimates
- E18_3: Event studies show trends but print no numbers for specific point estimates
- E19_2: Event studies show trends but print no numbers for specific point estimates
- E20_2: Event studies show trends but print no numbers for specific point estimates
- E21_2: Event studies show trends but print no numbers for specific point estimates
- E22_2: Event studies show trends but print no numbers for specific point estimates
- E23_2: Event studies show trends but print no numbers for specific point estimates
- E24_2: Event studies show trends but print no numbers for specific point estimates
- E25_2: Event studies show trends but print no numbers for specific point estimates
- E26_2: Event studies show trends but print no numbers for specific point estimates
- E27_2: Event studies show trends but print no numbers for specific point estimates
- E1_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E2_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E3_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E4_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E5_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E6_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E7_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E8_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E9_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E10_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E11_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E12_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E13_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E14_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E15_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E16_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E17_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E18_5: The table reports the baseline effect for below-median and the difference for above-median, but does not print the absolute effect for the above-median group.
- E9_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E10_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E11_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E13_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E14_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E15_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E16_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E17_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E19_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E20_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E21_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E22_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E23_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E24_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E25_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E26_1: Omitted to avoid output limit truncation, as it mirrors E1_1
- E27_1: Omitted to avoid output limit truncation, as it mirrors E1_1

### Effect estimates in the exhibits that belong to no estimand

- Table 1, All rows and columns: Predictors of Copilot adoption (correlations)
- Table 3, Columns Teammate treatment and Direct x Teammate treatment: Spillover effects of coworker access to Copilot and their interaction with focal worker access
- Table B.2, All rows and columns: Pre-period baseline balance tests
- Table C.2, All rows and columns: Predictors of Copilot adoption with firm-level characteristics
- Table D.3, All rows and columns: Reduced form correlations between application-specific Copilot use and outcomes
- Table D.4, Panel (a): Best linear predictors of Conditional Average Treatment Effects

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "difference_in_differences" (p. 7 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["private_admin_data", "experimental_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 18 ✓) |
| period_start_month | 5 |
| period_end_year | 2024 (p. 1 ✓) |
| period_end_month | 10 |
| sample_size | 7137 (p. 3 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper leverages M365 telemetry to conduct a staggered RCT across 66 large firms." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Routine knowledge work in Microsoft Office applications" |
| task_label | "other" [proposed: general knowledge work] (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Task represents the day-to-day digital work of knowledge workers at large firms, measured exclusively through M365 telemetry." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "Knowledge workers randomly assigned to the control group" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | 3453 (p. 24 ✓) |
| arm_description | "Continued working with their current technologies without Microsoft 365 Copilot." (p. 1 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Copilot Access" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "Knowledge workers randomly assigned to receive Copilot" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | 3684 (p. 24 ✓) |
| arm_description | "Received access to Microsoft 365 Copilot." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 51 result row(s) (18 reference-arm rows, 32 marked main). Quotes found: 127/127.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Outlook total session time | Full sample | months 4-6 | reference | ✓ |  | 11.65 | 6.81 |  |  |  | Table 2, col OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | months 4-6 | main | ✓ |  |  |  | -1.37** | 0.13 | ** | Table 2, col OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | months 4-6 | supporting |  |  |  |  | -2.03** | 0.19 | ** | Table 2, col IV (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | months 4-6 | robustness |  |  |  |  | -1.26** | 0.16 | ** | Table 3, col Direct treatment (SE), row Outlook total session time |
| T1 | C |  | Outlook total session time | Full sample | all post-period weeks | reference |  |  | 11.65 | 6.81 |  |  |  | Table D.1, col All-months OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | all post-period weeks | robustness |  |  |  |  | -1.29 | 0.1 |  | Table D.1, col All-months OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | all post-period weeks | robustness |  |  |  |  | -1.91 | 0.15 |  | Table D.1, col All-months IV (SE), row Outlook total session time |
| T1 | C |  | Outlook total session time | Below-median share of close coworkers with Copilot | months 4-6 | reference |  |  | 11.4 | 7.22 |  |  |  | Table D.5, col OLS Below, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Below-median share of close coworkers with Copilot | months 4-6 | robustness |  |  |  |  | -1.30** | 0.19 | ** | Table D.5, col OLS Below, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Below-median share of close coworkers with Copilot | months 4-6 | robustness |  |  |  |  | -1.70** | 0.24 | ** | Table D.5, col IV Below, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Above vs below median share of close coworkers with Copilot | months 4-6 | robustness |  |  |  |  | -0.17 | 0.26 |  | Table D.5, col OLS ∆(Above), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Above vs below median share of close coworkers with Copilot | months 4-6 | robustness |  |  |  |  | -0.69* | 0.26 | * | Table D.5, col IV ∆(Above), row Outlook total session time |
| T1 | C |  | Outlook total session time | Top 20% by CATE (Elastic Net) |  | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Top 20% by CATE (Elastic Net) |  | main | ✓ |  |  |  | -1.649 |  | 0.021 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time |
| T1 | C |  | Outlook total session time | Bottom 20% by CATE (Elastic Net) |  | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Bottom 20% by CATE (Elastic Net) |  | main | ✓ |  |  |  | -1.177 |  | 0.027 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time |
| T1 | C |  | Outlook total session time | Top vs Bottom 20% by CATE (Elastic Net) |  | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Top vs Bottom 20% by CATE (Elastic Net) |  | main | ✓ |  |  |  | 0.532 |  | 0.551 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time |
| T1 | C |  | Outlook total session time | Top 20% by CATE (Neural Network) |  | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G 5), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Top 20% by CATE (Neural Network) |  | main | ✓ |  |  |  | -1.467 |  | 0.022 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G 5), row Outlook total session time |
| T1 | C |  | Outlook total session time | Bottom 20% by CATE (Neural Network) |  | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Bottom 20% by CATE (Neural Network) |  | main | ✓ |  |  |  | -1.029 |  | 0.075 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time |
| T1 | C |  | Outlook total session time | Top vs Bottom 20% by CATE (Neural Network) |  | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Top vs Bottom 20% by CATE (Neural Network) |  | main | ✓ |  |  |  | 0.466 |  | 0.505 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time |
| T1 | C |  | Outlook sessions | Full sample | months 4-6 | reference | ✓ |  | 31.67 | 11.08 |  |  |  | Table 2, col OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | Full sample | months 4-6 | main | ✓ |  |  |  | -3.56** | 0.3 | ** | Table 2, col OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | Full sample | months 4-6 | supporting |  |  |  |  | -5.30** | 0.44 | ** | Table 2, col IV (SE), row Outlook sessions |
| T1 | C |  | Email-free work time | Full sample | months 4-6 | reference | ✓ |  | 26.18 | 6.77 |  |  |  | Table 2, col OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | Full sample | months 4-6 | main | ✓ |  |  |  | 1.48** | 0.14 | ** | Table 2, col OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | Full sample | months 4-6 | supporting |  |  |  |  | 2.20** | 0.21 | ** | Table 2, col IV (SE), row Email-free work time |
| T1 | C |  | Outlook out-of-hours session time | Full sample | months 4-6 | reference | ✓ |  | 2.19 | 1.84 |  |  |  | Table 2, col OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | Full sample | months 4-6 | main | ✓ |  |  |  | -0.33** | 0.038 | ** | Table 2, col OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | Full sample | months 4-6 | supporting |  |  |  |  | -0.49** | 0.057 | ** | Table 2, col IV (SE), row Outlook out-of-hours session time |
| T1 | C |  | Emails read | Full sample | months 4-6 | reference | ✓ |  | 160.83 | 117.74 |  |  |  | Table 2, col OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | Full sample | months 4-6 | main | ✓ |  |  |  | -6.69** | 1.62 | ** | Table 2, col OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | Full sample | months 4-6 | supporting |  |  |  |  | -10.02** | 2.43 | ** | Table 2, col IV (SE), row Emails read |
| T1 | C |  | Unique email threads replied to | Full sample | months 4-6 | reference | ✓ |  | 14.51 | 14.17 |  |  |  | Table 2, col OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | Full sample | months 4-6 | main | ✓ |  |  |  | -0.16 | 0.17 |  | Table 2, col OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | Full sample | months 4-6 | supporting |  |  |  |  | -0.24 | 0.25 |  | Table 2, col IV (SE), row Unique email threads replied to |
| T1 | C |  | Time to reply from email delivery | Full sample | months 4-6 | reference | ✓ |  | 16.55 | 5.34 |  |  |  | Table 2, col OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | Full sample | months 4-6 | main | ✓ |  |  |  | -0.33 | 0.17 |  | Table 2, col OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | Full sample | months 4-6 | supporting |  |  |  |  | -0.47 | 0.24 |  | Table 2, col IV (SE), row Time to reply from email delivery |
| T1 | C |  | Teams meeting time | Full sample | months 4-6 | reference | ✓ |  | 5.22 | 3.65 |  |  |  | Table 2, col OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | Full sample | months 4-6 | main | ✓ |  |  |  | 0.10 | 0.054 |  | Table 2, col OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | Full sample | months 4-6 | supporting |  |  |  |  | 0.14 | 0.076 |  | Table 2, col IV (SE), row Teams meeting time |
| T1 | C |  | Word total session time | Full sample | months 4-6 | reference | ✓ |  | 1.63 | 1.58 |  |  |  | Table 2, col OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | Full sample | months 4-6 | main | ✓ |  |  |  | 0.14 | 0.065 |  | Table 2, col OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | Full sample | months 4-6 | supporting |  |  |  |  | 0.19 | 0.089 |  | Table 2, col IV (SE), row Word total session time |
| T1 | C |  | Total out-of-hours session time | Full sample | months 4-6 | reference | ✓ |  | 2.72 | 2.16 |  |  |  | Table 2, col OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | Full sample | months 4-6 | main | ✓ |  |  |  | -0.25** | 0.05 | ** | Table 2, col OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | Full sample | months 4-6 | supporting |  |  |  |  | -0.36** | 0.075 | ** | Table 2, col IV (SE), row Total out-of-hours session time |

### Checks: 12 failing, 187 warnings

- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 6.81 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 6.81 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 7.22 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 11.08 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 6.77 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 1.84 does not appear in its quote
- **fail** `tasks[0].results[33].stats:sd` number_not_in_quote: sd = 117.74 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 14.17 does not appear in its quote
- **fail** `tasks[0].results[39].stats:sd` number_not_in_quote: sd = 5.34 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 3.65 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 1.58 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 2.16 does not appear in its quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:ci_low` number_on_page_not_in_quote: ci_low = -3.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.251 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:p_value` number_on_page_not_in_quote: p_value = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:ci_low` number_on_page_not_in_quote: ci_low = -2.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:p_value` number_on_page_not_in_quote: p_value = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:ci_low` number_on_page_not_in_quote: ci_low = -1.187 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:ci_high` number_on_page_not_in_quote: ci_high = 2.255 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:p_value` number_on_page_not_in_quote: p_value = 0.551 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:ci_low` number_on_page_not_in_quote: ci_low = -2.741 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:ci_high` number_on_page_not_in_quote: ci_high = -0.213 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:p_value` number_on_page_not_in_quote: p_value = 0.022 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:ci_low` number_on_page_not_in_quote: ci_low = -2.165 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:ci_high` number_on_page_not_in_quote: ci_high = 0.106 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:p_value` number_on_page_not_in_quote: p_value = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:ci_low` number_on_page_not_in_quote: ci_low = -1.279 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:ci_high` number_on_page_not_in_quote: ci_high = 2.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:p_value` number_on_page_not_in_quote: p_value = 0.505 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.44 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.21 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 1.62 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 2.43 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.076 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.075 is on the cited page but not in the quote
- **warn** `estimates[E1_7_D4]` number_not_in_source_row: ci_low = -3.09 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_7_D4]` number_not_in_source_row: ci_high = -0.251 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_7_D4]` number_not_in_source_row: p_value = 0.021 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_8_D4]` number_not_in_source_row: ci_low = -2.24 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_8_D4]` number_not_in_source_row: ci_high = -0.139 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_8_D4]` number_not_in_source_row: p_value = 0.027 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_9_D4]` number_not_in_source_row: ci_low = -1.187 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_9_D4]` number_not_in_source_row: ci_high = 2.255 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_9_D4]` number_not_in_source_row: p_value = 0.551 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_10_D4]` number_not_in_source_row: ci_low = -2.741 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_10_D4]` number_not_in_source_row: ci_high = -0.213 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_10_D4]` number_not_in_source_row: p_value = 0.022 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_11_D4]` number_not_in_source_row: ci_low = -2.165 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_11_D4]` number_not_in_source_row: ci_high = 0.106 is not in the cited row “Outlook total session time” nor its SE row
- **warn** `estimates[E1_11_D4]` number_not_in_source_row: p_value = 0.075 is not in the cited row “Outlook total session time” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 27 of 27
- estimands: 0 in both runs, 132 only here, 1 only in r2
- estimates: 0 stable, 0 with a differing field, 33 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 32 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'difference_in_differences' by 2 of 3 readings; also random_assignment (1)
- `tasks[0].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
