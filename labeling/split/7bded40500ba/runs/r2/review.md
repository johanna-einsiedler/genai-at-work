# Split extraction, a trial — Longitudinal effects of ambient AI scribe use on documentation burden and financial productivity in primary care: A quasi-experimental study (7bded40500ba)

Four passes run 2026-11-17 05:42 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 69,636 input and 75,882 output tokens, about $1.05. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Primary care patient encounters | Clinicians conducting primary care patient encounters and writing clinical notes in the EHR over a 48-week period. | 220 clinicians (attending physicians and APPs) involved in 314,845 patient encounters | p. 4 ✓ “Primary care provider (PCP) encounters of clinicians provisioned AI scribe access, occurring between January 5, 2024, and October 31, 2025, were included.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-AI scribe period | Documentation without ambient AI scribe | 220 clinicians (encounters before AI scribe access) | 138252 | p. 12 ✓ “Pre (N=138252) Clinicians, Encounters” | p. 4 ✓ “We used an interrupted time series design to investigate the causal effect of AI scribe tool introduction on provider-patient encounter level outcomes over a 48-week period (24 weeks pre-implementation, 24 weeks post-implementation) centered on first date of a clinician’s AI scribe access.” |
| T1 | T1 |  |  | Post-AI scribe period | Provisioned access to an ambient AI scribe (Abridge Inc) integrated within the Epic EHR | 220 clinicians (encounters after AI scribe access) | 176593 | p. 12 ✓ “Post (N=176593) Clinicians, Encounters” | p. 4 ✓ “Primary care clinicians (attending physicians and/or advanced practice providers (APPs)) were provisioned access to an ambient AI scribe (Abridge Inc, New York) integrated within the Epic EHR” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Note writing time | mins | down | performance | duration | productivity_time | worker | estimate of active actions performed on the note including keystrokes, mouse clicks, and mouse movements with pre-determined timeouts | p. 4 ✓ “Note writing time was measured as an estimate of the active actions performed on the note including keystrokes, mouse clicks, and mouse movements (e.g., scrolling) with pre-determined timeouts when no activity is detected.” |
| O2 | Time Outside of Scheduled Hours | mins | down | performance | duration | productivity_time | worker | note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM | p. 4 ✓ “Other outcomes included: time outside of scheduled hours (i.e., note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM)” |
| O3 | Pajama time | mins | down | performance | duration | productivity_time | worker | time spent on note writing from 530PM to 7AM | p. 4 ✓ ““pajama time” (i.e., time spent on note writing from 530PM to 7AM)” |
| O4 | Note length | characters | neutral | performance | other | other | worker | number of characters associated with the finalized note | p. 4 ✓ “note length was number of characters associated with the finalized note” |
| O5 | Note closed <24h | share | up | performance | completion_share | productivity_time | worker | whether notes were signed within the first 24h after the scheduled encounter | p. 4 ✓ “notes signed within the first 24h after the scheduled encounter” |
| O6 | Total work Relative Value Units | wRVU | up | performance | other | other | worker | wRVUs associated with an encounter as reported in the final billing data | p. 4 ✓ “total work RVUs associated with an encounter as reported in the final billing data.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_overall | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E_O1_0 | T1 | T1 vs C | O1 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O1_30 | T1 | T1 vs C | O1 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O1_60 | T1 | T1 vs C | O1 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O1_90 | T1 | T1 vs C | O1 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O1_120 | T1 | T1 vs C | O1 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O1_150 | T1 | T1 vs C | O1 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O2_overall | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E_O2_0 | T1 | T1 vs C | O2 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O2_30 | T1 | T1 vs C | O2 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O2_60 | T1 | T1 vs C | O2 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O2_90 | T1 | T1 vs C | O2 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O2_120 | T1 | T1 vs C | O2 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O2_150 | T1 | T1 vs C | O2 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O3_overall | T1 | T1 vs C | O3 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E_O3_0 | T1 | T1 vs C | O3 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O3_30 | T1 | T1 vs C | O3 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O3_60 | T1 | T1 vs C | O3 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O3_90 | T1 | T1 vs C | O3 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O3_120 | T1 | T1 vs C | O3 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O3_150 | T1 | T1 vs C | O3 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O4_overall | T1 | T1 vs C | O4 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E_O4_0 | T1 | T1 vs C | O4 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O4_30 | T1 | T1 vs C | O4 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O4_60 | T1 | T1 vs C | O4 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O4_90 | T1 | T1 vs C | O4 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O4_120 | T1 | T1 vs C | O4 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O4_150 | T1 | T1 vs C | O4 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O5_overall | T1 | T1 vs C | O5 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E_O5_0 | T1 | T1 vs C | O5 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O5_30 | T1 | T1 vs C | O5 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O5_60 | T1 | T1 vs C | O5 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O5_90 | T1 | T1 vs C | O5 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O5_120 | T1 | T1 vs C | O5 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O5_150 | T1 | T1 vs C | O5 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O6_overall | T1 | T1 vs C | O6 | full sample |  | pre_vs_post |  | Table 1 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample. | p. 5 ✓ “Table 1 provides encounter-level pre- and post-AI scribe period summary statistics.” |
| E_O6_0 | T1 | T1 vs C | O6 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O6_30 | T1 | T1 vs C | O6 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 30. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O6_60 | T1 | T1 vs C | O6 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 60. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O6_90 | T1 | T1 vs C | O6 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 90. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O6_120 | T1 | T1 vs C | O6 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 120. | p. 15 ✓ “Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals” |
| E_O6_150 | T1 | T1 vs C | O6 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 150. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E_O6_APPs_post | T1 | T1 vs C | O6 | APPs | post-period | pre_vs_post |  |  | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for APPs, at post-period. | p. 7 ✓ “For example, there were no gains in wRVUs for APPs across the post-period. However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |
| E_O6_Phys_post | T1 | T1 vs C | O6 | physicians | post-period | pre_vs_post |  |  | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for physicians, at post-period. | p. 7 ✓ “For example, there were no gains in wRVUs for APPs across the post-period. However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |
| E_O6_Phys_150 | T1 | T1 vs C | O6 | physicians | Day 150 | pre_vs_post |  |  | In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for physicians, at Day 150. | p. 7 ✓ “For example, there were no gains in wRVUs for APPs across the post-period. However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |

