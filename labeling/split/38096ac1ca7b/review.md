# Split extraction, a trial — Early Impacts of M365 Copilot (38096ac1ca7b)

Four passes run 2026-11-20 03:56 with gemini-3.1-pro-preview, prompt version 2b9af957a9+c10c2460c9; 366,601 input and 310,843 output tokens, about $4.46. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | M365 Copilot Field Experiment | Workers' weekly behaviors in Outlook, Teams, and Office (reading/sending emails, meetings, document editing) tracked via product telemetry. | over 6,000 workers across multiple industries, occupations, and levels of seniority | p. 1 ✓ “we create worker-week level metrics of activity around sending and reading emails, attending meetings, and creating, reading, and editing documents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | designated control workers | designated control workers |  |  | p. 1 ✓ “relative to workers who look similar to these regular users but did not have access to Copilot because of the experimental design.” |
| T1 | T1 |  |  | Copilot Licensees | randomly allocated a Copilot license | workers in the experiment who were randomly allocated a Copilot license |  |  | p. 1 ✓ “The first effect measures the average impact of having access to Copilot, including the behavior of workers who had access but did not use it” |
| T2 | T1 |  |  | Copilot Users | actively using Copilot | people who actually use Copilot |  |  | p. 4 ✓ “we use an instrumental variable analysis to estimate the effect of a Copilot license on people who actually use Copilot (Copilot users)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Messages Read | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 5 ✓ “one email read represents a unique email read at least once by a worker in a calendar week.” |
| O2 | Reply Conversation Length | count | neutral | performance | other | other | worker | telemetry data | p. 5 ✓ “had conversations of roughly the same length.” |
| O3 | Reply Conversation Count | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 5 ✓ “workers with Copilot replied to roughly the same number of conversations per week” |
| O4 | Read Duration (min) | minutes | down | performance | duration | productivity_time | worker | telemetry data | p. 5 ✓ “spend a few seconds less reading each email on average.” |
| O5 | log(Read Duration) | log(minutes) | down | performance | duration | productivity_time | worker | telemetry data | p. 6 ✓ “focus on the effects on log(minutes spent per email), which is less noisy than the raw time spent.” |
| O6 | Total Read Duration (min) | minutes | down | performance | duration | productivity_time | worker | telemetry data | p. 5 ✓ “spent 12 fewer minutes reading emails each week, a 7% decrease.” |
| O7 | Time to Reply from Read Start Time (min) | minutes | down | performance | duration | productivity_time | worker | telemetry data | p. 5 ✓ “replied to emails 18 minutes (4%) faster on average” |
| O8 | Wrd, Exl, Ppt Files Edited | count | up | performance | output_count | productivity_time | worker | telemetry data | p. 6 ✓ “Copilot drives small increases in the overall number if Word, Excel, and PowerPoint files edited” |
| O9 | Word Docs Created | count | up | performance | output_count | productivity_time | worker | telemetry data | p. 6 ✓ “A worker is identified as the creator of a Word document if they make the first edit.” |
| O10 | Primary Editor Word Docs | count | up | performance | output_count | productivity_time | worker | telemetry data | p. 6 ✓ “They are the primary contributor if they make the most edits.” |
| O11 | Read Other’s Word Docs | count | up | behaviour |  | behaviour | worker | telemetry data | p. 6 ✓ “read 6% (14%) more of their colleagues’ Word documents while they are being actively edited” |
| O12 | Time to Complete (days) | days | down | performance | duration | productivity_time | worker | telemetry data | p. 6 ✓ “counting the time from when the document is first begun to when 90% of the total edits” |
| O13 | Completed Word Docs in <= 1 wk | count | up | performance | output_count | productivity_time | worker | telemetry data | p. 7 ✓ “driven mainly by an increase in the number of quickly-completed Word documents” |
| O14 | Completed Word Docs in > 1 wk | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 7 ✓ “without a decrease in documents that take more than a week to complete.” |
| O15 | Total Session Duration Minutes | minutes | neutral | performance | duration | productivity_time | worker | telemetry data | p. 7 ✓ “We looked at Copilot’s effect on the number of Teams meetings attended and total time spent in meetings each week.” |
| O16 | Total Scheduled Meetings Attended | count | neutral | performance | output_count | productivity_time | worker | telemetry data | p. 7 ✓ “receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| O17 | Joined Scheduled Meeting 5 Min Late | count | down | behaviour |  | behaviour | worker | telemetry data | p. 7 ✓ “Copilot licensees are likelier to join meetings later” |
| O18 | Left Scheduled Meeting 10 Min Early | count | neutral | behaviour |  | behaviour | worker | telemetry data | p. 7 ✓ “decrease in the proportion of scheduled meeting time during which people actually met” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O1, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E2 | T1 | T2 vs C | O1 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O1, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E3 | T1 | T1 vs C | O2 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O2, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E4 | T1 | T2 vs C | O2 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O2, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E5 | T1 | T1 vs C | O3 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O3, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E6 | T1 | T2 vs C | O3 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O3, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E7 | T1 | T1 vs C | O4 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O4, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E8 | T1 | T2 vs C | O4 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O4, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E9 | T1 | T1 vs C | O5 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O5, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E10 | T1 | T2 vs C | O5 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O5, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E11 | T1 | T1 vs C | O6 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O6, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E12 | T1 | T2 vs C | O6 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O6, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E13 | T1 | T1 vs C | O7 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O7, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E14 | T1 | T2 vs C | O7 | Full Panel |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O7, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E15 | T1 | T1 vs C | O1 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O1, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E16 | T1 | T1 vs C | O1 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O1, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E17 | T1 | T1 vs C | O5 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O5, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E18 | T1 | T1 vs C | O5 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O5, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E19 | T1 | T1 vs C | O6 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O6, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E20 | T1 | T1 vs C | O6 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O6, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E21 | T1 | T1 vs C | O7 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O7, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E22 | T1 | T1 vs C | O7 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O7, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E23 | T1 | T1 vs C | O8 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O8, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E24 | T1 | T2 vs C | O8 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O8, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E25 | T1 | T1 vs C | O9 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O9, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E26 | T1 | T2 vs C | O9 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O9, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E27 | T1 | T1 vs C | O10 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O10, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E28 | T1 | T2 vs C | O10 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O10, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E29 | T1 | T1 vs C | O11 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O11, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E30 | T1 | T2 vs C | O11 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O11, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E31 | T1 | T1 vs C | O12 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O12, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E32 | T1 | T2 vs C | O12 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O12, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E33 | T1 | T1 vs C | O13 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O13, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E34 | T1 | T2 vs C | O13 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O13, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E35 | T1 | T1 vs C | O14 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O14, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E36 | T1 | T2 vs C | O14 | Full Panel |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O14, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E37 | T1 | T1 vs C | O15 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O15, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E38 | T1 | T2 vs C | O15 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O15, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E39 | T1 | T1 vs C | O16 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O16, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E40 | T1 | T2 vs C | O16 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O16, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E41 | T1 | T1 vs C | O17 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O17, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E42 | T1 | T2 vs C | O17 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O17, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E43 | T1 | T1 vs C | O18 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O18, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E44 | T1 | T2 vs C | O18 | Full Panel |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O18, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E45 | T1 | T1 vs C | O15 | Positive Firms |  | ai_vs_no_ai |  | Table VI | In T1, T1 versus C on O15, for Positive Firms | p. 8 ✓ “Table VI: Effect of Copilot on Teams Meetings Metrics - Pooled Positive, Negative Firm Samples” |
| E46 | T1 | T1 vs C | O15 | Negative Firms |  | ai_vs_no_ai |  | Table VI | In T1, T1 versus C on O15, for Negative Firms | p. 8 ✓ “Table VI: Effect of Copilot on Teams Meetings Metrics - Pooled Positive, Negative Firm Samples” |
| E47 | T1 | T1 vs C | O1 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O1, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E48 | T1 | T2 vs C | O1 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O1, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E49 | T1 | T1 vs C | O2 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O2, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E50 | T1 | T2 vs C | O2 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O2, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E51 | T1 | T1 vs C | O3 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O3, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E52 | T1 | T2 vs C | O3 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O3, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E53 | T1 | T1 vs C | O4 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O4, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E54 | T1 | T2 vs C | O4 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O4, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E55 | T1 | T1 vs C | O5 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O5, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E56 | T1 | T2 vs C | O5 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O5, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E57 | T1 | T1 vs C | O6 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O6, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E58 | T1 | T2 vs C | O6 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O6, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E59 | T1 | T1 vs C | O7 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O7, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E60 | T1 | T2 vs C | O7 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O7, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E61 | T1 | T1 vs C | O15 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O15, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E62 | T1 | T2 vs C | O15 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O15, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E63 | T1 | T1 vs C | O16 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O16, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E64 | T1 | T2 vs C | O16 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O16, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E65 | T1 | T1 vs C | O17 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O17, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E66 | T1 | T2 vs C | O17 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O17, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E67 | T1 | T1 vs C | O18 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O18, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E68 | T1 | T2 vs C | O18 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O18, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E69 | T1 | T1 vs C | O8 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O8, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E70 | T1 | T2 vs C | O8 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O8, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E71 | T1 | T1 vs C | O9 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O9, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E72 | T1 | T2 vs C | O9 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O9, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E73 | T1 | T1 vs C | O10 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O10, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E74 | T1 | T2 vs C | O10 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O10, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E75 | T1 | T1 vs C | O11 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O11, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E76 | T1 | T2 vs C | O11 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O11, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E77 | T1 | T1 vs C | O12 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O12, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E78 | T1 | T2 vs C | O12 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O12, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E79 | T1 | T1 vs C | O13 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O13, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E80 | T1 | T2 vs C | O13 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O13, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E81 | T1 | T1 vs C | O14 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O14, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E82 | T1 | T2 vs C | O14 | Telecommunications |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O14, for Telecommunications | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E83 | T1 | T1 vs C | O1 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O1, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E84 | T1 | T2 vs C | O1 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O1, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E85 | T1 | T1 vs C | O2 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O2, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E86 | T1 | T2 vs C | O2 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O2, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E87 | T1 | T1 vs C | O3 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O3, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E88 | T1 | T2 vs C | O3 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O3, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E89 | T1 | T1 vs C | O4 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O4, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E90 | T1 | T2 vs C | O4 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O4, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E91 | T1 | T1 vs C | O5 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O5, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E92 | T1 | T2 vs C | O5 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O5, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E93 | T1 | T1 vs C | O6 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O6, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E94 | T1 | T2 vs C | O6 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O6, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E95 | T1 | T1 vs C | O7 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O7, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E96 | T1 | T2 vs C | O7 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O7, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E97 | T1 | T1 vs C | O15 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O15, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E98 | T1 | T2 vs C | O15 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O15, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E99 | T1 | T1 vs C | O16 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O16, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E100 | T1 | T2 vs C | O16 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O16, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E101 | T1 | T1 vs C | O17 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O17, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E102 | T1 | T2 vs C | O17 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O17, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E103 | T1 | T1 vs C | O18 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O18, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E104 | T1 | T2 vs C | O18 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O18, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E105 | T1 | T1 vs C | O8 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O8, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E106 | T1 | T2 vs C | O8 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O8, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E107 | T1 | T1 vs C | O9 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O9, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E108 | T1 | T2 vs C | O9 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O9, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E109 | T1 | T1 vs C | O10 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O10, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E110 | T1 | T2 vs C | O10 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O10, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E111 | T1 | T1 vs C | O11 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O11, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E112 | T1 | T2 vs C | O11 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O11, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E113 | T1 | T1 vs C | O12 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O12, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E114 | T1 | T2 vs C | O12 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O12, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E115 | T1 | T1 vs C | O13 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O13, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E116 | T1 | T2 vs C | O13 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O13, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E117 | T1 | T1 vs C | O14 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O14, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E118 | T1 | T2 vs C | O14 | Professional Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O14, for Professional Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E119 | T1 | T1 vs C | O1 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O1, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E120 | T1 | T2 vs C | O1 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O1, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E121 | T1 | T1 vs C | O2 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O2, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E122 | T1 | T2 vs C | O2 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O2, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E123 | T1 | T1 vs C | O3 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O3, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E124 | T1 | T2 vs C | O3 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O3, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E125 | T1 | T1 vs C | O4 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O4, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E126 | T1 | T2 vs C | O4 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O4, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E127 | T1 | T1 vs C | O5 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O5, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E128 | T1 | T2 vs C | O5 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O5, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E129 | T1 | T1 vs C | O6 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O6, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E130 | T1 | T2 vs C | O6 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O6, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E131 | T1 | T1 vs C | O7 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O7, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E132 | T1 | T2 vs C | O7 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O7, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E133 | T1 | T1 vs C | O15 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O15, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E134 | T1 | T2 vs C | O15 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O15, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E135 | T1 | T1 vs C | O16 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O16, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E136 | T1 | T2 vs C | O16 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O16, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E137 | T1 | T1 vs C | O17 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O17, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E138 | T1 | T2 vs C | O17 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O17, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E139 | T1 | T1 vs C | O18 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O18, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E140 | T1 | T2 vs C | O18 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O18, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E141 | T1 | T1 vs C | O8 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O8, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E142 | T1 | T2 vs C | O8 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O8, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E143 | T1 | T1 vs C | O9 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O9, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E144 | T1 | T2 vs C | O9 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O9, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E145 | T1 | T1 vs C | O10 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O10, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E146 | T1 | T2 vs C | O10 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O10, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E147 | T1 | T1 vs C | O11 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O11, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E148 | T1 | T2 vs C | O11 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O11, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E149 | T1 | T1 vs C | O12 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O12, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E150 | T1 | T2 vs C | O12 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O12, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E151 | T1 | T1 vs C | O13 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O13, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E152 | T1 | T2 vs C | O13 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O13, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E153 | T1 | T1 vs C | O14 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O14, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E154 | T1 | T2 vs C | O14 | Banking and Financial Services |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O14, for Banking and Financial Services | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E155 | T1 | T1 vs C | O1 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O1, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E156 | T1 | T2 vs C | O1 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O1, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E157 | T1 | T1 vs C | O2 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O2, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E158 | T1 | T2 vs C | O2 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O2, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E159 | T1 | T1 vs C | O3 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O3, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E160 | T1 | T2 vs C | O3 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O3, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E161 | T1 | T1 vs C | O4 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O4, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E162 | T1 | T2 vs C | O4 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O4, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E163 | T1 | T1 vs C | O5 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O5, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E164 | T1 | T2 vs C | O5 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O5, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E165 | T1 | T1 vs C | O6 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O6, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E166 | T1 | T2 vs C | O6 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O6, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E167 | T1 | T1 vs C | O7 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O7, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E168 | T1 | T2 vs C | O7 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O7, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E169 | T1 | T1 vs C | O15 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O15, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E170 | T1 | T2 vs C | O15 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O15, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E171 | T1 | T1 vs C | O16 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O16, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E172 | T1 | T2 vs C | O16 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O16, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E173 | T1 | T1 vs C | O17 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O17, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E174 | T1 | T2 vs C | O17 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O17, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E175 | T1 | T1 vs C | O18 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O18, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E176 | T1 | T2 vs C | O18 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O18, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E177 | T1 | T1 vs C | O8 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O8, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E178 | T1 | T2 vs C | O8 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O8, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E179 | T1 | T1 vs C | O9 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O9, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E180 | T1 | T2 vs C | O9 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O9, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E181 | T1 | T1 vs C | O10 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O10, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E182 | T1 | T2 vs C | O10 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O10, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E183 | T1 | T1 vs C | O11 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O11, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E184 | T1 | T2 vs C | O11 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O11, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E185 | T1 | T1 vs C | O12 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O12, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E186 | T1 | T2 vs C | O12 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O12, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E187 | T1 | T1 vs C | O13 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O13, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E188 | T1 | T2 vs C | O13 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O13, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E189 | T1 | T1 vs C | O14 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T1 versus C on O14, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E190 | T1 | T2 vs C | O14 | Construction and Manufacturing |  | ai_vs_no_ai |  | Table VII | In T1, T2 versus C on O14, for Construction and Manufacturing | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E191 | T1 | T1 vs C | O1 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O1, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E192 | T1 | T2 vs C | O1 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O1, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E193 | T1 | T1 vs C | O2 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O2, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E194 | T1 | T2 vs C | O2 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O2, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E195 | T1 | T1 vs C | O3 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O3, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E196 | T1 | T2 vs C | O3 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O3, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E197 | T1 | T1 vs C | O4 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O4, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E198 | T1 | T2 vs C | O4 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O4, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E199 | T1 | T1 vs C | O5 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O5, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E200 | T1 | T2 vs C | O5 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O5, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E201 | T1 | T1 vs C | O6 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O6, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E202 | T1 | T2 vs C | O6 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O6, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E203 | T1 | T1 vs C | O7 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O7, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E204 | T1 | T2 vs C | O7 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O7, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E205 | T1 | T1 vs C | O15 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O15, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E206 | T1 | T2 vs C | O15 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O15, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E207 | T1 | T1 vs C | O16 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O16, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E208 | T1 | T2 vs C | O16 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O16, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E209 | T1 | T1 vs C | O17 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O17, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E210 | T1 | T2 vs C | O17 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O17, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E211 | T1 | T1 vs C | O18 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O18, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E212 | T1 | T2 vs C | O18 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O18, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E213 | T1 | T1 vs C | O8 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O8, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E214 | T1 | T2 vs C | O8 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O8, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E215 | T1 | T1 vs C | O9 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O9, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E216 | T1 | T2 vs C | O9 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O9, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E217 | T1 | T1 vs C | O10 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O10, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E218 | T1 | T2 vs C | O10 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O10, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E219 | T1 | T1 vs C | O11 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O11, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E220 | T1 | T2 vs C | O11 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O11, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E221 | T1 | T1 vs C | O12 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O12, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E222 | T1 | T2 vs C | O12 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O12, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E223 | T1 | T1 vs C | O13 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O13, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E224 | T1 | T2 vs C | O13 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O13, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E225 | T1 | T1 vs C | O14 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O14, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E226 | T1 | T2 vs C | O14 | Retail + Consumer Goods |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O14, for Retail + Consumer Goods | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E227 | T1 | T1 vs C | O1 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O1, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E228 | T1 | T2 vs C | O1 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O1, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E229 | T1 | T1 vs C | O2 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O2, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E230 | T1 | T2 vs C | O2 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O2, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E231 | T1 | T1 vs C | O3 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O3, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E232 | T1 | T2 vs C | O3 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O3, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E233 | T1 | T1 vs C | O4 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O4, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E234 | T1 | T2 vs C | O4 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O4, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E235 | T1 | T1 vs C | O5 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O5, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E236 | T1 | T2 vs C | O5 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O5, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E237 | T1 | T1 vs C | O6 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O6, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E238 | T1 | T2 vs C | O6 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O6, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E239 | T1 | T1 vs C | O7 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O7, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E240 | T1 | T2 vs C | O7 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O7, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E241 | T1 | T1 vs C | O15 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O15, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E242 | T1 | T2 vs C | O15 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O15, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E243 | T1 | T1 vs C | O16 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O16, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E244 | T1 | T2 vs C | O16 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O16, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E245 | T1 | T1 vs C | O17 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O17, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E246 | T1 | T2 vs C | O17 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O17, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E247 | T1 | T1 vs C | O18 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O18, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E248 | T1 | T2 vs C | O18 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O18, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E249 | T1 | T1 vs C | O8 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O8, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E250 | T1 | T2 vs C | O8 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O8, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E251 | T1 | T1 vs C | O9 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O9, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E252 | T1 | T2 vs C | O9 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O9, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E253 | T1 | T1 vs C | O10 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O10, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E254 | T1 | T2 vs C | O10 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O10, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E255 | T1 | T1 vs C | O11 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O11, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E256 | T1 | T2 vs C | O11 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O11, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E257 | T1 | T1 vs C | O12 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O12, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E258 | T1 | T2 vs C | O12 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O12, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E259 | T1 | T1 vs C | O13 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O13, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E260 | T1 | T2 vs C | O13 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O13, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E261 | T1 | T1 vs C | O14 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O14, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E262 | T1 | T2 vs C | O14 | Construction & Manufacturing + Energy & Mining |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O14, for Construction & Manufacturing + Energy & Mining | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E263 | T1 | T1 vs C | O1 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O1, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E264 | T1 | T2 vs C | O1 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O1, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E265 | T1 | T1 vs C | O2 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O2, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E266 | T1 | T2 vs C | O2 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O2, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E267 | T1 | T1 vs C | O3 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O3, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E268 | T1 | T2 vs C | O3 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O3, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E269 | T1 | T1 vs C | O4 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O4, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E270 | T1 | T2 vs C | O4 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O4, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E271 | T1 | T1 vs C | O5 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O5, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E272 | T1 | T2 vs C | O5 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O5, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E273 | T1 | T1 vs C | O6 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O6, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E274 | T1 | T2 vs C | O6 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O6, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E275 | T1 | T1 vs C | O7 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O7, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E276 | T1 | T2 vs C | O7 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O7, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E277 | T1 | T1 vs C | O15 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O15, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E278 | T1 | T2 vs C | O15 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O15, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E279 | T1 | T1 vs C | O16 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O16, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E280 | T1 | T2 vs C | O16 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O16, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E281 | T1 | T1 vs C | O17 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O17, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E282 | T1 | T2 vs C | O17 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O17, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E283 | T1 | T1 vs C | O18 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O18, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E284 | T1 | T2 vs C | O18 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O18, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E285 | T1 | T1 vs C | O8 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O8, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E286 | T1 | T2 vs C | O8 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O8, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E287 | T1 | T1 vs C | O9 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O9, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E288 | T1 | T2 vs C | O9 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O9, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E289 | T1 | T1 vs C | O10 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O10, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E290 | T1 | T2 vs C | O10 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O10, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E291 | T1 | T1 vs C | O11 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O11, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E292 | T1 | T2 vs C | O11 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O11, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E293 | T1 | T1 vs C | O12 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O12, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E294 | T1 | T2 vs C | O12 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O12, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E295 | T1 | T1 vs C | O13 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O13, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E296 | T1 | T2 vs C | O13 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O13, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E297 | T1 | T1 vs C | O14 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T1 versus C on O14, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E298 | T1 | T2 vs C | O14 | Telecommunications + Technology |  | ai_vs_no_ai |  | Table VIII | In T1, T2 versus C on O14, for Telecommunications + Technology | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E299 | T1 | T1 vs C | O15 | by Firm Avg. Pre-period Weekly Meetings |  | ai_vs_no_ai |  | Figure 4 | In T1, T1 versus C on O15, for by Firm Avg. Pre-period Weekly Meetings | p. 8 ✓ “Figure 4: Effect on Total Time in Teams Meetings by Firm Avg. Pre-period Weekly Meetings” |

## b. The exhibits as printed

### Table I (p. 3) — Industry Mix of Participating Firms

Cells found on the page: 11/11 (table_cells).

