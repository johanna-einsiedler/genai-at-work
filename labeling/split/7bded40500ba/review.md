# Split extraction, a trial — Longitudinal effects of ambient AI scribe use on documentation burden and financial productivity in primary care: A quasi-experimental study (7bded40500ba)

Four passes run 2026-11-17 23:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 69,111 input and 75,221 output tokens, about $1.04. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Primary care patient encounters documentation | Primary care clinicians documenting patient encounters using an electronic health record (EHR), before and after the introduction of an ambient AI scribe. | 220 primary care clinicians (attending physicians and advanced practice providers) in 36 outpatient clinics. | p. 4 ✓ “A longitudinal quasi-experimental study was carried out across outpatient clinics at a large midwestern healthcare system.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-implementation | Usual electronic health record (EHR) documentation without the AI scribe. | Primary care provider encounters before AI scribe access. | 138252 | p. 12 ✓ “Pre (N=138252)” | p. 4 ✓ “We used an interrupted time series design to investigate the causal effect of AI scribe tool introduction on provider-patient encounter level outcomes over a 48-week period (24 weeks pre-implementation, 24 weeks post-implementation)” |
| T1 | T1 |  |  | Post-implementation | Provisioned access to an ambient AI scribe (Abridge) integrated within the Epic EHR. | Primary care provider encounters after AI scribe access. | 176593 | p. 12 ✓ “Post (N=176593)” | p. 4 ✓ “Primary care provider (PCP) encounters of clinicians provisioned AI scribe access, occurring between January 5, 2024, and October 31, 2025, were included.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Note writing time | minutes | down | performance | duration | productivity_time | worker | Estimated from active actions (keystrokes, mouse clicks/movements) recorded in the Epic EHR's User Action Log Lite tables. | p. 4 ✓ “Note writing time was measured as an estimate of the active actions performed on the note including keystrokes, mouse clicks, and mouse movements” |
| O2 | Pajama time | minutes | down | performance | duration | productivity_time | worker | Time spent on note writing from 5:30 PM to 7:00 AM, logged in the EHR. | p. 4 ✓ ““pajama time” (i.e., time spent on note writing from 530PM to 7AM);” |
| O3 | Time Outside of Scheduled Hours | minutes | down | performance | duration | productivity_time | worker | Note writing time outside of scheduled clinic hours but during the normal workday, logged in the EHR. | p. 4 ✓ “time outside of scheduled hours (i.e., note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM);” |
| O4 | Note length | characters | neutral | performance | other | other | output | Number of characters in the finalized clinical note. | p. 4 ✓ “note length was number of characters associated with the finalized note;” |
| O5 | Note closed <24h | share | up | performance | completion_share | productivity_time | worker | Indicator of whether the clinical note was signed within 24 hours of the scheduled encounter. | p. 4 ✓ “notes signed within the first 24h after the scheduled encounter;” |
| O6 | Total work Relative Value Units (wRVU) | wRVU | up | performance | output_count | productivity_time | worker | Total work Relative Value Units retrieved from final billing data. | p. 4 ✓ “total work RVUs associated with an encounter as reported in the final billing data.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E2 | T1 | T1 vs C | O1 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E3 | T1 | T1 vs C | O1 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E4 | T1 | T1 vs C | O1 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E5 | T1 | T1 vs C | O1 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E6 | T1 | T1 vs C | O1 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E7 | T1 | T1 vs C | O1 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E8 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E9 | T1 | T1 vs C | O2 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E10 | T1 | T1 vs C | O2 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E11 | T1 | T1 vs C | O2 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E12 | T1 | T1 vs C | O2 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E13 | T1 | T1 vs C | O2 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E14 | T1 | T1 vs C | O2 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E15 | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E16 | T1 | T1 vs C | O3 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E17 | T1 | T1 vs C | O3 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E18 | T1 | T1 vs C | O3 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E19 | T1 | T1 vs C | O3 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E20 | T1 | T1 vs C | O3 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E21 | T1 | T1 vs C | O3 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E22 | T1 | T1 vs C | O4 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters documentation, T1 versus C on Note length, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E23 | T1 | T1 vs C | O4 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E24 | T1 | T1 vs C | O4 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E25 | T1 | T1 vs C | O4 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E26 | T1 | T1 vs C | O4 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E27 | T1 | T1 vs C | O4 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E28 | T1 | T1 vs C | O4 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E29 | T1 | T1 vs C | O5 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E30 | T1 | T1 vs C | O5 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E31 | T1 | T1 vs C | O5 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E32 | T1 | T1 vs C | O5 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E33 | T1 | T1 vs C | O5 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E34 | T1 | T1 vs C | O5 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E35 | T1 | T1 vs C | O5 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E36 | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E37 | T1 | T1 vs C | O6 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E38 | T1 | T1 vs C | O6 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E39 | T1 | T1 vs C | O6 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E40 | T1 | T1 vs C | O6 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E41 | T1 | T1 vs C | O6 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E42 | T1 | T1 vs C | O6 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E43 | T1 | T1 vs C | O6 | APPs |  | pre_vs_post |  |  | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for APPs. | p. 7 ✓ “For example, there were no gains in wRVUs for APPs across the post-period.” |
| E44 | T1 | T1 vs C | O6 | physicians | Day 150 | pre_vs_post |  |  | In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for physicians, at Day 150. | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |

