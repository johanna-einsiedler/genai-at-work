# Split extraction, a trial — Longitudinal effects of ambient AI scribe use on documentation burden and financial productivity in primary care: A quasi-experimental study (7bded40500ba)

Four passes run 2026-11-04 01:15 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 30,790 input and 5,573 output tokens, about $0.13. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Primary care encounters | Patient encounters conducted by primary care clinicians, including clinical documentation, note closure, and billing activities. | Primary care clinicians (attending physicians and advanced practice providers) | p. 4 ✓ “Primary care provider (PCP) encounters of clinicians provisioned AI scribe access, occurring between January 5, 2024, and October 31, 2025, were included.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-period | Normal workflow without access to the AI scribe. | Primary care clinicians | 138252 | p. 12 ✓ “Pre (N=138252)” | p. 4 ✓ “We used an interrupted time series design to investigate the causal effect of AI scribe tool introduction on provider-patient encounter level outcomes over a 48-week period (24 weeks pre-implementation, 24 weeks post-implementation) centered on first date of a clinician’s AI scribe access.” |
| T1 | T1 |  |  | Post-period (AI Scribe) | Access to an ambient AI scribe (Abridge) integrated within the Epic EHR. | Primary care clinicians | 176593 | p. 12 ✓ “Post (N=176593)” | p. 4 ✓ “Primary care clinicians (attending physicians and/or advanced practice providers (APPs)) were provisioned access to an ambient AI scribe (Abridge Inc, New York) integrated within the Epic EHR” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| outcome_note_time | Note writing time | Mins | down | performance | duration | productivity_time | worker | estimate of the active actions performed on the note including keystrokes, mouse clicks, and mouse movements | p. 4 ✓ “Note writing time was measured as an estimate of the active actions performed on the note including keystrokes, mouse clicks, and mouse movements” |
| outcome_pajama_time | Pajama time | Mins | down | performance | duration | productivity_time | worker | time spent on note writing from 530PM to 7AM | p. 4 ✓ ““pajama time” (i.e., time spent on note writing from 530PM to 7AM)” |
| outcome_tosh | Time Outside of Scheduled Hours | Mins | down | performance | duration | productivity_time | worker | note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM | p. 4 ✓ “time outside of scheduled hours (i.e., note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM)” |
| outcome_note_length | Note length | Characters | neutral | performance |  | other | output | number of characters associated with the finalized note | p. 4 ✓ “note length was number of characters associated with the finalized note” |
| outcome_note_closed | Note closed <24h | share | up | performance | completion_share | productivity_time | output | indicator if note was signed within the first 24h after the scheduled encounter | p. 4 ✓ “notes signed within the first 24h after the scheduled encounter” |
| outcome_wrvu | Total work Relative Value Units | wRVU | up | performance |  | other | worker | total work RVUs associated with an encounter as reported in the final billing data | p. 4 ✓ “total work RVUs associated with an encounter as reported in the final billing data.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e_time_overall | T1 | T1 vs C | outcome_note_time | full sample |  | pre_vs_post | not_applicable | Table 1 | In task_1, arm_post versus arm_pre on Note writing time, for full sample | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| e_time_0 | T1 | T1 vs C | outcome_note_time | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 0 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_time_30 | T1 | T1 vs C | outcome_note_time | full sample | day 30 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 30 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_time_60 | T1 | T1 vs C | outcome_note_time | full sample | day 60 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 60 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_time_90 | T1 | T1 vs C | outcome_note_time | full sample | day 90 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 90 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_time_120 | T1 | T1 vs C | outcome_note_time | full sample | day 120 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 120 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_time_150 | T1 | T1 vs C | outcome_note_time | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 150 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_pajama_overall | T1 | T1 vs C | outcome_pajama_time | full sample |  | pre_vs_post | not_applicable | Table 1 | In task_1, arm_post versus arm_pre on Pajama time, for full sample | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| e_pajama_0 | T1 | T1 vs C | outcome_pajama_time | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 0 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_pajama_30 | T1 | T1 vs C | outcome_pajama_time | full sample | day 30 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 30 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_pajama_60 | T1 | T1 vs C | outcome_pajama_time | full sample | day 60 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 60 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_pajama_90 | T1 | T1 vs C | outcome_pajama_time | full sample | day 90 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 90 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_pajama_120 | T1 | T1 vs C | outcome_pajama_time | full sample | day 120 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 120 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_pajama_150 | T1 | T1 vs C | outcome_pajama_time | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 150 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_tosh_overall | T1 | T1 vs C | outcome_tosh | full sample |  | pre_vs_post | not_applicable | Table 1 | In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| e_tosh_0 | T1 | T1 vs C | outcome_tosh | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 0 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_tosh_30 | T1 | T1 vs C | outcome_tosh | full sample | day 30 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 30 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_tosh_60 | T1 | T1 vs C | outcome_tosh | full sample | day 60 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 60 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_tosh_90 | T1 | T1 vs C | outcome_tosh | full sample | day 90 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 90 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_tosh_120 | T1 | T1 vs C | outcome_tosh | full sample | day 120 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 120 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_tosh_150 | T1 | T1 vs C | outcome_tosh | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 150 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_len_overall | T1 | T1 vs C | outcome_note_length | full sample |  | pre_vs_post | not_applicable | Table 1 | In task_1, arm_post versus arm_pre on Note length, for full sample | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| e_len_0 | T1 | T1 vs C | outcome_note_length | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Note length, for full sample, at day 0 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_len_30 | T1 | T1 vs C | outcome_note_length | full sample | day 30 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note length, for full sample, at day 30 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_len_60 | T1 | T1 vs C | outcome_note_length | full sample | day 60 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note length, for full sample, at day 60 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_len_90 | T1 | T1 vs C | outcome_note_length | full sample | day 90 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note length, for full sample, at day 90 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_len_120 | T1 | T1 vs C | outcome_note_length | full sample | day 120 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note length, for full sample, at day 120 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_len_150 | T1 | T1 vs C | outcome_note_length | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Note length, for full sample, at day 150 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_closed_overall | T1 | T1 vs C | outcome_note_closed | full sample |  | pre_vs_post | not_applicable | Table 1 | In task_1, arm_post versus arm_pre on Note closed <24h, for full sample | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| e_closed_0 | T1 | T1 vs C | outcome_note_closed | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 0 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_closed_30 | T1 | T1 vs C | outcome_note_closed | full sample | day 30 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 30 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_closed_60 | T1 | T1 vs C | outcome_note_closed | full sample | day 60 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 60 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_closed_90 | T1 | T1 vs C | outcome_note_closed | full sample | day 90 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 90 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_closed_120 | T1 | T1 vs C | outcome_note_closed | full sample | day 120 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 120 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_closed_150 | T1 | T1 vs C | outcome_note_closed | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 150 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_wrvu_overall | T1 | T1 vs C | outcome_wrvu | full sample |  | pre_vs_post | not_applicable | Table 1 | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| e_wrvu_0 | T1 | T1 vs C | outcome_wrvu | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 0 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_wrvu_30 | T1 | T1 vs C | outcome_wrvu | full sample | day 30 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 30 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_wrvu_60 | T1 | T1 vs C | outcome_wrvu | full sample | day 60 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 60 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_wrvu_90 | T1 | T1 vs C | outcome_wrvu | full sample | day 90 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 90 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_wrvu_120 | T1 | T1 vs C | outcome_wrvu | full sample | day 120 | pre_vs_post | itt | Figure 2 | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 120 | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| e_wrvu_150 | T1 | T1 vs C | outcome_wrvu | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 150 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| e_wrvu_app | T1 | T1 vs C | outcome_wrvu | APP | across the post-period | pre_vs_post | itt |  | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for APP, at across the post-period | p. 7 ✓ “For example, there were no gains in wRVUs for APPs across the post-period.” |
| e_wrvu_phys | T1 | T1 vs C | outcome_wrvu | physician | day 150 | pre_vs_post | itt |  | In task_1, arm_post versus arm_pre on Total work Relative Value Units, for physician, at day 150 | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |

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