## b. The exhibits as printed

### Table 1 (p. 12) — Table 1. Summary of clinicians, encounters and outcomes

Cells found on the page: 26/26 (table_cells).

**Panel Clinician specialty**

**Clinician specialty**
|  | Pre (N=138252) Clinicians, Encounters | Post (N=176593) Clinicians, Encounters |
|---|---|---|
| Family Medicine | 109, 73359 | 112, 96017 |
| Internal Medicine | 72, 57576 | 75, 72428 |
| Obstetrics and Gynecology | 22, 298 | 21, 328 |
| Pediatrics | 6, 7019 | 6, 7820 |

**Panel Clinician credentials**

**Clinician credentials**
|  | Pre (N=138252) Clinicians, Encounters | Post (N=176593) Clinicians, Encounters |
|---|---|---|
| APP | 86, 31618 | 90, 42459 |
| MD/DO | 123, 106634 | 124, 134134 |
| Abridge Scribe Usage (%) | NA | 66.7% |

**Panel Outcomes**

**Outcomes**
|  | Pre (N=138252) Mean (SD) | Post (N=176593) Mean (SD) |
|---|---|---|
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

*Notes:* *Indicates significant IRRs

### Figure 1 (p. 14) — Figure 1. Consort diagram (within inclusion and exclusion criteria)

Image content and numbers are absent from the document's raw text layer.

### Figure 2 (p. 15) — Figure 2. IRRs over in the post AI scribe period from day zero to day 168 (i.e., 24 weeks, post-period) for each of the considered outcomes. Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals

Image content and numeric annotations are absent from the document's raw text layer.

### Numbers stated in the text