## b. The exhibits as printed

### Table 1 (p. 12) — Table 1. Summary of clinicians, encounters and outcomes

Cells found on the page: 26/26 (table_cells).

|  | Pre (N=138252) | Post (N=176593) |
|---|---|---|
| Clinician specialty | Clinicians, Encounters | Clinicians, Encounters |
| Family Medicine | 109, 73359 | 112, 96017 |
| Internal Medicine | 72, 57576 | 75, 72428 |
| Obstetrics and Gynecology | 22, 298 | 21, 328 |
| Pediatrics | 6, 7019 | 6, 7820 |
| Clinician credentials | Clinicians, Encounters | Clinicians, Encounters |
| APP | 86, 31618 | 90, 42459 |
| MD/DO | 123, 106634 | 124, 134134 |
| Abridge Scribe Usage (%) | NA | 66.7% |
| Outcomes | Mean (SD) | Mean (SD) |
| Note writing time (Mins) | 4.39 (3.78) | 3.83 (3.45) |
| Pajama time (Mins) | 1.71 (6.31) | 1.62 (6.23) |
| Time Outside of Scheduled Hours (Mins) | 1.23 (5.54) | 1.19 (5.79) |
| Note length (Characters) | 8900 (8050) | 9140 (7480) |
| Note closed <24h | 116423 (84.2%) | 148911 (84.3%) |
| Total work Relative Value Units | 2.12 (0.881) | 2.16 (0.856) |

### Table 2 (p. 13) — Table 2. Incidence Rate Ratios (IRR) and predicted changes at day 0 and day 150.

Cells found on the page: 26/26 (table_cells).

| Outcome measure | IRR at Day 0 | Predicted Change at Day 0 | IRR at Day 150 | Predicted Change at Day 150 |
|---|---|---|---|---|
| Note writing time (mins) | 0.93, (0.88, 0.98)* | 34.52, (10.64, 59.28) | 0.85, (0.82, 0.87)* | 68.08, (50.08, 87.6) |
| Pajama time (mins) | 0.96, (0.81, 1.14) | 5.04, (-24.71, 40.33) | 0.82, (0.73, 0.91)* | 34.45, (6.01, 65.21) |
| Time Outside of Scheduled Hours (mins) | 0.89, (0.73, 1.05) | 12.65, (-15.11, 43.47) | 0.87, (0.77, 0.99)* | 15.62, (-6.49, 39.11) |
| Note length (1000 Characters) | 1.05, (1.0, 1.1)* | 0.08, (-4.16, 4.51) | 1.02, (0.99, 1.05) | -0.05, (-4.36, 4.19) |
| Note closed <24h | 1.31, (1.53, 1.13)* | -2.86, (-12.14, 5) | 0.93, (1.02, 0.84) | 1.43, (-8.57, 10.73) |
| Total work Relative Value Units (wRVU) | 1.02, (1.0, 1.04)* | 3.24, (-46.98, 52.72) | 1.02, (1.01, 1.03)* | 4.4, (-44.52, 52.71) |

