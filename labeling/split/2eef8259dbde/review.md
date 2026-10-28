# Split extraction, a trial — Shifting Work Patterns with Generative AI (2eef8259dbde)

Four passes run 2026-10-28 00:32 with gemini-3.1-pro-preview, prompt version e70d3eb723+fefeff93b1; 165,159 input and 133,225 output tokens, about $1.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Routine knowledge work | Workers performed their regular knowledge work using Microsoft Office applications. | Knowledge workers at 66 large firms. | p. 1 ✓ “all did work that used the Microsoft Office tools into which Copilot was integrated” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Continued working with current technologies without Copilot. | Knowledge workers assigned to control. | 3453 | p. 24 ✗ “3453” | p. 1 ✓ “Treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |
| T1 | T1 |  |  | Treated | Access to Microsoft 365 Copilot. | Knowledge workers assigned to treatment. | 3684 | p. 24 ✗ “3684” | p. 1 ✓ “Treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |

### Outcomes

| id | measure | unit | better | finding type | class | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|
| o1 | Outlook total session time | hours | down | productivity_time | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o2 | Outlook sessions | count | neutral | task_shift | behaviour | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o3 | Email-free work time | hours | up | task_shift | behaviour | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o4 | Outlook out-of-hours session time | hours | down | productivity_time | behaviour | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o5 | Emails read | count | neutral | productivity_volume | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o6 | Unique email threads replied to | count | neutral | productivity_volume | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o7 | Time to reply from email delivery | hours | down | productivity_time | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o8 | Teams meeting time | hours | neutral | task_shift | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o9 | Total Teams meetings attended | count | neutral | productivity_volume | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o10 | Share of mtgs. attended early/late (%) | % | neutral | task_shift | behaviour | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o11 | Recurring Teams meeting time | hours | neutral | task_shift | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o12 | Word total session time | hours | neutral | task_shift | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o13 | Avg. document time to complete | hours | down | productivity_time | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o14 | Avg. collaborative document TTC | hours | down | productivity_time | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o15 | Avg. non-collaborative document TTC | hours | down | productivity_time | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o16 | Completed documents | count | up | productivity_volume | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o17 | Completed collaborative documents | count | up | productivity_volume | performance | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o18 | Total out-of-hours session time | hours | down | productivity_time | behaviour | worker | telemetry data | p. 8 ✓ “The quantity measures are straightforward, as is the time spent attending Teams meetings.” |
| o19 | Total emails in email threads replied to | count | neutral | productivity_volume | performance | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o20 | Average email read duration (s) | s | down | productivity_time | performance | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o21 | Total recurring meetings | count | neutral | productivity_volume | performance | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o22 | Big, short meetings | count | neutral | task_shift | behaviour | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o23 | Big, long meetings | count | neutral | task_shift | behaviour | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o24 | Small, short meetings | count | neutral | task_shift | behaviour | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o25 | Small, long meetings | count | neutral | task_shift | behaviour | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o26 | Teams out-of-hours meeting time | hours | down | productivity_time | behaviour | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| o27 | Word out-of-hours session time | hours | down | productivity_time | behaviour | worker | telemetry data | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o1 | p. 8 ✓ “Table 2 contains the main results.” |
| e2 | T1 | T1 vs C | o1 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o1 | p. 8 ✓ “Table 2 contains the main results.” |
| e3 | T1 | T1 vs C | o1 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o1 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e4 | T1 | T1 vs C | o1 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o1 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e5 | T1 | T1 vs C | o1 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o1 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e6 | T1 | T1 vs C | o1 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o1 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e7 | T1 | T1 vs C | o1 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o1 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e8 | T1 | T1 vs C | o1 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o1 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e9 | T1 | T1 vs C | o1 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o1 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e10 | T1 | T1 vs C | o1 | full | event months 0-5 | ai_vs_no_ai | itt | Figure 2 | T1 vs C1 on o1 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e11 | T1 | T1 vs C | o1 | full | event months 0-5 | ai_vs_no_ai | tot | Figure 2 | T1 vs C1 on o1 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e12 | T1 | T1 vs C | o2 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o2 | p. 8 ✓ “Table 2 contains the main results.” |
| e13 | T1 | T1 vs C | o2 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o2 | p. 8 ✓ “Table 2 contains the main results.” |
| e14 | T1 | T1 vs C | o2 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o2 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e15 | T1 | T1 vs C | o2 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o2 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e16 | T1 | T1 vs C | o2 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o2 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e17 | T1 | T1 vs C | o2 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o2 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e18 | T1 | T1 vs C | o2 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o2 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e19 | T1 | T1 vs C | o2 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o2 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e20 | T1 | T1 vs C | o2 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o2 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e21 | T1 | T1 vs C | o2 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o2 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e22 | T1 | T1 vs C | o2 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o2 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e23 | T1 | T1 vs C | o3 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o3 | p. 8 ✓ “Table 2 contains the main results.” |
| e24 | T1 | T1 vs C | o3 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o3 | p. 8 ✓ “Table 2 contains the main results.” |
| e25 | T1 | T1 vs C | o3 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o3 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e26 | T1 | T1 vs C | o3 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o3 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e27 | T1 | T1 vs C | o3 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o3 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e28 | T1 | T1 vs C | o3 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o3 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e29 | T1 | T1 vs C | o3 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o3 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e30 | T1 | T1 vs C | o3 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o3 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e31 | T1 | T1 vs C | o3 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o3 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e32 | T1 | T1 vs C | o3 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o3 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e33 | T1 | T1 vs C | o3 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o3 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e34 | T1 | T1 vs C | o4 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o4 | p. 8 ✓ “Table 2 contains the main results.” |
| e35 | T1 | T1 vs C | o4 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o4 | p. 8 ✓ “Table 2 contains the main results.” |
| e36 | T1 | T1 vs C | o4 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o4 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e37 | T1 | T1 vs C | o4 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o4 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e38 | T1 | T1 vs C | o4 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o4 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e39 | T1 | T1 vs C | o4 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o4 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e40 | T1 | T1 vs C | o4 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o4 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e41 | T1 | T1 vs C | o4 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o4 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e42 | T1 | T1 vs C | o4 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o4 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e43 | T1 | T1 vs C | o4 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o4 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e44 | T1 | T1 vs C | o4 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o4 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e45 | T1 | T1 vs C | o5 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o5 | p. 8 ✓ “Table 2 contains the main results.” |
| e46 | T1 | T1 vs C | o5 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o5 | p. 8 ✓ “Table 2 contains the main results.” |
| e47 | T1 | T1 vs C | o5 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o5 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e48 | T1 | T1 vs C | o5 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o5 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e49 | T1 | T1 vs C | o5 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o5 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e50 | T1 | T1 vs C | o5 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o5 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e51 | T1 | T1 vs C | o5 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o5 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e52 | T1 | T1 vs C | o5 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o5 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e53 | T1 | T1 vs C | o5 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o5 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e54 | T1 | T1 vs C | o5 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o5 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e55 | T1 | T1 vs C | o5 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o5 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e56 | T1 | T1 vs C | o6 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o6 | p. 8 ✓ “Table 2 contains the main results.” |
| e57 | T1 | T1 vs C | o6 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o6 | p. 8 ✓ “Table 2 contains the main results.” |
| e58 | T1 | T1 vs C | o6 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o6 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e59 | T1 | T1 vs C | o6 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o6 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e60 | T1 | T1 vs C | o6 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o6 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e61 | T1 | T1 vs C | o6 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o6 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e62 | T1 | T1 vs C | o6 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o6 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e63 | T1 | T1 vs C | o6 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o6 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e64 | T1 | T1 vs C | o6 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o6 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e65 | T1 | T1 vs C | o6 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o6 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e66 | T1 | T1 vs C | o6 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o6 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e67 | T1 | T1 vs C | o7 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o7 | p. 8 ✓ “Table 2 contains the main results.” |
| e68 | T1 | T1 vs C | o7 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o7 | p. 8 ✓ “Table 2 contains the main results.” |
| e69 | T1 | T1 vs C | o7 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o7 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e70 | T1 | T1 vs C | o7 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o7 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e71 | T1 | T1 vs C | o7 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o7 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e72 | T1 | T1 vs C | o7 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o7 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e73 | T1 | T1 vs C | o7 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o7 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e74 | T1 | T1 vs C | o7 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o7 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e75 | T1 | T1 vs C | o7 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o7 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e76 | T1 | T1 vs C | o7 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o7 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e77 | T1 | T1 vs C | o7 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o7 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e78 | T1 | T1 vs C | o8 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o8 | p. 8 ✓ “Table 2 contains the main results.” |
| e79 | T1 | T1 vs C | o8 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o8 | p. 8 ✓ “Table 2 contains the main results.” |
| e80 | T1 | T1 vs C | o8 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o8 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e81 | T1 | T1 vs C | o8 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o8 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e82 | T1 | T1 vs C | o8 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o8 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e83 | T1 | T1 vs C | o8 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o8 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e84 | T1 | T1 vs C | o8 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o8 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e85 | T1 | T1 vs C | o8 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o8 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e86 | T1 | T1 vs C | o8 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o8 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e87 | T1 | T1 vs C | o8 | full | event months 0-5 | ai_vs_no_ai | itt | Figure 2 | T1 vs C1 on o8 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e88 | T1 | T1 vs C | o8 | full | event months 0-5 | ai_vs_no_ai | tot | Figure 2 | T1 vs C1 on o8 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e89 | T1 | T1 vs C | o9 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o9 | p. 8 ✓ “Table 2 contains the main results.” |
| e90 | T1 | T1 vs C | o9 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o9 | p. 8 ✓ “Table 2 contains the main results.” |
| e91 | T1 | T1 vs C | o9 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o9 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e92 | T1 | T1 vs C | o9 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o9 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e93 | T1 | T1 vs C | o9 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o9 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e94 | T1 | T1 vs C | o9 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o9 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e95 | T1 | T1 vs C | o9 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o9 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e96 | T1 | T1 vs C | o9 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o9 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e97 | T1 | T1 vs C | o9 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o9 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e98 | T1 | T1 vs C | o9 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o9 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e99 | T1 | T1 vs C | o9 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o9 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e100 | T1 | T1 vs C | o10 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o10 | p. 8 ✓ “Table 2 contains the main results.” |
| e101 | T1 | T1 vs C | o10 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o10 | p. 8 ✓ “Table 2 contains the main results.” |
| e102 | T1 | T1 vs C | o10 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o10 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e103 | T1 | T1 vs C | o10 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o10 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e104 | T1 | T1 vs C | o10 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o10 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e105 | T1 | T1 vs C | o10 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o10 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e106 | T1 | T1 vs C | o10 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o10 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e107 | T1 | T1 vs C | o10 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o10 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e108 | T1 | T1 vs C | o10 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o10 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e109 | T1 | T1 vs C | o10 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o10 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e110 | T1 | T1 vs C | o10 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o10 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e111 | T1 | T1 vs C | o11 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o11 | p. 8 ✓ “Table 2 contains the main results.” |
| e112 | T1 | T1 vs C | o11 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o11 | p. 8 ✓ “Table 2 contains the main results.” |
| e113 | T1 | T1 vs C | o11 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o11 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e114 | T1 | T1 vs C | o11 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o11 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e115 | T1 | T1 vs C | o11 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o11 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e116 | T1 | T1 vs C | o11 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o11 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e117 | T1 | T1 vs C | o11 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o11 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e118 | T1 | T1 vs C | o11 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o11 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e119 | T1 | T1 vs C | o11 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o11 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e120 | T1 | T1 vs C | o11 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.1 | T1 vs C1 on o11 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e121 | T1 | T1 vs C | o11 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.1 | T1 vs C1 on o11 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e122 | T1 | T1 vs C | o12 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o12 | p. 8 ✓ “Table 2 contains the main results.” |
| e123 | T1 | T1 vs C | o12 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o12 | p. 8 ✓ “Table 2 contains the main results.” |
| e124 | T1 | T1 vs C | o12 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o12 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e125 | T1 | T1 vs C | o12 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o12 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e126 | T1 | T1 vs C | o12 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o12 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e127 | T1 | T1 vs C | o12 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o12 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e128 | T1 | T1 vs C | o12 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o12 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e129 | T1 | T1 vs C | o12 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o12 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e130 | T1 | T1 vs C | o12 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o12 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e131 | T1 | T1 vs C | o12 | full | event months 0-5 | ai_vs_no_ai | itt | Figure 2 | T1 vs C1 on o12 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e132 | T1 | T1 vs C | o12 | full | event months 0-5 | ai_vs_no_ai | tot | Figure 2 | T1 vs C1 on o12 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e133 | T1 | T1 vs C | o13 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o13 | p. 8 ✓ “Table 2 contains the main results.” |
| e134 | T1 | T1 vs C | o13 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o13 | p. 8 ✓ “Table 2 contains the main results.” |
| e135 | T1 | T1 vs C | o13 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o13 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e136 | T1 | T1 vs C | o13 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o13 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e137 | T1 | T1 vs C | o13 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o13 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e138 | T1 | T1 vs C | o13 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o13 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e139 | T1 | T1 vs C | o13 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o13 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e140 | T1 | T1 vs C | o13 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o13 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e141 | T1 | T1 vs C | o13 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o13 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e142 | T1 | T1 vs C | o13 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.2 | T1 vs C1 on o13 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e143 | T1 | T1 vs C | o13 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.2 | T1 vs C1 on o13 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e144 | T1 | T1 vs C | o14 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o14 | p. 8 ✓ “Table 2 contains the main results.” |
| e145 | T1 | T1 vs C | o14 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o14 | p. 8 ✓ “Table 2 contains the main results.” |
| e146 | T1 | T1 vs C | o14 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o14 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e147 | T1 | T1 vs C | o14 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o14 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e148 | T1 | T1 vs C | o14 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o14 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e149 | T1 | T1 vs C | o14 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o14 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e150 | T1 | T1 vs C | o14 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o14 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e151 | T1 | T1 vs C | o14 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o14 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e152 | T1 | T1 vs C | o14 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o14 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e153 | T1 | T1 vs C | o14 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.2 | T1 vs C1 on o14 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e154 | T1 | T1 vs C | o14 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.2 | T1 vs C1 on o14 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e155 | T1 | T1 vs C | o15 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o15 | p. 8 ✓ “Table 2 contains the main results.” |
| e156 | T1 | T1 vs C | o15 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o15 | p. 8 ✓ “Table 2 contains the main results.” |
| e157 | T1 | T1 vs C | o15 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o15 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e158 | T1 | T1 vs C | o15 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o15 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e159 | T1 | T1 vs C | o15 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o15 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e160 | T1 | T1 vs C | o15 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o15 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e161 | T1 | T1 vs C | o15 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o15 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e162 | T1 | T1 vs C | o15 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o15 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e163 | T1 | T1 vs C | o15 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o15 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e164 | T1 | T1 vs C | o15 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.2 | T1 vs C1 on o15 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e165 | T1 | T1 vs C | o15 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.2 | T1 vs C1 on o15 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e166 | T1 | T1 vs C | o16 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o16 | p. 8 ✓ “Table 2 contains the main results.” |
| e167 | T1 | T1 vs C | o16 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o16 | p. 8 ✓ “Table 2 contains the main results.” |
| e168 | T1 | T1 vs C | o16 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o16 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e169 | T1 | T1 vs C | o16 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o16 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e170 | T1 | T1 vs C | o16 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o16 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e171 | T1 | T1 vs C | o16 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o16 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e172 | T1 | T1 vs C | o16 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o16 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e173 | T1 | T1 vs C | o16 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o16 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e174 | T1 | T1 vs C | o16 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o16 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e175 | T1 | T1 vs C | o16 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.2 | T1 vs C1 on o16 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e176 | T1 | T1 vs C | o16 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.2 | T1 vs C1 on o16 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e177 | T1 | T1 vs C | o17 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o17 | p. 8 ✓ “Table 2 contains the main results.” |
| e178 | T1 | T1 vs C | o17 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o17 | p. 8 ✓ “Table 2 contains the main results.” |
| e179 | T1 | T1 vs C | o17 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o17 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e180 | T1 | T1 vs C | o17 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o17 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e181 | T1 | T1 vs C | o17 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o17 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e182 | T1 | T1 vs C | o17 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o17 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e183 | T1 | T1 vs C | o17 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o17 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e184 | T1 | T1 vs C | o17 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o17 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e185 | T1 | T1 vs C | o17 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o17 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e186 | T1 | T1 vs C | o17 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.2 | T1 vs C1 on o17 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e187 | T1 | T1 vs C | o17 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.2 | T1 vs C1 on o17 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e188 | T1 | T1 vs C | o18 | full | months 4-6 | ai_vs_no_ai | itt | Table 2 | T1 vs C1 on o18 | p. 8 ✓ “Table 2 contains the main results.” |
| e189 | T1 | T1 vs C | o18 | full | months 4-6 | ai_vs_no_ai | tot | Table 2 | T1 vs C1 on o18 | p. 8 ✓ “Table 2 contains the main results.” |
| e190 | T1 | T1 vs C | o18 | full | months 4-6 | ai_vs_no_ai | itt | Table 3 | T1 vs C1 on o18 | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates” |
| e191 | T1 | T1 vs C | o18 | full | all post-period weeks | ai_vs_no_ai | itt | Table D.1 | T1 vs C1 on o18 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e192 | T1 | T1 vs C | o18 | full | all post-period weeks | ai_vs_no_ai | tot | Table D.1 | T1 vs C1 on o18 | p. 28 ✓ “table repeats main text Table 2 using data from every post-period week” |
| e193 | T1 | T1 vs C | o18 | below median treated coworkers | months 4-6 | ai_vs_no_ai | itt | Table D.5 | T1 vs C1 on o18 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e194 | T1 | T1 vs C | o18 | above median treated coworkers | months 4-6 | interaction | itt | Table D.5 | T1 vs C1 on o18 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e195 | T1 | T1 vs C | o18 | below median treated coworkers | months 4-6 | ai_vs_no_ai | tot | Table D.5 | T1 vs C1 on o18 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e196 | T1 | T1 vs C | o18 | above median treated coworkers | months 4-6 | interaction | tot | Table D.5 | T1 vs C1 on o18 | p. 32 ✓ “This table replicates the analysis in Table 2, comparing estimated effects for a baseline group” |
| e197 | T1 | T1 vs C | o18 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.2 | T1 vs C1 on o18 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e198 | T1 | T1 vs C | o18 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.2 | T1 vs C1 on o18 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e199 | T1 | T1 vs C | o19 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o19 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e200 | T1 | T1 vs C | o19 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o19 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e201 | T1 | T1 vs C | o19 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o19 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e202 | T1 | T1 vs C | o19 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o19 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e203 | T1 | T1 vs C | o20 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o20 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e204 | T1 | T1 vs C | o20 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o20 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e205 | T1 | T1 vs C | o20 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o20 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e206 | T1 | T1 vs C | o20 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o20 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e207 | T1 | T1 vs C | o21 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o21 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e208 | T1 | T1 vs C | o21 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o21 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e209 | T1 | T1 vs C | o21 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o21 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e210 | T1 | T1 vs C | o21 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o21 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e211 | T1 | T1 vs C | o22 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o22 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e212 | T1 | T1 vs C | o22 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o22 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e213 | T1 | T1 vs C | o22 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o22 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e214 | T1 | T1 vs C | o22 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o22 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e215 | T1 | T1 vs C | o23 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o23 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e216 | T1 | T1 vs C | o23 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o23 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e217 | T1 | T1 vs C | o23 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o23 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e218 | T1 | T1 vs C | o23 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o23 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e219 | T1 | T1 vs C | o24 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o24 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e220 | T1 | T1 vs C | o24 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o24 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e221 | T1 | T1 vs C | o24 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o24 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e222 | T1 | T1 vs C | o24 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o24 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e223 | T1 | T1 vs C | o25 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o25 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e224 | T1 | T1 vs C | o25 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o25 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e225 | T1 | T1 vs C | o25 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o25 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e226 | T1 | T1 vs C | o25 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o25 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e227 | T1 | T1 vs C | o26 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o26 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e228 | T1 | T1 vs C | o26 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o26 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e229 | T1 | T1 vs C | o26 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o26 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e230 | T1 | T1 vs C | o26 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o26 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e231 | T1 | T1 vs C | o27 | full | months 4-6 | ai_vs_no_ai | itt | Table D.2 | T1 vs C1 on o27 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e232 | T1 | T1 vs C | o27 | full | months 4-6 | ai_vs_no_ai | tot | Table D.2 | T1 vs C1 on o27 | p. 29 ✓ “table repeats the regressions in Table 2 for some additional outcomes” |
| e233 | T1 | T1 vs C | o27 | full | event months 0-5 | ai_vs_no_ai | itt | Figure D.3 | T1 vs C1 on o27 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e234 | T1 | T1 vs C | o27 | full | event months 0-5 | ai_vs_no_ai | tot | Figure D.3 | T1 vs C1 on o27 | p. 11 ✓ “These plots show coefficients from event-study versions of the regressions defined in Equations” |
| e235 | T1 | T1 vs C | o1 | top 20% CATE Elastic Net | months 4-6 | ai_vs_no_ai | itt | Table D.4 | T1 vs C1 on o1 | p. 31 ✓ “These tables show estimates of heterogeneous effects of Copilot on Outlook total session time” |
| e236 | T1 | T1 vs C | o1 | bottom 20% CATE Elastic Net | months 4-6 | ai_vs_no_ai | itt | Table D.4 | T1 vs C1 on o1 | p. 31 ✓ “These tables show estimates of heterogeneous effects of Copilot on Outlook total session time” |
| e237 | T1 | T1 vs C | o1 | top vs bottom CATE Elastic Net | months 4-6 | interaction | itt | Table D.4 | T1 vs C1 on o1 | p. 31 ✓ “These tables show estimates of heterogeneous effects of Copilot on Outlook total session time” |
| e238 | T1 | T1 vs C | o1 | top 20% CATE Neural Net | months 4-6 | ai_vs_no_ai | itt | Table D.4 | T1 vs C1 on o1 | p. 31 ✓ “These tables show estimates of heterogeneous effects of Copilot on Outlook total session time” |
| e239 | T1 | T1 vs C | o1 | bottom 20% CATE Neural Net | months 4-6 | ai_vs_no_ai | itt | Table D.4 | T1 vs C1 on o1 | p. 31 ✓ “These tables show estimates of heterogeneous effects of Copilot on Outlook total session time” |
| e240 | T1 | T1 vs C | o1 | top vs bottom CATE Neural Net | months 4-6 | interaction | itt | Table D.4 | T1 vs C1 on o1 | p. 31 ✓ “These tables show estimates of heterogeneous effects of Copilot on Outlook total session time” |