- p. 4 ✓ “We used an interrupted time series design to investigate the causal effect of AI scribe tool introduction on provider-patient encounter level outcomes over a 48-week period (24 weeks pre-implementation, 24 weeks post-implementation) centered on first date of a clinician’s AI scribe access.” — Study design and timeframe for evaluating AI scribe.
- p. 5 ✓ “220 clinicians (56% physicians) who worked in 36 clinics were included (Mean age=43.7, 70.9% females).” — Demographic and professional characteristics of the clinician sample.
- p. 5 ✓ “These clinicians were involved in 314,845 patient encounters during the 48-week time-period centered around their first date of AI scribe access (see Figure 1 for CONSORT).” — Total number of patient encounters included in the study.
- p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)], average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)] and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower, compared to the pre-period.” — Unadjusted differences in documentation time metrics pre- and post-implementation.
- p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96]), which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” — Percentage decrease and IRR for note writing time at day 0 and day 150.
- p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28]) and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” — Predicted absolute minutes saved per week on note writing at day 0 and day 150.
- p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14]); however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” — Changes and IRRs for pajama time at day 0 and day 150.
- p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” — Predicted absolute minutes saved per week on pajama time at day 150.
- p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05]); however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” — Changes and IRRs for Time Outside of Scheduled Hours (TOSH) at day 0 and day 150.
- p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” — Predicted absolute minutes saved per week on TOSH at day 150.
- p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero; this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” — Initial increase and predicted character count rise for note length at day 0.
- p. 6 ✓ “However, this change slowly attenuated across the post-period, with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” — Attenuation of note length changes by day 150.
- p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” — Initial increase in the rate of note closures within 24 hours at day 0.
- p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” — Predicted absolute increase in note closures within 24 hours per week at day 0.
- p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” — Normalization of note closures within 24 hours by day 150.
- p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” — Increase and IRR for work Relative Value Units (wRVU) at day 150.
- p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” — Predicted absolute increase in wRVUs per week at day 150.
- p. 7 ✓ “Using a longitudinal, quasi-experimental study, we found that the use of an AI scribe decreased note writing time by 15% (>60 minutes per week of predicted time savings) and pajama time by 18% (>30 minutes per week) by day 150.” — Summary of primary findings for note writing and pajama time savings at day 150.
- p. 7 ✓ “The gain on the clinician productivity was marginal (2% increase per week) by day 150.” — Summary of productivity gains at day 150.
- p. 7 ✓ “At day zero, there was a predicted time savings of approximately half-hour per week, and by day 150, the savings were over an hour per week.” — Summary of documentation time savings comparing day 0 to day 150.
- p. 7 ✓ “Although the post-period RVUs were minimal (2% or a predicted 4.4 additional RVUs per week) by day 150, there were considerable differences between physicians and APPs (Supplement, Section E).” — Discussion of modest overall RVU gains at day 150 and differences between role types.
- p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” — Specific RVU productivity increase observed for physicians at day 150.
- p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician or a $194 increase per physician increase in reimbursement for the week starting day 150, using the 2025 Medicare Physician Fee schedule.” — Predicted financial value of the weekly RVU increase per physician at day 150.
- p. 7 ✓ “We found that the early post-AI scribe period (first 30 days) was associated with ~31% higher note closures within the first 24 hours.” — Increase in the timeliness of note closure during the early post-implementation phase.

## c. The estimates mapped to the estimands

### E_O1_overall — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_overall | main | Table 1, panel Outcomes, row Note writing time (Mins) | Unadjusted means | 138252 | 4.39 | 3.78 | 176593 | 3.83 | 3.45 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Note writing time (Mins) \| 4.39 (3.78) \| 3.83 (3.45)” | p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)]... were marginally lower, compared to the pre-period.” |

*Why est_O1_overall is the main estimate:* Only estimate of the unadjusted overall pre-post difference.

### E_O1_0 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_0_irr | main | Table 2, col IRR at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio |  |  | [0.88, 0.98] |  | * |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96])...” |
| est_O1_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 34.52 | 34.52 | other | mins |  | [10.64, 59.28] |  |  |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28]).” |

*Why est_O1_0_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O1_30 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 30.

*No estimate mapped.*

### E_O1_60 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 60.

*No estimate mapped.*

### E_O1_90 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 90.

*No estimate mapped.*

### E_O1_120 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 120.

*No estimate mapped.*

### E_O1_150 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note writing time, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_150_irr | main | Table 2, col IRR at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.85 | 0.85 | ratio |  |  | [0.82, 0.87] |  | * |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “...which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” |
| est_O1_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 68.08 | 68.08 | other | mins |  | [50.08, 87.6] |  |  |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “...and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” |

*Why est_O1_150_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O2_overall — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_overall | main | Table 1, panel Outcomes, row Time Outside of Scheduled Hours (Mins) | Unadjusted means | 138252 | 1.23 | 5.54 | 176593 | 1.19 | 5.79 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Time Outside of Scheduled Hours (Mins) \| 1.23 (5.54) \| 1.19 (5.79)” | p. 5 ✓ “...average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)]...” |

*Why est_O2_overall is the main estimate:* Only estimate of the unadjusted overall pre-post difference.

### E_O2_0 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_0_irr | main | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.89 | 0.89 | ratio |  |  | [0.73, 1.05] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05])...” |
| est_O2_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 12.65 | 12.65 | other | mins |  | [-15.11, 43.47] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” |  |