*Notes:* *Indicates significant IRRs

### Figure 1 (p. 14) — Figure 1. Consort diagram (within inclusion and exclusion criteria)

Flowchart displaying study inclusion and exclusion processes for clinicians and encounters.

### Figure 2 (p. 15) — Figure 2. IRRs over in the post AI scribe period from day zero to day 168 (i.e., 24 weeks, post-period) for each of the considered outcomes. Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals

Line charts showing Incidence Rate Ratios (IRRs) over the post-period for all six primary outcomes.

### Numbers stated in the text

- p. 3 ✓ “Research has highlighted that every hour of patient-facing time was associated with ~2 hours of additional documentation, potentially detracting clinicians from direct patient interactions, affecting both patient care, and clinician satisfaction.” — documentation burden ratio
- p. 3 ✓ “The primary objective of this study is to conduct a longitudinal, quasi-experimental study using patient-encounter-level measures to ascertain the impact of an AI scribe on outcomes related to documentation time (note writing time, time outside of scheduled hours, pajama time), note writing patterns (note length, note closure) and physician financial productivity (wRVUs) at approximately monthly time points over a 24-week period (e.g., 0-, 30-, 120- and 150-days).” — follow-up timepoints
- p. 4 ✓ “We used an interrupted time series design to investigate the causal effect of AI scribe tool introduction on provider-patient encounter level outcomes over a 48-week period (24 weeks pre-implementation, 24 weeks post-implementation) centered on first date of a clinician’s AI scribe access.” — study design duration
- p. 5 ✓ “220 clinicians (56% physicians) who worked in 36 clinics were included (Mean age=43.7, 70.9% females).” — sample size and demographics
- p. 5 ✓ “These clinicians were involved in 314,845 patient encounters during the 48-week time-period centered around their first date of AI scribe access (see Figure 1 for CONSORT).” — total patient encounters
- p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)], average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)] and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower, compared to the pre-period.” — unadjusted descriptive statistics for time outcomes
- p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)], percentage of notes closed within the first 24 hours [84.2% vs. 84.3%], and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” — unadjusted outcome statistics
- p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96]), which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” — note writing time IRR
- p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28]) and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” — note writing time absolute savings
- p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14]); however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” — pajama time IRR
- p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” — pajama time absolute savings
- p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05]); however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” — TOSH IRR
- p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” — TOSH absolute savings
- p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero; this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” — note length change at day zero
- p. 6 ✓ “However, this change slowly attenuated across the post-period, with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” — note length difference at day 150
- p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” — note closures IRR at day zero
- p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” — absolute note closures at day zero
- p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” — note closures at day 150
- p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” — wRVU IRR at day 150
- p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” — wRVU absolute increase at day 150
- p. 7 ✓ “Using a longitudinal, quasi-experimental study, we found that the use of an AI scribe decreased note writing time by 15% (>60 minutes per week of predicted time savings) and pajama time by 18% (>30 minutes per week) by day 150.” — key findings on time savings
- p. 7 ✓ “The gain on the clinician productivity was marginal (2% increase per week) by day 150.” — key finding on productivity
- p. 7 ✓ “At day zero, there was a predicted time savings of approximately half-hour per week, and by day 150, the savings were over an hour per week.” — summary of time savings
- p. 7 ✓ “Afshar et al, in their recent RCT, reported that the savings in time was approximately 22 minutes per clinician-day, but the method of measurement or the source of the data was unclear.” — related work time savings
- p. 7 ✓ “Although the post-period RVUs were minimal (2% or a predicted 4.4 additional RVUs per week) by day 150, there were considerable differences between physicians and APPs (Supplement, Section E).” — wRVU outcomes summary
- p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” — wRVU increase for physicians
- p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician or a $194 increase per physician increase in reimbursement for the week starting day 150, using the 2025 Medicare Physician Fee schedule.” — financial impact per physician
- p. 7 ✓ “Our physician financial productivity metrics were higher that the findings from a recent study that reported ~1.8 more RVUs per week among physicians using an AI scribe.” — related work comparison on wRVUs
- p. 7 ✓ “We found that the early post-AI scribe period (first 30 days) was associated with ~31% higher note closures within the first 24 hours.” — early note closure effect

