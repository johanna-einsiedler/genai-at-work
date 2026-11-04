# Split extraction, a trial — Shifting Work Patterns with Generative AI (2eef8259dbde)

Four passes run 2026-11-04 05:41 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 47,640 input and 8,547 output tokens, about $0.20. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Knowledge work using Microsoft 365 | Daily knowledge work using Microsoft Office applications, including Outlook, Teams, and Word. | knowledge workers | p. 1 ✓ “Participants in the study came from varied occupations, but all did work that used the Microsoft Office tools into which Copilot was integrated (e.g., emailing, video meetings, chat, ∗Corresponding” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | working with current technologies without Copilot | control workers |  |  | p. 1 ✓ “treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |
| T1 | T1 |  |  | Copilot | access to Microsoft 365 Copilot | treated workers |  |  | p. 1 ✓ “Treated workers received access to this new generative AI tool, Microsoft 365 Copilot (hereafter, Copilot)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Outlook total session time | hours | down | behaviour |  | productivity_time | worker | telemetry | p. 20 ✓ “Outlook total session time: The time spent aggregated across all Outlook sessions in a week, measured in hours.” |
| O2 | Outlook sessions | count | down | behaviour |  | productivity_time | worker | telemetry | p. 20 ✓ “Outlook sessions: The number of Outlook sessions in a week.” |
| O3 | Email-free work time | hours | up | behaviour |  | productivity_time | worker | telemetry | p. 20 ✓ “Email-free work time: The total time spent during an individual’s working day in non-Outlook blocks at least 30 minutes long, measured in hours.” |
| O4 | Outlook out-of-hours session time | hours | down | behaviour |  | productivity_time | worker | telemetry | p. 20 ✓ “Outlook out-of-hours session time: The subset of Outlook session time that occurred outside the individual’s working day - measured in hours.” |
| O5 | Emails read | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 21 ✓ “Emails read: The number of distinct emails read within a week.” |
| O6 | Unique email threads replied to | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 20 ✓ “Unique email threads replied to: The number of unique email threads/conversations among emails that are received that week and replied to within 7 days.” |
| O7 | Time to reply from email delivery | hours | down | performance | duration | productivity_time | worker | telemetry | p. 21 ✓ “Time to reply from email delivery: The average length of time it takes to reply to an email among emails received that week and replied to within 7 days, measured in hours.” |
| O8 | Teams meeting time | hours | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Teams meeting time: The time spent in scheduled Teams meetings (excluding spontaneous calls) in a week.” |
| O9 | Total Teams meetings attended | count | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Total Teams meetings attended: The number of Teams meetings attended in a week.” |
| O10 | Share of mtgs. attended early/late (%) | % | neutral | behaviour |  | other | worker | telemetry | p. 21 ✓ “Share of meetings attended early/late (%): The share of scheduled Teams meetings joined either >= 5 minutes after the Teams meeting was started or left >= 5 minutes before the meeting was ended.” |
| O11 | Recurring Teams meeting time | hours | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Recurring Teams meetings time: The time spent in recurring meetings.” |
| O12 | Word total session time | hours | neutral | behaviour |  | productivity_time | worker | telemetry | p. 22 ✓ “Word total session time: The time spent in Word sessions, identified as blocks of actions with <15 minute gaps.” |
| O13 | Avg. document time to complete | hours | down | performance | duration | productivity_time | worker | telemetry | p. 22 ✓ “Avg. document time to complete: The average time between the creation (first edit) and completion of a document, for documents completed that week and where the target worker is the primary editor.” |
| O14 | Avg. collaborative document TTC | hours | down | performance | duration | productivity_time | worker | telemetry | p. 22 ✓ “Avg. collaborative document time to complete: The same as “avg. document time to complete” but only for documents with multiple collaborators.” |
| O15 | Avg. non-collaborative document TTC | hours | down | performance | duration | productivity_time | worker | telemetry | p. 22 ✓ “Avg. non-collaborative document time to complete: The same as the “avg. document time to complete” but only for documents with no collaborators (one editor).” |
| O16 | Completed documents | count | up | performance | output_count | productivity_time | worker | telemetry | p. 22 ✓ “Completed documents: The number of documents completed in a week where the target worker is the primary editor.” |
| O17 | Completed collaborative documents | count | up | performance | output_count | productivity_time | worker | telemetry | p. 22 ✓ “Completed collaborative documents: The same as “completed documents” but only for documents with multiple collaborators.” |
| O18 | Total out-of-hours session time | hours | down | behaviour |  | productivity_time | worker | telemetry | p. 22 ✓ “Total out-of-hours session time: The sum of Outlook, Teams, and Word out-of-hours session time, representing a maximum of the out-of-hours activity on these apps.” |
| O19 | Total emails in email threads replied to | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 21 ✓ “Total emails in threads replied to: The total number of emails in the threads/conversations among emails that are received that week and replied to within 7 days.” |
| O20 | Average email read duration (s) | seconds | down | performance | duration | productivity_time | worker | telemetry | p. 21 ✓ “Average email read duration: The average time spent interacting with (reading) an email, measured in seconds.” |
| O21 | Total recurring meetings | count | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Total recurring meetings: The number of Teams meetings that were marked recurring attended in a week.” |
| O22 | Big, short meetings | count | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Big, short meetings: Teams meetings of length less than 1 hour with over 8 people.” |
| O23 | Big, long meetings | count | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Big, long meetings: Teams meetings of length 1 hour or more with over 8 people.” |
| O24 | Small, short meetings | count | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Small, short meetings: Teams meetings of length less than 1 hour with 8 or fewer people.” |
| O25 | Small, long meetings | count | neutral | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Small, long meetings: Teams meetings of length 1 hour or more with 8 or fewer people.” |
| O26 | Teams out-of-hours meeting time | hours | down | behaviour |  | productivity_time | worker | telemetry | p. 21 ✓ “Teams out-of-hours meeting time: The subset of Teams meeting time that occurred outside the individual’s working day” |
| O27 | Word out-of-hours session time | hours | down | behaviour |  | productivity_time | worker | telemetry | p. 22 ✓ “Word out-of-hours session time: The subset of Word session time that occurred outside the individual’s working day” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_T2_OLS | T1 | T1 vs C | O1 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O1_T2_IV | T1 | T1 vs C | O1 | full sample | months 4-6 | ai_vs_no_ai | tot | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O1_D1_OLS | T1 | T1 vs C | O1 | full sample | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at all post-period weeks | p. 7 ✓ “Estimates using all post-treatment weeks are in Appendix Table D.1.” |
| E_O1_D1_IV | T1 | T1 vs C | O1 | full sample | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at all post-period weeks | p. 7 ✓ “Estimates using all post-treatment weeks are in Appendix Table D.1.” |
| E_O1_D5_Below_OLS | T1 | T1 vs C | O1 | below-median share of close coworkers with Copilot | months 4-6 | ai_vs_no_ai | itt | Table D.5 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for below-median share of close coworkers with Copilot, at months 4-6 | p. 14 ✓ “Using that approach, reported in Appendix Table D.5, we also detect little difference in treatment effects” |
| E_O1_D5_Above_OLS | T1 | T1 vs C | O1 | above-median share of close coworkers with Copilot | months 4-6 | interaction | itt | Table D.5 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for above-median share of close coworkers with Copilot, at months 4-6 | p. 14 ✓ “Using that approach, reported in Appendix Table D.5, we also detect little difference in treatment effects” |
| E_O1_T3_Direct | T1 | T1 vs C | O1 | controlling for treated coworker | months 4-6 | ai_vs_no_ai | itt | Table 3 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for controlling for treated coworker, at months 4-6 | p. 12 ✓ “To test these channels, we estimate a reduced-form intent-to-treat model that captures potential spillovers.” |
| E_O1_T3_Team | T1 | T1 vs C | O1 | teammate treatment | months 4-6 | other | itt | Table 3 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for teammate treatment, at months 4-6 | p. 12 ✓ “To test these channels, we estimate a reduced-form intent-to-treat model that captures potential spillovers.” |
| E_O1_D4_EN_Most | T1 | T1 vs C | O1 | Elastic Net 20% Most affected | months 4-6 | ai_vs_no_ai | itt | Table D.4 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for Elastic Net 20% Most affected, at months 4-6 | p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE” |
| E_O1_D4_EN_Least | T1 | T1 vs C | O1 | Elastic Net 20% Least affected | months 4-6 | ai_vs_no_ai | itt | Table D.4 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for Elastic Net 20% Least affected, at months 4-6 | p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE” |
| E_O2_T2_OLS | T1 | T1 vs C | O2 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook sessions, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O3_T2_OLS | T1 | T1 vs C | O3 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Email-free work time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O4_T2_OLS | T1 | T1 vs C | O4 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Outlook out-of-hours session time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O5_T2_OLS | T1 | T1 vs C | O5 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Emails read, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O6_T2_OLS | T1 | T1 vs C | O6 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Unique email threads replied to, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O7_T2_OLS | T1 | T1 vs C | O7 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Time to reply from email delivery, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O8_T2_OLS | T1 | T1 vs C | O8 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Teams meeting time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O9_T2_OLS | T1 | T1 vs C | O9 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Total Teams meetings attended, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O10_T2_OLS | T1 | T1 vs C | O10 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Share of mtgs. attended early/late (%), for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O11_T2_OLS | T1 | T1 vs C | O11 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Recurring Teams meeting time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O12_T2_OLS | T1 | T1 vs C | O12 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Word total session time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O13_T2_OLS | T1 | T1 vs C | O13 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Avg. document time to complete, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O14_T2_OLS | T1 | T1 vs C | O14 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Avg. collaborative document TTC, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O15_T2_OLS | T1 | T1 vs C | O15 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Avg. non-collaborative document TTC, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O16_T2_OLS | T1 | T1 vs C | O16 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Completed documents, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O17_T2_OLS | T1 | T1 vs C | O17 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Completed collaborative documents, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O18_T2_OLS | T1 | T1 vs C | O18 | full sample | months 4-6 | ai_vs_no_ai | itt | Table 2 | In Knowledge work using Microsoft 365, Copilot versus Control on Total out-of-hours session time, for full sample, at months 4-6 | p. 8 ✓ “Table 2 contains the main results.” |
| E_O19_D2_OLS | T1 | T1 vs C | O19 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Total emails in email threads replied to, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O20_D2_OLS | T1 | T1 vs C | O20 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Average email read duration (s), for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O21_D2_OLS | T1 | T1 vs C | O21 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Total recurring meetings, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O22_D2_OLS | T1 | T1 vs C | O22 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Big, short meetings, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O23_D2_OLS | T1 | T1 vs C | O23 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Big, long meetings, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O24_D2_OLS | T1 | T1 vs C | O24 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Small, short meetings, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O25_D2_OLS | T1 | T1 vs C | O25 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Small, long meetings, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O26_D2_OLS | T1 | T1 vs C | O26 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Teams out-of-hours meeting time, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |
| E_O27_D2_OLS | T1 | T1 vs C | O27 | full sample | months 4-6 | ai_vs_no_ai | itt | Table D.2 | In Knowledge work using Microsoft 365, Copilot versus Control on Word out-of-hours session time, for full sample, at months 4-6 | p. 10 ✓ “In Appendix Table D.2 we rule out increases larger than 1.2%.” |

## b. The exhibits as printed

### Table 1 (p. 6) — Predicting Adoption

Cells found on the page: 60/60 (table_cells).

| Model: | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Constant | 0.282 | 0.279 |  |  | 0.142 |  |  |  | 0.116 |
| Constant (SE) | (0.011) | (0.012) |  |  | (0.020) |  |  |  | (0.022) |
| Emails read (thousands) | -0.207 |  | -0.203 |  | -0.183 | -0.198 |  |  | -0.191 |
| Emails read (thousands) (SE) | (0.060) |  | (0.060) |  | (0.066) | (0.063) |  |  | (0.065) |
| Unique email threads replied to (thousands) | -0.853 |  | -0.862 |  | -0.572 | -0.572 |  |  | -0.492 |
| Unique email threads replied to (thousands) (SE) | (0.559) |  | (0.559) |  | (0.588) | (0.567) |  |  | (0.578) |
| Teams meeting time (hours) | 0.012 |  | 0.012 |  | 0.011 | 0.011 |  |  | 0.011 |
| Teams meeting time (hours) (SE) | (0.003) |  | (0.003) |  | (0.003) | (0.003) |  |  | (0.003) |
| Total Teams meetings attended | 0.007 |  | 0.007 |  | 0.002 | 0.002 |  |  | 0.002 |
| Total Teams meetings attended (SE) | (0.002) |  | (0.002) |  | (0.002) | (0.002) |  |  | (0.002) |
| Word total session time (hours) | 0.017 |  | 0.017 |  | 0.010 | 0.011 |  |  | 0.011 |
| Word total session time (hours) (SE) | (0.005) |  | (0.005) |  | (0.005) | (0.005) |  |  | (0.005) |
| Others’ documents read/edited before completion | 0.038 |  | 0.037 |  | 0.031 | 0.030 |  |  | 0.031 |
| Others’ documents read/edited before completion (SE) | (0.013) |  | (0.013) |  | (0.013) | (0.013) |  |  | (0.013) |
| Number of email recipients (tens) | -0.002 |  | -0.002 |  | -0.006 | -0.005 |  |  | -0.006 |
| Number of email recipients (tens) (SE) | (0.004) |  | (0.004) |  | (0.004) | (0.004) |  |  | (0.004) |
| Number of unique people met 1-1 (total, tens) | 0.003 |  | 0.003 |  | 0.003 | 0.003 |  |  | 0.002 |
| Number of unique people met 1-1 (total, tens) (SE) | (0.005) |  | (0.005) |  | (0.005) | (0.005) |  |  | (0.005) |
| Share of coworkers with Copilot license |  | 0.013 | 0.054 |  | 0.051 |  |  |  | 0.051 |
| Share of coworkers with Copilot license (SE) |  | (0.023) | (0.023) |  | (0.024) |  |  |  | (0.023) |
| Firm pre-period behavior |  |  | Yes | Yes |  | Yes |  |  |  |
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

| Main Outcome | Means Control | Treated | p-value |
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
| Additional Outcome | Means Control | Treated | p-value |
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

|  | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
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
| Other controls | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |  |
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

**Panel (a) Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**

**(a) Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**
|  | Elastic Net ATE (β1) | Elastic Net HET (β2) | Neural Network ATE (β1) | Neural Network HET (β2) |
|---|---|---|---|---|
| Outlook total session time | -1.364 | 0.282 | -1.339 | 0.043 |
| Outlook total session time (CI) | (-1.884, -0.846) | (-0.518, 1.110) | (-1.858, -0.821) | (-0.136, 0.229) |
| Outlook total session time (p) | [0.000] | [0.440] | [0.000] | [0.626] |

**Panel (b) Group-Average Treatment Effects by Proxy CATEs**

**(b) Group-Average Treatment Effects by Proxy CATEs**
|  | Elastic Net 20% Most | Elastic Net 20% Least | Elastic Net Difference | Nnet 20% Most (G5) | Nnet 20% Least (G1) | Nnet Difference |
|---|---|---|---|---|---|---|
| Outlook total session time | -1.649 | -1.177 | 0.532 | -1.467 | -1.029 | 0.466 |
| Outlook total session time (CI) | (-3.090, -0.251) | (-2.24, -0.139) | (-1.187, 2.255) | (-2.741, -0.213) | (-2.165, 0.106) | (-1.279, 2.197) |
| Outlook total session time (p) | [0.021] | [0.027] | [0.551] | [0.022] | [0.075] | [0.505] |

*Notes:* Note: These tables show estimates of heterogeneous effects of Copilot on Outlook total session time using predictive learners from Chernozhukov et al. (2025). Elastic net and neural net methods were used to create proxy treatment effect estimates conditional on pre-period behaviors from Table 1. The first panel shows estimates of the best linear predictor of the true conditional average treatment effects (CATEs) by the proxy estimates. The second panel shows estimates of the true CATEs, grouping workers by quintile of their proxy estimate. All statistics shown are median estimates among 30 sample splits.

### Table D.5 (p. 32) — Effects of Copilot - Split by Coworkers with Copilot

Cells found on the page: 60/60 (table_cells).

| Outcome | Pre-period mean (SD) Below | Pre-period mean (SD) Above | OLS (SE) Below | OLS (SE) ∆(Above) | IV (SE) Below | IV (SE) ∆(Above) | n Below | n Above |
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

A figure without printed numbers is listed with an empty numbers list.

### Figure 2 (p. 11) — Event Study Plots for the Effect of Copilot on Time Allocation

A figure without printed numbers is listed with an empty numbers list.

### Figure A.1 (p. 19) — Participating Firms

A figure without printed numbers is listed with an empty numbers list.

### Figure B.1 (p. 25) — Distribution of share of coworkers with Copilot

Caption notes 70% of workers had on average less than 1 experimental coworker with Copilot, and the average worker has 7 coworkers.

| label | value |
|---|---|
| 70% of workers | 70% |
| less than 1 experimental coworker | 1 |
| average worker has | 7 |

Numbers found on the page: 3/3.

### Figure D.1 (p. 33) — Event Study Plots for the Effect of Copilot on Other Outcomes

A figure without printed numbers is listed with an empty numbers list.

### Figure D.2 (p. 34) — Event Study Plots for the Effect of Copilot on Other Outcomes - Continued

A figure without printed numbers is listed with an empty numbers list.

### Figure D.3 (p. 35) — Event Study Plots for the Effect of Copilot on Table D.2 Outcomes

A figure without printed numbers is listed with an empty numbers list.

### Numbers stated in the text

- p. 1 ✓ “Between September 2023 and October 2024, Microsoft partnered with 66 large firms to run a cross-industry field experiment to measure how access to an integrated generative AI tool, Microsoft 365 Copilot (hereafter, Copilot), changed work patterns.” — timing and sample size
- p. 1 ✓ “Each firm recruited at least 100 workers for random assignment to treatment and control groups.” — arm sample size
- p. 2 ✓ “Over 90% of the workers assigned to receive Copilot used it at least once in the 6 month period after treatment.” — adoption rate in treatment arm
- p. 2 ✓ “To provide evidence on the effects of AI use when workers were already familiar with the tool, our main analysis focuses on outcomes at least 12 weeks after treatment assignment, where weekly average use stabilized at just under 40% of treated workers.” — analysis period and steady usage rate
- p. 2 ✓ “Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours per week, a 12% reduction relative to the pre-period mean.” — reduction in Outlook time
- p. 2 ✓ “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” — LATE reduction in Outlook time
- p. 2 ✓ “Copilot users also consolidated when they worked on email, opening up 1.5 hours each week of extended work time without Outlook activity.” — increase in email-free work time
- p. 2 ✓ “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” — reduction in after-hours digital app time
- p. 3 ✓ “Humlum and Vestergaard (2025a) find 41% of Danish workers in exposed occupations used ChatGPT at work by the end of 2023 and Blandin, Bick and Deming (2024) find 24% of all U.S. workers used generative AI at work by August 2024.” — AI adoption in other studies
- p. 3 ✓ “In fall 2023, Microsoft offered select large firms the option to purchase exactly 300 Copilot licenses.” — license availability per firm
- p. 3 ✓ “Within this group, Microsoft’s marketing team recruited firms to join the study with the understanding that they would allocate at least 50 of these 300 licenses to the experiment and recruit at least twice as many participating workers.” — experimental design license allocation
- p. 3 ✓ “Appendix A includes more details on the 7,137 participating workers (3,684 treated) across 66 firms.” — total sample and treated group size
- p. 4 ✓ “For example, their studied workers attended a mean of 39 meetings per month while ours attended 43.” — meeting frequency comparison
- p. 4 ✓ “The median treated worker used Copilot in 39% of the weeks they had access to it during the study (33% of the weeks in months 4-6).” — median weekly usage rate
- p. 4 ✓ “Figure 1a shows the distribution of individual usage rates over months 4-6; 5% of treated workers used Copilot every week, while 20% never used it at all.” — distribution of usage rates
- p. 4 ✓ “As shown in Figure 1c, overall usage peaked at 55% of treated workers in the first weeks of the study as workers explored the new tool and, at some firms, participated in introductory training sessions.” — peak usage rate in treatment arm
- p. 4 ✓ “Our regressions for Word-based outcomes limit the sample to the 2,525 study participants who used Word regularly in the pre-period (39% of our primary analysis sample).” — sample size for Word outcomes
- p. 4 ✓ “For example, 80% of workers who used Copilot in Outlook in months 4-6 also used Copilot in Teams at least once in the same period.” — cross-application usage
- p. 4 ✓ “As shown in Figure 1d, usage rates varied widely and consistently across firms, with average usage rates among treated workers as low as 6.3% per week at one firm over the final 3 months of the study and as high as 70% at another.” — firm-level usage variation
- p. 4 ✓ “In telecommunications and technology firms, 45% of treated workers used Copilot each week, but only 25% did at construction and manufacturing firms (see Figure 1b).” — industry-level usage variation
- p. 6 ✓ “Because 80% of treated individuals used Copilot at least once in this period, most of the variation is on the intensive margin.” — proportion of treated using Copilot
- p. 6 ✓ “As shown in the first column of Table 1, individual pre-experiment activity in Outlook, Teams, and Word explains only 9.2% of the variation in Copilot adoption for all treated workers in months 4-6.” — R-squared for individual activity predicting adoption
- p. 6 ✓ “The .013 coefficient implies that moving from no coworkers with Copilot to the median of 11.9% increases the predicted share of Copilot usage weeks by 0.15 percentage points.” — effect size of coworkers on adoption
- p. 6 ✓ “They explain 8.7% of the variation in adoption alone, with explanatory power loading on similar behaviors, and 12% with the individual-level 6The .013 coefficient” — R-squared for firm-level averages
- p. 7 ✓ “Combining the two sets of predictors explains 21% of the variation in adoption rates (Column 6).” — combined predictive power
- p. 7 ✓ “As suggested by Figure 1, industry fixed effects (Column 7) explain only 2.9% of the variation, far less than firm fixed effects.” — R-squared for industry fixed effects
- p. 7 ✓ “Industry fixed effects and indicators for the month each firm entered the study explains 8% of the variation (Column 8).” — R-squared for industry and start month
- p. 7 ✓ “Together, these factors explain 15% of the variation in Copilot use, still less than firm fixed effects alone.” — R-squared for individual and observable firm characteristics
- p. 8 ✓ “In the pre-period, the average worker spent 11.7 hours per week reading and responding to emails.” — baseline email time
- p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” — reduction in email session time
- p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%), while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” — reduction in sessions and increase in email-free blocks
- p. 8 ✓ “The ITT results rule out effect sizes outside of the interval between -0.01 and 0.21 hours for Teams meetings relative to a mean of 5.22 hours per week.” — confidence interval for Teams meeting effect
- p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week, an 8.6% increase from a small pre-period mean, but this effect just misses statistical significance using the sharpened q-values.” — effect on Word session time
- p. 10 ✓ “Across applications, the last row of the table shows workers spent a quarter of an hour less per week working outside of their modal work hours, a 9% reduction, with somewhat larger time savings in after-hours email work.” — reduction in after-hours work
- p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE are only modestly different than the full average treatment effects in Table 2 (-1.65 and -1.18 hours for the most and least affected workers) and we cannot reject that treatment effects for these two groups are equal.” — heterogeneity in treatment effects
- p. 10 ✓ “In addition to consolidating their email work into fewer sessions per week, we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2) 13 with no increase in their time spent per email (in Appendix Table D.2 we rule out increases larger than 1.2” — effect on emails read and time per email
- p. 10 ✓ “Table 2 shows no significant changes in the number of unique threads replied to or in the time from delivery to reply (we can rule out effect sizes greater than 3.4% of the mean in the ITT estimates for email threads and greater than 4.1% of the mean for reductions in time to reply to emails), suggesting that workers were not ignoring their inboxes or missing emails that required a reply.” — bounds on effects for email responsiveness
- p. 12 ✓ “However, we find no evidence for these kinds of changes for Teams tasks in Table 2 (we can rule out increases in the number of meetings greater than 4.6%).” — bounds on meetings effect
- p. 12 ✓ “As shown in Appendix Table D.2, we find one statistically significant compositional change: a small (0.06 to 0.085 per week) increase in the count of short meetings with many participants.” — effect on short, large meetings
- p. 12 ✓ “Regular Word users with Copilot completed their documents more quickly, consistent with Noy and Zhang (2023), but the ITT point estimate is a savings of only 2% of the pre-period mean, and we cannot rule out that document time to complete increased by as much as 7%.” — bounds on document completion time
- p. 12 ✓ “We estimate that Copilot use also slightly increased the total Word documents authored by the studied workers (we can rule out increases larger than 11% of the pre-period mean and cannot rule out no change).” — bounds on total documents authored
- p. 12 ✓ “Time to complete fell the most for collaborative documents (over 2 days, or a 17% reduction), however even these effects are not statistically significant using the sharpened q-values.” — effect on collaborative document time
- p. 12 ✓ “As shown in Appendix Figure B.1, 30% of studied workers have at least one treated coworker during the post-period.” — exposure to treated coworkers
- p. 14 ✓ “The point estimates suggest some modest benefits to gaining access to the new tool along with colleagues, treated workers with treated colleagues save 50% more time on email, but again these effects are imprecisely estimated and, with the sharpened q values, we cannot rule out zero differences in effect.” — interaction effect of own and coworker treatment
- p. 14 ✓ “Using that approach, reported in Appendix Table D.5, we also detect little difference in treatment effects by whether our studied workers had an above or below median share (11.9%) of close coworkers with access to Copilot.” — network saturation thresholds
- p. 14 ✓ “However, even our “high saturation” teams had, on average, only 39% of coworkers with access to Copilot, so we may simply be unable to detect team-level effects from this experimental design.” — limitation of saturation levels

## c. The estimates mapped to the estimands

### E_O1_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_T2_OLS_OLS | main | Table 2, col OLS (SE), row Outlook total session time | OLS intent-to-treat |  | 11.65 | 6.81 |  |  |  | 250145 | -1.37** | -1.37 | regression_coefficient | hours | 0.13 |  |  |  |  | individual | p. 9 ✓ “Outlook total session time 11.65 -1.37** -2.03** 6441 250145” | p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” |
| E_O1_T2_OLS_IV | supporting | Table 2, col IV (SE), row Outlook total session time | IV Local Average Treatment Effect |  | 11.65 | 6.81 |  |  |  | 250145 | -2.03** | -2.03 | regression_coefficient | hours | 0.19 |  |  |  |  | individual | p. 9 ✓ “Outlook total session time 11.65 -1.37** -2.03** 6441 250145” | p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” |

*Why E_O1_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O1_T2_IV — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at months 4-6

*No estimate mapped.*

### E_O1_D1_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at all post-period weeks

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_D1_OLS_OLS | robustness | Table D.1, col All-months OLS (SE), row Outlook total session time | OLS intent-to-treat, all post-period weeks |  | 11.65 | 6.81 |  |  |  | 313461 | -1.29 | -1.29 | regression_coefficient | hours | 0.1 |  |  |  |  |  | p. 28 ✓ “Outlook total session time 11.65 -1.29 -1.91 6441 313461” |  |
| E_O1_D1_OLS_IV | robustness | Table D.1, col All-months IV (SE), row Outlook total session time | IV Local Average Treatment Effect, all post-period weeks |  | 11.65 | 6.81 |  |  |  | 313461 | -1.91 | -1.91 | regression_coefficient | hours | 0.15 |  |  |  |  |  | p. 28 ✓ “Outlook total session time 11.65 -1.29 -1.91 6441 313461” |  |

### E_O1_D1_IV — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for full sample, at all post-period weeks

*No estimate mapped.*

### E_O1_D5_Below_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for below-median share of close coworkers with Copilot, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_D5_Below_OLS_OLS | robustness | Table D.5, col OLS (SE) Below, row Outlook total session time | OLS intent-to-treat, below-median share of close coworkers with Copilot |  | 11.4 | 7.22 |  |  |  | 115641 | -1.30** | -1.3 | regression_coefficient | hours | 0.19 |  |  |  |  | individual | p. 32 ✓ “Outlook total session time 11.40 11.88 -1.30** -0.17 -1.70** -0.69* 115641 134504” |  |
| E_O1_D5_Below_OLS_IV | robustness | Table D.5, col IV (SE) Below, row Outlook total session time | IV Local Average Treatment Effect, below-median share of close coworkers with Copilot |  | 11.4 | 7.22 |  |  |  | 115641 | -1.70** | -1.7 | regression_coefficient | hours | 0.24 |  |  |  |  | individual | p. 32 ✓ “Outlook total session time 11.40 11.88 -1.30** -0.17 -1.70** -0.69* 115641 134504” |  |

### E_O1_D5_Above_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for above-median share of close coworkers with Copilot, at months 4-6

*No estimate mapped.*

### E_O1_T3_Direct — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for controlling for treated coworker, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_T3_Direct_OLS | supporting | Table 3, col Direct treatment (SE), row Outlook total session time | OLS controlling for treated coworker |  |  |  |  |  |  |  | -1.26** | -1.26 | regression_coefficient | hours | 0.16 |  |  |  |  |  | p. 13 ✓ “Outlook total session time -1.26** -0.37 -0.29 (0.16) (0.17) (0.26” |  |

### E_O1_T3_Team — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for teammate treatment, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_T3_Team_OLS | supporting | Table 3, col Teammate treatment (SE), row Outlook total session time | OLS teammate treatment |  |  |  |  |  |  |  | -0.37 | -0.37 | regression_coefficient | hours | 0.17 |  |  |  |  |  | p. 13 ✓ “Outlook total session time -1.26** -0.37 -0.29 (0.16) (0.17) (0.26” |  |

### E_O1_D4_EN_Most — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for Elastic Net 20% Most affected, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_D4_EN_Most_BLP | robustness | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time | Elastic Net ATE for top quintile proxy CATE |  |  |  |  |  |  |  | -1.649 | -1.649 | regression_coefficient | hours |  | [-3.09, -0.251] | 0.021 | [0.021] |  |  | p. 31 ✗ “Outlook total session time -1.649 (-3.090, -0.251) [0.021] -1.177 (-2.24, -0.139) [0.027] 0.532 (-1.187, 2.255) [0.551] -1.467 (-2.741, -0.213) [0.022] -1.029 (-2.165, 0.106) [0.075] 0.466 (-1.279, 2.197) [0.505]” | p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE are only modestly different than the full average treatment effects in Table 2 (-1.65 and -1.18 hours for the most and least affected workers)...” |

### E_O1_D4_EN_Least — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook total session time, for Elastic Net 20% Least affected, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_D4_EN_Least_BLP | robustness | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time | Elastic Net ATE for bottom quintile proxy CATE |  |  |  |  |  |  |  | -1.177 | -1.177 | regression_coefficient | hours |  | [-2.24, -0.139] | 0.027 | [0.027] |  |  | p. 31 ✗ “Outlook total session time -1.649 (-3.090, -0.251) [0.021] -1.177 (-2.24, -0.139) [0.027] 0.532 (-1.187, 2.255) [0.551] -1.467 (-2.741, -0.213) [0.022] -1.029 (-2.165, 0.106) [0.075] 0.466 (-1.279, 2.197) [0.505]” | p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE are only modestly different than the full average treatment effects in Table 2 (-1.65 and -1.18 hours for the most and least affected workers)...” |

### E_O2_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook sessions, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O2_T2_OLS_OLS | main | Table 2, col OLS (SE), row Outlook sessions | OLS intent-to-treat |  | 31.67 | 11.08 |  |  |  | 250145 | -3.56** | -3.56 | regression_coefficient | count | 0.3 |  |  |  |  | individual | p. 9 ✓ “Outlook sessions 31.67 -3.56** -5.30** 6441 250145” | p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%)...” |
| E_O2_T2_OLS_IV | supporting | Table 2, col IV (SE), row Outlook sessions | IV Local Average Treatment Effect |  | 31.67 | 11.08 |  |  |  | 250145 | -5.30** | -5.3 | regression_coefficient | count | 0.44 |  |  |  |  | individual | p. 9 ✓ “Outlook sessions 31.67 -3.56** -5.30** 6441 250145” | p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%)...” |

