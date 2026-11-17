# Split extraction, a trial — Early Impacts of M365 Copilot (38096ac1ca7b)

Four passes run 2026-11-18 00:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 82,096 input and 139,914 output tokens, about $1.84. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | M365 Copilot Field Experiment | A field experiment measuring how randomized access to M365 Copilot changes work patterns in email, documents, and meetings. | over 6,000 workers across multiple industries, occupations, and levels of seniority | p. 1 ✓ “The experiment involved over 6,000 workers across multiple industries, occupations, and levels of seniority.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | No Copilot license assigned | Designated control workers |  |  | p. 3 ✓ “During the experiment, we collected and analyzed millions of M365 usage signals for both the treated and designated control workers.” |
| T1 | T1 |  |  | Copilot License Effect | Randomly allocated a Copilot license | Workers allocated a Copilot license |  |  | p. 3 ✓ “We worked with 56 firms to randomize the allocation of some of these scarce licenses within a pool of suitable workers” |
| T2 | T1 |  |  | Copilot Users | Actively used Copilot | Workers who actively used Copilot for work |  |  | p. 4 ✓ “In the analyses below, we use an instrumental variable analysis to estimate the effect of a Copilot license on people who actually use Copilot (Copilot users)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Messages Read | count per week | down | performance | output_count | productivity_time | worker | product telemetry data | p. 5 ✓ “Messages Read” |
| O2 | Reply Conversation Length | count | neutral | performance | other | other | worker | product telemetry data | p. 5 ✓ “Reply Conversation Length” |
| O3 | Reply Conversation Count | count per week | neutral | performance | output_count | productivity_time | worker | product telemetry data | p. 5 ✓ “Reply Conversation Count” |
| O4 | Read Duration (min) | minutes per email | down | performance | duration | productivity_time | worker | product telemetry data | p. 5 ✓ “Read Duration (min)” |
| O5 | log(Read Duration) | log minutes | down | performance | duration | productivity_time | worker | product telemetry data | p. 5 ✓ “log(Read Duration)” |
| O6 | Total Read Duration (min) | minutes per week | down | performance | duration | productivity_time | worker | product telemetry data | p. 5 ✓ “Total Read Duration (min)” |
| O7 | Time to Reply from Read Start Time (min) | minutes | down | performance | duration | productivity_time | worker | product telemetry data | p. 5 ✓ “Time to Reply from Read Start Time (min)” |
| O8 | Wrd, Exl, Ppt Files Edited | count per week | up | performance | output_count | productivity_time | worker | product telemetry data | p. 6 ✓ “Wrd, Exl, Ppt Files Edited” |
| O9 | Word Docs Created | count per week | up | performance | output_count | productivity_time | worker | product telemetry data | p. 6 ✓ “Word Docs Created” |
| O10 | Primary Editor Word Docs | count per week | up | performance | output_count | productivity_time | worker | product telemetry data | p. 6 ✓ “Primary Editor Word Docs” |
| O11 | Read Other’s Word Docs | count per week | up | performance | output_count | productivity_time | worker | product telemetry data | p. 6 ✓ “Read Other’s Word Docs” |
| O12 | Time to Complete (days) | days | down | performance | duration | productivity_time | worker | product telemetry data | p. 6 ✓ “Time to Complete (days)” |
| O13 | Completed Word Docs in ≤ 1 wk | count per week | up | performance | output_count | productivity_time | worker | product telemetry data | p. 6 ✓ “Completed Word Docs in ≤ 1 wk” |
| O14 | Completed Word Docs in > 1 wk | count per week | neutral | performance | output_count | productivity_time | worker | product telemetry data | p. 6 ✓ “Completed Word Docs in > 1 wk” |
| O15 | Total Session Duration Minutes | minutes per week | neutral | performance | duration | productivity_time | worker | product telemetry data | p. 7 ✓ “Total Session Duration Minutes” |
| O16 | Total Scheduled Meetings Attended | count per week | neutral | performance | output_count | productivity_time | worker | product telemetry data | p. 7 ✓ “Total Scheduled Meetings Attended” |
| O17 | Joined Scheduled Meeting 5 Min Late | count per week | neutral | behaviour |  | other | worker | product telemetry data | p. 7 ✓ “Joined Scheduled Meeting 5 Min Late” |
| O18 | Left Scheduled Meeting 10 Min Early | count per week | neutral | behaviour |  | other | worker | product telemetry data | p. 7 ✓ “Left Scheduled Meeting 10 Min Early” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T1 versus C on O1, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E2 | T1 | T1 vs C | O2 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T1 versus C on O2, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E3 | T1 | T1 vs C | O3 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T1 versus C on O3, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E4 | T1 | T1 vs C | O4 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T1 versus C on O4, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E5 | T1 | T1 vs C | O5 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T1 versus C on O5, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E6 | T1 | T1 vs C | O6 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T1 versus C on O6, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E7 | T1 | T1 vs C | O7 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T1 versus C on O7, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E8 | T1 | T2 vs C | O1 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T2 versus C on O1, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E9 | T1 | T2 vs C | O2 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T2 versus C on O2, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E10 | T1 | T2 vs C | O3 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T2 versus C on O3, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E11 | T1 | T2 vs C | O4 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T2 versus C on O4, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E12 | T1 | T2 vs C | O5 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T2 versus C on O5, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E13 | T1 | T2 vs C | O6 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T2 versus C on O6, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E14 | T1 | T2 vs C | O7 | Full Panel |  | ai_vs_no_ai |  | Table II | In Task1, T2 versus C on O7, for Full Panel | p. 5 ✓ “Table II: Effect of Copilot on Email Metrics - Full Panel” |
| E15 | T1 | T1 vs C | O1 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O1, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E16 | T1 | T1 vs C | O5 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O5, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E17 | T1 | T1 vs C | O6 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O6, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E18 | T1 | T1 vs C | O7 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O7, for Individual Contributor (IC) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E19 | T1 | T1 vs C | O1 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O1, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E20 | T1 | T1 vs C | O5 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O5, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E21 | T1 | T1 vs C | O6 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O6, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E22 | T1 | T1 vs C | O7 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In Task1, T1 versus C on O7, for Manager (Mgr) | p. 5 ✓ “Table III: Effect of Copilot on Email Metrics - Individual Contributor (IC), Manager (Mgr) Panels” |
| E23 | T1 | T1 vs C | O8 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T1 versus C on O8, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E24 | T1 | T1 vs C | O9 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T1 versus C on O9, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E25 | T1 | T1 vs C | O10 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T1 versus C on O10, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E26 | T1 | T1 vs C | O11 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T1 versus C on O11, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E27 | T1 | T1 vs C | O12 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T1 versus C on O12, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E28 | T1 | T1 vs C | O13 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T1 versus C on O13, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E29 | T1 | T1 vs C | O14 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T1 versus C on O14, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E30 | T1 | T2 vs C | O8 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T2 versus C on O8, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E31 | T1 | T2 vs C | O9 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T2 versus C on O9, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E32 | T1 | T2 vs C | O10 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T2 versus C on O10, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E33 | T1 | T2 vs C | O11 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T2 versus C on O11, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E34 | T1 | T2 vs C | O12 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T2 versus C on O12, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E35 | T1 | T2 vs C | O13 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T2 versus C on O13, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E36 | T1 | T2 vs C | O14 | Full Panel |  | ai_vs_no_ai |  | Table IV | In Task1, T2 versus C on O14, for Full Panel | p. 6 ✓ “Table IV: Effect of Copilot on Word, Excel, and PowerPoint Document Metrics” |
| E37 | T1 | T1 vs C | O15 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T1 versus C on O15, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E38 | T1 | T1 vs C | O16 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T1 versus C on O16, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E39 | T1 | T1 vs C | O17 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T1 versus C on O17, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E40 | T1 | T1 vs C | O18 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T1 versus C on O18, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E41 | T1 | T2 vs C | O15 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T2 versus C on O15, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E42 | T1 | T2 vs C | O16 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T2 versus C on O16, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E43 | T1 | T2 vs C | O17 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T2 versus C on O17, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E44 | T1 | T2 vs C | O18 | Full Panel |  | ai_vs_no_ai |  | Table V | In Task1, T2 versus C on O18, for Full Panel | p. 7 ✓ “Table V: Effect of Copilot on Teams Meeting Metrics” |
| E45 | T1 | T1 vs C | O15 | Positive Firms |  | ai_vs_no_ai |  | Table VI | In Task1, T1 versus C on O15, for Positive Firms | p. 8 ✓ “Table VI: Effect of Copilot on Teams Meetings Metrics - Pooled Positive, Negative Firm Samples” |
| E46 | T1 | T1 vs C | O15 | Negative Firms |  | ai_vs_no_ai |  | Table VI | In Task1, T1 versus C on O15, for Negative Firms | p. 8 ✓ “Table VI: Effect of Copilot on Teams Meetings Metrics - Pooled Positive, Negative Firm Samples” |
| E47 | T1 | T1 vs C | O15 | Firm Avg. Pre-period Weekly Meetings |  | ai_vs_no_ai |  | Figure 4 | In Task1, T1 versus C on O15, for Firm Avg. Pre-period Weekly Meetings | p. 8 ✓ “Figure 4: Effect on Total Time in Teams Meetings by Firm Avg. Pre-period Weekly Meetings” |
| E48 | T1 | T1 vs C | O1 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O1, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E49 | T1 | T1 vs C | O2 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O2, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E50 | T1 | T1 vs C | O3 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O3, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E51 | T1 | T1 vs C | O4 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O4, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E52 | T1 | T1 vs C | O5 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O5, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E53 | T1 | T1 vs C | O6 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O6, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E54 | T1 | T1 vs C | O7 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O7, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E55 | T1 | T1 vs C | O8 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O8, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E56 | T1 | T1 vs C | O9 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O9, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E57 | T1 | T1 vs C | O10 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O10, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E58 | T1 | T1 vs C | O11 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O11, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E59 | T1 | T1 vs C | O12 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O12, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E60 | T1 | T1 vs C | O13 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O13, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E61 | T1 | T1 vs C | O14 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O14, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E62 | T1 | T1 vs C | O15 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O15, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E63 | T1 | T1 vs C | O16 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O16, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E64 | T1 | T1 vs C | O17 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O17, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E65 | T1 | T1 vs C | O18 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T1 versus C on O18, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E66 | T1 | T2 vs C | O1 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O1, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E67 | T1 | T2 vs C | O2 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O2, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E68 | T1 | T2 vs C | O3 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O3, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E69 | T1 | T2 vs C | O4 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O4, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E70 | T1 | T2 vs C | O5 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O5, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E71 | T1 | T2 vs C | O6 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O6, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E72 | T1 | T2 vs C | O7 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O7, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E73 | T1 | T2 vs C | O8 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O8, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E74 | T1 | T2 vs C | O9 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O9, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E75 | T1 | T2 vs C | O10 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O10, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E76 | T1 | T2 vs C | O11 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O11, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E77 | T1 | T2 vs C | O12 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O12, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E78 | T1 | T2 vs C | O13 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O13, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E79 | T1 | T2 vs C | O14 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O14, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E80 | T1 | T2 vs C | O15 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O15, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E81 | T1 | T2 vs C | O16 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O16, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E82 | T1 | T2 vs C | O17 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O17, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E83 | T1 | T2 vs C | O18 | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | ai_vs_no_ai |  | Table VII | In Task1, T2 versus C on O18, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) | p. 10 ✓ “Table VII: Effect of Copilot on All Metrics by Industry” |
| E84 | T1 | T1 vs C | O1 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O1, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E85 | T1 | T1 vs C | O2 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O2, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E86 | T1 | T1 vs C | O3 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O3, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E87 | T1 | T1 vs C | O4 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O4, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E88 | T1 | T1 vs C | O5 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O5, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E89 | T1 | T1 vs C | O6 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O6, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E90 | T1 | T1 vs C | O7 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O7, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E91 | T1 | T1 vs C | O8 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O8, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E92 | T1 | T1 vs C | O9 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O9, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E93 | T1 | T1 vs C | O10 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O10, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E94 | T1 | T1 vs C | O11 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O11, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E95 | T1 | T1 vs C | O12 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O12, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E96 | T1 | T1 vs C | O13 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O13, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E97 | T1 | T1 vs C | O14 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O14, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E98 | T1 | T1 vs C | O15 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O15, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E99 | T1 | T1 vs C | O16 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O16, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E100 | T1 | T1 vs C | O17 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O17, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E101 | T1 | T1 vs C | O18 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T1 versus C on O18, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E102 | T1 | T2 vs C | O1 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O1, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E103 | T1 | T2 vs C | O2 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O2, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E104 | T1 | T2 vs C | O3 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O3, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E105 | T1 | T2 vs C | O4 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O4, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E106 | T1 | T2 vs C | O5 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O5, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E107 | T1 | T2 vs C | O6 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O6, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E108 | T1 | T2 vs C | O7 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O7, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E109 | T1 | T2 vs C | O8 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O8, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E110 | T1 | T2 vs C | O9 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O9, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E111 | T1 | T2 vs C | O10 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O10, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E112 | T1 | T2 vs C | O11 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O11, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E113 | T1 | T2 vs C | O12 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O12, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E114 | T1 | T2 vs C | O13 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O13, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E115 | T1 | T2 vs C | O14 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O14, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E116 | T1 | T2 vs C | O15 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O15, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E117 | T1 | T2 vs C | O16 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O16, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E118 | T1 | T2 vs C | O17 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O17, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |
| E119 | T1 | T2 vs C | O18 | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | ai_vs_no_ai |  | Table VIII | In Task1, T2 versus C on O18, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) | p. 10 ✓ “Table VIII: Effect of Copilot on All Metrics by Industry Groups” |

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
| Messages Read | -6.04** | -13.82** | -8.13** | -22.53** | -9.53** | -22.56** | -1.18 | -4.94 |
| Messages Read (SE) | (1.82) | (4.16) | (1.80) | (4.99) | (2.42) | (5.72) | (2.49) | (10.36) |
| Reply Conversation Length | 0.02 | 0.04 | -0.07* | -0.18* | -0.04 | -0.09 | -0.02 | -0.07 |
| Reply Conversation Length (SE) | (0.03) | (0.05) | (0.03) | (0.07) | (0.03) | (0.07) | (0.03) | (0.11) |
| Reply Conversation Count | 0.05 | 0.11 | -0.18 | -0.51 | -0.41 | -0.93 | -0.05 | -0.18 |
| Reply Conversation Count (SE) | (0.20) | (0.45) | (0.21) | (0.59) | (0.22) | (0.51) | (0.28) | (1.07) |
| Read Duration (min) | -0.05** | -0.13** | -0.010 | -0.03 | -0.04 | -0.09 | -0.03 | -0.15 |
| Read Duration (min) (SE) | (0.02) | (0.04) | (0.02) | (0.06) | (0.02) | (0.05) | (0.03) | (0.11) |
| log(Read Duration) | -0.06** | -0.14** | -0.04* | -0.11* | -0.07** | -0.16** | -0.04 | -0.15 |
| log(Read Duration) (SE) | (0.014) | (0.03) | (0.02) | (0.05) | (0.02) | (0.04) | (0.02) | (0.08) |
| Total Read Duration (min) | -10.95** | -25.07** | -6.68* | -18.51* | -12.55** | -29.74** | -9.93* | -41.45* |
| Total Read Duration (min) (SE) | (2.84) | (6.52) | (3.19) | (8.81) | (4.27) | (10.09) | (4.39) | (18.48) |
| Time to Reply from Read Start Time (min) | -22.48* | -51.21* | -35.49** | -95.24** | -29.90* | -71.64* | -13.03 | -53.58 |
| Time to Reply from Read Start Time (min) (SE) | (9.10) | (20.70) | (11.23) | (30.25) | (11.78) | (28.24) | (13.43) | (55.35) |
| Total Session Duration (min) | 7.43 | 16.51 | -7.89* | -21.92* | 6.43 | 14.71 | -0.91 | -3.47 |
| Total Session Duration (min) (SE) | (3.76) | (8.32) | (3.55) | (9.93) | (4.03) | (9.19) | (3.33) | (12.74) |
| Total Scheduled Meetings Attended | 0.36* | 0.81* | -0.24 | -0.66 | 0.30 | 0.68 | -0.04 | -0.16 |
| Total Scheduled Meetings Attended (SE) | (0.16) | (0.35) | (0.15) | (0.41) | (0.17) | (0.39) | (0.14) | (0.52) |
| Joined Scheduled Meeting 5 Min Late | 0.05 | 0.10 | -0.004 | -0.011 | 0.08* | 0.17* | -0.002 | -0.009 |
| Joined Scheduled Meeting 5 Min Late (SE) | (0.04) | (0.08) | (0.03) | (0.08) | (0.04) | (0.08) | (0.04) | (0.14) |
| Left Scheduled Meeting 10 Min Early | 0.08 | 0.17 | 0.007 | 0.02 | 0.07 | 0.15 | -0.009 | -0.04 |
| Left Scheduled Meeting 10 Min Early (SE) | (0.04) | (0.09) | (0.03) | (0.08) | (0.04) | (0.09) | (0.04) | (0.14) |
| Wrd, Exl, Ppt Files Edited | 0.14 | 0.31 | 0.10 | 0.29 | -0.02 | -0.06 | 0.005 | 0.02 |
| Wrd, Exl, Ppt Files Edited (SE) | (0.08) | (0.17) | (0.10) | (0.26) | (0.09) | (0.20) | (0.09) | (0.33) |
| Word Docs Created | 0.005 | 0.011 | 0.02 | 0.05 | -0.004 | -0.008 | 0.02 | 0.07 |
| Word Docs Created (SE) | (0.02) | (0.04) | (0.03) | (0.07) | (0.02) | (0.05) | (0.03) | (0.11) |
| Primary Editor Word Docs | 0.007 | 0.02 | 0.008 | 0.02 | 0.008 | 0.02 | 0.03 | 0.11 |
| Primary Editor Word Docs (SE) | (0.02) | (0.04) | (0.03) | (0.07) | (0.02) | (0.05) | (0.03) | (0.11) |
| Read Others’ Word Docs | 0.04* | 0.09* | 0.06 | 0.16 | -0.02 | -0.05 | -0.008 | -0.03 |
| Read Others’ Word Docs (SE) | (0.02) | (0.04) | (0.03) | (0.08) | (0.02) | (0.05) | (0.03) | (0.12) |
| Time to Complete (days) | -1.11* | -1.97* | 0.13 | 0.28 | -0.94 | -1.64 | -0.18 | -0.58 |
| Time to Complete (days) (SE) | (0.46) | (0.82) | (0.46) | (0.98) | (0.50) | (0.87) | (0.60) | (1.92) |
| Completed Word Docs in≤1 wk | -0.009 | -0.02 | -0.009 | -0.03 | 0.02 | 0.04 | 0.005 | 0.02 |
| Completed Word Docs in≤1 wk (SE) | (0.014) | (0.03) | (0.02) | (0.05) | (0.02) | (0.04) | (0.02) | (0.09) |
| Completed Word Docs in>1 wk | -0.008 | -0.02 | 0.003 | 0.007 | -0.008 | -0.02 | 0.010 | 0.04 |
| Completed Word Docs in>1 wk (SE) | (0.006) | (0.013) | (0.009) | (0.03) | (0.007) | (0.02) | (0.009) | (0.04) |