## c. The estimates mapped to the estimands

### E1 — In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 1, col Mean (SD), row Note writing time (Mins) | Unadjusted descriptive means | 138252 | 4.39 | 3.78 | 176593 | 3.83 | 3.45 |  |  |  |  | Mins |  |  |  |  |  |  | p. 12 ✓ “Note writing time (Mins) \| 4.39 (3.78) \| 3.83 (3.45)” | p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)]” |

*Why est_1 is the main estimate:* The only estimate provided for the unadjusted full sample over the entire period.

### E2 — In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_1 | main | Table 2, col IRR at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio |  |  | [0.88, 0.98] |  | * |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96])” |
| est_2_2 | supporting | Table 2, col Predicted Change at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 34.52 | 34.52 | mean_difference | mins |  | [10.64, 59.28] |  |  |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28])” |

*Why est_2_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E3 — In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 30.

*No estimate mapped.*

### E4 — In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 60.

*No estimate mapped.*

### E5 — In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 90.

*No estimate mapped.*

### E6 — In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 120.

*No estimate mapped.*

### E7 — In Primary care patient encounters documentation, T1 versus C on Note writing time, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_1 | main | Table 2, col IRR at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.85 | 0.85 | ratio |  |  | [0.82, 0.87] |  | * |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” |
| est_7_2 | supporting | Table 2, col Predicted Change at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 68.08 | 68.08 | mean_difference | mins |  | [50.08, 87.6] |  |  |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” |

*Why est_7_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E8 — In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 1, col Mean (SD), row Pajama time (Mins) | Unadjusted descriptive means | 138252 | 1.71 | 6.31 | 176593 | 1.62 | 6.23 |  |  |  |  | Mins |  |  |  |  |  |  | p. 12 ✓ “Pajama time (Mins) \| 1.71 (6.31) \| 1.62 (6.23)” | p. 5 ✓ “and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower, compared to the pre-period.” |

*Why est_8 is the main estimate:* The only estimate provided for the unadjusted full sample over the entire period.

### E9 — In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_1 | main | Table 2, col IRR at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio |  |  | [0.81, 1.14] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14])” |
| est_9_2 | supporting | Table 2, col Predicted Change at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 5.04 | 5.04 | mean_difference | mins |  | [-24.71, 40.33] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” |  |

*Why est_9_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E10 — In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 30.

*No estimate mapped.*

### E11 — In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 60.

*No estimate mapped.*

### E12 — In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 90.

*No estimate mapped.*

### E13 — In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 120.

*No estimate mapped.*

### E14 — In Primary care patient encounters documentation, T1 versus C on Pajama time, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_1 | main | Table 2, col IRR at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.82 | 0.82 | ratio |  |  | [0.73, 0.91] |  | * |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” |
| est_14_2 | supporting | Table 2, col Predicted Change at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 34.45 | 34.45 | mean_difference | mins |  | [6.01, 65.21] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” |

*Why est_14_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E15 — In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 1, col Mean (SD), row Time Outside of Scheduled Hours (Mins) | Unadjusted descriptive means | 138252 | 1.23 | 5.54 | 176593 | 1.19 | 5.79 |  |  |  |  | Mins |  |  |  |  |  |  | p. 12 ✓ “Time Outside of Scheduled Hours (Mins) \| 1.23 (5.54) \| 1.19 (5.79)” | p. 5 ✓ “average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)]” |

