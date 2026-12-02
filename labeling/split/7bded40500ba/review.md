# Split extraction, a trial — Longitudinal effects of ambient AI scribe use on documentation burden and financial productivity in primary care: A quasi-experimental study (7bded40500ba)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 64,351 input and 69,114 output tokens, about $0.96. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Primary care encounters | Primary care clinicians conducted outpatient encounters, documented clinical notes in the electronic health record, and generated billing wRVUs over a 48-week period. | Primary care attending physicians and advanced practice providers (APPs) at a midwestern healthcare system. | p. 4 ✓ “Primary care provider (PCP) encounters of clinicians provisioned AI scribe access, occurring between January 5, 2024, and October 31, 2025, were included.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-period | Standard clinical documentation in the electronic health record without the ambient AI scribe. | Primary care clinicians during the 24 weeks prior to receiving AI scribe access. | 138252 | p. 12 ✓ “Pre (N=138252)” | p. 4 ✓ “24 weeks pre-implementation... centered on first date of a clinician’s AI scribe access.” |
| T1 | T1 |  |  | Post-period | Access to an ambient AI scribe integrated within the Epic EHR, which generates a draft clinical note from the patient-clinician conversation. | Primary care clinicians during the 24 weeks after their first date of AI scribe access. | 176593 | p. 12 ✓ “Post (N=176593)” | p. 4 ✓ “Primary care clinicians... were provisioned access to an ambient AI scribe (Abridge Inc, New York) integrated within the Epic EHR” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Note writing time | minutes | down | performance | duration | productivity_time | worker | Active actions on the note (keystrokes, mouse clicks, scrolling) with pre-determined timeouts. | p. 4 ✓ “Note writing time was measured as an estimate of the active actions performed on the note including keystrokes, mouse clicks, and mouse movements” |
| O2 | Pajama time | minutes | down | performance | duration | productivity_time | worker | Time spent on note writing between 5:30 PM and 7:00 AM. | p. 4 ✓ ““pajama time” (i.e., time spent on note writing from 530PM to 7AM);” |
| O3 | Time Outside of Scheduled Hours | minutes | down | performance | duration | productivity_time | worker | Time spent note writing outside scheduled clinic hours but during a normal workday (7:30 AM to 5:00 PM). | p. 4 ✓ “time outside of scheduled hours (i.e., note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM);” |
| O4 | Note length | characters | neutral | performance | other | other | output | Number of characters in the finalized clinical note. | p. 4 ✓ “note length was number of characters associated with the finalized note;” |
| O5 | Note closed <24h | share | up | performance | completion_share | productivity_time | worker | Indicator of whether the clinical note was signed within the first 24 hours after the encounter. | p. 4 ✓ “notes signed within the first 24h after the scheduled encounter;” |
| O6 | Total work Relative Value Units | wRVU | up | performance | other | productivity_time | worker | Work RVUs associated with the encounter from final billing data. | p. 4 ✓ “total work RVUs associated with an encounter as reported in the final billing data.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_O1_Day_0 | T1 | T1 vs C | O1 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 0 | p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time” |
| E_O1_Day_30 | T1 | T1 vs C | O1 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 30 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O1_Day_60 | T1 | T1 vs C | O1 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 60 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O1_Day_90 | T1 | T1 vs C | O1 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 90 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O1_Day_120 | T1 | T1 vs C | O1 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 120 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O1_Day_150 | T1 | T1 vs C | O1 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 150 | p. 6 ✓ “continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” |
| E_O1_overall | T1 | T1 vs C | O1 | full sample | overall post-period | pre_vs_post |  | Table 1 | In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at overall post-period | p. 5 ✓ “average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)]” |
| E_O2_Day_0 | T1 | T1 vs C | O2 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 0 | p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero” |
| E_O2_Day_30 | T1 | T1 vs C | O2 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 30 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O2_Day_60 | T1 | T1 vs C | O2 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 60 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O2_Day_90 | T1 | T1 vs C | O2 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 90 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O2_Day_120 | T1 | T1 vs C | O2 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 120 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O2_Day_150 | T1 | T1 vs C | O2 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 150 | p. 6 ✓ “at day 150 we found evidence of a 18% decrease in pajama time” |
| E_O2_overall | T1 | T1 vs C | O2 | full sample | overall post-period | pre_vs_post |  | Table 1 | In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at overall post-period | p. 5 ✓ “and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower, compared to the pre-period.” |
| E_O3_Day_0 | T1 | T1 vs C | O3 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 0 | p. 6 ✓ “There was no evidence of a change in TOSH at day zero” |
| E_O3_Day_30 | T1 | T1 vs C | O3 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 30 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O3_Day_60 | T1 | T1 vs C | O3 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 60 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O3_Day_90 | T1 | T1 vs C | O3 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 90 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O3_Day_120 | T1 | T1 vs C | O3 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 120 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O3_Day_150 | T1 | T1 vs C | O3 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 150 | p. 6 ✓ “at day 150 we found evidence of a 13% decrease in TOSH” |
| E_O3_overall | T1 | T1 vs C | O3 | full sample | overall post-period | pre_vs_post |  | Table 1 | In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at overall post-period | p. 5 ✓ “average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)]” |
| E_O4_Day_0 | T1 | T1 vs C | O4 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 0 | p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero;” |
| E_O4_Day_30 | T1 | T1 vs C | O4 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 30 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O4_Day_60 | T1 | T1 vs C | O4 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 60 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O4_Day_90 | T1 | T1 vs C | O4 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 90 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O4_Day_120 | T1 | T1 vs C | O4 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 120 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O4_Day_150 | T1 | T1 vs C | O4 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 150 | p. 6 ✓ “no evidence of note length differences compared to the pre-period by day 150” |
| E_O4_overall | T1 | T1 vs C | O4 | full sample | overall post-period | pre_vs_post |  | Table 1 | In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at overall post-period | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)]” |
| E_O5_Day_0 | T1 | T1 vs C | O5 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 0 | p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher” |
| E_O5_Day_30 | T1 | T1 vs C | O5 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 30 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O5_Day_60 | T1 | T1 vs C | O5 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 60 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O5_Day_90 | T1 | T1 vs C | O5 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 90 | p. 7 ✓ “After day 90, there was no evidence for note closure within 24h compared to the pre-period” |
| E_O5_Day_120 | T1 | T1 vs C | O5 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 120 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O5_Day_150 | T1 | T1 vs C | O5 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 150 | p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period” |
| E_O5_overall | T1 | T1 vs C | O5 | full sample | overall post-period | pre_vs_post |  | Table 1 | In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at overall post-period | p. 6 ✓ “percentage of notes closed within the first 24 hours [84.2% vs. 84.3%]” |
| E_O6_Day_0 | T1 | T1 vs C | O6 | full sample | Day 0 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 0 | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150” |
| E_O6_Day_30 | T1 | T1 vs C | O6 | full sample | Day 30 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 30 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O6_Day_60 | T1 | T1 vs C | O6 | full sample | Day 60 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 60 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O6_Day_90 | T1 | T1 vs C | O6 | full sample | Day 90 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 90 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O6_Day_120 | T1 | T1 vs C | O6 | full sample | Day 120 | pre_vs_post |  | Figure 2 | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 120 | p. 6 ✓ “Figure 2 illustrates the post-AI scribe initiation IRRs for each outcome over time with 95% CIs;” |
| E_O6_Day_150 | T1 | T1 vs C | O6 | full sample | Day 150 | pre_vs_post |  | Table 2, Figure 2 | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 150 | p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150” |
| E_O6_overall | T1 | T1 vs C | O6 | full sample | overall post-period | pre_vs_post |  | Table 1 | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at overall post-period | p. 6 ✓ “and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” |
| E_O6_physicians | T1 | T1 vs C | O6 | physicians | Day 150 | pre_vs_post |  |  | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for physicians, at Day 150 | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |
| E_O6_APPs | T1 | T1 vs C | O6 | APPs | overall post-period | pre_vs_post |  |  | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for APPs, at overall post-period | p. 7 ✓ “For example, there were no gains in wRVUs for APPs across the post-period.” |
| E_O6_interaction | T1 | T1 vs C | O6 | physicians vs APPs | overall post-period | interaction |  |  | In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for physicians vs APPs, at overall post-period | p. 7 ✓ “there were considerable differences between physicians and APPs” |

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