| Industry | Firms |
|---|---|
| Telecommunications | 9 |
| Professional Services | 8 |
| Banking and Financial Services | 7 |
| Construction and Manufacturing | 6 |
| Energy and Mining | 5 |
| Consumer Goods | 4 |
| Consumer Services | 4 |
| Retail | 4 |
| Government and Public Services | 3 |
| Insurance | 3 |
| Technology and Software | 3 |

### Table II (p. 5) — Effect of Copilot on Email Metrics - Full Panel

Cells found on the page: 34/34 (table_cells).

| Metric | Control Mean | Copilot License Effect (SE) | Copilot Users (SE) |
|---|---|---|---|
| Messages Read | 164.42 | -9.31** | -23.58** |
| Messages Read (SE) |  | (0.76) | (1.92) |
| Reply Conversation Length | 3.86 | -0.03** | -0.07* |
| Reply Conversation Length (SE) |  | (0.01) | (0.02) |
| Reply Conversation Count | 13.50 | -0.23* | -0.56* |
| Reply Conversation Count (SE) |  | (0.08) | (0.19) |
| Read Duration (min) | 1.16 | -0.04** | -0.10** |
| Read Duration (min) (SE) |  | (0.01) | (0.02) |
| log(Read Duration) | — | -0.06** | -0.15** |
| log(Read Duration) (SE) |  | (0.0001) | (0.0002) |
| Total Read Duration (min) | 170.16 | -12.30** | -31.16** |
| Total Read Duration (min) (SE) |  | (1.23) | (3.11) |
| Time to Reply from Read Start Time (min) | 476.31 | -18.37** | -46.35** |
| Time to Reply from Read Start Time (min) (SE) |  | (3.94) | (9.96) |

*Notes:* * p < 0.05, ** p < 0.01

### Table III (p. 5) — Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels

Cells found on the page: 22/22 (table_cells).

| Metric | Control Mean IC | Control Mean Mgr | Copilot License Effect (SE) IC | Copilot License Effect (SE) Mgr |
|---|---|---|---|---|
| Messages Read | 131.36 | 199.21 | -5.02* | -10.36** |
| Messages Read (SE) |  |  | (2.27) | (3.45) |
| log(Read Duration) | — | — | -0.05** | -0.03 |
| log(Read Duration) (SE) |  |  | (0.02) | (0.02) |
| Total Read Duration (min) | 157.33 | 221.42 | -7.91 | -4.73 |
| Total Read Duration (min) (SE) |  |  | (4.04) | (6.16) |
| Time to Reply from Read Start Time (min) | 434.41 | 446.27 | -44.40** | 6.13 |
| Time to Reply from Read Start Time (min) (SE) |  |  | (13.86) | (14.00) |

*Notes:* * p < 0.05, ** p < 0.01

### Table IV (p. 6) — Effect of Copilot on Word, Excel, and PowerPoint Document Metrics

Cells found on the page: 39/39 (table_cells).

| Metric | Control Mean | Copilot License Effect (SE) | Copilot Users (SE) |
|---|---|---|---|
| Wrd, Exl, Ppt Files Edited | 4.295 | 0.069* | 0.166* |
| Wrd, Exl, Ppt Files Edited (SE) |  | (0.032) | (0.078) |
| Word Docs Created | 0.438 | 0.020* | 0.495* |
| Word Docs Created (SE) |  | (0.008) | (0.019) |
| Primary Editor Word Docs | 0.437 | 0.023** | 0.056** |
| Primary Editor Word Docs (SE) |  | (0.008) | (0.019) |
| Read Other’s Word Docs | 0.526 | 0.031** | 0.075** |
| Read Other’s Word Docs (SE) |  | (0.008) | (0.021) |
| Time to Complete (days) | 7.505 | -0.477** | -0.933** |
| Time to Complete (days) (SE) |  | (0.177) | (0.346) |
| Completed Word Docs in ≤ 1 wk | 0.314 | 0.012 | 0.029 |
| Completed Word Docs in ≤ 1 wk (SE) |  | (0.006) | (0.015) |
| Completed Word Docs in > 1 wk | 0.103 | -0.0002 | -0.0005 |
| Completed Word Docs in > 1 wk (SE) |  | (0.003) | (0.006) |

*Notes:* * p < 0.05, ** p < 0.01. Standard errors in parentheses. All metrics are total counts or averages per work week. A worker is identified as the creator of a Word document if they make the first edit. They are the primary contributor if they make the most edits. Time to complete and completed document counts are calculated only for documents where the target worker is the primary editor.

### Table V (p. 7) — Effect of Copilot on Teams Meeting Metrics

Cells found on the page: 24/24 (table_cells).

| Metric | Control Mean | Copilot License Effect (SE) | Copilot Users (SE) |
|---|---|---|---|
| Total Session Duration Minutes | 248.67 | 2.38 | 5.78 |
| Total Session Duration Minutes (SE) |  | (1.32) | (3.19) |
| Total Scheduled Meetings Attended | 10.40 | 0.11 | 0.26 |
| Total Scheduled Meetings Attended (SE) |  | (0.05) | (0.13) |
| Joined Scheduled Meeting 5 Min Late | 1.71 | 0.05** | 0.12** |
| Joined Scheduled Meeting 5 Min Late (SE) |  | (0.01) | (0.03) |
| Left Scheduled Meeting 10 Min Early | 1.72 | 0.04** | 0.11** |
| Left Scheduled Meeting 10 Min Early (SE) |  | (0.01) | (0.03) |

*Notes:* * p < 0.05, ** p < 0.01

### Table VI (p. 8) — Effect of Copilot on Teams Meetings Metrics - Pooled Positive, Negative Firm Samples

Cells found on the page: 6/6 (table_cells).

| Metric | Control Mean | Copilot License Effect (SE) |
|---|---|---|
| Total Session Duration Minutes - Positive Firms | 200.83 | 26.52** |
| Total Session Duration Minutes - Positive Firms (SE) |  | (3.94) |
| Total Session Duration Minutes - Negative Firms | 267.28 | -25.19** |
| Total Session Duration Minutes - Negative Firms (SE) |  | (4.29) |

*Notes:* * p < 0.05, ** p < 0.01

### Table VII (p. 10) — Effect of Copilot on All Metrics by Industry

Cells found on the page: 60/60 (table_cells).

| Metric | Telecommunications Copilot License Effect (SE) | Telecommunications Copilot User (SE) | Professional Services Copilot License Effect (SE) | Professional Services Copilot User (SE) | Banking and Financial Services Copilot License Effect (SE) | Banking and Financial Services Copilot User (SE) | Construction and Manufacturing Copilot License Effect (SE) | Construction and Manufacturing Copilot User (SE) |
|---|---|---|---|---|---|---|---|---|
| Messages Read | -6.04** (1.82) | -13.82** (4.16) | -8.13** (1.80) | -22.53** (4.99) | -9.53** (2.42) | -22.56** (5.72) | -1.18 (2.49) | -4.94 (10.36) |
| Reply Conversation Length | 0.02 (0.03) | 0.04 (0.05) | -0.07* (0.03) | -0.18* (0.07) | -0.04 (0.03) | -0.09 (0.07) | -0.02 (0.03) | -0.07 (0.11) |
| Reply Conversation Count | 0.05 (0.20) | 0.11 (0.45) | -0.18 (0.21) | -0.51 (0.59) | -0.41 (0.22) | -0.93 (0.51) | -0.05 (0.28) | -0.18 (1.07) |
| Read Duration (min) | -0.05** (0.02) | -0.13** (0.04) | -0.010 (0.02) | -0.03 (0.06) | -0.04 (0.02) | -0.09 (0.05) | -0.03 (0.03) | -0.15 (0.11) |
| log(Read Duration) | -0.06** (0.014) | -0.14** (0.03) | -0.04* (0.02) | -0.11* (0.05) | -0.07** (0.02) | -0.16** (0.04) | -0.04 (0.02) | -0.15 (0.08) |
| Total Read Duration (min) | -10.95** (2.84) | -25.07** (6.52) | -6.68* (3.19) | -18.51* (8.81) | -12.55** (4.27) | -29.74** (10.09) | -9.93* (4.39) | -41.45* (18.48) |
| Time to Reply from Read Start Time (min) | -22.48* (9.10) | -51.21* (20.70) | -35.49** (11.23) | -95.24** (30.25) | -29.90* (11.78) | -71.64* (28.24) | -13.03 (13.43) | -53.58 (55.35) |
| Total Session Duration (min) | 7.43 (3.76) | 16.51 (8.32) | -7.89* (3.55) | -21.92* (9.93) | 6.43 (4.03) | 14.71 (9.19) | -0.91 (3.33) | -3.47 (12.74) |
| Total Scheduled Meetings Attended | 0.36* (0.16) | 0.81* (0.35) | -0.24 (0.15) | -0.66 (0.41) | 0.30 (0.17) | 0.68 (0.39) | -0.04 (0.14) | -0.16 (0.52) |
| Joined Scheduled Meeting 5 Min Late | 0.05 (0.04) | 0.10 (0.08) | -0.004 (0.03) | -0.011 (0.08) | 0.08* (0.04) | 0.17* (0.08) | -0.002 (0.04) | -0.009 (0.14) |
| Left Scheduled Meeting 10 Min Early | 0.08 (0.04) | 0.17 (0.09) | 0.007 (0.03) | 0.02 (0.08) | 0.07 (0.04) | 0.15 (0.09) | -0.009 (0.04) | -0.04 (0.14) |
| Wrd, Exl, Ppt Files Edited | 0.14 (0.08) | 0.31 (0.17) | 0.10 (0.10) | 0.29 (0.26) | -0.02 (0.09) | -0.06 (0.20) | 0.005 (0.09) | 0.02 (0.33) |
| Word Docs Created | 0.005 (0.02) | 0.011 (0.04) | 0.02 (0.03) | 0.05 (0.07) | -0.004 (0.02) | -0.008 (0.05) | 0.02 (0.03) | 0.07 (0.11) |
| Primary Editor Word Docs | 0.007 (0.02) | 0.02 (0.04) | 0.008 (0.03) | 0.02 (0.07) | 0.008 (0.02) | 0.02 (0.05) | 0.03 (0.03) | 0.11 (0.11) |
| Read Others’ Word Docs | 0.04* (0.02) | 0.09* (0.04) | 0.06 (0.03) | 0.16 (0.08) | -0.02 (0.02) | -0.05 (0.05) | -0.008 (0.03) | -0.03 (0.12) |
| Time to Complete (days) | -1.11* (0.46) | -1.97* (0.82) | 0.13 (0.46) | 0.28 (0.98) | -0.94 (0.50) | -1.64 (0.87) | -0.18 (0.60) | -0.58 (1.92) |
| Completed Word Docs in≤1 wk | -0.009 (0.014) | -0.02 (0.03) | -0.009 (0.02) | -0.03 (0.05) | 0.02 (0.02) | 0.04 (0.04) | 0.005 (0.02) | 0.02 (0.09) |
| Completed Word Docs in>1 wk | -0.008 (0.006) | -0.02 (0.013) | 0.003 (0.009) | 0.007 (0.03) | -0.008 (0.007) | -0.02 (0.02) | 0.010 (0.009) | 0.04 (0.04) |

*Notes:* *p <0.05, **p <0.01

### Table VIII (p. 10) — Effect of Copilot on All Metrics by Industry Groups

Cells found on the page: 60/60 (table_cells).

| Metric | Retail + Consumer Goods Copilot License Effect (SE) | Retail + Consumer Goods Copilot User (SE) | Construction & Manufacturing + Energy & Mining Copilot License Effect (SE) | Construction & Manufacturing + Energy & Mining Copilot User (SE) | Telecommunications + Technology Copilot License Effect (SE) | Telecommunications + Technology Copilot User (SE) |
|---|---|---|---|---|---|---|
| Messages Read | -17.56** (2.32) | -39.25** (5.15) | -9.98** (1.53) | -27.86** (4.27) | -6.58** (1.69) | -15.37** (3.94) |
| Reply Conversation Length | -0.03 (0.03) | -0.05 (0.06) | -0.03 (0.02) | -0.08 (0.05) | 0.003 (0.02) | 0.007 (0.05) |
| Reply Conversation Count | -0.24 (0.23) | -0.51 (0.49) | -0.012 (0.17) | -0.03 (0.45) | -0.12 (0.20) | -0.27 (0.44) |
| Read Duration (min) | -0.007 (0.02) | -0.02 (0.05) | -0.04** (0.013) | -0.10** (0.04) | -0.06** (0.015) | -0.15** (0.03) |
| log(Read Duration) | -0.06** (0.02) | -0.14** (0.04) | -0.05** (0.011) | -0.13** (0.03) | -0.08** (0.013) | -0.18** (0.03) |
| Total Read Duration (min) | -13.86** (3.46) | -31.01** (7.70) | -13.66** (2.35) | -38.16** (6.61) | -13.88** (2.68) | -32.41** (6.27) |
| Time to Reply from Read Start Time (min) | -21.82 (11.48) | -48.88 (25.73) | -14.18 (7.90) | -39.63 (22.11) | -13.70 (8.03) | -32.09 (18.78) |
| Total Session Duration (min) | -2.05 (3.78) | -4.40 (8.14) | 3.74 (2.39) | 10.15 (6.47) | 7.89* (3.16) | 17.74* (7.09) |
| Total Scheduled Meetings Attended | -0.12 (0.15) | -0.25 (0.33) | 0.16 (0.10) | 0.44 (0.26) | 0.36** (0.13) | 0.80** (0.30) |
| Joined Scheduled Meeting 5 Min Late | 0.05 (0.03) | 0.10 (0.07) | 0.03 (0.03) | 0.09 (0.07) | 0.06 (0.03) | 0.13 (0.07) |
| Left Scheduled Meeting 10 Min Early | 0.03 (0.03) | 0.06 (0.07) | 0.03 (0.03) | 0.09 (0.07) | 0.09** (0.03) | 0.20** (0.07) |
| Wrd, Exl, Ppt Files Edited | 0.24** (0.09) | 0.53** (0.19) | 0.02 (0.07) | 0.05 (0.20) | 0.12 (0.06) | 0.26 (0.14) |
| Word Docs Created | 0.06** (0.02) | 0.12** (0.05) | 0.02 (0.02) | 0.06 (0.05) | 0.010 (0.015) | 0.02 (0.03) |
| Primary Editor Word Docs | 0.07** (0.02) | 0.14** (0.05) | 0.03 (0.02) | 0.08 (0.05) | 0.009 (0.015) | 0.02 (0.03) |
| Read Others’ Word Docs | 0.11** (0.03) | 0.23** (0.05) | 0.003 (0.02) | 0.008 (0.05) | 0.05** (0.02) | 0.10** (0.04) |
| Time to Complete (days) | -1.07* (0.47) | -1.81* (0.79) | -0.10 (0.38) | -0.26 (0.97) | -1.52** (0.40) | -2.74** (0.73) |
| Completed Word Docs in≤1 wk | 0.04* (0.02) | 0.08* (0.04) | 0.02 (0.013) | 0.06 (0.04) | 0.000 (0.012) | 0.000 (0.03) |
| Completed Word Docs in>1 wk | 0.007 (0.008) | 0.02 (0.02) | 0.006 (0.005) | 0.02 (0.015) | -0.011* (0.005) | -0.02* (0.011) |

*Notes:* *p <0.05, **p <0.01

### Figure 1 (p. 3) — Firms Participating In The Experiment Over Time



### Figure 2 (p. 4) — Active Copilot Usage – All Firms and Median



### Figure 3 (p. 4) — Copilot Usage by App - Across Firms



### Figure 4 (p. 8) — Effect on Total Time in Teams Meetings by Firm Avg. Pre-period Weekly Meetings



### Numbers stated in the text

- p. 1 ✓ “The experiment involved over 6,000 workers across multiple industries, occupations, and levels of seniority.” — sample size
- p. 2 ✓ “The average worker in our sample spends 3 hours each week reading emails.” — baseline weekly email reading time
- p. 2 ✓ “Workers with access to Copilot reduced this time by 7% on average (12 minutes per week), through a combination of opening fewer emails and spending less time reading each one.” — average time reduction in reading emails
- p. 2 ✓ “Treated workers who used Copilot at least once a week reduced their weekly time reading emails by half an hour (18%).” — email reading time reduction for users
- p. 2 ✓ “When they are the primary editor on a document, they complete it half a day faster on average, for those who used Copilot regularly, the effect was almost a whole day.” — reduction in document completion time
- p. 2 ✓ “Brynjolfsson, Li and Raymond (2023) found that an AI-driven conversational assistant allowed customer chat support agents to resolve 14% more issues per hour.” — effect of AI on chat support agent productivity
- p. 2 ✓ “Cui et al. (2024) found that software developers using GitHub Copilot completed 26% more tasks.” — effect of AI on developer productivity
- p. 2 ✓ “In a study of Kenyan entrepreneurs, Otis et al. (2023) found that a generative AI-powered support tool improved an index of entrepreneurial performance by 0.19 standard deviations, but only among entrepreneurs with above-median performance before gaining access to the tool.” — effect of AI on entrepreneurial performance
- p. 2 ✓ “For example, Noy and Zhang (2023) found participants using ChatGPT to complete professional writing tasks demonstrated decreases of 0.8 standard deviations in time taken and improvements of 0.4 standard deviations in output quality.” — effect of AI on professional writing tasks
- p. 2 ✓ “In two recent surveys, Humlum and Vestergaard (2024) find 27% of Danish workers in exposed occupations used ChatGPT at work by the end of 2023, only one year after its release, and Blandin, Bick and Deming (2024) find 24% of a representative sample of U.S. workers used generative AI at work by August 2024.” — generative AI adoption rates among workers
- p. 2 ✓ “For example, Acemoglu et al. (2022) find that only 45% of manufacturing workers in the U.S. were exposed to robotics technology in 2016-18, 50 years after the first major advances in that space.” — robotics technology adoption rates
- p. 3 ✓ “We worked with 56 firms to randomize the allocation of some of these scarce licenses within a pool of suitable workers, over 6,000 in total.” — sample size of firms and workers
- p. 3 ✓ “On average, 38% of workers in the experiment who were randomly allocated a Copilot license used Copilot for work each week.” — weekly usage rate among treated workers
- p. 4 ✓ “Figure 2 shows how this varied over time and across firms, with average usage at some firms ranging from as high as 75% to as low as 9%.” — variation in usage rates across firms
- p. 5 ✓ “The average worker in the control group spent 2.8 hours each week reading email and licensees spent 12 fewer minutes reading emails each week, a 7% decrease.” — email reading time outcomes
- p. 5 ✓ “This time savings reflects a combination of fewer individual emails read each week, 9 fewer per week 3, and an increase in reading efficiency, as workers with Copilot spend a few seconds less reading each email on average.” — reduction in individual emails read
- p. 5 ✓ “Copilot users spent 18% less time reading email, saving more than half an hour each week.” — email reading time savings for copilot users
- p. 5 ✓ “Workers with Copilot replied to roughly the same number of conversations per week (13.3 vs. 13.5) and had conversations of roughly the same length.” — email conversation volume comparison
- p. 5 ✓ “Copilot licensees replied to emails 18 minutes (4%) faster on average, and Copilot users replied nearly 10% faster (46 minutes).” — improvement in email reply times
- p. 6 ✓ “A 0.06 decrease in log minutes read can be interpreted as a roughly 6% decrease.” — interpretation of logarithmic decrease in read time
- p. 6 ✓ “ICs were the primary drivers of the faster reply times, with Copilot users replying to emails 44 minutes faster on average, a 10% improvement, while managers showed no change in reply time.” — reply time improvement for individual contributors
- p. 6 ✓ “Before the beginning of the experiment, the average worker in our sample made edits to four Word, Excel, or PowerPoint documents in a given week, but was the primary editor of a Word document less than once every other week on average.” — baseline document editing frequency
- p. 6 ✓ “Copilot drives small increases in the overall number if Word, Excel, and PowerPoint files edited, 0.07 more files edited per week on average (a 1.6% increase from the mean among untreated users) for Copilot licensees and .17 more documents (3.9%) for Copilot users.” — increase in total files edited
- p. 6 ✓ “We see larger increases in the number of Word documents that workers initiate (4.6% and 11.2% for licensees and users) and for Word documents where that worker is the primary contributor (5.2% and 12.8% more).” — increases in initiated documents and primary contributions
- p. 6 ✓ “We find that Copilot licensees (users) read 6% (14%) more of their colleagues’ Word documents while they are being actively edited, which we interpret as providing feedback.” — increase in reading colleagues' documents
- p. 7 ✓ “On average, workers with access to Copilot complete Word documents nearly half a day faster on average, a 6% improvement, and workers who use Copilot complete documents nearly a full day faster (12%).” — improvement in document completion time
- p. 8 ✓ “Workers at the six firms that showed statistically significant increases in average meeting time spent 26 minutes more in meeting each week, a 13% increase from their own pre-experiment mean.” — increase in meeting time at specific firms
- p. 8 ✓ “Workers at firms that experienced significant decreases overall spent 25 minutes less per week, a 9% fall.” — decrease in meeting time at specific firms

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on O1, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_TableII | main | Table II, col Copilot License Effect (SE), row Messages Read | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 164.42 |  |  |  |  |  | -9.31** | -9.31 | difference_in_differences |  | 0.76 |  |  | ** |  |  | p. 5 ✓ “Messages Read \| 164.42 \| -9.31** \| -23.58**” | p. 5 ✓ “This time savings reflects a combination of fewer individual emails read each week, 9 fewer per week” |

*Why E1_TableII is the main estimate:* Main results table for the full panel.

### E2 — In T1, T2 versus C on O1, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_TableII | main | Table II, col Copilot Users (SE), row Messages Read | Instrumental variable difference-in-differences |  | 164.42 |  |  |  |  |  | -23.58** | -23.58 | difference_in_differences |  | 1.92 |  |  | ** |  |  | p. 5 ✓ “Messages Read \| 164.42 \| -9.31** \| -23.58**” |  |

*Why E2_TableII is the main estimate:* Main results table for the full panel.

### E3 — In T1, T1 versus C on O2, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_TableII | main | Table II, col Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 3.86 |  |  |  |  |  | -0.03** | -0.03 | difference_in_differences |  | 0.01 |  |  | ** |  |  | p. 5 ✓ “Reply Conversation Length \| 3.86 \| -0.03** \| -0.07*” |  |

*Why E3_TableII is the main estimate:* Main results table for the full panel.

### E4 — In T1, T2 versus C on O2, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_TableII | main | Table II, col Copilot Users (SE), row Reply Conversation Length | Instrumental variable difference-in-differences |  | 3.86 |  |  |  |  |  | -0.07* | -0.07 | difference_in_differences |  | 0.02 |  |  | * |  |  | p. 5 ✓ “Reply Conversation Length \| 3.86 \| -0.03** \| -0.07*” |  |

*Why E4_TableII is the main estimate:* Main results table for the full panel.

### E5 — In T1, T1 versus C on O3, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_TableII | main | Table II, col Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 13.5 |  |  |  |  |  | -0.23* | -0.23 | difference_in_differences |  | 0.08 |  |  | * |  |  | p. 5 ✓ “Reply Conversation Count \| 13.50 \| -0.23* \| -0.56*” |  |