## b. The exhibits as printed

### Table 1 (p. 6) — Predicting Adoption

Cells found on the page: 60/60 (table_cells).

| Model: | (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Constant | 0.282 | 0.279 |  |  | 0.142 |  |  | 0.116 |  |
| Constant (SE) | (0.011) | (0.012) |  |  | (0.020) |  |  | (0.022) |  |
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
| Others’ documents read/edited before completion | 0.038 | 0.037 |  | 0.031 |  | 0.030 |  |  | 0.031 |
| Others’ documents read/edited before completion (SE) | (0.013) | (0.013) |  | (0.013) |  | (0.013) |  |  | (0.013) |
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

| Metric | (1) Pre-period mean (SD) | (2) OLS (SE) | (3) IV (SE) | (4) Workers | (5) n |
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

| Metric | (1) Direct treatment (SE) | (2) Teammate treatment (SE) | (3) Direct× Teammate treatment (SE) |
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

| Group | Proportion | Above-median use of Outlook | Above-median use of Teams | Above-median use of Word |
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
| Firm average others’ documents read/edited before completion |  |  | 0.040 | 0.001 |  |  |  |  | -0.036 |
| Firm average others’ documents read/edited before completion (SE) |  |  | (0.032) | (0.035) |  |  |  |  | (0.043) |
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
| Other controls | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |  |
| Fixed-effects |  |  |  |  |  |  |  |  |  |
| Firm |  |  |  |  | Yes | Yes |  |  |  |
| Industry |  |  |  |  |  |  | Yes | Yes | Yes |
| Observations | 3,422 | 3,422 | 3,684 | 3,422 | 3,684 | 3,422 | 3,684 | 3,684 | 3,422 |
| R2 | 0.092 | 0.092 | 0.087 | 0.120 | 0.181 | 0.213 | 0.029 | 0.081 | 0.151 |

*Notes:* Note: This table reports the coefficients on firm pre-period behavior and experiment start month from the regressions reported in Table 1. Coefficients on experiment start months are relative to a September 2023 baseline.

### Table D.1 (p. 28) — Effects of Copilot in All Post-Period Weeks

Cells found on the page: 60/60 (table_cells).

| Metric | (1) Pre-period mean (SD) | (2) All-months OLS (SE) | (3) All-months IV (SE) | (4) Workers | (5) n |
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

| Metric | (1) Pre-period mean (SD) | (2) OLS (SE) | (3) IV (SE) | (4) Workers | (5) n |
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
| Outlook total session time (SE) | (-1.884, -0.846) | (-0.518, 1.110) | (-1.858, -0.821) | (-0.136, 0.229) |
| Outlook total session time (p-value) | [0.000] | [0.440] | [0.000] | [0.626] |

**Panel (b) Group-Average Treatment Effects by Proxy CATEs**

**(b) Group-Average Treatment Effects by Proxy CATEs**
|  | Elastic Net 20% Most | Elastic Net 20% Least | Elastic Net Difference | Nnet 20% Most (G5) | Nnet 20% Least (G1) | Nnet Difference |
|---|---|---|---|---|---|---|
| Outlook total session time | -1.649 | -1.177 | 0.532 | -1.467 | -1.029 | 0.466 |
| Outlook total session time (SE) | (-3.090, -0.251) | (-2.24, -0.139) | (-1.187, 2.255) | (-2.741, -0.213) | (-2.165, 0.106) | (-1.279, 2.197) |
| Outlook total session time (p-value) | [0.021] | [0.027] | [0.551] | [0.022] | [0.075] | [0.505] |

*Notes:* Note: These tables show estimates of heterogeneous effects of Copilot on Outlook total session time using predictive learners from Chernozhukov et al. (2025). Elastic net and neural net methods were used to create proxy treatment effect estimates conditional on pre-period behaviors from Table 1. The first panel shows estimates of the best linear predictor of the true conditional average treatment effects (CATEs) by the proxy estimates. The second panel shows estimates of the true CATEs, grouping workers by quintile of their proxy estimate. All statistics shown are median estimates among 30 sample splits.

### Table D.5 (p. 32) — Effects of Copilot - Split by Coworkers with Copilot

Cells found on the page: 60/60 (table_cells).

| Outcome | (1) Pre-period mean (SD) Below | (2) Pre-period mean (SD) Above | (3) OLS (SE) Below | (4) OLS (SE) ∆(Above) | (5) IV (SE) Below | (6) IV (SE) ∆(Above) | (7) n Below | (8) n Above |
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

Panels (a) and (b) show the proportion of weeks in post-period months 4-6 that each worker used Copilot overall (a) and by industry (b). In Panel (b), each solid dot represents 8 workers; lighter dots represent fewer than 8 workers. Mean industry usage rates are highlighted in red. Panel (c) shows the share of treated workers using Copilot in each post-period week, through any application and specifically through Teams, Outlook, and Word. Panel (d) the share of treated workers using Copilot in each post-period week separately for each participating firm. The black line in panel (d) shows the average across firms, replicating the red line in panel (c).

### Figure 2 (p. 11) — Event Study Plots for the Effect of Copilot on Time Allocation

These plots show coefficients from event-study versions of the regressions defined in Equations (1) and (2). For the ITT estimates, we estimate event month-specific treatment effects, βτ using Yit = αi + δmt + γf,τft + P k̸=−1 βτ Zi · 1{τft = k} + ϵit. To extend the IV to a multi-period event study, we interact Di with event month and instrument with interactions of Zi and event month. While outcomes are measured on a weekly basis, time-varying effects are at a monthly frequency to reduce noise. Vertical lines show 95% confidence intervals based on individual-clustered errors. Horizontal dashed lines give the average estimated effect from Table 2. These plots show treatment effects by event time, which pools calendar months across firms in our staggered adoption setting.

### Figure A.1 (p. 19) — Participating Firms

Figure (a) shows the number of participating firms in each industry. Figure (b) shows the number of firms active in the experiment over time.

### Figure B.1 (p. 25) — Distribution of share of coworkers with Copilot

This figure shows the distribution of the share of each worker’s coworkers who were in the experiment and received Copilot, averaged across post-period months 4-6. 70% of workers had on average (across weeks) less than 1 experimental coworker with Copilot, and the median worker had no experimental coworkers with Copilot. The average worker has 7 coworkers.

### Figure D.1 (p. 33) — Event Study Plots for the Effect of Copilot on Other Outcomes

These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.2 (p. 34) — Event Study Plots for the Effect of Copilot on Other Outcomes - Continued

These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.3 (p. 35) — Event Study Plots for the Effect of Copilot on Table D.2 Outcomes

These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on worker-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table D.2. We include the coefficients for event months 0-2 for context.

### Numbers stated in the text

- p. 1 ✓ “Between September 2023 and October 2024, Microsoft partnered with 66 large firms to run a cross-industry field experiment to measure how access to an integrated generative AI tool, Microsoft 365 Copilot (hereafter, Copilot), changed work patterns.” — Sample size and study duration
- p. 1 ✓ “Each firm recruited at least 100 workers for random assignment to treatment and control groups.” — Workers per firm
- p. 2 ✓ “Over 90% of the workers assigned to receive Copilot used it at least once in the 6 month period after treatment.” — Copilot adoption rate
- p. 2 ✓ “Usage peaked within the first 5 weeks of treatment assignment, possibly because of training, novelty, or trial motives.” — Timing of peak usage
- p. 2 ✓ “To provide evidence on the effects of AI use when workers were already familiar with the tool, our main analysis focuses on outcomes at least 12 weeks after treatment assignment, where weekly average use stabilized at just under 40% of treated workers.” — Stabilized usage rate
- p. 2 ✓ “Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours per week, a 12% reduction relative to the pre-period mean.” — Reduction in Outlook time (ITT)
- p. 2 ✓ “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” — Reduction in Outlook time (LATE)
- p. 2 ✓ “Copilot users also consolidated when they worked on email, opening up 1.5 hours each week of extended work time without Outlook activity.” — Increase in uninterrupted work time
- p. 2 ✓ “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” — Reduction in after-hours app use
- p. 3 ✓ “Humlum and Vestergaard (2025a) find 41% of Danish workers in exposed occupations used ChatGPT at work by the end of 2023 and Blandin, Bick and Deming (2024) find 24% of all U.S. workers used generative AI at work by August 2024.” — Benchmark generative AI usage rates
- p. 3 ✓ “In fall 2023, Microsoft offered select large firms the option to purchase exactly 300 Copilot licenses.” — Copilot licenses offered per firm
- p. 3 ✓ “Within this group, Microsoft’s marketing team recruited firms to join the study with the understanding that they would allocate at least 50 of these 300 licenses to the experiment and recruit at least twice as many participating workers.” — Experimental license allocation minimums
- p. 3 ✓ “Appendix A includes more details on the 7,137 participating workers (3,684 treated) across 66 firms.” — Total participating and treated workers
- p. 4 ✓ “For example, their studied workers attended a mean of 39 meetings per month while ours attended 43.” — Monthly meetings attended baseline comparison
- p. 4 ✓ “The median treated worker used Copilot in 39% of the weeks they had access to it during the study (33% of the weeks in months 4-6).” — Median Copilot usage frequency
- p. 4 ✓ “Figure 1a shows the distribution of individual usage rates over months 4-6; 5% of treated workers used Copilot every week, while 20% never used it at all.” — Extremes of Copilot usage rates
- p. 4 ✓ “As shown in Figure 1c, overall usage peaked at 55% of treated workers in the first weeks of the study as workers explored the new tool and, at some firms, participated in introductory training sessions.” — Peak Copilot usage rate
- p. 4 ✓ “For example, 80% of workers who used Copilot in Outlook in months 4-6 also used Copilot in Teams at least once in the same period.” — Cross-application Copilot usage
- p. 4 ✓ “As shown in Figure 1d, usage rates varied widely and consistently across firms, with average usage rates among treated workers as low as 6.3% per week at one firm over the final 3 months of the study and as high as 70% at another.” — Firm-level Copilot usage variation
- p. 4 ✓ “In telecommunications and technology firms, 45% of treated workers used Copilot each week, but only 25% did at construction and manufacturing firms (see Figure 1b).” — Copilot usage by industry
- p. 6 ✓ “As shown in the first column of Table 1, individual pre-experiment activity in Outlook, Teams, and Word explains only 9.2% of the variation in Copilot adoption for all treated workers in months 4-6.” — R-squared of pre-experiment activity on adoption
- p. 6 ✓ “The .013 coefficient implies that moving from no coworkers with Copilot to the median of 11.9% increases the predicted share of Copilot usage weeks by 0.15 percentage points.” — Effect of coworkers' Copilot access on usage
- p. 6 ✓ “They explain 8.7% of the variation in adoption alone, with explanatory power loading on similar behaviors, and 12% with the individual-level 6The .013 coefficient” — R-squared of firm and individual pre-experiment activity
- p. 7 ✓ “Combining the two sets of predictors explains 21% of the variation in adoption rates (Column 6).” — Combined predictive power for adoption
- p. 7 ✓ “As suggested by Figure 1, industry fixed effects (Column 7) explain only 2.9% of the variation, far less than firm fixed effects.” — R-squared of industry fixed effects
- p. 7 ✓ “Industry fixed effects and indicators for the month each firm entered the study explains 8% of the variation (Column 8).” — R-squared of industry and start month
- p. 7 ✓ “Together, these factors explain 15% of the variation in Copilot use, still less than firm fixed effects alone.” — R-squared of observable characteristics on usage
- p. 8 ✓ “In the pre-period, the average worker spent 11.7 hours per week reading and responding to emails.” — Pre-period email time
- p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” — Reduction in weekly email time
- p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%), while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” — Consolidation of email and uninterrupted time
- p. 8 ✓ “The ITT results rule out effect sizes outside of the interval between -0.01 and 0.21 hours for Teams meetings relative to a mean of 5.22 hours per week.” — Confidence interval for Teams meeting time effect
- p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week, an 8.6% increase from a small pre-period mean, but this effect just misses statistical significance using the sharpened q-values.” — Estimated increase in Word session time
- p. 10 ✓ “Across applications, the last row of the table shows workers spent a quarter of an hour less per week working outside of their modal work hours, a 9% reduction, with somewhat larger time savings in after-hours email work.” — Reduction in out-of-hours session time
- p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE are only modestly different than the full average treatment effects in Table 2 (-1.65 and -1.18 hours for the most and least affected workers) and we cannot reject that treatment effects for these two groups are equal.” — Treatment effect heterogeneity on email time
- p. 10 ✓ “In addition to consolidating their email work into fewer sessions per week, we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2) 13 with no increase in their time spent per email” — Reduction in number of emails read
- p. 10 ✓ “Table 2 shows no significant changes in the number of unique threads replied to or in the time from delivery to reply (we can rule out effect sizes greater than 3.4% of the mean in the ITT estimates for email threads and greater than 4.1% of the mean for reductions in time to reply to emails), suggesting that workers were not ignoring their inboxes or missing emails that required a reply.” — Null effects on email responsiveness
- p. 12 ✓ “Regular Word users with Copilot completed their documents more quickly, consistent with Noy and Zhang (2023), but the ITT point estimate is a savings of only 2% of the pre-period mean, and we cannot rule out that document time to complete increased by as much as 7%.” — Effect on document completion time
- p. 12 ✓ “We estimate that Copilot use also slightly increased the total Word documents authored by the studied workers (we can rule out increases larger than 11% of the pre-period mean and cannot rule out no change).” — Effect on total Word documents authored
- p. 12 ✓ “Time to complete fell the most for collaborative documents (over 2 days, or a 17% reduction), however even these effects are not statistically significant using the sharpened q-values.” — Effect on collaborative document completion time
- p. 12 ✓ “As shown in Appendix Figure B.1, 30% of studied workers have at least one treated coworker during the post-period.” — Share of workers with a treated coworker
- p. 14 ✓ “Using that approach, reported in Appendix Table D.5, we also detect little difference in treatment effects by whether our studied workers had an above or below median share (11.9%) of close coworkers with access to Copilot.” — Team saturation effect differences
- p. 14 ✓ “However, even our “high saturation” teams had, on average, only 39% of coworkers with access to Copilot, so we may simply be unable to detect team-level effects from this experimental design.” — Maximum team saturation of Copilot
- p. 18 ✓ “One firm had more than 500 workers participate in the study (that is, nearly all their initial package of licenses were allocated through the study), while another defied the suggested minimum and had only 68 workers participate.” — Range of participating workers per firm
- p. 18 ✓ “Across firms, the average number of treated workers was 55.8, with a standard deviation of 33.1.” — Average number of treated workers per firm
- p. 18 ✓ “We collected data on the workers at each firm for a maximum of 24 weeks after licenses were allocated.” — Maximum data collection window
- p. 18 ✓ “24 weeks is also the modal length of the post period across firms.” — Modal length of post-period
- p. 18 ✓ “Five firms have shorter treatment periods because they chose to withdraw from the study before 24 weeks.” — Firms withdrawing early
- p. 19 ✓ “The vast majority of workers in our sample used Outlook regularly (6,485 out of 7,137) in the pre-period months, and we suspect we are capturing a large share of work-related email activity.” — Regular Outlook users in sample
- p. 19 ✓ “Our baseline sample for email outcomes includes 6,441 workers for whom we observed email sessions in the experiment period and any pre-period Outlook use.” — Baseline sample for email outcomes
- p. 19 ✓ “We therefore restrict all Word-related analyses to workers with moderate use in the pre-period, indicated by above-median time spent in Word (0.25 hours/week) and above-median number of documents originated as the ‘primary editor’ (0.16 documents/week).” — Criteria for moderate Word use
- p. 19 ✓ “Our main Word sample includes 2,525 workers who meet these criteria.” — Sample size for Word users
- p. 20 ✓ “Workers with near-zero pre-period use of Teams are concentrated in 10 firms, all of whom report primarily using non-Microsoft applications for video meetings.” — Firms excluded from Teams analysis
- p. 20 ✓ “Our main Teams sample includes 6,170 workers in the remaining firms.” — Sample size for Teams users
- p. 20 ✓ “The user’s “working day” is defined as the 8 hours in which they were most active in Outlook, during two fixed months of the pre-period immediately prior to the experiment (June and July 2023).” — Definition of working day
- p. 22 ✓ “Combinations without majority agreement (accounting for 1% of workers with classifiable information) were left unclassified, resulting in a total of 2,073 workers we can categorize into major groups.” — Count of classified workers
- p. 23 ✓ “We add these normalized numbers together for an interaction score and call someone a “coworker” if the score is greater than 8.0.” — Coworker interaction score threshold
- p. 23 ✓ “(Since there are five metrics, if a pair of workers have an entirely average level of interaction, their score would be 5.)” — Average interaction score baseline
- p. 23 ✓ “If an individual has more than 15 coworkers, we take only the 15 with the highest interaction score. The average worker has 7 coworkers.” — Maximum coworker cap