### E_O1_Day_0 — In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_Day_0_IRR | main | Table 2, col IRR at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  | 4.39 |  |  |  |  |  | 0.93* | 0.93 | ratio | ratio |  | [0.88, 0.98] |  | * |  |  | p. 13 ✓ “0.93, (0.88, 0.98)*” | p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96])” |
| est_O1_Day_0_Pred | supporting | Table 2, col Predicted Change at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  | 4.39 |  |  |  |  |  | 34.52 | 34.52 | other | mins |  | [10.64, 59.28] |  |  |  |  | p. 13 ✓ “34.52, (10.64, 59.28)” | p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28])” |

*Why est_O1_Day_0_IRR is the main estimate:* The text leads with the IRR as the primary relative effect size before translating it.

### E_O1_Day_30 — In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 30

*No estimate mapped.*

### E_O1_Day_60 — In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 60

*No estimate mapped.*

### E_O1_Day_90 — In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 90

*No estimate mapped.*

### E_O1_Day_120 — In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 120

*No estimate mapped.*

### E_O1_Day_150 — In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at Day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_Day_150_IRR | main | Table 2, col IRR at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  | 4.39 |  |  |  |  |  | 0.85* | 0.85 | ratio | ratio |  | [0.82, 0.87] |  | * |  |  | p. 13 ✓ “0.85, (0.82, 0.87)*” | p. 6 ✓ “continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150” |
| est_O1_Day_150_Pred | supporting | Table 2, col Predicted Change at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model |  | 4.39 |  |  |  |  |  | 68.08 | 68.08 | other | mins |  | [50.08, 87.6] |  |  |  |  | p. 13 ✓ “68.08, (50.08, 87.6)” | p. 6 ✓ “and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6])” |