*Why est_15 is the main estimate:* The only estimate provided for the unadjusted full sample over the entire period.

### E16 — In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_1 | main | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.89 | 0.89 | ratio |  |  | [0.73, 1.05] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05])” |
| est_16_2 | supporting | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 12.65 | 12.65 | mean_difference | mins |  | [-15.11, 43.47] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” |  |

*Why est_16_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E17 — In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 30.

*No estimate mapped.*

### E18 — In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 60.

*No estimate mapped.*

### E19 — In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 90.

*No estimate mapped.*

### E20 — In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 120.

*No estimate mapped.*

### E21 — In Primary care patient encounters documentation, T1 versus C on Time Outside of Scheduled Hours, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_1 | main | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.87 | 0.87 | ratio |  |  | [0.77, 0.99] |  | * |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” |
| est_21_2 | supporting | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 15.62 | 15.62 | mean_difference | mins |  | [-6.49, 39.11] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” |

*Why est_21_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E22 — In Primary care patient encounters documentation, T1 versus C on Note length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 1, col Mean (SD), row Note length (Characters) | Unadjusted descriptive means | 138252 | 8900.0 | 8050.0 | 176593 | 9140.0 | 7480.0 |  |  |  |  | Characters |  |  |  |  |  |  | p. 12 ✓ “Note length (Characters) \| 8900 (8050) \| 9140 (7480)” | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)]... were higher.” |

*Why est_22 is the main estimate:* The only estimate provided for the unadjusted full sample over the entire period.

### E23 — In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_1 | main | Table 2, col IRR at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.05 | 1.05 | ratio |  |  | [1.0, 1.1] |  | * |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero” |
| est_23_2 | supporting | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 0.08 | 0.08 | mean_difference | 1000 Characters |  | [-4.16, 4.51] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” |

*Why est_23_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E24 — In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 30.

*No estimate mapped.*

### E25 — In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 60.

*No estimate mapped.*

### E26 — In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 90.

*No estimate mapped.*

### E27 — In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 120.

*No estimate mapped.*

### E28 — In Primary care patient encounters documentation, T1 versus C on Note length, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28_1 | main | Table 2, col IRR at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [0.99, 1.05] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” |
| est_28_2 | supporting | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | -0.05 | -0.05 | mean_difference | 1000 Characters |  | [-4.36, 4.19] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” |  |

*Why est_28_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E29 — In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 1, col Mean (SD), row Note closed <24h | Unadjusted descriptive means | 138252 | 84.2 |  | 176593 | 84.3 |  |  |  |  |  | percent |  |  |  |  |  |  | p. 12 ✓ “Note closed <24h \| 116423 (84.2%) \| 148911 (84.3%)” | p. 6 ✓ “percentage of notes closed within the first 24 hours [84.2% vs. 84.3%]... were higher.” |

*Why est_29 is the main estimate:* The only estimate provided for the unadjusted full sample over the entire period.

### E30 — In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30_1 | main | Table 2, col IRR at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.31 | 1.31 | ratio |  |  | [1.53, 1.13] |  | * |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” |
| est_30_2 | supporting | Table 2, col Predicted Change at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | -2.86 | -2.86 | mean_difference |  |  | [-12.14, 5.0] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” |

*Why est_30_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E31 — In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 30.

*No estimate mapped.*

### E32 — In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 60.

*No estimate mapped.*

### E33 — In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 90.

*No estimate mapped.*

### E34 — In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 120.

*No estimate mapped.*

### E35 — In Primary care patient encounters documentation, T1 versus C on Note closed <24h, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35_1 | main | Table 2, col IRR at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio |  |  | [1.02, 0.84] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” |
| est_35_2 | supporting | Table 2, col Predicted Change at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 1.43 | 1.43 | mean_difference |  |  | [-8.57, 10.73] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” |  |