*Notes:* *p <0.05, **p <0.01

### Table VIII (p. 10) — Effect of Copilot on All Metrics by Industry Groups

Cells found on the page: 60/60 (table_cells).

| Metric | Retail + Consumer Goods Copilot License Effect (SE) | Retail + Consumer Goods Copilot User (SE) | Construction & Manufacturing + Energy & Mining Copilot License Effect (SE) | Construction & Manufacturing + Energy & Mining Copilot User (SE) | Telecommunications + Technology Copilot License Effect (SE) | Telecommunications + Technology Copilot User (SE) |
|---|---|---|---|---|---|---|
| Messages Read | -17.56** | -39.25** | -9.98** | -27.86** | -6.58** | -15.37** |
| Messages Read (SE) | (2.32) | (5.15) | (1.53) | (4.27) | (1.69) | (3.94) |
| Reply Conversation Length | -0.03 | -0.05 | -0.03 | -0.08 | 0.003 | 0.007 |
| Reply Conversation Length (SE) | (0.03) | (0.06) | (0.02) | (0.05) | (0.02) | (0.05) |
| Reply Conversation Count | -0.24 | -0.51 | -0.012 | -0.03 | -0.12 | -0.27 |
| Reply Conversation Count (SE) | (0.23) | (0.49) | (0.17) | (0.45) | (0.20) | (0.44) |
| Read Duration (min) | -0.007 | -0.02 | -0.04** | -0.10** | -0.06** | -0.15** |
| Read Duration (min) (SE) | (0.02) | (0.05) | (0.013) | (0.04) | (0.015) | (0.03) |
| log(Read Duration) | -0.06** | -0.14** | -0.05** | -0.13** | -0.08** | -0.18** |
| log(Read Duration) (SE) | (0.02) | (0.04) | (0.011) | (0.03) | (0.013) | (0.03) |
| Total Read Duration (min) | -13.86** | -31.01** | -13.66** | -38.16** | -13.88** | -32.41** |
| Total Read Duration (min) (SE) | (3.46) | (7.70) | (2.35) | (6.61) | (2.68) | (6.27) |
| Time to Reply from Read Start Time (min) | -21.82 | -48.88 | -14.18 | -39.63 | -13.70 | -32.09 |
| Time to Reply from Read Start Time (min) (SE) | (11.48) | (25.73) | (7.90) | (22.11) | (8.03) | (18.78) |
| Total Session Duration (min) | -2.05 | -4.40 | 3.74 | 10.15 | 7.89* | 17.74* |
| Total Session Duration (min) (SE) | (3.78) | (8.14) | (2.39) | (6.47) | (3.16) | (7.09) |
| Total Scheduled Meetings Attended | -0.12 | -0.25 | 0.16 | 0.44 | 0.36** | 0.80** |
| Total Scheduled Meetings Attended (SE) | (0.15) | (0.33) | (0.10) | (0.26) | (0.13) | (0.30) |
| Joined Scheduled Meeting 5 Min Late | 0.05 | 0.10 | 0.03 | 0.09 | 0.06 | 0.13 |
| Joined Scheduled Meeting 5 Min Late (SE) | (0.03) | (0.07) | (0.03) | (0.07) | (0.03) | (0.07) |
| Left Scheduled Meeting 10 Min Early | 0.03 | 0.06 | 0.03 | 0.09 | 0.09** | 0.20** |
| Left Scheduled Meeting 10 Min Early (SE) | (0.03) | (0.07) | (0.03) | (0.07) | (0.03) | (0.07) |
| Wrd, Exl, Ppt Files Edited | 0.24** | 0.53** | 0.02 | 0.05 | 0.12 | 0.26 |
| Wrd, Exl, Ppt Files Edited (SE) | (0.09) | (0.19) | (0.07) | (0.20) | (0.06) | (0.14) |
| Word Docs Created | 0.06** | 0.12** | 0.02 | 0.06 | 0.010 | 0.02 |
| Word Docs Created (SE) | (0.02) | (0.05) | (0.02) | (0.05) | (0.015) | (0.03) |
| Primary Editor Word Docs | 0.07** | 0.14** | 0.03 | 0.08 | 0.009 | 0.02 |
| Primary Editor Word Docs (SE) | (0.02) | (0.05) | (0.02) | (0.05) | (0.015) | (0.03) |
| Read Others’ Word Docs | 0.11** | 0.23** | 0.003 | 0.008 | 0.05** | 0.10** |
| Read Others’ Word Docs (SE) | (0.03) | (0.05) | (0.02) | (0.05) | (0.02) | (0.04) |
| Time to Complete (days) | -1.07* | -1.81* | -0.10 | -0.26 | -1.52** | -2.74** |
| Time to Complete (days) (SE) | (0.47) | (0.79) | (0.38) | (0.97) | (0.40) | (0.73) |
| Completed Word Docs in≤1 wk | 0.04* | 0.08* | 0.02 | 0.06 | 0.000 | 0.000 |
| Completed Word Docs in≤1 wk (SE) | (0.02) | (0.04) | (0.013) | (0.04) | (0.012) | (0.03) |
| Completed Word Docs in>1 wk | 0.007 | 0.02 | 0.006 | 0.02 | -0.011* | -0.02* |
| Completed Word Docs in>1 wk (SE) | (0.008) | (0.02) | (0.005) | (0.015) | (0.005) | (0.011) |