*Why est_O1_Day_150_IRR is the main estimate:* The text leads with the IRR as the primary relative effect size before translating it.

### E_O1_overall — In Primary care encounters, Post-period versus Pre-period on Note writing time, for full sample, at overall post-period

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O1_overall | main | Table 1, panel Outcomes, col Pre (N=138252), row Note writing time (Mins) | Descriptive unadjusted means | 138252 | 4.39 | 3.78 | 176593 | 3.83 | 3.45 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✗ “4.39 (3.78)” | p. 5 ✓ “average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)]” |

*Why est_O1_overall is the main estimate:* Unadjusted descriptive statistic for the overall post-period.

### E_O2_Day_0 — In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_Day_0_IRR | main | Table 2, col IRR at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  | 1.71 |  |  |  |  |  | 0.96 | 0.96 | ratio | ratio |  | [0.81, 1.14] |  |  |  |  | p. 13 ✓ “0.96, (0.81, 1.14)” | p. 6 ✓ “no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14])” |
| est_O2_Day_0_Pred | supporting | Table 2, col Predicted Change at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  | 1.71 |  |  |  |  |  | 5.04 | 5.04 | other | mins |  | [-24.71, 40.33] |  |  |  |  | p. 13 ✓ “5.04, (-24.71, 40.33)” |  |

*Why est_O2_Day_0_IRR is the main estimate:* The primary relative effect specification reported.

### E_O2_Day_30 — In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 30

*No estimate mapped.*

### E_O2_Day_60 — In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 60

*No estimate mapped.*

### E_O2_Day_90 — In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 90

*No estimate mapped.*

### E_O2_Day_120 — In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 120

*No estimate mapped.*

### E_O2_Day_150 — In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at Day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_Day_150_IRR | main | Table 2, col IRR at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  | 1.71 |  |  |  |  |  | 0.82* | 0.82 | ratio | ratio |  | [0.73, 0.91] |  | * |  |  | p. 13 ✓ “0.82, (0.73, 0.91)*” | p. 6 ✓ “at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91])” |
| est_O2_Day_150_Pred | supporting | Table 2, col Predicted Change at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model |  | 1.71 |  |  |  |  |  | 34.45 | 34.45 | other | mins |  | [6.01, 65.21] |  |  |  |  | p. 13 ✓ “34.45, (6.01, 65.21)” | p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21])” |

*Why est_O2_Day_150_IRR is the main estimate:* The primary relative effect specification reported.

### E_O2_overall — In Primary care encounters, Post-period versus Pre-period on Pajama time, for full sample, at overall post-period

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O2_overall | main | Table 1, panel Outcomes, col Pre (N=138252), row Pajama time (Mins) | Descriptive unadjusted means | 138252 | 1.71 | 6.31 | 176593 | 1.62 | 6.23 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✗ “1.71 (6.31)” | p. 5 ✓ “pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)]” |

*Why est_O2_overall is the main estimate:* Unadjusted descriptive statistic for the overall post-period.

### E_O3_Day_0 — In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_Day_0_IRR | main | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  | 1.23 |  |  |  |  |  | 0.89 | 0.89 | ratio | ratio |  | [0.73, 1.05] |  |  |  |  | p. 13 ✓ “0.89, (0.73, 1.05)” | p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05])” |
| est_O3_Day_0_Pred | supporting | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  | 1.23 |  |  |  |  |  | 12.65 | 12.65 | other | mins |  | [-15.11, 43.47] |  |  |  |  | p. 13 ✓ “12.65, (-15.11, 43.47)” |  |

*Why est_O3_Day_0_IRR is the main estimate:* The primary relative effect specification reported.

### E_O3_Day_30 — In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 30

*No estimate mapped.*

### E_O3_Day_60 — In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 60

*No estimate mapped.*

### E_O3_Day_90 — In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 90

*No estimate mapped.*

### E_O3_Day_120 — In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 120

*No estimate mapped.*