*Why est_35_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E36 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 1, col Mean (SD), row Total work Relative Value Units | Unadjusted descriptive means | 138252 | 2.12 | 0.881 | 176593 | 2.16 | 0.856 |  |  |  |  | wRVU |  |  |  |  |  |  | p. 12 ✓ “Total work Relative Value Units \| 2.12 (0.881) \| 2.16 (0.856)” | p. 6 ✓ “wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” |

*Why est_36 is the main estimate:* The only estimate provided for the unadjusted full sample over the entire period.

### E37 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37_1 | main | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [1.0, 1.04] |  | * |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” |  |
| est_37_2 | supporting | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 3.24 | 3.24 | mean_difference | wRVU |  | [-46.98, 52.72] |  |  |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” |  |

*Why est_37_1 is the main estimate:* Primary causal time series model result.

### E38 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 30.

*No estimate mapped.*

### E39 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 60.

*No estimate mapped.*

### E40 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 90.

*No estimate mapped.*

### E41 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 120.

*No estimate mapped.*

### E42 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42_1 | main | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [1.01, 1.03] |  | * |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” | p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” |
| est_42_2 | supporting | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model (predicted change) |  |  |  |  |  |  |  | 4.4 | 4.4 | mean_difference | wRVU |  | [-44.52, 52.71] |  |  |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” | p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” |

*Why est_42_1 is the main estimate:* Primary causal time series model result highlighted in the text.

### E43 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for APPs.

*No estimate mapped.*

### E44 — In Primary care patient encounters documentation, T1 versus C on Total work Relative Value Units (wRVU), for physicians, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | text | Subgroup analysis for physicians |  |  |  |  |  |  |  | 3 | 3.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |  |

*Why est_44 is the main estimate:* The only estimate provided for this subgroup outcome in the text.

### Estimands without a number