## c. The estimates mapped to the estimands

### e1 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o1 | main | Table 2, col (2) OLS (SE), row Outlook total session time | Difference-in-differences, ITT (OLS) |  | 11.65 | 6.81 |  |  |  | 250145 | -1.37** | -1.37 | mean_difference | hours | 0.13 |  |  | <0.01 |  | individual | p. 9 ✓ “Outlook total session time \| 11.65 \| -1.37** \| -2.03**” | p. 2 ✓ “Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours” |

*Why est_table2_o1 is the main estimate:* Primary ITT specification reported in the main results table.

### e2 — T1 vs C1 on o1

*No estimate mapped.*

### e3 — T1 vs C1 on o1

*No estimate mapped.*

### e4 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o1 | main | Table D.1, col (2) All-months OLS (SE), row Outlook total session time | Difference-in-differences, ITT (OLS) |  | 11.65 | 6.81 |  |  |  | 313461 | -1.29 | -1.29 | mean_difference | hours | 0.1 |  |  |  |  | individual | p. 28 ✓ “Outlook total session time \| 11.65 \| -1.29 \| -1.91” |  |

*Why est_D1_o1 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e5 — T1 vs C1 on o1

*No estimate mapped.*

### e6 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o1 | main | Table D.5, col (3) OLS (SE) Below, row Outlook total session time | Difference-in-differences, ITT (OLS) |  | 11.4 | 7.22 |  |  |  | 115641 | -1.30** | -1.3 | mean_difference | hours | 0.19 |  |  | <0.01 |  | individual | p. 32 ✓ “Outlook total session time \| 11.40 \| 11.88 \| -1.30**” |  |

*Why est_D5_o1 is the main estimate:* Primary ITT specification for below median coworkers.

### e7 — T1 vs C1 on o1

*No estimate mapped.*

### e8 — T1 vs C1 on o1

*No estimate mapped.*

### e9 — T1 vs C1 on o1

*No estimate mapped.*

### e10 — T1 vs C1 on o1

*No estimate mapped.*

### e11 — T1 vs C1 on o1

*No estimate mapped.*

### e12 — T1 vs C1 on o2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o2 | main | Table 2, col (2) OLS (SE), row Outlook sessions | Difference-in-differences, ITT (OLS) |  | 31.67 | 11.08 |  |  |  | 250145 | -3.56** | -3.56 | mean_difference | count | 0.3 |  |  | <0.01 |  | individual | p. 9 ✓ “Outlook sessions \| 31.67 \| -3.56** \| -5.30**” |  |

*Why est_table2_o2 is the main estimate:* Primary ITT specification reported in the main results table.

### e13 — T1 vs C1 on o2

*No estimate mapped.*

### e14 — T1 vs C1 on o2

*No estimate mapped.*

### e15 — T1 vs C1 on o2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o2 | main | Table D.1, col (2) All-months OLS (SE), row Outlook sessions | Difference-in-differences, ITT (OLS) |  | 31.67 | 11.08 |  |  |  | 313461 | -3.58 | -3.58 | mean_difference | count | 0.24 |  |  |  |  | individual | p. 28 ✓ “Outlook sessions \| 31.67 \| -3.58 \| -5.30” |  |

*Why est_D1_o2 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e16 — T1 vs C1 on o2

*No estimate mapped.*

### e17 — T1 vs C1 on o2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o2 | main | Table D.5, col (3) OLS (SE) Below, row Outlook sessions | Difference-in-differences, ITT (OLS) |  | 30.65 | 12.13 |  |  |  | 115641 | -3.25** | -3.25 | mean_difference | count | 0.4 |  |  | <0.01 |  | individual | p. 32 ✓ “Outlook sessions \| 30.65 \| 32.57 \| -3.25**” |  |

*Why est_D5_o2 is the main estimate:* Primary ITT specification for below median coworkers.

### e18 — T1 vs C1 on o2

*No estimate mapped.*

### e19 — T1 vs C1 on o2

*No estimate mapped.*

### e20 — T1 vs C1 on o2

*No estimate mapped.*

### e21 — T1 vs C1 on o2

*No estimate mapped.*

### e22 — T1 vs C1 on o2

*No estimate mapped.*

### e23 — T1 vs C1 on o3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o3 | main | Table 2, col (2) OLS (SE), row Email-free work time | Difference-in-differences, ITT (OLS) |  | 26.18 | 6.77 |  |  |  | 250145 | 1.48** | 1.48 | mean_difference | hours | 0.14 |  |  | <0.01 |  | individual | p. 9 ✓ “Email-free work time \| 26.18 \| 1.48** \| 2.20**” | p. 8 ✓ “opening up almost 1.5 hours per week of time in “non-email” blocks” |

*Why est_table2_o3 is the main estimate:* Primary ITT specification reported in the main results table.

### e24 — T1 vs C1 on o3

*No estimate mapped.*

### e25 — T1 vs C1 on o3

*No estimate mapped.*

### e26 — T1 vs C1 on o3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o3 | main | Table D.1, col (2) All-months OLS (SE), row Email-free work time | Difference-in-differences, ITT (OLS) |  | 26.18 | 6.77 |  |  |  | 313461 | 1.44 | 1.44 | mean_difference | hours | 0.11 |  |  |  |  | individual | p. 28 ✓ “Email-free work time \| 26.18 \| 1.44 \| 2.13” |  |

*Why est_D1_o3 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e27 — T1 vs C1 on o3

*No estimate mapped.*