### E_O3_Day_150 — In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at Day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_Day_150_IRR | main | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  | 1.23 |  |  |  |  |  | 0.87* | 0.87 | ratio | ratio |  | [0.77, 0.99] |  | * |  |  | p. 13 ✓ “0.87, (0.77, 0.99)*” | p. 6 ✓ “at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99])” |
| est_O3_Day_150_Pred | supporting | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model |  | 1.23 |  |  |  |  |  | 15.62 | 15.62 | other | mins |  | [-6.49, 39.11] |  |  |  |  | p. 13 ✓ “15.62, (-6.49, 39.11)” | p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11])” |

*Why est_O3_Day_150_IRR is the main estimate:* The primary relative effect specification reported.

### E_O3_overall — In Primary care encounters, Post-period versus Pre-period on Time Outside of Scheduled Hours, for full sample, at overall post-period

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O3_overall | main | Table 1, panel Outcomes, col Pre (N=138252), row Time Outside of Scheduled Hours (Mins) | Descriptive unadjusted means | 138252 | 1.23 | 5.54 | 176593 | 1.19 | 5.79 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✗ “1.23 (5.54)” | p. 5 ✓ “average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)]” |

*Why est_O3_overall is the main estimate:* Unadjusted descriptive statistic for the overall post-period.

### E_O4_Day_0 — In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_Day_0_IRR | main | Table 2, col IRR at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model. IRR and Predicted Change are per 1000 characters, while mean_ref is in single characters. |  | 8900 |  |  |  |  |  | 1.05* | 1.05 | ratio | ratio |  | [1.0, 1.1] |  | * |  |  | p. 13 ✗ “1.05, (1.0, 1.1)*” | p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero” |
| est_O4_Day_0_Pred | supporting | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model. IRR and Predicted Change are per 1000 characters, while mean_ref is in single characters. |  | 8900 |  |  |  |  |  | 0.08 | 0.08 | other | 1000 characters |  | [-4.16, 4.51] |  |  |  |  | p. 13 ✓ “0.08, (-4.16, 4.51)” | p. 6 ✓ “this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters)” |

*Why est_O4_Day_0_IRR is the main estimate:* The primary relative effect specification reported.

### E_O4_Day_30 — In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 30

*No estimate mapped.*

### E_O4_Day_60 — In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 60

*No estimate mapped.*

### E_O4_Day_90 — In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 90

*No estimate mapped.*

### E_O4_Day_120 — In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 120

*No estimate mapped.*

### E_O4_Day_150 — In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at Day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_Day_150_IRR | main | Table 2, col IRR at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model. IRR and Predicted Change are per 1000 characters, while mean_ref is in single characters. |  | 8900 |  |  |  |  |  | 1.02 | 1.02 | ratio | ratio |  | [0.99, 1.05] |  |  |  |  | p. 13 ✓ “1.02, (0.99, 1.05)” | p. 6 ✓ “with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05])” |
| est_O4_Day_150_Pred | supporting | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model. IRR and Predicted Change are per 1000 characters, while mean_ref is in single characters. |  | 8900 |  |  |  |  |  | -0.05 | -0.05 | other | 1000 characters |  | [-4.36, 4.19] |  |  |  |  | p. 13 ✓ “-0.05, (-4.36, 4.19)” |  |

*Why est_O4_Day_150_IRR is the main estimate:* The primary relative effect specification reported.

### E_O4_overall — In Primary care encounters, Post-period versus Pre-period on Note length, for full sample, at overall post-period

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O4_overall | main | Table 1, panel Outcomes, col Pre (N=138252), row Note length (Characters) | Descriptive unadjusted means | 138252 | 8900 | 8050 | 176593 | 9140 | 7480 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “8900 (8050)” | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)]” |

*Why est_O4_overall is the main estimate:* Unadjusted descriptive statistic for the overall post-period.

### E_O5_Day_0 — In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O5_Day_0_IRR | main | Table 2, col IRR at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model |  | 84.2 |  |  |  |  |  | 1.31* | 1.31 | ratio | ratio |  | [1.13, 1.53] |  | * |  |  | p. 13 ✓ “1.31, (1.53, 1.13)*” | p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53])” |
| est_O5_Day_0_Pred | supporting | Table 2, col Predicted Change at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model |  | 84.2 |  |  |  |  |  | -2.86 | -2.86 | other | note closures |  | [-12.14, 5] |  |  |  |  | p. 13 ✓ “-2.86, (-12.14, 5)” | p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0])” |

*Why est_O5_Day_0_IRR is the main estimate:* The primary relative effect specification reported.

### E_O5_Day_30 — In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 30

*No estimate mapped.*

### E_O5_Day_60 — In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 60

*No estimate mapped.*

### E_O5_Day_90 — In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 90

*No estimate mapped.*

### E_O5_Day_120 — In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 120

*No estimate mapped.*