*Notes:* *p <0.05, **p <0.01

### Figure 1 (p. 3) — Firms Participating In The Experiment Over Time

No numbers are explicitly printed in the figure.

### Figure 2 (p. 4) — Active Copilot Usage – All Firms and Median

No numbers are explicitly printed in the figure.

### Figure 3 (p. 4) — Copilot Usage by App - Across Firms

No numbers are explicitly printed in the figure.

### Figure 4 (p. 8) — Effect on Total Time in Teams Meetings by Firm Avg. Pre-period Weekly Meetings

No numbers are explicitly printed in the figure.

### Numbers stated in the text

- p. 1 ✓ “The experiment involved over 6,000 workers across multiple industries, occupations, and levels of seniority.” — Total number of workers in the experiment
- p. 2 ✓ “The average worker in our sample spends 3 hours each week reading emails.” — Average weekly time spent reading emails
- p. 2 ✓ “Workers with access to Copilot reduced this time by 7% on average (12 minutes per week), through a combination of opening fewer emails and spending less time reading each one.” — Reduction in email reading time for Copilot access
- p. 2 ✓ “Treated workers who used Copilot at least once a week reduced their weekly time reading emails by half an hour (18%).” — Reduction in email reading time for active users
- p. 2 ✓ “When they are the primary editor on a document, they complete it half a day faster on average, for those who used Copilot regularly, the effect was almost a whole day.” — Reduction in document completion time
- p. 2 ✓ “Brynjolfsson, Li and Raymond (2023) found that an AI-driven conversational assistant allowed customer chat support agents to resolve 14% more issues per hour.” — Impact of AI assistant on chat support agents
- p. 2 ✓ “Cui et al. (2024) found that software developers using GitHub Copilot completed 26% more tasks.” — Impact of GitHub Copilot on software developer tasks
- p. 2 ✓ “In a study of Kenyan entrepreneurs, Otis et al. (2023) found that a generative AI-powered support tool improved an index of entrepreneurial performance by 0.19 standard deviations, but only among entrepreneurs with above-median performance before gaining access to the tool.” — Impact of AI tool on entrepreneurial performance
- p. 2 ✓ “For example, Noy and Zhang (2023) found participants using ChatGPT to complete professional writing tasks demonstrated decreases of 0.8 standard deviations in time taken and improvements of 0.4 standard deviations in output quality.” — Impact of ChatGPT on writing tasks
- p. 2 ✓ “In two recent surveys, Humlum and Vestergaard (2024) find 27% of Danish workers in exposed occupations used ChatGPT at work by the end of 2023, only one year after its release, and Blandin, Bick and Deming (2024) find 24% of a representative sample of U.S. workers used generative AI at work by August 2024.” — Adoption rates of ChatGPT and generative AI
- p. 2 ✓ “For example, Acemoglu et al. (2022) find that only 45% of manufacturing workers in the U.S. were exposed to robotics technology in 2016-18, 50 years after the first major advances in that space.” — Exposure to robotics technology
- p. 2 ✓ “Looking at computers, 25% of workers used them in 1984, fourteen years after the Intel microprocessor.” — Adoption rate of computers in 1984
- p. 2 ✓ “More recently, Geoffrey Hinton’s team won the ImageNet competition with a system based on neural nets in 2012 Thompson (2021), but Acemoglu et al. (2022) find that only about 30% of U.S. workers in the information sector (the most exposed group) were using any kind of AI technology at work in 2016-18.” — Adoption rate of AI technology in information sector
- p. 3 ✓ “We worked with 56 firms to randomize the allocation of some of these scarce licenses within a pool of suitable workers, over 6,000 in total.” — Number of participating firms and workers
- p. 3 ✓ “Firms maintained the random assignment for at least six months, during which we used product telemetry data that Microsoft already collects to track worker actions around sending and reading emails, attending meetings, and creating documents.” — Duration of the randomized allocation
- p. 3 ✓ “On average, 38% of workers in the experiment who were randomly allocated a Copilot license used Copilot for work each week.” — Average weekly usage rate of Copilot by allocated workers
- p. 3 ✓ “Figure 2 shows how this varied over time and across firms, with average usage at some firms ranging from as high as 75% to as low as 9%.” — Range of average Copilot usage across firms
- p. 4 ✓ “Firms varied in how they identified workers for the experiment, but most did not put their highest priority workers into this study because all participants had only a 50% chance of receiving a license, due to the random assignment.” — Probability of receiving a Copilot license
- p. 4 ✓ “We collected data starting on May 5, 2023 until firm-specific experimental end dates.” — Start date of data collection
- p. 4 ✓ “We use Newey-West standard errors with a lag of 9 weeks to handle autocorrelation in outcomes.” — Lag used for Newey-West standard errors
- p. 5 ✓ “The average worker in the control group spent 2.8 hours each week reading email and licensees spent 12 fewer minutes reading emails each week, a 7% decrease.” — Decrease in weekly email reading time for licensees
- p. 5 ✓ “This time savings reflects a combination of fewer individual emails read each week, 9 fewer per week 3, and an increase in reading efficiency, as workers with Copilot spend a few seconds less reading each email on average.” — Reduction in number of emails read per week
- p. 5 ✓ “Copilot users spent 18% less time reading email, saving more than half an hour each week.” — Decrease in weekly email reading time for active users
- p. 5 ✓ “Workers with Copilot replied to roughly the same number of conversations per week (13.3 vs. 13.5) and had conversations of roughly the same length.” — Effect on number of conversations replied to per week
- p. 5 ✓ “Copilot licensees replied to emails 18 minutes (4%) faster on average, and Copilot users replied nearly 10% faster (46 minutes).” — Improvement in email reply time
- p. 6 ✓ “A 0.06 decrease in log minutes read can be interpreted as a roughly 6% decrease.” — Interpretation of log minutes read decrease
- p. 6 ✓ “ICs were the primary drivers of the faster reply times, with Copilot users replying to emails 44 minutes faster on average, a 10% improvement, while managers showed no change in reply time.” — Improvement in email reply time for individual contributors
- p. 6 ✓ “Before the beginning of the experiment, the average worker in our sample made edits to four Word, Excel, or PowerPoint documents in a given week, but was the primary editor of a Word document less than once every other week on average.” — Pre-experiment frequency of document editing
- p. 6 ✓ “Copilot drives small increases in the overall number if Word, Excel, and PowerPoint files edited, 0.07 more files edited per week on average (a 1.6% increase from the mean among untreated users) for Copilot licensees and .17 more documents (3.9%) for Copilot users.” — Increase in number of edited files
- p. 6 ✓ “We see larger increases in the number of Word documents that workers initiate (4.6% and 11.2% for licensees and users) and for Word documents where that worker is the primary contributor (5.2% and 12.8% more).” — Increase in initiated Word documents
- p. 6 ✓ “We find that Copilot licensees (users) read 6% (14%) more of their colleagues’ Word documents while they are being actively edited, which we interpret as providing feedback.” — Increase in reading colleagues' Word documents
- p. 6 ✓ “We also measure the time workers take to complete Word documents directly, counting the time from when the document is first begun to when 90% of the total edits to the document have been completed.” — Threshold for completing edits to a document
- p. 7 ✓ “On average, workers with access to Copilot complete Word documents nearly half a day faster on average, a 6% improvement, and workers who use Copilot complete documents nearly a full day faster (12%).” — Reduction in Word document completion time
- p. 8 ✓ “Workers at the six firms that showed statistically significant increases in average meeting time spent 26 minutes more in meeting each week, a 13% increase from their own pre-experiment mean.” — Increase in meeting time for positive-effect firms
- p. 8 ✓ “Workers at firms that experienced significant decreases overall spent 25 minutes less per week, a 9% fall.” — Decrease in meeting time for negative-effect firms

## c. The estimates mapped to the estimands

### E1 — In Task1, T1 versus C on O1, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table II, col Copilot License Effect (SE), row Messages Read | Difference-in-differences |  | 164.42 |  |  |  |  |  | -9.31** | -9.31 | difference_in_differences | count | 0.76 |  |  | <0.01 |  |  | p. 5 ✓ “Messages Read \| 164.42 \| -9.31** \| -23.58**” |  |

*Why est_1 is the main estimate:* First column with preferred specification

### E2 — In Task1, T1 versus C on O2, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table II, col Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences |  | 3.86 |  |  |  |  |  | -0.03** | -0.03 | difference_in_differences | count | 0.01 |  |  | <0.01 |  |  | p. 5 ✓ “Reply Conversation Length \| 3.86 \| -0.03** \| -0.07*” |  |

*Why est_2 is the main estimate:* First column with preferred specification

### E3 — In Task1, T1 versus C on O3, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table II, col Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences |  | 13.5 |  |  |  |  |  | -0.23* | -0.23 | difference_in_differences | count | 0.08 |  |  | <0.05 |  |  | p. 5 ✓ “Reply Conversation Count \| 13.50 \| -0.23* \| -0.56*” |  |

*Why est_3 is the main estimate:* First column with preferred specification

### E4 — In Task1, T1 versus C on O4, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table II, col Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences |  | 1.16 |  |  |  |  |  | -0.04** | -0.04 | difference_in_differences | minutes | 0.01 |  |  | <0.01 |  |  | p. 5 ✓ “Read Duration (min) \| 1.16 \| -0.04** \| -0.10**” |  |

*Why est_4 is the main estimate:* First column with preferred specification

### E5 — In Task1, T1 versus C on O5, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table II, col Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences | log points | 0.0001 |  |  | <0.01 |  |  | p. 5 ✓ “log(Read Duration) \| — \| -0.06** \| -0.15**” |  |

*Why est_5 is the main estimate:* First column with preferred specification

### E6 — In Task1, T1 versus C on O6, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table II, col Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences |  | 170.16 |  |  |  |  |  | -12.30** | -12.3 | difference_in_differences | minutes | 1.23 |  |  | <0.01 |  |  | p. 5 ✓ “Total Read Duration (min) \| 170.16 \| -12.30** \| -31.16**” |  |

