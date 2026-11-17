# Split extraction, a trial — Shifting Work Patterns with Generative AI (2eef8259dbde)

Four passes run 2026-11-17 02:03 with gemini-3.1-pro-preview, prompt version 6c23d30a34+afbb8492d2; 160,562 input and 120,837 output tokens, about $1.77. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Daily knowledge work | Knowledge workers performing their regular daily tasks including email management, meetings, and document creation using Microsoft Office applications. | Workers at 66 large firms | p. 1 ✓ “In this paper, we present field evidence on the adoption of generative AI tools and their effects on the way knowledge workers do their jobs.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Continued working with their current technologies without access to Microsoft 365 Copilot. | Workers randomly assigned to the control group. | 3453 | p. 24 ✓ “Number of workers \| 3453 \| 3684” | p. 1 ✓ “Treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |
| T1 | T1 |  |  | Treatment (Copilot) | Access to Microsoft 365 Copilot, an integrated generative AI tool. | Workers randomly assigned to receive Copilot licenses. | 3684 | p. 24 ✓ “Number of workers \| 3453 \| 3684” | p. 1 ✓ “Treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Outlook total session time | hours | down | performance | duration | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 20 ✓ “The time spent aggregated across all Outlook sessions in a week, measured in hours.” |
| o2 | Outlook sessions | count | down | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 20 ✓ “The number of Outlook sessions in a week.” |
| o3 | Email-free work time | hours | up | behaviour |  | other | worker | measured via Microsoft 365 telemetry data | p. 20 ✓ “The total time spent during an individual’s working day in non-Outlook blocks at least 30 minutes long, measured in hours.” |
| o4 | Outlook out-of-hours session time | hours | down | behaviour |  | other | worker | measured via Microsoft 365 telemetry data | p. 20 ✓ “The subset of Outlook session time that occurred outside the individual’s working day - measured in hours.” |
| o5 | Emails read | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The number of distinct emails read within a week.” |
| o6 | Unique email threads replied to | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 20 ✓ “The number of unique email threads/conversations among emails that are received that week and replied to within 7 days.” |
| o7 | Time to reply from email delivery | hours | down | performance | duration | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The average length of time it takes to reply to an email among emails received that week and replied to within 7 days, measured in hours.” |
| o8 | Teams meeting time | hours | neutral | performance | duration | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The time spent in scheduled Teams meetings (excluding spontaneous calls) in a week.” |
| o9 | Total Teams meetings attended | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The number of Teams meetings attended in a week.” |
| o10 | Share of mtgs. attended early/late (%) | % | neutral | behaviour |  | other | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The share of scheduled Teams meetings joined either >= 5 minutes after the Teams meeting was started or left >= 5 minutes before the meeting was ended.” |
| o11 | Recurring Teams meeting time | hours | neutral | performance | duration | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The time spent in recurring meetings.” |
| o12 | Word total session time | hours | neutral | performance | duration | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 22 ✓ “The time spent in Word sessions, identified as blocks of actions with <15 minute gaps.” |
| o13 | Avg. document time to complete | hours | down | performance | duration | productivity_time | output | measured via Microsoft 365 telemetry data | p. 22 ✓ “The average time between the creation (first edit) and completion of a document, for documents completed that week and where the target worker is the primary editor.” |
| o14 | Avg. collaborative document TTC | hours | down | performance | duration | productivity_time | output | measured via Microsoft 365 telemetry data | p. 22 ✓ “The same as “avg. document time to complete” but only for documents with multiple collaborators.” |
| o15 | Avg. non-collaborative document TTC | hours | down | performance | duration | productivity_time | output | measured via Microsoft 365 telemetry data | p. 22 ✓ “The same as the “avg. document time to complete” but only for documents with no collaborators (one editor).” |
| o16 | Completed documents | count | up | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 22 ✓ “The number of documents completed in a week where the target worker is the primary editor.” |
| o17 | Completed collaborative documents | count | up | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 22 ✓ “The same as “completed documents” but only for documents with multiple collaborators.” |
| o18 | Total out-of-hours session time | hours | down | behaviour |  | other | worker | measured via Microsoft 365 telemetry data | p. 22 ✓ “The sum of Outlook, Teams, and Word out-of-hours session time, representing a maximum of the out-of-hours activity on these apps.” |
| o19 | Total emails in email threads replied to | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The total number of emails in the threads/conversations among emails that are received that week and replied to within 7 days.” |
| o20 | Average email read duration (s) | seconds | down | performance | duration | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The average time spent interacting with (reading) an email, measured in seconds.” |
| o21 | Total recurring meetings | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The number of Teams meetings that were marked recurring attended in a week.” |
| o22 | Big, short meetings | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “Teams meetings of length less than 1 hour with over 8 people.” |
| o23 | Big, long meetings | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “Teams meetings of length 1 hour or more with over 8 people.” |
| o24 | Small, short meetings | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “Teams meetings of length less than 1 hour with 8 or fewer people.” |
| o25 | Small, long meetings | count | neutral | performance | output_count | productivity_time | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “Teams meetings of length 1 hour or more with 8 or fewer people.” |
| o26 | Teams out-of-hours meeting time | hours | down | behaviour |  | other | worker | measured via Microsoft 365 telemetry data | p. 21 ✓ “The subset of Teams meeting time that occurred outside the individual’s working day” |
| o27 | Word out-of-hours session time | hours | down | behaviour |  | other | worker | measured via Microsoft 365 telemetry data | p. 22 ✓ “The subset of Word session time that occurred outside the individual’s working day” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_o1_t2_ols | T1 | T1 vs C | o1 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2, Figure 2 | In t1, t versus c on o1, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o1_t2_iv | T1 | T1 vs C | o1 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o1, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o2_t2_ols | T1 | T1 vs C | o2 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o2, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o2_t2_iv | T1 | T1 vs C | o2 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o2, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o3_t2_ols | T1 | T1 vs C | o3 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o3, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o3_t2_iv | T1 | T1 vs C | o3 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o3, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o4_t2_ols | T1 | T1 vs C | o4 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o4, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o4_t2_iv | T1 | T1 vs C | o4 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o4, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o5_t2_ols | T1 | T1 vs C | o5 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o5, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o5_t2_iv | T1 | T1 vs C | o5 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o5, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o6_t2_ols | T1 | T1 vs C | o6 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o6, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o6_t2_iv | T1 | T1 vs C | o6 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o6, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o7_t2_ols | T1 | T1 vs C | o7 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o7, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o7_t2_iv | T1 | T1 vs C | o7 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o7, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o8_t2_ols | T1 | T1 vs C | o8 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2, Figure 2 | In t1, t versus c on o8, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o8_t2_iv | T1 | T1 vs C | o8 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o8, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o9_t2_ols | T1 | T1 vs C | o9 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o9, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o9_t2_iv | T1 | T1 vs C | o9 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o9, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o10_t2_ols | T1 | T1 vs C | o10 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o10, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o10_t2_iv | T1 | T1 vs C | o10 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o10, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o11_t2_ols | T1 | T1 vs C | o11 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o11, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o11_t2_iv | T1 | T1 vs C | o11 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o11, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o12_t2_ols | T1 | T1 vs C | o12 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2, Figure 2 | In t1, t versus c on o12, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o12_t2_iv | T1 | T1 vs C | o12 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o12, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o13_t2_ols | T1 | T1 vs C | o13 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o13, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o13_t2_iv | T1 | T1 vs C | o13 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o13, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o14_t2_ols | T1 | T1 vs C | o14 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o14, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o14_t2_iv | T1 | T1 vs C | o14 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o14, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o15_t2_ols | T1 | T1 vs C | o15 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o15, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o15_t2_iv | T1 | T1 vs C | o15 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o15, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o16_t2_ols | T1 | T1 vs C | o16 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o16, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o16_t2_iv | T1 | T1 vs C | o16 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o16, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o17_t2_ols | T1 | T1 vs C | o17 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o17, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o17_t2_iv | T1 | T1 vs C | o17 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o17, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o18_t2_ols | T1 | T1 vs C | o18 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 2 | In t1, t versus c on o18, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o18_t2_iv | T1 | T1 vs C | o18 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table 2 | In t1, t versus c on o18, for Full sample, at Months 4-6 | p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” |
| e_o1_t3_dir | T1 | T1 vs C | o1 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 3 | In t1, t versus c on o1, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o1_t3_team | T1 | T1 vs C | o1 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 3 | In t1, t versus c on o1, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o1_t3_int | T1 | T1 vs C | o1 | Full sample | Months 4-6 | interaction | itt | Table 3 | In t1, t versus c on o1, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o2_t3_dir | T1 | T1 vs C | o2 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 3 | In t1, t versus c on o2, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o2_t3_team | T1 | T1 vs C | o2 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 3 | In t1, t versus c on o2, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o2_t3_int | T1 | T1 vs C | o2 | Full sample | Months 4-6 | interaction | itt | Table 3 | In t1, t versus c on o2, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o3_t3_dir | T1 | T1 vs C | o3 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 3 | In t1, t versus c on o3, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o3_t3_team | T1 | T1 vs C | o3 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table 3 | In t1, t versus c on o3, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o3_t3_int | T1 | T1 vs C | o3 | Full sample | Months 4-6 | interaction | itt | Table 3 | In t1, t versus c on o3, for Full sample, at Months 4-6 | p. 14 ✓ “The third column of Table 3 shows the triply interacted effects ofZ i,Z Close, and1{τ f t ≥0” |
| e_o19_td2_ols | T1 | T1 vs C | o19 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o19, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o19_td2_iv | T1 | T1 vs C | o19 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o19, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o20_td2_ols | T1 | T1 vs C | o20 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o20, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o20_td2_iv | T1 | T1 vs C | o20 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o20, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o21_td2_ols | T1 | T1 vs C | o21 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o21, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o21_td2_iv | T1 | T1 vs C | o21 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o21, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o22_td2_ols | T1 | T1 vs C | o22 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o22, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o22_td2_iv | T1 | T1 vs C | o22 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o22, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o23_td2_ols | T1 | T1 vs C | o23 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o23, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o23_td2_iv | T1 | T1 vs C | o23 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o23, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o24_td2_ols | T1 | T1 vs C | o24 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o24, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o24_td2_iv | T1 | T1 vs C | o24 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o24, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o25_td2_ols | T1 | T1 vs C | o25 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o25, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o25_td2_iv | T1 | T1 vs C | o25 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o25, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o26_td2_ols | T1 | T1 vs C | o26 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o26, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o26_td2_iv | T1 | T1 vs C | o26 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o26, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o27_td2_ols | T1 | T1 vs C | o27 | Full sample | Months 4-6 | ai_vs_no_ai | itt | Table D.2 | In t1, t versus c on o27, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| e_o27_td2_iv | T1 | T1 vs C | o27 | Full sample | Months 4-6 | ai_vs_no_ai | tot | Table D.2 | In t1, t versus c on o27, for Full sample, at Months 4-6 | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |

## b. The exhibits as printed

### Table 1 (p. 6) — Predicting Adoption

Cells found on the page: 60/60 (table_cells).

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Constant |  |  |  |  |  | 0.282 | 0.279 | 0.142 | 0.116 |
| Constant (SE) |  |  |  |  |  | (0.011) | (0.012) | (0.020) | (0.022) |
| Emails read (thousands) | -0.207 | -0.203 |  | -0.183 |  | -0.198 |  |  | -0.191 |
| Emails read (thousands) (SE) | (0.060) | (0.060) |  | (0.066) |  | (0.063) |  |  | (0.065) |
| Unique email threads replied to (thousands) | -0.853 | -0.862 |  | -0.572 |  | -0.572 |  |  | -0.492 |
| Unique email threads replied to (thousands) (SE) | (0.559) | (0.559) |  | (0.588) |  | (0.567) |  |  | (0.578) |
| Teams meeting time (hours) | 0.012 | 0.012 |  | 0.011 |  | 0.011 |  |  | 0.011 |
| Teams meeting time (hours) (SE) | (0.003) | (0.003) |  | (0.003) |  | (0.003) |  |  | (0.003) |
| Total Teams meetings attended | 0.007 | 0.007 |  | 0.002 |  | 0.002 |  |  | 0.002 |
| Total Teams meetings attended (SE) | (0.002) | (0.002) |  | (0.002) |  | (0.002) |  |  | (0.002) |
| Word total session time (hours) | 0.017 | 0.017 |  | 0.010 |  | 0.011 |  |  | 0.011 |
| Word total session time (hours) (SE) | (0.005) | (0.005) |  | (0.005) |  | (0.005) |  |  | (0.005) |
| Others' documents read/edited before completion | 0.038 | 0.037 |  | 0.031 |  | 0.030 |  |  | 0.031 |
| Others' documents read/edited before completion (SE) | (0.013) | (0.013) |  | (0.013) |  | (0.013) |  |  | (0.013) |
| Number of email recipients (tens) | -0.002 | -0.002 |  | -0.006 |  | -0.005 |  |  | -0.006 |
| Number of email recipients (tens) (SE) | (0.004) | (0.004) |  | (0.004) |  | (0.004) |  |  | (0.004) |
| Number of unique people met 1-1 (total, tens) | 0.003 | 0.003 |  | 0.003 |  | 0.003 |  |  | 0.002 |
| Number of unique people met 1-1 (total, tens) (SE) | (0.005) | (0.005) |  | (0.005) |  | (0.005) |  |  | (0.005) |
| Share of coworkers with Copilot license |  | 0.013 |  | 0.054 |  | 0.051 |  |  | 0.051 |
| Share of coworkers with Copilot license (SE) |  | (0.023) |  | (0.023) |  | (0.024) |  |  | (0.023) |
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
|  | Control | Treated | p-value |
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
|  | Control | Treated | p-value |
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
| Others' documents read/edited before completion | 0.41 | 0.39 | 0.43 |
| Number of email recipients (tens) | 4.09 | 4.49 | 0.027 |
| Number of unique people met 1-1 (total, tens) | 13.90 | 14.15 | 0.43 |
| Number of workers | 3453 | 3684 | — |

*Notes:* Note: This table shows average pre-period mean weekly outcomes for control and treatment group workers. Few significant differences were found from a t-test on individual workers' pre-period means. All time metrics in hours. A worker is a primary editor if they make the most edits on a document. Time to complete (TTC) and completed document counts are calculated only for documents where the target worker is the primary editor.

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

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Firm average emails read (thousands) |  |  | -0.532 | -0.377 |  |  |  |  | -0.573 |
| Firm average emails read (thousands) (SE) |  |  | (0.177) | (0.210) |  |  |  |  | (0.251) |
| Firm average unique email threads replied to (thousands) |  |  | 3.67 | 4.38 |  |  |  |  | 8.33 |
| Firm average unique email threads replied to (thousands) (SE) |  |  | (1.63) | (1.82) |  |  |  |  | (2.31) |
| Firm average Teams meeting time (hours) |  |  | 0.021 | 0.006 |  |  |  |  | 0.005 |
| Firm average Teams meeting time (hours) (SE) |  |  | (0.007) | (0.008) |  |  |  |  | (0.010) |
| Firm average total Teams meetings attended |  |  | 0.011 | 0.013 |  |  |  |  | 0.008 |
| Firm average total Teams meetings attended (SE) |  |  | (0.004) | (0.004) |  |  |  |  | (0.005) |
| Firm average Word total session time (hours) |  |  | 0.042 | 0.041 |  |  |  |  | 0.042 |
| Firm average Word total session time (hours) (SE) |  |  | (0.011) | (0.012) |  |  |  |  | (0.016) |
| Firm average others' documents read/edited before completion |  |  | 0.040 | 0.001 |  |  |  |  | -0.036 |
| Firm average others' documents read/edited before completion (SE) |  |  | (0.032) | (0.035) |  |  |  |  | (0.043) |
| Firm average number of email recipients (tens) |  |  | 0.090 | 0.098 |  |  |  |  | 0.113 |
| Firm average number of email recipients (tens) (SE) |  |  | (0.023) | (0.025) |  |  |  |  | (0.031) |
| Firm average number of unique people met 1-1 (total, tens) |  |  | -0.007 | -0.015 |  |  |  |  | -0.011 |
| Firm average number of unique people met 1-1 (total, tens) (SE) |  |  | (0.015) | (0.017) |  |  |  |  | (0.020) |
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
| Other controls | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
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

| Metric | Outlook Copilot | Teams Copilot | Word Copilot | Other Copilot |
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

**Panel Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**

**Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**
|  | Elastic Net ATE (β1) | Elastic Net HET (β2) | Neural Network ATE (β1) | Neural Network HET (β2) |
|---|---|---|---|---|
| Outlook total session time | -1.364 | 0.282 | -1.339 | 0.043 |
| Outlook total session time (CI) | (-1.884, -0.846) | (-0.518, 1.110) | (-1.858, -0.821) | (-0.136, 0.229) |
| Outlook total session time (p-value) | [0.000] | [0.440] | [0.000] | [0.626] |

**Panel Group-Average Treatment Effects by Proxy CATEs**

**Group-Average Treatment Effects by Proxy CATEs**
|  | Elastic Net 20% Most | Elastic Net 20% Least | Elastic Net Difference | Nnet 20% Most (G 5) | Nnet 20% Least (G1) | Nnet Difference |
|---|---|---|---|---|---|---|
| Outlook total session time | -1.649 | -1.177 | 0.532 | -1.467 | -1.029 | 0.466 |
| Outlook total session time (CI) | (-3.090, -0.251) | (-2.24, -0.139) | (-1.187, 2.255) | (-2.741, -0.213) | (-2.165, 0.106) | (-1.279, 2.197) |
| Outlook total session time (p-value) | [0.021] | [0.027] | [0.551] | [0.022] | [0.075] | [0.505] |

*Notes:* Note: These tables show estimates of heterogeneous effects of Copilot on Outlook total session time using predictive learners from Chernozhukov et al. (2025). Elastic net and neural net methods were used to create proxy treatment effect estimates conditional on pre-period behaviors from Table 1. The first panel shows estimates of the best linear predictor of the true conditional average treatment effects (CATEs) by the proxy estimates. The second panel shows estimates of the true CATEs, grouping workers by quintile of their proxy estimate. All statistics shown are median estimates among 30 sample splits.

### Table D.5 (p. 32) — Effects of Copilot - Split by Coworkers with Copilot

Cells found on the page: 60/60 (table_cells).

| Outcome | Pre-period mean Below | Pre-period mean Above | OLS (SE) Below | OLS (SE) ∆(Above) | IV (SE) Below | IV (SE) ∆(Above) | n Below | n Above |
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

Note: These plots show coefficients from event-study versions of the regressions defined in Equations (1) and (2). For the ITT estimates, we estimate event month-specific treatment effects, βτ using Yit = αi + δmt + γf,τf t + P k≠−1 βτ Zi · 1{τ f t =k}+ ϵit. To extend the IV to a multi-period event study, we interact Di with event month and instrument with interactions of Zi and event month. While outcomes are measured on a weekly basis, time-varying effects are at a monthly frequency to reduce noise. Vertical lines show 95% confidence intervals based on individual-clustered errors. Horizontal dashed lines give the average estimated effect from Table 2. These plots show treatment effects by event time, which pools calendar months across firms in our staggered adoption setting.

### Figure A.1 (p. 19) — Participating Firms

Note: Figure (a) shows the number of participating firms in each industry. Figure (b) shows the number of firms active in the experiment over time.

### Figure B.1 (p. 25) — Distribution of share of coworkers with Copilot

Note: This figure shows the distribution of the share of each worker's coworkers who were in the experiment and received Copilot, averaged across post-period months 4-6. 70% of workers had on average (across weeks) less than 1 experimental coworker with Copilot, and the median worker had no experimental coworkers with Copilot. The average worker has 7 coworkers.

### Figure D.1 (p. 33) — Event Study Plots for the Effect of Copilot on Other Outcomes

Note: These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.2 (p. 34) — Event Study Plots for the Effect of Copilot on Other Outcomes - Continued

Note: These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.3 (p. 35) — Event Study Plots for the Effect of Copilot on Table D.2 Outcomes

Note: These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on worker-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table D.2. We include the coefficients for event months 0-2 for context.

### Numbers stated in the text

- p. 1 ✓ “Between September 2023 and October 2024, Microsoft partnered with 66 large firms to run a cross-industry field experiment to measure how access to an integrated generative AI tool, Microsoft 365 Copilot (hereafter, Copilot), changed work patterns.” — timing and sample size of firms
- p. 1 ✓ “Each firm recruited at least 100 workers for random assignment to treatment and control groups.” — minimum workers recruited per firm
- p. 2 ✓ “Over 90% of the workers assigned to receive Copilot used it at least once in the 6 month period after treatment.” — usage rate of Copilot
- p. 2 ✓ “To provide evidence on the effects of AI use when workers were already familiar with the tool, our main analysis focuses on outcomes at least 12 weeks after treatment assignment, where weekly average use stabilized at just under 40% of treated workers.” — analysis timeframe and stable usage rate
- p. 2 ✓ “Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours per week, a 12% reduction relative to the pre-period mean.” — reduction in Outlook time
- p. 2 ✓ “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” — LATE reduction in Outlook time
- p. 2 ✓ “Copilot users also consolidated when they worked on email, opening up 1.5 hours each week of extended work time without Outlook activity.” — extended work time without Outlook
- p. 2 ✓ “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” — reduction in outside regular hours time
- p. 3 ✓ “In fall 2023, Microsoft offered select large firms the option to purchase exactly 300 Copilot licenses.” — number of Copilot licenses offered
- p. 3 ✓ “Within this group, Microsoft’s marketing team recruited firms to join the study with the understanding that they would allocate at least 50 of these 300 licenses to the experiment and recruit at least twice as many participating workers.” — experiment license allocation rule
- p. 4 ✓ “Appendix A includes more details on the 7,137 participating workers (3,684 treated) across 66 firms.” — sample size of participating workers and firms
- p. 4 ✓ “The median treated worker used Copilot in 39% of the weeks they had access to it during the study (33% of the weeks in months 4-6).” — median weekly usage rate
- p. 4 ✓ “Figure 1a shows the distribution of individual usage rates over months 4-6; 5% of treated workers used Copilot every week, while 20% never used it at all.” — distribution of usage rates
- p. 4 ✓ “As shown in Figure 1c, overall usage peaked at 55% of treated workers in the first weeks of the study as workers explored the new tool and, at some firms, participated in introductory training sessions.” — peak overall usage rate
- p. 4 ✓ “For example, 80% of workers who used Copilot in Outlook in months 4-6 also used Copilot in Teams at least once in the same period.” — cross-application usage
- p. 4 ✓ “As shown in Figure 1d, usage rates varied widely and consistently across firms, with average usage rates among treated workers as low as 6.3% per week at one firm over the final 3 months of the study and as high as 70% at another.” — firm-level variation in usage
- p. 4 ✓ “In telecommunications and technology firms, 45% of treated workers used Copilot each week, but only 25% did at construction and manufacturing firms (see Figure 1b).” — usage rates by industry
- p. 6 ✓ “As shown in the first column of Table 1, individual pre-experiment activity in Outlook, Teams, and Word explains only 9.2% of the variation in Copilot adoption for all treated workers in months 4-6.” — explanatory power of pre-experiment activity
- p. 6 ✓ “They explain 8.7% of the variation in adoption alone, with explanatory power loading on similar behaviors, and 12% with the individual-level 6The .013 coefficient” — explanatory power of firm-level averages
- p. 7 ✓ “Combining the two sets of predictors explains 21% of the variation in adoption rates (Column 6).” — explanatory power of combined predictors
- p. 7 ✓ “As suggested by Figure 1, industry fixed effects (Column 7) explain only 2.9% of the variation, far less than firm fixed effects.” — explanatory power of industry fixed effects
- p. 7 ✓ “Industry fixed effects and indicators for the month each firm entered the study explains 8% of the variation (Column 8).” — explanatory power of industry and start month
- p. 7 ✓ “Together, these factors explain 15% of the variation in Copilot use, still less than firm fixed effects alone.” — explanatory power of all observable characteristics
- p. 8 ✓ “In the pre-period, the average worker spent 11.7 hours per week reading and responding to emails.” — sample baseline
- p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” — effect
- p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%), while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” — effect
- p. 8 ✓ “The ITT results rule out effect sizes outside of the interval between -0.01 and 0.21 hours for Teams meetings relative to a mean of 5.22 hours per week.” — effect
- p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week, an 8.6% increase from a small pre-period mean, but this effect just misses statistical significance using the sharpened q-values.” — effect
- p. 10 ✓ “Across applications, the last row of the table shows workers spent a quarter of an hour less per week working outside of their modal work hours, a 9% reduction, with somewhat larger time savings in after-hours email work.” — effect
- p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE are only modestly different than the full average treatment effects in Table 2 (-1.65 and -1.18 hours for the most and least affected workers) and we cannot reject that treatment effects for these two groups are equal.” — effect
- p. 10 ✓ “In addition to consolidating their email work into fewer sessions per week, we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2) 13 with no increase in their time spent per email (in Appendix Table D.2 we rule out increases larger than 1.2” — effect
- p. 10 ✓ “Table 2 shows no significant changes in the number of unique threads replied to or in the time from delivery to reply (we can rule out effect sizes greater than 3.4% of the mean in the ITT estimates for email threads and greater than 4.1% of the mean for reductions in time to reply to emails), suggesting that workers were not ignoring their inboxes or missing emails that required a reply.” — effect
- p. 12 ✓ “Regular Word users with Copilot completed their documents more quickly, consistent with Noy and Zhang (2023), but the ITT point estimate is a savings of only 2% of the pre-period mean, and we cannot rule out that document time to complete increased by as much as 7%.” — effect
- p. 12 ✓ “Time to complete fell the most for collaborative documents (over 2 days, or a 17% reduction), however even these effects are not statistically significant using the sharpened q-values.” — effect
- p. 12 ✓ “As shown in Appendix Figure B.1, 30% of studied workers have at least one treated coworker during the post-period.” — sample
- p. 14 ✓ “The point estimates suggest some modest benefits to gaining access to the new tool along with colleagues, treated workers with treated colleagues save 50% more time on email, but again these effects are imprecisely estimated and, with the sharpened q values, we cannot rule out zero differences in effect.” — effect
- p. 18 ✓ “Participating firms were told that they would need to allocate at least 50 of their 300 Copilot licenses at random and would need to recruit at least twice as many workers to join the experiment in order to populate treatment and control groups.” — sample/arm
- p. 18 ✓ “One firm had more than 500 workers participate in the study (that is, nearly all their initial package of licenses were allocated through the study), while another defied the suggested minimum and had only 68 workers participate.” — sample
- p. 18 ✓ “Across firms, the average number of treated workers was 55.8, with a standard deviation of 33.1.” — sample
- p. 18 ✓ “We collected data on the workers at each firm for a maximum of 24 weeks after licenses were allocated.” — study design/sample
- p. 18 ✓ “24 weeks is also the modal length of the post period across firms.” — study design
- p. 18 ✓ “Five firms have shorter treatment periods because they chose to withdraw from the study before 24 weeks.” — sample
- p. 19 ✓ “The vast majority of workers in our sample used Outlook regularly (6,485 out of 7,137) in the pre-period months, and we suspect we are capturing a large share of work-related email activity.” — sample baseline
- p. 19 ✓ “Our baseline sample for email outcomes includes 6,441 workers for whom we observed email sessions in the experiment period and any pre-period Outlook use.” — sample
- p. 19 ✓ “Our main Word sample includes 2,525 workers who meet these criteria.” — sample
- p. 20 ✓ “In the case of meetings, workers with near-zero pre-period use of Teams are concentrated in 10 firms, all of whom report primarily using non-Microsoft applications for video meetings.” — sample baseline
- p. 20 ✓ “Our main Teams sample includes 6,170 workers in the remaining firms.” — sample
- p. 22 ✓ “Twenty-five of the sixty-six participating firms provided departments and/or job titles for the recruited workers.” — sample
- p. 22 ✓ “Combinations without majority agreement (accounting for 1% of workers with classifiable information) were left unclassified, resulting in a total of 2,073 workers we can categorize into major groups.” — sample
- p. 23 ✓ “If an individual has more than 15 coworkers, we take only the 15 with the highest interaction score.” — network construction

## c. The estimates mapped to the estimands

### e_o1_t2_ols — In t1, t versus c on o1, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o1_t2_ols | main | Table 2, col OLS (SE), row Outlook total session time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 11.65 | 6.81 |  |  |  | 250145 | -1.37** | -1.37 | difference_in_differences | hours | 0.13 |  |  | ** |  | individual | p. 9 ✓ “\| Outlook total session time \| 11.65 \| -1.37** \| -2.03** \| 6441 \| 250145 \|” | p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” |

*Why est_e_o1_t2_ols is the main estimate:* Primary ITT specification explicitly highlighted as the main finding in the text.

### e_o1_t2_iv — In t1, t versus c on o1, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o1_t2_iv | supporting | Table 2, col IV (SE), row Outlook total session time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 11.65 | 6.81 |  |  |  | 250145 | -2.03** | -2.03 | difference_in_differences | hours | 0.19 |  |  | ** |  | individual | p. 9 ✓ “\| Outlook total session time \| 11.65 \| -1.37** \| -2.03** \| 6441 \| 250145 \|” | p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” |

### e_o2_t2_ols — In t1, t versus c on o2, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o2_t2_ols | main | Table 2, col OLS (SE), row Outlook sessions | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 31.67 | 11.08 |  |  |  | 250145 | -3.56** | -3.56 | difference_in_differences | count | 0.3 |  |  | ** |  | individual | p. 9 ✓ “\| Outlook sessions \| 31.67 \| -3.56** \| -5.30** \| 6441 \| 250145 \|” | p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%)” |

*Why est_e_o2_t2_ols is the main estimate:* Primary ITT specification for this outcome.

### e_o2_t2_iv — In t1, t versus c on o2, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o2_t2_iv | supporting | Table 2, col IV (SE), row Outlook sessions | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 31.67 | 11.08 |  |  |  | 250145 | -5.30** | -5.3 | difference_in_differences | count | 0.44 |  |  | ** |  | individual | p. 9 ✓ “\| Outlook sessions \| 31.67 \| -3.56** \| -5.30** \| 6441 \| 250145 \|” | p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%)” |

### e_o3_t2_ols — In t1, t versus c on o3, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o3_t2_ols | main | Table 2, col OLS (SE), row Email-free work time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 26.18 | 6.77 |  |  |  | 250145 | 1.48** | 1.48 | difference_in_differences | hours | 0.14 |  |  | ** |  | individual | p. 9 ✓ “\| Email-free work time \| 26.18 \| 1.48** \| 2.20** \| 6441 \| 250145 \|” | p. 8 ✓ “while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” |

*Why est_e_o3_t2_ols is the main estimate:* Primary ITT specification for email-free work time.

### e_o3_t2_iv — In t1, t versus c on o3, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o3_t2_iv | supporting | Table 2, col IV (SE), row Email-free work time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 26.18 | 6.77 |  |  |  | 250145 | 2.20** | 2.2 | difference_in_differences | hours | 0.21 |  |  | ** |  | individual | p. 9 ✓ “\| Email-free work time \| 26.18 \| 1.48** \| 2.20** \| 6441 \| 250145 \|” | p. 8 ✓ “while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” |

### e_o4_t2_ols — In t1, t versus c on o4, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o4_t2_ols | main | Table 2, col OLS (SE), row Outlook out-of-hours session time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 2.19 | 1.84 |  |  |  | 250145 | -0.33** | -0.33 | difference_in_differences | hours | 0.038 |  |  | ** |  | individual | p. 9 ✓ “\| Outlook out-of-hours session time \| 2.19 \| -0.33** \| -0.49** \| 6441 \| 250145 \|” |  |

*Why est_e_o4_t2_ols is the main estimate:* Primary ITT specification.

### e_o4_t2_iv — In t1, t versus c on o4, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o4_t2_iv | supporting | Table 2, col IV (SE), row Outlook out-of-hours session time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 2.19 | 1.84 |  |  |  | 250145 | -0.49** | -0.49 | difference_in_differences | hours | 0.057 |  |  | ** |  | individual | p. 9 ✓ “\| Outlook out-of-hours session time \| 2.19 \| -0.33** \| -0.49** \| 6441 \| 250145 \|” |  |

### e_o5_t2_ols — In t1, t versus c on o5, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o5_t2_ols | main | Table 2, col OLS (SE), row Emails read | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 160.83 | 117.74 |  |  |  | 223702 | -6.69** | -6.69 | difference_in_differences | count | 1.62 |  |  | ** |  | individual | p. 9 ✓ “\| Emails read \| 160.83 \| -6.69** \| -10.02** \| 6387 \| 223702 \|” | p. 10 ✓ “In addition to consolidating their email work into fewer sessions per week, we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2)” |

*Why est_e_o5_t2_ols is the main estimate:* Primary ITT specification.

### e_o5_t2_iv — In t1, t versus c on o5, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o5_t2_iv | supporting | Table 2, col IV (SE), row Emails read | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 160.83 | 117.74 |  |  |  | 223702 | -10.02** | -10.02 | difference_in_differences | count | 2.43 |  |  | ** |  | individual | p. 9 ✓ “\| Emails read \| 160.83 \| -6.69** \| -10.02** \| 6387 \| 223702 \|” | p. 10 ✓ “In addition to consolidating their email work into fewer sessions per week, we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2)” |

### e_o6_t2_ols — In t1, t versus c on o6, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o6_t2_ols | main | Table 2, col OLS (SE), row Unique email threads replied to | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 14.51 | 14.17 |  |  |  | 267887 | -0.16 | -0.16 | difference_in_differences | count | 0.17 |  |  |  |  | individual | p. 9 ✓ “\| Unique email threads replied to \| 14.51 \| -0.16 \| -0.24 \| 6441 \| 267887 \|” | p. 10 ✓ “Table 2 shows no significant changes in the number of unique threads replied to or in the time from delivery to reply (we can rule out effect sizes greater than 3.4% of the mean in the ITT estimates for email threads and greater than 4.1% of the mean for reductions in time to reply to emails)” |

*Why est_e_o6_t2_ols is the main estimate:* Primary ITT specification.

### e_o6_t2_iv — In t1, t versus c on o6, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o6_t2_iv | supporting | Table 2, col IV (SE), row Unique email threads replied to | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 14.51 | 14.17 |  |  |  | 267887 | -0.24 | -0.24 | difference_in_differences | count | 0.25 |  |  |  |  | individual | p. 9 ✓ “\| Unique email threads replied to \| 14.51 \| -0.16 \| -0.24 \| 6441 \| 267887 \|” |  |

### e_o7_t2_ols — In t1, t versus c on o7, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o7_t2_ols | main | Table 2, col OLS (SE), row Time to reply from email delivery | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 16.55 | 5.34 |  |  |  | 235121 | -0.33 | -0.33 | difference_in_differences | hours | 0.17 |  |  |  |  | individual | p. 9 ✓ “\| Time to reply from email delivery \| 16.55 \| -0.33 \| -0.47 \| 6432 \| 235121 \|” | p. 10 ✓ “Table 2 shows no significant changes in the number of unique threads replied to or in the time from delivery to reply (we can rule out effect sizes greater than 3.4% of the mean in the ITT estimates for email threads and greater than 4.1% of the mean for reductions in time to reply to emails)” |

*Why est_e_o7_t2_ols is the main estimate:* Primary ITT specification.

### e_o7_t2_iv — In t1, t versus c on o7, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o7_t2_iv | supporting | Table 2, col IV (SE), row Time to reply from email delivery | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 16.55 | 5.34 |  |  |  | 235121 | -0.47 | -0.47 | difference_in_differences | hours | 0.24 |  |  |  |  | individual | p. 9 ✓ “\| Time to reply from email delivery \| 16.55 \| -0.33 \| -0.47 \| 6432 \| 235121 \|” |  |

### e_o8_t2_ols — In t1, t versus c on o8, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o8_t2_ols | main | Table 2, col OLS (SE), row Teams meeting time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 5.22 | 3.65 |  |  |  | 155003 | 0.10 | 0.1 | difference_in_differences | hours | 0.054 |  |  |  |  | individual | p. 9 ✓ “\| Teams meeting time \| 5.22 \| 0.10 \| 0.14 \| 6170 \| 155003 \|” | p. 8 ✓ “The ITT results rule out effect sizes outside of the interval between -0.01 and 0.21 hours for Teams meetings relative to a mean of 5.22 hours per week.” |

*Why est_e_o8_t2_ols is the main estimate:* Primary ITT specification.

### e_o8_t2_iv — In t1, t versus c on o8, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o8_t2_iv | supporting | Table 2, col IV (SE), row Teams meeting time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 5.22 | 3.65 |  |  |  | 155003 | 0.14 | 0.14 | difference_in_differences | hours | 0.076 |  |  |  |  | individual | p. 9 ✓ “Teams meeting time 5.22 0.10 0.14 6170 155003” |  |

### e_o9_t2_ols — In t1, t versus c on o9, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o9_t2_ols | main | Table 2, col OLS (SE), row Total Teams meetings attended | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 9.93 | 6.93 |  |  |  | 253723 | 0.24 | 0.24 | difference_in_differences | count | 0.11 |  |  |  |  | individual | p. 9 ✓ “\| Total Teams meetings attended \| 9.93 \| 0.24 \| 0.34 \| 6170 \| 253723 \|” |  |

*Why est_e_o9_t2_ols is the main estimate:* Primary ITT specification.

### e_o9_t2_iv — In t1, t versus c on o9, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o9_t2_iv | supporting | Table 2, col IV (SE), row Total Teams meetings attended | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 9.93 | 6.93 |  |  |  | 253723 | 0.34 | 0.34 | difference_in_differences | count | 0.15 |  |  |  |  | individual | p. 9 ✓ “\| Total Teams meetings attended \| 9.93 \| 0.24 \| 0.34 \| 6170 \| 253723 \|” |  |

### e_o10_t2_ols — In t1, t versus c on o10, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o10_t2_ols | main | Table 2, col OLS (SE), row Share of mtgs. attended early/late (%) | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 30.65 | 11.94 |  |  |  | 128660 | 0.019 | 0.019 | difference_in_differences | percentage points | 0.27 |  |  |  |  | individual | p. 9 ✓ “\| Share of mtgs. attended early/late (%) \| 30.65 \| 0.019 \| 0.026 \| 6086 \| 128660 \|” |  |

*Why est_e_o10_t2_ols is the main estimate:* Primary ITT specification.

### e_o10_t2_iv — In t1, t versus c on o10, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o10_t2_iv | supporting | Table 2, col IV (SE), row Share of mtgs. attended early/late (%) | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 30.65 | 11.94 |  |  |  | 128660 | 0.026 | 0.026 | difference_in_differences | percentage points | 0.37 |  |  |  |  | individual | p. 9 ✓ “\| Share of mtgs. attended early/late (%) \| 30.65 \| 0.019 \| 0.026 \| 6086 \| 128660 \|” |  |

### e_o11_t2_ols — In t1, t versus c on o11, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o11_t2_ols | main | Table 2, col OLS (SE), row Recurring Teams meeting time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 2.32 | 1.93 |  |  |  | 202314 | 0.037 | 0.037 | difference_in_differences | hours | 0.029 |  |  |  |  | individual | p. 9 ✓ “\| Recurring Teams meeting time \| 2.32 \| 0.037 \| 0.052 \| 6170 \| 202314 \|” |  |

*Why est_e_o11_t2_ols is the main estimate:* Primary ITT specification.

### e_o11_t2_iv — In t1, t versus c on o11, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o11_t2_iv | supporting | Table 2, col IV (SE), row Recurring Teams meeting time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 2.32 | 1.93 |  |  |  | 202314 | 0.052 | 0.052 | difference_in_differences | hours | 0.041 |  |  |  |  | individual | p. 9 ✓ “\| Recurring Teams meeting time \| 2.32 \| 0.037 \| 0.052 \| 6170 \| 202314 \|” |  |

### e_o12_t2_ols — In t1, t versus c on o12, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o12_t2_ols | main | Table 2, col OLS (SE), row Word total session time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 1.63 | 1.58 |  |  |  | 104913 | 0.14 | 0.14 | difference_in_differences | hours | 0.065 |  |  |  |  | individual | p. 9 ✓ “\| Word total session time \| 1.63 \| 0.14 \| 0.19 \| 2525 \| 104913 \|” | p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week, an 8.6% increase from a small pre-period mean, but this effect just misses statistical significance using the sharpened q-values.” |

*Why est_e_o12_t2_ols is the main estimate:* Primary ITT specification.

### e_o12_t2_iv — In t1, t versus c on o12, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o12_t2_iv | supporting | Table 2, col IV (SE), row Word total session time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 1.63 | 1.58 |  |  |  | 104913 | 0.19 | 0.19 | difference_in_differences | hours | 0.089 |  |  |  |  | individual | p. 9 ✓ “\| Word total session time \| 1.63 \| 0.14 \| 0.19 \| 2525 \| 104913 \|” | p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week, an 8.6% increase from a small pre-period mean, but this effect just misses statistical significance using the sharpened q-values.” |

### e_o13_t2_ols — In t1, t versus c on o13, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o13_t2_ols | main | Table 2, col OLS (SE), row Avg. document time to complete | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 186.54 | 94.2 |  |  |  | 29683 | -3.98 | -3.98 | difference_in_differences | hours | 8.96 |  |  |  |  | individual | p. 9 ✓ “\| Avg. document time to complete \| 186.54 \| -3.98 \| -5.27 \| 2521 \| 29683 \|” | p. 12 ✓ “Regular Word users with Copilot completed their documents more quickly, consistent with Noy and Zhang (2023), but the ITT point estimate is a savings of only 2% of the pre-period mean, and we cannot rule out that document time to complete increased by as much as 7%.” |

*Why est_e_o13_t2_ols is the main estimate:* Primary ITT specification.

### e_o13_t2_iv — In t1, t versus c on o13, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o13_t2_iv | supporting | Table 2, col IV (SE), row Avg. document time to complete | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 186.54 | 94.2 |  |  |  | 29683 | -5.27 | -5.27 | difference_in_differences | hours | 11.86 |  |  |  |  | individual | p. 9 ✓ “\| Avg. document time to complete \| 186.54 \| -3.98 \| -5.27 \| 2521 \| 29683 \|” |  |

### e_o14_t2_ols — In t1, t versus c on o14, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o14_t2_ols | main | Table 2, col OLS (SE), row Avg. collaborative document TTC | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 287.85 | 127.78 |  |  |  | 8700 | -48.03 | -48.03 | difference_in_differences | hours | 21.5 |  |  |  |  | individual | p. 9 ✓ “\| Avg. collaborative document TTC \| 287.85 \| -48.03 \| -60.56 \| 1763 \| 8700 \|” | p. 12 ✓ “Time to complete fell the most for collaborative documents (over 2 days, or a 17% reduction), however even these effects are not statistically significant using the sharpened q-values.” |

*Why est_e_o14_t2_ols is the main estimate:* Primary ITT specification.

### e_o14_t2_iv — In t1, t versus c on o14, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o14_t2_iv | supporting | Table 2, col IV (SE), row Avg. collaborative document TTC | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 287.85 | 127.78 |  |  |  | 8700 | -60.56 | -60.56 | difference_in_differences | hours | 27.17 |  |  |  |  | individual | p. 9 ✓ “\| Avg. collaborative document TTC \| 287.85 \| -48.03 \| -60.56 \| 1763 \| 8700 \|” |  |

### e_o15_t2_ols — In t1, t versus c on o15, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o15_t2_ols | main | Table 2, col OLS (SE), row Avg. non-collaborative document TTC | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 158.07 | 89.13 |  |  |  | 25252 | 0.16 | 0.16 | difference_in_differences | hours | 9.07 |  |  |  |  | individual | p. 9 ✓ “\| Avg. non-collaborative document TTC \| 158.07 \| 0.16 \| 0.22 \| 2506 \| 25252 \|” |  |

*Why est_e_o15_t2_ols is the main estimate:* Primary ITT specification.

### e_o15_t2_iv — In t1, t versus c on o15, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o15_t2_iv | supporting | Table 2, col IV (SE), row Avg. non-collaborative document TTC | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 158.07 | 89.13 |  |  |  | 25252 | 0.22 | 0.22 | difference_in_differences | hours | 12.02 |  |  |  |  | individual | p. 9 ✓ “\| Avg. non-collaborative document TTC \| 158.07 \| 0.16 \| 0.22 \| 2506 \| 25252 \|” |  |

### e_o16_t2_ols — In t1, t versus c on o16, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o16_t2_ols | main | Table 2, col OLS (SE), row Completed documents | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 0.76 | 0.8 |  |  |  | 77138 | 0.029 | 0.029 | difference_in_differences | count | 0.025 |  |  |  |  | individual | p. 9 ✓ “\| Completed documents \| 0.76 \| 0.029 \| 0.039 \| 2525 \| 77138 \|” |  |

*Why est_e_o16_t2_ols is the main estimate:* Primary ITT specification.

### e_o16_t2_iv — In t1, t versus c on o16, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o16_t2_iv | supporting | Table 2, col IV (SE), row Completed documents | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 0.76 | 0.8 |  |  |  | 77138 | 0.039 | 0.039 | difference_in_differences | count | 0.035 |  |  |  |  | individual | p. 9 ✓ “\| Completed documents \| 0.76 \| 0.029 \| 0.039 \| 2525 \| 77138 \|” |  |

### e_o17_t2_ols — In t1, t versus c on o17, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o17_t2_ols | main | Table 2, col OLS (SE), row Completed collaborative documents | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 0.14 | 0.21 |  |  |  | 77138 | 0.011 | 0.011 | difference_in_differences | count | 0.0072 |  |  |  |  | individual | p. 9 ✓ “\| Completed collaborative documents \| 0.14 \| 0.011 \| 0.015 \| 2525 \| 77138 \|” |  |

*Why est_e_o17_t2_ols is the main estimate:* Primary ITT specification.

### e_o17_t2_iv — In t1, t versus c on o17, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o17_t2_iv | supporting | Table 2, col IV (SE), row Completed collaborative documents | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 0.14 | 0.21 |  |  |  | 77138 | 0.015 | 0.015 | difference_in_differences | count | 0.0098 |  |  |  |  | individual | p. 9 ✓ “\| Completed collaborative documents \| 0.14 \| 0.011 \| 0.015 \| 2525 \| 77138 \|” |  |

### e_o18_t2_ols — In t1, t versus c on o18, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o18_t2_ols | main | Table 2, col OLS (SE), row Total out-of-hours session time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 2.72 | 2.16 |  |  |  | 244944 | -0.25** | -0.25 | difference_in_differences | hours | 0.05 |  |  | ** |  | individual | p. 9 ✓ “\| Total out-of-hours session time \| 2.72 \| -0.25** \| -0.36** \| 6304 \| 244944 \|” | p. 10 ✓ “workers spent a quarter of an hour less per week working outside of their modal work hours, a 9% reduction” |

*Why est_e_o18_t2_ols is the main estimate:* Primary ITT specification explicitly discussed in the text.

### e_o18_t2_iv — In t1, t versus c on o18, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o18_t2_iv | supporting | Table 2, col IV (SE), row Total out-of-hours session time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 2.72 | 2.16 |  |  |  | 244944 | -0.36** | -0.36 | difference_in_differences | hours | 0.075 |  |  | ** |  | individual | p. 9 ✓ “\| Total out-of-hours session time \| 2.72 \| -0.25** \| -0.36** \| 6304 \| 244944 \|” |  |

### e_o1_t3_dir — In t1, t versus c on o1, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o1_t3_dir | main | Table 3, col Direct treatment (SE), row Outlook total session time | Triply-interacted OLS model adjusting for spillovers (direct treatment effect) |  |  |  |  |  |  |  | -1.26** | -1.26 | difference_in_differences | hours | 0.16 |  |  | ** |  | individual | p. 13 ✓ “\| Outlook total session time \| -1.26** \| -0.37 \| -0.29 \|” |  |

*Why est_e_o1_t3_dir is the main estimate:* Primary estimate of the direct effect adjusting for spillovers.

### e_o1_t3_team — In t1, t versus c on o1, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o1_t3_team | main | Table 3, col Teammate treatment (SE), row Outlook total session time | Triply-interacted OLS model adjusting for spillovers (teammate treatment effect) |  |  |  |  |  |  |  | -0.37 | -0.37 | difference_in_differences | hours | 0.17 |  |  |  |  | individual | p. 13 ✓ “\| Outlook total session time \| -1.26** \| -0.37 \| -0.29 \|” |  |

*Why est_e_o1_t3_team is the main estimate:* Primary estimate of the teammate spillover effect.

### e_o1_t3_int — In t1, t versus c on o1, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o1_t3_int | main | Table 3, col Direct× Teammate treatment (SE), row Outlook total session time | Triply-interacted OLS model adjusting for spillovers (interaction effect) |  |  |  |  |  |  |  | -0.29 | -0.29 | difference_in_differences | hours | 0.26 |  |  |  |  | individual | p. 13 ✓ “\| Outlook total session time \| -1.26** \| -0.37 \| -0.29 \|” |  |

*Why est_e_o1_t3_int is the main estimate:* Primary estimate of the interaction between direct and teammate treatments.

### e_o2_t3_dir — In t1, t versus c on o2, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o2_t3_dir | main | Table 3, col Direct treatment (SE), row Outlook sessions | Triply-interacted OLS model adjusting for spillovers (direct treatment effect) |  |  |  |  |  |  |  | -3.32** | -3.32 | difference_in_differences | count | 0.36 |  |  | ** |  | individual | p. 13 ✓ “\| Outlook sessions \| -3.32** \| -0.54 \| -0.68 \|” |  |

*Why est_e_o2_t3_dir is the main estimate:* Primary estimate of the direct effect adjusting for spillovers.

### e_o2_t3_team — In t1, t versus c on o2, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o2_t3_team | main | Table 3, col Teammate treatment (SE), row Outlook sessions | Triply-interacted OLS model adjusting for spillovers (teammate treatment effect) |  |  |  |  |  |  |  | -0.54 | -0.54 | difference_in_differences | count | 0.38 |  |  |  |  | individual | p. 13 ✓ “\| Outlook sessions \| -3.32** \| -0.54 \| -0.68 \|” |  |

*Why est_e_o2_t3_team is the main estimate:* Primary estimate of the teammate spillover effect.

### e_o2_t3_int — In t1, t versus c on o2, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o2_t3_int | main | Table 3, col Direct× Teammate treatment (SE), row Outlook sessions | Triply-interacted OLS model adjusting for spillovers (interaction effect) |  |  |  |  |  |  |  | -0.68 | -0.68 | difference_in_differences | count | 0.6 |  |  |  |  | individual | p. 13 ✓ “\| Outlook sessions \| -3.32** \| -0.54 \| -0.68 \|” |  |

*Why est_e_o2_t3_int is the main estimate:* Primary estimate of the interaction between direct and teammate treatments.

### e_o3_t3_dir — In t1, t versus c on o3, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o3_t3_dir | main | Table 3, col Direct treatment (SE), row Email-free work time | Triply-interacted OLS model adjusting for spillovers (direct treatment effect) |  |  |  |  |  |  |  | 1.38** | 1.38 | difference_in_differences | hours | 0.17 |  |  | ** |  | individual | p. 13 ✓ “\| Email-free work time \| 1.38** \| 0.41 \| 0.28 \|” |  |

*Why est_e_o3_t3_dir is the main estimate:* Primary estimate of the direct effect adjusting for spillovers.

### e_o3_t3_team — In t1, t versus c on o3, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o3_t3_team | main | Table 3, col Teammate treatment (SE), row Email-free work time | Triply-interacted OLS model adjusting for spillovers (teammate treatment effect) |  |  |  |  |  |  |  | 0.41 | 0.41 | difference_in_differences | hours | 0.18 |  |  |  |  | individual | p. 13 ✓ “\| Email-free work time \| 1.38** \| 0.41 \| 0.28 \|” |  |

*Why est_e_o3_t3_team is the main estimate:* Primary estimate of the teammate spillover effect.

### e_o3_t3_int — In t1, t versus c on o3, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o3_t3_int | main | Table 3, col Direct× Teammate treatment (SE), row Email-free work time | Triply-interacted OLS model adjusting for spillovers (interaction effect) |  |  |  |  |  |  |  | 0.28 | 0.28 | difference_in_differences | hours | 0.28 |  |  |  |  | individual | p. 13 ✓ “\| Email-free work time \| 1.38** \| 0.41 \| 0.28 \|” |  |

*Why est_e_o3_t3_int is the main estimate:* Primary estimate of the interaction between direct and teammate treatments.

### e_o19_td2_ols — In t1, t versus c on o19, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o19_td2_ols | main | Table D.2, col OLS (SE), row Total emails in email threads replied to | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 3.86 | 0.84 |  |  |  | 235121 | -0.019 | -0.019 | difference_in_differences | count | 0.018 |  |  |  |  | individual | p. 29 ✓ “\| Total emails in email threads replied to \| 3.86 \| -0.019 \| -0.027 \| 6432 \| 235121 \|” |  |

*Why est_e_o19_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o19_td2_iv — In t1, t versus c on o19, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o19_td2_iv | supporting | Table D.2, col IV (SE), row Total emails in email threads replied to | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 3.86 | 0.84 |  |  |  | 235121 | -0.027 | -0.027 | difference_in_differences | count | 0.026 |  |  |  |  | individual | p. 29 ✓ “\| Total emails in email threads replied to \| 3.86 \| -0.019 \| -0.027 \| 6432 \| 235121 \|” |  |

### e_o20_td2_ols — In t1, t versus c on o20, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o20_td2_ols | main | Table D.2, col OLS (SE), row Average email read duration (s) | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 83.73 | 64.28 |  |  |  | 223680 | -1.82 | -1.82 | difference_in_differences | seconds | 1.26 |  |  |  |  | individual | p. 29 ✓ “\| Average email read duration (s) \| 83.73 \| -1.82 \| -2.72 \| 6387 \| 223680 \|” |  |

*Why est_e_o20_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o20_td2_iv — In t1, t versus c on o20, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o20_td2_iv | supporting | Table D.2, col IV (SE), row Average email read duration (s) | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 83.73 | 64.28 |  |  |  | 223680 | -2.72 | -2.72 | difference_in_differences | seconds | 1.89 |  |  |  |  | individual | p. 29 ✓ “\| Average email read duration (s) \| 83.73 \| -1.82 \| -2.72 \| 6387 \| 223680 \|” |  |

### e_o21_td2_ols — In t1, t versus c on o21, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o21_td2_ols | main | Table D.2, col OLS (SE), row Total recurring meetings | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 4.13 | 3.45 |  |  |  | 202314 | 0.11 | 0.11 | difference_in_differences | count | 0.051 |  |  |  |  | individual | p. 29 ✓ “\| Total recurring meetings \| 4.13 \| 0.11 \| 0.16 \| 6170 \| 202314 \|” |  |

*Why est_e_o21_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o21_td2_iv — In t1, t versus c on o21, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o21_td2_iv | supporting | Table D.2, col IV (SE), row Total recurring meetings | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 4.13 | 3.45 |  |  |  | 202314 | 0.16 | 0.16 | difference_in_differences | count | 0.071 |  |  |  |  | individual | p. 29 ✓ “\| Total recurring meetings \| 4.13 \| 0.11 \| 0.16 \| 6170 \| 202314 \|” |  |

### e_o22_td2_ols — In t1, t versus c on o22, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o22_td2_ols | main | Table D.2, col OLS (SE), row Big, short meetings | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 1.08 | 1.26 |  |  |  | 202314 | 0.061* | 0.061 | difference_in_differences | count | 0.021 |  |  | * |  | individual | p. 29 ✓ “\| Big, short meetings \| 1.08 \| 0.061* \| 0.085* \| 6170 \| 202314 \|” | p. 12 ✓ “As shown in Appendix Table D.2, we find one statistically significant compositional change: a small (0.06 to 0.085 per week) increase in the count of short meetings with many participants.” |

*Why est_e_o22_td2_ols is the main estimate:* Primary OLS specification explicitly referenced in the text.

### e_o22_td2_iv — In t1, t versus c on o22, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o22_td2_iv | supporting | Table D.2, col IV (SE), row Big, short meetings | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 1.08 | 1.26 |  |  |  | 202314 | 0.085* | 0.085 | difference_in_differences | count | 0.03 |  |  | * |  | individual | p. 29 ✓ “\| Big, short meetings \| 1.08 \| 0.061* \| 0.085* \| 6170 \| 202314 \|” | p. 12 ✓ “As shown in Appendix Table D.2, we find one statistically significant compositional change: a small (0.06 to 0.085 per week) increase in the count of short meetings with many participants.” |

### e_o23_td2_ols — In t1, t versus c on o23, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o23_td2_ols | main | Table D.2, col OLS (SE), row Big, long meetings | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 0.9 | 0.78 |  |  |  | 202314 | 0.024 | 0.024 | difference_in_differences | count | 0.013 |  |  |  |  | individual | p. 29 ✓ “\| Big, long meetings \| 0.90 \| 0.024 \| 0.034 \| 6170 \| 202314 \|” |  |

*Why est_e_o23_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o23_td2_iv — In t1, t versus c on o23, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o23_td2_iv | supporting | Table D.2, col IV (SE), row Big, long meetings | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 0.9 | 0.78 |  |  |  | 202314 | 0.034 | 0.034 | difference_in_differences | count | 0.019 |  |  |  |  | individual | p. 29 ✓ “\| Big, long meetings \| 0.90 \| 0.024 \| 0.034 \| 6170 \| 202314 \|” |  |

### e_o24_td2_ols — In t1, t versus c on o24, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o24_td2_ols | main | Table D.2, col OLS (SE), row Small, short meetings | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 6.73 | 4.63 |  |  |  | 202314 | 0.13 | 0.13 | difference_in_differences | count | 0.07 |  |  |  |  | individual | p. 29 ✓ “\| Small, short meetings \| 6.73 \| 0.13 \| 0.18 \| 6170 \| 202314 \|” |  |

*Why est_e_o24_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o24_td2_iv — In t1, t versus c on o24, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o24_td2_iv | supporting | Table D.2, col IV (SE), row Small, short meetings | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 6.73 | 4.63 |  |  |  | 202314 | 0.18 | 0.18 | difference_in_differences | count | 0.098 |  |  |  |  | individual | p. 29 ✓ “\| Small, short meetings \| 6.73 \| 0.13 \| 0.18 \| 6170 \| 202314 \|” |  |

### e_o25_td2_ols — In t1, t versus c on o25, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o25_td2_ols | main | Table D.2, col OLS (SE), row Small, long meetings | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 1.21 | 0.98 |  |  |  | 202314 | 0.0011 | 0.0011 | difference_in_differences | count | 0.018 |  |  |  |  | individual | p. 29 ✓ “\| Small, long meetings \| 1.21 \| 0.0011 \| 0.0015 \| 6170 \| 202314 \|” |  |

*Why est_e_o25_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o25_td2_iv — In t1, t versus c on o25, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o25_td2_iv | supporting | Table D.2, col IV (SE), row Small, long meetings | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 1.21 | 0.98 |  |  |  | 202314 | 0.0015 | 0.0015 | difference_in_differences | count | 0.024 |  |  |  |  | individual | p. 29 ✓ “\| Small, long meetings \| 1.21 \| 0.0011 \| 0.0015 \| 6170 \| 202314 \|” |  |

### e_o26_td2_ols — In t1, t versus c on o26, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o26_td2_ols | main | Table D.2, col OLS (SE), row Teams out-of-hours meeting time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 0.36 | 0.5 |  |  |  | 239620 | 0.0087 | 0.0087 | difference_in_differences | hours | 0.019 |  |  |  |  | individual | p. 29 ✓ “\| Teams out-of-hours meeting time \| 0.36 \| 0.0087 \| 0.012 \| 5850 \| 239620 \|” |  |

*Why est_e_o26_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o26_td2_iv — In t1, t versus c on o26, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o26_td2_iv | supporting | Table D.2, col IV (SE), row Teams out-of-hours meeting time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 0.36 | 0.5 |  |  |  | 239620 | 0.012 | 0.012 | difference_in_differences | hours | 0.027 |  |  |  |  | individual | p. 29 ✓ “\| Teams out-of-hours meeting time \| 0.36 \| 0.0087 \| 0.012 \| 5850 \| 239620 \|” |  |

### e_o27_td2_ols — In t1, t versus c on o27, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o27_td2_ols | main | Table D.2, col OLS (SE), row Word out-of-hours session time | Difference-in-differences (OLS) for intent-to-treat in months 4-6 |  | 0.33 | 0.39 |  |  |  | 101985 | 0.037 | 0.037 | difference_in_differences | hours | 0.025 |  |  |  |  | individual | p. 29 ✓ “\| Word out-of-hours session time \| 0.33 \| 0.037 \| 0.051 \| 2459 \| 101985 \|” |  |

*Why est_e_o27_td2_ols is the main estimate:* Primary OLS estimate for this additional outcome.

### e_o27_td2_iv — In t1, t versus c on o27, for Full sample, at Months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_o27_td2_iv | supporting | Table D.2, col IV (SE), row Word out-of-hours session time | IV (LATE) instrumenting usage with assignment in months 4-6 |  | 0.33 | 0.39 |  |  |  | 101985 | 0.051 | 0.051 | difference_in_differences | hours | 0.034 |  |  |  |  | individual | p. 29 ✓ “\| Word out-of-hours session time \| 0.33 \| 0.037 \| 0.051 \| 2459 \| 101985 \|” |  |

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Row 'Outlook out-of-hours session time', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Emails read', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Unique email threads replied to', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Time to reply from email delivery', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Teams meeting time', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Total Teams meetings attended', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Share of mtgs. attended early/late (%)', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Recurring Teams meeting time', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Word total session time', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Avg. document time to complete', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Avg. collaborative document TTC', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Avg. non-collaborative document TTC', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Completed documents', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Completed collaborative documents', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table 3, Row 'Total out-of-hours session time', Columns 'Direct treatment (SE)', 'Teammate treatment (SE)', 'Direct× Teammate treatment (SE)': Spillover effects for other outcomes not listed as estimands.
- Table D.1, All rows, Columns 'All-months OLS (SE)' and 'All-months IV (SE)': Effects in all post-period weeks instead of only months 4-6
- Table D.3, All rows, Columns 'Outlook Copilot' to 'Other Copilot': Reduced form regressions on application-specific Copilot usage
- Table D.4, All rows: Heterogeneous effects by predicted CATEs
- Table D.5, All rows, Columns 'OLS (SE) Below' to 'IV (SE) ∆(Above)': Heterogeneous effects by share of coworkers with Copilot
- Figure D.1, All panels: Event study coefficients for various outcomes
- Figure D.2, All panels: Event study coefficients for various outcomes
- Figure D.3, All panels: Event study coefficients for Table D.2 outcomes

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["private_admin_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 18 ✓) |
| period_start_month | 5 |
| period_end_year | 2024 (p. 1 ✓) |
| period_end_month | 10 |
| sample_size | 7137 (p. 3 ✓) |
| preregistered | "not_stated" (p. 18 ✓) |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Cross-industry field experiment with 66 large firms, utilizing random assignment of Microsoft 365 Copilot licenses to 7,137 knowledge workers. Evaluates individual-level work behavior changes utilizing Microsoft product telemetry data." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Daily knowledge work" |
| task_label | "other" [proposed: Daily knowledge work] (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Task consists of the workers' regular daily job duties using Microsoft 365, including email management, Microsoft Teams meetings, and Microsoft Word document creation." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "controls" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | 3453 (p. 24 ✓) |
| arm_description | "Continued working with their current technologies without access to Microsoft 365 Copilot." (p. 1 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment (Copilot)" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "Treated workers" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | 3684 (p. 24 ✓) |
| arm_description | "Access to Microsoft 365 Copilot, an integrated generative AI tool." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 90 result row(s) (27 reference-arm rows, 63 marked main). Quotes found: 199/199.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Outlook total session time | Full sample | Months 4-6 | reference | ✓ |  | 11.65 | 6.81 |  |  |  | Table 2, col OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | Months 4-6 | main | ✓ |  |  |  | -1.37** | 0.13 | ** | Table 2, col OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | Months 4-6 | supporting |  |  |  |  | -2.03** | 0.19 | ** | Table 2, col IV (SE), row Outlook total session time |
| T1 | C |  | Outlook sessions | Full sample | Months 4-6 | reference | ✓ |  | 31.67 | 11.08 |  |  |  | Table 2, col OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | Full sample | Months 4-6 | main | ✓ |  |  |  | -3.56** | 0.3 | ** | Table 2, col OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | Full sample | Months 4-6 | supporting |  |  |  |  | -5.30** | 0.44 | ** | Table 2, col IV (SE), row Outlook sessions |
| T1 | C |  | Email-free work time | Full sample | Months 4-6 | reference | ✓ |  | 26.18 | 6.77 |  |  |  | Table 2, col OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | Full sample | Months 4-6 | main | ✓ |  |  |  | 1.48** | 0.14 | ** | Table 2, col OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | Full sample | Months 4-6 | supporting |  |  |  |  | 2.20** | 0.21 | ** | Table 2, col IV (SE), row Email-free work time |
| T1 | C |  | Outlook out-of-hours session time | Full sample | Months 4-6 | reference | ✓ |  | 2.19 | 1.84 |  |  |  | Table 2, col OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.33** | 0.038 | ** | Table 2, col OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | Full sample | Months 4-6 | supporting |  |  |  |  | -0.49** | 0.057 | ** | Table 2, col IV (SE), row Outlook out-of-hours session time |
| T1 | C |  | Emails read | Full sample | Months 4-6 | reference | ✓ |  | 160.83 | 117.74 |  |  |  | Table 2, col OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | Full sample | Months 4-6 | main | ✓ |  |  |  | -6.69** | 1.62 | ** | Table 2, col OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | Full sample | Months 4-6 | supporting |  |  |  |  | -10.02** | 2.43 | ** | Table 2, col IV (SE), row Emails read |
| T1 | C |  | Unique email threads replied to | Full sample | Months 4-6 | reference | ✓ |  | 14.51 | 14.17 |  |  |  | Table 2, col OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.16 | 0.17 |  | Table 2, col OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | Full sample | Months 4-6 | supporting |  |  |  |  | -0.24 | 0.25 |  | Table 2, col IV (SE), row Unique email threads replied to |
| T1 | C |  | Time to reply from email delivery | Full sample | Months 4-6 | reference | ✓ |  | 16.55 | 5.34 |  |  |  | Table 2, col OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.33 | 0.17 |  | Table 2, col OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | Full sample | Months 4-6 | supporting |  |  |  |  | -0.47 | 0.24 |  | Table 2, col IV (SE), row Time to reply from email delivery |
| T1 | C |  | Teams meeting time | Full sample | Months 4-6 | reference | ✓ |  | 5.22 | 3.65 |  |  |  | Table 2, col OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.10 | 0.054 |  | Table 2, col OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | Full sample | Months 4-6 | supporting |  |  |  |  | 0.14 | 0.076 |  | Table 2, col IV (SE), row Teams meeting time |
| T1 | C |  | Total Teams meetings attended | Full sample | Months 4-6 | reference | ✓ |  | 9.93 | 6.93 |  |  |  | Table 2, col OLS (SE), row Total Teams meetings attended |
| T1 | T1 | C | Total Teams meetings attended | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.24 | 0.11 |  | Table 2, col OLS (SE), row Total Teams meetings attended |
| T1 | T1 | C | Total Teams meetings attended | Full sample | Months 4-6 | supporting |  |  |  |  | 0.34 | 0.15 |  | Table 2, col IV (SE), row Total Teams meetings attended |
| T1 | C |  | Share of mtgs. attended early/late (%) | Full sample | Months 4-6 | reference | ✓ |  | 30.65 | 11.94 |  |  |  | Table 2, col OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | T1 | C | Share of mtgs. attended early/late (%) | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.019 | 0.27 |  | Table 2, col OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | T1 | C | Share of mtgs. attended early/late (%) | Full sample | Months 4-6 | supporting |  |  |  |  | 0.026 | 0.37 |  | Table 2, col IV (SE), row Share of mtgs. attended early/late (%) |
| T1 | C |  | Recurring Teams meeting time | Full sample | Months 4-6 | reference | ✓ |  | 2.32 | 1.93 |  |  |  | Table 2, col OLS (SE), row Recurring Teams meeting time |
| T1 | T1 | C | Recurring Teams meeting time | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.037 | 0.029 |  | Table 2, col OLS (SE), row Recurring Teams meeting time |
| T1 | T1 | C | Recurring Teams meeting time | Full sample | Months 4-6 | supporting |  |  |  |  | 0.052 | 0.041 |  | Table 2, col IV (SE), row Recurring Teams meeting time |
| T1 | C |  | Word total session time | Full sample | Months 4-6 | reference | ✓ |  | 1.63 | 1.58 |  |  |  | Table 2, col OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.14 | 0.065 |  | Table 2, col OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | Full sample | Months 4-6 | supporting |  |  |  |  | 0.19 | 0.089 |  | Table 2, col IV (SE), row Word total session time |
| T1 | C |  | Avg. document time to complete | Full sample | Months 4-6 | reference | ✓ |  | 186.54 | 94.2 |  |  |  | Table 2, col OLS (SE), row Avg. document time to complete |
| T1 | T1 | C | Avg. document time to complete | Full sample | Months 4-6 | main | ✓ |  |  |  | -3.98 | 8.96 |  | Table 2, col OLS (SE), row Avg. document time to complete |
| T1 | T1 | C | Avg. document time to complete | Full sample | Months 4-6 | supporting |  |  |  |  | -5.27 | 11.86 |  | Table 2, col IV (SE), row Avg. document time to complete |
| T1 | C |  | Avg. collaborative document TTC | Full sample | Months 4-6 | reference | ✓ |  | 287.85 | 127.78 |  |  |  | Table 2, col OLS (SE), row Avg. collaborative document TTC |
| T1 | T1 | C | Avg. collaborative document TTC | Full sample | Months 4-6 | main | ✓ |  |  |  | -48.03 | 21.5 |  | Table 2, col OLS (SE), row Avg. collaborative document TTC |
| T1 | T1 | C | Avg. collaborative document TTC | Full sample | Months 4-6 | supporting |  |  |  |  | -60.56 | 27.17 |  | Table 2, col IV (SE), row Avg. collaborative document TTC |
| T1 | C |  | Avg. non-collaborative document TTC | Full sample | Months 4-6 | reference | ✓ |  | 158.07 | 89.13 |  |  |  | Table 2, col OLS (SE), row Avg. non-collaborative document TTC |
| T1 | T1 | C | Avg. non-collaborative document TTC | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.16 | 9.07 |  | Table 2, col OLS (SE), row Avg. non-collaborative document TTC |
| T1 | T1 | C | Avg. non-collaborative document TTC | Full sample | Months 4-6 | supporting |  |  |  |  | 0.22 | 12.02 |  | Table 2, col IV (SE), row Avg. non-collaborative document TTC |
| T1 | C |  | Completed documents | Full sample | Months 4-6 | reference | ✓ |  | 0.76 | 0.8 |  |  |  | Table 2, col OLS (SE), row Completed documents |
| T1 | T1 | C | Completed documents | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.029 | 0.025 |  | Table 2, col OLS (SE), row Completed documents |
| T1 | T1 | C | Completed documents | Full sample | Months 4-6 | supporting |  |  |  |  | 0.039 | 0.035 |  | Table 2, col IV (SE), row Completed documents |
| T1 | C |  | Completed collaborative documents | Full sample | Months 4-6 | reference | ✓ |  | 0.14 | 0.21 |  |  |  | Table 2, col OLS (SE), row Completed collaborative documents |
| T1 | T1 | C | Completed collaborative documents | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.011 | 0.0072 |  | Table 2, col OLS (SE), row Completed collaborative documents |
| T1 | T1 | C | Completed collaborative documents | Full sample | Months 4-6 | supporting |  |  |  |  | 0.015 | 0.0098 |  | Table 2, col IV (SE), row Completed collaborative documents |
| T1 | C |  | Total out-of-hours session time | Full sample | Months 4-6 | reference | ✓ |  | 2.72 | 2.16 |  |  |  | Table 2, col OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.25** | 0.05 | ** | Table 2, col OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | Full sample | Months 4-6 | supporting |  |  |  |  | -0.36** | 0.075 | ** | Table 2, col IV (SE), row Total out-of-hours session time |
| T1 | T1 | C | Outlook total session time | Full sample | Months 4-6 | main | ✓ |  |  |  | -1.26** | 0.16 | ** | Table 3, col Direct treatment (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.37 | 0.17 |  | Table 3, col Teammate treatment (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.29 | 0.26 |  | Table 3, col Direct× Teammate treatment (SE), row Outlook total session time |
| T1 | T1 | C | Outlook sessions | Full sample | Months 4-6 | main | ✓ |  |  |  | -3.32** | 0.36 | ** | Table 3, col Direct treatment (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.54 | 0.38 |  | Table 3, col Teammate treatment (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.68 | 0.6 |  | Table 3, col Direct× Teammate treatment (SE), row Outlook sessions |
| T1 | T1 | C | Email-free work time | Full sample | Months 4-6 | main | ✓ |  |  |  | 1.38** | 0.17 | ** | Table 3, col Direct treatment (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.41 | 0.18 |  | Table 3, col Teammate treatment (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.28 | 0.28 |  | Table 3, col Direct× Teammate treatment (SE), row Email-free work time |
| T1 | C |  | Total emails in email threads replied to | Full sample | Months 4-6 | reference | ✓ |  | 3.86 | 0.84 |  |  |  | Table D.2, col OLS (SE), row Total emails in email threads replied to |
| T1 | T1 | C | Total emails in email threads replied to | Full sample | Months 4-6 | main | ✓ |  |  |  | -0.019 | 0.018 |  | Table D.2, col OLS (SE), row Total emails in email threads replied to |
| T1 | T1 | C | Total emails in email threads replied to | Full sample | Months 4-6 | supporting |  |  |  |  | -0.027 | 0.026 |  | Table D.2, col IV (SE), row Total emails in email threads replied to |
| T1 | C |  | Average email read duration (s) | Full sample | Months 4-6 | reference | ✓ |  | 83.73 | 64.28 |  |  |  | Table D.2, col OLS (SE), row Average email read duration (s) |
| T1 | T1 | C | Average email read duration (s) | Full sample | Months 4-6 | main | ✓ |  |  |  | -1.82 | 1.26 |  | Table D.2, col OLS (SE), row Average email read duration (s) |
| T1 | T1 | C | Average email read duration (s) | Full sample | Months 4-6 | supporting |  |  |  |  | -2.72 | 1.89 |  | Table D.2, col IV (SE), row Average email read duration (s) |
| T1 | C |  | Total recurring meetings | Full sample | Months 4-6 | reference | ✓ |  | 4.13 | 3.45 |  |  |  | Table D.2, col OLS (SE), row Total recurring meetings |
| T1 | T1 | C | Total recurring meetings | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.11 | 0.051 |  | Table D.2, col OLS (SE), row Total recurring meetings |
| T1 | T1 | C | Total recurring meetings | Full sample | Months 4-6 | supporting |  |  |  |  | 0.16 | 0.071 |  | Table D.2, col IV (SE), row Total recurring meetings |
| T1 | C |  | Big, short meetings | Full sample | Months 4-6 | reference | ✓ |  | 1.08 | 1.26 |  |  |  | Table D.2, col OLS (SE), row Big, short meetings |
| T1 | T1 | C | Big, short meetings | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.061* | 0.021 | * | Table D.2, col OLS (SE), row Big, short meetings |
| T1 | T1 | C | Big, short meetings | Full sample | Months 4-6 | supporting |  |  |  |  | 0.085* | 0.03 | * | Table D.2, col IV (SE), row Big, short meetings |
| T1 | C |  | Big, long meetings | Full sample | Months 4-6 | reference | ✓ |  | 0.9 | 0.78 |  |  |  | Table D.2, col OLS (SE), row Big, long meetings |
| T1 | T1 | C | Big, long meetings | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.024 | 0.013 |  | Table D.2, col OLS (SE), row Big, long meetings |
| T1 | T1 | C | Big, long meetings | Full sample | Months 4-6 | supporting |  |  |  |  | 0.034 | 0.019 |  | Table D.2, col IV (SE), row Big, long meetings |
| T1 | C |  | Small, short meetings | Full sample | Months 4-6 | reference | ✓ |  | 6.73 | 4.63 |  |  |  | Table D.2, col OLS (SE), row Small, short meetings |
| T1 | T1 | C | Small, short meetings | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.13 | 0.07 |  | Table D.2, col OLS (SE), row Small, short meetings |
| T1 | T1 | C | Small, short meetings | Full sample | Months 4-6 | supporting |  |  |  |  | 0.18 | 0.098 |  | Table D.2, col IV (SE), row Small, short meetings |
| T1 | C |  | Small, long meetings | Full sample | Months 4-6 | reference | ✓ |  | 1.21 | 0.98 |  |  |  | Table D.2, col OLS (SE), row Small, long meetings |
| T1 | T1 | C | Small, long meetings | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.0011 | 0.018 |  | Table D.2, col OLS (SE), row Small, long meetings |
| T1 | T1 | C | Small, long meetings | Full sample | Months 4-6 | supporting |  |  |  |  | 0.0015 | 0.024 |  | Table D.2, col IV (SE), row Small, long meetings |
| T1 | C |  | Teams out-of-hours meeting time | Full sample | Months 4-6 | reference | ✓ |  | 0.36 | 0.5 |  |  |  | Table D.2, col OLS (SE), row Teams out-of-hours meeting time |
| T1 | T1 | C | Teams out-of-hours meeting time | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.0087 | 0.019 |  | Table D.2, col OLS (SE), row Teams out-of-hours meeting time |
| T1 | T1 | C | Teams out-of-hours meeting time | Full sample | Months 4-6 | supporting |  |  |  |  | 0.012 | 0.027 |  | Table D.2, col IV (SE), row Teams out-of-hours meeting time |
| T1 | C |  | Word out-of-hours session time | Full sample | Months 4-6 | reference | ✓ |  | 0.33 | 0.39 |  |  |  | Table D.2, col OLS (SE), row Word out-of-hours session time |
| T1 | T1 | C | Word out-of-hours session time | Full sample | Months 4-6 | main | ✓ |  |  |  | 0.037 | 0.025 |  | Table D.2, col OLS (SE), row Word out-of-hours session time |
| T1 | T1 | C | Word out-of-hours session time | Full sample | Months 4-6 | supporting |  |  |  |  | 0.051 | 0.034 |  | Table D.2, col IV (SE), row Word out-of-hours session time |

### Checks: 36 failing, 129 warnings

- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 6.81 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 11.08 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 6.77 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 1.84 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 117.74 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 14.17 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 5.34 does not appear in its quote
- **fail** `tasks[0].results[21].stats:sd` number_not_in_quote: sd = 3.65 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 6.93 does not appear in its quote
- **fail** `tasks[0].results[27].stats:sd` number_not_in_quote: sd = 11.94 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 1.93 does not appear in its quote
- **fail** `tasks[0].results[33].stats:sd` number_not_in_quote: sd = 1.58 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 94.2 does not appear in its quote
- **fail** `tasks[0].results[39].stats:sd` number_not_in_quote: sd = 127.78 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 89.13 does not appear in its quote
- **fail** `tasks[0].results[45].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 0.21 does not appear in its quote
- **fail** `tasks[0].results[51].stats:sd` number_not_in_quote: sd = 2.16 does not appear in its quote
- **fail** `tasks[0].results[63].stats:sd` number_not_in_quote: sd = 0.84 does not appear in its quote
- **fail** `tasks[0].results[66].stats:sd` number_not_in_quote: sd = 64.28 does not appear in its quote
- **fail** `tasks[0].results[69].stats:sd` number_not_in_quote: sd = 3.45 does not appear in its quote
- **fail** `tasks[0].results[72].stats:sd` number_not_in_quote: sd = 1.26 does not appear in its quote
- **fail** `tasks[0].results[75].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **fail** `tasks[0].results[78].stats:sd` number_not_in_quote: sd = 4.63 does not appear in its quote
- **fail** `tasks[0].results[81].stats:sd` number_not_in_quote: sd = 0.98 does not appear in its quote
- **fail** `tasks[0].results[84].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[87].stats:sd` number_not_in_quote: sd = 0.39 does not appear in its quote
- **fail** `tasks[0].results[54]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[55]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[56]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[57]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[58]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[59]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[60]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[61]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[0].results[62]` duplicate_main: a second main row for the same estimand
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.44 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.21 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.057 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 1.62 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 2.43 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.076 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.37 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.029 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.089 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 8.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 11.86 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 21.5 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 27.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 9.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].effect:se` number_on_page_not_in_quote: se = 12.02 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.025 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.0072 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].effect:se` number_on_page_not_in_quote: se = 0.0098 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:se` number_on_page_not_in_quote: se = 0.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.36 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.38 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.6 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.18 is on the cited page but not in the quote
- **warn** `tasks[0].results[64].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[67].effect:se` number_on_page_not_in_quote: se = 1.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 1.89 is on the cited page but not in the quote
- **warn** `tasks[0].results[70].effect:se` number_on_page_not_in_quote: se = 0.051 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[76].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[79].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:se` number_on_page_not_in_quote: se = 0.098 is on the cited page but not in the quote
- **warn** `tasks[0].results[82].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[85].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:se` number_on_page_not_in_quote: se = 0.027 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 27 of 27
- estimands: 31 in both runs, 32 only here, 5 only in r2
- estimates: 36 stable, 19 with a differing field, 8 without a counterpart in r2, 2 extra in r2 (27 matched by their cell under another estimand)
- design cells equal: study 13/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 33 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[54]`: estimate est_e_o1_t3_dir: run r2 gives effect_value=-0.37, se=0.17, role=supporting
- `tasks[0].results[64]`: estimate est_e_o19_td2_ols: run r2 gives role=robustness
- `tasks[0].results[65]`: estimate est_e_o19_td2_iv: run r2 gives role=robustness
- `tasks[0].results[67]`: estimate est_e_o20_td2_ols: run r2 gives role=robustness
- `tasks[0].results[68]`: estimate est_e_o20_td2_iv: run r2 gives role=robustness
- `tasks[0].results[70]`: estimate est_e_o21_td2_ols: run r2 gives role=robustness
- `tasks[0].results[71]`: estimate est_e_o21_td2_iv: run r2 gives role=robustness
- `tasks[0].results[73]`: estimate est_e_o22_td2_ols: run r2 gives role=robustness
- `tasks[0].results[74]`: estimate est_e_o22_td2_iv: run r2 gives role=robustness
- `tasks[0].results[76]`: estimate est_e_o23_td2_ols: run r2 gives role=robustness
- `tasks[0].results[77]`: estimate est_e_o23_td2_iv: run r2 gives role=robustness
- `tasks[0].results[79]`: estimate est_e_o24_td2_ols: run r2 gives role=robustness
- `tasks[0].results[80]`: estimate est_e_o24_td2_iv: run r2 gives role=robustness
- `tasks[0].results[82]`: estimate est_e_o25_td2_ols: run r2 gives role=robustness
- `tasks[0].results[83]`: estimate est_e_o25_td2_iv: run r2 gives role=robustness
- `tasks[0].results[85]`: estimate est_e_o26_td2_ols: run r2 gives role=robustness
- `tasks[0].results[86]`: estimate est_e_o26_td2_iv: run r2 gives role=robustness
- `tasks[0].results[88]`: estimate est_e_o27_td2_ols: run r2 gives role=robustness
- `tasks[0].results[89]`: estimate est_e_o27_td2_iv: run r2 gives role=robustness
- `study.data_source`: ('private_admin_data',) by 2 of 3 readings; also ('ai_usage_data', 'experimental_data', 'private_admin_data') (1)