### Table 2 (p. 13) — Table 2. Incidence Rate Ratios (IRR) and predicted changes at day 0 and day 150. *Indicates significant IRRs

Cells found on the page: 26/26 (table_cells).

| Outcome measure | IRR at Day 0 | Predicted Change at Day 0 | IRR at Day 150 | Predicted Change at Day 150 |
|---|---|---|---|---|
| Note writing time (mins) | 0.93, (0.88, 0.98)* | 34.52, (10.64, 59.28) | 0.85, (0.82, 0.87)* | 68.08, (50.08, 87.6) |
| Pajama time (mins) | 0.96, (0.81, 1.14) | 5.04, (-24.71, 40.33) | 0.82, (0.73, 0.91)* | 34.45, (6.01, 65.21) |
| Time Outside of Scheduled Hours (mins) | 0.89, (0.73, 1.05) | 12.65, (-15.11, 43.47) | 0.87, (0.77, 0.99)* | 15.62, (-6.49, 39.11) |
| Note length (1000 Characters) | 1.05, (1.0, 1.1)* | 0.08, (-4.16, 4.51) | 1.02, (0.99, 1.05) | -0.05, (-4.36, 4.19) |
| Note closed <24h | 1.31, (1.53, 1.13)* | -2.86, (-12.14, 5) | 0.93, (1.02, 0.84) | 1.43, (-8.57, 10.73) |
| Total work Relative Value Units (wRVU) | 1.02, (1.0, 1.04)* | 3.24, (-46.98, 52.72) | 1.02, (1.01, 1.03)* | 4.4, (-44.52, 52.71) |

