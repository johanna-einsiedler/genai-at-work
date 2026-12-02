# Split extraction, a trial — Early Impacts of M365 Copilot (38096ac1ca7b)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 70,265 input and 73,835 output tokens, about $1.03. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | M365 Copilot Use at Work | Workers interact with M365 suite applications (Outlook, Word, Excel, PowerPoint, Teams) for their regular work over several months. | over 6,000 workers across 56 firms | p. 1 ✓ “From that data we create worker-week level metrics of activity around sending and reading emails, attending meetings, and creating, reading, and editing documents.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Did not have access to Copilot because of the experimental design | workers across 56 firms assigned to the control group |  |  | p. 3 ✓ “During the experiment, we collected and analyzed millions of M365 usage signals for both the treated and designated control workers.” |
| T1 | T1 |  |  | Copilot Licensees | randomly allocated a Copilot license | workers randomly allocated a Copilot license |  |  | p. 1 ✓ “The first effect measures the average impact of having access to Copilot, including the behavior of workers who had access but did not use it regularly.” |
| T2 | T1 |  |  | Copilot Users | actively using Copilot for work | workers actively using Copilot for work each week |  |  | p. 4 ✓ “we use an instrumental variable analysis to estimate the effect of a Copilot license on people who actually use Copilot (Copilot users), instead of just those who received a license” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Messages Read | count per week | neutral | performance | output_count | productivity_time | worker | unique email read at least once by a worker in a calendar week | p. 5 ✓ “In our measure, one email read represents a unique email read at least once by a worker in a calendar week.” |
| O2 | Reply Conversation Length | count | neutral | performance | other | productivity_time | worker | telemetry of conversation length | p. 5 ✓ “Workers with Copilot replied to roughly the same number of conversations per week (13.3 vs. 13.5) and had conversations of roughly the same length.” |
| O3 | Reply Conversation Count | count per week | neutral | performance | output_count | productivity_time | worker | number of conversations per week | p. 5 ✓ “Workers with Copilot replied to roughly the same number of conversations per week (13.3 vs. 13.5)” |
| O4 | Read Duration (min) | minutes | down | performance | duration | productivity_time | worker | time spent reading each email on average | p. 5 ✓ “This time savings reflects a combination of fewer individual emails read each week, 9 fewer per week 3, and an increase in reading efficiency, as workers with Copilot spend a few seconds less reading each email on average” |
| O5 | log(Read Duration) | log minutes | down | performance | duration | productivity_time | worker | log of minutes spent per email | p. 6 ✓ “For these smaller samples, we focus on the effects on log(minutes spent per email), which is less noisy than the raw time spent.” |
| O6 | Total Read Duration (min) | minutes per week | down | performance | duration | productivity_time | worker | time reading emails each week | p. 5 ✓ “The average worker in the control group spent 2.8 hours each week reading email and licensees spent 12 fewer minutes reading emails each week, a 7% decrease.” |
| O7 | Time to Reply from Read Start Time (min) | minutes | down | performance | duration | productivity_time | worker | time to reply to emails | p. 5 ✓ “Copilot licensees replied to emails 18 minutes (4%) faster on average, and Copilot users replied nearly 10% faster (46 minutes).” |
| O8 | Wrd, Exl, Ppt Files Edited | count per week | up | performance | output_count | productivity_time | worker | edits to Word, Excel, or PowerPoint documents | p. 6 ✓ “Before the beginning of the experiment, the average worker in our sample made edits to four Word, Excel, or PowerPoint documents in a given week” |
| O9 | Word Docs Created | count per week | up | performance | output_count | productivity_time | worker | count of Word documents created | p. 6 ✓ “A worker is identified as the creator of a Word document if they make the first edit.” |
| O10 | Primary Editor Word Docs | count per week | up | performance | output_count | productivity_time | worker | documents where the worker is the primary contributor | p. 6 ✓ “They are the primary contributor if they make the most edits.” |
| O11 | Read Others’ Word Docs | count per week | up | performance | output_count | productivity_time | worker | number of colleagues' Word documents read | p. 6 ✓ “We find that Copilot licensees (users) read 6% (14%) more of their colleagues’ Word documents while they are being actively edited, which we interpret as providing feedback.” |
| O12 | Time to Complete (days) | days | down | performance | duration | productivity_time | worker | time from when the document is first begun to when 90% of the total edits have been completed | p. 6 ✓ “We also measure the time workers take to complete Word documents directly, counting the time from when the document is first begun to when 90% of the total edits to the document have been completed.” |
| O13 | Completed Word Docs in <= 1 wk | count per week | up | performance | output_count | productivity_time | worker | count of Word documents completed in 1 week or less | p. 7 ✓ “The shorter average completion time is driven mainly by an increase in the number of quickly-completed Word documents” |
| O14 | Completed Word Docs in > 1 wk | count per week | neutral | performance | output_count | productivity_time | worker | count of Word documents taking more than a week to complete | p. 7 ✓ “without a decrease in documents that take more than a week to complete.” |
| O15 | Total Session Duration Minutes | minutes per week | neutral | performance | duration | productivity_time | worker | total time spent in Teams meetings each week | p. 7 ✓ “We looked at Copilot’s effect on the number of Teams meetings attended and total time spent in meetings each week.” |
| O16 | Total Scheduled Meetings Attended | count per week | neutral | performance | output_count | productivity_time | worker | number of Teams meetings attended | p. 7 ✓ “Furthermore, meetings previously held offline or on other platforms might be moved onto Teams to take advantage of Copilot’s summary features, leading us to observe more online meetings” |
| O17 | Joined Scheduled Meeting 5 Min Late | count | neutral | behaviour |  | other | worker | occurrences of joining meetings 5 minutes late | p. 7 ✓ “decrease in the proportion of scheduled meeting time during which people actually met, i.e., Copilot licensees are likelier to join meetings later” |
| O18 | Left Scheduled Meeting 10 Min Early | count | neutral | behaviour |  | other | worker | occurrences of leaving meetings 10 minutes early | p. 7 ✓ “Copilot licensees are likelier to join meetings later and leave meetings earlier.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O1, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O1, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O2, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E4 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O2, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E5 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O3, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E6 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O3, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E7 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O4, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E8 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O4, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E9 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O5, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E10 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O5, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E11 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O6, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E12 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O6, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E13 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T1 versus C on O7, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E14 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table II | In T1, T2 versus C on O7, for full sample | p. 5 ✓ “The introduction of Copilot has led to significant changes in email-related behaviors among workers.” |
| E15 | T1 | T1 vs C | O1 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O1, for Individual Contributor (IC) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E16 | T1 | T1 vs C | O5 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O5, for Individual Contributor (IC) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E17 | T1 | T1 vs C | O6 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O6, for Individual Contributor (IC) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E18 | T1 | T1 vs C | O7 | Individual Contributor (IC) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O7, for Individual Contributor (IC) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E19 | T1 | T1 vs C | O1 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O1, for Manager (Mgr) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E20 | T1 | T1 vs C | O5 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O5, for Manager (Mgr) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E21 | T1 | T1 vs C | O6 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O6, for Manager (Mgr) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E22 | T1 | T1 vs C | O7 | Manager (Mgr) |  | ai_vs_no_ai |  | Table III | In T1, T1 versus C on O7, for Manager (Mgr) | p. 6 ✓ “The impact of Copilot varied by seniority. Both managers and individual contributors (ICs) saved time reading emails overall” |
| E23 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O8, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E24 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O8, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E25 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O9, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E26 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O9, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E27 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O10, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E28 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O10, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E29 | T1 | T1 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O11, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E30 | T1 | T2 vs C | O11 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O11, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E31 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O12, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E32 | T1 | T2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O12, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E33 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O13, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E34 | T1 | T2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O13, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E35 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T1 versus C on O14, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E36 | T1 | T2 vs C | O14 | full sample |  | ai_vs_no_ai |  | Table IV | In T1, T2 versus C on O14, for full sample | p. 6 ✓ “We find small but precisely estimated impacts of Copilot access and use on most of these outcomes.” |
| E37 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O15, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E38 | T1 | T2 vs C | O15 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O15, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E39 | T1 | T1 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O16, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E40 | T1 | T2 vs C | O16 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O16, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E41 | T1 | T1 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O17, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E42 | T1 | T2 vs C | O17 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O17, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E43 | T1 | T1 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T1 versus C on O18, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E44 | T1 | T2 vs C | O18 | full sample |  | ai_vs_no_ai |  | Table V | In T1, T2 versus C on O18, for full sample | p. 7 ✓ “We find that receiving a Copilot license leads to small and statistically insignificant increases in both metrics” |
| E45 | T1 | T1 vs C | O15 | Positive Firms |  | ai_vs_no_ai |  | Table VI, Figure 4 | In T1, T1 versus C on O15, for Positive Firms | p. 8 ✓ “Workers at the six firms that showed statistically significant increases in average meeting time spent 26 minutes more in meeting each week” |
| E46 | T1 | T1 vs C | O15 | Negative Firms |  | ai_vs_no_ai |  | Table VI, Figure 4 | In T1, T1 versus C on O15, for Negative Firms | p. 8 ✓ “Workers at firms that experienced significant decreases overall spent 25 minutes less per week, a 9% fall.” |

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