*Why E5_TableII is the main estimate:* Main results table for the full panel.

### E6 — In T1, T2 versus C on O3, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_TableII | main | Table II, col Copilot Users (SE), row Reply Conversation Count | Instrumental variable difference-in-differences |  | 13.5 |  |  |  |  |  | -0.56* | -0.56 | difference_in_differences |  | 0.19 |  |  | * |  |  | p. 5 ✓ “Reply Conversation Count \| 13.50 \| -0.23* \| -0.56*” |  |

*Why E6_TableII is the main estimate:* Main results table for the full panel.

### E7 — In T1, T1 versus C on O4, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_TableII | main | Table II, col Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 1.16 |  |  |  |  |  | -0.04** | -0.04 | difference_in_differences | minutes | 0.01 |  |  | ** |  |  | p. 5 ✓ “Read Duration (min) \| 1.16 \| -0.04** \| -0.10**” |  |

*Why E7_TableII is the main estimate:* Main results table for the full panel.

### E8 — In T1, T2 versus C on O4, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_TableII | main | Table II, col Copilot Users (SE), row Read Duration (min) | Instrumental variable difference-in-differences |  | 1.16 |  |  |  |  |  | -0.10** | -0.1 | difference_in_differences | minutes | 0.02 |  |  | ** |  |  | p. 5 ✓ “Read Duration (min) \| 1.16 \| -0.04** \| -0.10**” |  |

*Why E8_TableII is the main estimate:* Main results table for the full panel.

### E9 — In T1, T1 versus C on O5, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_TableII | main | Table II, col Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences | log points | 0.0001 |  |  | ** |  |  | p. 5 ✓ “log(Read Duration) \| — \| -0.06** \| -0.15**” | p. 6 ✓ “A 0.06 decrease in log minutes read can be interpreted as a roughly 6% decrease.” |

*Why E9_TableII is the main estimate:* Main results table for the full panel.

### E10 — In T1, T2 versus C on O5, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_TableII | main | Table II, col Copilot Users (SE), row log(Read Duration) | Instrumental variable difference-in-differences |  |  |  |  |  |  |  | -0.15** | -0.15 | difference_in_differences | log points | 0.0002 |  |  | ** |  |  | p. 5 ✓ “log(Read Duration) \| — \| -0.06** \| -0.15**” |  |

*Why E10_TableII is the main estimate:* Main results table for the full panel.

### E11 — In T1, T1 versus C on O6, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_TableII | main | Table II, col Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 170.16 |  |  |  |  |  | -12.30** | -12.3 | difference_in_differences | minutes | 1.23 |  |  | ** |  |  | p. 5 ✓ “Total Read Duration (min) \| 170.16 \| -12.30** \| -31.16**” | p. 5 ✓ “The average worker in the control group spent 2.8 hours each week reading email and licensees spent 12 fewer minutes reading emails each week, a 7% decrease.” |

*Why E11_TableII is the main estimate:* Main results table for the full panel.

### E12 — In T1, T2 versus C on O6, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_TableII | main | Table II, col Copilot Users (SE), row Total Read Duration (min) | Instrumental variable difference-in-differences |  | 170.16 |  |  |  |  |  | -31.16** | -31.16 | difference_in_differences | minutes | 3.11 |  |  | ** |  |  | p. 5 ✓ “Total Read Duration (min) \| 170.16 \| -12.30** \| -31.16**” | p. 5 ✓ “Copilot users spent 18% less time reading email, saving more than half an hour each week.” |

*Why E12_TableII is the main estimate:* Main results table for the full panel.

### E13 — In T1, T1 versus C on O7, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_TableII | main | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 476.31 |  |  |  |  |  | -18.37** | -18.37 | difference_in_differences | minutes | 3.94 |  |  | ** |  |  | p. 5 ✓ “Time to Reply from Read Start Time (min) \| 476.31 \| -18.37** \| -46.35**” | p. 5 ✓ “Copilot licensees replied to emails 18 minutes (4%) faster on average” |

*Why E13_TableII is the main estimate:* Main results table for the full panel.

### E14 — In T1, T2 versus C on O7, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_TableII | main | Table II, col Copilot Users (SE), row Time to Reply from Read Start Time (min) | Instrumental variable difference-in-differences |  | 476.31 |  |  |  |  |  | -46.35** | -46.35 | difference_in_differences | minutes | 9.96 |  |  | ** |  |  | p. 5 ✓ “Time to Reply from Read Start Time (min) \| 476.31 \| -18.37** \| -46.35**” | p. 5 ✓ “and Copilot users replied nearly 10% faster (46 minutes).” |

*Why E14_TableII is the main estimate:* Main results table for the full panel.

### E15 — In T1, T1 versus C on O1, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_TableIII | main | Table III, col Copilot License Effect (SE) IC, row Messages Read | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 131.36 |  |  |  |  |  | -5.02* | -5.02 | difference_in_differences |  | 2.27 |  |  | * |  |  | p. 5 ✓ “Messages Read \| 131.36 \| 199.21 \| -5.02* \| -10.36**” |  |

*Why E15_TableIII is the main estimate:* Main results table for the subgroup.

### E16 — In T1, T1 versus C on O1, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_TableIII | main | Table III, col Copilot License Effect (SE) Mgr, row Messages Read | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 199.21 |  |  |  |  |  | -10.36** | -10.36 | difference_in_differences |  | 3.45 |  |  | ** |  |  | p. 5 ✓ “Messages Read \| 131.36 \| 199.21 \| -5.02* \| -10.36**” |  |

*Why E16_TableIII is the main estimate:* Main results table for the subgroup.

### E17 — In T1, T1 versus C on O5, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_TableIII | main | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.05** | -0.05 | difference_in_differences | log points | 0.02 |  |  | ** |  |  | p. 5 ✓ “log(Read Duration) \| — \| — \| -0.05** \| -0.03” |  |

*Why E17_TableIII is the main estimate:* Main results table for the subgroup.

### E18 — In T1, T1 versus C on O5, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_TableIII | main | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences | log points | 0.02 |  |  |  |  |  | p. 5 ✓ “log(Read Duration) \| — \| — \| -0.05** \| -0.03” |  |

*Why E18_TableIII is the main estimate:* Main results table for the subgroup.

### E19 — In T1, T1 versus C on O6, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_TableIII | main | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 157.33 |  |  |  |  |  | -7.91 | -7.91 | difference_in_differences | minutes | 4.04 |  |  |  |  |  | p. 5 ✓ “Total Read Duration (min) \| 157.33 \| 221.42 \| -7.91 \| -4.73” |  |

*Why E19_TableIII is the main estimate:* Main results table for the subgroup.

### E20 — In T1, T1 versus C on O6, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_TableIII | main | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 221.42 |  |  |  |  |  | -4.73 | -4.73 | difference_in_differences | minutes | 6.16 |  |  |  |  |  | p. 5 ✓ “Total Read Duration (min) \| 157.33 \| 221.42 \| -7.91 \| -4.73” |  |

*Why E20_TableIII is the main estimate:* Main results table for the subgroup.

### E21 — In T1, T1 versus C on O7, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_TableIII | main | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 434.41 |  |  |  |  |  | -44.40** | -44.4 | difference_in_differences | minutes | 13.86 |  |  | ** |  |  | p. 5 ✓ “Time to Reply from 434.41 446.27 -44.40** 6.13” | p. 6 ✓ “ICs were the primary drivers of the faster reply times, with Copilot users replying to emails 44 minutes faster on average, a 10% improvement, while managers showed no change in reply time.” |

*Why E21_TableIII is the main estimate:* Main results table for the subgroup.

### E22 — In T1, T1 versus C on O7, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_TableIII | main | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 446.27 |  |  |  |  |  | 6.13 | 6.13 | difference_in_differences | minutes | 14.0 |  |  |  |  |  | p. 5 ✓ “Time to Reply from 434.41 446.27 -44.40** 6.13” |  |

*Why E22_TableIII is the main estimate:* Main results table for the subgroup.

### E23 — In T1, T1 versus C on O8, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_TableIV | main | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 4.295 |  |  |  |  |  | 0.069* | 0.069 | difference_in_differences |  | 0.032 |  |  | * |  |  | p. 6 ✓ “Wrd, Exl, Ppt Files Edited \| 4.295 \| 0.069* \| 0.166*” | p. 6 ✓ “Copilot drives small increases in the overall number if Word, Excel, and PowerPoint files edited, 0.07 more files edited per week on average (a 1.6% increase from the mean among untreated users) for Copilot licensees” |

*Why E23_TableIV is the main estimate:* Main results table for documents for the full panel.

### E24 — In T1, T2 versus C on O8, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_TableIV | main | Table IV, col Copilot Users (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variable difference-in-differences |  | 4.295 |  |  |  |  |  | 0.166* | 0.166 | difference_in_differences |  | 0.078 |  |  | * |  |  | p. 6 ✓ “Wrd, Exl, Ppt Files Edited \| 4.295 \| 0.069* \| 0.166*” | p. 6 ✓ “and .17 more documents (3.9%) for Copilot users.” |

*Why E24_TableIV is the main estimate:* Main results table for documents for the full panel.

### E25 — In T1, T1 versus C on O9, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_TableIV | main | Table IV, col Copilot License Effect (SE), row Word Docs Created | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 0.438 |  |  |  |  |  | 0.020* | 0.02 | difference_in_differences |  | 0.008 |  |  | * |  |  | p. 6 ✓ “Word Docs Created \| 0.438 \| 0.020* \| 0.495*” |  |

*Why E25_TableIV is the main estimate:* Main results table for documents for the full panel.

### E26 — In T1, T2 versus C on O9, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_TableIV | main | Table IV, col Copilot Users (SE), row Word Docs Created | Instrumental variable difference-in-differences |  | 0.438 |  |  |  |  |  | 0.495* | 0.495 | difference_in_differences |  | 0.019 |  |  | * |  |  | p. 6 ✓ “Word Docs Created \| 0.438 \| 0.020* \| 0.495*” |  |

*Why E26_TableIV is the main estimate:* Main results table for documents for the full panel.

### E27 — In T1, T1 versus C on O10, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_TableIV | main | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 0.437 |  |  |  |  |  | 0.023** | 0.023 | difference_in_differences |  | 0.008 |  |  | ** |  |  | p. 6 ✓ “Primary Editor Word Docs \| 0.437 \| 0.023** \| 0.056**” |  |

*Why E27_TableIV is the main estimate:* Main results table for documents for the full panel.

### E28 — In T1, T2 versus C on O10, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_TableIV | main | Table IV, col Copilot Users (SE), row Primary Editor Word Docs | Instrumental variable difference-in-differences |  | 0.437 |  |  |  |  |  | 0.056** | 0.056 | difference_in_differences |  | 0.019 |  |  | ** |  |  | p. 6 ✓ “Primary Editor Word Docs \| 0.437 \| 0.023** \| 0.056**” |  |

*Why E28_TableIV is the main estimate:* Main results table for documents for the full panel.

### E29 — In T1, T1 versus C on O11, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_TableIV | main | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 0.526 |  |  |  |  |  | 0.031** | 0.031 | difference_in_differences |  | 0.008 |  |  | ** |  |  | p. 6 ✓ “Read Other’s Word Docs \| 0.526 \| 0.031** \| 0.075**” |  |

*Why E29_TableIV is the main estimate:* Main results table for documents for the full panel.

### E30 — In T1, T2 versus C on O11, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_TableIV | main | Table IV, col Copilot Users (SE), row Read Other’s Word Docs | Instrumental variable difference-in-differences |  | 0.526 |  |  |  |  |  | 0.075** | 0.075 | difference_in_differences |  | 0.021 |  |  | ** |  |  | p. 6 ✓ “Read Other’s Word Docs \| 0.526 \| 0.031** \| 0.075**” |  |

*Why E30_TableIV is the main estimate:* Main results table for documents for the full panel.

### E31 — In T1, T1 versus C on O12, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_TableIV | main | Table IV, col Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 7.505 |  |  |  |  |  | -0.477** | -0.477 | difference_in_differences | days | 0.177 |  |  | ** |  |  | p. 6 ✓ “Time to Complete (days) \| 7.505 \| -0.477** \| -0.933**” | p. 7 ✓ “On average, workers with access to Copilot complete Word documents nearly half a day faster on average, a 6% improvement” |

*Why E31_TableIV is the main estimate:* Main results table for documents for the full panel.

### E32 — In T1, T2 versus C on O12, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_TableIV | main | Table IV, col Copilot Users (SE), row Time to Complete (days) | Instrumental variable difference-in-differences |  | 7.505 |  |  |  |  |  | -0.933** | -0.933 | difference_in_differences | days | 0.346 |  |  | ** |  |  | p. 6 ✓ “Time to Complete (days) \| 7.505 \| -0.477** \| -0.933**” | p. 7 ✓ “and workers who use Copilot complete documents nearly a full day faster (12%).” |

*Why E32_TableIV is the main estimate:* Main results table for documents for the full panel.

### E33 — In T1, T1 versus C on O13, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_TableIV | main | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 0.314 |  |  |  |  |  | 0.012 | 0.012 | difference_in_differences |  | 0.006 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in ≤ 1 wk \| 0.314 \| 0.012 \| 0.029” |  |

*Why E33_TableIV is the main estimate:* Main results table for documents for the full panel.

### E34 — In T1, T2 versus C on O13, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_TableIV | main | Table IV, col Copilot Users (SE), row Completed Word Docs in ≤ 1 wk | Instrumental variable difference-in-differences |  | 0.314 |  |  |  |  |  | 0.029 | 0.029 | difference_in_differences |  | 0.015 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in ≤ 1 wk \| 0.314 \| 0.012 \| 0.029” |  |

*Why E34_TableIV is the main estimate:* Main results table for documents for the full panel.

### E35 — In T1, T1 versus C on O14, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_TableIV | main | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 0.103 |  |  |  |  |  | -0.0002 | -0.0002 | difference_in_differences |  | 0.003 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in > 1 wk \| 0.103 \| -0.0002 \| -0.0005” |  |

*Why E35_TableIV is the main estimate:* Main results table for documents for the full panel.

### E36 — In T1, T2 versus C on O14, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_TableIV | main | Table IV, col Copilot Users (SE), row Completed Word Docs in > 1 wk | Instrumental variable difference-in-differences |  | 0.103 |  |  |  |  |  | -0.0005 | -0.0005 | difference_in_differences |  | 0.006 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in > 1 wk \| 0.103 \| -0.0002 \| -0.0005” |  |

*Why E36_TableIV is the main estimate:* Main results table for documents for the full panel.

### E37 — In T1, T1 versus C on O15, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_TableV | main | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 248.67 |  |  |  |  |  | 2.38 | 2.38 | difference_in_differences | minutes | 1.32 |  |  |  |  |  | p. 7 ✓ “Total Session Duration Minutes \| 248.67 \| 2.38 \| 5.78” |  |

*Why E37_TableV is the main estimate:* Main results table for meetings for the full panel.

### E38 — In T1, T2 versus C on O15, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_TableV | main | Table V, col Copilot Users (SE), row Total Session Duration Minutes | Instrumental variable difference-in-differences |  | 248.67 |  |  |  |  |  | 5.78 | 5.78 | difference_in_differences | minutes | 3.19 |  |  |  |  |  | p. 7 ✓ “Total Session Duration Minutes \| 248.67 \| 2.38 \| 5.78” |  |

*Why E38_TableV is the main estimate:* Main results table for meetings for the full panel.

### E39 — In T1, T1 versus C on O16, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_TableV | main | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  | 10.4 |  |  |  |  |  | 0.11 | 0.11 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 7 ✓ “Total Scheduled Meetings Attended \| 10.40 \| 0.11 \| 0.26” |  |

*Why E39_TableV is the main estimate:* Main results table for meetings for the full panel.

### E40 — In T1, T2 versus C on O16, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_TableV | main | Table V, col Copilot Users (SE), row Total Scheduled Meetings Attended | Instrumental variable difference-in-differences |  | 10.4 |  |  |  |  |  | 0.26 | 0.26 | difference_in_differences |  | 0.13 |  |  |  |  |  | p. 7 ✓ “Total Scheduled Meetings Attended \| 10.40 \| 0.11 \| 0.26” |  |

*Why E40_TableV is the main estimate:* Main results table for meetings for the full panel.

### E41 — In T1, T1 versus C on O17, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41 | main | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | DiD with fixed effects |  | 1.71 |  |  |  |  |  | 0.05** | 0.05 | difference_in_differences |  | 0.01 |  |  | < 0.01 |  |  | p. 7 ✓ “Joined Scheduled Meeting 5 Min Late \| 1.71 \| 0.05** \| 0.12**” |  |

*Why est_E41 is the main estimate:* Only estimate reported for this estimand

### E42 — In T1, T2 versus C on O17, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42 | main | Table V, col Copilot Users (SE), row Joined Scheduled Meeting 5 Min Late | IV-DiD with fixed effects |  | 1.71 |  |  |  |  |  | 0.12** | 0.12 | difference_in_differences |  | 0.03 |  |  | < 0.01 |  |  | p. 7 ✓ “Joined Scheduled Meeting 5 Min Late \| 1.71 \| 0.05** \| 0.12**” |  |

*Why est_E42 is the main estimate:* Only estimate reported for this estimand

### E43 — In T1, T1 versus C on O18, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43 | main | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | DiD with fixed effects |  | 1.72 |  |  |  |  |  | 0.04** | 0.04 | difference_in_differences |  | 0.01 |  |  | < 0.01 |  |  | p. 7 ✓ “Left Scheduled Meeting 10 Min Early \| 1.72 \| 0.04** \| 0.11**” |  |

*Why est_E43 is the main estimate:* Only estimate reported for this estimand

### E44 — In T1, T2 versus C on O18, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44 | main | Table V, col Copilot Users (SE), row Left Scheduled Meeting 10 Min Early | IV-DiD with fixed effects |  | 1.72 |  |  |  |  |  | 0.11** | 0.11 | difference_in_differences |  | 0.03 |  |  | < 0.01 |  |  | p. 7 ✓ “Left Scheduled Meeting 10 Min Early \| 1.72 \| 0.04** \| 0.11**” |  |

*Why est_E44 is the main estimate:* Only estimate reported for this estimand