*Why est_6 is the main estimate:* First column with preferred specification

### E7 — In Task1, T1 versus C on O7, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences |  | 476.31 |  |  |  |  |  | -18.37** | -18.37 | difference_in_differences | minutes | 3.94 |  |  | <0.01 |  |  | p. 5 ✓ “Time to Reply from Read Start Time (min) \| 476.31 \| -18.37** \| -46.35**” |  |

*Why est_7 is the main estimate:* First column with preferred specification

### E8 — In Task1, T2 versus C on O1, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table II, col Copilot Users (SE), row Messages Read | Instrumental variables |  |  |  |  |  |  |  | -23.58** | -23.58 | difference_in_differences | count | 1.92 |  |  | <0.01 |  |  | p. 5 ✓ “Messages Read \| 164.42 \| -9.31** \| -23.58**” |  |

*Why est_8 is the main estimate:* Main TOT specification

### E9 — In Task1, T2 versus C on O2, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table II, col Copilot Users (SE), row Reply Conversation Length | Instrumental variables |  |  |  |  |  |  |  | -0.07* | -0.07 | difference_in_differences | count | 0.02 |  |  | <0.05 |  |  | p. 5 ✓ “Reply Conversation Length \| 3.86 \| -0.03** \| -0.07*” |  |

*Why est_9 is the main estimate:* Main TOT specification

### E10 — In Task1, T2 versus C on O3, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table II, col Copilot Users (SE), row Reply Conversation Count | Instrumental variables |  |  |  |  |  |  |  | -0.56* | -0.56 | difference_in_differences | count | 0.19 |  |  | <0.05 |  |  | p. 5 ✓ “Reply Conversation Count \| 13.50 \| -0.23* \| -0.56*” |  |

*Why est_10 is the main estimate:* Main TOT specification

### E11 — In Task1, T2 versus C on O4, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table II, col Copilot Users (SE), row Read Duration (min) | Instrumental variables |  |  |  |  |  |  |  | -0.10** | -0.1 | difference_in_differences | minutes | 0.02 |  |  | <0.01 |  |  | p. 5 ✓ “Read Duration (min) \| 1.16 \| -0.04** \| -0.10**” |  |

*Why est_11 is the main estimate:* Main TOT specification

### E12 — In Task1, T2 versus C on O5, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table II, col Copilot Users (SE), row log(Read Duration) | Instrumental variables |  |  |  |  |  |  |  | -0.15** | -0.15 | difference_in_differences | log points | 0.0002 |  |  | <0.01 |  |  | p. 5 ✓ “log(Read Duration) \| — \| -0.06** \| -0.15**” |  |

*Why est_12 is the main estimate:* Main TOT specification

### E13 — In Task1, T2 versus C on O6, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table II, col Copilot Users (SE), row Total Read Duration (min) | Instrumental variables |  |  |  |  |  |  |  | -31.16** | -31.16 | difference_in_differences | minutes | 3.11 |  |  | <0.01 |  |  | p. 5 ✓ “Total Read Duration (min) \| 170.16 \| -12.30** \| -31.16**” |  |

*Why est_13 is the main estimate:* Main TOT specification

### E14 — In Task1, T2 versus C on O7, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table II, col Copilot Users (SE), row Time to Reply from Read Start Time (min) | Instrumental variables |  |  |  |  |  |  |  | -46.35** | -46.35 | difference_in_differences | minutes | 9.96 |  |  | <0.01 |  |  | p. 5 ✓ “Time to Reply from Read Start Time (min) \| 476.31 \| -18.37** \| -46.35**” |  |

*Why est_14 is the main estimate:* Main TOT specification

### E15 — In Task1, T1 versus C on O1, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table III, col Copilot License Effect (SE) IC, row Messages Read | Difference-in-differences |  | 131.36 |  |  |  |  |  | -5.02* | -5.02 | difference_in_differences | count | 2.27 |  |  | <0.05 |  |  | p. 5 ✓ “Messages Read \| 131.36 \| 199.21 \| -5.02* \| -10.36**” |  |

*Why est_15 is the main estimate:* Main specification for subgroup

### E16 — In Task1, T1 versus C on O5, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) | Difference-in-differences |  |  |  |  |  |  |  | -0.05** | -0.05 | difference_in_differences | log points | 0.02 |  |  | <0.01 |  |  | p. 5 ✓ “log(Read Duration) \| — \| — \| -0.05** \| -0.03” |  |

*Why est_16 is the main estimate:* Main specification for subgroup

### E17 — In Task1, T1 versus C on O6, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) | Difference-in-differences |  | 157.33 |  |  |  |  |  | -7.91 | -7.91 | difference_in_differences | minutes | 4.04 |  |  |  |  |  | p. 5 ✓ “Total Read Duration (min) \| 157.33 \| 221.42 \| -7.91 \| -4.73” |  |

*Why est_17 is the main estimate:* Main specification for subgroup

### E18 — In Task1, T1 versus C on O7, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) | Difference-in-differences |  | 434.41 |  |  |  |  |  | -44.40** | -44.4 | difference_in_differences | minutes | 13.86 |  |  | <0.01 |  |  | p. 5 ✓ “Time to Reply from 434.41 446.27 -44.40** 6.13” |  |

*Why est_18 is the main estimate:* Main specification for subgroup

### E19 — In Task1, T1 versus C on O1, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table III, col Copilot License Effect (SE) Mgr, row Messages Read | Difference-in-differences |  | 199.21 |  |  |  |  |  | -10.36** | -10.36 | difference_in_differences | count | 3.45 |  |  | <0.01 |  |  | p. 5 ✓ “Messages Read \| 131.36 \| 199.21 \| -5.02* \| -10.36**” |  |

*Why est_19 is the main estimate:* Main specification for subgroup

### E20 — In Task1, T1 versus C on O5, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) | Difference-in-differences |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences | log points | 0.02 |  |  |  |  |  | p. 5 ✓ “log(Read Duration) \| — \| — \| -0.05** \| -0.03” |  |

*Why est_20 is the main estimate:* Main specification for subgroup

### E21 — In Task1, T1 versus C on O6, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) | Difference-in-differences |  | 221.42 |  |  |  |  |  | -4.73 | -4.73 | difference_in_differences | minutes | 6.16 |  |  |  |  |  | p. 5 ✓ “Total Read Duration (min) \| 157.33 \| 221.42 \| -7.91 \| -4.73” |  |

*Why est_21 is the main estimate:* Main specification for subgroup

### E22 — In Task1, T1 versus C on O7, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) | Difference-in-differences |  | 446.27 |  |  |  |  |  | 6.13 | 6.13 | difference_in_differences | minutes | 14.0 |  |  |  |  |  | p. 5 ✓ “Time to Reply from 434.41 446.27 -44.40** 6.13” |  |

*Why est_22 is the main estimate:* Main specification for subgroup

### E23 — In Task1, T1 versus C on O8, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences |  | 4.295 |  |  |  |  |  | 0.069* | 0.069 | difference_in_differences | count | 0.032 |  |  | <0.05 |  |  | p. 6 ✓ “Wrd, Exl, Ppt Files Edited \| 4.295 \| 0.069* \| 0.166*” |  |

*Why est_23 is the main estimate:* First column with preferred specification

### E24 — In Task1, T1 versus C on O9, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table IV, col Copilot License Effect (SE), row Word Docs Created | Difference-in-differences |  | 0.438 |  |  |  |  |  | 0.020* | 0.02 | difference_in_differences | count | 0.008 |  |  | <0.05 |  |  | p. 6 ✓ “Word Docs Created \| 0.438 \| 0.020* \| 0.495*” |  |

*Why est_24 is the main estimate:* First column with preferred specification

### E25 — In Task1, T1 versus C on O10, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences |  | 0.437 |  |  |  |  |  | 0.023** | 0.023 | difference_in_differences | count | 0.008 |  |  | <0.01 |  |  | p. 6 ✓ “Primary Editor Word Docs \| 0.437 \| 0.023** \| 0.056**” |  |

*Why est_25 is the main estimate:* First column with preferred specification

### E26 — In Task1, T1 versus C on O11, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs | Difference-in-differences |  | 0.526 |  |  |  |  |  | 0.031** | 0.031 | difference_in_differences | count | 0.008 |  |  | <0.01 |  |  | p. 6 ✓ “Read Other’s Word Docs \| 0.526 \| 0.031** \| 0.075**” |  |

*Why est_26 is the main estimate:* First column with preferred specification

### E27 — In Task1, T1 versus C on O12, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table IV, col Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences |  | 7.505 |  |  |  |  |  | -0.477** | -0.477 | difference_in_differences | days | 0.177 |  |  | <0.01 |  |  | p. 6 ✓ “Time to Complete (days) \| 7.505 \| -0.477** \| -0.933**” |  |

*Why est_27 is the main estimate:* First column with preferred specification

### E28 — In Task1, T1 versus C on O13, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk | Difference-in-differences |  | 0.314 |  |  |  |  |  | 0.012 | 0.012 | difference_in_differences | count | 0.006 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in ≤ 1 wk \| 0.314 \| 0.012 \| 0.029” |  |

*Why est_28 is the main estimate:* First column with preferred specification

### E29 — In Task1, T1 versus C on O14, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk | Difference-in-differences |  | 0.103 |  |  |  |  |  | -0.0002 | -0.0002 | difference_in_differences | count | 0.003 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in > 1 wk \| 0.103 \| -0.0002 \| -0.0005” |  |

*Why est_29 is the main estimate:* First column with preferred specification

### E30 — In Task1, T2 versus C on O8, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table IV, col Copilot Users (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variables |  |  |  |  |  |  |  | 0.166* | 0.166 | difference_in_differences | count | 0.078 |  |  | <0.05 |  |  | p. 6 ✓ “Wrd, Exl, Ppt Files Edited \| 4.295 \| 0.069* \| 0.166*” |  |

*Why est_30 is the main estimate:* Main TOT specification

### E31 — In Task1, T2 versus C on O9, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table IV, col Copilot Users (SE), row Word Docs Created | Instrumental variables |  |  |  |  |  |  |  | 0.495* | 0.495 | difference_in_differences | count | 0.019 |  |  | <0.05 |  |  | p. 6 ✓ “Word Docs Created \| 0.438 \| 0.020* \| 0.495*” |  |

*Why est_31 is the main estimate:* Main TOT specification

### E32 — In Task1, T2 versus C on O10, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table IV, col Copilot Users (SE), row Primary Editor Word Docs | Instrumental variables |  |  |  |  |  |  |  | 0.056** | 0.056 | difference_in_differences | count | 0.019 |  |  | <0.01 |  |  | p. 6 ✓ “Primary Editor Word Docs \| 0.437 \| 0.023** \| 0.056**” |  |

*Why est_32 is the main estimate:* Main TOT specification

### E33 — In Task1, T2 versus C on O11, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table IV, col Copilot Users (SE), row Read Other’s Word Docs | Instrumental variables |  |  |  |  |  |  |  | 0.075** | 0.075 | difference_in_differences | count | 0.021 |  |  | <0.01 |  |  | p. 6 ✓ “Read Other’s Word Docs \| 0.526 \| 0.031** \| 0.075**” |  |

*Why est_33 is the main estimate:* Main TOT specification