### E1 — In T1, T1 versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table II, col Copilot License Effect (SE), row Messages Read | Difference-in-differences |  | 164.42 |  |  |  |  |  | -9.31** | -9.31 | difference_in_differences | outcome_units | 0.76 |  |  | < 0.01 |  |  | p. 5 ✓ “Messages Read \| 164.42 \| -9.31** \| -23.58**” | p. 5 ✓ “This time savings reflects a combination of fewer individual emails read each week, 9 fewer per week” |

*Why E1_main is the main estimate:* Main results table in the text.

### E2 — In T1, T2 versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table II, col Copilot Users (SE), row Messages Read | Instrumental variables difference-in-differences |  | 164.42 |  |  |  |  |  | -23.58** | -23.58 | difference_in_differences | outcome_units | 1.92 |  |  | < 0.01 |  |  | p. 5 ✓ “Messages Read \| 164.42 \| -9.31** \| -23.58**” |  |

*Why E2_main is the main estimate:* Main results table in the text.

### E3 — In T1, T1 versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table II, col Copilot License Effect (SE), row Reply Conversation Length | Difference-in-differences |  | 3.86 |  |  |  |  |  | -0.03** | -0.03 | difference_in_differences | outcome_units | 0.01 |  |  | < 0.01 |  |  | p. 5 ✓ “Reply Conversation Length \| 3.86 \| -0.03** \| -0.07*” |  |

*Why E3_main is the main estimate:* Main results table in the text.

### E4 — In T1, T2 versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table II, col Copilot Users (SE), row Reply Conversation Length | Instrumental variables difference-in-differences |  | 3.86 |  |  |  |  |  | -0.07* | -0.07 | difference_in_differences | outcome_units | 0.02 |  |  | < 0.05 |  |  | p. 5 ✓ “Reply Conversation Length \| 3.86 \| -0.03** \| -0.07*” |  |

*Why E4_main is the main estimate:* Main results table in the text.

### E5 — In T1, T1 versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table II, col Copilot License Effect (SE), row Reply Conversation Count | Difference-in-differences |  | 13.5 |  |  |  |  |  | -0.23* | -0.23 | difference_in_differences | outcome_units | 0.08 |  |  | < 0.05 |  |  | p. 5 ✓ “Reply Conversation Count \| 13.50 \| -0.23* \| -0.56*” |  |