*Why est_O2_0_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O2_30 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 30.

*No estimate mapped.*

### E_O2_60 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 60.

*No estimate mapped.*

### E_O2_90 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 90.

*No estimate mapped.*

### E_O2_120 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 120.

*No estimate mapped.*

### E_O2_150 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Time Outside of Scheduled Hours, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_150_irr | main | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.87 | 0.87 | ratio |  |  | [0.77, 0.99] |  | * |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “...however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” |
| est_O2_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 15.62 | 15.62 | other | mins |  | [-6.49, 39.11] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” |

*Why est_O2_150_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O3_overall — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_overall | main | Table 1, panel Outcomes, row Pajama time (Mins) | Unadjusted means | 138252 | 1.71 | 6.31 | 176593 | 1.62 | 6.23 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Pajama time (Mins) \| 1.71 (6.31) \| 1.62 (6.23)” | p. 5 ✓ “...and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower...” |

*Why est_O3_overall is the main estimate:* Only estimate of the unadjusted overall pre-post difference.

### E_O3_0 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_0_irr | main | Table 2, col IRR at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.96 | 0.96 | ratio |  |  | [0.81, 1.14] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14]);” |
| est_O3_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 5.04 | 5.04 | other | mins |  | [-24.71, 40.33] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” |  |

*Why est_O3_0_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O3_30 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 30.

*No estimate mapped.*

### E_O3_60 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 60.

*No estimate mapped.*

### E_O3_90 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 90.

*No estimate mapped.*

### E_O3_120 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 120.

*No estimate mapped.*

### E_O3_150 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Pajama time, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_150_irr | main | Table 2, col IRR at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.82 | 0.82 | ratio |  |  | [0.73, 0.91] |  | * |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “...however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” |
| est_O3_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 34.45 | 34.45 | other | mins |  | [6.01, 65.21] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” |

*Why est_O3_150_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O4_overall — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_overall | main | Table 1, panel Outcomes, row Note length (Characters) | Unadjusted means | 138252 | 8900 | 8050 | 176593 | 9140 | 7480 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Note length (Characters) \| 8900 (8050) \| 9140 (7480)” |  |

*Why est_O4_overall is the main estimate:* Only estimate of the unadjusted overall pre-post difference.

### E_O4_0 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_0_irr | main | Table 2, col IRR at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.05 | 1.05 | ratio |  |  | [1.0, 1.1] |  | * |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero;” |
| est_O4_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.08 | 0.08 | other | 1000 characters |  | [-4.16, 4.51] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “...this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” |

*Why est_O4_0_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O4_30 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 30.

*No estimate mapped.*

### E_O4_60 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 60.

*No estimate mapped.*

### E_O4_90 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 90.

*No estimate mapped.*

### E_O4_120 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 120.

*No estimate mapped.*

### E_O4_150 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note length, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_150_irr | main | Table 2, col IRR at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [0.99, 1.05] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “However, this change slowly attenuated across the post-period, with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” |
| est_O4_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | -0.05 | -0.05 | other | 1000 characters |  | [-4.36, 4.19] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” |  |

*Why est_O4_150_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O5_overall — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O5_overall | main | Table 1, panel Outcomes, row Note closed <24h | Unadjusted means | 138252 | 84.2 |  | 176593 | 84.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Note closed <24h \| 116423 (84.2%) \| 148911 (84.3%)” |  |

*Why est_O5_overall is the main estimate:* Only estimate of the unadjusted overall pre-post difference.

### E_O5_0 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O5_0_irr | main | Table 2, col IRR at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.31 | 1.31 | ratio |  |  | [1.53, 1.13] |  | * |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” |
| est_O5_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | -2.86 | -2.86 | other | notes |  | [-12.14, 5.0] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” |

*Why est_O5_0_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O5_30 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 30.

*No estimate mapped.*

### E_O5_60 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 60.

*No estimate mapped.*

### E_O5_90 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 90.

*No estimate mapped.*

### E_O5_120 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 120.

*No estimate mapped.*

### E_O5_150 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Note closed <24h, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O5_150_irr | main | Table 2, col IRR at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 0.93 | 0.93 | ratio |  |  | [1.02, 0.84] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” |
| est_O5_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.43 | 1.43 | other | notes |  | [-8.57, 10.73] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” |  |

*Why est_O5_150_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O6_overall — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_overall | main | Table 1, panel Outcomes, row Total work Relative Value Units | Unadjusted means | 138252 | 2.12 | 0.881 | 176593 | 2.16 | 0.856 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Total work Relative Value Units \| 2.12 (0.881) \| 2.16 (0.856)” |  |