- E3: Figure 2 presents line charts for this time point but prints no exact numbers.
- E4: Figure 2 presents line charts for this time point but prints no exact numbers.
- E5: Figure 2 presents line charts for this time point but prints no exact numbers.
- E6: Figure 2 presents line charts for this time point but prints no exact numbers.
- E10: Figure 2 presents line charts for this time point but prints no exact numbers.
- E11: Figure 2 presents line charts for this time point but prints no exact numbers.
- E12: Figure 2 presents line charts for this time point but prints no exact numbers.
- E13: Figure 2 presents line charts for this time point but prints no exact numbers.
- E17: Figure 2 presents line charts for this time point but prints no exact numbers.
- E18: Figure 2 presents line charts for this time point but prints no exact numbers.
- E19: Figure 2 presents line charts for this time point but prints no exact numbers.
- E20: Figure 2 presents line charts for this time point but prints no exact numbers.
- E24: Figure 2 presents line charts for this time point but prints no exact numbers.
- E25: Figure 2 presents line charts for this time point but prints no exact numbers.
- E26: Figure 2 presents line charts for this time point but prints no exact numbers.
- E27: Figure 2 presents line charts for this time point but prints no exact numbers.
- E31: Figure 2 presents line charts for this time point but prints no exact numbers.
- E32: Figure 2 presents line charts for this time point but prints no exact numbers.
- E33: Figure 2 presents line charts for this time point but prints no exact numbers.
- E34: Figure 2 presents line charts for this time point but prints no exact numbers.
- E38: Figure 2 presents line charts for this time point but prints no exact numbers.
- E39: Figure 2 presents line charts for this time point but prints no exact numbers.
- E40: Figure 2 presents line charts for this time point but prints no exact numbers.
- E41: Figure 2 presents line charts for this time point but prints no exact numbers.
- E43: The text states there were no gains in wRVUs for APPs but provides no specific numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "interrupted_time_series" (p. 4 ✓) |
| experimental_design | "within_person" (p. 4 ✓) |
| unit_of_analysis | "other" [proposed: patient encounter] (p. 4 ✓) |
| data_source | ["private_admin_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | 10 |
| sample_size | 220 (p. 5 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study examines outcomes aggregated at the patient-encounter level for a specific cohort of clinicians using an interrupted time series design around a rollout." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Primary care patient encounters documentation" |
| task_label | "writing" (p. 3 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "co_present" (p. 4 ✓) |
| task_notes | "Clinicians conducted face-to-face primary care encounters and documented them in Epic." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-implementation" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "Primary care clinicians (attending physicians and/or advanced practice providers (APPs))" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 138252 (p. 12 ✓) |
| arm_description | "Usual electronic health record (EHR) documentation without the AI scribe." (p. 4 ✓) |
| arm_notes | "This arm captures outcomes of encounters that took place during the 24 weeks prior to each clinician gaining access to the AI scribe." |
| ai_model | null |
| ai_role | "none" (p. 6 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-implementation" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Primary care clinicians (attending physicians and/or advanced practice providers (APPs))" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 176593 (p. 12 ✓) |
| arm_description | "Provisioned access to an ambient AI scribe (Abridge) integrated within the Epic EHR." (p. 4 ✓) |
| arm_notes | "Evaluated using an intent-to-treat framework where clinicians were considered treated starting on the day they were first provisioned access." |
| ai_model | "Abridge" (p. 4 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 50 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 124/124.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Note writing time | full sample |  | reference | ✓ | 138252 | 4.39 | 3.78 |  |  |  | Table 1, col Mean (SD), row Note writing time (Mins) |
| T1 | T1 | C | Note writing time | full sample |  | main | ✓ | 176593 | 3.83 | 3.45 |  |  |  | Table 1, col Mean (SD), row Note writing time (Mins) |
| T1 | C |  | Note writing time | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 0 | main | ✓ |  |  |  | 0.93 |  | * | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 0 | supporting |  |  |  |  | 34.52 |  |  | Table 2, col Predicted Change at Day 0, row Note writing time (mins) |
| T1 | C |  | Note writing time | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 150 | main | ✓ |  |  |  | 0.85 |  | * | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 150 | supporting |  |  |  |  | 68.08 |  |  | Table 2, col Predicted Change at Day 150, row Note writing time (mins) |
| T1 | C |  | Pajama time | full sample |  | reference | ✓ | 138252 | 1.71 | 6.31 |  |  |  | Table 1, col Mean (SD), row Pajama time (Mins) |
| T1 | T1 | C | Pajama time | full sample |  | main | ✓ | 176593 | 1.62 | 6.23 |  |  |  | Table 1, col Mean (SD), row Pajama time (Mins) |
| T1 | C |  | Pajama time | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 0 | main | ✓ |  |  |  | 0.96 |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 0 | supporting |  |  |  |  | 5.04 |  |  | Table 2, col Predicted Change at Day 0, row Pajama time (mins) |
| T1 | C |  | Pajama time | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 150 | main | ✓ |  |  |  | 0.82 |  | * | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 150 | supporting |  |  |  |  | 34.45 |  |  | Table 2, col Predicted Change at Day 150, row Pajama time (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample |  | reference | ✓ | 138252 | 1.23 | 5.54 |  |  |  | Table 1, col Mean (SD), row Time Outside of Scheduled Hours (Mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample |  | main | ✓ | 176593 | 1.19 | 5.79 |  |  |  | Table 1, col Mean (SD), row Time Outside of Scheduled Hours (Mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 0 | main | ✓ |  |  |  | 0.89 |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 0 | supporting |  |  |  |  | 12.65 |  |  | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 150 | main | ✓ |  |  |  | 0.87 |  | * | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 150 | supporting |  |  |  |  | 15.62 |  |  | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Note length | full sample |  | reference | ✓ | 138252 | 8900.0 | 8050.0 |  |  |  | Table 1, col Mean (SD), row Note length (Characters) |
| T1 | T1 | C | Note length | full sample |  | main | ✓ | 176593 | 9140.0 | 7480.0 |  |  |  | Table 1, col Mean (SD), row Note length (Characters) |
| T1 | C |  | Note length | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 0 | main | ✓ |  |  |  | 1.05 |  | * | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 0 | supporting |  |  |  |  | 0.08 |  |  | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) |
| T1 | C |  | Note length | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 150 | main | ✓ |  |  |  | 1.02 |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 150 | supporting |  |  |  |  | -0.05 |  |  | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) |
| T1 | C |  | Note closed <24h | full sample |  | reference | ✓ | 138252 | 84.2 |  |  |  |  | Table 1, col Mean (SD), row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample |  | main | ✓ | 176593 | 84.3 |  |  |  |  | Table 1, col Mean (SD), row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 0 | main | ✓ |  |  |  | 1.31 |  | * | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 0 | supporting |  |  |  |  | -2.86 |  |  | Table 2, col Predicted Change at Day 0, row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 150 | main | ✓ |  |  |  | 0.93 |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 150 | supporting |  |  |  |  | 1.43 |  |  | Table 2, col Predicted Change at Day 150, row Note closed <24h |
| T1 | C |  | Total work Relative Value Units (wRVU) | full sample |  | reference | ✓ | 138252 | 2.12 | 0.881 |  |  |  | Table 1, col Mean (SD), row Total work Relative Value Units |
| T1 | T1 | C | Total work Relative Value Units (wRVU) | full sample |  | main | ✓ | 176593 | 2.16 | 0.856 |  |  |  | Table 1, col Mean (SD), row Total work Relative Value Units |
| T1 | C |  | Total work Relative Value Units (wRVU) | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units (wRVU) | full sample | Day 0 | main | ✓ |  |  |  | 1.02 |  | * | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units (wRVU) | full sample | Day 0 | supporting |  |  |  |  | 3.24 |  |  | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units (wRVU) | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units (wRVU) | full sample | Day 150 | main | ✓ |  |  |  | 1.02 |  | * | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units (wRVU) | full sample | Day 150 | supporting |  |  |  |  | 4.4 |  |  | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units (wRVU) | physicians | Day 150 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total work Relative Value Units (wRVU) | physicians | Day 150 | main | ✓ |  |  |  | 3 |  |  | text |

### Checks: 4 failing, 26 warnings

- **fail** `tasks[0].results[35]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[0].results[35]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[0].results[38]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[0].results[38]` effect_outside_ci: effect_value lies outside its interval
- **warn** `tasks[0].results[0].stats:n` n_not_in_quote: n = 138252 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].stats:n` n_not_in_quote: n = 176593 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].stats:n` n_not_in_quote: n = 138252 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].stats:n` n_not_in_quote: n = 176593 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `estimates[est_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Mean (SD)', 'row': 'Note writing time (Mins)', 'page': 12}
- **warn** `estimates[est_8]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Mean (SD)', 'row': 'Pajama time (Mins)', 'page': 12}
- **warn** `estimates[est_15]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Mean (SD)', 'row': 'Time Outside of Scheduled Hours (Mins)', 'page': 12}
- **warn** `estimates[est_22]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Mean (SD)', 'row': 'Note length (Characters)', 'page': 12}
- **warn** `estimates[est_29]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Mean (SD)', 'row': 'Note closed <24h', 'page': 12}
- **warn** `estimates[est_36]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Mean (SD)', 'row': 'Total work Relative Value Units', 'page': 12}
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Family Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Internal Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Obstetrics and Gynecology” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Pediatrics” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “APP” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “MD/DO” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Pre (N=138252)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Post (N=176593)” of Table 1 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 44 in both runs, 0 only here, 1 only in r2
- estimates: 29 stable, 2 with a differing field, 0 without a counterpart in r2, 1 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[25]`: estimate est_22: run r2 gives mean_ref=8900, sd_ref=8050, mean_treat=9140, sd_treat=7480
- `tasks[0].results[49]`: estimate est_44: run r2 gives effect_value=3