### E45 — In T1, T1 versus C on O15, for Positive Firms

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45 | main | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms | DiD with fixed effects |  | 200.83 |  |  |  |  |  | 26.52** | 26.52 | difference_in_differences | minutes | 3.94 |  |  | < 0.01 |  |  | p. 8 ✓ “Total Session Duration Minutes 200.83 26.52** - Positive Firms (3” | p. 8 ✓ “Workers at the six firms that showed statistically significant increases in average meeting time spent 26 minutes more in meeting each week, a 13% increase from their own pre-experiment mean.” |

*Why est_E45 is the main estimate:* Only estimate reported for this estimand

### E46 — In T1, T1 versus C on O15, for Negative Firms

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46 | main | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms | DiD with fixed effects |  | 267.28 |  |  |  |  |  | -25.19** | -25.19 | difference_in_differences | minutes | 4.29 |  |  | < 0.01 |  |  | p. 8 ✓ “Total Session Duration Minutes - Negative Firms \| 267.28 \| -25.19**” | p. 8 ✓ “Workers at firms that experienced significant decreases overall spent 25 minutes less per week, a 9% fall.” |

*Why est_E46 is the main estimate:* Only estimate reported for this estimand

### E47 — In T1, T1 versus C on O1, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Messages Read | DiD with fixed effects |  |  |  |  |  |  |  | -6.04** | -6.04 | difference_in_differences |  | 1.82 |  |  | < 0.01 |  |  | p. 10 ✓ “Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36)” |  |

*Why est_E47 is the main estimate:* Only estimate reported for this estimand

### E48 — In T1, T2 versus C on O1, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48 | main | Table VII, col Telecommunications Copilot User (SE), row Messages Read | IV-DiD with fixed effects |  |  |  |  |  |  |  | -13.82** | -13.82 | difference_in_differences |  | 4.16 |  |  | < 0.01 |  |  | p. 10 ✓ “Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36)” |  |

*Why est_E48 is the main estimate:* Only estimate reported for this estimand

### E49 — In T1, T1 versus C on O2, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Length | DiD with fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11)” |  |

*Why est_E49 is the main estimate:* Only estimate reported for this estimand

### E50 — In T1, T2 versus C on O2, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50 | main | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Length | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.04 | 0.04 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11)” |  |

*Why est_E50 is the main estimate:* Only estimate reported for this estimand

### E51 — In T1, T1 versus C on O3, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Count | DiD with fixed effects |  |  |  |  |  |  |  | 0.05 | 0.05 | difference_in_differences |  | 0.2 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07)” |  |

*Why est_E51 is the main estimate:* Only estimate reported for this estimand

### E52 — In T1, T2 versus C on O3, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52 | main | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Count | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.11 | 0.11 | difference_in_differences |  | 0.45 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07)” |  |

*Why est_E52 is the main estimate:* Only estimate reported for this estimand

### E53 — In T1, T1 versus C on O4, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Read Duration (min) | DiD with fixed effects |  |  |  |  |  |  |  | -0.05** | -0.05 | difference_in_differences | minutes | 0.02 |  |  | < 0.01 |  |  | p. 10 ✓ “Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11)” |  |

*Why est_E53 is the main estimate:* Only estimate reported for this estimand

### E54 — In T1, T2 versus C on O4, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54 | main | Table VII, col Telecommunications Copilot User (SE), row Read Duration (min) | IV-DiD with fixed effects |  |  |  |  |  |  |  | -0.13** | -0.13 | difference_in_differences | minutes | 0.04 |  |  | < 0.01 |  |  | p. 10 ✓ “Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11)” |  |

*Why est_E54 is the main estimate:* Only estimate reported for this estimand

### E55 — In T1, T1 versus C on O5, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55 | main | Table VII, col Telecommunications Copilot License Effect (SE), row log(Read Duration) | DiD with fixed effects |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences |  | 0.014 |  |  | < 0.01 |  |  | p. 10 ✓ “log(Read Duration) \| -0.06** (0.014) \| -0.14** (0.03) \| -0.04* (0.02) \| -0.11* (0.05) \| -0.07** (0.02) \| -0.16** (0.04) \| -0.04 (0.02) \| -0.15 (0.08)” |  |

*Why est_E55 is the main estimate:* Only estimate reported for this estimand

### E56 — In T1, T2 versus C on O5, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56 | main | Table VII, col Telecommunications Copilot User (SE), row log(Read Duration) | IV-DiD with fixed effects |  |  |  |  |  |  |  | -0.14** | -0.14 | difference_in_differences |  | 0.03 |  |  | < 0.01 |  |  | p. 10 ✓ “log(Read Duration) \| -0.06** (0.014) \| -0.14** (0.03) \| -0.04* (0.02) \| -0.11* (0.05) \| -0.07** (0.02) \| -0.16** (0.04) \| -0.04 (0.02) \| -0.15 (0.08)” |  |

*Why est_E56 is the main estimate:* Only estimate reported for this estimand

### E57 — In T1, T1 versus C on O6, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Total Read Duration (min) | DiD with fixed effects |  |  |  |  |  |  |  | -10.95** | -10.95 | difference_in_differences | minutes | 2.84 |  |  | < 0.01 |  |  | p. 10 ✓ “Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48)” |  |

*Why est_E57 is the main estimate:* Only estimate reported for this estimand

### E58 — In T1, T2 versus C on O6, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58 | main | Table VII, col Telecommunications Copilot User (SE), row Total Read Duration (min) | IV-DiD with fixed effects |  |  |  |  |  |  |  | -25.07** | -25.07 | difference_in_differences | minutes | 6.52 |  |  | < 0.01 |  |  | p. 10 ✓ “Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48)” |  |

*Why est_E58 is the main estimate:* Only estimate reported for this estimand

### E59 — In T1, T1 versus C on O7, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | DiD with fixed effects |  |  |  |  |  |  |  | -22.48* | -22.48 | difference_in_differences | minutes | 9.1 |  |  | < 0.05 |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35)” |  |

*Why est_E59 is the main estimate:* Only estimate reported for this estimand

### E60 — In T1, T2 versus C on O7, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60 | main | Table VII, col Telecommunications Copilot User (SE), row Time to Reply from Read Start Time (min) | IV-DiD with fixed effects |  |  |  |  |  |  |  | -51.21* | -51.21 | difference_in_differences | minutes | 20.7 |  |  | < 0.05 |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35)” |  |

*Why est_E60 is the main estimate:* Only estimate reported for this estimand

### E61 — In T1, T1 versus C on O15, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Total Session Duration (min) | DiD with fixed effects |  |  |  |  |  |  |  | 7.43 | 7.43 | difference_in_differences | minutes | 3.76 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74)” |  |

*Why est_E61 is the main estimate:* Only estimate reported for this estimand

### E62 — In T1, T2 versus C on O15, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62 | main | Table VII, col Telecommunications Copilot User (SE), row Total Session Duration (min) | IV-DiD with fixed effects |  |  |  |  |  |  |  | 16.51 | 16.51 | difference_in_differences | minutes | 8.32 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74)” |  |

*Why est_E62 is the main estimate:* Only estimate reported for this estimand

### E63 — In T1, T1 versus C on O16, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Total Scheduled Meetings Attended | DiD with fixed effects |  |  |  |  |  |  |  | 0.36* | 0.36 | difference_in_differences |  | 0.16 |  |  | < 0.05 |  |  | p. 10 ✓ “Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52)” |  |

*Why est_E63 is the main estimate:* Only estimate reported for this estimand

### E64 — In T1, T2 versus C on O16, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64 | main | Table VII, col Telecommunications Copilot User (SE), row Total Scheduled Meetings Attended | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.81* | 0.81 | difference_in_differences |  | 0.35 |  |  | < 0.05 |  |  | p. 10 ✓ “Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52)” |  |

*Why est_E64 is the main estimate:* Only estimate reported for this estimand

### E65 — In T1, T1 versus C on O17, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | DiD with fixed effects |  |  |  |  |  |  |  | 0.05 | 0.05 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14)” |  |

*Why est_E65 is the main estimate:* Only estimate reported for this estimand

### E66 — In T1, T2 versus C on O17, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66 | main | Table VII, col Telecommunications Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.10 | 0.1 | difference_in_differences |  | 0.08 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14)” |  |

*Why est_E66 is the main estimate:* Only estimate reported for this estimand

### E67 — In T1, T1 versus C on O18, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E67 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | DiD with fixed effects |  |  |  |  |  |  |  | 0.08 | 0.08 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14)” |  |

*Why est_E67 is the main estimate:* Only estimate reported for this estimand

### E68 — In T1, T2 versus C on O18, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68 | main | Table VII, col Telecommunications Copilot User (SE), row Left Scheduled Meeting 10 Min Early | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.17 | 0.17 | difference_in_differences |  | 0.09 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14)” |  |

*Why est_E68 is the main estimate:* Only estimate reported for this estimand

### E69 — In T1, T1 versus C on O8, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | DiD with fixed effects |  |  |  |  |  |  |  | 0.14 | 0.14 | difference_in_differences |  | 0.08 |  |  |  |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33)” |  |

*Why est_E69 is the main estimate:* Only estimate reported for this estimand

### E70 — In T1, T2 versus C on O8, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70 | main | Table VII, col Telecommunications Copilot User (SE), row Wrd, Exl, Ppt Files Edited | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.31 | 0.31 | difference_in_differences |  | 0.17 |  |  |  |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33)” |  |

*Why est_E70 is the main estimate:* Only estimate reported for this estimand

### E71 — In T1, T1 versus C on O9, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Word Docs Created | DiD with fixed effects |  |  |  |  |  |  |  | 0.005 | 0.005 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11)” |  |

*Why est_E71 is the main estimate:* Only estimate reported for this estimand

### E72 — In T1, T2 versus C on O9, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72 | main | Table VII, col Telecommunications Copilot User (SE), row Word Docs Created | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.011 | 0.011 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11)” |  |

*Why est_E72 is the main estimate:* Only estimate reported for this estimand

### E73 — In T1, T1 versus C on O10, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Primary Editor Word Docs | DiD with fixed effects |  |  |  |  |  |  |  | 0.007 | 0.007 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11)” |  |

*Why est_E73 is the main estimate:* Only estimate reported for this estimand

### E74 — In T1, T2 versus C on O10, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74 | main | Table VII, col Telecommunications Copilot User (SE), row Primary Editor Word Docs | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11)” |  |

*Why est_E74 is the main estimate:* Only estimate reported for this estimand

### E75 — In T1, T1 versus C on O11, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Read Others’ Word Docs | DiD with fixed effects |  |  |  |  |  |  |  | 0.04* | 0.04 | difference_in_differences |  | 0.02 |  |  | < 0.05 |  |  | p. 10 ✓ “Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12)” |  |

*Why est_E75 is the main estimate:* Only estimate reported for this estimand

### E76 — In T1, T2 versus C on O11, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76 | main | Table VII, col Telecommunications Copilot User (SE), row Read Others’ Word Docs | IV-DiD with fixed effects |  |  |  |  |  |  |  | 0.09* | 0.09 | difference_in_differences |  | 0.04 |  |  | < 0.05 |  |  | p. 10 ✓ “Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12)” |  |

*Why est_E76 is the main estimate:* Only estimate reported for this estimand

### E77 — In T1, T1 versus C on O12, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Complete (days) | DiD with fixed effects |  |  |  |  |  |  |  | -1.11* | -1.11 | difference_in_differences | days | 0.46 |  |  | < 0.05 |  |  | p. 10 ✓ “Time to Complete (days) \| -1.11* (0.46) \| -1.97* (0.82) \| 0.13 (0.46) \| 0.28 (0.98) \| -0.94 (0.50) \| -1.64 (0.87) \| -0.18 (0.60) \| -0.58 (1.92)” |  |

*Why est_E77 is the main estimate:* Only estimate reported for this estimand

### E78 — In T1, T2 versus C on O12, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E78 | main | Table VII, col Telecommunications Copilot User (SE), row Time to Complete (days) | IV-DiD with fixed effects |  |  |  |  |  |  |  | -1.97* | -1.97 | difference_in_differences | days | 0.82 |  |  | < 0.05 |  |  | p. 10 ✓ “Time to Complete (days) \| -1.11* (0.46) \| -1.97* (0.82) \| 0.13 (0.46) \| 0.28 (0.98) \| -0.94 (0.50) \| -1.64 (0.87) \| -0.18 (0.60) \| -0.58 (1.92)” |  |

*Why est_E78 is the main estimate:* Only estimate reported for this estimand

### E79 — In T1, T1 versus C on O13, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E79 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in≤1 wk | DiD with fixed effects |  |  |  |  |  |  |  | -0.009 | -0.009 | difference_in_differences |  | 0.014 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09)” |  |

*Why est_E79 is the main estimate:* Only estimate reported for this estimand

### E80 — In T1, T2 versus C on O13, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80 | main | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in≤1 wk | IV-DiD with fixed effects |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09)” |  |

*Why est_E80 is the main estimate:* Only estimate reported for this estimand

### E81 — In T1, T1 versus C on O14, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in>1 wk | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.008 | -0.008 | mean_difference |  | 0.006 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04) \|” |  |

*Why E81 is the main estimate:* Appendix table by industry

### E82 — In T1, T2 versus C on O14, for Telecommunications

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82 | main | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in>1 wk | IV with assignment as instrument |  |  |  |  |  |  |  | -0.02 | -0.02 | mean_difference |  | 0.013 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04) \|” |  |

*Why E82 is the main estimate:* Appendix table by industry

### E83 — In T1, T1 versus C on O1, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83 | main | Table VII, col Professional Services Copilot License Effect (SE), row Messages Read | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -8.13** | -8.13 | mean_difference |  | 1.8 |  |  | ** |  |  | p. 10 ✓ “\| Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36) \|” |  |

*Why E83 is the main estimate:* Appendix table by industry

### E84 — In T1, T2 versus C on O1, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84 | main | Table VII, col Professional Services Copilot User (SE), row Messages Read | IV with assignment as instrument |  |  |  |  |  |  |  | -22.53** | -22.53 | mean_difference |  | 4.99 |  |  | ** |  |  | p. 10 ✓ “\| Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36) \|” |  |

*Why E84 is the main estimate:* Appendix table by industry

### E85 — In T1, T1 versus C on O2, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85 | main | Table VII, col Professional Services Copilot License Effect (SE), row Reply Conversation Length | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.07* | -0.07 | mean_difference |  | 0.03 |  |  | * |  |  | p. 10 ✓ “\| Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11) \|” |  |

*Why E85 is the main estimate:* Appendix table by industry

### E86 — In T1, T2 versus C on O2, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86 | main | Table VII, col Professional Services Copilot User (SE), row Reply Conversation Length | IV with assignment as instrument |  |  |  |  |  |  |  | -0.18* | -0.18 | mean_difference |  | 0.07 |  |  | * |  |  | p. 10 ✓ “\| Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11) \|” |  |

*Why E86 is the main estimate:* Appendix table by industry

### E87 — In T1, T1 versus C on O3, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87 | main | Table VII, col Professional Services Copilot License Effect (SE), row Reply Conversation Count | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.18 | -0.18 | mean_difference |  | 0.21 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07) \|” |  |

*Why E87 is the main estimate:* Appendix table by industry

### E88 — In T1, T2 versus C on O3, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88 | main | Table VII, col Professional Services Copilot User (SE), row Reply Conversation Count | IV with assignment as instrument |  |  |  |  |  |  |  | -0.51 | -0.51 | mean_difference |  | 0.59 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07) \|” |  |

*Why E88 is the main estimate:* Appendix table by industry

### E89 — In T1, T1 versus C on O4, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89 | main | Table VII, col Professional Services Copilot License Effect (SE), row Read Duration (min) | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.010 | -0.01 | mean_difference |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11) \|” |  |

*Why E89 is the main estimate:* Appendix table by industry

### E90 — In T1, T2 versus C on O4, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90 | main | Table VII, col Professional Services Copilot User (SE), row Read Duration (min) | IV with assignment as instrument |  |  |  |  |  |  |  | -0.03 | -0.03 | mean_difference |  | 0.06 |  |  |  |  |  | p. 10 ✓ “\| Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11) \|” |  |

*Why E90 is the main estimate:* Appendix table by industry

### E91 — In T1, T1 versus C on O5, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91 | main | Table VII, col Professional Services Copilot License Effect (SE), row log(Read Duration) | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.04* | -0.04 | mean_difference |  | 0.02 |  |  | * |  |  | p. 10 ✓ “\| log(Read Duration) \| -0.06** (0.014) \| -0.14** (0.03) \| -0.04* (0.02) \| -0.11* (0.05) \| -0.07** (0.02) \| -0.16** (0.04) \| -0.04 (0.02) \| -0.15 (0.08) \|” |  |

*Why E91 is the main estimate:* Appendix table by industry

### E92 — In T1, T2 versus C on O5, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92 | main | Table VII, col Professional Services Copilot User (SE), row log(Read Duration) | IV with assignment as instrument |  |  |  |  |  |  |  | -0.11* | -0.11 | mean_difference |  | 0.05 |  |  | * |  |  | p. 10 ✓ “\| log(Read Duration) \| -0.06** (0.014) \| -0.14** (0.03) \| -0.04* (0.02) \| -0.11* (0.05) \| -0.07** (0.02) \| -0.16** (0.04) \| -0.04 (0.02) \| -0.15 (0.08) \|” |  |

*Why E92 is the main estimate:* Appendix table by industry

### E93 — In T1, T1 versus C on O6, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93 | main | Table VII, col Professional Services Copilot License Effect (SE), row Total Read Duration (min) | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -6.68* | -6.68 | mean_difference |  | 3.19 |  |  | * |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48) \|” |  |

*Why E93 is the main estimate:* Appendix table by industry

### E94 — In T1, T2 versus C on O6, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94 | main | Table VII, col Professional Services Copilot User (SE), row Total Read Duration (min) | IV with assignment as instrument |  |  |  |  |  |  |  | -18.51* | -18.51 | mean_difference |  | 8.81 |  |  | * |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48) \|” |  |

*Why E94 is the main estimate:* Appendix table by industry

### E95 — In T1, T1 versus C on O7, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95 | main | Table VII, col Professional Services Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -35.49** | -35.49 | mean_difference |  | 11.23 |  |  | ** |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35) \|” |  |

*Why E95 is the main estimate:* Appendix table by industry

### E96 — In T1, T2 versus C on O7, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96 | main | Table VII, col Professional Services Copilot User (SE), row Time to Reply from Read Start Time (min) | IV with assignment as instrument |  |  |  |  |  |  |  | -95.24** | -95.24 | mean_difference |  | 30.25 |  |  | ** |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35) \|” |  |

*Why E96 is the main estimate:* Appendix table by industry

### E97 — In T1, T1 versus C on O15, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97 | main | Table VII, col Professional Services Copilot License Effect (SE), row Total Session Duration (min) | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -7.89* | -7.89 | mean_difference |  | 3.55 |  |  | * |  |  | p. 10 ✓ “\| Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74) \|” |  |

*Why E97 is the main estimate:* Appendix table by industry

### E98 — In T1, T2 versus C on O15, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98 | main | Table VII, col Professional Services Copilot User (SE), row Total Session Duration (min) | IV with assignment as instrument |  |  |  |  |  |  |  | -21.92* | -21.92 | mean_difference |  | 9.93 |  |  | * |  |  | p. 10 ✓ “\| Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74) \|” |  |

*Why E98 is the main estimate:* Appendix table by industry

### E99 — In T1, T1 versus C on O16, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99 | main | Table VII, col Professional Services Copilot License Effect (SE), row Total Scheduled Meetings Attended | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.24 | -0.24 | mean_difference |  | 0.15 |  |  |  |  |  | p. 10 ✓ “\| Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52) \|” |  |

*Why E99 is the main estimate:* Appendix table by industry

### E100 — In T1, T2 versus C on O16, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100 | main | Table VII, col Professional Services Copilot User (SE), row Total Scheduled Meetings Attended | IV with assignment as instrument |  |  |  |  |  |  |  | -0.66 | -0.66 | mean_difference |  | 0.41 |  |  |  |  |  | p. 10 ✓ “\| Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52) \|” |  |

*Why E100 is the main estimate:* Appendix table by industry

### E101 — In T1, T1 versus C on O17, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E101 | main | Table VII, col Professional Services Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.004 | -0.004 | mean_difference |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14) \|” |  |

*Why E101 is the main estimate:* Appendix table by industry

### E102 — In T1, T2 versus C on O17, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E102 | main | Table VII, col Professional Services Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | IV with assignment as instrument |  |  |  |  |  |  |  | -0.011 | -0.011 | mean_difference |  | 0.08 |  |  |  |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14) \|” |  |

*Why E102 is the main estimate:* Appendix table by industry

### E103 — In T1, T1 versus C on O18, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103 | main | Table VII, col Professional Services Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | DiD with individual and time fixed effects |  |  |  |  |  |  |  | 0.007 | 0.007 | mean_difference |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14) \|” |  |

*Why E103 is the main estimate:* Appendix table by industry

### E104 — In T1, T2 versus C on O18, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104 | main | Table VII, col Professional Services Copilot User (SE), row Left Scheduled Meeting 10 Min Early | IV with assignment as instrument |  |  |  |  |  |  |  | 0.02 | 0.02 | mean_difference |  | 0.08 |  |  |  |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14) \|” |  |

*Why E104 is the main estimate:* Appendix table by industry

### E105 — In T1, T1 versus C on O8, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105 | main | Table VII, col Professional Services Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | DiD with individual and time fixed effects |  |  |  |  |  |  |  | 0.10 | 0.1 | mean_difference |  | 0.1 |  |  |  |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33) \|” |  |

*Why E105 is the main estimate:* Appendix table by industry

### E106 — In T1, T2 versus C on O8, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106 | main | Table VII, col Professional Services Copilot User (SE), row Wrd, Exl, Ppt Files Edited | IV with assignment as instrument |  |  |  |  |  |  |  | 0.29 | 0.29 | mean_difference |  | 0.26 |  |  |  |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33) \|” |  |

*Why E106 is the main estimate:* Appendix table by industry

### E107 — In T1, T1 versus C on O9, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107 | main | Table VII, col Professional Services Copilot License Effect (SE), row Word Docs Created | DiD with individual and time fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | mean_difference |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11) \|” |  |

*Why E107 is the main estimate:* Appendix table by industry

### E108 — In T1, T2 versus C on O9, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108 | main | Table VII, col Professional Services Copilot User (SE), row Word Docs Created | IV with assignment as instrument |  |  |  |  |  |  |  | 0.05 | 0.05 | mean_difference |  | 0.07 |  |  |  |  |  | p. 10 ✓ “\| Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11) \|” |  |

*Why E108 is the main estimate:* Appendix table by industry

### E109 — In T1, T1 versus C on O10, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E109 | main | Table VII, col Professional Services Copilot License Effect (SE), row Primary Editor Word Docs | DiD with individual and time fixed effects |  |  |  |  |  |  |  | 0.008 | 0.008 | mean_difference |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11) \|” |  |

*Why E109 is the main estimate:* Appendix table by industry

### E110 — In T1, T2 versus C on O10, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E110 | main | Table VII, col Professional Services Copilot User (SE), row Primary Editor Word Docs | IV with assignment as instrument |  |  |  |  |  |  |  | 0.02 | 0.02 | mean_difference |  | 0.07 |  |  |  |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11) \|” |  |

*Why E110 is the main estimate:* Appendix table by industry

### E111 — In T1, T1 versus C on O11, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111 | main | Table VII, col Professional Services Copilot License Effect (SE), row Read Others’ Word Docs | DiD with individual and time fixed effects |  |  |  |  |  |  |  | 0.06 | 0.06 | mean_difference |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12) \|” |  |

*Why E111 is the main estimate:* Appendix table by industry

### E112 — In T1, T2 versus C on O11, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112 | main | Table VII, col Professional Services Copilot User (SE), row Read Others’ Word Docs | IV with assignment as instrument |  |  |  |  |  |  |  | 0.16 | 0.16 | mean_difference |  | 0.08 |  |  |  |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12) \|” |  |

*Why E112 is the main estimate:* Appendix table by industry

### E113 — In T1, T1 versus C on O12, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E113 | main | Table VII, col Professional Services Copilot License Effect (SE), row Time to Complete (days) | DiD with individual and time fixed effects |  |  |  |  |  |  |  | 0.13 | 0.13 | mean_difference |  | 0.46 |  |  |  |  |  | p. 10 ✓ “\| Time to Complete (days) \| -1.11* (0.46) \| -1.97* (0.82) \| 0.13 (0.46) \| 0.28 (0.98) \| -0.94 (0.50) \| -1.64 (0.87) \| -0.18 (0.60) \| -0.58 (1.92) \|” |  |

*Why E113 is the main estimate:* Appendix table by industry

### E114 — In T1, T2 versus C on O12, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114 | main | Table VII, col Professional Services Copilot User (SE), row Time to Complete (days) | IV with assignment as instrument |  |  |  |  |  |  |  | 0.28 | 0.28 | mean_difference |  | 0.98 |  |  |  |  |  | p. 10 ✓ “\| Time to Complete (days) \| -1.11* (0.46) \| -1.97* (0.82) \| 0.13 (0.46) \| 0.28 (0.98) \| -0.94 (0.50) \| -1.64 (0.87) \| -0.18 (0.60) \| -0.58 (1.92) \|” |  |

*Why E114 is the main estimate:* Appendix table by industry

### E115 — In T1, T1 versus C on O13, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E115 | main | Table VII, col Professional Services Copilot License Effect (SE), row Completed Word Docs in≤1 wk | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -0.009 | -0.009 | mean_difference |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09) \|” |  |

*Why E115 is the main estimate:* Appendix table by industry

### E116 — In T1, T2 versus C on O13, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E116 | main | Table VII, col Professional Services Copilot User (SE), row Completed Word Docs in≤1 wk | IV with assignment as instrument |  |  |  |  |  |  |  | -0.03 | -0.03 | mean_difference |  | 0.05 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09) \|” |  |

*Why E116 is the main estimate:* Appendix table by industry

### E117 — In T1, T1 versus C on O14, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E117 | main | Table VII, col Professional Services Copilot License Effect (SE), row Completed Word Docs in>1 wk | DiD with individual and time fixed effects |  |  |  |  |  |  |  | 0.003 | 0.003 | mean_difference |  | 0.009 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04) \|” |  |

*Why E117 is the main estimate:* Appendix table by industry

### E118 — In T1, T2 versus C on O14, for Professional Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E118 | main | Table VII, col Professional Services Copilot User (SE), row Completed Word Docs in>1 wk | IV with assignment as instrument |  |  |  |  |  |  |  | 0.007 | 0.007 | mean_difference |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04) \|” |  |

*Why E118 is the main estimate:* Appendix table by industry

### E119 — In T1, T1 versus C on O1, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E119 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Messages Read | DiD with individual and time fixed effects |  |  |  |  |  |  |  | -9.53** | -9.53 | mean_difference |  | 2.42 |  |  | ** |  |  | p. 10 ✓ “\| Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36) \|” |  |

*Why E119 is the main estimate:* Appendix table by industry

### E120 — In T1, T2 versus C on O1, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E120 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Messages Read | IV with assignment as instrument |  |  |  |  |  |  |  | -22.56** | -22.56 | mean_difference |  | 5.72 |  |  | ** |  |  | p. 10 ✓ “\| Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36) \|” |  |

*Why E120 is the main estimate:* Appendix table by industry

### E121 — In T1, T1 versus C on O2, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.04 | -0.04 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11) \|” |  |

*Why est_1 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E122 — In T1, T2 versus C on O2, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Reply Conversation Length | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.09 | -0.09 | difference_in_differences |  | 0.07 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11) \|” |  |

*Why est_2 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E123 — In T1, T1 versus C on O3, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.41 | -0.41 | difference_in_differences |  | 0.22 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07) \|” |  |

*Why est_3 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E124 — In T1, T2 versus C on O3, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Reply Conversation Count | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.93 | -0.93 | difference_in_differences |  | 0.51 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07) \|” |  |