### E34 — In Task1, T2 versus C on O12, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table IV, col Copilot Users (SE), row Time to Complete (days) | Instrumental variables |  |  |  |  |  |  |  | -0.933** | -0.933 | difference_in_differences | days | 0.346 |  |  | <0.01 |  |  | p. 6 ✓ “Time to Complete (days) \| 7.505 \| -0.477** \| -0.933**” |  |

*Why est_34 is the main estimate:* Main TOT specification

### E35 — In Task1, T2 versus C on O13, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table IV, col Copilot Users (SE), row Completed Word Docs in ≤ 1 wk | Instrumental variables |  |  |  |  |  |  |  | 0.029 | 0.029 | difference_in_differences | count | 0.015 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in ≤ 1 wk \| 0.314 \| 0.012 \| 0.029” |  |

*Why est_35 is the main estimate:* Main TOT specification

### E36 — In Task1, T2 versus C on O14, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table IV, col Copilot Users (SE), row Completed Word Docs in > 1 wk | Instrumental variables |  |  |  |  |  |  |  | -0.0005 | -0.0005 | difference_in_differences | count | 0.006 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in > 1 wk \| 0.103 \| -0.0002 \| -0.0005” |  |

*Why est_36 is the main estimate:* Main TOT specification

### E37 — In Task1, T1 versus C on O15, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes | Difference-in-differences |  | 248.67 |  |  |  |  |  | 2.38 | 2.38 | difference_in_differences | minutes | 1.32 |  |  |  |  |  | p. 7 ✓ “Total Session Duration Minutes \| 248.67 \| 2.38 \| 5.78” |  |

*Why est_37 is the main estimate:* First column with preferred specification

### E38 — In Task1, T1 versus C on O16, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences |  | 10.4 |  |  |  |  |  | 0.11 | 0.11 | difference_in_differences | count | 0.05 |  |  |  |  |  | p. 7 ✓ “Total Scheduled Meetings Attended \| 10.40 \| 0.11 \| 0.26” |  |

*Why est_38 is the main estimate:* First column with preferred specification

### E39 — In Task1, T1 versus C on O17, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences |  | 1.71 |  |  |  |  |  | 0.05** | 0.05 | difference_in_differences | count | 0.01 |  |  | <0.01 |  |  | p. 7 ✓ “Joined Scheduled Meeting 5 Min Late \| 1.71 \| 0.05** \| 0.12**” |  |

*Why est_39 is the main estimate:* First column with preferred specification

### E40 — In Task1, T1 versus C on O18, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences |  | 1.72 |  |  |  |  |  | 0.04** | 0.04 | difference_in_differences | count | 0.01 |  |  | <0.01 |  |  | p. 7 ✓ “Left Scheduled Meeting 10 Min Early \| 1.72 \| 0.04** \| 0.11**” |  |

*Why est_40 is the main estimate:* First column with preferred specification

### E41 — In Task1, T2 versus C on O15, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table V, col Copilot Users (SE), row Total Session Duration Minutes | Instrumental variables |  |  |  |  |  |  |  | 5.78 | 5.78 | difference_in_differences | minutes | 3.19 |  |  |  |  |  | p. 7 ✓ “Total Session Duration Minutes \| 248.67 \| 2.38 \| 5.78” |  |

*Why est_41 is the main estimate:* Main TOT specification

### E42 — In Task1, T2 versus C on O16, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table V, col Copilot Users (SE), row Total Scheduled Meetings Attended | Instrumental variables |  |  |  |  |  |  |  | 0.26 | 0.26 | difference_in_differences | count | 0.13 |  |  |  |  |  | p. 7 ✓ “Total Scheduled Meetings Attended \| 10.40 \| 0.11 \| 0.26” |  |

*Why est_42 is the main estimate:* Main TOT specification

### E43 — In Task1, T2 versus C on O17, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table V, col Copilot Users (SE), row Joined Scheduled Meeting 5 Min Late | Instrumental variables |  |  |  |  |  |  |  | 0.12** | 0.12 | difference_in_differences | count | 0.03 |  |  | <0.01 |  |  | p. 7 ✓ “Joined Scheduled Meeting 5 Min Late \| 1.71 \| 0.05** \| 0.12**” |  |

*Why est_43 is the main estimate:* Main TOT specification

### E44 — In Task1, T2 versus C on O18, for Full Panel

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table V, col Copilot Users (SE), row Left Scheduled Meeting 10 Min Early | Instrumental variables |  |  |  |  |  |  |  | 0.11** | 0.11 | difference_in_differences | count | 0.03 |  |  | <0.01 |  |  | p. 7 ✓ “Left Scheduled Meeting 10 Min Early \| 1.72 \| 0.04** \| 0.11**” |  |

*Why est_44 is the main estimate:* Main TOT specification

### E45 — In Task1, T1 versus C on O15, for Positive Firms

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms | Difference-in-differences |  | 200.83 |  |  |  |  |  | 26.52** | 26.52 | difference_in_differences | minutes | 3.94 |  |  | <0.01 |  |  | p. 8 ✓ “Total Session Duration Minutes 200.83 26.52** - Positive Firms (3” |  |

*Why est_45 is the main estimate:* Main specification for subgroup

### E46 — In Task1, T1 versus C on O15, for Negative Firms

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms | Difference-in-differences |  | 267.28 |  |  |  |  |  | -25.19** | -25.19 | difference_in_differences | minutes | 4.29 |  |  | <0.01 |  |  | p. 8 ✓ “Total Session Duration Minutes - Negative Firms \| 267.28 \| -25.19**” |  |

*Why est_46 is the main estimate:* Main specification for subgroup

### E47 — In Task1, T1 versus C on O15, for Firm Avg. Pre-period Weekly Meetings

*No estimate mapped.*

### E48 — In Task1, T1 versus C on O1, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Messages Read | Difference-in-differences |  |  |  |  |  |  |  | -6.04** | -6.04 | difference_in_differences | count | 1.82 |  |  | <0.01 |  |  | p. 10 ✓ “Messages Read \| -6.04** \| -13.82**” |  |

*Why est_48 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E49 — In Task1, T1 versus C on O2, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences | count | 0.03 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length 0.02 (0.03) 0.04” |  |

*Why est_49 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E50 — In Task1, T1 versus C on O3, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences |  |  |  |  |  |  |  | 0.05 | 0.05 | difference_in_differences | count | 0.2 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count 0.05 (0.20) 0.11” |  |

*Why est_50 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E51 — In Task1, T1 versus C on O4, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -0.05** | -0.05 | difference_in_differences | minutes | 0.02 |  |  | <0.01 |  |  | p. 10 ✓ “Read Duration (min) -0.05** (0.02) -0.13” |  |

*Why est_51 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E52 — In Task1, T1 versus C on O5, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table VII, col Telecommunications Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences | log points | 0.014 |  |  | <0.01 |  |  | p. 10 ✓ “log(Read Duration) -0.06** (0.014” |  |

*Why est_52 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E53 — In Task1, T1 versus C on O6, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -10.95** | -10.95 | difference_in_differences | minutes | 2.84 |  |  | <0.01 |  |  | p. 10 ✓ “Total Read Duration (min) -10.95** (2.84) -25.07” |  |

*Why est_53 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E54 — In Task1, T1 versus C on O7, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences |  |  |  |  |  |  |  | -22.48* | -22.48 | difference_in_differences | minutes | 9.1 |  |  | <0.05 |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) -22.48* (9.10) -51.21” |  |

*Why est_54 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E55 — In Task1, T1 versus C on O8, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences |  |  |  |  |  |  |  | 0.14 | 0.14 | difference_in_differences | count | 0.08 |  |  |  |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited 0.14 (0.08) 0.31” |  |

*Why est_55 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E56 — In Task1, T1 versus C on O9, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Word Docs Created | Difference-in-differences |  |  |  |  |  |  |  | 0.005 | 0.005 | difference_in_differences | count | 0.02 |  |  |  |  |  | p. 10 ✓ “Word Docs Created 0.005 (0.02) 0.011” |  |

*Why est_56 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E57 — In Task1, T1 versus C on O10, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences |  |  |  |  |  |  |  | 0.007 | 0.007 | difference_in_differences | count | 0.02 |  |  |  |  |  | p. 10 ✓ “Primary Editor Word Docs \| 0.007 \| 0.02” |  |

*Why est_57 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E58 — In Task1, T1 versus C on O11, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Read Others’ Word Docs | Difference-in-differences |  |  |  |  |  |  |  | 0.04* | 0.04 | difference_in_differences | count | 0.02 |  |  | <0.05 |  |  | p. 10 ✓ “Read Others’ Word Docs 0.04* (0.02) 0.09” |  |

*Why est_58 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E59 — In Task1, T1 versus C on O12, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences |  |  |  |  |  |  |  | -1.11* | -1.11 | difference_in_differences | days | 0.46 |  |  | <0.05 |  |  | p. 10 ✓ “Time to Complete (days) -1.11* (0.46) -1.97” |  |

*Why est_59 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E60 — In Task1, T1 versus C on O13, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in≤1 wk | Difference-in-differences |  |  |  |  |  |  |  | -0.009 | -0.009 | difference_in_differences | count | 0.014 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk -0.009 (0.014) -0.02” |  |

*Why est_60 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E61 — In Task1, T1 versus C on O14, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in>1 wk | Difference-in-differences |  |  |  |  |  |  |  | -0.008 | -0.008 | difference_in_differences | count | 0.006 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in>1 wk -0.008 (0.006) -0.02” |  |

*Why est_61 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E62 — In Task1, T1 versus C on O15, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Total Session Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | 7.43 | 7.43 | difference_in_differences | minutes | 3.76 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) 7.43 (3.76) 16.51” |  |

*Why est_62 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E63 — In Task1, T1 versus C on O16, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_63 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences |  |  |  |  |  |  |  | 0.36* | 0.36 | difference_in_differences | count | 0.16 |  |  | <0.05 |  |  | p. 10 ✓ “Total Scheduled Meetings Attended 0.36* (0.16) 0.81” |  |

*Why est_63 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E64 — In Task1, T1 versus C on O17, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences |  |  |  |  |  |  |  | 0.05 | 0.05 | difference_in_differences | count | 0.04 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late 0.05 (0.04) 0.10” |  |

*Why est_64 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E65 — In Task1, T1 versus C on O18, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_65 | main | Table VII, col Telecommunications Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences |  |  |  |  |  |  |  | 0.08 | 0.08 | difference_in_differences | count | 0.04 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early 0.08 (0.04) 0.17” |  |

*Why est_65 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E66 — In Task1, T2 versus C on O1, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | Table VII, col Telecommunications Copilot User (SE), row Messages Read | Instrumental variables |  |  |  |  |  |  |  | -13.82** | -13.82 | difference_in_differences | count | 4.16 |  |  | <0.01 |  |  | p. 10 ✓ “Messages Read \| -6.04** \| -13.82**” |  |

*Why est_66 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E67 — In Task1, T2 versus C on O2, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Length | Instrumental variables |  |  |  |  |  |  |  | 0.04 | 0.04 | difference_in_differences | count | 0.05 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length 0.02 (0.03) 0.04” |  |

*Why est_67 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E68 — In Task1, T2 versus C on O3, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Count | Instrumental variables |  |  |  |  |  |  |  | 0.11 | 0.11 | difference_in_differences | count | 0.45 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count 0.05 (0.20) 0.11” |  |

*Why est_68 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E69 — In Task1, T2 versus C on O4, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table VII, col Telecommunications Copilot User (SE), row Read Duration (min) | Instrumental variables |  |  |  |  |  |  |  | -0.13** | -0.13 | difference_in_differences | minutes | 0.04 |  |  | <0.01 |  |  | p. 10 ✓ “Read Duration (min) -0.05** (0.02) -0.13” |  |