*Why E_O2_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O3_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Email-free work time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O3_T2_OLS_OLS | main | Table 2, col OLS (SE), row Email-free work time | OLS intent-to-treat |  | 26.18 | 6.77 |  |  |  | 250145 | 1.48** | 1.48 | regression_coefficient | hours | 0.14 |  |  |  |  | individual | p. 9 ✓ “Email-free work time 26.18 1.48** 2.20** 6441 250145” | p. 8 ✓ “...while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” |
| E_O3_T2_OLS_IV | supporting | Table 2, col IV (SE), row Email-free work time | IV Local Average Treatment Effect |  | 26.18 | 6.77 |  |  |  | 250145 | 2.20** | 2.2 | regression_coefficient | hours | 0.21 |  |  |  |  | individual | p. 9 ✓ “Email-free work time 26.18 1.48** 2.20** 6441 250145” | p. 8 ✓ “...while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” |

*Why E_O3_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O4_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Outlook out-of-hours session time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O4_T2_OLS_OLS | main | Table 2, col OLS (SE), row Outlook out-of-hours session time | OLS intent-to-treat |  | 2.19 | 1.84 |  |  |  | 250145 | -0.33** | -0.33 | regression_coefficient | hours | 0.038 |  |  |  |  | individual | p. 9 ✓ “Outlook out-of-hours session time 2.19 -0.33** -0.49** 6441 250145” |  |
| E_O4_T2_OLS_IV | supporting | Table 2, col IV (SE), row Outlook out-of-hours session time | IV Local Average Treatment Effect |  | 2.19 | 1.84 |  |  |  | 250145 | -0.49** | -0.49 | regression_coefficient | hours | 0.057 |  |  |  |  | individual | p. 9 ✓ “Outlook out-of-hours session time 2.19 -0.33** -0.49** 6441 250145” |  |