*Why E5_main is the main estimate:* Main results table in the text.

### E6 — In T1, T2 versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table II, col Copilot Users (SE), row Reply Conversation Count | Instrumental variables difference-in-differences |  | 13.5 |  |  |  |  |  | -0.56* | -0.56 | difference_in_differences | outcome_units | 0.19 |  |  | < 0.05 |  |  | p. 5 ✓ “Reply Conversation Count \| 13.50 \| -0.23* \| -0.56*” |  |

*Why E6_main is the main estimate:* Main results table in the text.

### E7 — In T1, T1 versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table II, col Copilot License Effect (SE), row Read Duration (min) | Difference-in-differences |  | 1.16 |  |  |  |  |  | -0.04** | -0.04 | difference_in_differences | outcome_units | 0.01 |  |  | < 0.01 |  |  | p. 5 ✓ “Read Duration (min) \| 1.16 \| -0.04** \| -0.10**” |  |

*Why E7_main is the main estimate:* Main results table in the text.

### E8 — In T1, T2 versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table II, col Copilot Users (SE), row Read Duration (min) | Instrumental variables difference-in-differences |  | 1.16 |  |  |  |  |  | -0.10** | -0.1 | difference_in_differences | outcome_units | 0.02 |  |  | < 0.01 |  |  | p. 5 ✓ “Read Duration (min) \| 1.16 \| -0.04** \| -0.10**” |  |

*Why E8_main is the main estimate:* Main results table in the text.

### E9 — In T1, T1 versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table II, col Copilot License Effect (SE), row log(Read Duration) | Difference-in-differences on log |  |  |  |  |  |  |  | -0.06** | -0.06 | difference_in_differences | log_points | 0.0001 |  |  | < 0.01 |  |  | p. 5 ✓ “log(Read Duration) \| — \| -0.06** \| -0.15**” |  |

*Why E9_main is the main estimate:* Main results table in the text.

### E10 — In T1, T2 versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table II, col Copilot Users (SE), row log(Read Duration) | Instrumental variables difference-in-differences on log |  |  |  |  |  |  |  | -0.15** | -0.15 | difference_in_differences | log_points | 0.0002 |  |  | < 0.01 |  |  | p. 5 ✓ “log(Read Duration) \| — \| -0.06** \| -0.15**” |  |

*Why E10_main is the main estimate:* Main results table in the text.

### E11 — In T1, T1 versus C on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table II, col Copilot License Effect (SE), row Total Read Duration (min) | Difference-in-differences |  | 170.16 |  |  |  |  |  | -12.30** | -12.3 | difference_in_differences | outcome_units | 1.23 |  |  | < 0.01 |  |  | p. 5 ✓ “Total Read Duration (min) \| 170.16 \| -12.30** \| -31.16**” | p. 5 ✓ “licensees spent 12 fewer minutes reading emails each week” |

*Why E11_main is the main estimate:* Main results table in the text.

### E12 — In T1, T2 versus C on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table II, col Copilot Users (SE), row Total Read Duration (min) | Instrumental variables difference-in-differences |  | 170.16 |  |  |  |  |  | -31.16** | -31.16 | difference_in_differences | outcome_units | 3.11 |  |  | < 0.01 |  |  | p. 5 ✓ “Total Read Duration (min) \| 170.16 \| -12.30** \| -31.16**” | p. 5 ✓ “Copilot users spent 18% less time reading email, saving more than half an hour each week.” |

*Why E12_main is the main estimate:* Main results table in the text.

### E13 — In T1, T1 versus C on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) | Difference-in-differences |  | 476.31 |  |  |  |  |  | -18.37** | -18.37 | difference_in_differences | outcome_units | 3.94 |  |  | < 0.01 |  |  | p. 5 ✓ “Time to Reply from Read Start Time (min) \| 476.31 \| -18.37** \| -46.35**” | p. 5 ✓ “Copilot licensees replied to emails 18 minutes (4%) faster on average” |

*Why E13_main is the main estimate:* Main results table in the text.

### E14 — In T1, T2 versus C on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table II, col Copilot Users (SE), row Time to Reply from Read Start Time (min) | Instrumental variables difference-in-differences |  | 476.31 |  |  |  |  |  | -46.35** | -46.35 | difference_in_differences | outcome_units | 9.96 |  |  | < 0.01 |  |  | p. 5 ✓ “Time to Reply from Read Start Time (min) \| 476.31 \| -18.37** \| -46.35**” | p. 5 ✓ “Copilot users replied nearly 10% faster (46 minutes).” |

*Why E14_main is the main estimate:* Main results table in the text.

### E15 — In T1, T1 versus C on O1, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table III, col Copilot License Effect (SE) IC, row Messages Read | Difference-in-differences |  | 131.36 |  |  |  |  |  | -5.02* | -5.02 | difference_in_differences | outcome_units | 2.27 |  |  | < 0.05 |  |  | p. 5 ✓ “Messages Read \| 131.36 \| 199.21 \| -5.02* \| -10.36**” |  |

*Why E15_main is the main estimate:* Main results table in the text.

### E16 — In T1, T1 versus C on O5, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) | Difference-in-differences on log |  |  |  |  |  |  |  | -0.05** | -0.05 | difference_in_differences | log_points | 0.02 |  |  | < 0.01 |  |  | p. 5 ✓ “log(Read Duration) \| — \| — \| -0.05** \| -0.03” |  |

*Why E16_main is the main estimate:* Main results table in the text.

### E17 — In T1, T1 versus C on O6, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) | Difference-in-differences |  | 157.33 |  |  |  |  |  | -7.91 | -7.91 | difference_in_differences | outcome_units | 4.04 |  |  |  |  |  | p. 5 ✓ “Total Read Duration (min) \| 157.33 \| 221.42 \| -7.91 \| -4.73” |  |

*Why E17_main is the main estimate:* Main results table in the text.