*Why est_69 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E70 — In Task1, T2 versus C on O5, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table VII, col Telecommunications Copilot User (SE), row log(Read Duration) | Instrumental variables |  |  |  |  |  |  |  | -0.14** | -0.14 | difference_in_differences | log points | 0.03 |  |  | <0.01 |  |  | p. 10 ✓ “log(Read Duration) -0.06** (0.014” |  |

*Why est_70 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E71 — In Task1, T2 versus C on O6, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | Table VII, col Telecommunications Copilot User (SE), row Total Read Duration (min) | Instrumental variables |  |  |  |  |  |  |  | -25.07** | -25.07 | difference_in_differences | minutes | 6.52 |  |  | <0.01 |  |  | p. 10 ✓ “Total Read Duration (min) -10.95** (2.84) -25.07” |  |

*Why est_71 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E72 — In Task1, T2 versus C on O7, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | Table VII, col Telecommunications Copilot User (SE), row Time to Reply from Read Start Time (min) | Instrumental variables |  |  |  |  |  |  |  | -51.21* | -51.21 | difference_in_differences | minutes | 20.7 |  |  | <0.05 |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) -22.48* (9.10) -51.21” |  |

*Why est_72 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E73 — In Task1, T2 versus C on O8, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73 | main | Table VII, col Telecommunications Copilot User (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variables |  |  |  |  |  |  |  | 0.31 | 0.31 | difference_in_differences | count | 0.17 |  |  |  |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited 0.14 (0.08) 0.31” |  |

*Why est_73 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E74 — In Task1, T2 versus C on O9, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_74 | main | Table VII, col Telecommunications Copilot User (SE), row Word Docs Created | Instrumental variables |  |  |  |  |  |  |  | 0.011 | 0.011 | difference_in_differences | count | 0.04 |  |  |  |  |  | p. 10 ✓ “Word Docs Created 0.005 (0.02) 0.011” |  |

*Why est_74 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E75 — In Task1, T2 versus C on O10, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_75 | main | Table VII, col Telecommunications Copilot User (SE), row Primary Editor Word Docs | Instrumental variables |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences | count | 0.04 |  |  |  |  |  | p. 10 ✓ “Primary Editor Word Docs \| 0.007 \| 0.02” |  |

*Why est_75 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E76 — In Task1, T2 versus C on O11, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76 | main | Table VII, col Telecommunications Copilot User (SE), row Read Others’ Word Docs | Instrumental variables |  |  |  |  |  |  |  | 0.09* | 0.09 | difference_in_differences | count | 0.04 |  |  | <0.05 |  |  | p. 10 ✓ “Read Others’ Word Docs 0.04* (0.02) 0.09” |  |

*Why est_76 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E77 — In Task1, T2 versus C on O12, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_77 | main | Table VII, col Telecommunications Copilot User (SE), row Time to Complete (days) | Instrumental variables |  |  |  |  |  |  |  | -1.97* | -1.97 | difference_in_differences | days | 0.82 |  |  | <0.05 |  |  | p. 10 ✓ “Time to Complete (days) -1.11* (0.46) -1.97” |  |

*Why est_77 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E78 — In Task1, T2 versus C on O13, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_78 | main | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in≤1 wk | Instrumental variables |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences | count | 0.03 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk -0.009 (0.014) -0.02” |  |

*Why est_78 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E79 — In Task1, T2 versus C on O14, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_79 | main | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in>1 wk | Instrumental variables |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences | count | 0.013 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in>1 wk -0.008 (0.006) -0.02” |  |

*Why est_79 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E80 — In Task1, T2 versus C on O15, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_80 | main | Table VII, col Telecommunications Copilot User (SE), row Total Session Duration (min) | Instrumental variables |  |  |  |  |  |  |  | 16.51 | 16.51 | difference_in_differences | minutes | 8.32 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) 7.43 (3.76) 16.51” |  |

*Why est_80 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E81 — In Task1, T2 versus C on O16, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_81 | main | Table VII, col Telecommunications Copilot User (SE), row Total Scheduled Meetings Attended | Instrumental variables |  |  |  |  |  |  |  | 0.81* | 0.81 | difference_in_differences | count | 0.35 |  |  | <0.05 |  |  | p. 10 ✓ “Total Scheduled Meetings Attended 0.36* (0.16) 0.81” |  |

*Why est_81 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E82 — In Task1, T2 versus C on O17, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_82 | main | Table VII, col Telecommunications Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | Instrumental variables |  |  |  |  |  |  |  | 0.10 | 0.1 | difference_in_differences | count | 0.08 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late 0.05 (0.04) 0.10” |  |

*Why est_82 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E83 — In Task1, T2 versus C on O18, for Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_83 | main | Table VII, col Telecommunications Copilot User (SE), row Left Scheduled Meeting 10 Min Early | Instrumental variables |  |  |  |  |  |  |  | 0.17 | 0.17 | difference_in_differences | count | 0.09 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early 0.08 (0.04) 0.17” |  |

*Why est_83 is the main estimate:* First column (Telecommunications) representing the industry subgroups

### E84 — In Task1, T1 versus C on O1, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_84 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Messages Read | Difference-in-differences |  |  |  |  |  |  |  | -17.56** | -17.56 | difference_in_differences | count | 2.32 |  |  | <0.01 |  |  | p. 10 ✓ “Messages Read -17.56** (2.32) -39.25” |  |

*Why est_84 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E85 — In Task1, T1 versus C on O2, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_85 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences | count | 0.03 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length -0.03 (0.03) -0.05” |  |

*Why est_85 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E86 — In Task1, T1 versus C on O3, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_86 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences |  |  |  |  |  |  |  | -0.24 | -0.24 | difference_in_differences | count | 0.23 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count -0.24 (0.23) -0.51” |  |

*Why est_86 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E87 — In Task1, T1 versus C on O4, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_87 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -0.007 | -0.007 | difference_in_differences | minutes | 0.02 |  |  |  |  |  | p. 10 ✓ “Read Duration (min) \| -0.007 \| -0.02” |  |

*Why est_87 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E88 — In Task1, T1 versus C on O5, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_88 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences | log points | 0.02 |  |  | <0.01 |  |  | p. 10 ✓ “log(Read Duration) -0.06** (0.014” |  |

*Why est_88 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E89 — In Task1, T1 versus C on O6, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_89 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -13.86** | -13.86 | difference_in_differences | minutes | 3.46 |  |  | <0.01 |  |  | p. 10 ✓ “Total Read Duration (min) -13.86** (3.46) -31.01” |  |

*Why est_89 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E90 — In Task1, T1 versus C on O7, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_90 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences |  |  |  |  |  |  |  | -21.82 | -21.82 | difference_in_differences | minutes | 11.48 |  |  |  |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) -21.82 (11.48) -48.88” |  |

*Why est_90 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E91 — In Task1, T1 versus C on O8, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_91 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences |  |  |  |  |  |  |  | 0.24** | 0.24 | difference_in_differences | count | 0.09 |  |  | <0.01 |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited 0.24** (0.09) 0.53” |  |

*Why est_91 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E92 — In Task1, T1 versus C on O9, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_92 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Word Docs Created | Difference-in-differences |  |  |  |  |  |  |  | 0.06** | 0.06 | difference_in_differences | count | 0.02 |  |  | <0.01 |  |  | p. 10 ✓ “Word Docs Created 0.06** (0.02) 0.12” |  |

*Why est_92 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E93 — In Task1, T1 versus C on O10, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_93 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences |  |  |  |  |  |  |  | 0.07** | 0.07 | difference_in_differences | count | 0.02 |  |  | <0.01 |  |  | p. 10 ✓ “Primary Editor Word Docs 0.07** (0.02) 0.14” |  |

*Why est_93 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E94 — In Task1, T1 versus C on O11, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_94 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Others’ Word Docs | Difference-in-differences |  |  |  |  |  |  |  | 0.11** | 0.11 | difference_in_differences | count | 0.03 |  |  | <0.01 |  |  | p. 10 ✓ “Read Others’ Word Docs 0.11** (0.03) 0.23” |  |

*Why est_94 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E95 — In Task1, T1 versus C on O12, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_95 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences |  |  |  |  |  |  |  | -1.07* | -1.07 | difference_in_differences | days | 0.47 |  |  | <0.05 |  |  | p. 10 ✓ “Time to Complete (days) -1.07* (0.47) -1.81” |  |

*Why est_95 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E96 — In Task1, T1 versus C on O13, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_96 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in≤1 wk | Difference-in-differences |  |  |  |  |  |  |  | 0.04* | 0.04 | difference_in_differences | count | 0.02 |  |  | <0.05 |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk 0.04* (0.02) 0.08” |  |

*Why est_96 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E97 — In Task1, T1 versus C on O14, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_97 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in>1 wk | Difference-in-differences |  |  |  |  |  |  |  | 0.007 | 0.007 | difference_in_differences | count | 0.008 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in>1 wk 0.007 (0.008) 0.02” |  |

*Why est_97 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E98 — In Task1, T1 versus C on O15, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_98 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Session Duration (min) | Difference-in-differences |  |  |  |  |  |  |  | -2.05 | -2.05 | difference_in_differences | minutes | 3.78 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) -2.05 (3.78) -4.40” |  |

*Why est_98 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E99 — In Task1, T1 versus C on O16, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_99 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences |  |  |  |  |  |  |  | -0.12 | -0.12 | difference_in_differences | count | 0.15 |  |  |  |  |  | p. 10 ✓ “Total Scheduled Meetings Attended -0.12 (0.15) -0.25” |  |

*Why est_99 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E100 — In Task1, T1 versus C on O17, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_100 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences |  |  |  |  |  |  |  | 0.05 | 0.05 | difference_in_differences | count | 0.03 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late 0.05 (0.04) 0.10” |  |

*Why est_100 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E101 — In Task1, T1 versus C on O18, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_101 | main | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences |  |  |  |  |  |  |  | 0.03 | 0.03 | difference_in_differences | count | 0.03 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early 0.03 (0.03) 0.06” |  |

*Why est_101 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E102 — In Task1, T2 versus C on O1, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_102 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Messages Read | Instrumental variables |  |  |  |  |  |  |  | -39.25** | -39.25 | difference_in_differences | count | 5.15 |  |  | <0.01 |  |  | p. 10 ✓ “Messages Read -17.56** (2.32) -39.25” |  |

*Why est_102 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E103 — In Task1, T2 versus C on O2, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_103 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Length | Instrumental variables |  |  |  |  |  |  |  | -0.05 | -0.05 | difference_in_differences | count | 0.06 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Length -0.03 (0.03) -0.05” |  |

*Why est_103 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E104 — In Task1, T2 versus C on O3, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_104 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Count | Instrumental variables |  |  |  |  |  |  |  | -0.51 | -0.51 | difference_in_differences | count | 0.49 |  |  |  |  |  | p. 10 ✓ “Reply Conversation Count -0.24 (0.23) -0.51” |  |

*Why est_104 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E105 — In Task1, T2 versus C on O4, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_105 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Duration (min) | Instrumental variables |  |  |  |  |  |  |  | -0.02 | -0.02 | difference_in_differences | minutes | 0.05 |  |  |  |  |  | p. 10 ✓ “Read Duration (min) \| -0.007 \| -0.02” |  |