*Why E_O4_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O5_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Emails read, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O5_T2_OLS_OLS | main | Table 2, col OLS (SE), row Emails read | OLS intent-to-treat |  | 160.83 | 117.74 |  |  |  | 223702 | -6.69** | -6.69 | regression_coefficient | count | 1.62 |  |  |  |  | individual | p. 9 ✓ “Emails read 160.83 -6.69** -10.02** 6387 223702” | p. 10 ✓ “...we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2)” |
| E_O5_T2_OLS_IV | supporting | Table 2, col IV (SE), row Emails read | IV Local Average Treatment Effect |  | 160.83 | 117.74 |  |  |  | 223702 | -10.02** | -10.02 | regression_coefficient | count | 2.43 |  |  |  |  | individual | p. 9 ✓ “Emails read 160.83 -6.69** -10.02** 6387 223702” | p. 10 ✓ “...we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2)” |

*Why E_O5_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O6_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Unique email threads replied to, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O6_T2_OLS_OLS | main | Table 2, col OLS (SE), row Unique email threads replied to | OLS intent-to-treat |  | 14.51 | 14.17 |  |  |  | 267887 | -0.16 | -0.16 | regression_coefficient | count | 0.17 |  |  |  |  | individual | p. 9 ✓ “Unique email threads replied to 14.51 -0.16 -0.24 6441 267887” |  |
| E_O6_T2_OLS_IV | supporting | Table 2, col IV (SE), row Unique email threads replied to | IV Local Average Treatment Effect |  | 14.51 | 14.17 |  |  |  | 267887 | -0.24 | -0.24 | regression_coefficient | count | 0.25 |  |  |  |  | individual | p. 9 ✓ “Unique email threads replied to 14.51 -0.16 -0.24 6441 267887” |  |

