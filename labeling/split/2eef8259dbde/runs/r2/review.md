# Split extraction, a trial — Shifting Work Patterns with Generative AI (2eef8259dbde)

Four passes run 2026-11-17 16:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 154,245 input and 90,247 output tokens, about $1.39. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Knowledge Work with Microsoft 365 | Knowledge workers performing their regular daily tasks, with behavior measured via Microsoft 365 telemetry across Outlook, Teams, and Word. | Knowledge workers at 66 large participating firms | p. 1 ✓ “In this paper, we present field evidence on the adoption of generative AI tools and their effects on the way knowledge workers do their jobs.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Continued working with current technologies | Control group workers |  |  | p. 1 ✓ “Treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |
| T1 | T1 |  |  | Treatment | Access to Microsoft 365 Copilot | Treatment group workers |  |  | p. 1 ✓ “Treated workers received access to this new generative AI tool while controls continued working with their current technologies.” |
| T2 | T1 |  |  | Teammate Treated | Having a close coworker who received Copilot | Workers with a treated close coworker |  |  | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates when we control for potential spillovers to the control group” |
| C2 | T1 | yes | no_ai_concurrent | Teammate Control | No close coworker received Copilot | Workers without a treated close coworker |  |  | p. 14 ✓ “The first column of Table 3 shows the main treatment effect estimates when we control for potential spillovers to the control group” |
| T3 | T1 |  |  | Outlook Copilot User | Use of Outlook Copilot | Workers who used Outlook Copilot |  |  | p. 10 ✓ “reduced form regressions of outcomes on application-specific Copilot use (see Appendix Table D.3) do not find much correlation” |
| T4 | T1 |  |  | Teams Copilot User | Use of Teams Copilot | Workers who used Teams Copilot |  |  | p. 10 ✓ “reduced form regressions of outcomes on application-specific Copilot use (see Appendix Table D.3) do not find much correlation” |
| T5 | T1 |  |  | Word Copilot User | Use of Word Copilot | Workers who used Word Copilot |  |  | p. 10 ✓ “reduced form regressions of outcomes on application-specific Copilot use (see Appendix Table D.3) do not find much correlation” |
| T6 | T1 |  |  | Other Copilot User | Use of Other Copilot | Workers who used Other Copilot |  |  | p. 10 ✓ “reduced form regressions of outcomes on application-specific Copilot use (see Appendix Table D.3) do not find much correlation” |
| C3 | T1 | yes | no_ai_concurrent | Non-user | Did not use Copilot | Workers who did not use Copilot |  |  | p. 10 ✓ “reduced form regressions of outcomes on application-specific Copilot use (see Appendix Table D.3) do not find much correlation” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Outlook total session time | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o2 | Outlook sessions | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o3 | Email-free work time | hours | up | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o4 | Outlook out-of-hours session time | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o5 | Emails read | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o6 | Unique email threads replied to | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o7 | Time to reply from email delivery | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o8 | Teams meeting time | hours | neutral | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o9 | Total Teams meetings attended | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o10 | Share of mtgs. attended early/late (%) | % | down | behaviour |  | other | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o11 | Recurring Teams meeting time | hours | neutral | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o12 | Word total session time | hours | neutral | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o13 | Avg. document time to complete | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o14 | Avg. collaborative document TTC | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o15 | Avg. non-collaborative document TTC | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o16 | Completed documents | count | up | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o17 | Completed collaborative documents | count | up | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o18 | Total out-of-hours session time | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “Table D.2. 2.2 Results We focus on two broad sets of outcomes: 1) time use in digital applications, and 2) quantity-related metrics” |
| o19 | Total emails in email threads replied to | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o20 | Average email read duration (s) | seconds | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o21 | Total recurring meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o22 | Big, short meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o23 | Big, long meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o24 | Small, short meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o25 | Small, long meetings | count | neutral | performance | output_count | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o26 | Teams out-of-hours meeting time | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o27 | Word out-of-hours session time | hours | down | performance | duration | productivity_time | worker | telemetry | p. 8 ✓ “along with the additional outcomes considered in Appendix Table D.2.” |
| o28 | Individual average Copilot use | share | up | behaviour |  | adoption_usage | worker | telemetry | p. 4 ✓ “To better understand the importance of the firm in driving adoption, we test how well we can predict 4We suspect that our sample excludes” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_ad_1 | T1 | T1 vs C | o28 | full sample | months 4-6 | ai_vs_no_ai |  | Table 1, Table C.2 | T vs null on o28 | p. 4 ✓ “To better understand the importance of the firm in driving adoption, we test how well we can predict 4We suspect that our sample excludes” |

## b. The exhibits as printed

### Table 1 (p. 6) — Predicting Adoption

Cells found on the page: 60/60 (table_cells).