### Figure 1 (p. 14) — Figure 1. Consort diagram (within inclusion and exclusion criteria)

Consort diagram missing numerical text layer in PDF.

### Figure 2 (p. 15) — Figure 2. IRRs over in the post AI scribe period from day zero to day 168 (i.e., 24 weeks, post-period) for each of the considered outcomes. Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals

No numerical text layered onto image in PDF.

### Numbers stated in the text

- p. 4 ✓ “Primary care provider (PCP) encounters of clinicians provisioned AI scribe access, occurring between January 5, 2024, and October 31, 2025, were included.” — Sample timeline
- p. 4 ✓ “We used an interrupted time series design to investigate the causal effect of AI scribe tool introduction on provider-patient encounter level outcomes over a 48-week period (24 weeks pre-implementation, 24 weeks post-implementation) centered on first date of a clinician’s AI scribe access.” — Study period length
- p. 5 ✓ “220 clinicians (56% physicians) who worked in 36 clinics were included (Mean age=43.7, 70.9% females).” — Sample demographics
- p. 5 ✓ “These clinicians were involved in 314,845 patient encounters during the 48-week time-period centered around their first date of AI scribe access (see Figure 1 for CONSORT).” — Total encounters
- p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)], average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)] and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower, compared to the pre-period.” — Unadjusted time outcomes
- p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)], percentage of notes closed within the first 24 hours [84.2% vs. 84.3%], and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher” — Unadjusted completion and wRVU outcomes
- p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96]), which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” — Note writing time effects
- p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28]) and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” — Note writing time savings
- p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14]); however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” — Pajama time effects
- p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” — Pajama time savings
- p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05]); however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” — TOSH effects
- p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” — TOSH savings
- p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero; this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” — Note length effects
- p. 6 ✓ “However, this change slowly attenuated across the post-period, with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” — Note length attenuation
- p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” — Note closures effect
- p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” — Note closures translation
- p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” — Note closures attenuation
- p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” — wRVU effect
- p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” — wRVU translation
- p. 7 ✓ “Using a longitudinal, quasi-experimental study, we found that the use of an AI scribe decreased note writing time by 15% (>60 minutes per week of predicted time savings) and pajama time by 18% (>30 minutes per week) by day 150.” — Summarized time savings
- p. 7 ✓ “The gain on the clinician productivity was marginal (2% increase per week) by day 150.” — Summarized productivity gain
- p. 7 ✓ “Although the post-period RVUs were minimal (2% or a predicted 4.4 additional RVUs per week) by day 150, there were considerable differences between physicians and APPs (Supplement, Section E).” — wRVU by clinician type
- p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” — Physician wRVU effect
- p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician or a $194 increase per physician increase in reimbursement for the week starting day 150, using the 2025 Medicare Physician Fee schedule.” — Physician wRVU translation
- p. 7 ✓ “We found that the early post-AI scribe period (first 30 days) was associated with ~31% higher note closures within the first 24 hours.” — Note closure summarization