*Why E_O6_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O7_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Time to reply from email delivery, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O7_T2_OLS_OLS | main | Table 2, col OLS (SE), row Time to reply from email delivery | OLS intent-to-treat |  | 16.55 | 5.34 |  |  |  | 235121 | -0.33 | -0.33 | regression_coefficient | hours | 0.17 |  |  |  |  | individual | p. 9 ✓ “Time to reply from email delivery 16.55 -0.33 -0.47 6432 235121” |  |
| E_O7_T2_OLS_IV | supporting | Table 2, col IV (SE), row Time to reply from email delivery | IV Local Average Treatment Effect |  | 16.55 | 5.34 |  |  |  | 235121 | -0.47 | -0.47 | regression_coefficient | hours | 0.24 |  |  |  |  | individual | p. 9 ✓ “Time to reply from email delivery 16.55 -0.33 -0.47 6432 235121” |  |

*Why E_O7_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O8_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Teams meeting time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O8_T2_OLS_OLS | main | Table 2, col OLS (SE), row Teams meeting time | OLS intent-to-treat |  | 5.22 | 3.65 |  |  |  | 155003 | 0.10 | 0.1 | regression_coefficient | hours | 0.054 |  |  |  |  | individual | p. 9 ✓ “Teams meeting time 5.22 0.10 0.14 6170 155003” |  |
| E_O8_T2_OLS_IV | supporting | Table 2, col IV (SE), row Teams meeting time | IV Local Average Treatment Effect |  | 5.22 | 3.65 |  |  |  | 155003 | 0.14 | 0.14 | regression_coefficient | hours | 0.076 |  |  |  |  | individual | p. 9 ✓ “Teams meeting time 5.22 0.10 0.14 6170 155003” |  |