### E18 — In T1, T1 versus C on O7, for Individual Contributor (IC)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) | Difference-in-differences |  | 434.41 |  |  |  |  |  | -44.40** | -44.4 | difference_in_differences | outcome_units | 13.86 |  |  | < 0.01 |  |  | p. 5 ✓ “Time to Reply from 434.41 446.27 -44.40** 6.13” |  |

*Why E18_main is the main estimate:* Main results table in the text.

### E19 — In T1, T1 versus C on O1, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table III, col Copilot License Effect (SE) Mgr, row Messages Read | Difference-in-differences |  | 199.21 |  |  |  |  |  | -10.36** | -10.36 | difference_in_differences | outcome_units | 3.45 |  |  | < 0.01 |  |  | p. 5 ✓ “Messages Read \| 131.36 \| 199.21 \| -5.02* \| -10.36**” |  |

*Why E19_main is the main estimate:* Main results table in the text.

### E20 — In T1, T1 versus C on O5, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) | Difference-in-differences on log |  |  |  |  |  |  |  | -0.03 | -0.03 | difference_in_differences | log_points | 0.02 |  |  |  |  |  | p. 5 ✓ “log(Read Duration) \| — \| — \| -0.05** \| -0.03” |  |

*Why E20_main is the main estimate:* Main results table in the text.

### E21 — In T1, T1 versus C on O6, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) | Difference-in-differences |  | 221.42 |  |  |  |  |  | -4.73 | -4.73 | difference_in_differences | outcome_units | 6.16 |  |  |  |  |  | p. 5 ✓ “Total Read Duration (min) \| 157.33 \| 221.42 \| -7.91 \| -4.73” |  |

*Why E21_main is the main estimate:* Main results table in the text.

### E22 — In T1, T1 versus C on O7, for Manager (Mgr)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) | Difference-in-differences |  | 446.27 |  |  |  |  |  | 6.13 | 6.13 | difference_in_differences | outcome_units | 14.0 |  |  |  |  |  | p. 5 ✓ “Time to Reply from 434.41 446.27 -44.40** 6.13” |  |

*Why E22_main is the main estimate:* Main results table in the text.

### E23 — In T1, T1 versus C on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited | Difference-in-differences |  | 4.295 |  |  |  |  |  | 0.069* | 0.069 | difference_in_differences | outcome_units | 0.032 |  |  | < 0.05 |  |  | p. 6 ✓ “Wrd, Exl, Ppt Files Edited \| 4.295 \| 0.069* \| 0.166*” | p. 6 ✓ “Copilot drives small increases in the overall number if Word, Excel, and PowerPoint files edited, 0.07 more files edited per week on average” |

*Why E23_main is the main estimate:* Main results table in the text.

### E24 — In T1, T2 versus C on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table IV, col Copilot Users (SE), row Wrd, Exl, Ppt Files Edited | Instrumental variables difference-in-differences |  | 4.295 |  |  |  |  |  | 0.166* | 0.166 | difference_in_differences | outcome_units | 0.078 |  |  | < 0.05 |  |  | p. 6 ✓ “Wrd, Exl, Ppt Files Edited \| 4.295 \| 0.069* \| 0.166*” | p. 6 ✓ “and .17 more documents (3.9%) for Copilot users.” |

*Why E24_main is the main estimate:* Main results table in the text.

### E25 — In T1, T1 versus C on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Table IV, col Copilot License Effect (SE), row Word Docs Created | Difference-in-differences |  | 0.438 |  |  |  |  |  | 0.020* | 0.02 | difference_in_differences | outcome_units | 0.008 |  |  | < 0.05 |  |  | p. 6 ✓ “Word Docs Created \| 0.438 \| 0.020* \| 0.495*” |  |

*Why E25_main is the main estimate:* Main results table in the text.

### E26 — In T1, T2 versus C on O9, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | Table IV, col Copilot Users (SE), row Word Docs Created | Instrumental variables difference-in-differences |  | 0.438 |  |  |  |  |  | 0.495* | 0.495 | difference_in_differences | outcome_units | 0.019 |  |  | < 0.05 |  |  | p. 6 ✓ “Word Docs Created \| 0.438 \| 0.020* \| 0.495*” |  |

*Why E26_main is the main estimate:* Main results table in the text.

### E27 — In T1, T1 versus C on O10, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs | Difference-in-differences |  | 0.437 |  |  |  |  |  | 0.023** | 0.023 | difference_in_differences | outcome_units | 0.008 |  |  | < 0.01 |  |  | p. 6 ✓ “Primary Editor Word Docs \| 0.437 \| 0.023** \| 0.056**” |  |

*Why E27_main is the main estimate:* Main results table in the text.

### E28 — In T1, T2 versus C on O10, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | Table IV, col Copilot Users (SE), row Primary Editor Word Docs | Instrumental variables difference-in-differences |  | 0.437 |  |  |  |  |  | 0.056** | 0.056 | difference_in_differences | outcome_units | 0.019 |  |  | < 0.01 |  |  | p. 6 ✓ “Primary Editor Word Docs \| 0.437 \| 0.023** \| 0.056**” |  |

*Why E28_main is the main estimate:* Main results table in the text.

### E29 — In T1, T1 versus C on O11, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs | Difference-in-differences |  | 0.526 |  |  |  |  |  | 0.031** | 0.031 | difference_in_differences | outcome_units | 0.008 |  |  | < 0.01 |  |  | p. 6 ✓ “Read Other’s Word Docs \| 0.526 \| 0.031** \| 0.075**” |  |

*Why E29_main is the main estimate:* Main results table in the text.

### E30 — In T1, T2 versus C on O11, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | Table IV, col Copilot Users (SE), row Read Other’s Word Docs | Instrumental variables difference-in-differences |  | 0.526 |  |  |  |  |  | 0.075** | 0.075 | difference_in_differences | outcome_units | 0.021 |  |  | < 0.01 |  |  | p. 6 ✓ “Read Other’s Word Docs \| 0.526 \| 0.031** \| 0.075**” |  |