## c. The estimates mapped to the estimands

### e_time_overall — In task_1, arm_post versus arm_pre on Note writing time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_overall | supporting | Table 1, col Pre, Post, row Note writing time (Mins) | Unadjusted sample means | 138252 | 4.39 | 3.78 | 176593 | 3.83 | 3.45 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Note writing time (Mins) \| 4.39 (3.78) \| 3.83 (3.45)” | p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)]... were marginally lower, compared to the pre-period.” |

### e_time_0 — In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_0_irr | main | Table 2, col IRR at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio |  |  | [0.88, 0.98] |  | * |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)*” | p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96])...” |
| est_time_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 34.52 | 34.52 | other | minutes |  | [10.64, 59.28] |  |  |  |  | p. 13 ✓ “34.52, (10.64, 59.28)” | p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28])” |

*Why est_time_0_irr is the main estimate:* The incidence rate ratio is the primary causal estimand derived from the Bayesian interrupted time series model emphasized in the text.

### e_time_30 — In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 30

*No estimate mapped.*

### e_time_60 — In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 60

*No estimate mapped.*

### e_time_90 — In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 90

*No estimate mapped.*

### e_time_120 — In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 120

*No estimate mapped.*

### e_time_150 — In task_1, arm_post versus arm_pre on Note writing time, for full sample, at day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_time_150_irr | main | Table 2, col IRR at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.85 | 0.85 | ratio |  |  | [0.82, 0.87] |  | * |  |  | p. 13 ✓ “0.85, (0.82, 0.87)*” | p. 6 ✓ “...which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” |
| est_time_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 68.08 | 68.08 | other | minutes |  | [50.08, 87.6] |  |  |  |  | p. 13 ✓ “68.08, (50.08, 87.6)” | p. 6 ✓ “and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” |

*Why est_time_150_irr is the main estimate:* The incidence rate ratio is the primary causal effect estimate derived from the model for the end of the follow-up period.

### e_pajama_overall — In task_1, arm_post versus arm_pre on Pajama time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pajama_overall | supporting | Table 1, col Pre, Post, row Pajama time (Mins) | Unadjusted sample means | 138252 | 1.71 | 6.31 | 176593 | 1.62 | 6.23 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Pajama time (Mins) \| 1.71 (6.31) \| 1.62 (6.23)” | p. 5 ✓ “and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower” |

### e_pajama_0 — In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pajama_0_irr | main | Table 2, col IRR at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio |  |  | [0.81, 1.14] |  |  |  |  | p. 13 ✓ “0.96, (0.81, 1.14)” | p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14])” |
| est_pajama_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 5.04 | 5.04 | other | minutes |  | [-24.71, 40.33] |  |  |  |  | p. 13 ✓ “5.04, (-24.71, 40.33)” |  |

*Why est_pajama_0_irr is the main estimate:* IRR is the main causal effect estimate.

### e_pajama_30 — In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 30

*No estimate mapped.*

### e_pajama_60 — In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 60

*No estimate mapped.*

### e_pajama_90 — In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 90

*No estimate mapped.*

### e_pajama_120 — In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 120

*No estimate mapped.*

### e_pajama_150 — In task_1, arm_post versus arm_pre on Pajama time, for full sample, at day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_pajama_150_irr | main | Table 2, col IRR at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.82 | 0.82 | ratio |  |  | [0.73, 0.91] |  | * |  |  | p. 13 ✓ “0.82, (0.73, 0.91)*” | p. 6 ✓ “however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” |
| est_pajama_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 34.45 | 34.45 | other | minutes |  | [6.01, 65.21] |  |  |  |  | p. 13 ✓ “34.45, (6.01, 65.21)” | p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” |

*Why est_pajama_150_irr is the main estimate:* IRR is the main causal effect estimate for long-term pajama time.