### e28 — T1 vs C1 on o3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o3 | main | Table D.5, col (3) OLS (SE) Below, row Email-free work time | Difference-in-differences, ITT (OLS) |  | 26.61 | 7.28 |  |  |  | 115641 | 1.34** | 1.34 | mean_difference | hours | 0.2 |  |  | <0.01 |  | individual | p. 32 ✓ “Email-free work time \| 26.61 \| 25.81 \| 1.34**” |  |

*Why est_D5_o3 is the main estimate:* Primary ITT specification for below median coworkers.

### e29 — T1 vs C1 on o3

*No estimate mapped.*

### e30 — T1 vs C1 on o3

*No estimate mapped.*

### e31 — T1 vs C1 on o3

*No estimate mapped.*

### e32 — T1 vs C1 on o3

*No estimate mapped.*

### e33 — T1 vs C1 on o3

*No estimate mapped.*

### e34 — T1 vs C1 on o4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o4 | main | Table 2, col (2) OLS (SE), row Outlook out-of-hours session time | Difference-in-differences, ITT (OLS) |  | 2.19 | 1.84 |  |  |  | 250145 | -0.33** | -0.33 | mean_difference | hours | 0.038 |  |  | <0.01 |  | individual | p. 9 ✓ “Outlook out-of-hours session time \| 2.19 \| -0.33** \| -0.49**” |  |

*Why est_table2_o4 is the main estimate:* Primary ITT specification reported in the main results table.

### e35 — T1 vs C1 on o4

*No estimate mapped.*

### e36 — T1 vs C1 on o4

*No estimate mapped.*

### e37 — T1 vs C1 on o4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o4 | main | Table D.1, col (2) All-months OLS (SE), row Outlook out-of-hours session time | Difference-in-differences, ITT (OLS) |  | 2.19 | 1.84 |  |  |  | 313461 | -0.30 | -0.3 | mean_difference | hours | 0.031 |  |  |  |  | individual | p. 28 ✓ “Outlook out-of-hours session time \| 2.19 \| -0.30” |  |

*Why est_D1_o4 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e38 — T1 vs C1 on o4

*No estimate mapped.*

### e39 — T1 vs C1 on o4

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o4 | main | Table D.5, col (3) OLS (SE) Below, row Outlook out-of-hours session time | Difference-in-differences, ITT (OLS) |  | 2.17 | 1.91 |  |  |  | 115641 | -0.33** | -0.33 | mean_difference | hours | 0.058 |  |  | <0.01 |  | individual | p. 32 ✓ “Outlook out-of-hours session time \| 2.17 \| 2.22 \| -0.33**” |  |

*Why est_D5_o4 is the main estimate:* Primary ITT specification for below median coworkers.

### e40 — T1 vs C1 on o4

*No estimate mapped.*

### e41 — T1 vs C1 on o4

*No estimate mapped.*

### e42 — T1 vs C1 on o4

*No estimate mapped.*

### e43 — T1 vs C1 on o4

*No estimate mapped.*

### e44 — T1 vs C1 on o4

*No estimate mapped.*

### e45 — T1 vs C1 on o5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o5 | main | Table 2, col (2) OLS (SE), row Emails read | Difference-in-differences, ITT (OLS) |  | 160.83 | 117.74 |  |  |  | 223702 | -6.69** | -6.69 | mean_difference | count | 1.62 |  |  | <0.01 |  | individual | p. 9 ✓ “Emails read \| 160.83 \| -6.69** \| -10.02**” | p. 10 ✓ “reading 4% (LATE = 6%) fewer emails each week” |

*Why est_table2_o5 is the main estimate:* Primary ITT specification reported in the main results table.

### e46 — T1 vs C1 on o5

*No estimate mapped.*

### e47 — T1 vs C1 on o5

*No estimate mapped.*

### e48 — T1 vs C1 on o5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o5 | main | Table D.1, col (2) All-months OLS (SE), row Emails read | Difference-in-differences, ITT (OLS) |  | 160.83 | 117.74 |  |  |  | 280932 | -7.46 | -7.46 | mean_difference | count | 1.28 |  |  |  |  | individual | p. 28 ✓ “Emails read \| 160.83 \| -7.46 \| -11.08” |  |

*Why est_D1_o5 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e49 — T1 vs C1 on o5

*No estimate mapped.*

### e50 — T1 vs C1 on o5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o5 | main | Table D.5, col (3) OLS (SE) Below, row Emails read | Difference-in-differences, ITT (OLS) |  | 163.63 | 129.55 |  |  |  | 102415 | -6.13 | -6.13 | mean_difference | count | 2.5 |  |  |  |  | individual | p. 32 ✓ “Emails read \| 163.63 \| 158.39 \| -6.13” |  |

*Why est_D5_o5 is the main estimate:* Primary ITT specification for below median coworkers.

### e51 — T1 vs C1 on o5

*No estimate mapped.*

### e52 — T1 vs C1 on o5

*No estimate mapped.*

### e53 — T1 vs C1 on o5

*No estimate mapped.*

### e54 — T1 vs C1 on o5

*No estimate mapped.*

### e55 — T1 vs C1 on o5

*No estimate mapped.*

### e56 — T1 vs C1 on o6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o6 | main | Table 2, col (2) OLS (SE), row Unique email threads replied to | Difference-in-differences, ITT (OLS) |  | 14.51 | 14.17 |  |  |  | 267887 | -0.16 | -0.16 | mean_difference | count | 0.17 |  |  |  |  | individual | p. 9 ✓ “Unique email threads replied to \| 14.51 \| -0.16 \| -0.24” |  |

*Why est_table2_o6 is the main estimate:* Primary ITT specification reported in the main results table.

### e57 — T1 vs C1 on o6

*No estimate mapped.*

### e58 — T1 vs C1 on o6

*No estimate mapped.*

### e59 — T1 vs C1 on o6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o6 | main | Table D.1, col (2) All-months OLS (SE), row Unique email threads replied to | Difference-in-differences, ITT (OLS) |  | 14.51 | 14.17 |  |  |  | 337149 | -0.18 | -0.18 | mean_difference | count | 0.14 |  |  |  |  | individual | p. 28 ✓ “Unique email threads replied to \| 14.51 \| -0.18” |  |

*Why est_D1_o6 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e60 — T1 vs C1 on o6

*No estimate mapped.*

### e61 — T1 vs C1 on o6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o6 | main | Table D.5, col (3) OLS (SE) Below, row Unique email threads replied to | Difference-in-differences, ITT (OLS) |  | 14.09 | 14.26 |  |  |  | 123711 | -0.020 | -0.02 | mean_difference | count | 0.25 |  |  |  |  | individual | p. 32 ✓ “Unique email threads replied to \| 14.09 \| 14.87 \| -0.020” |  |

*Why est_D5_o6 is the main estimate:* Primary ITT specification for below median coworkers.

### e62 — T1 vs C1 on o6

*No estimate mapped.*

### e63 — T1 vs C1 on o6

*No estimate mapped.*

### e64 — T1 vs C1 on o6

*No estimate mapped.*

### e65 — T1 vs C1 on o6

*No estimate mapped.*

### e66 — T1 vs C1 on o6

*No estimate mapped.*

### e67 — T1 vs C1 on o7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o7 | main | Table 2, col (2) OLS (SE), row Time to reply from email delivery | Difference-in-differences, ITT (OLS) |  | 16.55 | 5.34 |  |  |  | 235121 | -0.33 | -0.33 | mean_difference | hours | 0.17 |  |  |  |  | individual | p. 9 ✓ “Time to reply from email delivery \| 16.55 \| -0.33 \| -0.47” |  |

*Why est_table2_o7 is the main estimate:* Primary ITT specification reported in the main results table.

### e68 — T1 vs C1 on o7

*No estimate mapped.*

### e69 — T1 vs C1 on o7

*No estimate mapped.*

### e70 — T1 vs C1 on o7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o7 | main | Table D.1, col (2) All-months OLS (SE), row Time to reply from email delivery | Difference-in-differences, ITT (OLS) |  | 16.55 | 5.34 |  |  |  | 297804 | -0.17 | -0.17 | mean_difference | hours | 0.13 |  |  |  |  | individual | p. 28 ✓ “Time to reply from email delivery \| 16.55 \| -0.17” |  |

*Why est_D1_o7 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e71 — T1 vs C1 on o7

*No estimate mapped.*

### e72 — T1 vs C1 on o7

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o7 | main | Table D.5, col (3) OLS (SE) Below, row Time to reply from email delivery | Difference-in-differences, ITT (OLS) |  | 16.31 | 5.44 |  |  |  | 105865 | -0.43 | -0.43 | mean_difference | hours | 0.25 |  |  |  |  | individual | p. 32 ✓ “Time to reply from email delivery \| 16.31 \| 16.77 \| -0.43” |  |

*Why est_D5_o7 is the main estimate:* Primary ITT specification for below median coworkers.

### e73 — T1 vs C1 on o7

*No estimate mapped.*

### e74 — T1 vs C1 on o7

*No estimate mapped.*

### e75 — T1 vs C1 on o7

*No estimate mapped.*

### e76 — T1 vs C1 on o7

*No estimate mapped.*

### e77 — T1 vs C1 on o7

*No estimate mapped.*

### e78 — T1 vs C1 on o8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o8 | main | Table 2, col (2) OLS (SE), row Teams meeting time | Difference-in-differences, ITT (OLS) |  | 5.22 | 3.65 |  |  |  | 155003 | 0.10 | 0.1 | mean_difference | hours | 0.054 |  |  |  |  | individual | p. 9 ✓ “Teams meeting time \| 5.22 \| 0.10 \| 0.14” |  |

*Why est_table2_o8 is the main estimate:* Primary ITT specification reported in the main results table.

### e79 — T1 vs C1 on o8

*No estimate mapped.*

### e80 — T1 vs C1 on o8

*No estimate mapped.*

### e81 — T1 vs C1 on o8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o8 | main | Table D.1, col (2) All-months OLS (SE), row Teams meeting time | Difference-in-differences, ITT (OLS) |  | 5.22 | 3.65 |  |  |  | 221116 | 0.081 | 0.081 | mean_difference | hours | 0.046 |  |  |  |  | individual | p. 28 ✓ “Teams meeting time \| 5.22 \| 0.081 \| 0.11” |  |

*Why est_D1_o8 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e82 — T1 vs C1 on o8

*No estimate mapped.*

### e83 — T1 vs C1 on o8

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o8 | main | Table D.5, col (3) OLS (SE) Below, row Teams meeting time | Difference-in-differences, ITT (OLS) |  | 4.64 | 3.71 |  |  |  | 73069 | 0.18 | 0.18 | mean_difference | hours | 0.077 |  |  |  |  | individual | p. 32 ✓ “Teams meeting time \| 4.64 \| 5.77 \| 0.18” |  |

*Why est_D5_o8 is the main estimate:* Primary ITT specification for below median coworkers.

### e84 — T1 vs C1 on o8

*No estimate mapped.*

### e85 — T1 vs C1 on o8

*No estimate mapped.*

### e86 — T1 vs C1 on o8

*No estimate mapped.*

### e87 — T1 vs C1 on o8

*No estimate mapped.*

### e88 — T1 vs C1 on o8

*No estimate mapped.*

### e89 — T1 vs C1 on o9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o9 | main | Table 2, col (2) OLS (SE), row Total Teams meetings attended | Difference-in-differences, ITT (OLS) |  | 9.93 | 6.93 |  |  |  | 253723 | 0.24 | 0.24 | mean_difference | count | 0.11 |  |  |  |  | individual | p. 9 ✓ “Total Teams meetings attended \| 9.93 \| 0.24 \| 0.34” |  |

*Why est_table2_o9 is the main estimate:* Primary ITT specification reported in the main results table.

### e90 — T1 vs C1 on o9

*No estimate mapped.*

### e91 — T1 vs C1 on o9

*No estimate mapped.*

### e92 — T1 vs C1 on o9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o9 | main | Table D.1, col (2) All-months OLS (SE), row Total Teams meetings attended | Difference-in-differences, ITT (OLS) |  | 9.93 | 6.93 |  |  |  | 319836 | 0.20 | 0.2 | mean_difference | count | 0.093 |  |  |  |  | individual | p. 28 ✓ “Total Teams meetings attended \| 9.93 \| 0.20” |  |

*Why est_D1_o9 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e93 — T1 vs C1 on o9

*No estimate mapped.*

### e94 — T1 vs C1 on o9

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o9 | main | Table D.5, col (3) OLS (SE) Below, row Total Teams meetings attended | Difference-in-differences, ITT (OLS) |  | 8.82 | 7.18 |  |  |  | 120781 | 0.37 | 0.37 | mean_difference | count | 0.16 |  |  |  |  | individual | p. 32 ✓ “Total Teams meetings attended \| 8.82 \| 10.96 \| 0.37” |  |

*Why est_D5_o9 is the main estimate:* Primary ITT specification for below median coworkers.

### e95 — T1 vs C1 on o9

*No estimate mapped.*

### e96 — T1 vs C1 on o9

*No estimate mapped.*

### e97 — T1 vs C1 on o9

*No estimate mapped.*

### e98 — T1 vs C1 on o9

*No estimate mapped.*

### e99 — T1 vs C1 on o9

*No estimate mapped.*

### e100 — T1 vs C1 on o10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o10 | main | Table 2, col (2) OLS (SE), row Share of mtgs. attended early/late (%) | Difference-in-differences, ITT (OLS) |  | 30.65 | 11.94 |  |  |  | 128660 | 0.019 | 0.019 | mean_difference | percentage points | 0.27 |  |  |  |  | individual | p. 9 ✓ “Share of mtgs. attended early/late (%) \| 30.65 \| 0.019” |  |

*Why est_table2_o10 is the main estimate:* Primary ITT specification reported in the main results table.

### e101 — T1 vs C1 on o10

*No estimate mapped.*

### e102 — T1 vs C1 on o10

*No estimate mapped.*

### e103 — T1 vs C1 on o10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o10 | main | Table D.1, col (2) All-months OLS (SE), row Share of mtgs. attended early/late (%) | Difference-in-differences, ITT (OLS) |  | 30.65 | 11.94 |  |  |  | 186486 | 0.52 | 0.52 | mean_difference | percentage points | 0.23 |  |  |  |  | individual | p. 28 ✓ “Share of mtgs. attended early/late (%) \| 30.65 \| 0.52” |  |

*Why est_D1_o10 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e104 — T1 vs C1 on o10

*No estimate mapped.*

### e105 — T1 vs C1 on o10

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o10 | main | Table D.5, col (3) OLS (SE) Below, row Share of mtgs. attended early/late (%) | Difference-in-differences, ITT (OLS) |  | 32.57 | 13.3 |  |  |  | 58198 | 0.062 | 0.062 | mean_difference | percentage points | 0.43 |  |  |  |  | individual | p. 32 ✓ “Share of mtgs. attended early/late (%) \| 32.57 \| 28.90 \| 0.062” |  |

*Why est_D5_o10 is the main estimate:* Primary ITT specification for below median coworkers.

### e106 — T1 vs C1 on o10

*No estimate mapped.*

### e107 — T1 vs C1 on o10

*No estimate mapped.*

### e108 — T1 vs C1 on o10