*Why est_4 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E125 — In T1, T1 versus C on O4, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.04 | -0.04 | difference_in_differences | minutes | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11) \|” |  |

*Why est_5 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E126 — In T1, T2 versus C on O4, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Read Duration (min) | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.09 | -0.09 | difference_in_differences | minutes | 0.05 |  |  |  |  |  | p. 10 ✓ “\| Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11) \|” |  |

*Why est_6 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E127 — In T1, T1 versus C on O5, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.07** | -0.07 | difference_in_differences | log points | 0.02 |  |  | ** |  |  | p. 10 ✓ “\| log(Read Duration) \| -0.06** (0.014) \| -0.14** (0.03) \| -0.04* (0.02) \| -0.11* (0.05) \| -0.07** (0.02) \| -0.16** (0.04) \| -0.04 (0.02) \| -0.15 (0.08) \|” |  |

*Why est_7 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E128 — In T1, T2 versus C on O5, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table VII, col Banking and Financial Services Copilot User (SE), row log(Read Duration) | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.16** | -0.16 | difference_in_differences | log points | 0.04 |  |  | ** |  |  | p. 10 ✓ “log(Read Duration) -0.06** (0.014) -0.14** (0.03) -0.04* (0.02) -0.11* (0.05) -0.07** (0.02) -0.16** (0.04) -0.04 (0.02) -0.15 (0.08” |  |

*Why est_8 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E129 — In T1, T1 versus C on O6, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -12.55** | -12.55 | difference_in_differences | minutes | 4.27 |  |  | ** |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48) \|” |  |

*Why est_9 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E130 — In T1, T2 versus C on O6, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Total Read Duration (min) | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -29.74** | -29.74 | difference_in_differences | minutes | 10.09 |  |  | ** |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48) \|” |  |

*Why est_10 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E131 — In T1, T1 versus C on O7, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -29.90* | -29.9 | difference_in_differences | minutes | 11.78 |  |  | * |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35) \|” |  |

*Why est_11 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E132 — In T1, T2 versus C on O7, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -71.64* | -71.64 | difference_in_differences | minutes | 28.24 |  |  | * |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35) \|” |  |

*Why est_12 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E133 — In T1, T1 versus C on O15, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Session Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 6.43 | 6.43 | difference_in_differences | minutes | 4.03 |  |  |  |  |  | p. 10 ✓ “\| Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74) \|” |  |

*Why est_13 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E134 — In T1, T2 versus C on O15, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Total Session Duration (min) | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 14.71 | 14.71 | difference_in_differences | minutes | 9.19 |  |  |  |  |  | p. 10 ✓ “\| Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74) \|” |  |

*Why est_14 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E135 — In T1, T1 versus C on O16, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.30 | 0.3 | difference_in_differences |  | 0.17 |  |  |  |  |  | p. 10 ✓ “\| Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52) \|” |  |

*Why est_15 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E136 — In T1, T2 versus C on O16, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Total Scheduled Meetings Attended | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.68 | 0.68 | difference_in_differences |  | 0.39 |  |  |  |  |  | p. 10 ✓ “\| Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52) \|” |  |

*Why est_16 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E137 — In T1, T1 versus C on O17, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.08* | 0.08 | difference_in_differences |  | 0.04 |  |  | * |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14) \|” |  |

*Why est_17 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E138 — In T1, T2 versus C on O17, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.17* | 0.17 | difference_in_differences |  | 0.08 |  |  | * |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14) \|” |  |

*Why est_18 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E139 — In T1, T1 versus C on O18, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.07 | 0.07 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14) \|” |  |

*Why est_19 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E140 — In T1, T2 versus C on O18, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.15 | 0.15 | difference_in_differences |  | 0.09 |  |  |  |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14) \|” |  |

*Why est_20 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E141 — In T1, T1 versus C on O8, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences |  | 0.09 |  |  |  |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33) \|” |  |

*Why est_21 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E142 — In T1, T2 versus C on O8, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.06 | -0.06 | difference_in_differences |  | 0.2 |  |  |  |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33) \|” |  |

*Why est_22 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E143 — In T1, T1 versus C on O9, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Word Docs Created | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.004 | -0.004 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11) \|” |  |

*Why est_23 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E144 — In T1, T2 versus C on O9, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Word Docs Created | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.008 | -0.008 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✓ “\| Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11) \|” |  |

*Why est_24 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E145 — In T1, T1 versus C on O10, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.008 | 0.008 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11) \|” |  |

*Why est_25 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E146 — In T1, T2 versus C on O10, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Primary Editor Word Docs | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11) \|” |  |

*Why est_26 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E147 — In T1, T1 versus C on O11, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Read Others’ Word Docs | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12) \|” |  |

*Why est_27 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E148 — In T1, T2 versus C on O11, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Read Others’ Word Docs | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.05 | -0.05 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12) \|” |  |

*Why est_28 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E149 — In T1, T1 versus C on O12, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.94 | -0.94 | difference_in_differences | days | 0.5 |  |  |  |  |  | p. 10 ✓ “\| Time to Complete (days) \| -1.11* (0.46) \| -1.97* (0.82) \| 0.13 (0.46) \| 0.28 (0.98) \| -0.94 (0.50) \| -1.64 (0.87) \| -0.18 (0.60) \| -0.58 (1.92) \|” |  |

*Why est_29 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E150 — In T1, T2 versus C on O12, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Time to Complete (days) | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -1.64 | -1.64 | difference_in_differences | days | 0.87 |  |  |  |  |  | p. 10 ✓ “Time to Complete (days) -1.11* (0.46) -1.97* (0.82) 0.13 (0.46) 0.28 (0.98) -0.94 (0.50) -1.64 (0.87) -0.18 (0.60) -0.58 (1.92” |  |

*Why est_30 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E151 — In T1, T1 versus C on O13, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Completed Word Docs in≤1 wk | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09) \|” |  |

*Why est_31 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E152 — In T1, T2 versus C on O13, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Completed Word Docs in≤1 wk | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.04 | 0.04 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09) \|” |  |

*Why est_32 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E153 — In T1, T1 versus C on O14, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Completed Word Docs in>1 wk | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.008 | -0.008 | difference_in_differences |  | 0.007 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04) \|” |  |

*Why est_33 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E154 — In T1, T2 versus C on O14, for Banking and Financial Services

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table VII, col Banking and Financial Services Copilot User (SE), row Completed Word Docs in>1 wk | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04) \|” |  |

*Why est_34 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E155 — In T1, T1 versus C on O1, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Messages Read | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -1.18 | -1.18 | difference_in_differences |  | 2.49 |  |  |  |  |  | p. 10 ✓ “\| Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36) \|” |  |

*Why est_35 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E156 — In T1, T2 versus C on O1, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Messages Read | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -4.94 | -4.94 | difference_in_differences |  | 10.36 |  |  |  |  |  | p. 10 ✓ “\| Messages Read \| -6.04** (1.82) \| -13.82** (4.16) \| -8.13** (1.80) \| -22.53** (4.99) \| -9.53** (2.42) \| -22.56** (5.72) \| -1.18 (2.49) \| -4.94 (10.36) \|” |  |

*Why est_36 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E157 — In T1, T1 versus C on O2, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11) \|” |  |

*Why est_37 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E158 — In T1, T2 versus C on O2, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Reply Conversation Length | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.07 | -0.07 | difference_in_differences |  | 0.11 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Length \| 0.02 (0.03) \| 0.04 (0.05) \| -0.07* (0.03) \| -0.18* (0.07) \| -0.04 (0.03) \| -0.09 (0.07) \| -0.02 (0.03) \| -0.07 (0.11) \|” |  |

*Why est_38 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E159 — In T1, T1 versus C on O3, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.05 | -0.05 | difference_in_differences |  | 0.28 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07) \|” |  |

*Why est_39 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E160 — In T1, T2 versus C on O3, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Reply Conversation Count | Difference-in-differences IV with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.18 | -0.18 | difference_in_differences |  | 1.07 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| 0.05 (0.20) \| 0.11 (0.45) \| -0.18 (0.21) \| -0.51 (0.59) \| -0.41 (0.22) \| -0.93 (0.51) \| -0.05 (0.28) \| -0.18 (1.07) \|” |  |

*Why est_40 is the main estimate:* Appendix table reporting industry subgroup analysis.

### E161 — In T1, T1 versus C on O4, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E161 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences | minutes | 0.03 |  |  |  |  |  | p. 10 ✓ “Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11)” |  |

*Why E161 is the main estimate:* Appendix table

### E162 — In T1, T2 versus C on O4, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E162 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Read Duration (min) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.15 | -0.15 | difference_in_differences | minutes | 0.11 |  |  |  |  |  | p. 10 ✓ “Read Duration (min) \| -0.05** (0.02) \| -0.13** (0.04) \| -0.010 (0.02) \| -0.03 (0.06) \| -0.04 (0.02) \| -0.09 (0.05) \| -0.03 (0.03) \| -0.15 (0.11)” |  |

*Why E162 is the main estimate:* Appendix table

### E163 — In T1, T1 versus C on O5, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E163 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences |  |  |  |  |  |  |  | -0.04 | -0.04 | difference_in_differences | log points | 0.02 |  |  |  |  |  | p. 10 ✓ “log(Read Duration) \| -0.06** (0.014) \| -0.14** (0.03) \| -0.04* (0.02) \| -0.11* (0.05) \| -0.07** (0.02) \| -0.16** (0.04) \| -0.04 (0.02) \| -0.15 (0.08)” |  |

*Why E163 is the main estimate:* Appendix table

### E164 — In T1, T2 versus C on O5, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E164 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row log(Read Duration) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.15 | -0.15 | difference_in_differences | log points | 0.08 |  |  |  |  |  | p. 10 ✓ “log(Read Duration) \| -0.06** (0.014) \| -0.14** (0.03) \| -0.04* (0.02) \| -0.11* (0.05) \| -0.07** (0.02) \| -0.16** (0.04) \| -0.04 (0.02) \| -0.15 (0.08)” |  |

*Why E164 is the main estimate:* Appendix table

### E165 — In T1, T1 versus C on O6, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E165 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -9.93* | -9.93 | difference_in_differences | minutes | 4.39 |  |  | <0.05 |  |  | p. 10 ✓ “Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48)” |  |

*Why E165 is the main estimate:* Appendix table

### E166 — In T1, T2 versus C on O6, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E166 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Total Read Duration (min) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -41.45* | -41.45 | difference_in_differences | minutes | 18.48 |  |  | <0.05 |  |  | p. 10 ✓ “Total Read Duration (min) \| -10.95** (2.84) \| -25.07** (6.52) \| -6.68* (3.19) \| -18.51* (8.81) \| -12.55** (4.27) \| -29.74** (10.09) \| -9.93* (4.39) \| -41.45* (18.48)” |  |

*Why E166 is the main estimate:* Appendix table

### E167 — In T1, T1 versus C on O7, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E167 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences |  |  |  |  |  |  |  | -13.03 | -13.03 | difference_in_differences | minutes | 13.43 |  |  |  |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35)” |  |

*Why E167 is the main estimate:* Appendix table

### E168 — In T1, T2 versus C on O7, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E168 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Time to Reply from Read Start Time (min) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -53.58 | -53.58 | difference_in_differences | minutes | 55.35 |  |  |  |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) \| -22.48* (9.10) \| -51.21* (20.70) \| -35.49** (11.23) \| -95.24** (30.25) \| -29.90* (11.78) \| -71.64* (28.24) \| -13.03 (13.43) \| -53.58 (55.35)” |  |

*Why E168 is the main estimate:* Appendix table

### E169 — In T1, T1 versus C on O15, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E169 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Session Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -0.91 | -0.91 | difference_in_differences | minutes | 3.33 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74)” |  |

*Why E169 is the main estimate:* Appendix table

### E170 — In T1, T2 versus C on O15, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E170 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Total Session Duration (min) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -3.47 | -3.47 | difference_in_differences | minutes | 12.74 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) \| 7.43 (3.76) \| 16.51 (8.32) \| -7.89* (3.55) \| -21.92* (9.93) \| 6.43 (4.03) \| 14.71 (9.19) \| -0.91 (3.33) \| -3.47 (12.74)” |  |

*Why E170 is the main estimate:* Appendix table

### E171 — In T1, T1 versus C on O16, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E171 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences |  |  |  |  |  |  |  | -0.04 | -0.04 | difference_in_differences |  | 0.14 |  |  |  |  |  | p. 10 ✓ “Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52)” |  |

*Why E171 is the main estimate:* Appendix table

### E172 — In T1, T2 versus C on O16, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E172 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Total Scheduled Meetings Attended | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.16 | -0.16 | difference_in_differences |  | 0.52 |  |  |  |  |  | p. 10 ✓ “Total Scheduled Meetings Attended \| 0.36* (0.16) \| 0.81* (0.35) \| -0.24 (0.15) \| -0.66 (0.41) \| 0.30 (0.17) \| 0.68 (0.39) \| -0.04 (0.14) \| -0.16 (0.52)” |  |

*Why E172 is the main estimate:* Appendix table

### E173 — In T1, T1 versus C on O17, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E173 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences |  |  |  |  |  |  |  | -0.002 | -0.002 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14)” |  |

*Why E173 is the main estimate:* Appendix table

### E174 — In T1, T2 versus C on O17, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E174 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.009 | -0.009 | difference_in_differences |  | 0.14 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late \| 0.05 (0.04) \| 0.10 (0.08) \| -0.004 (0.03) \| -0.011 (0.08) \| 0.08* (0.04) \| 0.17* (0.08) \| -0.002 (0.04) \| -0.009 (0.14)” |  |

*Why E174 is the main estimate:* Appendix table

### E175 — In T1, T1 versus C on O18, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E175 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences |  |  |  |  |  |  |  | -0.009 | -0.009 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14)” |  |

*Why E175 is the main estimate:* Appendix table

### E176 — In T1, T2 versus C on O18, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E176 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Left Scheduled Meeting 10 Min Early | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.04 | -0.04 | difference_in_differences |  | 0.14 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early \| 0.08 (0.04) \| 0.17 (0.09) \| 0.007 (0.03) \| 0.02 (0.08) \| 0.07 (0.04) \| 0.15 (0.09) \| -0.009 (0.04) \| -0.04 (0.14)” |  |

*Why E176 is the main estimate:* Appendix table

### E177 — In T1, T1 versus C on O8, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E177 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences |  |  |  |  |  |  |  | 0.005 | 0.005 | difference_in_differences |  | 0.09 |  |  |  |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33)” |  |

*Why E177 is the main estimate:* Appendix table

### E178 — In T1, T2 versus C on O8, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E178 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.33 |  |  |  |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited \| 0.14 (0.08) \| 0.31 (0.17) \| 0.10 (0.10) \| 0.29 (0.26) \| -0.02 (0.09) \| -0.06 (0.20) \| 0.005 (0.09) \| 0.02 (0.33)” |  |

*Why E178 is the main estimate:* Appendix table

### E179 — In T1, T1 versus C on O9, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E179 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Word Docs Created | Difference-in-differences |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11)” |  |

*Why E179 is the main estimate:* Appendix table

### E180 — In T1, T2 versus C on O9, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E180 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Word Docs Created | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.07 | 0.07 | difference_in_differences |  | 0.11 |  |  |  |  |  | p. 10 ✓ “Word Docs Created \| 0.005 (0.02) \| 0.011 (0.04) \| 0.02 (0.03) \| 0.05 (0.07) \| -0.004 (0.02) \| -0.008 (0.05) \| 0.02 (0.03) \| 0.07 (0.11)” |  |

*Why E180 is the main estimate:* Appendix table

### E181 — In T1, T1 versus C on O10, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E181 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences |  |  |  |  |  |  |  | 0.03 | 0.03 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11)” |  |

*Why E181 is the main estimate:* Appendix table

### E182 — In T1, T2 versus C on O10, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E182 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Primary Editor Word Docs | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.11 | 0.11 | difference_in_differences |  | 0.11 |  |  |  |  |  | p. 10 ✓ “Primary Editor Word Docs \| 0.007 (0.02) \| 0.02 (0.04) \| 0.008 (0.03) \| 0.02 (0.07) \| 0.008 (0.02) \| 0.02 (0.05) \| 0.03 (0.03) \| 0.11 (0.11)” |  |

*Why E182 is the main estimate:* Appendix table

### E183 — In T1, T1 versus C on O11, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E183 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Read Others’ Word Docs | Difference-in-differences |  |  |  |  |  |  |  | -0.008 | -0.008 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12)” |  |

*Why E183 is the main estimate:* Appendix table

### E184 — In T1, T2 versus C on O11, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E184 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Read Others’ Word Docs | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences |  | 0.12 |  |  |  |  |  | p. 10 ✓ “Read Others’ Word Docs \| 0.04* (0.02) \| 0.09* (0.04) \| 0.06 (0.03) \| 0.16 (0.08) \| -0.02 (0.02) \| -0.05 (0.05) \| -0.008 (0.03) \| -0.03 (0.12)” |  |

*Why E184 is the main estimate:* Appendix table

### E185 — In T1, T1 versus C on O12, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E185 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences |  |  |  |  |  |  |  | -0.18 | -0.18 | difference_in_differences | days | 0.6 |  |  |  |  |  | p. 10 ✓ “Time to Complete (days) \| -1.11* (0.46) \| -1.97* (0.82) \| 0.13 (0.46) \| 0.28 (0.98) \| -0.94 (0.50) \| -1.64 (0.87) \| -0.18 (0.60) \| -0.58 (1.92)” |  |

*Why E185 is the main estimate:* Appendix table

### E186 — In T1, T2 versus C on O12, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E186 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Time to Complete (days) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.58 | -0.58 | difference_in_differences | days | 1.92 |  |  |  |  |  | p. 10 ✓ “Time to Complete (days) \| -1.11* (0.46) \| -1.97* (0.82) \| 0.13 (0.46) \| 0.28 (0.98) \| -0.94 (0.50) \| -1.64 (0.87) \| -0.18 (0.60) \| -0.58 (1.92)” |  |

*Why E186 is the main estimate:* Appendix table

### E187 — In T1, T1 versus C on O13, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E187 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Completed Word Docs in≤1 wk | Difference-in-differences |  |  |  |  |  |  |  | 0.005 | 0.005 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09)” |  |

*Why E187 is the main estimate:* Appendix table

### E188 — In T1, T2 versus C on O13, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E188 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Completed Word Docs in≤1 wk | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.09 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk \| -0.009 (0.014) \| -0.02 (0.03) \| -0.009 (0.02) \| -0.03 (0.05) \| 0.02 (0.02) \| 0.04 (0.04) \| 0.005 (0.02) \| 0.02 (0.09)” |  |

*Why E188 is the main estimate:* Appendix table

### E189 — In T1, T1 versus C on O14, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E189 | main | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Completed Word Docs in>1 wk | Difference-in-differences |  |  |  |  |  |  |  | 0.010 | 0.01 | difference_in_differences |  | 0.009 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04)” |  |

*Why E189 is the main estimate:* Appendix table

### E190 — In T1, T2 versus C on O14, for Construction and Manufacturing

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E190 | main | Table VII, col Construction and Manufacturing Copilot User (SE), row Completed Word Docs in>1 wk | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.04 | 0.04 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in>1 wk \| -0.008 (0.006) \| -0.02 (0.013) \| 0.003 (0.009) \| 0.007 (0.03) \| -0.008 (0.007) \| -0.02 (0.02) \| 0.010 (0.009) \| 0.04 (0.04)” |  |

*Why E190 is the main estimate:* Appendix table

### E191 — In T1, T1 versus C on O1, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E191 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Messages Read | Difference-in-differences |  |  |  |  |  |  |  | -17.56** | -17.56 | difference_in_differences |  | 2.32 |  |  | <0.01 |  |  | p. 10 ✓ “Messages Read \| -17.56** (2.32) \| -39.25** (5.15) \| -9.98** (1.53) \| -27.86** (4.27) \| -6.58** (1.69) \| -15.37** (3.94)” |  |

*Why E191 is the main estimate:* Appendix table

### E192 — In T1, T2 versus C on O1, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E192 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Messages Read | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -39.25** | -39.25 | difference_in_differences |  | 5.15 |  |  | <0.01 |  |  | p. 10 ✓ “Messages Read \| -17.56** (2.32) \| -39.25** (5.15) \| -9.98** (1.53) \| -27.86** (4.27) \| -6.58** (1.69) \| -15.37** (3.94)” |  |

*Why E192 is the main estimate:* Appendix table

### E193 — In T1, T1 versus C on O2, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E193 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length \| -0.03 (0.03) \| -0.05 (0.06) \| -0.03 (0.02) \| -0.08 (0.05) \| 0.003 (0.02) \| 0.007 (0.05)” |  |

*Why E193 is the main estimate:* Appendix table

### E194 — In T1, T2 versus C on O2, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E194 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Length | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.05 | -0.05 | difference_in_differences |  | 0.06 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length \| -0.03 (0.03) \| -0.05 (0.06) \| -0.03 (0.02) \| -0.08 (0.05) \| 0.003 (0.02) \| 0.007 (0.05)” |  |

*Why E194 is the main estimate:* Appendix table

### E195 — In T1, T1 versus C on O3, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E195 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences |  |  |  |  |  |  |  | -0.24 | -0.24 | difference_in_differences |  | 0.23 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count \| -0.24 (0.23) \| -0.51 (0.49) \| -0.012 (0.17) \| -0.03 (0.45) \| -0.12 (0.20) \| -0.27 (0.44)” |  |

*Why E195 is the main estimate:* Appendix table

### E196 — In T1, T2 versus C on O3, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E196 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Count | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.51 | -0.51 | difference_in_differences |  | 0.49 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count \| -0.24 (0.23) \| -0.51 (0.49) \| -0.012 (0.17) \| -0.03 (0.45) \| -0.12 (0.20) \| -0.27 (0.44)” |  |

*Why E196 is the main estimate:* Appendix table

### E197 — In T1, T1 versus C on O4, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E197 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -0.007 | -0.007 | difference_in_differences | minutes | 0.02 |  |  |  |  |  | p. 10 ✓ “Read Duration (min) \| -0.007 (0.02) \| -0.02 (0.05) \| -0.04** (0.013) \| -0.10** (0.04) \| -0.06** (0.015) \| -0.15** (0.03)” |  |

*Why E197 is the main estimate:* Appendix table

### E198 — In T1, T2 versus C on O4, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E198 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Duration (min) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences | minutes | 0.05 |  |  |  |  |  | p. 10 ✓ “Read Duration (min) \| -0.007 (0.02) \| -0.02 (0.05) \| -0.04** (0.013) \| -0.10** (0.04) \| -0.06** (0.015) \| -0.15** (0.03)” |  |

*Why E198 is the main estimate:* Appendix table

### E199 — In T1, T1 versus C on O5, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E199 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences | log points | 0.02 |  |  | <0.01 |  |  | p. 10 ✓ “log(Read Duration) \| -0.06** (0.02) \| -0.14** (0.04) \| -0.05** (0.011) \| -0.13** (0.03) \| -0.08** (0.013) \| -0.18** (0.03)” |  |