### e_tosh_overall — In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tosh_overall | supporting | Table 1, col Pre, Post, row Time Outside of Scheduled Hours (Mins) | Unadjusted sample means | 138252 | 1.23 | 5.54 | 176593 | 1.19 | 5.79 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Time Outside of Scheduled Hours (Mins) \| 1.23 (5.54) \| 1.19 (5.79)” | p. 5 ✓ “average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)]” |

### e_tosh_0 — In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tosh_0_irr | main | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.89 | 0.89 | ratio |  |  | [0.73, 1.05] |  |  |  |  | p. 13 ✓ “0.89, (0.73, 1.05)” | p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05])” |
| est_tosh_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 12.65 | 12.65 | other | minutes |  | [-15.11, 43.47] |  |  |  |  | p. 13 ✓ “12.65, (-15.11, 43.47)” |  |

*Why est_tosh_0_irr is the main estimate:* IRR is the main causal effect estimate.

### e_tosh_30 — In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 30

*No estimate mapped.*

### e_tosh_60 — In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 60

*No estimate mapped.*

### e_tosh_90 — In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 90

*No estimate mapped.*

### e_tosh_120 — In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 120

*No estimate mapped.*

### e_tosh_150 — In task_1, arm_post versus arm_pre on Time Outside of Scheduled Hours, for full sample, at day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_tosh_150_irr | main | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.87 | 0.87 | ratio |  |  | [0.77, 0.99] |  | * |  |  | p. 13 ✓ “0.87, (0.77, 0.99)*” | p. 6 ✓ “however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” |
| est_tosh_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 15.62 | 15.62 | other | minutes |  | [-6.49, 39.11] |  |  |  |  | p. 13 ✓ “15.62, (-6.49, 39.11)” | p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” |

*Why est_tosh_150_irr is the main estimate:* IRR is the main causal effect estimate.

### e_len_overall — In task_1, arm_post versus arm_pre on Note length, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_len_overall | supporting | Table 1, col Pre, Post, row Note length (Characters) | Unadjusted sample means | 138252 | 8900 | 8050 | 176593 | 9140 | 7480 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Note length (Characters) \| 8900 (8050) \| 9140 (7480)” | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)]... were higher” |

### e_len_0 — In task_1, arm_post versus arm_pre on Note length, for full sample, at day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_len_0_irr | main | Table 2, col IRR at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.05 | 1.05 | ratio |  |  | [1.0, 1.1] |  | * |  |  | p. 13 ✗ “1.05, (1.0, 1.1)*” | p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero” |
| est_len_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 0.08 | 0.08 | other | characters |  | [-4.16, 4.51] |  |  |  |  | p. 13 ✓ “0.08, (-4.16, 4.51)” | p. 6 ✓ “this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” |

*Why est_len_0_irr is the main estimate:* IRR is the main causal effect estimate.

### e_len_30 — In task_1, arm_post versus arm_pre on Note length, for full sample, at day 30

*No estimate mapped.*

### e_len_60 — In task_1, arm_post versus arm_pre on Note length, for full sample, at day 60

*No estimate mapped.*

### e_len_90 — In task_1, arm_post versus arm_pre on Note length, for full sample, at day 90

*No estimate mapped.*

### e_len_120 — In task_1, arm_post versus arm_pre on Note length, for full sample, at day 120

*No estimate mapped.*

### e_len_150 — In task_1, arm_post versus arm_pre on Note length, for full sample, at day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_len_150_irr | main | Table 2, col IRR at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [0.99, 1.05] |  |  |  |  | p. 13 ✓ “1.02, (0.99, 1.05)” | p. 6 ✓ “with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” |
| est_len_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | -0.05 | -0.05 | other | characters |  | [-4.36, 4.19] |  |  |  |  | p. 13 ✓ “-0.05, (-4.36, 4.19)” |  |

*Why est_len_150_irr is the main estimate:* IRR is the main causal effect estimate.

### e_closed_overall — In task_1, arm_post versus arm_pre on Note closed <24h, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_closed_overall | supporting | Table 1, col Pre, Post, row Note closed <24h | Unadjusted sample shares | 138252 | 84.2 |  | 176593 | 84.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Note closed <24h \| 116423 (84.2%) \| 148911 (84.3%)” | p. 6 ✓ “percentage of notes closed within the first 24 hours [84.2% vs. 84.3%]... were higher” |