### E_O5_Day_150 — In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at Day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O5_Day_150_IRR | main | Table 2, col IRR at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model |  | 84.2 |  |  |  |  |  | 0.93 | 0.93 | ratio | ratio |  | [0.84, 1.02] |  |  |  |  | p. 13 ✓ “0.93, (1.02, 0.84)” | p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02])” |
| est_O5_Day_150_Pred | supporting | Table 2, col Predicted Change at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model |  | 84.2 |  |  |  |  |  | 1.43 | 1.43 | other | note closures |  | [-8.57, 10.73] |  |  |  |  | p. 13 ✓ “1.43, (-8.57, 10.73)” |  |

*Why est_O5_Day_150_IRR is the main estimate:* The primary relative effect specification reported.

### E_O5_overall — In Primary care encounters, Post-period versus Pre-period on Note closed <24h, for full sample, at overall post-period

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O5_overall | main | Table 1, panel Outcomes, col Pre (N=138252), row Note closed <24h | Descriptive unadjusted means | 138252 | 84.2 |  | 176593 | 84.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “116423 (84.2%)” | p. 6 ✓ “percentage of notes closed within the first 24 hours [84.2% vs. 84.3%]” |

*Why est_O5_overall is the main estimate:* Unadjusted descriptive statistic for the overall post-period.

### E_O6_Day_0 — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_Day_0_IRR | main | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  | 2.12 |  |  |  |  |  | 1.02* | 1.02 | ratio | ratio |  | [1.0, 1.04] |  | * |  |  | p. 13 ✓ “1.02, (1.0, 1.04)*” |  |
| est_O6_Day_0_Pred | supporting | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  | 2.12 |  |  |  |  |  | 3.24 | 3.24 | other | wRVU |  | [-46.98, 52.72] |  |  |  |  | p. 13 ✓ “3.24, (-46.98, 52.72)” |  |

*Why est_O6_Day_0_IRR is the main estimate:* The primary relative effect specification reported.

### E_O6_Day_30 — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 30

*No estimate mapped.*

### E_O6_Day_60 — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 60

*No estimate mapped.*

### E_O6_Day_90 — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 90

*No estimate mapped.*

### E_O6_Day_120 — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 120

*No estimate mapped.*

### E_O6_Day_150 — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at Day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_Day_150_IRR | main | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  | 2.12 |  |  |  |  |  | 1.02* | 1.02 | ratio | ratio |  | [1.01, 1.03] |  | * |  |  | p. 13 ✓ “1.02, (1.01, 1.03)*” | p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03])” |
| est_O6_Day_150_Pred | supporting | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model |  | 2.12 |  |  |  |  |  | 4.4 | 4.4 | other | wRVU |  | [-44.52, 52.71] |  |  |  |  | p. 13 ✓ “4.4, (-44.52, 52.71)” | p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71])” |

*Why est_O6_Day_150_IRR is the main estimate:* The primary relative effect specification reported.

### E_O6_overall — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for full sample, at overall post-period

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_overall | main | Table 1, panel Outcomes, col Pre (N=138252), row Total work Relative Value Units | Descriptive unadjusted means | 138252 | 2.12 | 0.881 | 176593 | 2.16 | 0.856 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✗ “2.12 (0.881)” | p. 6 ✓ “wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher” |

*Why est_O6_overall is the main estimate:* Unadjusted descriptive statistic for the overall post-period.

### E_O6_physicians — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for physicians, at Day 150

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_O6_physicians_percent | main | text | Interrupted time series for physicians |  |  |  |  |  |  |  | 3% | 3 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |  |
| est_O6_physicians_absolute | supporting | text | Interrupted time series for physicians |  |  |  |  |  |  |  | 6 | 6 | other | RVUs per physician |  |  |  |  |  |  | p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician... for the week starting day 150” |  |

*Why est_O6_physicians_percent is the main estimate:* Only percentage estimate reported for this subgroup in the main text.

### E_O6_APPs — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for APPs, at overall post-period

*No estimate mapped.*

### E_O6_interaction — In Primary care encounters, Post-period versus Pre-period on Total work Relative Value Units, for physicians vs APPs, at overall post-period

*No estimate mapped.*

### Estimands without a number