*Why est_O6_overall is the main estimate:* Only estimate of the unadjusted overall pre-post difference.

### E_O6_0 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_0_irr | main | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [1.0, 1.04] |  | * |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” |  |
| est_O6_0_pred | supporting | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 3.24 | 3.24 | other | wRVUs |  | [-46.98, 52.72] |  |  |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” |  |

*Why est_O6_0_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O6_30 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 30.

*No estimate mapped.*

### E_O6_60 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 60.

*No estimate mapped.*

### E_O6_90 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 90.

*No estimate mapped.*

### E_O6_120 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 120.

*No estimate mapped.*

### E_O6_150 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for full sample, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_150_irr | main | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 1.02 | 1.02 | ratio |  |  | [1.01, 1.03] |  | * |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” | p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” |
| est_O6_150_pred | supporting | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  | 4.4 | 4.4 | other | wRVUs |  | [-44.52, 52.71] |  |  |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” | p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” |

*Why est_O6_150_irr is the main estimate:* IRR represents the direct effect size estimated from the interrupted time series model.

### E_O6_APPs_post — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for APPs, at post-period.

*No estimate mapped.*

### E_O6_Phys_post — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for physicians, at post-period.

*No estimate mapped.*

### E_O6_Phys_150 — In Primary care patient encounters, Post-AI scribe period versus Pre-AI scribe period on Total work Relative Value Units, for physicians, at Day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_Phys_150_pct | main | text | Stratified Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  |  | 3 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |  |
| est_O6_Phys_150_pred | supporting | text | Stratified Bayesian non-linear interrupted time series model |  |  |  |  |  |  |  |  | 6 | other | wRVUs |  |  |  |  |  |  | p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician... for the week starting day 150...” |  |

*Why est_O6_Phys_150_pct is the main estimate:* Primary relative effect size presented for the physician subgroup at Day 150.

### Estimands without a number