*No estimate mapped.*

### e109 — T1 vs C1 on o10

*No estimate mapped.*

### e110 — T1 vs C1 on o10

*No estimate mapped.*

### e111 — T1 vs C1 on o11

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o11 | main | Table 2, col (2) OLS (SE), row Recurring Teams meeting time | Difference-in-differences, ITT (OLS) |  | 2.32 | 1.93 |  |  |  | 202314 | 0.037 | 0.037 | mean_difference | hours | 0.029 |  |  |  |  | individual | p. 9 ✓ “Recurring Teams meeting time \| 2.32 \| 0.037 \| 0.052” |  |

*Why est_table2_o11 is the main estimate:* Primary ITT specification reported in the main results table.

### e112 — T1 vs C1 on o11

*No estimate mapped.*

### e113 — T1 vs C1 on o11

*No estimate mapped.*

### e114 — T1 vs C1 on o11

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o11 | main | Table D.1, col (2) All-months OLS (SE), row Recurring Teams meeting time | Difference-in-differences, ITT (OLS) |  | 2.32 | 1.93 |  |  |  | 268353 | 0.025 | 0.025 | mean_difference | hours | 0.025 |  |  |  |  | individual | p. 28 ✓ “Recurring Teams meeting time \| 2.32 \| 0.025” |  |

*Why est_D1_o11 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e115 — T1 vs C1 on o11

*No estimate mapped.*

### e116 — T1 vs C1 on o11

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o11 | main | Table D.5, col (3) OLS (SE) Below, row Recurring Teams meeting time | Difference-in-differences, ITT (OLS) |  | 2.12 | 2.01 |  |  |  | 93202 | 0.092 | 0.092 | mean_difference | hours | 0.041 |  |  |  |  | individual | p. 32 ✓ “Recurring Teams meeting time \| 2.12 \| 2.51 \| 0.092” |  |

*Why est_D5_o11 is the main estimate:* Primary ITT specification for below median coworkers.

### e117 — T1 vs C1 on o11

*No estimate mapped.*

### e118 — T1 vs C1 on o11

*No estimate mapped.*

### e119 — T1 vs C1 on o11

*No estimate mapped.*

### e120 — T1 vs C1 on o11

*No estimate mapped.*

### e121 — T1 vs C1 on o11

*No estimate mapped.*

### e122 — T1 vs C1 on o12

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o12 | main | Table 2, col (2) OLS (SE), row Word total session time | Difference-in-differences, ITT (OLS) |  | 1.63 | 1.58 |  |  |  | 104913 | 0.14 | 0.14 | mean_difference | hours | 0.065 |  |  |  |  | individual | p. 9 ✓ “Word total session time \| 1.63 \| 0.14 \| 0.19” | p. 8 ✓ “We estimate an increase in Word session time of 0.14” |

*Why est_table2_o12 is the main estimate:* Primary ITT specification reported in the main results table.

### e123 — T1 vs C1 on o12

*No estimate mapped.*

### e124 — T1 vs C1 on o12

*No estimate mapped.*

### e125 — T1 vs C1 on o12

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o12 | main | Table D.1, col (2) All-months OLS (SE), row Word total session time | Difference-in-differences, ITT (OLS) |  | 1.63 | 1.58 |  |  |  | 132213 | 0.11 | 0.11 | mean_difference | hours | 0.055 |  |  |  |  | individual | p. 28 ✓ “Word total session time \| 1.63 \| 0.11 \| 0.15” |  |

*Why est_D1_o12 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e126 — T1 vs C1 on o12

*No estimate mapped.*

### e127 — T1 vs C1 on o12

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o12 | main | Table D.5, col (3) OLS (SE) Below, row Word total session time | Difference-in-differences, ITT (OLS) |  | 1.66 | 1.62 |  |  |  | 47668 | 0.15 | 0.15 | mean_difference | hours | 0.099 |  |  |  |  | individual | p. 32 ✓ “Word total session time \| 1.66 \| 1.60 \| 0.15” |  |

*Why est_D5_o12 is the main estimate:* Primary ITT specification for below median coworkers.

### e128 — T1 vs C1 on o12

*No estimate mapped.*

### e129 — T1 vs C1 on o12

*No estimate mapped.*

### e130 — T1 vs C1 on o12

*No estimate mapped.*

### e131 — T1 vs C1 on o12

*No estimate mapped.*

### e132 — T1 vs C1 on o12

*No estimate mapped.*

### e133 — T1 vs C1 on o13

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o13 | main | Table 2, col (2) OLS (SE), row Avg. document time to complete | Difference-in-differences, ITT (OLS) |  | 186.54 | 94.2 |  |  |  | 29683 | -3.98 | -3.98 | mean_difference | hours | 8.96 |  |  |  |  | individual | p. 9 ✓ “Avg. document time to complete \| 186.54 \| -3.98” |  |

*Why est_table2_o13 is the main estimate:* Primary ITT specification reported in the main results table.

### e134 — T1 vs C1 on o13

*No estimate mapped.*

### e135 — T1 vs C1 on o13

*No estimate mapped.*

### e136 — T1 vs C1 on o13

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o13 | main | Table D.1, col (2) All-months OLS (SE), row Avg. document time to complete | Difference-in-differences, ITT (OLS) |  | 186.54 | 94.2 |  |  |  | 40366 | -4.93 | -4.93 | mean_difference | hours | 7.16 |  |  |  |  | individual | p. 28 ✓ “Avg. document time to complete \| 186.54 \| -4.93” |  |

*Why est_D1_o13 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e137 — T1 vs C1 on o13

*No estimate mapped.*

### e138 — T1 vs C1 on o13

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o13 | main | Table D.5, col (3) OLS (SE) Below, row Avg. document time to complete | Difference-in-differences, ITT (OLS) |  | 181.22 | 85.21 |  |  |  | 12990 | -8.87 | -8.87 | mean_difference | hours | 13.19 |  |  |  |  | individual | p. 32 ✓ “Avg. document time to complete \| 181.22 \| 191.12 \| -8.87” |  |

*Why est_D5_o13 is the main estimate:* Primary ITT specification for below median coworkers.

### e139 — T1 vs C1 on o13

*No estimate mapped.*

### e140 — T1 vs C1 on o13

*No estimate mapped.*

### e141 — T1 vs C1 on o13

*No estimate mapped.*

### e142 — T1 vs C1 on o13

*No estimate mapped.*

### e143 — T1 vs C1 on o13

*No estimate mapped.*

### e144 — T1 vs C1 on o14

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o14 | main | Table 2, col (2) OLS (SE), row Avg. collaborative document TTC | Difference-in-differences, ITT (OLS) |  | 287.85 | 127.78 |  |  |  | 8700 | -48.03 | -48.03 | mean_difference | hours | 21.5 |  |  |  |  | individual | p. 9 ✓ “Avg. collaborative document TTC \| 287.85 \| -48.03” |  |

*Why est_table2_o14 is the main estimate:* Primary ITT specification reported in the main results table.

### e145 — T1 vs C1 on o14

*No estimate mapped.*

### e146 — T1 vs C1 on o14

*No estimate mapped.*

### e147 — T1 vs C1 on o14

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o14 | main | Table D.1, col (2) All-months OLS (SE), row Avg. collaborative document TTC | Difference-in-differences, ITT (OLS) |  | 287.85 | 127.78 |  |  |  | 11836 | -41.60 | -41.6 | mean_difference | hours | 17.38 |  |  |  |  | individual | p. 28 ✓ “Avg. collaborative document TTC \| 287.85 \| -41.60” |  |

*Why est_D1_o14 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e148 — T1 vs C1 on o14

*No estimate mapped.*

### e149 — T1 vs C1 on o14

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o14 | main | Table D.5, col (3) OLS (SE) Below, row Avg. collaborative document TTC | Difference-in-differences, ITT (OLS) |  | 278.47 | 105.44 |  |  |  | 3349 | -10.54 | -10.54 | mean_difference | hours | 34.91 |  |  |  |  | individual | p. 32 ✓ “Avg. collaborative document TTC \| 278.47 \| 294.27 \| -10.54” |  |

*Why est_D5_o14 is the main estimate:* Primary ITT specification for below median coworkers.

### e150 — T1 vs C1 on o14

*No estimate mapped.*

### e151 — T1 vs C1 on o14

*No estimate mapped.*

### e152 — T1 vs C1 on o14

*No estimate mapped.*

### e153 — T1 vs C1 on o14

*No estimate mapped.*

### e154 — T1 vs C1 on o14

*No estimate mapped.*

### e155 — T1 vs C1 on o15

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o15 | main | Table 2, col (2) OLS (SE), row Avg. non-collaborative document TTC | Difference-in-differences, ITT (OLS) |  | 158.07 | 89.13 |  |  |  | 25252 | 0.16 | 0.16 | mean_difference | hours | 9.07 |  |  |  |  | individual | p. 9 ✓ “Avg. non-collaborative document TTC \| 158.07 \| 0.16” |  |

*Why est_table2_o15 is the main estimate:* Primary ITT specification reported in the main results table.

### e156 — T1 vs C1 on o15

*No estimate mapped.*

### e157 — T1 vs C1 on o15

*No estimate mapped.*

### e158 — T1 vs C1 on o15

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o15 | main | Table D.1, col (2) All-months OLS (SE), row Avg. non-collaborative document TTC | Difference-in-differences, ITT (OLS) |  | 158.07 | 89.13 |  |  |  | 34383 | 0.55 | 0.55 | mean_difference | hours | 7.21 |  |  |  |  | individual | p. 28 ✓ “Avg. non-collaborative document TTC \| 158.07 \| 0.55” |  |

*Why est_D1_o15 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e159 — T1 vs C1 on o15

*No estimate mapped.*

### e160 — T1 vs C1 on o15

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o15 | main | Table D.5, col (3) OLS (SE) Below, row Avg. non-collaborative document TTC | Difference-in-differences, ITT (OLS) |  | 157.59 | 91.69 |  |  |  | 11297 | -10.47 | -10.47 | mean_difference | hours | 13.27 |  |  |  |  | individual | p. 32 ✓ “Avg. non-collaborative document TTC \| 157.59 \| 158.48 \| -10.47” |  |

*Why est_D5_o15 is the main estimate:* Primary ITT specification for below median coworkers.

### e161 — T1 vs C1 on o15

*No estimate mapped.*

### e162 — T1 vs C1 on o15

*No estimate mapped.*

### e163 — T1 vs C1 on o15

*No estimate mapped.*

### e164 — T1 vs C1 on o15

*No estimate mapped.*

### e165 — T1 vs C1 on o15

*No estimate mapped.*

### e166 — T1 vs C1 on o16

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o16 | main | Table 2, col (2) OLS (SE), row Completed documents | Difference-in-differences, ITT (OLS) |  | 0.76 | 0.8 |  |  |  | 77138 | 0.029 | 0.029 | mean_difference | count | 0.025 |  |  |  |  | individual | p. 9 ✓ “Completed documents \| 0.76 \| 0.029 \| 0.039” |  |

*Why est_table2_o16 is the main estimate:* Primary ITT specification reported in the main results table.

### e167 — T1 vs C1 on o16

*No estimate mapped.*

### e168 — T1 vs C1 on o16

*No estimate mapped.*

### e169 — T1 vs C1 on o16

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o16 | main | Table D.1, col (2) All-months OLS (SE), row Completed documents | Difference-in-differences, ITT (OLS) |  | 0.76 | 0.8 |  |  |  | 104438 | 0.030 | 0.03 | mean_difference | count | 0.021 |  |  |  |  | individual | p. 28 ✓ “Completed documents \| 0.76 \| 0.030 \| 0.041” |  |

*Why est_D1_o16 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e170 — T1 vs C1 on o16

*No estimate mapped.*

### e171 — T1 vs C1 on o16

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o16 | main | Table D.5, col (3) OLS (SE) Below, row Completed documents | Difference-in-differences, ITT (OLS) |  | 0.75 | 0.83 |  |  |  | 34743 | 0.076 | 0.076 | mean_difference | count | 0.037 |  |  |  |  | individual | p. 32 ✓ “Completed documents \| 0.75 \| 0.77 \| 0.076” |  |

*Why est_D5_o16 is the main estimate:* Primary ITT specification for below median coworkers.

### e172 — T1 vs C1 on o16

*No estimate mapped.*

### e173 — T1 vs C1 on o16

*No estimate mapped.*

### e174 — T1 vs C1 on o16

*No estimate mapped.*

### e175 — T1 vs C1 on o16

*No estimate mapped.*

### e176 — T1 vs C1 on o16

*No estimate mapped.*

### e177 — T1 vs C1 on o17

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o17 | main | Table 2, col (2) OLS (SE), row Completed collaborative documents | Difference-in-differences, ITT (OLS) |  | 0.14 | 0.21 |  |  |  | 77138 | 0.011 | 0.011 | mean_difference | count | 0.0072 |  |  |  |  | individual | p. 9 ✓ “Completed collaborative documents \| 0.14 \| 0.011” |  |

*Why est_table2_o17 is the main estimate:* Primary ITT specification reported in the main results table.

### e178 — T1 vs C1 on o17

*No estimate mapped.*

### e179 — T1 vs C1 on o17

*No estimate mapped.*

### e180 — T1 vs C1 on o17

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o17 | main | Table D.1, col (2) All-months OLS (SE), row Completed collaborative documents | Difference-in-differences, ITT (OLS) |  | 0.14 | 0.21 |  |  |  | 104438 | 0.012 | 0.012 | mean_difference | count | 0.0062 |  |  |  |  | individual | p. 28 ✓ “Completed collaborative documents \| 0.14 \| 0.012” |  |

*Why est_D1_o17 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e181 — T1 vs C1 on o17

*No estimate mapped.*

### e182 — T1 vs C1 on o17

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o17 | main | Table D.5, col (3) OLS (SE) Below, row Completed collaborative documents | Difference-in-differences, ITT (OLS) |  | 0.12 | 0.21 |  |  |  | 34743 | 0.028 | 0.028 | mean_difference | count | 0.01 |  |  |  |  | individual | p. 32 ✓ “Completed collaborative documents \| 0.12 \| 0.15 \| 0.028” |  |

*Why est_D5_o17 is the main estimate:* Primary ITT specification for below median coworkers.

### e183 — T1 vs C1 on o17

*No estimate mapped.*

### e184 — T1 vs C1 on o17

*No estimate mapped.*

### e185 — T1 vs C1 on o17

*No estimate mapped.*

### e186 — T1 vs C1 on o17

*No estimate mapped.*

### e187 — T1 vs C1 on o17

*No estimate mapped.*

### e188 — T1 vs C1 on o18

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_table2_o18 | main | Table 2, col (2) OLS (SE), row Total out-of-hours session time | Difference-in-differences, ITT (OLS) |  | 2.72 | 2.16 |  |  |  | 244944 | -0.25** | -0.25 | mean_difference | hours | 0.05 |  |  | <0.01 |  | individual | p. 9 ✓ “Total out-of-hours session time \| 2.72 \| -0.25**” |  |

*Why est_table2_o18 is the main estimate:* Primary ITT specification reported in the main results table.