### e_closed_0 — In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_closed_0_irr | main | Table 2, col IRR at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.31 | 1.31 | ratio |  |  | [1.13, 1.53] |  | * |  |  | p. 13 ✓ “1.31, (1.53, 1.13)*” | p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” |
| est_closed_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | -2.86 | -2.86 | other | note closures |  | [-12.14, 5.0] |  |  |  |  | p. 13 ✓ “-2.86, (-12.14, 5)” | p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” |

*Why est_closed_0_irr is the main estimate:* IRR is the main causal effect estimate.

### e_closed_30 — In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 30

*No estimate mapped.*

### e_closed_60 — In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 60

*No estimate mapped.*

### e_closed_90 — In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 90

*No estimate mapped.*

### e_closed_120 — In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 120

*No estimate mapped.*

### e_closed_150 — In task_1, arm_post versus arm_pre on Note closed <24h, for full sample, at day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_closed_150_irr | main | Table 2, col IRR at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio |  |  | [0.84, 1.02] |  |  |  |  | p. 13 ✓ “0.93, (1.02, 0.84)” | p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” |
| est_closed_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 1.43 | 1.43 | other | note closures |  | [-8.57, 10.73] |  |  |  |  | p. 13 ✓ “1.43, (-8.57, 10.73)” |  |

*Why est_closed_150_irr is the main estimate:* IRR is the main causal effect estimate.

### e_wrvu_overall — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wrvu_overall | supporting | Table 1, col Pre, Post, row Total work Relative Value Units | Unadjusted sample means | 138252 | 2.12 | 0.881 | 176593 | 2.16 | 0.856 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Total work Relative Value Units \| 2.12 (0.881) \| 2.16 (0.856)” | p. 6 ✓ “and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher” |

### e_wrvu_0 — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wrvu_0_irr | main | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [1.0, 1.04] |  | * |  |  | p. 13 ✓ “1.02, (1.0, 1.04)*” |  |
| est_wrvu_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 3.24 | 3.24 | other | wRVU |  | [-46.98, 52.72] |  |  |  |  | p. 13 ✓ “3.24, (-46.98, 52.72)” |  |

*Why est_wrvu_0_irr is the main estimate:* IRR is the main causal effect estimate.

### e_wrvu_30 — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 30

*No estimate mapped.*

### e_wrvu_60 — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 60

*No estimate mapped.*

### e_wrvu_90 — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 90

*No estimate mapped.*

### e_wrvu_120 — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 120

*No estimate mapped.*

### e_wrvu_150 — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for full sample, at day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wrvu_150_irr | main | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [1.01, 1.03] |  | * |  |  | p. 13 ✓ “1.02, (1.01, 1.03)*” | p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” |
| est_wrvu_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model, prediction at encounter level |  |  |  |  |  |  |  | 4.4 | 4.4 | other | wRVU |  | [-44.52, 52.71] |  |  |  |  | p. 13 ✓ “4.4, (-44.52, 52.71)” | p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” |

*Why est_wrvu_150_irr is the main estimate:* IRR is the main causal effect estimate.

### e_wrvu_app — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for APP, at across the post-period

*No estimate mapped.*

### e_wrvu_phys — In task_1, arm_post versus arm_pre on Total work Relative Value Units, for physician, at day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_wrvu_phys_pct | main | text | Bayesian non-linear interrupted time series model, subgroup analysis for physicians |  |  |  |  |  |  |  | 3 | 3 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |  |
| est_wrvu_phys_pred | supporting | text | Bayesian non-linear interrupted time series model, subgroup analysis for physicians, prediction |  |  |  |  |  |  |  | 6 | 6 | other | wRVU |  |  |  |  |  |  | p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician or a $194 increase per physician increase in reimbursement for the week starting day 150...” |  |

*Why est_wrvu_phys_pct is the main estimate:* This percentage increase represents the main effect magnitude in the subgroup of physicians.

### Estimands without a number