*Why E_O8_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O9_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Total Teams meetings attended, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O9_T2_OLS_OLS | main | Table 2, col OLS (SE), row Total Teams meetings attended | OLS intent-to-treat |  | 9.93 | 6.93 |  |  |  | 253723 | 0.24 | 0.24 | regression_coefficient | count | 0.11 |  |  |  |  | individual | p. 9 ✓ “Total Teams meetings attended 9.93 0.24 0.34 6170 253723” |  |
| E_O9_T2_OLS_IV | supporting | Table 2, col IV (SE), row Total Teams meetings attended | IV Local Average Treatment Effect |  | 9.93 | 6.93 |  |  |  | 253723 | 0.34 | 0.34 | regression_coefficient | count | 0.15 |  |  |  |  | individual | p. 9 ✓ “Total Teams meetings attended 9.93 0.24 0.34 6170 253723” |  |

*Why E_O9_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O10_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Share of mtgs. attended early/late (%), for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O10_T2_OLS_OLS | main | Table 2, col OLS (SE), row Share of mtgs. attended early/late (%) | OLS intent-to-treat |  | 30.65 | 11.94 |  |  |  | 128660 | 0.019 | 0.019 | regression_coefficient | percent | 0.27 |  |  |  |  | individual | p. 9 ✓ “Share of mtgs. attended early/late (%) 30.65 0.019 0.026 6086 128660” |  |
| E_O10_T2_OLS_IV | supporting | Table 2, col IV (SE), row Share of mtgs. attended early/late (%) | IV Local Average Treatment Effect |  | 30.65 | 11.94 |  |  |  | 128660 | 0.026 | 0.026 | regression_coefficient | percent | 0.37 |  |  |  |  | individual | p. 9 ✓ “Share of mtgs. attended early/late (%) 30.65 0.019 0.026 6086 128660” |  |

*Why E_O10_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O11_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Recurring Teams meeting time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O11_T2_OLS_OLS | main | Table 2, col OLS (SE), row Recurring Teams meeting time | OLS intent-to-treat |  | 2.32 | 1.93 |  |  |  | 202314 | 0.037 | 0.037 | regression_coefficient | hours | 0.029 |  |  |  |  | individual | p. 9 ✓ “Recurring Teams meeting time 2.32 0.037 0.052 6170 202314” |  |
| E_O11_T2_OLS_IV | supporting | Table 2, col IV (SE), row Recurring Teams meeting time | IV Local Average Treatment Effect |  | 2.32 | 1.93 |  |  |  | 202314 | 0.052 | 0.052 | regression_coefficient | hours | 0.041 |  |  |  |  | individual | p. 9 ✓ “Recurring Teams meeting time 2.32 0.037 0.052 6170 202314” |  |

*Why E_O11_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O12_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Word total session time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O12_T2_OLS_OLS | main | Table 2, col OLS (SE), row Word total session time | OLS intent-to-treat |  | 1.63 | 1.58 |  |  |  | 104913 | 0.14 | 0.14 | regression_coefficient | hours | 0.065 |  |  |  |  | individual | p. 9 ✓ “Word total session time 1.63 0.14 0.19 2525 104913” | p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week...” |
| E_O12_T2_OLS_IV | supporting | Table 2, col IV (SE), row Word total session time | IV Local Average Treatment Effect |  | 1.63 | 1.58 |  |  |  | 104913 | 0.19 | 0.19 | regression_coefficient | hours | 0.089 |  |  |  |  | individual | p. 9 ✓ “Word total session time 1.63 0.14 0.19 2525 104913” | p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week...” |

*Why E_O12_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O13_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Avg. document time to complete, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O13_T2_OLS_OLS | main | Table 2, col OLS (SE), row Avg. document time to complete | OLS intent-to-treat |  | 186.54 | 94.2 |  |  |  | 29683 | -3.98 | -3.98 | regression_coefficient | hours | 8.96 |  |  |  |  | individual | p. 9 ✓ “Avg. document time to complete 186.54 -3.98 -5.27 2521 29683” | p. 12 ✓ “...but the ITT point estimate is a savings of only 2% of the pre-period mean...” |
| E_O13_T2_OLS_IV | supporting | Table 2, col IV (SE), row Avg. document time to complete | IV Local Average Treatment Effect |  | 186.54 | 94.2 |  |  |  | 29683 | -5.27 | -5.27 | regression_coefficient | hours | 11.86 |  |  |  |  | individual | p. 9 ✓ “Avg. document time to complete 186.54 -3.98 -5.27 2521 29683” |  |

*Why E_O13_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O14_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Avg. collaborative document TTC, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O14_T2_OLS_OLS | main | Table 2, col OLS (SE), row Avg. collaborative document TTC | OLS intent-to-treat |  | 287.85 | 127.78 |  |  |  | 8700 | -48.03 | -48.03 | regression_coefficient | hours | 21.5 |  |  |  |  | individual | p. 9 ✓ “Avg. collaborative document TTC 287.85 -48.03 -60.56 1763 8700” | p. 12 ✓ “Time to complete fell the most for collaborative documents (over 2 days, or a 17% reduction)...” |
| E_O14_T2_OLS_IV | supporting | Table 2, col IV (SE), row Avg. collaborative document TTC | IV Local Average Treatment Effect |  | 287.85 | 127.78 |  |  |  | 8700 | -60.56 | -60.56 | regression_coefficient | hours | 27.17 |  |  |  |  | individual | p. 9 ✓ “Avg. collaborative document TTC 287.85 -48.03 -60.56 1763 8700” |  |

*Why E_O14_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O15_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Avg. non-collaborative document TTC, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O15_T2_OLS_OLS | main | Table 2, col OLS (SE), row Avg. non-collaborative document TTC | OLS intent-to-treat |  | 158.07 | 89.13 |  |  |  | 25252 | 0.16 | 0.16 | regression_coefficient | hours | 9.07 |  |  |  |  | individual | p. 9 ✓ “Avg. non-collaborative document TTC 158.07 0.16 0.22 2506 25252” |  |
| E_O15_T2_OLS_IV | supporting | Table 2, col IV (SE), row Avg. non-collaborative document TTC | IV Local Average Treatment Effect |  | 158.07 | 89.13 |  |  |  | 25252 | 0.22 | 0.22 | regression_coefficient | hours | 12.02 |  |  |  |  | individual | p. 9 ✓ “Avg. non-collaborative document TTC 158.07 0.16 0.22 2506 25252” |  |

*Why E_O15_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O16_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Completed documents, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O16_T2_OLS_OLS | main | Table 2, col OLS (SE), row Completed documents | OLS intent-to-treat |  | 0.76 | 0.8 |  |  |  | 77138 | 0.029 | 0.029 | regression_coefficient | count | 0.025 |  |  |  |  | individual | p. 9 ✓ “Completed documents 0.76 0.029 0.039 2525 77138” |  |
| E_O16_T2_OLS_IV | supporting | Table 2, col IV (SE), row Completed documents | IV Local Average Treatment Effect |  | 0.76 | 0.8 |  |  |  | 77138 | 0.039 | 0.039 | regression_coefficient | count | 0.035 |  |  |  |  | individual | p. 9 ✓ “Completed documents 0.76 0.029 0.039 2525 77138” |  |

*Why E_O16_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O17_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Completed collaborative documents, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O17_T2_OLS_OLS | main | Table 2, col OLS (SE), row Completed collaborative documents | OLS intent-to-treat |  | 0.14 | 0.21 |  |  |  | 77138 | 0.011 | 0.011 | regression_coefficient | count | 0.0072 |  |  |  |  | individual | p. 9 ✓ “Completed collaborative documents 0.14 0.011 0.015 2525 77138” |  |
| E_O17_T2_OLS_IV | supporting | Table 2, col IV (SE), row Completed collaborative documents | IV Local Average Treatment Effect |  | 0.14 | 0.21 |  |  |  | 77138 | 0.015 | 0.015 | regression_coefficient | count | 0.0098 |  |  |  |  | individual | p. 9 ✓ “Completed collaborative documents 0.14 0.011 0.015 2525 77138” |  |

*Why E_O17_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O18_T2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Total out-of-hours session time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O18_T2_OLS_OLS | main | Table 2, col OLS (SE), row Total out-of-hours session time | OLS intent-to-treat |  | 2.72 | 2.16 |  |  |  | 244944 | -0.25** | -0.25 | regression_coefficient | hours | 0.05 |  |  |  |  | individual | p. 9 ✓ “Total out-of-hours session time 2.72 -0.25** -0.36** 6304 244944” | p. 2 ✓ “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%)...” |
| E_O18_T2_OLS_IV | supporting | Table 2, col IV (SE), row Total out-of-hours session time | IV Local Average Treatment Effect |  | 2.72 | 2.16 |  |  |  | 244944 | -0.36** | -0.36 | regression_coefficient | hours | 0.075 |  |  |  |  | individual | p. 9 ✓ “Total out-of-hours session time 2.72 -0.25** -0.36** 6304 244944” |  |

*Why E_O18_T2_OLS_OLS is the main estimate:* The paper leads with the ITT (OLS) estimates in the main results section.