*Why E199 is the main estimate:* Appendix table

### E200 — In T1, T2 versus C on O5, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E200 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row log(Read Duration) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.14** | -0.14 | difference_in_differences | log points | 0.04 |  |  | <0.01 |  |  | p. 10 ✓ “log(Read Duration) \| -0.06** (0.02) \| -0.14** (0.04) \| -0.05** (0.011) \| -0.13** (0.03) \| -0.08** (0.013) \| -0.18** (0.03)” |  |

*Why E200 is the main estimate:* Appendix table

### E201 — In T1, T1 versus C on O6, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E201_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -13.86** | -13.86 | difference_in_differences | minutes | 3.46 |  |  | <0.01 |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -13.86** (3.46) \| -31.01** (7.70) \| -13.66** (2.35) \| -38.16** (6.61) \| -13.88** (2.68) \| -32.41** (6.27) \|” |  |

*Why E201_TableVIII is the main estimate:* Appendix table by industry.

### E202 — In T1, T2 versus C on O6, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E202_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Read Duration (min) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -31.01** | -31.01 | difference_in_differences | minutes | 7.7 |  |  | <0.01 |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -13.86** (3.46) \| -31.01** (7.70) \| -13.66** (2.35) \| -38.16** (6.61) \| -13.88** (2.68) \| -32.41** (6.27) \|” |  |

*Why E202_TableVIII is the main estimate:* Appendix table by industry.

### E203 — In T1, T1 versus C on O7, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E203_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -21.82 | -21.82 | difference_in_differences | minutes | 11.48 |  |  |  |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -21.82 (11.48) \| -48.88 (25.73) \| -14.18 (7.90) \| -39.63 (22.11) \| -13.70 (8.03) \| -32.09 (18.78) \|” |  |

*Why E203_TableVIII is the main estimate:* Appendix table by industry.

### E204 — In T1, T2 versus C on O7, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E204_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Reply from Read Start Time (min) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -48.88 | -48.88 | difference_in_differences | minutes | 25.73 |  |  |  |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -21.82 (11.48) \| -48.88 (25.73) \| -14.18 (7.90) \| -39.63 (22.11) \| -13.70 (8.03) \| -32.09 (18.78) \|” |  |

*Why E204_TableVIII is the main estimate:* Appendix table by industry.

### E205 — In T1, T1 versus C on O15, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E205_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Session Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -2.05 | -2.05 | difference_in_differences | minutes | 3.78 |  |  |  |  |  | p. 10 ✓ “\| Total Session Duration (min) \| -2.05 (3.78) \| -4.40 (8.14) \| 3.74 (2.39) \| 10.15 (6.47) \| 7.89* (3.16) \| 17.74* (7.09) \|” |  |

*Why E205_TableVIII is the main estimate:* Appendix table by industry.

### E206 — In T1, T2 versus C on O15, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E206_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Session Duration (min) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -4.40 | -4.4 | difference_in_differences | minutes | 8.14 |  |  |  |  |  | p. 10 ✓ “\| Total Session Duration (min) \| -2.05 (3.78) \| -4.40 (8.14) \| 3.74 (2.39) \| 10.15 (6.47) \| 7.89* (3.16) \| 17.74* (7.09) \|” |  |

*Why E206_TableVIII is the main estimate:* Appendix table by industry.

### E207 — In T1, T1 versus C on O16, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E207_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.12 | -0.12 | difference_in_differences |  | 0.15 |  |  |  |  |  | p. 10 ✓ “\| Total Scheduled Meetings Attended \| -0.12 (0.15) \| -0.25 (0.33) \| 0.16 (0.10) \| 0.44 (0.26) \| 0.36** (0.13) \| 0.80** (0.30) \|” |  |

*Why E207_TableVIII is the main estimate:* Appendix table by industry.

### E208 — In T1, T2 versus C on O16, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E208_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Scheduled Meetings Attended | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.25 | -0.25 | difference_in_differences |  | 0.33 |  |  |  |  |  | p. 10 ✓ “\| Total Scheduled Meetings Attended \| -0.12 (0.15) \| -0.25 (0.33) \| 0.16 (0.10) \| 0.44 (0.26) \| 0.36** (0.13) \| 0.80** (0.30) \|” |  |

*Why E208_TableVIII is the main estimate:* Appendix table by industry.

### E209 — In T1, T1 versus C on O17, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E209_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.05 | 0.05 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.03) \| 0.10 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.06 (0.03) \| 0.13 (0.07) \|” |  |

*Why E209_TableVIII is the main estimate:* Appendix table by industry.

### E210 — In T1, T2 versus C on O17, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E210_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.10 | 0.1 | difference_in_differences |  | 0.07 |  |  |  |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.03) \| 0.10 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.06 (0.03) \| 0.13 (0.07) \|” |  |

*Why E210_TableVIII is the main estimate:* Appendix table by industry.

### E211 — In T1, T1 versus C on O18, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E211_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.03 | 0.03 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.03 (0.03) \| 0.06 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.09** (0.03) \| 0.20** (0.07) \|” |  |

*Why E211_TableVIII is the main estimate:* Appendix table by industry.

### E212 — In T1, T2 versus C on O18, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E212_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Left Scheduled Meeting 10 Min Early | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.06 | 0.06 | difference_in_differences |  | 0.07 |  |  |  |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.03 (0.03) \| 0.06 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.09** (0.03) \| 0.20** (0.07) \|” |  |

*Why E212_TableVIII is the main estimate:* Appendix table by industry.

### E213 — In T1, T1 versus C on O8, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E213_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.24** | 0.24 | difference_in_differences |  | 0.09 |  |  | <0.01 |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.24** (0.09) \| 0.53** (0.19) \| 0.02 (0.07) \| 0.05 (0.20) \| 0.12 (0.06) \| 0.26 (0.14) \|” |  |

*Why E213_TableVIII is the main estimate:* Appendix table by industry.

### E214 — In T1, T2 versus C on O8, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E214_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.53** | 0.53 | difference_in_differences |  | 0.19 |  |  | <0.01 |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.24** (0.09) \| 0.53** (0.19) \| 0.02 (0.07) \| 0.05 (0.20) \| 0.12 (0.06) \| 0.26 (0.14) \|” |  |

*Why E214_TableVIII is the main estimate:* Appendix table by industry.

### E215 — In T1, T1 versus C on O9, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E215_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Word Docs Created | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.06** | 0.06 | difference_in_differences |  | 0.02 |  |  | <0.01 |  |  | p. 10 ✓ “\| Word Docs Created \| 0.06** (0.02) \| 0.12** (0.05) \| 0.02 (0.02) \| 0.06 (0.05) \| 0.010 (0.015) \| 0.02 (0.03) \|” |  |

*Why E215_TableVIII is the main estimate:* Appendix table by industry.

### E216 — In T1, T2 versus C on O9, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E216_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Word Docs Created | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.12** | 0.12 | difference_in_differences |  | 0.05 |  |  | <0.01 |  |  | p. 10 ✓ “\| Word Docs Created \| 0.06** (0.02) \| 0.12** (0.05) \| 0.02 (0.02) \| 0.06 (0.05) \| 0.010 (0.015) \| 0.02 (0.03) \|” |  |

*Why E216_TableVIII is the main estimate:* Appendix table by industry.

### E217 — In T1, T1 versus C on O10, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E217_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.07** | 0.07 | difference_in_differences |  | 0.02 |  |  | <0.01 |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.07** (0.02) \| 0.14** (0.05) \| 0.03 (0.02) \| 0.08 (0.05) \| 0.009 (0.015) \| 0.02 (0.03) \|” |  |

*Why E217_TableVIII is the main estimate:* Appendix table by industry.

### E218 — In T1, T2 versus C on O10, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E218_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Primary Editor Word Docs | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.14** | 0.14 | difference_in_differences |  | 0.05 |  |  | <0.01 |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.07** (0.02) \| 0.14** (0.05) \| 0.03 (0.02) \| 0.08 (0.05) \| 0.009 (0.015) \| 0.02 (0.03) \|” |  |

*Why E218_TableVIII is the main estimate:* Appendix table by industry.

### E219 — In T1, T1 versus C on O11, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E219_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Others’ Word Docs | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.11** | 0.11 | difference_in_differences |  | 0.03 |  |  | <0.01 |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.11** (0.03) \| 0.23** (0.05) \| 0.003 (0.02) \| 0.008 (0.05) \| 0.05** (0.02) \| 0.10** (0.04) \|” |  |

*Why E219_TableVIII is the main estimate:* Appendix table by industry.

### E220 — In T1, T2 versus C on O11, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E220_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Others’ Word Docs | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.23** | 0.23 | difference_in_differences |  | 0.05 |  |  | <0.01 |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.11** (0.03) \| 0.23** (0.05) \| 0.003 (0.02) \| 0.008 (0.05) \| 0.05** (0.02) \| 0.10** (0.04) \|” |  |

*Why E220_TableVIII is the main estimate:* Appendix table by industry.

### E221 — In T1, T1 versus C on O12, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E221_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -1.07* | -1.07 | difference_in_differences | days | 0.47 |  |  | <0.05 |  |  | p. 10 ✓ “\| Time to Complete (days) \| -1.07* (0.47) \| -1.81* (0.79) \| -0.10 (0.38) \| -0.26 (0.97) \| -1.52** (0.40) \| -2.74** (0.73) \|” |  |

*Why E221_TableVIII is the main estimate:* Appendix table by industry.

### E222 — In T1, T2 versus C on O12, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E222_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Complete (days) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -1.81* | -1.81 | difference_in_differences | days | 0.79 |  |  | <0.05 |  |  | p. 10 ✓ “\| Time to Complete (days) \| -1.07* (0.47) \| -1.81* (0.79) \| -0.10 (0.38) \| -0.26 (0.97) \| -1.52** (0.40) \| -2.74** (0.73) \|” |  |

*Why E222_TableVIII is the main estimate:* Appendix table by industry.

### E223 — In T1, T1 versus C on O13, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E223_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in≤1 wk | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.04* | 0.04 | difference_in_differences |  | 0.02 |  |  | <0.05 |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| 0.04* (0.02) \| 0.08* (0.04) \| 0.02 (0.013) \| 0.06 (0.04) \| 0.000 (0.012) \| 0.000 (0.03) \|” |  |

*Why E223_TableVIII is the main estimate:* Appendix table by industry.

### E224 — In T1, T2 versus C on O13, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E224_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in≤1 wk | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.08* | 0.08 | difference_in_differences |  | 0.04 |  |  | <0.05 |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| 0.04* (0.02) \| 0.08* (0.04) \| 0.02 (0.013) \| 0.06 (0.04) \| 0.000 (0.012) \| 0.000 (0.03) \|” |  |

*Why E224_TableVIII is the main estimate:* Appendix table by industry.

### E225 — In T1, T1 versus C on O14, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E225_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in>1 wk | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.007 | 0.007 | difference_in_differences |  | 0.008 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| 0.007 (0.008) \| 0.02 (0.02) \| 0.006 (0.005) \| 0.02 (0.015) \| -0.011* (0.005) \| -0.02* (0.011) \|” |  |

*Why E225_TableVIII is the main estimate:* Appendix table by industry.

### E226 — In T1, T2 versus C on O14, for Retail + Consumer Goods

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E226_TableVIII | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in>1 wk | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| 0.007 (0.008) \| 0.02 (0.02) \| 0.006 (0.005) \| 0.02 (0.015) \| -0.011* (0.005) \| -0.02* (0.011) \|” |  |

*Why E226_TableVIII is the main estimate:* Appendix table by industry.

### E227 — In T1, T1 versus C on O1, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E227_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Messages Read | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -9.98** | -9.98 | difference_in_differences |  | 1.53 |  |  | <0.01 |  |  | p. 10 ✓ “\| Messages Read \| -17.56** (2.32) \| -39.25** (5.15) \| -9.98** (1.53) \| -27.86** (4.27) \| -6.58** (1.69) \| -15.37** (3.94) \|” |  |

*Why E227_TableVIII is the main estimate:* Appendix table by industry.

### E228 — In T1, T2 versus C on O1, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E228_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Messages Read | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -27.86** | -27.86 | difference_in_differences |  | 4.27 |  |  | <0.01 |  |  | p. 10 ✓ “\| Messages Read \| -17.56** (2.32) \| -39.25** (5.15) \| -9.98** (1.53) \| -27.86** (4.27) \| -6.58** (1.69) \| -15.37** (3.94) \|” |  |

*Why E228_TableVIII is the main estimate:* Appendix table by industry.

### E229 — In T1, T1 versus C on O2, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E229_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Length \| -0.03 (0.03) \| -0.05 (0.06) \| -0.03 (0.02) \| -0.08 (0.05) \| 0.003 (0.02) \| 0.007 (0.05) \|” |  |

*Why E229_TableVIII is the main estimate:* Appendix table by industry.

### E230 — In T1, T2 versus C on O2, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E230_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Reply Conversation Length | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.08 | -0.08 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Length \| -0.03 (0.03) \| -0.05 (0.06) \| -0.03 (0.02) \| -0.08 (0.05) \| 0.003 (0.02) \| 0.007 (0.05) \|” |  |

*Why E230_TableVIII is the main estimate:* Appendix table by industry.

### E231 — In T1, T1 versus C on O3, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E231_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.012 | -0.012 | difference_in_differences |  | 0.17 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| -0.24 (0.23) \| -0.51 (0.49) \| -0.012 (0.17) \| -0.03 (0.45) \| -0.12 (0.20) \| -0.27 (0.44) \|” |  |

*Why E231_TableVIII is the main estimate:* Appendix table by industry.

### E232 — In T1, T2 versus C on O3, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E232_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Reply Conversation Count | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences |  | 0.45 |  |  |  |  |  | p. 10 ✓ “\| Reply Conversation Count \| -0.24 (0.23) \| -0.51 (0.49) \| -0.012 (0.17) \| -0.03 (0.45) \| -0.12 (0.20) \| -0.27 (0.44) \|” |  |

*Why E232_TableVIII is the main estimate:* Appendix table by industry.

### E233 — In T1, T1 versus C on O4, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E233_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.04** | -0.04 | difference_in_differences | minutes | 0.013 |  |  | <0.01 |  |  | p. 10 ✓ “\| Read Duration (min) \| -0.007 (0.02) \| -0.02 (0.05) \| -0.04** (0.013) \| -0.10** (0.04) \| -0.06** (0.015) \| -0.15** (0.03) \|” |  |

*Why E233_TableVIII is the main estimate:* Appendix table by industry.

### E234 — In T1, T2 versus C on O4, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E234_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Read Duration (min) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.10** | -0.1 | difference_in_differences | minutes | 0.04 |  |  | <0.01 |  |  | p. 10 ✓ “\| Read Duration (min) \| -0.007 (0.02) \| -0.02 (0.05) \| -0.04** (0.013) \| -0.10** (0.04) \| -0.06** (0.015) \| -0.15** (0.03) \|” |  |

*Why E234_TableVIII is the main estimate:* Appendix table by industry.

### E235 — In T1, T1 versus C on O5, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E235_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.05** | -0.05 | difference_in_differences |  | 0.011 |  |  | <0.01 |  |  | p. 10 ✓ “\| log(Read Duration) \| -0.06** (0.02) \| -0.14** (0.04) \| -0.05** (0.011) \| -0.13** (0.03) \| -0.08** (0.013) \| -0.18** (0.03) \|” |  |

*Why E235_TableVIII is the main estimate:* Appendix table by industry.

### E236 — In T1, T2 versus C on O5, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E236_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row log(Read Duration) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.13** | -0.13 | difference_in_differences |  | 0.03 |  |  | <0.01 |  |  | p. 10 ✓ “\| log(Read Duration) \| -0.06** (0.02) \| -0.14** (0.04) \| -0.05** (0.011) \| -0.13** (0.03) \| -0.08** (0.013) \| -0.18** (0.03) \|” |  |

*Why E236_TableVIII is the main estimate:* Appendix table by industry.

### E237 — In T1, T1 versus C on O6, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E237_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -13.66** | -13.66 | difference_in_differences | minutes | 2.35 |  |  | <0.01 |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -13.86** (3.46) \| -31.01** (7.70) \| -13.66** (2.35) \| -38.16** (6.61) \| -13.88** (2.68) \| -32.41** (6.27) \|” |  |

*Why E237_TableVIII is the main estimate:* Appendix table by industry.

### E238 — In T1, T2 versus C on O6, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E238_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Total Read Duration (min) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -38.16** | -38.16 | difference_in_differences | minutes | 6.61 |  |  | <0.01 |  |  | p. 10 ✓ “\| Total Read Duration (min) \| -13.86** (3.46) \| -31.01** (7.70) \| -13.66** (2.35) \| -38.16** (6.61) \| -13.88** (2.68) \| -32.41** (6.27) \|” |  |

*Why E238_TableVIII is the main estimate:* Appendix table by industry.

### E239 — In T1, T1 versus C on O7, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E239_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -14.18 | -14.18 | difference_in_differences | minutes | 7.9 |  |  |  |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -21.82 (11.48) \| -48.88 (25.73) \| -14.18 (7.90) \| -39.63 (22.11) \| -13.70 (8.03) \| -32.09 (18.78) \|” |  |

*Why E239_TableVIII is the main estimate:* Appendix table by industry.

### E240 — In T1, T2 versus C on O7, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E240_TableVIII | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Time to Reply from Read Start Time (min) | Instrumental variable difference-in-differences with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -39.63 | -39.63 | difference_in_differences | minutes | 22.11 |  |  |  |  |  | p. 10 ✓ “\| Time to Reply from Read Start Time (min) \| -21.82 (11.48) \| -48.88 (25.73) \| -14.18 (7.90) \| -39.63 (22.11) \| -13.70 (8.03) \| -32.09 (18.78) \|” |  |

*Why E240_TableVIII is the main estimate:* Appendix table by industry.

### E241 — In T1, T1 versus C on O15, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E241_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Session Duration (min) | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 3.74 | 3.74 | difference_in_differences |  | 2.39 |  |  |  |  |  | p. 10 ✗ “3.74 (2.39)” |  |

*Why E241_T8 is the main estimate:* Reported in an appendix table for industry groups

### E242 — In T1, T2 versus C on O15, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E242_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Total Session Duration (min) | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 10.15 | 10.15 | difference_in_differences |  | 6.47 |  |  |  |  |  | p. 10 ✗ “10.15 (6.47)” |  |

*Why E242_T8 is the main estimate:* Reported in an appendix table for industry groups

### E243 — In T1, T1 versus C on O16, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E243_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Scheduled Meetings Attended | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.16 | 0.16 | difference_in_differences |  | 0.1 |  |  |  |  |  | p. 10 ✗ “0.16 (0.10)” |  |

*Why E243_T8 is the main estimate:* Reported in an appendix table for industry groups

### E244 — In T1, T2 versus C on O16, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E244_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Total Scheduled Meetings Attended | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.44 | 0.44 | difference_in_differences |  | 0.26 |  |  |  |  |  | p. 10 ✗ “0.44 (0.26)” |  |

*Why E244_T8 is the main estimate:* Reported in an appendix table for industry groups

### E245 — In T1, T1 versus C on O17, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E245_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.03 | 0.03 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✗ “0.03 (0.03)” |  |

*Why E245_T8 is the main estimate:* Reported in an appendix table for industry groups

### E246 — In T1, T2 versus C on O17, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E246_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.09 | 0.09 | difference_in_differences |  | 0.07 |  |  |  |  |  | p. 10 ✗ “0.09 (0.07)” |  |

*Why E246_T8 is the main estimate:* Reported in an appendix table for industry groups

### E247 — In T1, T1 versus C on O18, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E247_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.03 | 0.03 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✗ “0.03 (0.03)” |  |

*Why E247_T8 is the main estimate:* Reported in an appendix table for industry groups

### E248 — In T1, T2 versus C on O18, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E248_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Left Scheduled Meeting 10 Min Early | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.09 | 0.09 | difference_in_differences |  | 0.07 |  |  |  |  |  | p. 10 ✗ “0.09 (0.07)” |  |

*Why E248_T8 is the main estimate:* Reported in an appendix table for industry groups

### E249 — In T1, T1 versus C on O8, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E249_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.07 |  |  |  |  |  | p. 10 ✗ “0.02 (0.07)” |  |

*Why E249_T8 is the main estimate:* Reported in an appendix table for industry groups

### E250 — In T1, T2 versus C on O8, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E250_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Wrd, Exl, Ppt Files Edited | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.05 | 0.05 | difference_in_differences |  | 0.2 |  |  |  |  |  | p. 10 ✗ “0.05 (0.20)” |  |

*Why E250_T8 is the main estimate:* Reported in an appendix table for industry groups

### E251 — In T1, T1 versus C on O9, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E251_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Word Docs Created | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✗ “0.02 (0.02)” |  |

*Why E251_T8 is the main estimate:* Reported in an appendix table for industry groups

### E252 — In T1, T2 versus C on O9, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E252_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Word Docs Created | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.06 | 0.06 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✗ “0.06 (0.05)” |  |

*Why E252_T8 is the main estimate:* Reported in an appendix table for industry groups

### E253 — In T1, T1 versus C on O10, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E253_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Primary Editor Word Docs | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.03 | 0.03 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✗ “0.03 (0.02)” |  |

*Why E253_T8 is the main estimate:* Reported in an appendix table for industry groups

### E254 — In T1, T2 versus C on O10, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E254_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Primary Editor Word Docs | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.08 | 0.08 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✗ “0.08 (0.05)” |  |

*Why E254_T8 is the main estimate:* Reported in an appendix table for industry groups

### E255 — In T1, T1 versus C on O11, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E255_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Read Others’ Word Docs | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.003 | 0.003 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✗ “0.003 (0.02)” |  |

*Why E255_T8 is the main estimate:* Reported in an appendix table for industry groups

### E256 — In T1, T2 versus C on O11, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E256_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Read Others’ Word Docs | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.008 | 0.008 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✗ “0.008 (0.05)” |  |

*Why E256_T8 is the main estimate:* Reported in an appendix table for industry groups

### E257 — In T1, T1 versus C on O12, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E257_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Time to Complete (days) | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.10 | -0.1 | difference_in_differences |  | 0.38 |  |  |  |  |  | p. 10 ✗ “-0.10 (0.38)” |  |

*Why E257_T8 is the main estimate:* Reported in an appendix table for industry groups

### E258 — In T1, T2 versus C on O12, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E258_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Time to Complete (days) | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.26 | -0.26 | difference_in_differences |  | 0.97 |  |  |  |  |  | p. 10 ✗ “-0.26 (0.97)” |  |

*Why E258_T8 is the main estimate:* Reported in an appendix table for industry groups

### E259 — In T1, T1 versus C on O13, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E259_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Completed Word Docs in≤1 wk | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.013 |  |  |  |  |  | p. 10 ✗ “0.02 (0.013)” |  |

*Why E259_T8 is the main estimate:* Reported in an appendix table for industry groups

### E260 — In T1, T2 versus C on O13, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E260_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Completed Word Docs in≤1 wk | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.06 | 0.06 | difference_in_differences |  | 0.04 |  |  |  |  |  | p. 10 ✗ “0.06 (0.04)” |  |