*Why est_105 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E106 — In Task1, T2 versus C on O5, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_106 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row log(Read Duration) | Instrumental variables |  |  |  |  |  |  |  | -0.14** | -0.14 | difference_in_differences | log points | 0.04 |  |  | <0.01 |  |  | p. 10 ✓ “log(Read Duration) -0.06** (0.014” |  |

*Why est_106 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E107 — In Task1, T2 versus C on O6, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_107 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Read Duration (min) | Instrumental variables |  |  |  |  |  |  |  | -31.01** | -31.01 | difference_in_differences | minutes | 7.7 |  |  | <0.01 |  |  | p. 10 ✓ “Total Read Duration (min) -13.86** (3.46) -31.01” |  |

*Why est_107 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E108 — In Task1, T2 versus C on O7, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_108 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Reply from Read Start Time (min) | Instrumental variables |  |  |  |  |  |  |  | -48.88 | -48.88 | difference_in_differences | minutes | 25.73 |  |  |  |  |  | p. 10 ✓ “Time to Reply from Read Start Time (min) -21.82 (11.48) -48.88” |  |

*Why est_108 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E109 — In Task1, T2 versus C on O8, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_109 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variables |  |  |  |  |  |  |  | 0.53** | 0.53 | difference_in_differences | count | 0.19 |  |  | <0.01 |  |  | p. 10 ✓ “Wrd, Exl, Ppt Files Edited 0.24** (0.09) 0.53” |  |

*Why est_109 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E110 — In Task1, T2 versus C on O9, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_110 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Word Docs Created | Instrumental variables |  |  |  |  |  |  |  | 0.12** | 0.12 | difference_in_differences | count | 0.05 |  |  | <0.01 |  |  | p. 10 ✓ “Word Docs Created 0.06** (0.02) 0.12” |  |

*Why est_110 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E111 — In Task1, T2 versus C on O10, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_111 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Primary Editor Word Docs | Instrumental variables |  |  |  |  |  |  |  | 0.14** | 0.14 | difference_in_differences | count | 0.05 |  |  | <0.01 |  |  | p. 10 ✓ “Primary Editor Word Docs 0.07** (0.02) 0.14” |  |

*Why est_111 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E112 — In Task1, T2 versus C on O11, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_112 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Others’ Word Docs | Instrumental variables |  |  |  |  |  |  |  | 0.23** | 0.23 | difference_in_differences | count | 0.05 |  |  | <0.01 |  |  | p. 10 ✓ “Read Others’ Word Docs 0.11** (0.03) 0.23” |  |

*Why est_112 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E113 — In Task1, T2 versus C on O12, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_113 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Complete (days) | Instrumental variables |  |  |  |  |  |  |  | -1.81* | -1.81 | difference_in_differences | days | 0.79 |  |  | <0.05 |  |  | p. 10 ✓ “Time to Complete (days) -1.07* (0.47) -1.81” |  |

*Why est_113 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E114 — In Task1, T2 versus C on O13, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_114 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in≤1 wk | Instrumental variables |  |  |  |  |  |  |  | 0.08* | 0.08 | difference_in_differences | count | 0.04 |  |  | <0.05 |  |  | p. 10 ✓ “Completed Word Docs in≤1 wk 0.04* (0.02) 0.08” |  |

*Why est_114 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E115 — In Task1, T2 versus C on O14, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_115 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in>1 wk | Instrumental variables |  |  |  |  |  |  |  | 0.02 | 0.02 | difference_in_differences | count | 0.02 |  |  |  |  |  | p. 10 ✓ “Completed Word Docs in>1 wk 0.007 (0.008) 0.02” |  |

*Why est_115 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E116 — In Task1, T2 versus C on O15, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_116 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Session Duration (min) | Instrumental variables |  |  |  |  |  |  |  | -4.40 | -4.4 | difference_in_differences | minutes | 8.14 |  |  |  |  |  | p. 10 ✓ “Total Session Duration (min) -2.05 (3.78) -4.40” |  |

*Why est_116 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E117 — In Task1, T2 versus C on O16, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_117 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Scheduled Meetings Attended | Instrumental variables |  |  |  |  |  |  |  | -0.25 | -0.25 | difference_in_differences | count | 0.33 |  |  |  |  |  | p. 10 ✓ “Total Scheduled Meetings Attended -0.12 (0.15) -0.25” |  |

*Why est_117 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E118 — In Task1, T2 versus C on O17, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_118 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Joined Scheduled Meeting 5 Min Late | Instrumental variables |  |  |  |  |  |  |  | 0.10 | 0.1 | difference_in_differences | count | 0.07 |  |  |  |  |  | p. 10 ✓ “Joined Scheduled Meeting 5 Min Late 0.05 (0.04) 0.10” |  |

*Why est_118 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### E119 — In Task1, T2 versus C on O18, for Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_119 | main | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Left Scheduled Meeting 10 Min Early | Instrumental variables |  |  |  |  |  |  |  | 0.06 | 0.06 | difference_in_differences | count | 0.07 |  |  |  |  |  | p. 10 ✓ “Left Scheduled Meeting 10 Min Early 0.03 (0.03) 0.06” |  |

*Why est_119 is the main estimate:* First column (Retail + Consumer Goods) representing the industry groups

### Estimands without a number

- E47: Figure 4 explicitly prints no numbers for the effect on total time in Teams meetings by firm avg pre-period weekly meetings.

### Effect estimates in the exhibits that belong to no estimand

- Table VII, Columns for Professional Services, Banking and Financial Services, Construction and Manufacturing: Estimates for subgroups nested in estimands E48-E83
- Table VIII, Columns for Construction & Manufacturing + Energy & Mining, Telecommunications + Technology: Estimates for subgroups nested in estimands E84-E119

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "difference_in_differences" (p. 4 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["private_admin_data", "experimental_data"] (p. 3 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 5 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | null |
| sample_size | 6000 (p. 3 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Field experiment conducted by Microsoft evaluating M365 Copilot on general worker productivity." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "M365 Copilot Field Experiment" |
| task_label | "other" [proposed: general_knowledge_work] (p. 3 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Participants engaged in their standard daily work; researchers collected telemetry data." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "designated control workers" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "No Copilot license assigned" (p. 3 ✓) |
| arm_notes | "Control group evaluated alongside treatment group." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Copilot License Effect" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "workers in the experiment who were randomly allocated a Copilot license" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Randomly allocated a Copilot license" (p. 3 ✓) |
| arm_notes | "ITT group." |
| ai_model | "M365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Copilot Users" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "early adopters who integrated this generative AI tool into their weekly work" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Actively used Copilot" (p. 4 ✓) |
| arm_notes | "TOT group, evaluated using an instrumental variable analysis based on the initial randomized assignment." |
| ai_model | "M365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 182 result row(s) (64 reference-arm rows, 182 marked main). Quotes found: 351/351.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Messages Read | Full Panel |  | reference | ✓ |  | 164.42 |  |  |  |  | Table II, col Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Full Panel |  | main | ✓ |  |  |  | -9.31** | 0.76 | <0.01 | Table II, col Copilot License Effect (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Full Panel |  | reference | ✓ |  | 3.86 |  |  |  |  | Table II, col Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Full Panel |  | main | ✓ |  |  |  | -0.03** | 0.01 | <0.01 | Table II, col Copilot License Effect (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Full Panel |  | reference | ✓ |  | 13.5 |  |  |  |  | Table II, col Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Full Panel |  | main | ✓ |  |  |  | -0.23* | 0.08 | <0.05 | Table II, col Copilot License Effect (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Full Panel |  | reference | ✓ |  | 1.16 |  |  |  |  | Table II, col Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -0.04** | 0.01 | <0.01 | Table II, col Copilot License Effect (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Full Panel |  | reference | ✓ |  |  |  |  |  |  | Table II, col Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Full Panel |  | main | ✓ |  |  |  | -0.06** | 0.0001 | <0.01 | Table II, col Copilot License Effect (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Full Panel |  | reference | ✓ |  | 170.16 |  |  |  |  | Table II, col Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -12.30** | 1.23 | <0.01 | Table II, col Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Full Panel |  | reference | ✓ |  | 476.31 |  |  |  |  | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Full Panel |  | main | ✓ |  |  |  | -18.37** | 3.94 | <0.01 | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Messages Read | Full Panel |  | main | ✓ |  |  |  | -23.58** | 1.92 | <0.01 | Table II, col Copilot Users (SE), row Messages Read |
| T1 | T2 | C | Reply Conversation Length | Full Panel |  | main | ✓ |  |  |  | -0.07* | 0.02 | <0.05 | Table II, col Copilot Users (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Count | Full Panel |  | main | ✓ |  |  |  | -0.56* | 0.19 | <0.05 | Table II, col Copilot Users (SE), row Reply Conversation Count |
| T1 | T2 | C | Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -0.10** | 0.02 | <0.01 | Table II, col Copilot Users (SE), row Read Duration (min) |
| T1 | T2 | C | log(Read Duration) | Full Panel |  | main | ✓ |  |  |  | -0.15** | 0.0002 | <0.01 | Table II, col Copilot Users (SE), row log(Read Duration) |
| T1 | T2 | C | Total Read Duration (min) | Full Panel |  | main | ✓ |  |  |  | -31.16** | 3.11 | <0.01 | Table II, col Copilot Users (SE), row Total Read Duration (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Full Panel |  | main | ✓ |  |  |  | -46.35** | 9.96 | <0.01 | Table II, col Copilot Users (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Messages Read | Individual Contributor (IC) |  | reference | ✓ |  | 131.36 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Messages Read |
| T1 | T1 | C | Messages Read | Individual Contributor (IC) |  | main | ✓ |  |  |  | -5.02* | 2.27 | <0.05 | Table III, col Copilot License Effect (SE) IC, row Messages Read |
| T1 | C |  | log(Read Duration) | Individual Contributor (IC) |  | reference | ✓ |  |  |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -0.05** | 0.02 | <0.01 | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Individual Contributor (IC) |  | reference | ✓ |  | 157.33 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -7.91 | 4.04 |  | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Individual Contributor (IC) |  | reference | ✓ |  | 434.41 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -44.40** | 13.86 | <0.01 | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) |
| T1 | C |  | Messages Read | Manager (Mgr) |  | reference | ✓ |  | 199.21 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Messages Read |
| T1 | T1 | C | Messages Read | Manager (Mgr) |  | main | ✓ |  |  |  | -10.36** | 3.45 | <0.01 | Table III, col Copilot License Effect (SE) Mgr, row Messages Read |
| T1 | C |  | log(Read Duration) | Manager (Mgr) |  | reference | ✓ |  |  |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Manager (Mgr) |  | main | ✓ |  |  |  | -0.03 | 0.02 |  | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Manager (Mgr) |  | reference | ✓ |  | 221.42 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Manager (Mgr) |  | main | ✓ |  |  |  | -4.73 | 6.16 |  | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Manager (Mgr) |  | reference | ✓ |  | 446.27 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Manager (Mgr) |  | main | ✓ |  |  |  | 6.13 | 14.0 |  | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Full Panel |  | reference | ✓ |  | 4.295 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Full Panel |  | main | ✓ |  |  |  | 0.069* | 0.032 | <0.05 | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Full Panel |  | reference | ✓ |  | 0.438 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Full Panel |  | main | ✓ |  |  |  | 0.020* | 0.008 | <0.05 | Table IV, col Copilot License Effect (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Full Panel |  | reference | ✓ |  | 0.437 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.023** | 0.008 | <0.01 | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Full Panel |  | reference | ✓ |  | 0.526 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.031** | 0.008 | <0.01 | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs |
| T1 | C |  | Time to Complete (days) | Full Panel |  | reference | ✓ |  | 7.505 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Full Panel |  | main | ✓ |  |  |  | -0.477** | 0.177 | <0.01 | Table IV, col Copilot License Effect (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in ≤ 1 wk | Full Panel |  | reference | ✓ |  | 0.314 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | T1 | C | Completed Word Docs in ≤ 1 wk | Full Panel |  | main | ✓ |  |  |  | 0.012 | 0.006 |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Full Panel |  | reference | ✓ |  | 0.103 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Full Panel |  | main | ✓ |  |  |  | -0.0002 | 0.003 |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Full Panel |  | main | ✓ |  |  |  | 0.166* | 0.078 | <0.05 | Table IV, col Copilot Users (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Word Docs Created | Full Panel |  | main | ✓ |  |  |  | 0.495* | 0.019 | <0.05 | Table IV, col Copilot Users (SE), row Word Docs Created |
| T1 | T2 | C | Primary Editor Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.056** | 0.019 | <0.01 | Table IV, col Copilot Users (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Full Panel |  | main | ✓ |  |  |  | 0.075** | 0.021 | <0.01 | Table IV, col Copilot Users (SE), row Read Other’s Word Docs |
| T1 | T2 | C | Time to Complete (days) | Full Panel |  | main | ✓ |  |  |  | -0.933** | 0.346 | <0.01 | Table IV, col Copilot Users (SE), row Time to Complete (days) |
| T1 | T2 | C | Completed Word Docs in ≤ 1 wk | Full Panel |  | main | ✓ |  |  |  | 0.029 | 0.015 |  | Table IV, col Copilot Users (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Full Panel |  | main | ✓ |  |  |  | -0.0005 | 0.006 |  | Table IV, col Copilot Users (SE), row Completed Word Docs in > 1 wk |
| T1 | C |  | Total Session Duration Minutes | Full Panel |  | reference | ✓ |  | 248.67 |  |  |  |  | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes |
| T1 | T1 | C | Total Session Duration Minutes | Full Panel |  | main | ✓ |  |  |  | 2.38 | 1.32 |  | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes |
| T1 | C |  | Total Scheduled Meetings Attended | Full Panel |  | reference | ✓ |  | 10.4 |  |  |  |  | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Full Panel |  | main | ✓ |  |  |  | 0.11 | 0.05 |  | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Full Panel |  | reference | ✓ |  | 1.71 |  |  |  |  | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Full Panel |  | main | ✓ |  |  |  | 0.05** | 0.01 | <0.01 | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Full Panel |  | reference | ✓ |  | 1.72 |  |  |  |  | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Full Panel |  | main | ✓ |  |  |  | 0.04** | 0.01 | <0.01 | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Total Session Duration Minutes | Full Panel |  | main | ✓ |  |  |  | 5.78 | 3.19 |  | Table V, col Copilot Users (SE), row Total Session Duration Minutes |
| T1 | T2 | C | Total Scheduled Meetings Attended | Full Panel |  | main | ✓ |  |  |  | 0.26 | 0.13 |  | Table V, col Copilot Users (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Full Panel |  | main | ✓ |  |  |  | 0.12** | 0.03 | <0.01 | Table V, col Copilot Users (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Full Panel |  | main | ✓ |  |  |  | 0.11** | 0.03 | <0.01 | Table V, col Copilot Users (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Total Session Duration Minutes | Positive Firms |  | reference | ✓ |  | 200.83 |  |  |  |  | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms |
| T1 | T1 | C | Total Session Duration Minutes | Positive Firms |  | main | ✓ |  |  |  | 26.52** | 3.94 | <0.01 | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms |
| T1 | C |  | Total Session Duration Minutes | Negative Firms |  | reference | ✓ |  | 267.28 |  |  |  |  | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms |
| T1 | T1 | C | Total Session Duration Minutes | Negative Firms |  | main | ✓ |  |  |  | -25.19** | 4.29 | <0.01 | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms |
| T1 | C |  | Messages Read | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -6.04** | 1.82 | <0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.02 | 0.03 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.05 | 0.2 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.05** | 0.02 | <0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.06** | 0.014 | <0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -10.95** | 2.84 | <0.01 | Table VII, col Telecommunications Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -22.48* | 9.1 | <0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.14 | 0.08 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.005 | 0.02 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.007 | 0.02 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.04* | 0.02 | <0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -1.11* | 0.46 | <0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in ≤ 1 wk | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in ≤ 1 wk | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.009 | 0.014 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.008 | 0.006 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Total Session Duration Minutes | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 7.43 | 3.76 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.36* | 0.16 | <0.05 | Table VII, col Telecommunications Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.05 | 0.04 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | reference | ✓ |  |  |  |  |  |  | Table VII, col Telecommunications Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.08 | 0.04 |  | Table VII, col Telecommunications Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Messages Read | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -13.82** | 4.16 | <0.01 | Table VII, col Telecommunications Copilot User (SE), row Messages Read |
| T1 | T2 | C | Reply Conversation Length | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.04 | 0.05 |  | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Count | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.11 | 0.45 |  | Table VII, col Telecommunications Copilot User (SE), row Reply Conversation Count |
| T1 | T2 | C | Read Duration (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.13** | 0.04 | <0.01 | Table VII, col Telecommunications Copilot User (SE), row Read Duration (min) |
| T1 | T2 | C | log(Read Duration) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.14** | 0.03 | <0.01 | Table VII, col Telecommunications Copilot User (SE), row log(Read Duration) |
| T1 | T2 | C | Total Read Duration (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -25.07** | 6.52 | <0.01 | Table VII, col Telecommunications Copilot User (SE), row Total Read Duration (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -51.21* | 20.7 | <0.05 | Table VII, col Telecommunications Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.31 | 0.17 |  | Table VII, col Telecommunications Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Word Docs Created | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.011 | 0.04 |  | Table VII, col Telecommunications Copilot User (SE), row Word Docs Created |
| T1 | T2 | C | Primary Editor Word Docs | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.02 | 0.04 |  | Table VII, col Telecommunications Copilot User (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.09* | 0.04 | <0.05 | Table VII, col Telecommunications Copilot User (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Time to Complete (days) | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -1.97* | 0.82 | <0.05 | Table VII, col Telecommunications Copilot User (SE), row Time to Complete (days) |
| T1 | T2 | C | Completed Word Docs in ≤ 1 wk | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.02 | 0.03 |  | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | -0.02 | 0.013 |  | Table VII, col Telecommunications Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Total Session Duration Minutes | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 16.51 | 8.32 |  | Table VII, col Telecommunications Copilot User (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Scheduled Meetings Attended | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.81* | 0.35 | <0.05 | Table VII, col Telecommunications Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.10 | 0.08 |  | Table VII, col Telecommunications Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Industry (Telecommunications; Professional Services; Banking and Financial Services; Construction and Manufacturing) |  | main | ✓ |  |  |  | 0.17 | 0.09 |  | Table VII, col Telecommunications Copilot User (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Messages Read | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -17.56** | 2.32 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.03 | 0.03 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.24 | 0.23 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.007 | 0.02 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.06** | 0.02 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -13.86** | 3.46 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -21.82 | 11.48 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.24** | 0.09 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.06** | 0.02 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.07** | 0.02 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Other’s Word Docs | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | T1 | C | Read Other’s Word Docs | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.11** | 0.03 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Read Others’ Word Docs |
| T1 | C |  | Time to Complete (days) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -1.07* | 0.47 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in ≤ 1 wk | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | T1 | C | Completed Word Docs in ≤ 1 wk | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.04* | 0.02 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in≤1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.007 | 0.008 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Completed Word Docs in>1 wk |
| T1 | C |  | Total Session Duration Minutes | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | T1 | C | Total Session Duration Minutes | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -2.05 | 3.78 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Session Duration (min) |
| T1 | C |  | Total Scheduled Meetings Attended | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.12 | 0.15 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.05 | 0.03 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | reference | ✓ |  |  |  |  |  |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.03 | 0.03 |  | Table VIII, col Retail + Consumer Goods Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Messages Read | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -39.25** | 5.15 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Messages Read |
| T1 | T2 | C | Reply Conversation Length | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.05 | 0.06 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Count | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.51 | 0.49 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Reply Conversation Count |
| T1 | T2 | C | Read Duration (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.02 | 0.05 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Duration (min) |
| T1 | T2 | C | log(Read Duration) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.14** | 0.04 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row log(Read Duration) |
| T1 | T2 | C | Total Read Duration (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -31.01** | 7.7 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Read Duration (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -48.88 | 25.73 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.53** | 0.19 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Word Docs Created | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.12** | 0.05 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Word Docs Created |
| T1 | T2 | C | Primary Editor Word Docs | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.14** | 0.05 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Read Other’s Word Docs | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.23** | 0.05 | <0.01 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Read Others’ Word Docs |
| T1 | T2 | C | Time to Complete (days) | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -1.81* | 0.79 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Time to Complete (days) |
| T1 | T2 | C | Completed Word Docs in ≤ 1 wk | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.08* | 0.04 | <0.05 | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in≤1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.02 | 0.02 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Completed Word Docs in>1 wk |
| T1 | T2 | C | Total Session Duration Minutes | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -4.40 | 8.14 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Session Duration (min) |
| T1 | T2 | C | Total Scheduled Meetings Attended | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | -0.25 | 0.33 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.10 | 0.07 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | Industry Groups (Retail + Consumer Goods; Construction & Manufacturing + Energy & Mining; Telecommunications + Technology) |  | main | ✓ |  |  |  | 0.06 | 0.07 |  | Table VIII, col Retail + Consumer Goods Copilot User (SE), row Left Scheduled Meeting 10 Min Early |

### Checks: 2 failing, 99 warnings

- **fail** `tasks[0].results[114].effect:effect_value` number_not_in_quote: effect_value = -0.14 does not appear in its quote
- **fail** `tasks[0].results[168].effect:effect_value` number_not_in_quote: effect_value = -0.14 does not appear in its quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.76 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.0001 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 1.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 3.94 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 1.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.0002 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 3.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 9.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 2.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 4.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 13.86 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 3.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 6.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 14.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.032 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 0.008 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.177 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.078 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.346 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:se` number_on_page_not_in_quote: se = 0.015 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.006 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 1.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 3.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 3.94 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:se` number_on_page_not_in_quote: se = 4.29 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:se` number_on_page_not_in_quote: se = 1.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[110].effect:se` number_on_page_not_in_quote: se = 4.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[111].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[112].effect:se` number_on_page_not_in_quote: se = 0.45 is on the cited page but not in the quote
- **warn** `tasks[0].results[113].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[114].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[115].effect:se` number_on_page_not_in_quote: se = 6.52 is on the cited page but not in the quote
- **warn** `tasks[0].results[116].effect:se` number_on_page_not_in_quote: se = 20.7 is on the cited page but not in the quote
- **warn** `tasks[0].results[117].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[118].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[119].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[121].effect:se` number_on_page_not_in_quote: se = 0.82 is on the cited page but not in the quote
- **warn** `tasks[0].results[122].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[123].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[124].effect:se` number_on_page_not_in_quote: se = 8.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[125].effect:se` number_on_page_not_in_quote: se = 0.35 is on the cited page but not in the quote
- **warn** `tasks[0].results[126].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 18 of 18
- estimands: 119 in both runs, 0 only here, 0 only in r2
- estimates: 118 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 39 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.identification_strategy`: 'difference_in_differences' by 2 of 3 readings; also random_assignment (1)
- `study.data_source`: ('experimental_data', 'private_admin_data') by 2 of 3 readings; also ('ai_usage_data', 'experimental_data') (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