### E_O19_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Total emails in email threads replied to, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O19_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Total emails in email threads replied to | OLS intent-to-treat |  | 3.86 | 0.84 |  |  |  | 235121 | -0.019 | -0.019 | regression_coefficient | count | 0.018 |  |  |  |  | individual | p. 29 ✓ “Total emails in email threads replied to 3.86 -0.019 -0.027 6432 235121” |  |
| E_O19_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Total emails in email threads replied to | IV Local Average Treatment Effect |  | 3.86 | 0.84 |  |  |  | 235121 | -0.027 | -0.027 | regression_coefficient | count | 0.026 |  |  |  |  | individual | p. 29 ✓ “Total emails in email threads replied to 3.86 -0.019 -0.027 6432 235121” |  |

### E_O20_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Average email read duration (s), for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O20_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Average email read duration (s) | OLS intent-to-treat |  | 83.73 | 64.28 |  |  |  | 223680 | -1.82 | -1.82 | regression_coefficient | seconds | 1.26 |  |  |  |  | individual | p. 29 ✓ “Average email read duration (s) 83.73 -1.82 -2.72 6387 223680” |  |
| E_O20_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Average email read duration (s) | IV Local Average Treatment Effect |  | 83.73 | 64.28 |  |  |  | 223680 | -2.72 | -2.72 | regression_coefficient | seconds | 1.89 |  |  |  |  | individual | p. 29 ✓ “Average email read duration (s) 83.73 -1.82 -2.72 6387 223680” |  |

### E_O21_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Total recurring meetings, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O21_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Total recurring meetings | OLS intent-to-treat |  | 4.13 | 3.45 |  |  |  | 202314 | 0.11 | 0.11 | regression_coefficient | count | 0.051 |  |  |  |  | individual | p. 29 ✓ “Total recurring meetings 4.13 0.11 0.16 6170 202314” |  |
| E_O21_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Total recurring meetings | IV Local Average Treatment Effect |  | 4.13 | 3.45 |  |  |  | 202314 | 0.16 | 0.16 | regression_coefficient | count | 0.071 |  |  |  |  | individual | p. 29 ✓ “Total recurring meetings 4.13 0.11 0.16 6170 202314” |  |

### E_O22_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Big, short meetings, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O22_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Big, short meetings | OLS intent-to-treat |  | 1.08 | 1.26 |  |  |  | 202314 | 0.061* | 0.061 | regression_coefficient | count | 0.021 |  |  |  |  | individual | p. 29 ✓ “Big, short meetings 1.08 0.061* 0.085* 6170 202314” | p. 12 ✓ “...we find one statistically significant compositional change: a small (0.06 to 0.085 per week) increase in the count of short meetings with many participants.” |
| E_O22_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Big, short meetings | IV Local Average Treatment Effect |  | 1.08 | 1.26 |  |  |  | 202314 | 0.085* | 0.085 | regression_coefficient | count | 0.03 |  |  |  |  | individual | p. 29 ✓ “Big, short meetings 1.08 0.061* 0.085* 6170 202314” | p. 12 ✓ “...we find one statistically significant compositional change: a small (0.06 to 0.085 per week) increase in the count of short meetings with many participants.” |

### E_O23_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Big, long meetings, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O23_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Big, long meetings | OLS intent-to-treat |  | 0.9 | 0.78 |  |  |  | 202314 | 0.024 | 0.024 | regression_coefficient | count | 0.013 |  |  |  |  | individual | p. 29 ✓ “Big, long meetings 0.90 0.024 0.034 6170 202314” |  |
| E_O23_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Big, long meetings | IV Local Average Treatment Effect |  | 0.9 | 0.78 |  |  |  | 202314 | 0.034 | 0.034 | regression_coefficient | count | 0.019 |  |  |  |  | individual | p. 29 ✓ “Big, long meetings 0.90 0.024 0.034 6170 202314” |  |

### E_O24_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Small, short meetings, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O24_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Small, short meetings | OLS intent-to-treat |  | 6.73 | 4.63 |  |  |  | 202314 | 0.13 | 0.13 | regression_coefficient | count | 0.07 |  |  |  |  | individual | p. 29 ✓ “Small, short meetings 6.73 0.13 0.18 6170 202314” |  |
| E_O24_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Small, short meetings | IV Local Average Treatment Effect |  | 6.73 | 4.63 |  |  |  | 202314 | 0.18 | 0.18 | regression_coefficient | count | 0.098 |  |  |  |  | individual | p. 29 ✓ “Small, short meetings 6.73 0.13 0.18 6170 202314” |  |

### E_O25_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Small, long meetings, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O25_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Small, long meetings | OLS intent-to-treat |  | 1.21 | 0.98 |  |  |  | 202314 | 0.0011 | 0.0011 | regression_coefficient | count | 0.018 |  |  |  |  | individual | p. 29 ✓ “Small, long meetings 1.21 0.0011 0.0015 6170 202314” |  |
| E_O25_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Small, long meetings | IV Local Average Treatment Effect |  | 1.21 | 0.98 |  |  |  | 202314 | 0.0015 | 0.0015 | regression_coefficient | count | 0.024 |  |  |  |  | individual | p. 29 ✓ “Small, long meetings 1.21 0.0011 0.0015 6170 202314” |  |

### E_O26_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Teams out-of-hours meeting time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O26_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Teams out-of-hours meeting time | OLS intent-to-treat |  | 0.36 | 0.5 |  |  |  | 239620 | 0.0087 | 0.0087 | regression_coefficient | hours | 0.019 |  |  |  |  | individual | p. 29 ✓ “Teams out-of-hours meeting time 0.36 0.0087 0.012 5850 239620” |  |
| E_O26_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Teams out-of-hours meeting time | IV Local Average Treatment Effect |  | 0.36 | 0.5 |  |  |  | 239620 | 0.012 | 0.012 | regression_coefficient | hours | 0.027 |  |  |  |  | individual | p. 29 ✓ “Teams out-of-hours meeting time 0.36 0.0087 0.012 5850 239620” |  |

### E_O27_D2_OLS — In Knowledge work using Microsoft 365, Copilot versus Control on Word out-of-hours session time, for full sample, at months 4-6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_O27_D2_OLS_OLS | robustness | Table D.2, col OLS (SE), row Word out-of-hours session time | OLS intent-to-treat |  | 0.33 | 0.39 |  |  |  | 101985 | 0.037 | 0.037 | regression_coefficient | hours | 0.025 |  |  |  |  | individual | p. 29 ✓ “Word out-of-hours session time 0.33 0.037 0.051 2459 101985” |  |
| E_O27_D2_OLS_IV | robustness | Table D.2, col IV (SE), row Word out-of-hours session time | IV Local Average Treatment Effect |  | 0.33 | 0.39 |  |  |  | 101985 | 0.051 | 0.051 | regression_coefficient | hours | 0.034 |  |  |  |  | individual | p. 29 ✓ “Word out-of-hours session time 0.33 0.037 0.051 2459 101985” |  |

### Estimands without a number

- E_O1_T2_IV: Grouped under E_O1_T2_OLS as it has the same task, arm, reference arm, outcome, subgroup, and horizon.
- E_O1_D1_IV: Grouped under E_O1_D1_OLS as it has the same task, arm, reference arm, outcome, subgroup, and horizon.
- E_O1_D5_Above_OLS: Table D.5 prints OLS Below and OLS ∆(Above) (the difference), but does not print the estimate for Above directly. Since nothing is computed or derived, no printed number matches this estimand.

### Effect estimates in the exhibits that belong to no estimand