### e189 — T1 vs C1 on o18

*No estimate mapped.*

### e190 — T1 vs C1 on o18

*No estimate mapped.*

### e191 — T1 vs C1 on o18

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D1_o18 | main | Table D.1, col (2) All-months OLS (SE), row Total out-of-hours session time | Difference-in-differences, ITT (OLS) |  | 2.72 | 2.16 |  |  |  | 307005 | -0.24 | -0.24 | mean_difference | hours | 0.042 |  |  |  |  | individual | p. 28 ✓ “Total out-of-hours session time \| 2.72 \| -0.24” |  |

*Why est_D1_o18 is the main estimate:* Primary ITT specification reported in Appendix Table D.1.

### e192 — T1 vs C1 on o18

*No estimate mapped.*

### e193 — T1 vs C1 on o18

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D5_o18 | main | Table D.5, col (3) OLS (SE) Below, row Total out-of-hours session time | Difference-in-differences, ITT (OLS) |  | 2.66 | 2.22 |  |  |  | 112474 | -0.25* | -0.25 | mean_difference | hours | 0.077 |  |  | <0.05 |  | individual | p. 32 ✓ “Total out-of-hours session time \| 2.66 \| 2.78 \| -0.25*” |  |

*Why est_D5_o18 is the main estimate:* Primary ITT specification for below median coworkers.

### e194 — T1 vs C1 on o18

*No estimate mapped.*

### e195 — T1 vs C1 on o18

*No estimate mapped.*

### e196 — T1 vs C1 on o18

*No estimate mapped.*

### e197 — T1 vs C1 on o18

*No estimate mapped.*

### e198 — T1 vs C1 on o18

*No estimate mapped.*

### e199 — T1 vs C1 on o19

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o19 | main | Table D.2, col (2) OLS (SE), row Total emails in email threads replied to | Difference-in-differences, ITT (OLS) |  | 3.86 | 0.84 |  |  |  | 235121 | -0.019 | -0.019 | mean_difference | count | 0.018 |  |  |  |  | individual | p. 29 ✓ “Total emails in email threads replied to \| 3.86 \| -0.019” |  |

*Why est_D2_o19 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e200 — T1 vs C1 on o19

*No estimate mapped.*

### e201 — T1 vs C1 on o19

*No estimate mapped.*

### e202 — T1 vs C1 on o19

*No estimate mapped.*

### e203 — T1 vs C1 on o20

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o20 | main | Table D.2, col (2) OLS (SE), row Average email read duration (s) | Difference-in-differences, ITT (OLS) |  | 83.73 | 64.28 |  |  |  | 223680 | -1.82 | -1.82 | mean_difference | s | 1.26 |  |  |  |  | individual | p. 29 ✓ “Average email read duration (s) \| 83.73 \| -1.82” |  |

*Why est_D2_o20 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e204 — T1 vs C1 on o20

*No estimate mapped.*

### e205 — T1 vs C1 on o20

*No estimate mapped.*

### e206 — T1 vs C1 on o20

*No estimate mapped.*

### e207 — T1 vs C1 on o21

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o21 | main | Table D.2, col (2) OLS (SE), row Total recurring meetings | Difference-in-differences, ITT (OLS) |  | 4.13 | 3.45 |  |  |  | 202314 | 0.11 | 0.11 | mean_difference | count | 0.051 |  |  |  |  | individual | p. 29 ✓ “Total recurring meetings \| 4.13 \| 0.11 \| 0.16” |  |

*Why est_D2_o21 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e208 — T1 vs C1 on o21

*No estimate mapped.*

### e209 — T1 vs C1 on o21

*No estimate mapped.*

### e210 — T1 vs C1 on o21

*No estimate mapped.*

### e211 — T1 vs C1 on o22

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o22 | main | Table D.2, col (2) OLS (SE), row Big, short meetings | Difference-in-differences, ITT (OLS) |  | 1.08 | 1.26 |  |  |  | 202314 | 0.061* | 0.061 | mean_difference | count | 0.021 |  |  | <0.05 |  | individual | p. 29 ✓ “Big, short meetings \| 1.08 \| 0.061* \| 0.085*” |  |

*Why est_D2_o22 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e212 — T1 vs C1 on o22

*No estimate mapped.*

### e213 — T1 vs C1 on o22

*No estimate mapped.*

### e214 — T1 vs C1 on o22

*No estimate mapped.*

### e215 — T1 vs C1 on o23

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o23 | main | Table D.2, col (2) OLS (SE), row Big, long meetings | Difference-in-differences, ITT (OLS) |  | 0.9 | 0.78 |  |  |  | 202314 | 0.024 | 0.024 | mean_difference | count | 0.013 |  |  |  |  | individual | p. 29 ✓ “Big, long meetings \| 0.90 \| 0.024 \| 0.034” |  |

*Why est_D2_o23 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e216 — T1 vs C1 on o23

*No estimate mapped.*

### e217 — T1 vs C1 on o23

*No estimate mapped.*

### e218 — T1 vs C1 on o23

*No estimate mapped.*

### e219 — T1 vs C1 on o24

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o24 | main | Table D.2, col (2) OLS (SE), row Small, short meetings | Difference-in-differences, ITT (OLS) |  | 6.73 | 4.63 |  |  |  | 202314 | 0.13 | 0.13 | mean_difference | count | 0.07 |  |  |  |  | individual | p. 29 ✓ “Small, short meetings \| 6.73 \| 0.13 \| 0.18” |  |

*Why est_D2_o24 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e220 — T1 vs C1 on o24

*No estimate mapped.*

### e221 — T1 vs C1 on o24

*No estimate mapped.*

### e222 — T1 vs C1 on o24

*No estimate mapped.*

### e223 — T1 vs C1 on o25

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o25 | main | Table D.2, col (2) OLS (SE), row Small, long meetings | Difference-in-differences, ITT (OLS) |  | 1.21 | 0.98 |  |  |  | 202314 | 0.0011 | 0.0011 | mean_difference | count | 0.018 |  |  |  |  | individual | p. 29 ✓ “Small, long meetings \| 1.21 \| 0.0011 \| 0.0015” |  |

*Why est_D2_o25 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e224 — T1 vs C1 on o25

*No estimate mapped.*

### e225 — T1 vs C1 on o25

*No estimate mapped.*

### e226 — T1 vs C1 on o25

*No estimate mapped.*

### e227 — T1 vs C1 on o26

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o26 | main | Table D.2, col (2) OLS (SE), row Teams out-of-hours meeting time | Difference-in-differences, ITT (OLS) |  | 0.36 | 0.5 |  |  |  | 239620 | 0.0087 | 0.0087 | mean_difference | hours | 0.019 |  |  |  |  | individual | p. 29 ✓ “Teams out-of-hours meeting time \| 0.36 \| 0.0087” |  |

*Why est_D2_o26 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e228 — T1 vs C1 on o26

*No estimate mapped.*

### e229 — T1 vs C1 on o26

*No estimate mapped.*

### e230 — T1 vs C1 on o26

*No estimate mapped.*

### e231 — T1 vs C1 on o27

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D2_o27 | main | Table D.2, col (2) OLS (SE), row Word out-of-hours session time | Difference-in-differences, ITT (OLS) |  | 0.33 | 0.39 |  |  |  | 101985 | 0.037 | 0.037 | mean_difference | hours | 0.025 |  |  |  |  | individual | p. 29 ✓ “Word out-of-hours session time \| 0.33 \| 0.037” |  |

*Why est_D2_o27 is the main estimate:* Primary ITT specification reported in Appendix Table D.2.

### e232 — T1 vs C1 on o27

*No estimate mapped.*

### e233 — T1 vs C1 on o27

*No estimate mapped.*

### e234 — T1 vs C1 on o27

*No estimate mapped.*

### e235 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D4_EN_top | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time | CATE, group-average treatment effect, elastic net |  |  |  |  |  |  |  | -1.649 | -1.649 | mean_difference | hours |  | [-3.09, -0.251] | 0.021 |  |  |  | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029” |  |

*Why est_D4_EN_top is the main estimate:* Primary CATE specification for top 20% Elastic Net group.

### e236 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D4_EN_bot | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time | CATE, group-average treatment effect, elastic net |  |  |  |  |  |  |  | -1.177 | -1.177 | mean_difference | hours |  | [-2.24, -0.139] | 0.027 |  |  |  | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029” |  |

*Why est_D4_EN_bot is the main estimate:* Primary CATE specification for bottom 20% Elastic Net group.

### e237 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D4_EN_diff | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time | CATE, group-average treatment effect, elastic net difference |  |  |  |  |  |  |  | 0.532 | 0.532 | difference_in_differences | hours |  | [-1.187, 2.255] | 0.551 |  |  |  | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029” |  |

*Why est_D4_EN_diff is the main estimate:* Primary CATE specification for difference between top and bottom Elastic Net groups.

### e238 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D4_NN_top | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G5), row Outlook total session time | CATE, group-average treatment effect, neural net |  |  |  |  |  |  |  | -1.467 | -1.467 | mean_difference | hours |  | [-2.741, -0.213] | 0.022 |  |  |  | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029” |  |

*Why est_D4_NN_top is the main estimate:* Primary CATE specification for top 20% Neural Net group.

### e239 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D4_NN_bot | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time | CATE, group-average treatment effect, neural net |  |  |  |  |  |  |  | -1.029 | -1.029 | mean_difference | hours |  | [-2.165, 0.106] | 0.075 |  |  |  | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029” |  |

*Why est_D4_NN_bot is the main estimate:* Primary CATE specification for bottom 20% Neural Net group.

### e240 — T1 vs C1 on o1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_D4_NN_diff | main | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time | CATE, group-average treatment effect, neural net difference |  |  |  |  |  |  |  | 0.466 | 0.466 | difference_in_differences | hours |  | [-1.279, 2.197] | 0.505 |  |  |  | p. 31 ✓ “Outlook total session time \| -1.649 \| -1.177 \| 0.532 \| -1.467 \| -1.029” |  |

*Why est_D4_NN_diff is the main estimate:* Primary CATE specification for difference between top and bottom Neural Net groups.

### Estimands without a number