*Why E30_main is the main estimate:* Main results table in the text.

### E31 — In T1, T1 versus C on O12, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | Table IV, col Copilot License Effect (SE), row Time to Complete (days) | Difference-in-differences |  | 7.505 |  |  |  |  |  | -0.477** | -0.477 | difference_in_differences | outcome_units | 0.177 |  |  | < 0.01 |  |  | p. 6 ✓ “Time to Complete (days) \| 7.505 \| -0.477** \| -0.933**” |  |

*Why E31_main is the main estimate:* Main results table in the text.

### E32 — In T1, T2 versus C on O12, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | Table IV, col Copilot Users (SE), row Time to Complete (days) | Instrumental variables difference-in-differences |  | 7.505 |  |  |  |  |  | -0.933** | -0.933 | difference_in_differences | outcome_units | 0.346 |  |  | < 0.01 |  |  | p. 6 ✓ “Time to Complete (days) \| 7.505 \| -0.477** \| -0.933**” |  |

*Why E32_main is the main estimate:* Main results table in the text.

### E33 — In T1, T1 versus C on O13, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk | Difference-in-differences |  | 0.314 |  |  |  |  |  | 0.012 | 0.012 | difference_in_differences | outcome_units | 0.006 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in ≤ 1 wk \| 0.314 \| 0.012 \| 0.029” |  |

*Why E33_main is the main estimate:* Main results table in the text.

### E34 — In T1, T2 versus C on O13, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | Table IV, col Copilot Users (SE), row Completed Word Docs in ≤ 1 wk | Instrumental variables difference-in-differences |  | 0.314 |  |  |  |  |  | 0.029 | 0.029 | difference_in_differences | outcome_units | 0.015 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in ≤ 1 wk \| 0.314 \| 0.012 \| 0.029” |  |

*Why E34_main is the main estimate:* Main results table in the text.

### E35 — In T1, T1 versus C on O14, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk | Difference-in-differences |  | 0.103 |  |  |  |  |  | -0.0002 | -0.0002 | difference_in_differences | outcome_units | 0.003 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in > 1 wk \| 0.103 \| -0.0002 \| -0.0005” |  |

*Why E35_main is the main estimate:* Main results table in the text.

### E36 — In T1, T2 versus C on O14, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | Table IV, col Copilot Users (SE), row Completed Word Docs in > 1 wk | Instrumental variables difference-in-differences |  | 0.103 |  |  |  |  |  | -0.0005 | -0.0005 | difference_in_differences | outcome_units | 0.006 |  |  |  |  |  | p. 6 ✓ “Completed Word Docs in > 1 wk \| 0.103 \| -0.0002 \| -0.0005” |  |

*Why E36_main is the main estimate:* Main results table in the text.

### E37 — In T1, T1 versus C on O15, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes | Difference-in-differences |  | 248.67 |  |  |  |  |  | 2.38 | 2.38 | difference_in_differences | outcome_units | 1.32 |  |  |  |  |  | p. 7 ✓ “Total Session Duration Minutes \| 248.67 \| 2.38 \| 5.78” |  |

*Why E37_main is the main estimate:* Main results table in the text.

### E38 — In T1, T2 versus C on O15, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | Table V, col Copilot Users (SE), row Total Session Duration Minutes | Instrumental variables difference-in-differences |  | 248.67 |  |  |  |  |  | 5.78 | 5.78 | difference_in_differences | outcome_units | 3.19 |  |  |  |  |  | p. 7 ✓ “Total Session Duration Minutes \| 248.67 \| 2.38 \| 5.78” |  |

*Why E38_main is the main estimate:* Main results table in the text.

### E39 — In T1, T1 versus C on O16, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended | Difference-in-differences |  | 10.4 |  |  |  |  |  | 0.11 | 0.11 | difference_in_differences | outcome_units | 0.05 |  |  |  |  |  | p. 7 ✓ “Total Scheduled Meetings Attended \| 10.40 \| 0.11 \| 0.26” |  |

*Why E39_main is the main estimate:* Main results table in the text.

### E40 — In T1, T2 versus C on O16, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | Table V, col Copilot Users (SE), row Total Scheduled Meetings Attended | Instrumental variables difference-in-differences |  | 10.4 |  |  |  |  |  | 0.26 | 0.26 | difference_in_differences | outcome_units | 0.13 |  |  |  |  |  | p. 7 ✓ “Total Scheduled Meetings Attended \| 10.40 \| 0.11 \| 0.26” |  |

*Why E40_main is the main estimate:* Main results table in the text.

### E41 — In T1, T1 versus C on O17, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late | Difference-in-differences |  | 1.71 |  |  |  |  |  | 0.05** | 0.05 | difference_in_differences | outcome_units | 0.01 |  |  | < 0.01 |  |  | p. 7 ✓ “Joined Scheduled Meeting 5 Min Late \| 1.71 \| 0.05** \| 0.12**” |  |

*Why E41_main is the main estimate:* Main results table in the text.

### E42 — In T1, T2 versus C on O17, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E42_main | main | Table V, col Copilot Users (SE), row Joined Scheduled Meeting 5 Min Late | Instrumental variables difference-in-differences |  | 1.71 |  |  |  |  |  | 0.12** | 0.12 | difference_in_differences | outcome_units | 0.03 |  |  | < 0.01 |  |  | p. 7 ✓ “Joined Scheduled Meeting 5 Min Late \| 1.71 \| 0.05** \| 0.12**” |  |

*Why E42_main is the main estimate:* Main results table in the text.