- Table D.1, Rows 'Outlook sessions' to 'Total out-of-hours session time', columns 'All-months OLS' and 'All-months IV': Treatment effect on all other outcomes for all post-period weeks horizon
- Table D.5, Rows 'Outlook sessions' to 'Total out-of-hours session time', columns 'OLS Below' and 'IV Below': Treatment effect on all other outcomes for the below-median close coworkers subgroup
- Table D.5, All rows, columns 'OLS ∆(Above)' and 'IV ∆(Above)': Difference in treatment effects between above-median and below-median subgroups
- Table 3, Rows 'Outlook sessions' to 'Total out-of-hours session time', columns 'Direct treatment' and 'Teammate treatment': Direct and teammate treatment spillover effects on all other outcomes
- Table 3, All rows, column 'Direct × Teammate treatment': Interaction effect of direct and teammate treatment
- Table D.4, Panel (a), all columns: Best linear predictors of CATEs by proxy CATEs
- Table D.4, Panel (b), columns 'Elastic Net Difference', 'Neural Net 20% Most (G5)', 'Neural Net 20% Least (G1)', 'Neural Net Difference': Other group-average treatment effects and their differences
- Table D.3, All rows and columns: Reduced form correlations of outcomes with endogenous application-specific Copilot use

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["experimental_data", "private_admin_data", "ai_usage_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 1 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 1 ✓) |
| period_end_month | 10 |
| sample_size | 7137 (p. 3 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study was conducted across multiple firms and utilized telemetry data from Microsoft 365 to measure behavior change among knowledge workers randomly assigned access to Copilot." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Knowledge work using Microsoft 365" |
| task_label | "other" [proposed: General knowledge work] (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Workers engaged in their normal daily work across Microsoft 365 applications." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "workers" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "working with current technologies without Copilot" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Copilot" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "workers" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "access to Microsoft 365 Copilot" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 91 result row(s) (29 reference-arm rows, 36 marked main). Quotes found: 192/196.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Outlook total session time | full sample | months 4-6 | reference | ✓ |  | 11.65 | 6.81 |  |  |  | Table 2, col OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | full sample | months 4-6 | main | ✓ |  |  |  | -1.37** | 0.13 |  | Table 2, col OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | full sample | months 4-6 | supporting |  |  |  |  | -2.03** | 0.19 |  | Table 2, col IV (SE), row Outlook total session time |
| T1 | C |  | Outlook sessions | full sample | months 4-6 | reference | ✓ |  | 31.67 | 11.08 |  |  |  | Table 2, col OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | full sample | months 4-6 | main | ✓ |  |  |  | -3.56** | 0.3 |  | Table 2, col OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | full sample | months 4-6 | supporting |  |  |  |  | -5.30** | 0.44 |  | Table 2, col IV (SE), row Outlook sessions |
| T1 | C |  | Email-free work time | full sample | months 4-6 | reference | ✓ |  | 26.18 | 6.77 |  |  |  | Table 2, col OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | full sample | months 4-6 | main | ✓ |  |  |  | 1.48** | 0.14 |  | Table 2, col OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | full sample | months 4-6 | supporting |  |  |  |  | 2.20** | 0.21 |  | Table 2, col IV (SE), row Email-free work time |
| T1 | C |  | Outlook out-of-hours session time | full sample | months 4-6 | reference | ✓ |  | 2.19 | 1.84 |  |  |  | Table 2, col OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | full sample | months 4-6 | main | ✓ |  |  |  | -0.33** | 0.038 |  | Table 2, col OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | full sample | months 4-6 | supporting |  |  |  |  | -0.49** | 0.057 |  | Table 2, col IV (SE), row Outlook out-of-hours session time |
| T1 | C |  | Emails read | full sample | months 4-6 | reference | ✓ |  | 160.83 | 117.74 |  |  |  | Table 2, col OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | full sample | months 4-6 | main | ✓ |  |  |  | -6.69** | 1.62 |  | Table 2, col OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | full sample | months 4-6 | supporting |  |  |  |  | -10.02** | 2.43 |  | Table 2, col IV (SE), row Emails read |
| T1 | C |  | Unique email threads replied to | full sample | months 4-6 | reference | ✓ |  | 14.51 | 14.17 |  |  |  | Table 2, col OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | full sample | months 4-6 | main | ✓ |  |  |  | -0.16 | 0.17 |  | Table 2, col OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | full sample | months 4-6 | supporting |  |  |  |  | -0.24 | 0.25 |  | Table 2, col IV (SE), row Unique email threads replied to |
| T1 | C |  | Time to reply from email delivery | full sample | months 4-6 | reference | ✓ |  | 16.55 | 5.34 |  |  |  | Table 2, col OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | full sample | months 4-6 | main | ✓ |  |  |  | -0.33 | 0.17 |  | Table 2, col OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | full sample | months 4-6 | supporting |  |  |  |  | -0.47 | 0.24 |  | Table 2, col IV (SE), row Time to reply from email delivery |
| T1 | C |  | Teams meeting time | full sample | months 4-6 | reference | ✓ |  | 5.22 | 3.65 |  |  |  | Table 2, col OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | full sample | months 4-6 | main | ✓ |  |  |  | 0.10 | 0.054 |  | Table 2, col OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | full sample | months 4-6 | supporting |  |  |  |  | 0.14 | 0.076 |  | Table 2, col IV (SE), row Teams meeting time |
| T1 | C |  | Total Teams meetings attended | full sample | months 4-6 | reference | ✓ |  | 9.93 | 6.93 |  |  |  | Table 2, col OLS (SE), row Total Teams meetings attended |
| T1 | T1 | C | Total Teams meetings attended | full sample | months 4-6 | main | ✓ |  |  |  | 0.24 | 0.11 |  | Table 2, col OLS (SE), row Total Teams meetings attended |
| T1 | T1 | C | Total Teams meetings attended | full sample | months 4-6 | supporting |  |  |  |  | 0.34 | 0.15 |  | Table 2, col IV (SE), row Total Teams meetings attended |
| T1 | C |  | Share of mtgs. attended early/late (%) | full sample | months 4-6 | reference | ✓ |  | 30.65 | 11.94 |  |  |  | Table 2, col OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | T1 | C | Share of mtgs. attended early/late (%) | full sample | months 4-6 | main | ✓ |  |  |  | 0.019 | 0.27 |  | Table 2, col OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | T1 | C | Share of mtgs. attended early/late (%) | full sample | months 4-6 | supporting |  |  |  |  | 0.026 | 0.37 |  | Table 2, col IV (SE), row Share of mtgs. attended early/late (%) |
| T1 | C |  | Recurring Teams meeting time | full sample | months 4-6 | reference | ✓ |  | 2.32 | 1.93 |  |  |  | Table 2, col OLS (SE), row Recurring Teams meeting time |
| T1 | T1 | C | Recurring Teams meeting time | full sample | months 4-6 | main | ✓ |  |  |  | 0.037 | 0.029 |  | Table 2, col OLS (SE), row Recurring Teams meeting time |
| T1 | T1 | C | Recurring Teams meeting time | full sample | months 4-6 | supporting |  |  |  |  | 0.052 | 0.041 |  | Table 2, col IV (SE), row Recurring Teams meeting time |
| T1 | C |  | Word total session time | full sample | months 4-6 | reference | ✓ |  | 1.63 | 1.58 |  |  |  | Table 2, col OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | full sample | months 4-6 | main | ✓ |  |  |  | 0.14 | 0.065 |  | Table 2, col OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | full sample | months 4-6 | supporting |  |  |  |  | 0.19 | 0.089 |  | Table 2, col IV (SE), row Word total session time |
| T1 | C |  | Avg. document time to complete | full sample | months 4-6 | reference | ✓ |  | 186.54 | 94.2 |  |  |  | Table 2, col OLS (SE), row Avg. document time to complete |
| T1 | T1 | C | Avg. document time to complete | full sample | months 4-6 | main | ✓ |  |  |  | -3.98 | 8.96 |  | Table 2, col OLS (SE), row Avg. document time to complete |
| T1 | T1 | C | Avg. document time to complete | full sample | months 4-6 | supporting |  |  |  |  | -5.27 | 11.86 |  | Table 2, col IV (SE), row Avg. document time to complete |
| T1 | C |  | Avg. collaborative document TTC | full sample | months 4-6 | reference | ✓ |  | 287.85 | 127.78 |  |  |  | Table 2, col OLS (SE), row Avg. collaborative document TTC |
| T1 | T1 | C | Avg. collaborative document TTC | full sample | months 4-6 | main | ✓ |  |  |  | -48.03 | 21.5 |  | Table 2, col OLS (SE), row Avg. collaborative document TTC |
| T1 | T1 | C | Avg. collaborative document TTC | full sample | months 4-6 | supporting |  |  |  |  | -60.56 | 27.17 |  | Table 2, col IV (SE), row Avg. collaborative document TTC |
| T1 | C |  | Avg. non-collaborative document TTC | full sample | months 4-6 | reference | ✓ |  | 158.07 | 89.13 |  |  |  | Table 2, col OLS (SE), row Avg. non-collaborative document TTC |
| T1 | T1 | C | Avg. non-collaborative document TTC | full sample | months 4-6 | main | ✓ |  |  |  | 0.16 | 9.07 |  | Table 2, col OLS (SE), row Avg. non-collaborative document TTC |
| T1 | T1 | C | Avg. non-collaborative document TTC | full sample | months 4-6 | supporting |  |  |  |  | 0.22 | 12.02 |  | Table 2, col IV (SE), row Avg. non-collaborative document TTC |
| T1 | C |  | Completed documents | full sample | months 4-6 | reference | ✓ |  | 0.76 | 0.8 |  |  |  | Table 2, col OLS (SE), row Completed documents |
| T1 | T1 | C | Completed documents | full sample | months 4-6 | main | ✓ |  |  |  | 0.029 | 0.025 |  | Table 2, col OLS (SE), row Completed documents |
| T1 | T1 | C | Completed documents | full sample | months 4-6 | supporting |  |  |  |  | 0.039 | 0.035 |  | Table 2, col IV (SE), row Completed documents |
| T1 | C |  | Completed collaborative documents | full sample | months 4-6 | reference | ✓ |  | 0.14 | 0.21 |  |  |  | Table 2, col OLS (SE), row Completed collaborative documents |
| T1 | T1 | C | Completed collaborative documents | full sample | months 4-6 | main | ✓ |  |  |  | 0.011 | 0.0072 |  | Table 2, col OLS (SE), row Completed collaborative documents |
| T1 | T1 | C | Completed collaborative documents | full sample | months 4-6 | supporting |  |  |  |  | 0.015 | 0.0098 |  | Table 2, col IV (SE), row Completed collaborative documents |
| T1 | C |  | Total out-of-hours session time | full sample | months 4-6 | reference | ✓ |  | 2.72 | 2.16 |  |  |  | Table 2, col OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | full sample | months 4-6 | main | ✓ |  |  |  | -0.25** | 0.05 |  | Table 2, col OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | full sample | months 4-6 | supporting |  |  |  |  | -0.36** | 0.075 |  | Table 2, col IV (SE), row Total out-of-hours session time |
| T1 | C |  | Outlook total session time | full sample | all post-period weeks | reference |  |  | 11.65 | 6.81 |  |  |  | Table D.1, col All-months OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | full sample | all post-period weeks | robustness |  |  |  |  | -1.29 | 0.1 |  | Table D.1, col All-months OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | full sample | all post-period weeks | robustness |  |  |  |  | -1.91 | 0.15 |  | Table D.1, col All-months IV (SE), row Outlook total session time |
| T1 | C |  | Outlook total session time | below-median share of close coworkers with Copilot | months 4-6 | reference |  |  | 11.4 | 7.22 |  |  |  | Table D.5, col OLS (SE) Below, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | below-median share of close coworkers with Copilot | months 4-6 | robustness |  |  |  |  | -1.30** | 0.19 |  | Table D.5, col OLS (SE) Below, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | below-median share of close coworkers with Copilot | months 4-6 | robustness |  |  |  |  | -1.70** | 0.24 |  | Table D.5, col IV (SE) Below, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | controlling for treated coworker | months 4-6 | supporting |  |  |  |  | -1.26** | 0.16 |  | Table 3, col Direct treatment (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | teammate treatment | months 4-6 | supporting |  |  |  |  | -0.37 | 0.17 |  | Table 3, col Teammate treatment (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Elastic Net 20% Most affected | months 4-6 | robustness |  |  |  |  | -1.649 |  | 0.021 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | Elastic Net 20% Least affected | months 4-6 | robustness |  |  |  |  | -1.177 |  | 0.027 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time |
| T1 | C |  | Total emails in email threads replied to | full sample | months 4-6 | reference |  |  | 3.86 | 0.84 |  |  |  | Table D.2, col OLS (SE), row Total emails in email threads replied to |
| T1 | T1 | C | Total emails in email threads replied to | full sample | months 4-6 | robustness |  |  |  |  | -0.019 | 0.018 |  | Table D.2, col OLS (SE), row Total emails in email threads replied to |
| T1 | T1 | C | Total emails in email threads replied to | full sample | months 4-6 | robustness |  |  |  |  | -0.027 | 0.026 |  | Table D.2, col IV (SE), row Total emails in email threads replied to |
| T1 | C |  | Average email read duration (s) | full sample | months 4-6 | reference |  |  | 83.73 | 64.28 |  |  |  | Table D.2, col OLS (SE), row Average email read duration (s) |
| T1 | T1 | C | Average email read duration (s) | full sample | months 4-6 | robustness |  |  |  |  | -1.82 | 1.26 |  | Table D.2, col OLS (SE), row Average email read duration (s) |
| T1 | T1 | C | Average email read duration (s) | full sample | months 4-6 | robustness |  |  |  |  | -2.72 | 1.89 |  | Table D.2, col IV (SE), row Average email read duration (s) |
| T1 | C |  | Total recurring meetings | full sample | months 4-6 | reference |  |  | 4.13 | 3.45 |  |  |  | Table D.2, col OLS (SE), row Total recurring meetings |
| T1 | T1 | C | Total recurring meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.11 | 0.051 |  | Table D.2, col OLS (SE), row Total recurring meetings |
| T1 | T1 | C | Total recurring meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.16 | 0.071 |  | Table D.2, col IV (SE), row Total recurring meetings |
| T1 | C |  | Big, short meetings | full sample | months 4-6 | reference |  |  | 1.08 | 1.26 |  |  |  | Table D.2, col OLS (SE), row Big, short meetings |
| T1 | T1 | C | Big, short meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.061* | 0.021 |  | Table D.2, col OLS (SE), row Big, short meetings |
| T1 | T1 | C | Big, short meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.085* | 0.03 |  | Table D.2, col IV (SE), row Big, short meetings |
| T1 | C |  | Big, long meetings | full sample | months 4-6 | reference |  |  | 0.9 | 0.78 |  |  |  | Table D.2, col OLS (SE), row Big, long meetings |
| T1 | T1 | C | Big, long meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.024 | 0.013 |  | Table D.2, col OLS (SE), row Big, long meetings |
| T1 | T1 | C | Big, long meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.034 | 0.019 |  | Table D.2, col IV (SE), row Big, long meetings |
| T1 | C |  | Small, short meetings | full sample | months 4-6 | reference |  |  | 6.73 | 4.63 |  |  |  | Table D.2, col OLS (SE), row Small, short meetings |
| T1 | T1 | C | Small, short meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.13 | 0.07 |  | Table D.2, col OLS (SE), row Small, short meetings |
| T1 | T1 | C | Small, short meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.18 | 0.098 |  | Table D.2, col IV (SE), row Small, short meetings |
| T1 | C |  | Small, long meetings | full sample | months 4-6 | reference |  |  | 1.21 | 0.98 |  |  |  | Table D.2, col OLS (SE), row Small, long meetings |
| T1 | T1 | C | Small, long meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.0011 | 0.018 |  | Table D.2, col OLS (SE), row Small, long meetings |
| T1 | T1 | C | Small, long meetings | full sample | months 4-6 | robustness |  |  |  |  | 0.0015 | 0.024 |  | Table D.2, col IV (SE), row Small, long meetings |
| T1 | C |  | Teams out-of-hours meeting time | full sample | months 4-6 | reference |  |  | 0.36 | 0.5 |  |  |  | Table D.2, col OLS (SE), row Teams out-of-hours meeting time |
| T1 | T1 | C | Teams out-of-hours meeting time | full sample | months 4-6 | robustness |  |  |  |  | 0.0087 | 0.019 |  | Table D.2, col OLS (SE), row Teams out-of-hours meeting time |
| T1 | T1 | C | Teams out-of-hours meeting time | full sample | months 4-6 | robustness |  |  |  |  | 0.012 | 0.027 |  | Table D.2, col IV (SE), row Teams out-of-hours meeting time |
| T1 | C |  | Word out-of-hours session time | full sample | months 4-6 | reference |  |  | 0.33 | 0.39 |  |  |  | Table D.2, col OLS (SE), row Word out-of-hours session time |
| T1 | T1 | C | Word out-of-hours session time | full sample | months 4-6 | robustness |  |  |  |  | 0.037 | 0.025 |  | Table D.2, col OLS (SE), row Word out-of-hours session time |
| T1 | T1 | C | Word out-of-hours session time | full sample | months 4-6 | robustness |  |  |  |  | 0.051 | 0.034 |  | Table D.2, col IV (SE), row Word out-of-hours session time |

### Checks: 33 failing, 150 warnings

- **fail** `tasks[0].results[62].stats` quote_not_found: quote not found in the PDF text (p. 31): "Outlook total session time -1.649 (-3.090, -0.251) [0.021] -1.177 (-2.24, -0.139) [0.027] 0.532 (-1.187, 2.255) [0.551] "
- **fail** `tasks[0].results[62].effect` quote_not_found: quote not found in the PDF text (p. 31): "Outlook total session time -1.649 (-3.090, -0.251) [0.021] -1.177 (-2.24, -0.139) [0.027] 0.532 (-1.187, 2.255) [0.551] "
- **fail** `tasks[0].results[63].stats` quote_not_found: quote not found in the PDF text (p. 31): "Outlook total session time -1.649 (-3.090, -0.251) [0.021] -1.177 (-2.24, -0.139) [0.027] 0.532 (-1.187, 2.255) [0.551] "
- **fail** `tasks[0].results[63].effect` quote_not_found: quote not found in the PDF text (p. 31): "Outlook total session time -1.649 (-3.090, -0.251) [0.021] -1.177 (-2.24, -0.139) [0.027] 0.532 (-1.187, 2.255) [0.551] "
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
- **fail** `tasks[0].results[54].stats:sd` number_not_in_quote: sd = 6.81 does not appear in its quote
- **fail** `tasks[0].results[57].stats:sd` number_not_in_quote: sd = 7.22 does not appear in its quote
- **fail** `tasks[0].results[64].stats:sd` number_not_in_quote: sd = 0.84 does not appear in its quote
- **fail** `tasks[0].results[67].stats:sd` number_not_in_quote: sd = 64.28 does not appear in its quote
- **fail** `tasks[0].results[70].stats:sd` number_not_in_quote: sd = 3.45 does not appear in its quote
- **fail** `tasks[0].results[73].stats:sd` number_not_in_quote: sd = 1.26 does not appear in its quote
- **fail** `tasks[0].results[76].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **fail** `tasks[0].results[79].stats:sd` number_not_in_quote: sd = 4.63 does not appear in its quote
- **fail** `tasks[0].results[82].stats:sd` number_not_in_quote: sd = 0.98 does not appear in its quote
- **fail** `tasks[0].results[85].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[88].stats:sd` number_not_in_quote: sd = 0.39 does not appear in its quote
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
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[65].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[66].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[68].effect:se` number_on_page_not_in_quote: se = 1.26 is on the cited page but not in the quote
- **warn** `tasks[0].results[69].effect:se` number_on_page_not_in_quote: se = 1.89 is on the cited page but not in the quote
- **warn** `tasks[0].results[71].effect:se` number_on_page_not_in_quote: se = 0.051 is on the cited page but not in the quote
- **warn** `tasks[0].results[72].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[0].results[74].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[75].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[77].effect:se` number_on_page_not_in_quote: se = 0.013 is on the cited page but not in the quote
- **warn** `tasks[0].results[78].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[80].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[81].effect:se` number_on_page_not_in_quote: se = 0.098 is on the cited page but not in the quote
- **warn** `tasks[0].results[83].effect:se` number_on_page_not_in_quote: se = 0.018 is on the cited page but not in the quote
- **warn** `tasks[0].results[84].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[86].effect:se` number_on_page_not_in_quote: se = 0.019 is on the cited page but not in the quote
- **warn** `tasks[0].results[87].effect:se` number_on_page_not_in_quote: se = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[89].effect:se` number_on_page_not_in_quote: se = 0.025 is on the cited page but not in the quote
- **warn** `tasks[0].results[90].effect:se` number_on_page_not_in_quote: se = 0.034 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[28].finding_type` other_without_term: finding_type is other without a proposed term
- …