- e7: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e18: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e29: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e40: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e51: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e62: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e73: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e84: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e95: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e106: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e117: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e128: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e139: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e150: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e161: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e172: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e183: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e194: Table D.5 reports baseline effects for 'Below' and interaction effects 'Delta(Above)' but does not print the absolute effect for 'Above'.
- e10: Figure 2 event study estimates are plotted but not printed.
- e21: Figure D.1 event study estimates are plotted but not printed.
- e32: Figure D.1 event study estimates are plotted but not printed.
- e43: Figure D.1 event study estimates are plotted but not printed.
- e54: Figure D.1 event study estimates are plotted but not printed.
- e65: Figure D.1 event study estimates are plotted but not printed.
- e76: Figure D.1 event study estimates are plotted but not printed.
- e87: Figure 2 event study estimates are plotted but not printed.
- e98: Figure D.1 event study estimates are plotted but not printed.
- e109: Figure D.1 event study estimates are plotted but not printed.
- e120: Figure D.1 event study estimates are plotted but not printed.
- e131: Figure 2 event study estimates are plotted but not printed.
- e142: Figure D.2 event study estimates are plotted but not printed.
- e153: Figure D.2 event study estimates are plotted but not printed.
- e164: Figure D.2 event study estimates are plotted but not printed.
- e175: Figure D.2 event study estimates are plotted but not printed.
- e186: Figure D.2 event study estimates are plotted but not printed.
- e197: Figure D.2 event study estimates are plotted but not printed.
- e201: Figure D.3 event study estimates are plotted but not printed.
- e205: Figure D.3 event study estimates are plotted but not printed.
- e209: Figure D.3 event study estimates are plotted but not printed.
- e213: Figure D.3 event study estimates are plotted but not printed.
- e217: Figure D.3 event study estimates are plotted but not printed.
- e221: Figure D.3 event study estimates are plotted but not printed.
- e225: Figure D.3 event study estimates are plotted but not printed.
- e229: Figure D.3 event study estimates are plotted but not printed.
- e233: Figure D.3 event study estimates are plotted but not printed.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, Columns 2 and 3: Teammate treatment and Direct x Teammate treatment spillover effects.
- Table D.3, All columns: Reduced-form correlations of application-specific Copilot usage.
- Table D.4, Panel (a): Best linear predictors of Conditional Average Treatment Effects (CATEs).
- Table D.5, Columns 4 and 6: Differences in treatment effects for workers with above-median treated coworkers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["private_admin_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 1 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 1 ✓) |
| period_end_month | 10 |
| sample_size | 7137 (p. 3 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study was conducted with 66 large firms where participating knowledge workers were randomly assigned Microsoft 365 Copilot licenses." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Routine knowledge work" |
| task_label | "other" [proposed: knowledge work] (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Workers performed their regular knowledge work using Microsoft Office applications." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "participating workers" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | 3453 (p. 24 ✓) |
| arm_description | "Continued working with current technologies without Copilot." (p. 1 ✓) |
| arm_notes | null |
| ai_model | null (p. 1 ✓) |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null (p. 1 ✓) |
| ai_measure | null (p. 1 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treated" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "participating workers" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | 3684 (p. 24 ✓) |
| arm_description | "Access to Microsoft 365 Copilot." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 138 result row(s) (69 reference-arm rows, 138 marked main). Quotes found: 251/251.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Outlook total session time | full | months 4-6 | reference | ✓ |  | 11.65 | 6.81 |  |  |  | Table 2, col (2) OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | full | months 4-6 | main | ✓ |  |  |  | -1.37** | 0.13 | <0.01 | Table 2, col (2) OLS (SE), row Outlook total session time |
| T1 | C |  | Outlook sessions | full | months 4-6 | reference | ✓ |  | 31.67 | 11.08 |  |  |  | Table 2, col (2) OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | full | months 4-6 | main | ✓ |  |  |  | -3.56** | 0.3 | <0.01 | Table 2, col (2) OLS (SE), row Outlook sessions |
| T1 | C |  | Email-free work time | full | months 4-6 | reference | ✓ |  | 26.18 | 6.77 |  |  |  | Table 2, col (2) OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | full | months 4-6 | main | ✓ |  |  |  | 1.48** | 0.14 | <0.01 | Table 2, col (2) OLS (SE), row Email-free work time |
| T1 | C |  | Outlook out-of-hours session time | full | months 4-6 | reference | ✓ |  | 2.19 | 1.84 |  |  |  | Table 2, col (2) OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | full | months 4-6 | main | ✓ |  |  |  | -0.33** | 0.038 | <0.01 | Table 2, col (2) OLS (SE), row Outlook out-of-hours session time |
| T1 | C |  | Emails read | full | months 4-6 | reference | ✓ |  | 160.83 | 117.74 |  |  |  | Table 2, col (2) OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | full | months 4-6 | main | ✓ |  |  |  | -6.69** | 1.62 | <0.01 | Table 2, col (2) OLS (SE), row Emails read |
| T1 | C |  | Unique email threads replied to | full | months 4-6 | reference | ✓ |  | 14.51 | 14.17 |  |  |  | Table 2, col (2) OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | full | months 4-6 | main | ✓ |  |  |  | -0.16 | 0.17 |  | Table 2, col (2) OLS (SE), row Unique email threads replied to |
| T1 | C |  | Time to reply from email delivery | full | months 4-6 | reference | ✓ |  | 16.55 | 5.34 |  |  |  | Table 2, col (2) OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | full | months 4-6 | main | ✓ |  |  |  | -0.33 | 0.17 |  | Table 2, col (2) OLS (SE), row Time to reply from email delivery |
| T1 | C |  | Teams meeting time | full | months 4-6 | reference | ✓ |  | 5.22 | 3.65 |  |  |  | Table 2, col (2) OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | full | months 4-6 | main | ✓ |  |  |  | 0.10 | 0.054 |  | Table 2, col (2) OLS (SE), row Teams meeting time |
| T1 | C |  | Total Teams meetings attended | full | months 4-6 | reference | ✓ |  | 9.93 | 6.93 |  |  |  | Table 2, col (2) OLS (SE), row Total Teams meetings attended |
| T1 | T1 | C | Total Teams meetings attended | full | months 4-6 | main | ✓ |  |  |  | 0.24 | 0.11 |  | Table 2, col (2) OLS (SE), row Total Teams meetings attended |
| T1 | C |  | Share of mtgs. attended early/late (%) | full | months 4-6 | reference | ✓ |  | 30.65 | 11.94 |  |  |  | Table 2, col (2) OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | T1 | C | Share of mtgs. attended early/late (%) | full | months 4-6 | main | ✓ |  |  |  | 0.019 | 0.27 |  | Table 2, col (2) OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | C |  | Recurring Teams meeting time | full | months 4-6 | reference | ✓ |  | 2.32 | 1.93 |  |  |  | Table 2, col (2) OLS (SE), row Recurring Teams meeting time |
| T1 | T1 | C | Recurring Teams meeting time | full | months 4-6 | main | ✓ |  |  |  | 0.037 | 0.029 |  | Table 2, col (2) OLS (SE), row Recurring Teams meeting time |
| T1 | C |  | Word total session time | full | months 4-6 | reference | ✓ |  | 1.63 | 1.58 |  |  |  | Table 2, col (2) OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | full | months 4-6 | main | ✓ |  |  |  | 0.14 | 0.065 |  | Table 2, col (2) OLS (SE), row Word total session time |
| T1 | C |  | Avg. document time to complete | full | months 4-6 | reference | ✓ |  | 186.54 | 94.2 |  |  |  | Table 2, col (2) OLS (SE), row Avg. document time to complete |
| T1 | T1 | C | Avg. document time to complete | full | months 4-6 | main | ✓ |  |  |  | -3.98 | 8.96 |  | Table 2, col (2) OLS (SE), row Avg. document time to complete |
| T1 | C |  | Avg. collaborative document TTC | full | months 4-6 | reference | ✓ |  | 287.85 | 127.78 |  |  |  | Table 2, col (2) OLS (SE), row Avg. collaborative document TTC |
| T1 | T1 | C | Avg. collaborative document TTC | full | months 4-6 | main | ✓ |  |  |  | -48.03 | 21.5 |  | Table 2, col (2) OLS (SE), row Avg. collaborative document TTC |
| T1 | C |  | Avg. non-collaborative document TTC | full | months 4-6 | reference | ✓ |  | 158.07 | 89.13 |  |  |  | Table 2, col (2) OLS (SE), row Avg. non-collaborative document TTC |
| T1 | T1 | C | Avg. non-collaborative document TTC | full | months 4-6 | main | ✓ |  |  |  | 0.16 | 9.07 |  | Table 2, col (2) OLS (SE), row Avg. non-collaborative document TTC |
| T1 | C |  | Completed documents | full | months 4-6 | reference | ✓ |  | 0.76 | 0.8 |  |  |  | Table 2, col (2) OLS (SE), row Completed documents |
| T1 | T1 | C | Completed documents | full | months 4-6 | main | ✓ |  |  |  | 0.029 | 0.025 |  | Table 2, col (2) OLS (SE), row Completed documents |
| T1 | C |  | Completed collaborative documents | full | months 4-6 | reference | ✓ |  | 0.14 | 0.21 |  |  |  | Table 2, col (2) OLS (SE), row Completed collaborative documents |
| T1 | T1 | C | Completed collaborative documents | full | months 4-6 | main | ✓ |  |  |  | 0.011 | 0.0072 |  | Table 2, col (2) OLS (SE), row Completed collaborative documents |
| T1 | C |  | Total out-of-hours session time | full | months 4-6 | reference | ✓ |  | 2.72 | 2.16 |  |  |  | Table 2, col (2) OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | full | months 4-6 | main | ✓ |  |  |  | -0.25** | 0.05 | <0.01 | Table 2, col (2) OLS (SE), row Total out-of-hours session time |
| T1 | C |  | Outlook total session time | full | all post-period weeks | reference | ✓ |  | 11.65 | 6.81 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | full | all post-period weeks | main | ✓ |  |  |  | -1.29 | 0.1 |  | Table D.1, col (2) All-months OLS (SE), row Outlook total session time |
| T1 | C |  | Outlook sessions | full | all post-period weeks | reference | ✓ |  | 31.67 | 11.08 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Outlook sessions |
| T1 | T1 | C | Outlook sessions | full | all post-period weeks | main | ✓ |  |  |  | -3.58 | 0.24 |  | Table D.1, col (2) All-months OLS (SE), row Outlook sessions |
| T1 | C |  | Email-free work time | full | all post-period weeks | reference | ✓ |  | 26.18 | 6.77 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Email-free work time |
| T1 | T1 | C | Email-free work time | full | all post-period weeks | main | ✓ |  |  |  | 1.44 | 0.11 |  | Table D.1, col (2) All-months OLS (SE), row Email-free work time |
| T1 | C |  | Outlook out-of-hours session time | full | all post-period weeks | reference | ✓ |  | 2.19 | 1.84 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | full | all post-period weeks | main | ✓ |  |  |  | -0.30 | 0.031 |  | Table D.1, col (2) All-months OLS (SE), row Outlook out-of-hours session time |
| T1 | C |  | Emails read | full | all post-period weeks | reference | ✓ |  | 160.83 | 117.74 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Emails read |
| T1 | T1 | C | Emails read | full | all post-period weeks | main | ✓ |  |  |  | -7.46 | 1.28 |  | Table D.1, col (2) All-months OLS (SE), row Emails read |
| T1 | C |  | Unique email threads replied to | full | all post-period weeks | reference | ✓ |  | 14.51 | 14.17 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | full | all post-period weeks | main | ✓ |  |  |  | -0.18 | 0.14 |  | Table D.1, col (2) All-months OLS (SE), row Unique email threads replied to |
| T1 | C |  | Time to reply from email delivery | full | all post-period weeks | reference | ✓ |  | 16.55 | 5.34 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | full | all post-period weeks | main | ✓ |  |  |  | -0.17 | 0.13 |  | Table D.1, col (2) All-months OLS (SE), row Time to reply from email delivery |
| T1 | C |  | Teams meeting time | full | all post-period weeks | reference | ✓ |  | 5.22 | 3.65 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Teams meeting time |
| T1 | T1 | C | Teams meeting time | full | all post-period weeks | main | ✓ |  |  |  | 0.081 | 0.046 |  | Table D.1, col (2) All-months OLS (SE), row Teams meeting time |
| T1 | C |  | Total Teams meetings attended | full | all post-period weeks | reference | ✓ |  | 9.93 | 6.93 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Total Teams meetings attended |
| T1 | T1 | C | Total Teams meetings attended | full | all post-period weeks | main | ✓ |  |  |  | 0.20 | 0.093 |  | Table D.1, col (2) All-months OLS (SE), row Total Teams meetings attended |
| T1 | C |  | Share of mtgs. attended early/late (%) | full | all post-period weeks | reference | ✓ |  | 30.65 | 11.94 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | T1 | C | Share of mtgs. attended early/late (%) | full | all post-period weeks | main | ✓ |  |  |  | 0.52 | 0.23 |  | Table D.1, col (2) All-months OLS (SE), row Share of mtgs. attended early/late (%) |
| T1 | C |  | Recurring Teams meeting time | full | all post-period weeks | reference | ✓ |  | 2.32 | 1.93 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Recurring Teams meeting time |
| T1 | T1 | C | Recurring Teams meeting time | full | all post-period weeks | main | ✓ |  |  |  | 0.025 | 0.025 |  | Table D.1, col (2) All-months OLS (SE), row Recurring Teams meeting time |
| T1 | C |  | Word total session time | full | all post-period weeks | reference | ✓ |  | 1.63 | 1.58 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Word total session time |
| T1 | T1 | C | Word total session time | full | all post-period weeks | main | ✓ |  |  |  | 0.11 | 0.055 |  | Table D.1, col (2) All-months OLS (SE), row Word total session time |
| T1 | C |  | Avg. document time to complete | full | all post-period weeks | reference | ✓ |  | 186.54 | 94.2 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Avg. document time to complete |
| T1 | T1 | C | Avg. document time to complete | full | all post-period weeks | main | ✓ |  |  |  | -4.93 | 7.16 |  | Table D.1, col (2) All-months OLS (SE), row Avg. document time to complete |
| T1 | C |  | Avg. collaborative document TTC | full | all post-period weeks | reference | ✓ |  | 287.85 | 127.78 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Avg. collaborative document TTC |
| T1 | T1 | C | Avg. collaborative document TTC | full | all post-period weeks | main | ✓ |  |  |  | -41.60 | 17.38 |  | Table D.1, col (2) All-months OLS (SE), row Avg. collaborative document TTC |
| T1 | C |  | Avg. non-collaborative document TTC | full | all post-period weeks | reference | ✓ |  | 158.07 | 89.13 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Avg. non-collaborative document TTC |
| T1 | T1 | C | Avg. non-collaborative document TTC | full | all post-period weeks | main | ✓ |  |  |  | 0.55 | 7.21 |  | Table D.1, col (2) All-months OLS (SE), row Avg. non-collaborative document TTC |
| T1 | C |  | Completed documents | full | all post-period weeks | reference | ✓ |  | 0.76 | 0.8 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Completed documents |
| T1 | T1 | C | Completed documents | full | all post-period weeks | main | ✓ |  |  |  | 0.030 | 0.021 |  | Table D.1, col (2) All-months OLS (SE), row Completed documents |
| T1 | C |  | Completed collaborative documents | full | all post-period weeks | reference | ✓ |  | 0.14 | 0.21 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Completed collaborative documents |
| T1 | T1 | C | Completed collaborative documents | full | all post-period weeks | main | ✓ |  |  |  | 0.012 | 0.0062 |  | Table D.1, col (2) All-months OLS (SE), row Completed collaborative documents |
| T1 | C |  | Total out-of-hours session time | full | all post-period weeks | reference | ✓ |  | 2.72 | 2.16 |  |  |  | Table D.1, col (2) All-months OLS (SE), row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | full | all post-period weeks | main | ✓ |  |  |  | -0.24 | 0.042 |  | Table D.1, col (2) All-months OLS (SE), row Total out-of-hours session time |
| T1 | C |  | Total emails in email threads replied to | full | months 4-6 | reference | ✓ |  | 3.86 | 0.84 |  |  |  | Table D.2, col (2) OLS (SE), row Total emails in email threads replied to |
| T1 | T1 | C | Total emails in email threads replied to | full | months 4-6 | main | ✓ |  |  |  | -0.019 | 0.018 |  | Table D.2, col (2) OLS (SE), row Total emails in email threads replied to |
| T1 | C |  | Average email read duration (s) | full | months 4-6 | reference | ✓ |  | 83.73 | 64.28 |  |  |  | Table D.2, col (2) OLS (SE), row Average email read duration (s) |
| T1 | T1 | C | Average email read duration (s) | full | months 4-6 | main | ✓ |  |  |  | -1.82 | 1.26 |  | Table D.2, col (2) OLS (SE), row Average email read duration (s) |
| T1 | C |  | Total recurring meetings | full | months 4-6 | reference | ✓ |  | 4.13 | 3.45 |  |  |  | Table D.2, col (2) OLS (SE), row Total recurring meetings |
| T1 | T1 | C | Total recurring meetings | full | months 4-6 | main | ✓ |  |  |  | 0.11 | 0.051 |  | Table D.2, col (2) OLS (SE), row Total recurring meetings |
| T1 | C |  | Big, short meetings | full | months 4-6 | reference | ✓ |  | 1.08 | 1.26 |  |  |  | Table D.2, col (2) OLS (SE), row Big, short meetings |
| T1 | T1 | C | Big, short meetings | full | months 4-6 | main | ✓ |  |  |  | 0.061* | 0.021 | <0.05 | Table D.2, col (2) OLS (SE), row Big, short meetings |
| T1 | C |  | Big, long meetings | full | months 4-6 | reference | ✓ |  | 0.9 | 0.78 |  |  |  | Table D.2, col (2) OLS (SE), row Big, long meetings |
| T1 | T1 | C | Big, long meetings | full | months 4-6 | main | ✓ |  |  |  | 0.024 | 0.013 |  | Table D.2, col (2) OLS (SE), row Big, long meetings |
| T1 | C |  | Small, short meetings | full | months 4-6 | reference | ✓ |  | 6.73 | 4.63 |  |  |  | Table D.2, col (2) OLS (SE), row Small, short meetings |
| T1 | T1 | C | Small, short meetings | full | months 4-6 | main | ✓ |  |  |  | 0.13 | 0.07 |  | Table D.2, col (2) OLS (SE), row Small, short meetings |
| T1 | C |  | Small, long meetings | full | months 4-6 | reference | ✓ |  | 1.21 | 0.98 |  |  |  | Table D.2, col (2) OLS (SE), row Small, long meetings |
| T1 | T1 | C | Small, long meetings | full | months 4-6 | main | ✓ |  |  |  | 0.0011 | 0.018 |  | Table D.2, col (2) OLS (SE), row Small, long meetings |
| T1 | C |  | Teams out-of-hours meeting time | full | months 4-6 | reference | ✓ |  | 0.36 | 0.5 |  |  |  | Table D.2, col (2) OLS (SE), row Teams out-of-hours meeting time |
| T1 | T1 | C | Teams out-of-hours meeting time | full | months 4-6 | main | ✓ |  |  |  | 0.0087 | 0.019 |  | Table D.2, col (2) OLS (SE), row Teams out-of-hours meeting time |
| T1 | C |  | Word out-of-hours session time | full | months 4-6 | reference | ✓ |  | 0.33 | 0.39 |  |  |  | Table D.2, col (2) OLS (SE), row Word out-of-hours session time |
| T1 | T1 | C | Word out-of-hours session time | full | months 4-6 | main | ✓ |  |  |  | 0.037 | 0.025 |  | Table D.2, col (2) OLS (SE), row Word out-of-hours session time |
| T1 | C |  | Outlook total session time | below median treated coworkers | months 4-6 | reference | ✓ |  | 11.4 | 7.22 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -1.30** | 0.19 | <0.01 | Table D.5, col (3) OLS (SE) Below, row Outlook total session time |
| T1 | C |  | Outlook sessions | below median treated coworkers | months 4-6 | reference | ✓ |  | 30.65 | 12.13 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Outlook sessions |
| T1 | T1 | C | Outlook sessions | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -3.25** | 0.4 | <0.01 | Table D.5, col (3) OLS (SE) Below, row Outlook sessions |
| T1 | C |  | Email-free work time | below median treated coworkers | months 4-6 | reference | ✓ |  | 26.61 | 7.28 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Email-free work time |
| T1 | T1 | C | Email-free work time | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 1.34** | 0.2 | <0.01 | Table D.5, col (3) OLS (SE) Below, row Email-free work time |
| T1 | C |  | Outlook out-of-hours session time | below median treated coworkers | months 4-6 | reference | ✓ |  | 2.17 | 1.91 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Outlook out-of-hours session time |
| T1 | T1 | C | Outlook out-of-hours session time | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -0.33** | 0.058 | <0.01 | Table D.5, col (3) OLS (SE) Below, row Outlook out-of-hours session time |
| T1 | C |  | Emails read | below median treated coworkers | months 4-6 | reference | ✓ |  | 163.63 | 129.55 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Emails read |
| T1 | T1 | C | Emails read | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -6.13 | 2.5 |  | Table D.5, col (3) OLS (SE) Below, row Emails read |
| T1 | C |  | Unique email threads replied to | below median treated coworkers | months 4-6 | reference | ✓ |  | 14.09 | 14.26 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Unique email threads replied to |
| T1 | T1 | C | Unique email threads replied to | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -0.020 | 0.25 |  | Table D.5, col (3) OLS (SE) Below, row Unique email threads replied to |
| T1 | C |  | Time to reply from email delivery | below median treated coworkers | months 4-6 | reference | ✓ |  | 16.31 | 5.44 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Time to reply from email delivery |
| T1 | T1 | C | Time to reply from email delivery | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -0.43 | 0.25 |  | Table D.5, col (3) OLS (SE) Below, row Time to reply from email delivery |
| T1 | C |  | Teams meeting time | below median treated coworkers | months 4-6 | reference | ✓ |  | 4.64 | 3.71 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Teams meeting time |
| T1 | T1 | C | Teams meeting time | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 0.18 | 0.077 |  | Table D.5, col (3) OLS (SE) Below, row Teams meeting time |
| T1 | C |  | Total Teams meetings attended | below median treated coworkers | months 4-6 | reference | ✓ |  | 8.82 | 7.18 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Total Teams meetings attended |
| T1 | T1 | C | Total Teams meetings attended | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 0.37 | 0.16 |  | Table D.5, col (3) OLS (SE) Below, row Total Teams meetings attended |
| T1 | C |  | Share of mtgs. attended early/late (%) | below median treated coworkers | months 4-6 | reference | ✓ |  | 32.57 | 13.3 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Share of mtgs. attended early/late (%) |
| T1 | T1 | C | Share of mtgs. attended early/late (%) | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 0.062 | 0.43 |  | Table D.5, col (3) OLS (SE) Below, row Share of mtgs. attended early/late (%) |
| T1 | C |  | Recurring Teams meeting time | below median treated coworkers | months 4-6 | reference | ✓ |  | 2.12 | 2.01 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Recurring Teams meeting time |
| T1 | T1 | C | Recurring Teams meeting time | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 0.092 | 0.041 |  | Table D.5, col (3) OLS (SE) Below, row Recurring Teams meeting time |
| T1 | C |  | Word total session time | below median treated coworkers | months 4-6 | reference | ✓ |  | 1.66 | 1.62 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Word total session time |
| T1 | T1 | C | Word total session time | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 0.15 | 0.099 |  | Table D.5, col (3) OLS (SE) Below, row Word total session time |
| T1 | C |  | Avg. document time to complete | below median treated coworkers | months 4-6 | reference | ✓ |  | 181.22 | 85.21 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Avg. document time to complete |
| T1 | T1 | C | Avg. document time to complete | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -8.87 | 13.19 |  | Table D.5, col (3) OLS (SE) Below, row Avg. document time to complete |
| T1 | C |  | Avg. collaborative document TTC | below median treated coworkers | months 4-6 | reference | ✓ |  | 278.47 | 105.44 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Avg. collaborative document TTC |
| T1 | T1 | C | Avg. collaborative document TTC | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -10.54 | 34.91 |  | Table D.5, col (3) OLS (SE) Below, row Avg. collaborative document TTC |
| T1 | C |  | Avg. non-collaborative document TTC | below median treated coworkers | months 4-6 | reference | ✓ |  | 157.59 | 91.69 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Avg. non-collaborative document TTC |
| T1 | T1 | C | Avg. non-collaborative document TTC | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -10.47 | 13.27 |  | Table D.5, col (3) OLS (SE) Below, row Avg. non-collaborative document TTC |
| T1 | C |  | Completed documents | below median treated coworkers | months 4-6 | reference | ✓ |  | 0.75 | 0.83 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Completed documents |
| T1 | T1 | C | Completed documents | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 0.076 | 0.037 |  | Table D.5, col (3) OLS (SE) Below, row Completed documents |
| T1 | C |  | Completed collaborative documents | below median treated coworkers | months 4-6 | reference | ✓ |  | 0.12 | 0.21 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Completed collaborative documents |
| T1 | T1 | C | Completed collaborative documents | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | 0.028 | 0.01 |  | Table D.5, col (3) OLS (SE) Below, row Completed collaborative documents |
| T1 | C |  | Total out-of-hours session time | below median treated coworkers | months 4-6 | reference | ✓ |  | 2.66 | 2.22 |  |  |  | Table D.5, col (3) OLS (SE) Below, row Total out-of-hours session time |
| T1 | T1 | C | Total out-of-hours session time | below median treated coworkers | months 4-6 | main | ✓ |  |  |  | -0.25* | 0.077 | <0.05 | Table D.5, col (3) OLS (SE) Below, row Total out-of-hours session time |
| T1 | C |  | Outlook total session time | top 20% CATE Elastic Net | months 4-6 | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | top 20% CATE Elastic Net | months 4-6 | main | ✓ |  |  |  | -1.649 |  | 0.021 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Most, row Outlook total session time |
| T1 | C |  | Outlook total session time | bottom 20% CATE Elastic Net | months 4-6 | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | bottom 20% CATE Elastic Net | months 4-6 | main | ✓ |  |  |  | -1.177 |  | 0.027 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net 20% Least, row Outlook total session time |
| T1 | C |  | Outlook total session time | top vs bottom CATE Elastic Net | months 4-6 | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | top vs bottom CATE Elastic Net | months 4-6 | main | ✓ |  |  |  | 0.532 |  | 0.551 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Elastic Net Difference, row Outlook total session time |
| T1 | C |  | Outlook total session time | top 20% CATE Neural Net | months 4-6 | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G5), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | top 20% CATE Neural Net | months 4-6 | main | ✓ |  |  |  | -1.467 |  | 0.022 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Most (G5), row Outlook total session time |
| T1 | C |  | Outlook total session time | bottom 20% CATE Neural Net | months 4-6 | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time |
| T1 | T1 | C | Outlook total session time | bottom 20% CATE Neural Net | months 4-6 | main | ✓ |  |  |  | -1.029 |  | 0.075 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet 20% Least (G1), row Outlook total session time |
| T1 | C |  | Outlook total session time | top vs bottom CATE Neural Net | months 4-6 | reference | ✓ |  |  |  |  |  |  | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time |
| T1 | T1 | C | Outlook total session time | top vs bottom CATE Neural Net | months 4-6 | main | ✓ |  |  |  | 0.466 |  | 0.505 | Table D.4, panel (b) Group-Average Treatment Effects by Proxy CATEs, col Nnet Difference, row Outlook total session time |

### Checks: 64 failing, 142 warnings

- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 6.81 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 11.08 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 6.77 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 1.84 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 117.74 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 14.17 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 5.34 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 3.65 does not appear in its quote
- **fail** `tasks[0].results[16].stats:sd` number_not_in_quote: sd = 6.93 does not appear in its quote
- **fail** `tasks[0].results[18].stats:sd` number_not_in_quote: sd = 11.94 does not appear in its quote
- **fail** `tasks[0].results[20].stats:sd` number_not_in_quote: sd = 1.93 does not appear in its quote
- **fail** `tasks[0].results[22].stats:sd` number_not_in_quote: sd = 1.58 does not appear in its quote
- **fail** `tasks[0].results[24].stats:sd` number_not_in_quote: sd = 94.2 does not appear in its quote
- **fail** `tasks[0].results[26].stats:sd` number_not_in_quote: sd = 127.78 does not appear in its quote
- **fail** `tasks[0].results[28].stats:sd` number_not_in_quote: sd = 89.13 does not appear in its quote
- **fail** `tasks[0].results[30].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[32].stats:sd` number_not_in_quote: sd = 0.21 does not appear in its quote
- **fail** `tasks[0].results[34].stats:sd` number_not_in_quote: sd = 2.16 does not appear in its quote
- **fail** `tasks[0].results[36].stats:sd` number_not_in_quote: sd = 6.81 does not appear in its quote
- **fail** `tasks[0].results[38].stats:sd` number_not_in_quote: sd = 11.08 does not appear in its quote
- **fail** `tasks[0].results[40].stats:sd` number_not_in_quote: sd = 6.77 does not appear in its quote
- **fail** `tasks[0].results[42].stats:sd` number_not_in_quote: sd = 1.84 does not appear in its quote
- **fail** `tasks[0].results[44].stats:sd` number_not_in_quote: sd = 117.74 does not appear in its quote
- **fail** `tasks[0].results[46].stats:sd` number_not_in_quote: sd = 14.17 does not appear in its quote
- **fail** `tasks[0].results[48].stats:sd` number_not_in_quote: sd = 5.34 does not appear in its quote
- **fail** `tasks[0].results[50].stats:sd` number_not_in_quote: sd = 3.65 does not appear in its quote
- **fail** `tasks[0].results[52].stats:sd` number_not_in_quote: sd = 6.93 does not appear in its quote
- **fail** `tasks[0].results[54].stats:sd` number_not_in_quote: sd = 11.94 does not appear in its quote
- **fail** `tasks[0].results[56].stats:sd` number_not_in_quote: sd = 1.93 does not appear in its quote
- **fail** `tasks[0].results[58].stats:sd` number_not_in_quote: sd = 1.58 does not appear in its quote
- **fail** `tasks[0].results[60].stats:sd` number_not_in_quote: sd = 94.2 does not appear in its quote
- **fail** `tasks[0].results[62].stats:sd` number_not_in_quote: sd = 127.78 does not appear in its quote
- **fail** `tasks[0].results[64].stats:sd` number_not_in_quote: sd = 89.13 does not appear in its quote
- **fail** `tasks[0].results[66].stats:sd` number_not_in_quote: sd = 0.8 does not appear in its quote
- **fail** `tasks[0].results[68].stats:sd` number_not_in_quote: sd = 0.21 does not appear in its quote
- **fail** `tasks[0].results[70].stats:sd` number_not_in_quote: sd = 2.16 does not appear in its quote
- **fail** `tasks[0].results[72].stats:sd` number_not_in_quote: sd = 0.84 does not appear in its quote
- **fail** `tasks[0].results[74].stats:sd` number_not_in_quote: sd = 64.28 does not appear in its quote
- **fail** `tasks[0].results[76].stats:sd` number_not_in_quote: sd = 3.45 does not appear in its quote
- **fail** `tasks[0].results[78].stats:sd` number_not_in_quote: sd = 1.26 does not appear in its quote
- **fail** `tasks[0].results[80].stats:sd` number_not_in_quote: sd = 0.78 does not appear in its quote
- **fail** `tasks[0].results[82].stats:sd` number_not_in_quote: sd = 4.63 does not appear in its quote
- **fail** `tasks[0].results[84].stats:sd` number_not_in_quote: sd = 0.98 does not appear in its quote
- **fail** `tasks[0].results[86].stats:sd` number_not_in_quote: sd = 0.5 does not appear in its quote
- **fail** `tasks[0].results[88].stats:sd` number_not_in_quote: sd = 0.39 does not appear in its quote
- **fail** `tasks[0].results[90].stats:sd` number_not_in_quote: sd = 7.22 does not appear in its quote
- **fail** `tasks[0].results[92].stats:sd` number_not_in_quote: sd = 12.13 does not appear in its quote
- **fail** `tasks[0].results[94].stats:sd` number_not_in_quote: sd = 7.28 does not appear in its quote
- **fail** `tasks[0].results[96].stats:sd` number_not_in_quote: sd = 1.91 does not appear in its quote
- **fail** `tasks[0].results[98].stats:sd` number_not_in_quote: sd = 129.55 does not appear in its quote
- **fail** `tasks[0].results[100].stats:sd` number_not_in_quote: sd = 14.26 does not appear in its quote
- **fail** `tasks[0].results[102].stats:sd` number_not_in_quote: sd = 5.44 does not appear in its quote
- **fail** `tasks[0].results[104].stats:sd` number_not_in_quote: sd = 3.71 does not appear in its quote
- **fail** `tasks[0].results[106].stats:sd` number_not_in_quote: sd = 7.18 does not appear in its quote
- **fail** `tasks[0].results[108].stats:sd` number_not_in_quote: sd = 13.3 does not appear in its quote
- **fail** `tasks[0].results[110].stats:sd` number_not_in_quote: sd = 2.01 does not appear in its quote
- **fail** `tasks[0].results[112].stats:sd` number_not_in_quote: sd = 1.62 does not appear in its quote
- **fail** `tasks[0].results[114].stats:sd` number_not_in_quote: sd = 85.21 does not appear in its quote
- **fail** `tasks[0].results[116].stats:sd` number_not_in_quote: sd = 105.44 does not appear in its quote
- **fail** `tasks[0].results[118].stats:sd` number_not_in_quote: sd = 91.69 does not appear in its quote
- **fail** `tasks[0].results[120].stats:sd` number_not_in_quote: sd = 0.83 does not appear in its quote
- **fail** `tasks[0].results[122].stats:sd` number_not_in_quote: sd = 0.21 does not appear in its quote
- **fail** `tasks[0].results[124].stats:sd` number_not_in_quote: sd = 2.22 does not appear in its quote
- **fail** `tasks[0].results[137].effect:effect_value` number_not_in_quote: effect_value = 0.466 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 250145 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 250145 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 250145 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.14 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 250145 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 223702 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 1.62 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 267887 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 235121 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.17 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 155003 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 253723 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 128660 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.27 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 202314 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.029 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 104913 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.065 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 29683 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 8.96 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 8700 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 21.5 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 25252 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 9.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 77138 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.025 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 77138 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.0072 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 244944 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 313461 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 313461 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 313461 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.11 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 313461 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 280932 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 1.28 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 337149 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 297804 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 221116 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 319836 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.093 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 186486 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 0.23 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 268353 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 132213 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.055 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 40366 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 7.16 is on the cited page but not in the quote
- …