| Dependent Variable: Individual average Copilot use | Model: (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
|---|---|---|---|---|---|---|---|---|---|
| Constant | 0.282 | 0.279 |  |  |  |  |  | 0.142 | 0.116 |
| Constant (SE) | (0.011) | (0.012) |  |  |  |  |  | (0.020) | (0.022) |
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

*Notes:* Note:This table reports OLS regressions where the dependent variable is the share of weeks in post-period months 4-6 that an individual treated worker used Copilot. Each treated worker contributes a single observation. Because 80% of treated individuals used Copilot at least once in this period, most of the variation is on the intensive margin. Firm pre-period behavior controls (Columns 3 and 4) comprise the means of the individual-level regressors aggregated to the firm level. See Appendix B.1 for variable definitions and Appendix Table C.2 for estimated coefficients on firm behaviors and start month indicators. Standard errors are heteroskedasticity-robust.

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

*Notes:* Significance: **q <0.01, *q <0.05 Note:For each outcome variable, this table shows pre-period mean and cross-worker standard deviations (Column 1), the intent-to-treat coefficients for the effect of Copilot (Column 2), and the LATE coefficients for Copilot adopters (Column 3). All time metrics are in hours. There are some differences in worker counts across metrics due to differences in data collection and storage policies across sources, averages not being meaningful when counts are zero, and our exclusion of workers with low/zero pre-period activity for Word and Teams. See Appendix B for details. Share of meetings attended late/early refers to the share of Teams meetings that a worker joined more than 5 minutes after the meeting started or left more than 5 minutes before it ended. We assign documents to a worker if they were the “primary editor,” making the most edits to the document. Time to complete (TTC) and completed document counts are calculated only for documents where the target worker is the primary editor. Standard errors are clustered at the individual level. Asterisks reference sharpenedq-values that adjust for the false discovery rate, as in Anderson (2008).

### Table 3 (p. 13) — Spillover Effects of Copilot

Cells found on the page: 60/60 (table_cells).

| Metric | (1) Direct treatment (SE) | (2) Teammate treatment (SE) | (3) DirectTeammate treatment (SE) |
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

*Notes:* Note:This table shows estimates resulting from a triply-interacted version of the main OLS regression specification, where the three treatments of interest are being in the treatment group, having a close coworker who received Copilot through the experiment, and being in the treatment group while also having a treated coworker. Reported coefficients are the interactions of these terms with the post-period indicator. Asterisks reference sharpenedq-values that adjust for the false discovery rate, as in Anderson (2008).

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

*Notes:* Note:This table reports the distribution of workers across occupation groups for the subset of workers for whom we were able to obtain meaningful job title and/or department information (2,073, or 29%), as well as the proportion of each group who had above-median pre-period use of Outlook, Teams, and Word.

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

*Notes:* Note:This table shows average pre-period mean weekly outcomes for control and treatment group workers. Few significant differences were found from at-test on individual workers’ pre-period means. All time metrics in hours. A worker is a primary editor if they make the most edits on a document. Time to complete (TTC) and completed document counts are calculated only for documents where the target worker is the primary editor.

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

*Notes:* Note:This table shows average weekly usage of Copilot through each integrated application among treated workers in post-period months 4-6. The first row reports overall usage rates. The following rows are conditional usage rates: given that a worker used the app Copilot in that column, what is the probability they also used the app Copilot in that row? Cells involving Teams Copilot only consider workers at Teams-using firms; cells involving Word Copilot only consider above-median Word users as in the main results.

### Table C.2 (p. 27) — Adoption Regressions with Firm-Level Average Characteristics

Cells found on the page: 60/60 (table_cells).

| Dependent Variable: Individual average Copilot use | Model: (1) | (2) | (3) | (4) | (5) | (6) | (7) | (8) | (9) |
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
| Other controls | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Fixed-effects |  |  |  |  |  |  |  |  |  |
| Firm |  |  |  |  | Yes | Yes |  |  |  |
| Industry |  |  |  |  |  |  | Yes | Yes | Yes |
| Observations | 3,422 | 3,422 | 3,684 | 3,422 | 3,684 | 3,422 | 3,684 | 3,684 | 3,422 |
| R2 | 0.092 | 0.092 | 0.087 | 0.120 | 0.181 | 0.213 | 0.029 | 0.081 | 0.151 |

*Notes:* Note:This table reports the coefficients on firm pre-period behavior and experiment start month from the regressions reported in Table 1. Coefficients on experiment start months are relative to a September 2023 baseline.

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

*Notes:* Note:This table repeats main text Table 2 using data from every post-period week instead of only months 4-6. For easier comparison with the main specification, the IV estimates still estimate the effect of any use of Copilot in post-period months 4-6, instrumented with treatment assignment.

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

*Notes:* Significance: **q <0.01, *q <0.05 Note:This table repeats the regressions in Table 2 for some additional outcomes. Asterisks are computed from sharpenedq-values that account for the total number of hypotheses tested in the main text and this appendix table. See the notes to Table 2 for additional details.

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

*Notes:* Note:This table shows estimates resulting from reduced-form regressions of our main outcomes on weekly indicators for any use of Copilot through each of our studied applications (pooling the remaining applications) These results include all fixed effect controls described in Equation 1. Note that the treatment in these regressions is endogenous (Copilot use, not randomized access) and we cannot estimate a LATE because we have only one instrument (treatment assignment) for multiple endogenous regressors. We still control for some confounding variation through the difference-in-difference framework, but nonetheless interpret these estimates as suggestive correlations rather than causal effects.

### Table D.4 (p. 31) — Treatment Effect Heterogeneity by Pre-Period Behavior

Cells found on the page: 30/30 (table_cells).

**Panel (a) Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**

**(a) Best Linear Predictors of Conditional Average Treatment Effects (CATEs) by Proxy CATEs**
|  | Elastic Net ATE (β1) | Elastic Net HET (β2) | Neural Network ATE (β1) | Neural Network HET (β2) |
|---|---|---|---|---|
| Outlook total session time | -1.364 | 0.282 | -1.339 | 0.043 |
| Outlook total session time (SE) | (-1.884, -0.846) | (-0.518, 1.110) | (-1.858, -0.821) | (-0.136, 0.229) |
| Outlook total session time [p-value] | [0.000] | [0.440] | [0.000] | [0.626] |

**Panel (b) Group-Average Treatment Effects by Proxy CATEs**

**(b) Group-Average Treatment Effects by Proxy CATEs**
|  | Elastic Net 20% Most | Elastic Net 20% Least | Elastic Net Difference | Nnet 20% Most (G5) | Nnet 20% Least (G1) | Nnet Difference |
|---|---|---|---|---|---|---|
| Outlook total session time | -1.649 | -1.177 | 0.532 | -1.467 | -1.029 | 0.466 |
| Outlook total session time (SE) | (-3.090, -0.251) | (-2.24, -0.139) | (-1.187, 2.255) | (-2.741, -0.213) | (-2.165, 0.106) | (-1.279, 2.197) |
| Outlook total session time [p-value] | [0.021] | [0.027] | [0.551] | [0.022] | [0.075] | [0.505] |

*Notes:* Note:These tables show estimates of heterogeneous effects of Copilot on Outlook total session time using predictive learners from Chernozhukov et al. (2025). Elastic net and neural net methods were used to create proxy treatment effect estimates conditional on pre-period behaviors from Table 1. The first panel shows estimates of the best linear predictor of the true conditional average treatment effects (CATEs) by the proxy estimates. The second panel shows estimates of the true CATEs, grouping workers by quintile of their proxy estimate. All statistics shown are median estimates among 30 sample splits.

### Table D.5 (p. 32) — Effects of Copilot - Split by Coworkers with Copilot

Cells found on the page: 60/60 (table_cells).

| Outcome | Pre-period mean (SD) (1) Below | Pre-period mean (SD) (2) Above | OLS (SE) (3) Below | OLS (SE) (4) ∆(Above) | IV (SE) (5) Below | IV (SE) (6) ∆(Above) | n (7) Below | n (8) Above |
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

*Notes:* Significance: **q <0.01, *q <0.05 Note:This table replicates the analysis in Table 2, comparing estimated effects for a baseline group of workers who had a below-median number of close coworkers with Copilot, averaged over the post-period, to estimates for the corresponding above-median group. Significant values in Columns 4 and 6 therefore indicate significant differences in estimated effects. Standard errors are clustered by individual andq-values are calculated using adjustments for all hypotheses tested.

### Figure 1 (p. 5) — Copilot Usage in the Treatment Group

Note:Panels (a) and (b) show the proportion of weeks in post-period months 4-6 that each worker used Copilot overall (a) and by industry (b). In Panel (b), each solid dot represents 8 workers; lighter dots represent fewer than 8 workers. Mean industry usage rates are highlighted in red. Panel (c) shows the share of treated workers using Copilot in each post-period week, through any application and specifically through Teams, Outlook, and Word. Panel (d) the share of treated workers using Copilot in each post-period week separately for each participating firm. The black line in panel (d) shows the average across firms, replicating the red line in panel (c).

### Figure 2 (p. 11) — Event Study Plots for the Effect of Copilot on Time Allocation

Note:These plots show coefficients from event-study versions of the regressions defined in Equations (1) and (2). For the ITT estimates, we estimate event month-specific treatment effects, βτ using Yit =α i +δ mt +γ f,τf t + P k̸=−1 βτ Zi ·1{τ f t =k}+ϵ it.To extend the IV to a multi-period event study, we interactD i with event month and instrument with interactions ofZ i and event month. While outcomes are measured on a weekly basis, time-varying effects are at a monthly frequency to reduce noise. Vertical lines show 95% confidence intervals based on individual-clustered errors. Horizontal dashed lines give the average estimated effect from Table 2. These plots show treatment effects by event time, which pools calendar months across firms in our staggered adoption setting.

### Figure A.1 (p. 19) — Participating Firms

Note:Figure (a) shows the number of participating firms in each industry. Figure (b) shows the number of firms active in the experiment over time.

### Figure B.1 (p. 25) — Distribution of share of coworkers with Copilot

Note:This figure shows the distribution of the share of each worker’s coworkers who were in the experiment and received Copilot, averaged across post-period months 4-6. 70% of workers had on average (across weeks) less than 1 experimental coworker with Copilot, and the median worker had no experimental coworkers with Copilot. The average worker has 7 coworkers.

### Figure D.1 (p. 33) — Event Study Plots for the Effect of Copilot on Other Outcomes

Note:These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.2 (p. 34) — Event Study Plots for the Effect of Copilot on Other Outcomes - Continued

Note:These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on individual-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table 2. We include the coefficients for event months 0-2 for context.

### Figure D.3 (p. 35) — Event Study Plots for the Effect of Copilot on Table D.2 Outcomes

Note:These plots show the coefficients from regressions similar to Equation (1) for the ITT (intent to treat) estimates and Equation (2) for the LATE estimates. Vertical lines show 95% confidence intervals based on worker-clustered standard errors. Horizontal dashed lines give the average estimated effect from Table D.2. We include the coefficients for event months 0-2 for context.

### Numbers stated in the text

- p. 1 ✓ “Between September 2023 and October 2024, Microsoft partnered with 66 large firms to run a cross-industry field experiment to measure how access to an integrated generative AI tool, Microsoft 365 Copilot (hereafter, Copilot), changed work patterns.” — Details on the experimental timeline and number of participating firms
- p. 1 ✓ “Each firm recruited at least 100 workers for random assignment to treatment and control groups.” — Number of workers recruited per firm for the experiment
- p. 2 ✓ “Firms were asked to maintain the random assignment for six months, giving treated workers time to explore the new tool and integrate it into their daily work.” — Duration firms maintained random assignment
- p. 2 ✓ “Over 90% of the workers assigned to receive Copilot used it at least once in the 6 month period after treatment.” — Percentage of treated workers who used Copilot at least once in the post-treatment period
- p. 2 ✓ “Usage peaked within the first 5 weeks of treatment assignment, possibly because of training, novelty, or trial motives.” — Timeframe of peak Copilot usage following treatment assignment
- p. 2 ✓ “To provide evidence on the effects of AI use when workers were already familiar with the tool, our main analysis focuses on outcomes at least 12 weeks after treatment assignment, where weekly average use stabilized at just under 40% of treated workers.” — Time period for main analysis and stabilization percentage of Copilot use
- p. 2 ✓ “Intention-to-treat estimates suggest workers with Copilot reduced their time using Outlook for email by 1.4 hours per week, a 12% reduction relative to the pre-period mean.” — Estimated reduction in time spent using Outlook for email among treated workers
- p. 2 ✓ “The Local Average Treatment Effect (LATE) estimate from instrumenting Copilot use with treatment assignment implies a 2 hour (17%) reduction in Outlook time.” — LATE estimate for the reduction in Outlook time due to Copilot use
- p. 2 ✓ “Copilot users also consolidated when they worked on email, opening up 1.5 hours each week of extended work time without Outlook activity.” — Increase in uninterrupted extended work time without Outlook activity for Copilot users
- p. 2 ✓ “Treated workers did reduce their time spent in digital applications outside of their regular working hours by about 0.25 hours-per-week (9%), suggesting that some of the time saved on email returned to workers.” — Reduction in time spent on digital applications outside regular working hours for treated workers
- p. 3 ✓ “Humlum and Vestergaard (2025a) find 41% of Danish workers in exposed occupations used ChatGPT at work by the end of 2023 and Blandin, Bick and Deming (2024) find 24% of all U.S. workers used generative AI at work by August 2024.” — Survey percentages of workers using generative AI from existing literature
- p. 3 ✓ “In fall 2023, Microsoft offered select large firms the option to purchase exactly 300 Copilot licenses.” — Number of Copilot licenses offered for purchase to large firms
- p. 3 ✓ “Copilot was not available to smaller firms or to individual consumers, and firms could not purchase additional licenses beyond 300.” — Maximum limit on Copilot license purchases for firms
- p. 3 ✓ “Within this group, Microsoft’s marketing team recruited firms to join the study with the understanding that they would allocate at least 50 of these 300 licenses to the experiment and recruit at least twice as many participating workers.” — Minimum allocation of licenses and corresponding worker recruitment requirement for the experiment
- p. 3 ✓ “Appendix A includes more details on the 7,137 participating workers (3,684 treated) across 66 firms.” — Total number of participating workers, treated workers, and firms in the study
- p. 4 ✓ “For example, their studied workers attended a mean of 39 meetings per month while ours attended 43.” — Comparison of average monthly meetings attended by workers in another study versus this sample
- p. 4 ✓ “The median treated worker used Copilot in 39% of the weeks they had access to it during the study (33% of the weeks in months 4-6).” — Median usage frequency of Copilot by treated workers across specific time frames
- p. 4 ✓ “Figure 1a shows the distribution of individual usage rates over months 4-6; 5% of treated workers used Copilot every week, while 20% never used it at all.” — Extremes of the distribution of individual Copilot usage rates among treated workers
- p. 4 ✓ “As shown in Figure 1c, overall usage peaked at 55% of treated workers in the first weeks of the study as workers explored the new tool and, at some firms, participated in introductory training sessions.” — Peak overall usage rate of Copilot by treated workers early in the study
- p. 4 ✓ “Our regressions for Word-based outcomes limit the sample to the 2,525 study participants who used Word regularly in the pre-period (39% of our primary analysis sample).” — Sample size and proportion of regular Word users utilized in Word-based outcome regressions
- p. 4 ✓ “For example, 80% of workers who used Copilot in Outlook in months 4-6 also used Copilot in Teams at least once in the same period.” — Cross-application usage rate of Copilot between Outlook and Teams
- p. 4 ✓ “As shown in Figure 1d, usage rates varied widely and consistently across firms, with average usage rates among treated workers as low as 6.3% per week at one firm over the final 3 months of the study and as high as 70% at another.” — Range of average firm-level weekly Copilot usage rates among treated workers
- p. 4 ✓ “In telecommunications and technology firms, 45% of treated workers used Copilot each week, but only 25% did at construction and manufacturing firms (see Figure 1b).” — Comparison of weekly Copilot usage rates across different industry types
- p. 6 ✓ “As shown in the first column of Table 1, individual pre-experiment activity in Outlook, Teams, and Word explains only 9.2% of the variation in Copilot adoption for all treated workers in months 4-6.” — Percentage of variation in Copilot adoption explained by individual pre-experiment activity
- p. 6 ✓ “They explain 8.7% of the variation in adoption alone, with explanatory power loading on similar behaviors, and 12% with the individual-level 6The .013 coefficient” — Variation in adoption explained by firm-level and individual-level pre-experiment behavioral averages
- p. 6 ✓ “The .013 coefficient implies that moving from no coworkers with Copilot to the median of 11.9% increases the predicted share of Copilot usage weeks by 0.15 percentage points.” — Effect of the share of coworkers with Copilot licenses on the predicted probability of individual usage
- p. 7 ✓ “Combining the two sets of predictors explains 21% of the variation in adoption rates (Column 6).” — Total variation in adoption rates explained by combined individual and firm-level predictors
- p. 7 ✓ “As suggested by Figure 1, industry fixed effects (Column 7) explain only 2.9% of the variation, far less than firm fixed effects.” — Amount of variation in Copilot usage explained by industry fixed effects
- p. 7 ✓ “Industry fixed effects and indicators for the month each firm entered the study explains 8% of the variation (Column 8).” — Variation in Copilot usage explained by industry and study entry month fixed effects
- p. 7 ✓ “Together, these factors explain 15% of the variation in Copilot use, still less than firm fixed effects alone.” — Proportion of variation in Copilot usage explained by individual behavior and observable firm characteristics
- p. 7 ✓ “Our baseline estimates omit months 0-3 (weeks 0-12) after each firm’s experimental licenses were assigned to focus on the longer-term effects of Copilot use.” — Time period omitted from the baseline estimate to assess longer-term Copilot usage effects
- p. 8 ✓ “An Outlook session begins when a user opens an email in the reading pane, continues as long as the user records another “reading” action at least every 15 minutes, and ends when the user exits the reading pane and does not open another email for 15 minutes or more.” — Time thresholds used to define an active Outlook session in the telemetry data
- p. 8 ✓ “In the pre-period, the average worker spent 11.7 hours per week reading and responding to emails.” — Baseline weekly average time workers spent on email activities
- p. 8 ✓ “Our intent-to-treat (LATE) estimates show workers with access to Copilot spent an average of 1.4 (2) fewer hours per week in email sessions over post-period months 4-6, a 12% (17%) decline from their pre-period average.” — ITT and LATE estimates of the reduction in weekly time spent in email sessions
- p. 8 ✓ “Workers with access to Copilot also consolidated their email work, reducing their count of Outlook sessions per week by 11% (17%), while opening up almost 1.5 hours per week of time in “non-email” blocks of 30 minutes or more during the regular workday with no Outlook activity (LATE = 2.2 hours).” — Reduction in Outlook sessions and increase in consecutive email-free work time
- p. 8 ✓ “The ITT results rule out effect sizes outside of the interval between -0.01 and 0.21 hours for Teams meetings relative to a mean of 5.22 hours per week.” — Confidence interval for the effect of Copilot on time spent in Teams meetings
- p. 8 ✓ “We estimate an increase in Word session time of 0.14 (LATE = 0.19) hours per week, an 8.6% increase from a small pre-period mean, but this effect just misses statistical significance using the sharpened q-values.” — Estimated change in Word session time associated with Copilot usage
- p. 10 ✓ “Across applications, the last row of the table shows workers spent a quarter of an hour less per week working outside of their modal work hours, a 9% reduction, with somewhat larger time savings in after-hours email work.” — Reduction in after-hours work time associated with Copilot access
- p. 10 ✓ “Group average treatment effects for the top and bottom quintiles of workers by CATE are only modestly different than the full average treatment effects in Table 2 (-1.65 and -1.18 hours for the most and least affected workers) and we cannot reject that treatment effects for these two groups are equal.” — Difference in treatment effects between workers most and least affected by Copilot
- p. 10 ✓ “In addition to consolidating their email work into fewer sessions per week, we find workers with Copilot also generated time savings by reading 4% (LATE = 6%) fewer emails each week (Table 2) 13 with no increase in their time spent per email (in Appendix Table D.2 we rule out increases larger than 1.2” — Percentage reduction in the number of emails read each week due to Copilot
- p. 12 ✓ “However, we find no evidence for these kinds of changes for Teams tasks in Table 2 (we can rule out increases in the number of meetings greater than 4.6%).” — Upper bound limit on the potential increase in the number of Teams meetings
- p. 12 ✓ “Regular Word users with Copilot completed their documents more quickly, consistent with Noy and Zhang (2023), but the ITT point estimate is a savings of only 2% of the pre-period mean, and we cannot rule out that document time to complete increased by as much as 7%.” — Estimated bounds on changes to document completion time for regular Word users with Copilot
- p. 12 ✓ “We estimate that Copilot use also slightly increased the total Word documents authored by the studied workers (we can rule out increases larger than 11% of the pre-period mean and cannot rule out no change).” — Estimated upper bound on the increase in total Word documents authored
- p. 12 ✓ “Time to complete fell the most for collaborative documents (over 2 days, or a 17% reduction), however even these effects are not statistically significant using the sharpened q-values.” — Observed non-significant reduction in completion time for collaborative documents
- p. 12 ✓ “As shown in Appendix Figure B.1, 30% of studied workers have at least one treated coworker during the post-period.” — Percentage of study participants exposed to treated coworkers in the post-treatment period
- p. 12 ✓ “As shown in Appendix Table D.2, we find one statistically significant compositional change: a small (0.06 to 0.085 per week) increase in the count of short meetings with many participants.” — Estimated increase in the frequency of large, short meetings attended per week
- p. 14 ✓ “The point estimates suggest some modest benefits to gaining access to the new tool along with colleagues, treated workers with treated colleagues save 50% more time on email, but again these effects are imprecisely estimated and, with the sharpened q values, we cannot rule out zero differences in effect.” — Potential additional email time savings from collaborative adoption of Copilot
- p. 14 ✓ “Using that approach, reported in Appendix Table D.5, we also detect little difference in treatment effects by whether our studied workers had an above or below median share (11.9%) of close coworkers with access to Copilot.” — Median threshold for the share of close coworkers with Copilot access
- p. 14 ✓ “However, even our “high saturation” teams had, on average, only 39% of coworkers with access to Copilot, so we may simply be unable to detect team-level effects from this experimental design.” — Average proportion of coworkers with Copilot in the highest saturation teams
- p. 18 ✓ “For example, a firm that chose to allocate 150 licenses to the experiment would need to recruit 300 workers.” — Example of proportional worker recruitment requirements based on license allocation
- p. 18 ✓ “One firm had more than 500 workers participate in the study (that is, nearly all their initial package of licenses were allocated through the study), while another defied the suggested minimum and had only 68 workers participate.” — Outlier firm participation sizes in terms of worker recruitment
- p. 18 ✓ “Across firms, the average number of treated workers was 55.8, with a standard deviation of 33.1.” — Mean and standard deviation of treated workers per firm
- p. 18 ✓ “Firms received the initial report 2 to 4 months after starting the experiment, usually before the end of the studied period.” — Timeline for participating firms to receive an initial report
- p. 18 ✓ “For all firms, our data sample begins on May 1, 2023, providing at least 4 months of data before any Copilot licenses were allocated.” — Start date for data collection and baseline pre-period length
- p. 18 ✓ “For consistency, we set the start date as the day when 25% of the licenses for the experiment were allocated.” — Threshold used to define the formal start date of the experiment at a given firm
- p. 18 ✓ “We collected data on the workers at each firm for a maximum of 24 weeks after licenses were allocated.” — Maximum duration of post-allocation data collection per firm
- p. 18 ✓ “24 weeks is also the modal length of the post period across firms.” — Modal duration of the post-treatment observation period
- p. 19 ✓ “The vast majority of workers in our sample used Outlook regularly (6,485 out of 7,137) in the pre-period months, and we suspect we are capturing a large share of work-related email activity.” — Number of regular Outlook users relative to total participants in the sample
- p. 19 ✓ “Our baseline sample for email outcomes includes 6,441 workers for whom we observed email sessions in the experiment period and any pre-period Outlook use.” — Number of workers included in the baseline sample for assessing email outcomes
- p. 19 ✓ “We therefore restrict all Word-related analyses to workers with moderate use in the pre-period, indicated by above-median time spent in Word (0.25 hours/week) and above-median number of documents originated as the ‘primary editor’ (0.16 documents/week).” — Median thresholds used to filter participants for Word-related analyses
- p. 19 ✓ “Our main Word sample includes 2,525 workers who meet these criteria.” — Final sample size of regular Word users analyzed
- p. 20 ✓ “In the case of meetings, workers with near-zero pre-period use of Teams are concentrated in 10 firms, all of whom report primarily using non-Microsoft applications for video meetings.” — Number of firms excluded from meetings analysis due to low baseline Teams usage
- p. 20 ✓ “Our main Teams sample includes 6,170 workers in the remaining firms.” — Sample size for analyses involving Teams outcomes
- p. 20 ✓ “Metrics are winsorized to the 99th percentile to address telemetry errors and privacy concerns.” — Winsorization threshold applied to metrics data
- p. 20 ✓ “It ends either when the user exits the reading pane and doesn’t open an email for at least 15 minutes, with the exact end of the session being the earlier of the user’s exit or 15 minutes after the reading action.” — Inactivity threshold for ending an email reading session
- p. 20 ✓ “The user’s “working day” is defined as the 8 hours in which they were most active in Outlook, during two fixed months of the pre-period immediately prior to the experiment (June and July 2023).” — Definition of an individual's regular working hours based on pre-period data
- p. 21 ✓ “Share of meetings attended early/late (%) The share of scheduled Teams meetings joined either ≥ 5 minutes after the Teams meeting was started or left ≥ 5 minutes before the meeting was ended.” — Thresholds used to define late arrival or early departure from a meeting
- p. 21 ✓ “Big, short meetings Teams meetings of length less than 1 hour with over 8 people.” — Criteria defining big, short meetings
- p. 21 ✓ “Big, long meetings Teams meetings of length 1 hour or more with over 8 people.” — Criteria defining big, long meetings
- p. 21 ✓ “Small, short meetings Teams meetings of length less than 1 hour with 8 or fewer people.” — Criteria defining small, short meetings
- p. 21 ✓ “Small, long meetings Teams meetings of length 1 hour or more with 8 or fewer people.” — Criteria defining small, long meetings
- p. 22 ✓ “a worker is a primary editor if they make the most edits on a document; a document is complete when 90% of the total edits to the document have been completed” — Threshold for determining a document as complete in Word analytics
- p. 22 ✓ “Twenty-five of the sixty-six participating firms provided departments and/or job titles for the recruited workers.” — Number of firms that shared detailed occupational information
- p. 22 ✓ “Combinations without majority agreement (accounting for 1% of workers with classifiable information) were left unclassified, resulting in a total of 2,073 workers we can categorize into major groups.” — Percentage of unclassified workers and the resulting sample size with categorical occupation data
- p. 23 ✓ “We add these normalized numbers together for an interaction score and call someone a “coworker” if the score is greater than 8.0.” — Interaction score threshold to determine if someone qualifies as a coworker
- p. 23 ✓ “(Since there are five metrics, if a pair of workers have an entirely average level of interaction, their score would be 5.)” — Average interaction baseline score resulting from the five normalized interaction metrics
- p. 23 ✓ “If an individual has more than 15 coworkers, we take only the 15 with the highest interaction score.” — Maximum limit on the number of coworkers retained per individual based on interaction score

## c. The estimates mapped to the estimands

### e_ad_1 — T vs null on o28

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e_ad_1_text | main | text | Median adoption rate among treated workers in months 4-6 |  |  |  |  | 0.33 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “The median treated worker used Copilot in 39% of the weeks they had access to it during the study (33% of the weeks in months 4-6).” |  |

*Why est_e_ad_1_text is the main estimate:* The text directly states the median usage rate for the treated group during the specified horizon (months 4-6), serving as the primary descriptive estimate of adoption.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Rows: Outlook total session time to Total out-of-hours session time; Columns: (2) OLS (SE), (3) IV (SE): ITT and LATE effects of Copilot on various time use and activity metrics (outcomes o1 to o27)
- Table 3, Rows: Outlook total session time to Total out-of-hours session time; Columns: (1) Direct treatment, (2) Teammate treatment, (3) Direct Teammate treatment: Direct and spillover ITT effects of Copilot and coworker Copilot access on time use and activity metrics
- Table D.1, Rows: all outcomes; Columns: (2) All-months OLS (SE), (3) All-months IV (SE): ITT and LATE effects of Copilot on telemetry outcomes measured over all post-period weeks instead of just months 4-6
- Table D.2, Rows: all additional outcomes; Columns: OLS (SE), IV (SE): ITT and LATE effects of Copilot on additional telemetry outcomes
- Table D.3, Rows: all outcomes; Columns: (1) Outlook Copilot to (4) Other Copilot: Reduced form correlations of telemetry outcomes with endogenous application-specific Copilot usage
- Table D.4, All panels and columns: Heterogeneous treatment effects (CATEs and Group-Average Treatment Effects) of Copilot on Outlook total session time by pre-period behavior
- Table D.5, Rows: all outcomes; Columns: (3) to (6) OLS and IV for Below and Above median coworkers: ITT and LATE effects of Copilot split by whether workers had a below or above median share of close coworkers with Copilot
- Figure 2, All panels: Event study month-specific ITT and LATE effects of Copilot on time allocation in Outlook, Teams, and Word
- Figure D.1, All panels: Event study month-specific ITT and LATE effects of Copilot on additional time use and email activity outcomes
- Figure D.2, All panels: Event study month-specific ITT and LATE effects of Copilot on document creation and out-of-hours session time
- Figure D.3, All panels: Event study month-specific ITT and LATE effects of Copilot on additional outcomes from Table D.2

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "difference_in_differences" (p. 7 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 19 ✓) |
| period_start_year | 2023 (p. 18 ✓) |
| period_start_month | 5 |
| period_end_year | 2024 (p. 1 ✓) |
| period_end_month | 10 |
| sample_size | 7137 (p. 3 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Knowledge Work with Microsoft 365" |
| task_label | "other" [proposed: general knowledge work] (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "open_ended" (p. 1 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "The task represents workers performing their regular daily job duties across different functions, measured by Microsoft 365 telemetry." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 1 ✓) |
| sample_population | "control group" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "Continued working with current technologies" (p. 1 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 1 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "treated workers" (p. 1 ✓) |
| sample_population_type | "professionals_in_domain" (p. 1 ✓) |
| sample_expertise | "expert" (p. 1 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 1 ✓) |
| arm_description | "Access to Microsoft 365 Copilot" (p. 1 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 1 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Teammate Treated" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "workers who have at least one treated coworker" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Having a close coworker who received Copilot" (p. 14 ✓) |
| arm_notes | "Represents the spillover effect arm." |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Teammate Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "workers without many treated coworkers" (p. 32 ✓) |
| sample_population_type | "professionals_in_domain" (p. 32 ✓) |
| sample_expertise | "expert" (p. 32 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "No close coworker received Copilot" (p. 14 ✓) |
| arm_notes | "Reference for the teammate spillover comparison." |
| ai_model | null |
| ai_role | "none" (p. 32 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Outlook Copilot User" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "workers who used Copilot in Outlook" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Use of Outlook Copilot" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Teams Copilot User" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "workers who used Copilot in Teams" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Use of Teams Copilot" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Word Copilot User" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "workers who used Copilot in Word" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Use of Word Copilot" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Other Copilot User" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "workers who used Copilot in Excel or PowerPoint" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Use of Other Copilot" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "Microsoft 365 Copilot" (p. 1 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "observed_usage" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Non-user" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "workers who never used the tool" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["United States", "Europe"] (p. 18 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "Did not use Copilot" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 9 arm(s), 2 result row(s) (1 reference-arm rows, 2 marked main). Quotes found: 118/118.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Individual average Copilot use | full sample | months 4-6 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Individual average Copilot use | full sample | months 4-6 | main | ✓ |  | 0.33 |  |  |  |  | text |

### Checks: 0 failing, 17 warnings

- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C2 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C3 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C2 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T4 vs C3 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C2 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T5 vs C3 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T6 vs C on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T6 vs C2 on o28
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T6 vs C3 on o28