*Why E260_T8 is the main estimate:* Reported in an appendix table for industry groups

### E261 — In T1, T1 versus C on O14, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E261_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Completed Word Docs in>1 wk | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.006 | 0.006 | difference_in_differences |  | 0.005 |  |  |  |  |  | p. 10 ✓ “0.006 (0.005)” |  |

*Why E261_T8 is the main estimate:* Reported in an appendix table for industry groups

### E262 — In T1, T2 versus C on O14, for Construction & Manufacturing + Energy & Mining

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E262_T8 | main | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Completed Word Docs in>1 wk | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.015 |  |  |  |  |  | p. 10 ✗ “0.02 (0.015)” |  |

*Why E262_T8 is the main estimate:* Reported in an appendix table for industry groups

### E263 — In T1, T1 versus C on O1, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E263_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Messages Read | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -6.58** | -6.58 | difference_in_differences |  | 1.69 |  |  | < 0.01 |  |  | p. 10 ✗ “-6.58** (1.69)” |  |

*Why E263_T8 is the main estimate:* Reported in an appendix table for industry groups

### E264 — In T1, T2 versus C on O1, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E264_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Messages Read | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -15.37** | -15.37 | difference_in_differences |  | 3.94 |  |  | < 0.01 |  |  | p. 10 ✗ “-15.37** (3.94)” |  |

*Why E264_T8 is the main estimate:* Reported in an appendix table for industry groups

### E265 — In T1, T1 versus C on O2, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E265_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Reply Conversation Length | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.003 | 0.003 | difference_in_differences |  | 0.02 |  |  |  |  |  | p. 10 ✗ “0.003 (0.02)” |  |

*Why E265_T8 is the main estimate:* Reported in an appendix table for industry groups

### E266 — In T1, T2 versus C on O2, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E266_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Reply Conversation Length | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.007 | 0.007 | difference_in_differences |  | 0.05 |  |  |  |  |  | p. 10 ✗ “0.007 (0.05)” |  |

*Why E266_T8 is the main estimate:* Reported in an appendix table for industry groups

### E267 — In T1, T1 versus C on O3, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E267_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Reply Conversation Count | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.12 | -0.12 | difference_in_differences |  | 0.2 |  |  |  |  |  | p. 10 ✗ “-0.12 (0.20)” |  |

*Why E267_T8 is the main estimate:* Reported in an appendix table for industry groups

### E268 — In T1, T2 versus C on O3, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E268_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Reply Conversation Count | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.27 | -0.27 | difference_in_differences |  | 0.44 |  |  |  |  |  | p. 10 ✗ “-0.27 (0.44)” |  |

*Why E268_T8 is the main estimate:* Reported in an appendix table for industry groups

### E269 — In T1, T1 versus C on O4, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E269_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Read Duration (min) | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences |  | 0.015 |  |  | < 0.01 |  |  | p. 10 ✗ “-0.06** (0.015)” |  |

*Why E269_T8 is the main estimate:* Reported in an appendix table for industry groups

### E270 — In T1, T2 versus C on O4, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E270_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Read Duration (min) | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.15** | -0.15 | difference_in_differences |  | 0.03 |  |  | < 0.01 |  |  | p. 10 ✗ “-0.15** (0.03)” |  |

*Why E270_T8 is the main estimate:* Reported in an appendix table for industry groups

### E271 — In T1, T1 versus C on O5, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E271_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row log(Read Duration) | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.08** | -0.08 | difference_in_differences |  | 0.013 |  |  | < 0.01 |  |  | p. 10 ✗ “-0.08** (0.013)” |  |

*Why E271_T8 is the main estimate:* Reported in an appendix table for industry groups

### E272 — In T1, T2 versus C on O5, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E272_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row log(Read Duration) | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -0.18** | -0.18 | difference_in_differences |  | 0.03 |  |  | < 0.01 |  |  | p. 10 ✗ “-0.18** (0.03)” |  |

*Why E272_T8 is the main estimate:* Reported in an appendix table for industry groups

### E273 — In T1, T1 versus C on O6, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E273_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Read Duration (min) | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -13.88** | -13.88 | difference_in_differences |  | 2.68 |  |  | < 0.01 |  |  | p. 10 ✗ “-13.88** (2.68)” |  |

*Why E273_T8 is the main estimate:* Reported in an appendix table for industry groups

### E274 — In T1, T2 versus C on O6, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E274_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Total Read Duration (min) | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -32.41** | -32.41 | difference_in_differences |  | 6.27 |  |  | < 0.01 |  |  | p. 10 ✗ “-32.41** (6.27)” |  |

*Why E274_T8 is the main estimate:* Reported in an appendix table for industry groups

### E275 — In T1, T1 versus C on O7, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E275_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -13.70 | -13.7 | difference_in_differences |  | 8.03 |  |  |  |  |  | p. 10 ✗ “-13.70 (8.03)” |  |

*Why E275_T8 is the main estimate:* Reported in an appendix table for industry groups

### E276 — In T1, T2 versus C on O7, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E276_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Time to Reply from Read Start Time (min) | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | -32.09 | -32.09 | difference_in_differences |  | 18.78 |  |  |  |  |  | p. 10 ✓ “-32.09 (18.78)” |  |

*Why E276_T8 is the main estimate:* Reported in an appendix table for industry groups

### E277 — In T1, T1 versus C on O15, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E277_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Session Duration (min) | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 7.89* | 7.89 | difference_in_differences |  | 3.16 |  |  | < 0.05 |  |  | p. 10 ✗ “7.89* (3.16)” |  |

*Why E277_T8 is the main estimate:* Reported in an appendix table for industry groups

### E278 — In T1, T2 versus C on O15, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E278_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Total Session Duration (min) | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 17.74* | 17.74 | difference_in_differences |  | 7.09 |  |  | < 0.05 |  |  | p. 10 ✗ “17.74* (7.09)” |  |

*Why E278_T8 is the main estimate:* Reported in an appendix table for industry groups

### E279 — In T1, T1 versus C on O16, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E279_T8 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Scheduled Meetings Attended | DiD with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.36** | 0.36 | difference_in_differences |  | 0.13 |  |  | < 0.01 |  |  | p. 10 ✗ “0.36** (0.13)” |  |

*Why E279_T8 is the main estimate:* Reported in an appendix table for industry groups

### E280 — In T1, T2 versus C on O16, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E280_T8 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Total Scheduled Meetings Attended | IV using random assignment, with individual, year-month, and firm-event month fixed effects |  |  |  |  |  |  |  | 0.80** | 0.8 | difference_in_differences |  | 0.3 |  |  | < 0.01 |  |  | p. 10 ✗ “0.80** (0.30)” |  |

*Why E280_T8 is the main estimate:* Reported in an appendix table for industry groups

### E281 — In T1, T1 versus C on O17, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_281 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences |  |  |  |  |  |  |  | 0.06 | 0.06 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.03) \| 0.10 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.06 (0.03) \| 0.13 (0.07) \|” |  |

*Why est_281 is the main estimate:* Appendix table

### E282 — In T1, T2 versus C on O17, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_282 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.13 | 0.13 | difference_in_differences |  | 0.07 |  |  |  |  |  | p. 10 ✓ “\| Joined Scheduled Meeting 5 Min Late \| 0.05 (0.03) \| 0.10 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.06 (0.03) \| 0.13 (0.07) \|” |  |

*Why est_282 is the main estimate:* Appendix table

### E283 — In T1, T1 versus C on O18, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_283 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences |  |  |  |  |  |  |  | 0.09** | 0.09 | difference_in_differences |  | 0.03 |  |  | ** |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.03 (0.03) \| 0.06 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.09** (0.03) \| 0.20** (0.07) \|” |  |

*Why est_283 is the main estimate:* Appendix table

### E284 — In T1, T2 versus C on O18, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_284 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Left Scheduled Meeting 10 Min Early | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.20** | 0.2 | difference_in_differences |  | 0.07 |  |  | ** |  |  | p. 10 ✓ “\| Left Scheduled Meeting 10 Min Early \| 0.03 (0.03) \| 0.06 (0.07) \| 0.03 (0.03) \| 0.09 (0.07) \| 0.09** (0.03) \| 0.20** (0.07) \|” |  |

*Why est_284 is the main estimate:* Appendix table

### E285 — In T1, T1 versus C on O8, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_285 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences |  |  |  |  |  |  |  | 0.12 | 0.12 | difference_in_differences |  | 0.06 |  |  |  |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.24** (0.09) \| 0.53** (0.19) \| 0.02 (0.07) \| 0.05 (0.20) \| 0.12 (0.06) \| 0.26 (0.14) \|” |  |

*Why est_285 is the main estimate:* Appendix table

### E286 — In T1, T2 versus C on O8, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_286 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.26 | 0.26 | difference_in_differences |  | 0.14 |  |  |  |  |  | p. 10 ✓ “\| Wrd, Exl, Ppt Files Edited \| 0.24** (0.09) \| 0.53** (0.19) \| 0.02 (0.07) \| 0.05 (0.20) \| 0.12 (0.06) \| 0.26 (0.14) \|” |  |

*Why est_286 is the main estimate:* Appendix table

### E287 — In T1, T1 versus C on O9, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_287 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Word Docs Created | Difference-in-differences |  |  |  |  |  |  |  | 0.010 | 0.01 | difference_in_differences |  | 0.015 |  |  |  |  |  | p. 10 ✓ “\| Word Docs Created \| 0.06** (0.02) \| 0.12** (0.05) \| 0.02 (0.02) \| 0.06 (0.05) \| 0.010 (0.015) \| 0.02 (0.03) \|” |  |

*Why est_287 is the main estimate:* Appendix table

### E288 — In T1, T2 versus C on O9, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_288 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Word Docs Created | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Word Docs Created \| 0.06** (0.02) \| 0.12** (0.05) \| 0.02 (0.02) \| 0.06 (0.05) \| 0.010 (0.015) \| 0.02 (0.03) \|” |  |

*Why est_288 is the main estimate:* Appendix table

### E289 — In T1, T1 versus C on O10, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_289 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences |  |  |  |  |  |  |  | 0.009 | 0.009 | difference_in_differences |  | 0.015 |  |  |  |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.07** (0.02) \| 0.14** (0.05) \| 0.03 (0.02) \| 0.08 (0.05) \| 0.009 (0.015) \| 0.02 (0.03) \|” |  |

*Why est_289 is the main estimate:* Appendix table

### E290 — In T1, T2 versus C on O10, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_290 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Primary Editor Word Docs | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Primary Editor Word Docs \| 0.07** (0.02) \| 0.14** (0.05) \| 0.03 (0.02) \| 0.08 (0.05) \| 0.009 (0.015) \| 0.02 (0.03) \|” |  |

*Why est_290 is the main estimate:* Appendix table

### E291 — In T1, T1 versus C on O11, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_291 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Read Others’ Word Docs | Difference-in-differences |  |  |  |  |  |  |  | 0.05** | 0.05 | difference_in_differences |  | 0.02 |  |  | ** |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.11** (0.03) \| 0.23** (0.05) \| 0.003 (0.02) \| 0.008 (0.05) \| 0.05** (0.02) \| 0.10** (0.04) \|” |  |

*Why est_291 is the main estimate:* Appendix table

### E292 — In T1, T2 versus C on O11, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_292 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Read Others’ Word Docs | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.10** | 0.1 | difference_in_differences |  | 0.04 |  |  | ** |  |  | p. 10 ✓ “\| Read Others’ Word Docs \| 0.11** (0.03) \| 0.23** (0.05) \| 0.003 (0.02) \| 0.008 (0.05) \| 0.05** (0.02) \| 0.10** (0.04) \|” |  |

*Why est_292 is the main estimate:* Appendix table

### E293 — In T1, T1 versus C on O12, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_293 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences |  |  |  |  |  |  |  | -1.52** | -1.52 | difference_in_differences |  | 0.4 |  |  | ** |  |  | p. 10 ✓ “\| Time to Complete (days) \| -1.07* (0.47) \| -1.81* (0.79) \| -0.10 (0.38) \| -0.26 (0.97) \| -1.52** (0.40) \| -2.74** (0.73) \|” |  |

*Why est_293 is the main estimate:* Appendix table

### E294 — In T1, T2 versus C on O12, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_294 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Time to Complete (days) | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -2.74** | -2.74 | difference_in_differences |  | 0.73 |  |  | ** |  |  | p. 10 ✓ “\| Time to Complete (days) \| -1.07* (0.47) \| -1.81* (0.79) \| -0.10 (0.38) \| -0.26 (0.97) \| -1.52** (0.40) \| -2.74** (0.73) \|” |  |

*Why est_294 is the main estimate:* Appendix table

### E295 — In T1, T1 versus C on O13, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_295 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Completed Word Docs in≤1 wk | Difference-in-differences |  |  |  |  |  |  |  | 0.000 | 0.0 | difference_in_differences |  | 0.012 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| 0.04* (0.02) \| 0.08* (0.04) \| 0.02 (0.013) \| 0.06 (0.04) \| 0.000 (0.012) \| 0.000 (0.03) \|” |  |

*Why est_295 is the main estimate:* Appendix table

### E296 — In T1, T2 versus C on O13, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_296 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Completed Word Docs in≤1 wk | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | 0.000 | 0.0 | difference_in_differences |  | 0.03 |  |  |  |  |  | p. 10 ✓ “\| Completed Word Docs in≤1 wk \| 0.04* (0.02) \| 0.08* (0.04) \| 0.02 (0.013) \| 0.06 (0.04) \| 0.000 (0.012) \| 0.000 (0.03) \|” |  |

*Why est_296 is the main estimate:* Appendix table

### E297 — In T1, T1 versus C on O14, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_297 | main | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Completed Word Docs in>1 wk | Difference-in-differences |  |  |  |  |  |  |  | -0.011* | -0.011 | difference_in_differences |  | 0.005 |  |  | * |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| 0.007 (0.008) \| 0.02 (0.02) \| 0.006 (0.005) \| 0.02 (0.015) \| -0.011* (0.005) \| -0.02* (0.011) \|” |  |

*Why est_297 is the main estimate:* Appendix table

### E298 — In T1, T2 versus C on O14, for Telecommunications + Technology

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_298 | main | Table VIII, col Telecommunications + Technology Copilot User (SE), row Completed Word Docs in>1 wk | Instrumental variables difference-in-differences |  |  |  |  |  |  |  | -0.02* | -0.02 | difference_in_differences |  | 0.011 |  |  | * |  |  | p. 10 ✓ “\| Completed Word Docs in>1 wk \| 0.007 (0.008) \| 0.02 (0.02) \| 0.006 (0.005) \| 0.02 (0.015) \| -0.011* (0.005) \| -0.02* (0.011) \|” |  |

*Why est_298 is the main estimate:* Appendix table

### E299 — In T1, T1 versus C on O15, for by Firm Avg. Pre-period Weekly Meetings

*No estimate mapped.*

### Estimands without a number

- E299: Figure 4 shows the effect on total time in teams meetings by firm average pre-period weekly meetings, but does not print any numbers for the effect size.