- E_O1_30: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O1_60: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O1_90: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O1_120: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O2_30: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O2_60: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O2_90: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O2_120: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O3_30: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O3_60: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O3_90: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O3_120: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O4_30: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O4_60: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O4_90: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O4_120: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O5_30: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O5_60: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O5_90: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O5_120: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O6_30: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O6_60: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O6_90: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O6_120: Figure 2 plots the IRRs over time including these days, but does not print numeric labels for them in the provided text layer.
- E_O6_APPs_post: The text states 'there were no gains in wRVUs for APPs' without providing a specific numeric estimate.
- E_O6_Phys_post: The text mentions a marginal increase over the post-period but only provides numeric estimates specifically for the Day 150 horizon.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "interrupted_time_series" (p. 4 ✓) |
| experimental_design | "within_person" (p. 4 ✓) |
| unit_of_analysis | "other" [proposed: encounter] (p. 4 ✓) |
| data_source | ["private_admin_data"] (p. 4 ✓) |
| period_start_year | 2024 (p. 4 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 4 ✓) |
| period_end_month | 10 |
| sample_size | 220 (p. 5 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "not_stated" (p. 12 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Primary care patient encounters" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "co_present" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Pre-AI scribe period" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "Primary care clinicians (attending physicians and/or advanced practice providers (APPs))" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 138252 (p. 12 ✓) |
| arm_description | "Documentation without ambient AI scribe" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-AI scribe period" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Primary care clinicians (attending physicians and/or advanced practice providers (APPs))" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 176593 (p. 12 ✓) |
| arm_description | "Provisioned access to an ambient AI scribe (Abridge Inc) integrated within the Epic EHR" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ambient AI scribe (Abridge Inc) integrated within the Epic EHR" (p. 4 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 51 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 126/126.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Note writing time | full sample |  | reference | ✓ | 138252 | 4.39 | 3.78 |  |  |  | Table 1, panel Outcomes, row Note writing time (Mins) |
| T1 | T1 | C | Note writing time | full sample |  | main | ✓ | 176593 | 3.83 | 3.45 |  |  |  | Table 1, panel Outcomes, row Note writing time (Mins) |
| T1 | C |  | Note writing time | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 0 | main | ✓ |  |  |  | 0.93 |  | * | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 0 | supporting |  |  |  |  | 34.52 |  |  | Table 2, col Predicted Change at Day 0, row Note writing time (mins) |
| T1 | C |  | Note writing time | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 150 | main | ✓ |  |  |  | 0.85 |  | * | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 150 | supporting |  |  |  |  | 68.08 |  |  | Table 2, col Predicted Change at Day 150, row Note writing time (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample |  | reference | ✓ | 138252 | 1.23 | 5.54 |  |  |  | Table 1, panel Outcomes, row Time Outside of Scheduled Hours (Mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample |  | main | ✓ | 176593 | 1.19 | 5.79 |  |  |  | Table 1, panel Outcomes, row Time Outside of Scheduled Hours (Mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 0 | main | ✓ |  |  |  | 0.89 |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 0 | supporting |  |  |  |  | 12.65 |  |  | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 150 | main | ✓ |  |  |  | 0.87 |  | * | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 150 | supporting |  |  |  |  | 15.62 |  |  | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Pajama time | full sample |  | reference | ✓ | 138252 | 1.71 | 6.31 |  |  |  | Table 1, panel Outcomes, row Pajama time (Mins) |
| T1 | T1 | C | Pajama time | full sample |  | main | ✓ | 176593 | 1.62 | 6.23 |  |  |  | Table 1, panel Outcomes, row Pajama time (Mins) |
| T1 | C |  | Pajama time | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 0 | main | ✓ |  |  |  | 0.96 |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 0 | supporting |  |  |  |  | 5.04 |  |  | Table 2, col Predicted Change at Day 0, row Pajama time (mins) |
| T1 | C |  | Pajama time | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 150 | main | ✓ |  |  |  | 0.82 |  | * | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 150 | supporting |  |  |  |  | 34.45 |  |  | Table 2, col Predicted Change at Day 150, row Pajama time (mins) |
| T1 | C |  | Note length | full sample |  | reference | ✓ | 138252 | 8900 | 8050 |  |  |  | Table 1, panel Outcomes, row Note length (Characters) |
| T1 | T1 | C | Note length | full sample |  | main | ✓ | 176593 | 9140 | 7480 |  |  |  | Table 1, panel Outcomes, row Note length (Characters) |
| T1 | C |  | Note length | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 0 | main | ✓ |  |  |  | 1.05 |  | * | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 0 | supporting |  |  |  |  | 0.08 |  |  | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) |
| T1 | C |  | Note length | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 150 | main | ✓ |  |  |  | 1.02 |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 150 | supporting |  |  |  |  | -0.05 |  |  | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) |
| T1 | C |  | Note closed <24h | full sample |  | reference | ✓ | 138252 | 84.2 |  |  |  |  | Table 1, panel Outcomes, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample |  | main | ✓ | 176593 | 84.3 |  |  |  |  | Table 1, panel Outcomes, row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 0 | main | ✓ |  |  |  | 1.31 |  | * | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 0 | supporting |  |  |  |  | -2.86 |  |  | Table 2, col Predicted Change at Day 0, row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 150 | main | ✓ |  |  |  | 0.93 |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 150 | supporting |  |  |  |  | 1.43 |  |  | Table 2, col Predicted Change at Day 150, row Note closed <24h |
| T1 | C |  | Total work Relative Value Units | full sample |  | reference | ✓ | 138252 | 2.12 | 0.881 |  |  |  | Table 1, panel Outcomes, row Total work Relative Value Units |
| T1 | T1 | C | Total work Relative Value Units | full sample |  | main | ✓ | 176593 | 2.16 | 0.856 |  |  |  | Table 1, panel Outcomes, row Total work Relative Value Units |
| T1 | C |  | Total work Relative Value Units | full sample | Day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 0 | main | ✓ |  |  |  | 1.02 |  | * | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 0 | supporting |  |  |  |  | 3.24 |  |  | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | full sample | Day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 150 | main | ✓ |  |  |  | 1.02 |  | * | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 150 | supporting |  |  |  |  | 4.4 |  |  | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | physicians | Day 150 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physicians | Day 150 | main | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physicians | Day 150 | supporting |  |  |  |  |  |  |  | text |

### Checks: 4 failing, 14 warnings

- **fail** `tasks[0].results[35]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[0].results[35]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[0].results[38]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[0].results[38]` effect_outside_ci: effect_value lies outside its interval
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
- **warn** `exhibits[Table 1].panels[2].header[1]` exhibit_column_unreferenced: column “Pre (N=138252) Mean (SD)” of Table 1 Outcomes is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[2].header[2]` exhibit_column_unreferenced: column “Post (N=176593) Mean (SD)” of Table 1 Outcomes is never cited although the panel is in use