- E_O1_Day_30: The text states that additional IRRs and predicted changes at day 30 are provided in Supplementary material.
- E_O1_Day_60: The text states that additional IRRs and predicted changes at day 60 are provided in Supplementary material.
- E_O1_Day_90: The text states that additional IRRs and predicted changes at day 90 are provided in Supplementary material.
- E_O1_Day_120: The text states that additional IRRs and predicted changes at day 120 are provided in Supplementary material.
- E_O2_Day_30: The text states that additional IRRs and predicted changes at day 30 are provided in Supplementary material.
- E_O2_Day_60: The text states that additional IRRs and predicted changes at day 60 are provided in Supplementary material.
- E_O2_Day_90: The text states that additional IRRs and predicted changes at day 90 are provided in Supplementary material.
- E_O2_Day_120: The text states that additional IRRs and predicted changes at day 120 are provided in Supplementary material.
- E_O3_Day_30: The text states that additional IRRs and predicted changes at day 30 are provided in Supplementary material.
- E_O3_Day_60: The text states that additional IRRs and predicted changes at day 60 are provided in Supplementary material.
- E_O3_Day_90: The text states that additional IRRs and predicted changes at day 90 are provided in Supplementary material.
- E_O3_Day_120: The text states that additional IRRs and predicted changes at day 120 are provided in Supplementary material.
- E_O4_Day_30: The text states that additional IRRs and predicted changes at day 30 are provided in Supplementary material.
- E_O4_Day_60: The text states that additional IRRs and predicted changes at day 60 are provided in Supplementary material.
- E_O4_Day_90: The text states that additional IRRs and predicted changes at day 90 are provided in Supplementary material.
- E_O4_Day_120: The text states that additional IRRs and predicted changes at day 120 are provided in Supplementary material.
- E_O5_Day_30: The text states that additional IRRs and predicted changes at day 30 are provided in Supplementary material.
- E_O5_Day_60: The text states that additional IRRs and predicted changes at day 60 are provided in Supplementary material.
- E_O5_Day_90: The text states that additional IRRs and predicted changes at day 90 are provided in Supplementary material.
- E_O5_Day_120: The text states that additional IRRs and predicted changes at day 120 are provided in Supplementary material.
- E_O6_Day_30: The text states that additional IRRs and predicted changes at day 30 are provided in Supplementary material.
- E_O6_Day_60: The text states that additional IRRs and predicted changes at day 60 are provided in Supplementary material.
- E_O6_Day_90: The text states that additional IRRs and predicted changes at day 90 are provided in Supplementary material.
- E_O6_Day_120: The text states that additional IRRs and predicted changes at day 120 are provided in Supplementary material.
- E_O6_APPs: The text reports 'there were no gains in wRVUs for APPs across the post-period' but provides no quantitative effect estimate.
- E_O6_interaction: The text points to Supplement Section E for the differences between physicians and APPs.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "quasi_experiment" (p. 4 ✓) |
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
| preregistration_id | null (p. 4 ✓) |
| also_reported_in | null (p. 3 ✓) |
| incentivized | "not_stated" (p. 3 ✓) |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study uses an interrupted time series design to examine the effects of a staggered rollout of an AI scribe tool on primary care clinicians within a health system." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Primary care encounters and clinical note documentation" |
| task_label | "writing_editing" (p. 3 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "co_present" (p. 4 ✓) |
| task_notes | "The primary outcome measured relates to the documentation component of the clinical encounter." |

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
| arm_description | "Standard clinical documentation in the electronic health record without the ambient AI scribe." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Post-period" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Primary care clinicians (attending physicians and/or advanced practice providers (APPs))" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 176593 (p. 12 ✓) |
| arm_description | "Access to an ambient AI scribe integrated within the Epic EHR, which generates a draft clinical note from the patient-clinician conversation." (p. 4 ✓) |
| arm_notes | "Analyzed using an intent-to-treat framework." |
| ai_model | "ambient AI scribe (Abridge Inc, New York) integrated within the Epic EHR" (p. 4 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 51 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 133/133.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Note writing time | full sample | overall post-period | reference | ✓ | 138252 | 4.39 | 3.78 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Note writing time (Mins) |
| T1 | T1 | C | Note writing time | full sample | overall post-period | main | ✓ | 176593 | 3.83 | 3.45 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Note writing time (Mins) |
| T1 | C |  | Pajama time | full sample | overall post-period | reference | ✓ | 138252 | 1.71 | 6.31 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Pajama time (Mins) |
| T1 | T1 | C | Pajama time | full sample | overall post-period | main | ✓ | 176593 | 1.62 | 6.23 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Pajama time (Mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | overall post-period | reference | ✓ | 138252 | 1.23 | 5.54 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Time Outside of Scheduled Hours (Mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | overall post-period | main | ✓ | 176593 | 1.19 | 5.79 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Time Outside of Scheduled Hours (Mins) |
| T1 | C |  | Note length | full sample | overall post-period | reference | ✓ | 138252 | 8900 | 8050 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Note length (Characters) |
| T1 | T1 | C | Note length | full sample | overall post-period | main | ✓ | 176593 | 9140 | 7480 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Note length (Characters) |
| T1 | C |  | Note closed <24h | full sample | overall post-period | reference | ✓ | 138252 | 84.2 |  |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | overall post-period | main | ✓ | 176593 | 84.3 |  |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Note closed <24h |
| T1 | C |  | Total work Relative Value Units | full sample | overall post-period | reference | ✓ | 138252 | 2.12 | 0.881 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Total work Relative Value Units |
| T1 | T1 | C | Total work Relative Value Units | full sample | overall post-period | main | ✓ | 176593 | 2.16 | 0.856 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252), row Total work Relative Value Units |
| T1 | C |  | Note writing time | full sample | Day 0 | reference | ✓ |  | 4.39 |  |  |  |  | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 0 | main | ✓ |  |  |  | 0.93* |  | * | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 0 | supporting |  |  |  |  | 34.52 |  |  | Table 2, col Predicted Change at Day 0, row Note writing time (mins) |
| T1 | C |  | Note writing time | full sample | Day 150 | reference | ✓ |  | 4.39 |  |  |  |  | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 150 | main | ✓ |  |  |  | 0.85* |  | * | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | Day 150 | supporting |  |  |  |  | 68.08 |  |  | Table 2, col Predicted Change at Day 150, row Note writing time (mins) |
| T1 | C |  | Pajama time | full sample | Day 0 | reference | ✓ |  | 1.71 |  |  |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 0 | main | ✓ |  |  |  | 0.96 |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 0 | supporting |  |  |  |  | 5.04 |  |  | Table 2, col Predicted Change at Day 0, row Pajama time (mins) |
| T1 | C |  | Pajama time | full sample | Day 150 | reference | ✓ |  | 1.71 |  |  |  |  | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 150 | main | ✓ |  |  |  | 0.82* |  | * | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | Day 150 | supporting |  |  |  |  | 34.45 |  |  | Table 2, col Predicted Change at Day 150, row Pajama time (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | Day 0 | reference | ✓ |  | 1.23 |  |  |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 0 | main | ✓ |  |  |  | 0.89 |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 0 | supporting |  |  |  |  | 12.65 |  |  | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | Day 150 | reference | ✓ |  | 1.23 |  |  |  |  | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 150 | main | ✓ |  |  |  | 0.87* |  | * | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | Day 150 | supporting |  |  |  |  | 15.62 |  |  | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Note length | full sample | Day 0 | reference | ✓ |  | 8900 |  |  |  |  | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 0 | main | ✓ |  |  |  | 1.05* |  | * | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 0 | supporting |  |  |  |  | 0.08 |  |  | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) |
| T1 | C |  | Note length | full sample | Day 150 | reference | ✓ |  | 8900 |  |  |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 150 | main | ✓ |  |  |  | 1.02 |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | Day 150 | supporting |  |  |  |  | -0.05 |  |  | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) |
| T1 | C |  | Note closed <24h | full sample | Day 0 | reference | ✓ |  | 84.2 |  |  |  |  | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 0 | main | ✓ |  |  |  | 1.31* |  | * | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 0 | supporting |  |  |  |  | -2.86 |  |  | Table 2, col Predicted Change at Day 0, row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | Day 150 | reference | ✓ |  | 84.2 |  |  |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 150 | main | ✓ |  |  |  | 0.93 |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | Day 150 | supporting |  |  |  |  | 1.43 |  |  | Table 2, col Predicted Change at Day 150, row Note closed <24h |
| T1 | C |  | Total work Relative Value Units | full sample | Day 0 | reference | ✓ |  | 2.12 |  |  |  |  | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 0 | main | ✓ |  |  |  | 1.02* |  | * | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 0 | supporting |  |  |  |  | 3.24 |  |  | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | full sample | Day 150 | reference | ✓ |  | 2.12 |  |  |  |  | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 150 | main | ✓ |  |  |  | 1.02* |  | * | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | Day 150 | supporting |  |  |  |  | 4.4 |  |  | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | physicians | Day 150 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physicians | Day 150 | main | ✓ |  |  |  | 3% |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physicians | Day 150 | supporting |  |  |  |  | 6 |  |  | text |

### Checks: 1 failing, 99 warnings

- **fail** `tasks[0].results[11].stats:sd` number_not_in_quote: sd = 0.856 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` n_not_in_quote: n = 138252 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].stats:n` n_not_in_quote: n = 176593 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].stats:n` n_not_in_quote: n = 138252 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].stats:n` n_not_in_quote: n = 176593 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` n_not_in_quote: n = 138252 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].stats:n` n_not_in_quote: n = 176593 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` n_not_in_quote: n = 176593 is not in the quote (counts are often stated elsewhere)
- **warn** `estimates[est_O1_Day_0_IRR]` number_not_in_source_row: mean_ref = 4.39 is not in the cited row “Note writing time (mins)” nor its SE row
- **warn** `estimates[est_O1_Day_0_Pred]` number_not_in_source_row: mean_ref = 4.39 is not in the cited row “Note writing time (mins)” nor its SE row
- **warn** `estimates[est_O1_Day_150_IRR]` number_not_in_source_row: mean_ref = 4.39 is not in the cited row “Note writing time (mins)” nor its SE row
- **warn** `estimates[est_O1_Day_150_Pred]` number_not_in_source_row: mean_ref = 4.39 is not in the cited row “Note writing time (mins)” nor its SE row
- **warn** `estimates[est_O2_Day_0_IRR]` number_not_in_source_row: mean_ref = 1.71 is not in the cited row “Pajama time (mins)” nor its SE row
- **warn** `estimates[est_O2_Day_0_Pred]` number_not_in_source_row: mean_ref = 1.71 is not in the cited row “Pajama time (mins)” nor its SE row
- **warn** `estimates[est_O2_Day_150_IRR]` number_not_in_source_row: mean_ref = 1.71 is not in the cited row “Pajama time (mins)” nor its SE row
- **warn** `estimates[est_O2_Day_150_Pred]` number_not_in_source_row: mean_ref = 1.71 is not in the cited row “Pajama time (mins)” nor its SE row
- **warn** `estimates[est_O3_Day_0_IRR]` number_not_in_source_row: mean_ref = 1.23 is not in the cited row “Time Outside of Scheduled Hours (mins)” nor its SE row
- **warn** `estimates[est_O3_Day_0_Pred]` number_not_in_source_row: mean_ref = 1.23 is not in the cited row “Time Outside of Scheduled Hours (mins)” nor its SE row
- **warn** `estimates[est_O3_Day_150_IRR]` number_not_in_source_row: mean_ref = 1.23 is not in the cited row “Time Outside of Scheduled Hours (mins)” nor its SE row
- **warn** `estimates[est_O3_Day_150_Pred]` number_not_in_source_row: mean_ref = 1.23 is not in the cited row “Time Outside of Scheduled Hours (mins)” nor its SE row
- **warn** `estimates[est_O4_Day_0_IRR]` number_not_in_source_row: mean_ref = 8900 is not in the cited row “Note length (1000 Characters)” nor its SE row
- **warn** `estimates[est_O4_Day_0_Pred]` number_not_in_source_row: mean_ref = 8900 is not in the cited row “Note length (1000 Characters)” nor its SE row
- **warn** `estimates[est_O4_Day_150_IRR]` number_not_in_source_row: mean_ref = 8900 is not in the cited row “Note length (1000 Characters)” nor its SE row
- **warn** `estimates[est_O4_Day_150_Pred]` number_not_in_source_row: mean_ref = 8900 is not in the cited row “Note length (1000 Characters)” nor its SE row
- **warn** `estimates[est_O5_Day_0_IRR]` number_not_in_source_row: mean_ref = 84.2 is not in the cited row “Note closed <24h” nor its SE row
- **warn** `estimates[est_O5_Day_0_Pred]` number_not_in_source_row: mean_ref = 84.2 is not in the cited row “Note closed <24h” nor its SE row
- **warn** `estimates[est_O5_Day_150_IRR]` number_not_in_source_row: mean_ref = 84.2 is not in the cited row “Note closed <24h” nor its SE row
- **warn** `estimates[est_O5_Day_150_Pred]` number_not_in_source_row: mean_ref = 84.2 is not in the cited row “Note closed <24h” nor its SE row
- **warn** `estimates[est_O6_Day_0_IRR]` number_not_in_source_row: mean_ref = 2.12 is not in the cited row “Total work Relative Value Units (wRVU)” nor its SE row
- **warn** `estimates[est_O6_Day_0_Pred]` number_not_in_source_row: mean_ref = 2.12 is not in the cited row “Total work Relative Value Units (wRVU)” nor its SE row
- **warn** `estimates[est_O6_Day_150_IRR]` number_not_in_source_row: mean_ref = 2.12 is not in the cited row “Total work Relative Value Units (wRVU)” nor its SE row
- **warn** `estimates[est_O6_Day_150_Pred]` number_not_in_source_row: mean_ref = 2.12 is not in the cited row “Total work Relative Value Units (wRVU)” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Family Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Internal Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Obstetrics and Gynecology” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Pediatrics” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “APP” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “MD/DO” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Post (N=176593)” of Table 1 is never cited although the panel is in use
- **info** `estimates[est_O1_overall]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O2_overall]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O3_overall]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O4_overall]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O5_overall]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O6_overall]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O1_Day_0_IRR]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_O1_Day_0_IRR]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O1_Day_0_Pred]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_O1_Day_0_Pred]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O1_Day_150_IRR]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_O1_Day_150_IRR]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O1_Day_150_Pred]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_O1_Day_150_Pred]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O2_Day_0_IRR]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_O2_Day_0_IRR]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_O2_Day_0_Pred]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 45 in both runs, 0 only here, 0 only in r2
- estimates: 32 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