### E43 — In T1, T1 versus C on O18, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E43_main | main | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early | Difference-in-differences |  | 1.72 |  |  |  |  |  | 0.04** | 0.04 | difference_in_differences | outcome_units | 0.01 |  |  | < 0.01 |  |  | p. 7 ✓ “Left Scheduled Meeting 10 Min Early \| 1.72 \| 0.04** \| 0.11**” |  |

*Why E43_main is the main estimate:* Main results table in the text.

### E44 — In T1, T2 versus C on O18, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E44_main | main | Table V, col Copilot Users (SE), row Left Scheduled Meeting 10 Min Early | Instrumental variables difference-in-differences |  | 1.72 |  |  |  |  |  | 0.11** | 0.11 | difference_in_differences | outcome_units | 0.03 |  |  | < 0.01 |  |  | p. 7 ✓ “Left Scheduled Meeting 10 Min Early \| 1.72 \| 0.04** \| 0.11**” |  |

*Why E44_main is the main estimate:* Main results table in the text.

### E45 — In T1, T1 versus C on O15, for Positive Firms

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E45_main | main | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms | Difference-in-differences |  | 200.83 |  |  |  |  |  | 26.52** | 26.52 | difference_in_differences | outcome_units | 3.94 |  |  | < 0.01 |  |  | p. 8 ✓ “Total Session Duration Minutes 200.83 26.52** - Positive Firms (3” |  |

*Why E45_main is the main estimate:* Main results table in the text.

### E46 — In T1, T1 versus C on O15, for Negative Firms

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E46_main | main | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms | Difference-in-differences |  | 267.28 |  |  |  |  |  | -25.19** | -25.19 | difference_in_differences | outcome_units | 4.29 |  |  | < 0.01 |  |  | p. 8 ✓ “Total Session Duration Minutes - Negative Firms \| 267.28 \| -25.19**” |  |

*Why E46_main is the main estimate:* Main results table in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table VII, All rows and columns: Effects on all metrics by industry
- Table VIII, All rows and columns: Effects on all metrics by industry groups

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 4 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["private_admin_data"] (p. 1 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 5 |
| period_end_year | null (p. 4 ✓) |
| period_end_month | null |
| sample_size | 6000 (p. 3 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 1 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study ran across 56 firms with over 6,000 workers, examining telemetry data to capture work patterns with M365 Copilot." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "regular work using M365 applications" |
| task_label | null (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "The entry captures general knowledge work utilizing the M365 suite across multiple organizations." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "designated control workers" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Did not have access to Copilot because of the experimental design" (p. 3 ✓) |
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
| arm_label | "Copilot Licensees" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "workers randomly allocated a Copilot license" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 3 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "randomly allocated a Copilot license" (p. 1 ✓) |
| arm_notes | "Represents the ITT (intent-to-treat) population." |
| ai_model | "M365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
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
| arm_description | "actively using Copilot for work" (p. 4 ✓) |
| arm_notes | "Represents the TOT (treatment-on-the-treated) population estimated via IV." |
| ai_model | "M365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 1 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | false (p. 1 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 74 result row(s) (28 reference-arm rows, 74 marked main). Quotes found: 180/180.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Messages Read | full sample |  | reference | ✓ |  | 164.42 |  |  |  |  | Table II, col Copilot License Effect (SE), row Messages Read |
| T1 | T1 | C | Messages Read | full sample |  | main | ✓ |  |  |  | -9.31** | 0.76 | < 0.01 | Table II, col Copilot License Effect (SE), row Messages Read |
| T1 | T2 | C | Messages Read | full sample |  | main | ✓ |  |  |  | -23.58** | 1.92 | < 0.01 | Table II, col Copilot Users (SE), row Messages Read |
| T1 | C |  | Reply Conversation Length | full sample |  | reference | ✓ |  | 3.86 |  |  |  |  | Table II, col Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T1 | C | Reply Conversation Length | full sample |  | main | ✓ |  |  |  | -0.03** | 0.01 | < 0.01 | Table II, col Copilot License Effect (SE), row Reply Conversation Length |
| T1 | T2 | C | Reply Conversation Length | full sample |  | main | ✓ |  |  |  | -0.07* | 0.02 | < 0.05 | Table II, col Copilot Users (SE), row Reply Conversation Length |
| T1 | C |  | Reply Conversation Count | full sample |  | reference | ✓ |  | 13.5 |  |  |  |  | Table II, col Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T1 | C | Reply Conversation Count | full sample |  | main | ✓ |  |  |  | -0.23* | 0.08 | < 0.05 | Table II, col Copilot License Effect (SE), row Reply Conversation Count |
| T1 | T2 | C | Reply Conversation Count | full sample |  | main | ✓ |  |  |  | -0.56* | 0.19 | < 0.05 | Table II, col Copilot Users (SE), row Reply Conversation Count |
| T1 | C |  | Read Duration (min) | full sample |  | reference | ✓ |  | 1.16 |  |  |  |  | Table II, col Copilot License Effect (SE), row Read Duration (min) |
| T1 | T1 | C | Read Duration (min) | full sample |  | main | ✓ |  |  |  | -0.04** | 0.01 | < 0.01 | Table II, col Copilot License Effect (SE), row Read Duration (min) |
| T1 | T2 | C | Read Duration (min) | full sample |  | main | ✓ |  |  |  | -0.10** | 0.02 | < 0.01 | Table II, col Copilot Users (SE), row Read Duration (min) |
| T1 | C |  | log(Read Duration) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table II, col Copilot License Effect (SE), row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | full sample |  | main | ✓ |  |  |  | -0.06** | 0.0001 | < 0.01 | Table II, col Copilot License Effect (SE), row log(Read Duration) |
| T1 | T2 | C | log(Read Duration) | full sample |  | main | ✓ |  |  |  | -0.15** | 0.0002 | < 0.01 | Table II, col Copilot Users (SE), row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | full sample |  | reference | ✓ |  | 170.16 |  |  |  |  | Table II, col Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | full sample |  | main | ✓ |  |  |  | -12.30** | 1.23 | < 0.01 | Table II, col Copilot License Effect (SE), row Total Read Duration (min) |
| T1 | T2 | C | Total Read Duration (min) | full sample |  | main | ✓ |  |  |  | -31.16** | 3.11 | < 0.01 | Table II, col Copilot Users (SE), row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | full sample |  | reference | ✓ |  | 476.31 |  |  |  |  | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | full sample |  | main | ✓ |  |  |  | -18.37** | 3.94 | < 0.01 | Table II, col Copilot License Effect (SE), row Time to Reply from Read Start Time (min) |
| T1 | T2 | C | Time to Reply from Read Start Time (min) | full sample |  | main | ✓ |  |  |  | -46.35** | 9.96 | < 0.01 | Table II, col Copilot Users (SE), row Time to Reply from Read Start Time (min) |
| T1 | C |  | Messages Read | Individual Contributor (IC) |  | reference | ✓ |  | 131.36 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Messages Read |
| T1 | T1 | C | Messages Read | Individual Contributor (IC) |  | main | ✓ |  |  |  | -5.02* | 2.27 | < 0.05 | Table III, col Copilot License Effect (SE) IC, row Messages Read |
| T1 | C |  | log(Read Duration) | Individual Contributor (IC) |  | reference | ✓ |  |  |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -0.05** | 0.02 | < 0.01 | Table III, col Copilot License Effect (SE) IC, row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Individual Contributor (IC) |  | reference | ✓ |  | 157.33 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -7.91 | 4.04 |  | Table III, col Copilot License Effect (SE) IC, row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Individual Contributor (IC) |  | reference | ✓ |  | 434.41 |  |  |  |  | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Individual Contributor (IC) |  | main | ✓ |  |  |  | -44.40** | 13.86 | < 0.01 | Table III, col Copilot License Effect (SE) IC, row Time to Reply from Read Start Time (min) |
| T1 | C |  | Messages Read | Manager (Mgr) |  | reference | ✓ |  | 199.21 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Messages Read |
| T1 | T1 | C | Messages Read | Manager (Mgr) |  | main | ✓ |  |  |  | -10.36** | 3.45 | < 0.01 | Table III, col Copilot License Effect (SE) Mgr, row Messages Read |
| T1 | C |  | log(Read Duration) | Manager (Mgr) |  | reference | ✓ |  |  |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) |
| T1 | T1 | C | log(Read Duration) | Manager (Mgr) |  | main | ✓ |  |  |  | -0.03 | 0.02 |  | Table III, col Copilot License Effect (SE) Mgr, row log(Read Duration) |
| T1 | C |  | Total Read Duration (min) | Manager (Mgr) |  | reference | ✓ |  | 221.42 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) |
| T1 | T1 | C | Total Read Duration (min) | Manager (Mgr) |  | main | ✓ |  |  |  | -4.73 | 6.16 |  | Table III, col Copilot License Effect (SE) Mgr, row Total Read Duration (min) |
| T1 | C |  | Time to Reply from Read Start Time (min) | Manager (Mgr) |  | reference | ✓ |  | 446.27 |  |  |  |  | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) |
| T1 | T1 | C | Time to Reply from Read Start Time (min) | Manager (Mgr) |  | main | ✓ |  |  |  | 6.13 | 14.0 |  | Table III, col Copilot License Effect (SE) Mgr, row Time to Reply from Read Start Time (min) |
| T1 | C |  | Wrd, Exl, Ppt Files Edited | full sample |  | reference | ✓ |  | 4.295 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T1 | C | Wrd, Exl, Ppt Files Edited | full sample |  | main | ✓ |  |  |  | 0.069* | 0.032 | < 0.05 | Table IV, col Copilot License Effect (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | T2 | C | Wrd, Exl, Ppt Files Edited | full sample |  | main | ✓ |  |  |  | 0.166* | 0.078 | < 0.05 | Table IV, col Copilot Users (SE), row Wrd, Exl, Ppt Files Edited |
| T1 | C |  | Word Docs Created | full sample |  | reference | ✓ |  | 0.438 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Word Docs Created |
| T1 | T1 | C | Word Docs Created | full sample |  | main | ✓ |  |  |  | 0.020* | 0.008 | < 0.05 | Table IV, col Copilot License Effect (SE), row Word Docs Created |
| T1 | T2 | C | Word Docs Created | full sample |  | main | ✓ |  |  |  | 0.495* | 0.019 | < 0.05 | Table IV, col Copilot Users (SE), row Word Docs Created |
| T1 | C |  | Primary Editor Word Docs | full sample |  | reference | ✓ |  | 0.437 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T1 | C | Primary Editor Word Docs | full sample |  | main | ✓ |  |  |  | 0.023** | 0.008 | < 0.01 | Table IV, col Copilot License Effect (SE), row Primary Editor Word Docs |
| T1 | T2 | C | Primary Editor Word Docs | full sample |  | main | ✓ |  |  |  | 0.056** | 0.019 | < 0.01 | Table IV, col Copilot Users (SE), row Primary Editor Word Docs |
| T1 | C |  | Read Others’ Word Docs | full sample |  | reference | ✓ |  | 0.526 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs |
| T1 | T1 | C | Read Others’ Word Docs | full sample |  | main | ✓ |  |  |  | 0.031** | 0.008 | < 0.01 | Table IV, col Copilot License Effect (SE), row Read Other’s Word Docs |
| T1 | T2 | C | Read Others’ Word Docs | full sample |  | main | ✓ |  |  |  | 0.075** | 0.021 | < 0.01 | Table IV, col Copilot Users (SE), row Read Other’s Word Docs |
| T1 | C |  | Time to Complete (days) | full sample |  | reference | ✓ |  | 7.505 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T1 | C | Time to Complete (days) | full sample |  | main | ✓ |  |  |  | -0.477** | 0.177 | < 0.01 | Table IV, col Copilot License Effect (SE), row Time to Complete (days) |
| T1 | T2 | C | Time to Complete (days) | full sample |  | main | ✓ |  |  |  | -0.933** | 0.346 | < 0.01 | Table IV, col Copilot Users (SE), row Time to Complete (days) |
| T1 | C |  | Completed Word Docs in <= 1 wk | full sample |  | reference | ✓ |  | 0.314 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | T1 | C | Completed Word Docs in <= 1 wk | full sample |  | main | ✓ |  |  |  | 0.012 | 0.006 |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | T2 | C | Completed Word Docs in <= 1 wk | full sample |  | main | ✓ |  |  |  | 0.029 | 0.015 |  | Table IV, col Copilot Users (SE), row Completed Word Docs in ≤ 1 wk |
| T1 | C |  | Completed Word Docs in > 1 wk | full sample |  | reference | ✓ |  | 0.103 |  |  |  |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk |
| T1 | T1 | C | Completed Word Docs in > 1 wk | full sample |  | main | ✓ |  |  |  | -0.0002 | 0.003 |  | Table IV, col Copilot License Effect (SE), row Completed Word Docs in > 1 wk |
| T1 | T2 | C | Completed Word Docs in > 1 wk | full sample |  | main | ✓ |  |  |  | -0.0005 | 0.006 |  | Table IV, col Copilot Users (SE), row Completed Word Docs in > 1 wk |
| T1 | C |  | Total Session Duration Minutes | full sample |  | reference | ✓ |  | 248.67 |  |  |  |  | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes |
| T1 | T1 | C | Total Session Duration Minutes | full sample |  | main | ✓ |  |  |  | 2.38 | 1.32 |  | Table V, col Copilot License Effect (SE), row Total Session Duration Minutes |
| T1 | T2 | C | Total Session Duration Minutes | full sample |  | main | ✓ |  |  |  | 5.78 | 3.19 |  | Table V, col Copilot Users (SE), row Total Session Duration Minutes |
| T1 | C |  | Total Scheduled Meetings Attended | full sample |  | reference | ✓ |  | 10.4 |  |  |  |  | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T1 | C | Total Scheduled Meetings Attended | full sample |  | main | ✓ |  |  |  | 0.11 | 0.05 |  | Table V, col Copilot License Effect (SE), row Total Scheduled Meetings Attended |
| T1 | T2 | C | Total Scheduled Meetings Attended | full sample |  | main | ✓ |  |  |  | 0.26 | 0.13 |  | Table V, col Copilot Users (SE), row Total Scheduled Meetings Attended |
| T1 | C |  | Joined Scheduled Meeting 5 Min Late | full sample |  | reference | ✓ |  | 1.71 |  |  |  |  | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T1 | C | Joined Scheduled Meeting 5 Min Late | full sample |  | main | ✓ |  |  |  | 0.05** | 0.01 | < 0.01 | Table V, col Copilot License Effect (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | T2 | C | Joined Scheduled Meeting 5 Min Late | full sample |  | main | ✓ |  |  |  | 0.12** | 0.03 | < 0.01 | Table V, col Copilot Users (SE), row Joined Scheduled Meeting 5 Min Late |
| T1 | C |  | Left Scheduled Meeting 10 Min Early | full sample |  | reference | ✓ |  | 1.72 |  |  |  |  | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T1 | C | Left Scheduled Meeting 10 Min Early | full sample |  | main | ✓ |  |  |  | 0.04** | 0.01 | < 0.01 | Table V, col Copilot License Effect (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | T2 | C | Left Scheduled Meeting 10 Min Early | full sample |  | main | ✓ |  |  |  | 0.11** | 0.03 | < 0.01 | Table V, col Copilot Users (SE), row Left Scheduled Meeting 10 Min Early |
| T1 | C |  | Total Session Duration Minutes | Positive Firms |  | reference | ✓ |  | 200.83 |  |  |  |  | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms |
| T1 | T1 | C | Total Session Duration Minutes | Positive Firms |  | main | ✓ |  |  |  | 26.52** | 3.94 | < 0.01 | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Positive Firms |
| T1 | C |  | Total Session Duration Minutes | Negative Firms |  | reference | ✓ |  | 267.28 |  |  |  |  | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms |
| T1 | T1 | C | Total Session Duration Minutes | Negative Firms |  | main | ✓ |  |  |  | -25.19** | 4.29 | < 0.01 | Table VI, col Copilot License Effect (SE), row Total Session Duration Minutes - Negative Firms |

### Checks: 0 failing, 52 warnings

- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.76 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 1.92 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.08 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.0001 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.0002 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 1.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 3.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 3.94 is on the cited page but not in the quote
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
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 0.01 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 3.94 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:se` number_on_page_not_in_quote: se = 4.29 is on the cited page but not in the quote
- **warn** `exhibits[Table II].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table II is never cited although the panel is in use
- **warn** `exhibits[Table III].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean IC” of Table III is never cited although the panel is in use
- **warn** `exhibits[Table III].panels[0].header[2]` exhibit_column_unreferenced: column “Control Mean Mgr” of Table III is never cited although the panel is in use
- **warn** `exhibits[Table IV].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table IV is never cited although the panel is in use
- **warn** `exhibits[Table V].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table V is never cited although the panel is in use
- **warn** `exhibits[Table VI].panels[0].header[1]` exhibit_column_unreferenced: column “Control Mean” of Table VI is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 18 of 18
- estimands: 46 in both runs, 0 only here, 0 only in r2
- estimates: 46 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 3/4, arms 23/24
- design cells over 0 runs and the primary: 38 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('private_admin_data',) by 2 of 3 readings; also ('experimental_data', 'private_admin_data') (1)
- `study.period_end_year`: 2024 by 2 of 3 readings; also None (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