*Pass c was asked in 8 request(s) of 40, 40, 40, 40, 40, 40, 40, 19 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "difference_in_differences" (p. 4 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["private_admin_data"] (p. 3 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 5 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | null |
| sample_size | 6000 (p. 3 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "Uses passively collected M365 product telemetry to measure work patterns." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Workers' weekly behaviors in Outlook, Teams, and Office" |
| task_label | "other" [proposed: general office work] (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "The task represents general knowledge work tracked passively via M365 product telemetry." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "designated control workers" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "designated control workers" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Copilot Licensees" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "workers in the experiment who were randomly allocated a Copilot license" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "randomly allocated a Copilot license" (p. 1 ✓) |
| arm_notes | "Intent-to-treat (ITT) group." |
| ai_model | "M365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Copilot Users" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "people who actually use Copilot" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "actively using Copilot" (p. 4 ✓) |
| arm_notes | "Treatment-on-the-treated (TOT) group derived using an instrumental variable framework." |
| ai_model | "M365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 452 result row(s) (154 reference-arm rows, 452 marked main). Quotes found: 801/801.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Messages Read | Full Panel |  | reference | ✓ |  | 164.42 |  |  |  |  | Table II, col Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Full Panel |  | main | ✓ |  |  |  | -9.31** | 0.76 | ** | Table II, col Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Full Panel |  | main | ✓ |  |  |  | -23.58** | 1.92 | ** | Table II, col Copilot Users (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Full Panel |  | reference | ✓ |  | 3.86 |  |  |  |  | Table II, col Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Full Panel |  | main | ✓ |  |  |  | -0.03** | 0.01 | ** | Table II, col Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Full Panel |  | main | ✓ |  |  |  | -0.07* | 0.02 | * | Table II, col Copilot Users (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Full Panel |  | reference | ✓ |  | 13.5 |  |  |  |  | Table II, col Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Full Panel |  | main | ✓ |  |  |  | -0.23* | 0.08 | * | Table II, col Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Full Panel |  | main | ✓ |  |  |  | -0.56* | 0.19 | * | Table II, col Copilot Users (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Full Panel |  | reference | ✓ |  | 1.16 |  |  |  |  | Table II, col Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -0.04** | 0.01 | ** | Table II, col Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -0.10** | 0.02 | ** | Table II, col Copilot Users (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Full Panel |  | reference | ✓ |  |  |  |  |  |  | Table II, col Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Full Panel |  | main | ✓ |  |  |  | -0.06** | 0.0001 | ** | Table II, col Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Full Panel |  | main | ✓ |  |  |  | -0.15** | 0.0002 | ** | Table II, col Copilot Users (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Full Panel |  | reference | ✓ |  | 170.16 |  |  |  |  | Table II, col Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -12.30** | 1.23 | ** | Table II, col Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -31.16** | 3.11 | ** | Table II, col Copilot Users (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Full Panel |  | reference | ✓ |  | 476.31 |  |  |  |  | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Full Panel |  | main | ✓ |  |  |  | -18.37** | 3.94 | ** | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Full Panel |  | main | ✓ |  |  |  | -46.35** | 9.96 | ** | Table II, col Copilot Users (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Messages Read | Individual Contributor (IC) |  | reference | ✓ |  | 131.36 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Messages Read |
| T1 | T1 | C | Messages Read | Individual Contributor (IC) |  | main | ✓ |  |  |  | -5.02* | 2.27 | * | Table III, col Copilot License Effect (SE) IC, row Messages Read |
| T1 | C |  | Messages Read | Manager (Mgr) |  | reference | ✓ |  | 199.21 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Messages Read |
| T1 | T1 | C | Messages Read | Manager (Mgr) |  | main | ✓ |  |  |  | -10.36** | 3.45 | ** | Table III, col Copilot License Effect (SE) Mgr, row Messages Read |
| T1 | C |  | log(Read Duration) | Individual Contributor (IC) |  | reference | ✓ |  |  |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -0.05** | 0.02 | ** | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) |
| T1 | C |  | log(Read Duration) | Manager (Mgr) |  | reference | ✓ |  |  |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Manager (Mgr) |  | main | ✓ |  |  |  | -0.03 | 0.02 |  | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Individual Contributor (IC) |  | reference | ✓ |  | 157.33 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -7.91 | 4.04 |  | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) |
| T1 | C |  | Total Read Duration (min) | Manager (Mgr) |  | reference | ✓ |  | 221.42 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Manager (Mgr) |  | main | ✓ |  |  |  | -4.73 | 6.16 |  | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Individual Contributor (IC) |  | reference | ✓ |  | 434.41 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -44.40** | 13.86 | ** | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Manager (Mgr) |  | reference | ✓ |  | 446.27 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Manager (Mgr) |  | main | ✓ |  |  |  | 6.13 | 14.0 |  | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Full Panel |  | reference | ✓ |  | 4.295 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Full Panel |  | main | ✓ |  |  |  | 0.069* | 0.032 | * | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Full Panel |  | main | ✓ |  |  |  | 0.166* | 0.078 | * | Table IV, col Copilot Users (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Full Panel |  | reference | ✓ |  | 0.438 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Full Panel |  | main | ✓ |  |  |  | 0.020* | 0.008 | * | Table IV, col Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Full Panel |  | main | ✓ |  |  |  | 0.495* | 0.019 | * | Table IV, col Copilot Users (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Full Panel |  | reference | ✓ |  | 0.437 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.023** | 0.008 | ** | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.056** | 0.019 | ** | Table IV, col Copilot Users (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Full Panel |  | reference | ✓ |  | 0.526 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.031** | 0.008 | ** | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.075** | 0.021 | ** | Table IV, col Copilot Users (SE), row Read Other’s Word Docs |
| T1 | C |  | Time to Complete (days) | Full Panel |  | reference | ✓ |  | 7.505 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Full Panel |  | main | ✓ |  |  |  | -0.477** | 0.177 | ** | Table IV, col Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Full Panel |  | main | ✓ |  |  |  | -0.933** | 0.346 | ** | Table IV, col Copilot Users (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Full Panel |  | reference | ✓ |  | 0.314 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Full Panel |  | main | ✓ |  |  |  | 0.012 | 0.006 |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Full Panel |  | main | ✓ |  |  |  | 0.029 | 0.015 |  | Table IV, col Copilot Users (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Full Panel |  | reference | ✓ |  | 0.103 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Full Panel |  | main | ✓ |  |  |  | -0.0002 | 0.003 |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Full Panel |  | main | ✓ |  |  |  | -0.0005 | 0.006 |  | Table IV, col Copilot Users (SE), row Completed Word Docs in > 1 wk |
| T1 | C |  | Total Session Duration Minutes | Full Panel |  | reference | ✓ |  | 248.67 |  |  |  |  | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes |
| T1 | T1 | C | Total Session Duration Minutes | Full Panel |  | main | ✓ |  |  |  | 2.38 | 1.32 |  | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes |
| T1 | T2 | C | Total Session Duration Minutes | Full Panel |  | main | ✓ |  |  |  | 5.78 | 3.19 |  | Table V, col Copilot Users (SE), row Total Session Duration Minutes |
| T1 | C |  | Total Scheduled Meetings Attended | Full Panel |  | reference | ✓ |  | 10.4 |  |  |  |  | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Full Panel |  | main | ✓ |  |  |  | 0.11 | 0.05 |  | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Full Panel |  | main | ✓ |  |  |  | 0.26 | 0.13 |  | Table V, col Copilot Users (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Full Panel |  | reference | ✓ |  | 1.71 |  |  |  |  | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Full Panel |  | main | ✓ |  |  |  | 0.05** | 0.01 | < 0.01 | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Full Panel |  | main | ✓ |  |  |  | 0.12** | 0.03 | < 0.01 | Table V, col Copilot Users (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Full Panel |  | reference | ✓ |  | 1.72 |  |  |  |  | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Full Panel |  | main | ✓ |  |  |  | 0.04** | 0.01 | < 0.01 | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Full Panel |  | main | ✓ |  |  |  | 0.11** | 0.03 | < 0.01 | Table V, col Copilot Users (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Total Session Duration Minutes | Positive Firms |  | reference | ✓ |  | 200.83 |  |  |  |  | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms |
| T1 | T1 | C | Total Session Duration Minutes | Positive Firms |  | main | ✓ |  |  |  | 26.52** | 3.94 | < 0.01 | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms |
| T1 | C |  | Total Session Duration Minutes | Negative Firms |  | reference | ✓ |  | 267.28 |  |  |  |  | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms |
| T1 | T1 | C | Total Session Duration Minutes | Negative Firms |  | main | ✓ |  |  |  | -25.19** | 4.29 | < 0.01 | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms |
| T1 | C |  | Messages Read | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Telecommunications |  | main | ✓ |  |  |  | -6.04** | 1.82 | < 0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Telecommunications |  | main | ✓ |  |  |  | -13.82** | 4.16 | < 0.01 | Table VII, col Telecommunications Copilot User (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Telecommunications |  | main | ✓ |  |  |  | 0.02 | 0.03 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Telecommunications |  | main | ✓ |  |  |  | 0.04 | 0.05 |  | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Telecommunications |  | main | ✓ |  |  |  | 0.05 | 0.2 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Telecommunications |  | main | ✓ |  |  |  | 0.11 | 0.45 |  | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Telecommunications |  | main | ✓ |  |  |  | -0.05** | 0.02 | < 0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Telecommunications |  | main | ✓ |  |  |  | -0.13** | 0.04 | < 0.01 | Table VII, col Telecommunications Copilot User (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Telecommunications |  | main | ✓ |  |  |  | -0.06** | 0.014 | < 0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Telecommunications |  | main | ✓ |  |  |  | -0.14** | 0.03 | < 0.01 | Table VII, col Telecommunications Copilot User (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Telecommunications |  | main | ✓ |  |  |  | -10.95** | 2.84 | < 0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Telecommunications |  | main | ✓ |  |  |  | -25.07** | 6.52 | < 0.01 | Table VII, col Telecommunications Copilot User (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Telecommunications |  | main | ✓ |  |  |  | -22.48* | 9.1 | < 0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Telecommunications |  | main | ✓ |  |  |  | -51.21* | 20.7 | < 0.05 | Table VII, col Telecommunications Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Total Session Duration Minutes | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Telecommunications |  | main | ✓ |  |  |  | 7.43 | 3.76 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Session Duration Minutes | Telecommunications |  | main | ✓ |  |  |  | 16.51 | 8.32 |  | Table VII, col Telecommunications Copilot User (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Telecommunications |  | main | ✓ |  |  |  | 0.36* | 0.16 | < 0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Telecommunications |  | main | ✓ |  |  |  | 0.81* | 0.35 | < 0.05 | Table VII, col Telecommunications Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Telecommunications |  | main | ✓ |  |  |  | 0.05 | 0.04 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Telecommunications |  | main | ✓ |  |  |  | 0.10 | 0.08 |  | Table VII, col Telecommunications Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Telecommunications |  | main | ✓ |  |  |  | 0.08 | 0.04 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Telecommunications |  | main | ✓ |  |  |  | 0.17 | 0.09 |  | Table VII, col Telecommunications Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Telecommunications |  | main | ✓ |  |  |  | 0.14 | 0.08 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Telecommunications |  | main | ✓ |  |  |  | 0.31 | 0.17 |  | Table VII, col Telecommunications Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Telecommunications |  | main | ✓ |  |  |  | 0.005 | 0.02 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Telecommunications |  | main | ✓ |  |  |  | 0.011 | 0.04 |  | Table VII, col Telecommunications Copilot User (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Telecommunications |  | main | ✓ |  |  |  | 0.007 | 0.02 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Telecommunications |  | main | ✓ |  |  |  | 0.02 | 0.04 |  | Table VII, col Telecommunications Copilot User (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Telecommunications |  | main | ✓ |  |  |  | 0.04* | 0.02 | < 0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Telecommunications |  | main | ✓ |  |  |  | 0.09* | 0.04 | < 0.05 | Table VII, col Telecommunications Copilot User (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Telecommunications |  | main | ✓ |  |  |  | -1.11* | 0.46 | < 0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Telecommunications |  | main | ✓ |  |  |  | -1.97* | 0.82 | < 0.05 | Table VII, col Telecommunications Copilot User (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Telecommunications |  | main | ✓ |  |  |  | -0.009 | 0.014 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Telecommunications |  | main | ✓ |  |  |  | -0.02 | 0.03 |  | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Telecommunications |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Telecommunications |  | main | ✓ |  |  |  | -0.008 | 0.006 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Telecommunications |  | main | ✓ |  |  |  | -0.02 | 0.013 |  | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Messages Read | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Professional Services |  | main | ✓ |  |  |  | -8.13** | 1.8 | ** | Table VII, col Professional Services Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Professional Services |  | main | ✓ |  |  |  | -22.53** | 4.99 | ** | Table VII, col Professional Services Copilot User (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Professional Services |  | main | ✓ |  |  |  | -0.07* | 0.03 | * | Table VII, col Professional Services Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Professional Services |  | main | ✓ |  |  |  | -0.18* | 0.07 | * | Table VII, col Professional Services Copilot User (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Professional Services |  | main | ✓ |  |  |  | -0.18 | 0.21 |  | Table VII, col Professional Services Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Professional Services |  | main | ✓ |  |  |  | -0.51 | 0.59 |  | Table VII, col Professional Services Copilot User (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Professional Services |  | main | ✓ |  |  |  | -0.010 | 0.02 |  | Table VII, col Professional Services Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Professional Services |  | main | ✓ |  |  |  | -0.03 | 0.06 |  | Table VII, col Professional Services Copilot User (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Professional Services |  | main | ✓ |  |  |  | -0.04* | 0.02 | * | Table VII, col Professional Services Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Professional Services |  | main | ✓ |  |  |  | -0.11* | 0.05 | * | Table VII, col Professional Services Copilot User (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Professional Services |  | main | ✓ |  |  |  | -6.68* | 3.19 | * | Table VII, col Professional Services Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Professional Services |  | main | ✓ |  |  |  | -18.51* | 8.81 | * | Table VII, col Professional Services Copilot User (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Professional Services |  | main | ✓ |  |  |  | -35.49** | 11.23 | ** | Table VII, col Professional Services Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Professional Services |  | main | ✓ |  |  |  | -95.24** | 30.25 | ** | Table VII, col Professional Services Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Total Session Duration Minutes | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Professional Services |  | main | ✓ |  |  |  | -7.89* | 3.55 | * | Table VII, col Professional Services Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Session Duration Minutes | Professional Services |  | main | ✓ |  |  |  | -21.92* | 9.93 | * | Table VII, col Professional Services Copilot User (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Professional Services |  | main | ✓ |  |  |  | -0.24 | 0.15 |  | Table VII, col Professional Services Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Professional Services |  | main | ✓ |  |  |  | -0.66 | 0.41 |  | Table VII, col Professional Services Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Professional Services |  | main | ✓ |  |  |  | -0.004 | 0.03 |  | Table VII, col Professional Services Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Professional Services |  | main | ✓ |  |  |  | -0.011 | 0.08 |  | Table VII, col Professional Services Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Professional Services |  | main | ✓ |  |  |  | 0.007 | 0.03 |  | Table VII, col Professional Services Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Professional Services |  | main | ✓ |  |  |  | 0.02 | 0.08 |  | Table VII, col Professional Services Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Professional Services |  | main | ✓ |  |  |  | 0.10 | 0.1 |  | Table VII, col Professional Services Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Professional Services |  | main | ✓ |  |  |  | 0.29 | 0.26 |  | Table VII, col Professional Services Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Professional Services |  | main | ✓ |  |  |  | 0.02 | 0.03 |  | Table VII, col Professional Services Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Professional Services |  | main | ✓ |  |  |  | 0.05 | 0.07 |  | Table VII, col Professional Services Copilot User (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Professional Services |  | main | ✓ |  |  |  | 0.008 | 0.03 |  | Table VII, col Professional Services Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Professional Services |  | main | ✓ |  |  |  | 0.02 | 0.07 |  | Table VII, col Professional Services Copilot User (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Professional Services |  | main | ✓ |  |  |  | 0.06 | 0.03 |  | Table VII, col Professional Services Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Professional Services |  | main | ✓ |  |  |  | 0.16 | 0.08 |  | Table VII, col Professional Services Copilot User (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Professional Services |  | main | ✓ |  |  |  | 0.13 | 0.46 |  | Table VII, col Professional Services Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Professional Services |  | main | ✓ |  |  |  | 0.28 | 0.98 |  | Table VII, col Professional Services Copilot User (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Professional Services |  | main | ✓ |  |  |  | -0.009 | 0.02 |  | Table VII, col Professional Services Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Professional Services |  | main | ✓ |  |  |  | -0.03 | 0.05 |  | Table VII, col Professional Services Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Professional Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Professional Services Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Professional Services |  | main | ✓ |  |  |  | 0.003 | 0.009 |  | Table VII, col Professional Services Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Professional Services |  | main | ✓ |  |  |  | 0.007 | 0.03 |  | Table VII, col Professional Services Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Messages Read | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Banking and Financial Services |  | main | ✓ |  |  |  | -9.53** | 2.42 | ** | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Banking and Financial Services |  | main | ✓ |  |  |  | -22.56** | 5.72 | ** | Table VII, col Banking and Financial Services Copilot User (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Banking and Financial Services |  | main | ✓ |  |  |  | -0.04 | 0.03 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Banking and Financial Services |  | main | ✓ |  |  |  | -0.09 | 0.07 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Banking and Financial Services |  | main | ✓ |  |  |  | -0.41 | 0.22 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Banking and Financial Services |  | main | ✓ |  |  |  | -0.93 | 0.51 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Banking and Financial Services |  | main | ✓ |  |  |  | -0.04 | 0.02 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Banking and Financial Services |  | main | ✓ |  |  |  | -0.09 | 0.05 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Banking and Financial Services |  | main | ✓ |  |  |  | -0.07** | 0.02 | ** | Table VII, col Banking and Financial Services Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Banking and Financial Services |  | main | ✓ |  |  |  | -0.16** | 0.04 | ** | Table VII, col Banking and Financial Services Copilot User (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Banking and Financial Services |  | main | ✓ |  |  |  | -12.55** | 4.27 | ** | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Banking and Financial Services |  | main | ✓ |  |  |  | -29.74** | 10.09 | ** | Table VII, col Banking and Financial Services Copilot User (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Banking and Financial Services |  | main | ✓ |  |  |  | -29.90* | 11.78 | * | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Banking and Financial Services |  | main | ✓ |  |  |  | -71.64* | 28.24 | * | Table VII, col Banking and Financial Services Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Total Session Duration Minutes | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Banking and Financial Services |  | main | ✓ |  |  |  | 6.43 | 4.03 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Session Duration Minutes | Banking and Financial Services |  | main | ✓ |  |  |  | 14.71 | 9.19 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Banking and Financial Services |  | main | ✓ |  |  |  | 0.30 | 0.17 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Banking and Financial Services |  | main | ✓ |  |  |  | 0.68 | 0.39 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Banking and Financial Services |  | main | ✓ |  |  |  | 0.08* | 0.04 | * | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Banking and Financial Services |  | main | ✓ |  |  |  | 0.17* | 0.08 | * | Table VII, col Banking and Financial Services Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Banking and Financial Services |  | main | ✓ |  |  |  | 0.07 | 0.04 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Banking and Financial Services |  | main | ✓ |  |  |  | 0.15 | 0.09 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Banking and Financial Services |  | main | ✓ |  |  |  | -0.02 | 0.09 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Banking and Financial Services |  | main | ✓ |  |  |  | -0.06 | 0.2 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Banking and Financial Services |  | main | ✓ |  |  |  | -0.004 | 0.02 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Banking and Financial Services |  | main | ✓ |  |  |  | -0.008 | 0.05 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Banking and Financial Services |  | main | ✓ |  |  |  | 0.008 | 0.02 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Banking and Financial Services |  | main | ✓ |  |  |  | 0.02 | 0.05 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Banking and Financial Services |  | main | ✓ |  |  |  | -0.02 | 0.02 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Banking and Financial Services |  | main | ✓ |  |  |  | -0.05 | 0.05 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Banking and Financial Services |  | main | ✓ |  |  |  | -0.94 | 0.5 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Banking and Financial Services |  | main | ✓ |  |  |  | -1.64 | 0.87 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Banking and Financial Services |  | main | ✓ |  |  |  | 0.02 | 0.02 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Banking and Financial Services |  | main | ✓ |  |  |  | 0.04 | 0.04 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Banking and Financial Services |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Banking and Financial Services |  | main | ✓ |  |  |  | -0.008 | 0.007 |  | Table VII, col Banking and Financial Services Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Banking and Financial Services |  | main | ✓ |  |  |  | -0.02 | 0.02 |  | Table VII, col Banking and Financial Services Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Messages Read | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Construction and Manufacturing |  | main | ✓ |  |  |  | -1.18 | 2.49 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Construction and Manufacturing |  | main | ✓ |  |  |  | -4.94 | 10.36 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.02 | 0.03 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.07 | 0.11 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.05 | 0.28 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.18 | 1.07 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.03 | 0.03 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.15 | 0.11 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.04 | 0.02 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.15 | 0.08 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Construction and Manufacturing |  | main | ✓ |  |  |  | -9.93* | 4.39 | <0.05 | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Construction and Manufacturing |  | main | ✓ |  |  |  | -41.45* | 18.48 | <0.05 | Table VII, col Construction and Manufacturing Copilot User (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Construction and Manufacturing |  | main | ✓ |  |  |  | -13.03 | 13.43 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Construction and Manufacturing |  | main | ✓ |  |  |  | -53.58 | 55.35 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Total Session Duration Minutes | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.91 | 3.33 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Session Duration Minutes | Construction and Manufacturing |  | main | ✓ |  |  |  | -3.47 | 12.74 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.04 | 0.14 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.16 | 0.52 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.002 | 0.04 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.009 | 0.14 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.009 | 0.04 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.04 | 0.14 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.005 | 0.09 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.02 | 0.33 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.02 | 0.03 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.07 | 0.11 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.03 | 0.03 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.11 | 0.11 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.008 | 0.03 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.03 | 0.12 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.18 | 0.6 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Construction and Manufacturing |  | main | ✓ |  |  |  | -0.58 | 1.92 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.005 | 0.02 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.02 | 0.09 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Construction and Manufacturing |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.010 | 0.009 |  | Table VII, col Construction and Manufacturing Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Construction and Manufacturing |  | main | ✓ |  |  |  | 0.04 | 0.04 |  | Table VII, col Construction and Manufacturing Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Messages Read | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Retail + Consumer Goods |  | main | ✓ |  |  |  | -17.56** | 2.32 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Retail + Consumer Goods |  | main | ✓ |  |  |  | -39.25** | 5.15 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.03 | 0.03 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.05 | 0.06 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.24 | 0.23 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.51 | 0.49 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.007 | 0.02 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.02 | 0.05 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.06** | 0.02 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.14** | 0.04 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -13.86** | 3.46 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -31.01** | 7.7 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -21.82 | 11.48 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -48.88 | 25.73 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Total Session Duration Minutes | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Retail + Consumer Goods |  | main | ✓ |  |  |  | -2.05 | 3.78 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Session Duration Minutes | Retail + Consumer Goods |  | main | ✓ |  |  |  | -4.40 | 8.14 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.12 | 0.15 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Retail + Consumer Goods |  | main | ✓ |  |  |  | -0.25 | 0.33 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.05 | 0.03 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.10 | 0.07 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.03 | 0.03 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.06 | 0.07 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.24** | 0.09 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.53** | 0.19 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.06** | 0.02 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.12** | 0.05 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.07** | 0.02 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.14** | 0.05 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.11** | 0.03 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.23** | 0.05 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -1.07* | 0.47 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Retail + Consumer Goods |  | main | ✓ |  |  |  | -1.81* | 0.79 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.04* | 0.02 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.08* | 0.04 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Retail + Consumer Goods |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.007 | 0.008 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Retail + Consumer Goods |  | main | ✓ |  |  |  | 0.02 | 0.02 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Messages Read | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -9.98** | 1.53 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -27.86** | 4.27 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.03 | 0.02 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.08 | 0.05 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.012 | 0.17 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.03 | 0.45 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.04** | 0.013 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.10** | 0.04 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.05** | 0.011 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.13** | 0.03 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -13.66** | 2.35 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -38.16** | 6.61 | <0.01 | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -14.18 | 7.9 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -39.63 | 22.11 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Total Session Duration Minutes | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 3.74 | 2.39 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Session Duration Minutes | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 10.15 | 6.47 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.16 | 0.1 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.44 | 0.26 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.03 | 0.03 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.09 | 0.07 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.03 | 0.03 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.09 | 0.07 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.02 | 0.07 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.05 | 0.2 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.02 | 0.02 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.06 | 0.05 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.03 | 0.02 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.08 | 0.05 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.003 | 0.02 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.008 | 0.05 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.10 | 0.38 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | -0.26 | 0.97 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.02 | 0.013 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.06 | 0.04 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Construction & Manufacturing + Energy & Mining |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.006 | 0.005 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Construction & Manufacturing + Energy & Mining |  | main | ✓ |  |  |  | 0.02 | 0.015 |  | Table VIII, col Construction & Manufacturing + Energy & Mining Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Messages Read | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Telecommunications + Technology |  | main | ✓ |  |  |  | -6.58** | 1.69 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | Telecommunications + Technology |  | main | ✓ |  |  |  | -15.37** | 3.94 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot User (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.003 | 0.02 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.007 | 0.05 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.12 | 0.2 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.27 | 0.44 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.06** | 0.015 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.15** | 0.03 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot User (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.08** | 0.013 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.18** | 0.03 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot User (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Telecommunications + Technology |  | main | ✓ |  |  |  | -13.88** | 2.68 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | Telecommunications + Technology |  | main | ✓ |  |  |  | -32.41** | 6.27 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot User (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Telecommunications + Technology |  | main | ✓ |  |  |  | -13.70 | 8.03 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Telecommunications + Technology |  | main | ✓ |  |  |  | -32.09 | 18.78 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Total Session Duration Minutes | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Telecommunications + Technology |  | main | ✓ |  |  |  | 7.89* | 3.16 | < 0.05 | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Session Duration Minutes | Telecommunications + Technology |  | main | ✓ |  |  |  | 17.74* | 7.09 | < 0.05 | Table VIII, col Telecommunications + Technology Copilot User (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.36** | 0.13 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.80** | 0.3 | < 0.01 | Table VIII, col Telecommunications + Technology Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.06 | 0.03 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.13 | 0.07 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.09** | 0.03 | ** | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.20** | 0.07 | ** | Table VIII, col Telecommunications + Technology Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.12 | 0.06 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.26 | 0.14 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.010 | 0.015 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.02 | 0.03 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.009 | 0.015 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.02 | 0.03 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.05** | 0.02 | ** | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.10** | 0.04 | ** | Table VIII, col Telecommunications + Technology Copilot User (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Telecommunications + Technology |  | main | ✓ |  |  |  | -1.52** | 0.4 | ** | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | Telecommunications + Technology |  | main | ✓ |  |  |  | -2.74** | 0.73 | ** | Table VIII, col Telecommunications + Technology Copilot User (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.000 | 0.012 |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | Telecommunications + Technology |  | main | ✓ |  |  |  | 0.000 | 0.03 |  | Table VIII, col Telecommunications + Technology Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Telecommunications + Technology |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.011* | 0.005 | * | Table VIII, col Telecommunications + Technology Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Telecommunications + Technology |  | main | ✓ |  |  |  | -0.02* | 0.011 | * | Table VIII, col Telecommunications + Technology Copilot User (SE), row Completed Word Docs in>1 wk |

### Checks: 72 failing, 111 warnings

- **fail** `tasks[0].results[46].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[47].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[48].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[64].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[65].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[66].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[67].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[68].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[69].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[101].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[102].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[103].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[104].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[105].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[106].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[116].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[117].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[118].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[155].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[156].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[157].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[158].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[159].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[160].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[170].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[171].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[172].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[209].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[210].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[211].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[212].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[213].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[214].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[224].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[225].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[226].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[263].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[264].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[265].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[266].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[267].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[268].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[278].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[279].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[280].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[317].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[318].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[319].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[320].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[321].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[322].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[332].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[333].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[334].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[371].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[372].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[373].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[374].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[375].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[376].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[386].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[387].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[388].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[425].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[426].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[427].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[428].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[429].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[430].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[440].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[441].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **fail** `tasks[0].results[442].finding_type` not_in_options: 'behaviour' is not a category of finding_type
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.76 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 1.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0001 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0002 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 1.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 3.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 3.94 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 9.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 2.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 3.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 4.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 6.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 13.86 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 14.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.346 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 1.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 3.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 3.94 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:se` number_on_page_not_in_quote: se = 4.29 is on the cited page but not in the quote
- **warn** `exhibits[Table II].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table II is never cited although the panel is in use
- **warn** `exhibits[Table III].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean IC” of Table III is never cited although the panel is in use
- **warn** `exhibits[Table III].panels[0].header[2]` exhibit_column_unreferenced: column “Control Mean Mgr” of Table III is never cited although the panel is in use
- **warn** `exhibits[Table IV].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table V is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table VI is never cited although the panel is in use
- **warn** `estimates[E17_TableIII]` duplicate_numbers_across_estimands: the same numbers (effect_value = -0.05, se = 0.02) under estimands E17, E53: E17_TableIII, est_E53
- **warn** `estimates[E18_TableIII]` duplicate_numbers_across_estimands: the same numbers (effect_value = -0.03, se = 0.02) under estimands E18, E229: E18_TableIII, E229_TableVIII
- **warn** `estimates[est_E49]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.02, se = 0.03) under estimands E107, E179, E288, E290, E49: est_E49, E107, E179, est_288, est_290
- **warn** `estimates[est_E51]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.05, se = 0.2) under estimands E250, E51: est_E51, E250_T8
- **warn** `estimates[est_E67]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.08, se = 0.04) under estimands E137, E224, E67: est_E67, est_17, E224_TableVIII
- **warn** `estimates[est_E71]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.005, se = 0.02) under estimands E187, E71: est_E71, E187
- **warn** `estimates[est_E75]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.04, se = 0.02) under estimands E223, E75: est_E75, E223_TableVIII
- **warn** `estimates[est_E80]` duplicate_numbers_across_estimands: the same numbers (effect_value = -0.02, se = 0.03) under estimands E157, E80: est_E80, est_37
- **warn** `estimates[E91]` duplicate_numbers_across_estimands: the same numbers (effect_value = -0.04, se = 0.02) under estimands E125, E163, E91: E91, est_5, E163
- **warn** `estimates[E103]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.007, se = 0.03) under estimands E103, E118: E103, E118
- **warn** `estimates[E110]` duplicate_numbers_across_estimands: the same numbers (effect_value = 0.02, se = 0.07) under estimands E110, E249: E110, E249_T8
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 18 of 18
- estimands: 299 in both runs, 0 only here, 0 only in r2
- estimates: 298 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 40 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('private_admin_data',) by 2 of 3 readings; also ('experimental_data', 'private_admin_data') (1)
- `tasks[0].arms[2].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