- e_time_30: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_time_60: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_time_90: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_time_120: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_pajama_30: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_pajama_60: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_pajama_90: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_pajama_120: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_tosh_30: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_tosh_60: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_tosh_90: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_tosh_120: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_len_30: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_len_60: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_len_90: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_len_120: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_closed_30: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_closed_60: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_closed_90: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_closed_120: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_wrvu_30: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_wrvu_60: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_wrvu_90: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_wrvu_120: Estimated and graphed in Figure 2, but numerical text layer is missing from the PDF and it is not stated explicitly in the text.
- e_wrvu_app: The text states 'there were no gains in wRVUs for APPs' but reports no specific numerical effect estimate.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "interrupted_time_series" (p. 4 ✓) |
| experimental_design | "within_person" (p. 4 ✓) |
| unit_of_analysis | "other" [proposed: encounter] (p. 3 ✓) |
| data_source | ["private_admin_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | 10 |
| sample_size | 220 (p. 5 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The estimates are reported at the patient-encounter level using an interrupted time series design across 220 clinicians. The total number of patient encounters analyzed was 314,845." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Primary care encounters" |
| task_label | "summarizing_synthesis" (p. 3 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "co_present" (p. 4 ✓) |
| task_notes | "The task consists of the patient encounter and subsequent documentation and billing, with the AI tool specifically aiding in the drafting of the clinical note." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-period" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "Primary care clinicians (attending physicians and/or advanced practice providers (APPs))" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 138252 (p. 12 ✓) |
| arm_description | "Normal workflow without access to the AI scribe." (p. 4 ✓) |
| arm_notes | "Although the dataset contains 138,252 pre-period encounters, the number of individual clinicians in the study is 220." |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-period (AI Scribe)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Primary care clinicians (attending physicians and/or advanced practice providers (APPs))" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 176593 (p. 12 ✓) |
| arm_description | "Access to an ambient AI scribe (Abridge) integrated within the Epic EHR." (p. 4 ✓) |
| arm_notes | "Analyzed under an intent-to-treat framework based on the date they were provisioned access." |
| ai_model | "Abridge" (p. 4 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 51 result row(s) (19 reference-arm rows, 26 marked main). Quotes found: 127/128.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Note writing time | full sample |  | reference |  | 138252 | 4.39 | 3.78 |  |  |  | Table 1, col Pre, Post, row Note writing time (Mins) |
| T1 | T1 | C | Note writing time | full sample |  | supporting |  | 176593 | 3.83 | 3.45 |  |  |  | Table 1, col Pre, Post, row Note writing time (Mins) |
| T1 | C |  | Note writing time | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 0 | main | ✓ |  |  |  | 0.93 |  | * | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 0 | supporting |  |  |  |  | 34.52 |  |  | Table 2, col Predicted Change at Day 0, row Note writing time (mins) |
| T1 | C |  | Note writing time | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 150 | main | ✓ |  |  |  | 0.85 |  | * | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 150 | supporting |  |  |  |  | 68.08 |  |  | Table 2, col Predicted Change at Day 150, row Note writing time (mins) |
| T1 | C |  | Pajama time | full sample |  | reference |  | 138252 | 1.71 | 6.31 |  |  |  | Table 1, col Pre, Post, row Pajama time (Mins) |
| T1 | T1 | C | Pajama time | full sample |  | supporting |  | 176593 | 1.62 | 6.23 |  |  |  | Table 1, col Pre, Post, row Pajama time (Mins) |
| T1 | C |  | Pajama time | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 0 | main | ✓ |  |  |  | 0.96 |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 0 | supporting |  |  |  |  | 5.04 |  |  | Table 2, col Predicted Change at Day 0, row Pajama time (mins) |
| T1 | C |  | Pajama time | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 150 | main | ✓ |  |  |  | 0.82 |  | * | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 150 | supporting |  |  |  |  | 34.45 |  |  | Table 2, col Predicted Change at Day 150, row Pajama time (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample |  | reference |  | 138252 | 1.23 | 5.54 |  |  |  | Table 1, col Pre, Post, row Time Outside of Scheduled Hours (Mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample |  | supporting |  | 176593 | 1.19 | 5.79 |  |  |  | Table 1, col Pre, Post, row Time Outside of Scheduled Hours (Mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 0 | main | ✓ |  |  |  | 0.89 |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 0 | supporting |  |  |  |  | 12.65 |  |  | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 150 | main | ✓ |  |  |  | 0.87 |  | * | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 150 | supporting |  |  |  |  | 15.62 |  |  | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Note length | full sample |  | reference |  | 138252 | 8900 | 8050 |  |  |  | Table 1, col Pre, Post, row Note length (Characters) |
| T1 | T1 | C | Note length | full sample |  | supporting |  | 176593 | 9140 | 7480 |  |  |  | Table 1, col Pre, Post, row Note length (Characters) |
| T1 | C |  | Note length | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 0 | main | ✓ |  |  |  | 1.05 |  | * | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 0 | supporting |  |  |  |  | 0.08 |  |  | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) |
| T1 | C |  | Note length | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 150 | main | ✓ |  |  |  | 1.02 |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 150 | supporting |  |  |  |  | -0.05 |  |  | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) |
| T1 | C |  | Note closed <24h | full sample |  | reference |  | 138252 | 84.2 |  |  |  |  | Table 1, col Pre, Post, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample |  | supporting |  | 176593 | 84.3 |  |  |  |  | Table 1, col Pre, Post, row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 0 | main | ✓ |  |  |  | 1.31 |  | * | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 0 | supporting |  |  |  |  | -2.86 |  |  | Table 2, col Predicted Change at Day 0, row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 150 | main | ✓ |  |  |  | 0.93 |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 150 | supporting |  |  |  |  | 1.43 |  |  | Table 2, col Predicted Change at Day 150, row Note closed <24h |
| T1 | C |  | Total work Relative Value Units | full sample |  | reference |  | 138252 | 2.12 | 0.881 |  |  |  | Table 1, col Pre, Post, row Total work Relative Value Units |
| T1 | T1 | C | Total work Relative Value Units | full sample |  | supporting |  | 176593 | 2.16 | 0.856 |  |  |  | Table 1, col Pre, Post, row Total work Relative Value Units |
| T1 | C |  | Total work Relative Value Units | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 0 | main | ✓ |  |  |  | 1.02 |  | * | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 0 | supporting |  |  |  |  | 3.24 |  |  | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 150 | main | ✓ |  |  |  | 1.02 |  | * | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 150 | supporting |  |  |  |  | 4.4 |  |  | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | physician | day 150 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physician | day 150 | main | ✓ |  |  |  | 3 |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physician | day 150 | supporting |  |  |  |  | 6 |  |  | text |

### Checks: 1 failing, 64 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 4): "Patient encounters conducted by primary care clinicians, including clinical documentation, note closure, and billing act"
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[7].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[12].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[15].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[20].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[23].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[24].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[25].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[26].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[27].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[28].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[28].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[29].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[30].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[31].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[31].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[36].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[39].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[40].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[41].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[42].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[43].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[44].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[44].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[45].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[46].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[47].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[47].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[48].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[49].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[50].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[50].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `estimates[est_time_overall]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Pre, Post', 'row': 'Note writing time (Mins)', 'page': 12}
- **warn** `estimates[est_pajama_overall]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Pre, Post', 'row': 'Pajama time (Mins)', 'page': 12}
- **warn** `estimates[est_tosh_overall]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Pre, Post', 'row': 'Time Outside of Scheduled Hours (Mins)', 'page': 12}
- **warn** `estimates[est_len_overall]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Pre, Post', 'row': 'Note length (Characters)', 'page': 12}
- **warn** `estimates[est_closed_overall]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Pre, Post', 'row': 'Note closed <24h', 'page': 12}
- **warn** `estimates[est_wrvu_overall]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Pre, Post', 'row': 'Total work Relative Value Units', 'page': 12}
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Family Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Internal Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Obstetrics and Gynecology” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Pediatrics” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “APP” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “MD/DO” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “Pre (N=138252)” of Table 1 is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Post (N=176593)” of Table 1 is never cited although the panel is in use
- **warn** `estimands[e_time_overall]` no_main: 1 estimates, none marked main
- **warn** `estimands[e_pajama_overall]` no_main: 1 estimates, none marked main
- …
