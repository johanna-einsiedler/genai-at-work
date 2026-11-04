# Split extraction, a trial — Longitudinal effects of ambient AI scribe use on documentation burden and financial productivity in primary care: A quasi-experimental study (7bded40500ba)

Four passes run 2026-11-04 00:57 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 71,838 input and 65,890 output tokens, about $0.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Patient encounter documentation | Primary care clinicians documenting patient encounters in outpatient clinics during a 48-week period. | 220 clinicians (attending physicians and advanced practice providers) | p. 4 ✓ “Primary care provider (PCP) encounters of clinicians provisioned AI scribe access, occurring between January 5, 2024, and October 31, 2025, were included.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Pre-period | Standard electronic health record documentation without AI scribe access. | Primary care clinicians in the 24 weeks prior to AI scribe implementation. | 138252 | p. 12 ✓ “Pre (N=138252)” | p. 4 ✓ “We used an interrupted time series design to investigate the causal effect of AI scribe tool introduction on provider-patient encounter level outcomes over a 48-week period (24 weeks pre-implementation, 24 weeks post-implementation)” |
| T1 | T1 |  |  | Post-period | Provisioned access to an ambient AI scribe (Abridge Inc) integrated within the Epic EHR. | Primary care clinicians in the 24 weeks post AI scribe implementation. | 176593 | p. 12 ✓ “Post (N=176593)” | p. 4 ✓ “Primary care clinicians (attending physicians and/or advanced practice providers (APPs)) were provisioned access to an ambient AI scribe (Abridge Inc, New York) integrated within the Epic EHR” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Note writing time | mins | down | performance | duration | productivity_time | worker | Measured as an estimate of the active actions performed on the note including keystrokes, mouse clicks, and mouse movements with pre-determined timeouts. | p. 4 ✓ “Note writing time was measured as an estimate of the active actions performed on the note including keystrokes, mouse clicks, and mouse movements” |
| O2 | Pajama time | mins | down | performance | duration | productivity_time | worker | Time spent on note writing from 530PM to 7AM. | p. 4 ✓ ““pajama time” (i.e., time spent on note writing from 530PM to 7AM)” |
| O3 | Time Outside of Scheduled Hours | mins | down | performance | duration | productivity_time | worker | Note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM. | p. 4 ✓ “time outside of scheduled hours (i.e., note writing time outside of scheduled clinic hours, but during a normal workday, 730AM to 5PM)” |
| O4 | Note length | characters | neutral | performance | other | other | output | Number of characters associated with the finalized note. | p. 4 ✓ “note length was number of characters associated with the finalized note” |
| O5 | Note closed <24h | proportion | up | performance | completion_share | productivity_time | worker | Notes signed within the first 24h after the scheduled encounter. | p. 4 ✓ “notes signed within the first 24h after the scheduled encounter” |
| O6 | Total work Relative Value Units | wRVU | up | performance | throughput | productivity_time | worker | Total work RVUs associated with an encounter as reported in the final billing data. | p. 4 ✓ “total work RVUs associated with an encounter as reported in the final billing data” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on note writing time for the full sample at day 0. | p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time” |
| E2 | T1 | T1 vs C | O1 | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on note writing time for the full sample at day 150. | p. 6 ✓ “which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction... by day 150.” |
| E3 | T1 | T1 vs C | O2 | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on pajama time for the full sample at day 0. | p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero” |
| E4 | T1 | T1 vs C | O2 | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on pajama time for the full sample at day 150. | p. 6 ✓ “however, at day 150 we found evidence of a 18% decrease in pajama time” |
| E5 | T1 | T1 vs C | O3 | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on Time Outside of Scheduled Hours for the full sample at day 0. | p. 6 ✓ “There was no evidence of a change in TOSH at day zero” |
| E6 | T1 | T1 vs C | O3 | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on Time Outside of Scheduled Hours for the full sample at day 150. | p. 6 ✓ “however, at day 150 we found evidence of a 13% decrease in TOSH” |
| E7 | T1 | T1 vs C | O4 | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on note length for the full sample at day 0. | p. 6 ✓ “There was evidence of increase in note length by 5%... at day zero;” |
| E8 | T1 | T1 vs C | O4 | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on note length for the full sample at day 150. | p. 6 ✓ “with no evidence of note length differences compared to the pre-period by day 150” |
| E9 | T1 | T1 vs C | O5 | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on note closed <24h for the full sample at day 0. | p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher” |
| E10 | T1 | T1 vs C | O5 | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on note closed <24h for the full sample at day 150. | p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period” |
| E11 | T1 | T1 vs C | O6 | full sample | day 0 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on wRVU for the full sample at day 0. | p. 6 ✓ “Table 2 provides a summary of the IRR and predicted changes in outcomes in the clinician week starting at day 0 and day 150 in the post period” |
| E12 | T1 | T1 vs C | O6 | full sample | day 150 | pre_vs_post | itt | Table 2, Figure 2 | In clinical note writing, the post-period versus the pre-period on wRVU for the full sample at day 150. | p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150” |
| E13 | T1 | T1 vs C | O6 | APPs | across the post-period | pre_vs_post | itt |  | In clinical note writing, the post-period versus the pre-period on wRVU for APPs across the post-period. | p. 7 ✓ “For example, there were no gains in wRVUs for APPs across the post-period.” |
| E14 | T1 | T1 vs C | O6 | physicians | day 150 | pre_vs_post | itt |  | In clinical note writing, the post-period versus the pre-period on wRVU for physicians at day 150. | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |
| E15 | T1 | T1 vs C | O1 | full sample | overall | pre_vs_post | not_applicable | Table 1 | In clinical note writing, the post-period versus the pre-period on note writing time for the full sample overall. | p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time... average TOSH... and pajama time... were marginally lower, compared to the pre-period.” |
| E16 | T1 | T1 vs C | O2 | full sample | overall | pre_vs_post | not_applicable | Table 1 | In clinical note writing, the post-period versus the pre-period on pajama time for the full sample overall. | p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time... average TOSH... and pajama time... were marginally lower, compared to the pre-period.” |
| E17 | T1 | T1 vs C | O3 | full sample | overall | pre_vs_post | not_applicable | Table 1 | In clinical note writing, the post-period versus the pre-period on Time Outside of Scheduled Hours for the full sample overall. | p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time... average TOSH... and pajama time... were marginally lower, compared to the pre-period.” |
| E18 | T1 | T1 vs C | O4 | full sample | overall | pre_vs_post | not_applicable | Table 1 | In clinical note writing, the post-period versus the pre-period on note length for the full sample overall. | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)], percentage of notes closed within the first 24 hours [84.2% vs. 84.3%], and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” |
| E19 | T1 | T1 vs C | O5 | full sample | overall | pre_vs_post | not_applicable | Table 1 | In clinical note writing, the post-period versus the pre-period on note closed <24h for the full sample overall. | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)], percentage of notes closed within the first 24 hours [84.2% vs. 84.3%], and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” |
| E20 | T1 | T1 vs C | O6 | full sample | overall | pre_vs_post | not_applicable | Table 1 | In clinical note writing, the post-period versus the pre-period on wRVU for the full sample overall. | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)], percentage of notes closed within the first 24 hours [84.2% vs. 84.3%], and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” |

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

Consort diagram showing inclusion and exclusion criteria.

### Figure 2 (p. 15) — Figure 2. IRRs over in the post AI scribe period from day zero to day 168 (i.e., 24 weeks, post-period) for each of the considered outcomes. Note: in the manuscript we report IRRs at specific time intervals of 0, 30, 60, 90, 120 and 150 days corresponding to approximately monthly intervals

IRRs in the post AI scribe period for each outcome.

| label | value |
|---|---|
| day | 168 |
| weeks | 24 |
| intervals | 0 |
| intervals | 30 |
| intervals | 60 |
| intervals | 90 |
| intervals | 120 |
| intervals | 150 |

Numbers found on the page: 8/8.

### Numbers stated in the text

- p. 3 ✓ “Research has highlighted that every hour of patient-facing time was associated with ~2 hours of additional documentation, potentially detracting clinicians from direct patient interactions, affecting both patient care, and clinician satisfaction.” — Additional documentation time associated with patient-facing time.
- p. 5 ✓ “220 clinicians (56% physicians) who worked in 36 clinics were included (Mean age=43.7, 70.9% females).” — Sample characteristics of included clinicians and clinics.
- p. 5 ✓ “These clinicians were involved in 314,845 patient encounters during the 48-week time-period centered around their first date of AI scribe access (see Figure 1 for CONSORT).” — Number of patient encounters over the study period.
- p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)], average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)] and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower, compared to the pre-period.” — Unadjusted outcome estimates for documentation time pre- and post-AI scribe.
- p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)], percentage of notes closed within the first 24 hours [84.2% vs. 84.3%], and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” — Unadjusted outcome estimates for note length, closures, and wRVU pre- and post-AI scribe.
- p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96]), which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” — Decrease in note writing time IRR at day 0 and day 150.
- p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28]) and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” — Predicted note writing time savings at day 0 and day 150.
- p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14]); however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” — IRR estimates for changes in pajama time at day 0 and day 150.
- p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” — Predicted pajama time savings per week at day 150.
- p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05]); however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” — IRR estimates for changes in TOSH at day 0 and day 150.
- p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” — Predicted TOSH savings per week at day 150.
- p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero; this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” — Changes in note length and predicted increase per week at day 0.
- p. 6 ✓ “However, this change slowly attenuated across the post-period, with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” — Note length differences compared to pre-period by day 150.
- p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” — IRR for note closures within 24 hours at day 0.
- p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” — Predicted additional note closures per week at day 0.
- p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” — IRR for note closures within 24 hours at day 150.
- p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” — IRR for total wRVU change at day 150.
- p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” — Predicted additional wRVUs per week at day 150.
- p. 7 ✓ “Using a longitudinal, quasi-experimental study, we found that the use of an AI scribe decreased note writing time by 15% (>60 minutes per week of predicted time savings) and pajama time by 18% (>30 minutes per week) by day 150.” — Summary of primary findings for note writing time and pajama time at day 150.
- p. 7 ✓ “The gain on the clinician productivity was marginal (2% increase per week) by day 150.” — Summary of productivity gain at day 150.
- p. 7 ✓ “At day zero, there was a predicted time savings of approximately half-hour per week, and by day 150, the savings were over an hour per week.” — Estimated general time savings per week at day 0 and day 150.
- p. 7 ✓ “Afshar et al, in their recent RCT, reported that the savings in time was approximately 22 minutes per clinician-day, but the method of measurement or the source of the data was unclear.” — Reference to reported time savings in another RCT.
- p. 7 ✓ “Although the post-period RVUs were minimal (2% or a predicted 4.4 additional RVUs per week) by day 150, there were considerable differences between physicians and APPs (Supplement, Section E).” — RVU gains per week by day 150.
- p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” — Increase in RVUs for physicians by day 150.
- p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician or a $194 increase per physician increase in reimbursement for the week starting day 150, using the 2025 Medicare Physician Fee schedule.” — Predicted RVU and financial increase per physician at day 150.
- p. 7 ✓ “Our physician financial productivity metrics were higher that the findings from a recent study that reported ~1.8 more RVUs per week among physicians using an AI scribe.” — Comparison of RVU productivity metrics with a recent study.
- p. 7 ✓ “We found that the early post-AI scribe period (first 30 days) was associated with ~31% higher note closures within the first 24 hours.” — Increase in note closures during early AI scribe use period.
- p. 7 ✓ “After day 90, there was no evidence for note closure within 24h compared to the pre-period (Figure 2).” — Note closure evidence after 90 days.
- p. 8 ✓ “In contrast, for pajama time there was no evidence of a difference in pajama time till approximately day 90, after which, there was a downward trend, with evidence of time savings by day 150.” — Trends in pajama time savings post-intervention.

## c. The estimates mapped to the estimands

### E1 — In clinical note writing, the post-period versus the pre-period on note writing time for the full sample at day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, col IRR at Day 0, row Note writing time (mins) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 0.93, (0.88, 0.98)* | 0.93 | ratio |  |  | [0.88, 0.98] |  | * |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “At day zero, compared to the pre-period, there was evidence of an immediate 7% decrease on average in note writing time (IRR 0.93, 95%CI [0.89, 0.96])” |
| E1_2 | supporting | Table 2, col Predicted Change at Day 0, row Note writing time (mins) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 34.52, (10.64, 59.28) | 34.52 | other | mins |  | [10.64, 59.28] |  |  |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “This translated to approximately 34.5 minutes of note writing time savings per week at day 0 (34.52, 95%CI [10.64, 59.28])” |

*Why E1_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E2 — In clinical note writing, the post-period versus the pre-period on note writing time for the full sample at day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, col IRR at Day 150, row Note writing time (mins) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 0.85, (0.82, 0.87)* | 0.85 | ratio |  |  | [0.82, 0.87] |  | * |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “which continued decrease to 15% below expected time varying trends prior to the AI scribe introduction (IRR 0.85, 95%CI [0.83, 0.87]) by day 150.” |
| E2_2 | supporting | Table 2, col Predicted Change at Day 150, row Note writing time (mins) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 68.08, (50.08, 87.6) | 68.08 | other | mins |  | [50.08, 87.6] |  |  |  |  | p. 13 ✓ “Note writing time (mins) \| 0.93, (0.88, 0.98)* \| 34.52, (10.64, 59.28) \| 0.85, (0.82, 0.87)* \| 68.08, (50.08, 87.6)” | p. 6 ✓ “and approximately 68 minutes of note writing time savings per week at day 150 (68.08, 95%CI [50.08, 87.6]).” |

*Why E2_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E3 — In clinical note writing, the post-period versus the pre-period on pajama time for the full sample at day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col IRR at Day 0, row Pajama time (mins) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 0.96, (0.81, 1.14) | 0.96 | ratio |  |  | [0.81, 1.14] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “Compared to the pre-period, there was no evidence of a change in pajama time at day zero (0.96, 95%CI [0.81, 1.14])” |
| E3_2 | supporting | Table 2, col Predicted Change at Day 0, row Pajama time (mins) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 5.04, (-24.71, 40.33) | 5.04 | other | mins |  | [-24.71, 40.33] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” |  |

*Why E3_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E4 — In clinical note writing, the post-period versus the pre-period on pajama time for the full sample at day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 2, col IRR at Day 150, row Pajama time (mins) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 0.82, (0.73, 0.91)* | 0.82 | ratio |  |  | [0.73, 0.91] |  | * |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “however, at day 150 we found evidence of a 18% decrease in pajama time (0.82, 95%CI [0.73, 0.91]).” |
| E4_2 | supporting | Table 2, col Predicted Change at Day 150, row Pajama time (mins) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 34.45, (6.01, 65.21) | 34.45 | other | mins |  | [6.01, 65.21] |  |  |  |  | p. 13 ✓ “Pajama time (mins) \| 0.96, (0.81, 1.14) \| 5.04, (-24.71, 40.33) \| 0.82, (0.73, 0.91)* \| 34.45, (6.01, 65.21)” | p. 6 ✓ “This translated to approximately 34.4 minutes of pajama time savings per week at day 150 (34.45, 95%CI [6.01, 65.21]).” |

*Why E4_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E5 — In clinical note writing, the post-period versus the pre-period on Time Outside of Scheduled Hours for the full sample at day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 0.89, (0.73, 1.05) | 0.89 | ratio |  |  | [0.73, 1.05] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “There was no evidence of a change in TOSH at day zero (0.89, 95%CI [0.73, 1.05])” |
| E5_2 | supporting | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 12.65, (-15.11, 43.47) | 12.65 | other | mins |  | [-15.11, 43.47] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” |  |

*Why E5_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E6 — In clinical note writing, the post-period versus the pre-period on Time Outside of Scheduled Hours for the full sample at day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 0.87, (0.77, 0.99)* | 0.87 | ratio |  |  | [0.77, 0.99] |  | * |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “however, at day 150 we found evidence of a 13% decrease in TOSH (0.87, 95%CI [0.77, 0.99]), compared to the pre-period.” |
| E6_2 | supporting | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 15.62, (-6.49, 39.11) | 15.62 | other | mins |  | [-6.49, 39.11] |  |  |  |  | p. 13 ✓ “Time Outside of Scheduled Hours (mins) \| 0.89, (0.73, 1.05) \| 12.65, (-15.11, 43.47) \| 0.87, (0.77, 0.99)* \| 15.62, (-6.49, 39.11)” | p. 6 ✓ “This translated to approximately 15.6 minutes of TOSH savings per week at day 150 (15.62, 95%CI [-6.49, 39.11]).” |

*Why E6_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E7 — In clinical note writing, the post-period versus the pre-period on note length for the full sample at day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 2, col IRR at Day 0, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 1.05, (1.0, 1.1)* | 1.05 | ratio |  |  | [1.0, 1.1] |  | * |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “There was evidence of increase in note length by 5% (1.05, 95%CI [1.00, 1.10]) at day zero” |
| E7_2 | supporting | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 0.08, (-4.16, 4.51) | 0.08 | other | 1000 Characters |  | [-4.16, 4.51] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “this translated to a predicted 80 character increase per week at day zero (0.08, 95%CI [-4.16, 4.51]) (per 1000 characters).” |

*Why E7_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E8 — In clinical note writing, the post-period versus the pre-period on note length for the full sample at day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 2, col IRR at Day 150, row Note length (1000 Characters) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 1.02, (0.99, 1.05) | 1.02 | ratio |  |  | [0.99, 1.05] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” | p. 6 ✓ “with no evidence of note length differences compared to the pre-period by day 150 (1.02, 95%CI [0.99, 1.05]).” |
| E8_2 | supporting | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | -0.05, (-4.36, 4.19) | -0.05 | other | 1000 Characters |  | [-4.36, 4.19] |  |  |  |  | p. 13 ✓ “Note length (1000 Characters) \| 1.05, (1.0, 1.1)* \| 0.08, (-4.16, 4.51) \| 1.02, (0.99, 1.05) \| -0.05, (-4.36, 4.19)” |  |

*Why E8_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E9 — In clinical note writing, the post-period versus the pre-period on note closed <24h for the full sample at day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 2, col IRR at Day 0, row Note closed <24h | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 1.31, (1.53, 1.13)* | 1.31 | ratio |  |  | [1.53, 1.13] |  | * |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “Similarly, at day zero, note closures within 24h were 31% higher (1.31, 95%CI [1.13, 1.53]).” |
| E9_2 | supporting | Table 2, col Predicted Change at Day 0, row Note closed <24h | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | -2.86, (-12.14, 5) | -2.86 | other | note closures |  | [-12.14, 5.0] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “This was equivalent to approximately 2.8 additional note closures per week at day zero (-2.86, 95%CI [-12.14, 5.0]).” |

*Why E9_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E10 — In clinical note writing, the post-period versus the pre-period on note closed <24h for the full sample at day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 2, col IRR at Day 150, row Note closed <24h | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 0.93, (1.02, 0.84) | 0.93 | ratio |  |  | [1.02, 0.84] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” | p. 6 ✓ “By day 150, there was no evidence of differences in note closures within 24h compared to the pre-period (0.93, 95%CI [0.84, 1.02]).” |
| E10_2 | supporting | Table 2, col Predicted Change at Day 150, row Note closed <24h | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 1.43, (-8.57, 10.73) | 1.43 | other | note closures |  | [-8.57, 10.73] |  |  |  |  | p. 13 ✓ “Note closed <24h \| 1.31, (1.53, 1.13)* \| -2.86, (-12.14, 5) \| 0.93, (1.02, 0.84) \| 1.43, (-8.57, 10.73)” |  |

*Why E10_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E11 — In clinical note writing, the post-period versus the pre-period on wRVU for the full sample at day 0.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 1.02, (1.0, 1.04)* | 1.02 | ratio |  |  | [1.0, 1.04] |  | * |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” |  |
| E11_2 | supporting | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 3.24, (-46.98, 52.72) | 3.24 | other | wRVU |  | [-46.98, 52.72] |  |  |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” |  |

*Why E11_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E12 — In clinical note writing, the post-period versus the pre-period on wRVU for the full sample at day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) | Bayesian non-linear interrupted time series model with a latent autoregressive term |  |  |  |  |  |  |  | 1.02, (1.01, 1.03)* | 1.02 | ratio |  |  | [1.01, 1.03] |  | * |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” | p. 6 ✓ “Finally, there was evidence of a 2% increase total wRVU at day 150 (1.02, 95%CI [1.01, 1.03]).” |
| E12_2 | supporting | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) | Difference in predicted outcomes between the modeled process and counterfactual draws |  |  |  |  |  |  |  | 4.4, (-44.52, 52.71) | 4.4 | other | wRVU |  | [-44.52, 52.71] |  |  |  |  | p. 13 ✓ “Total work Relative Value Units (wRVU) \| 1.02, (1.0, 1.04)* \| 3.24, (-46.98, 52.72) \| 1.02, (1.01, 1.03)* \| 4.4, (-44.52, 52.71)” | p. 6 ✓ “This was equivalent to an additional 4.4 wRVUs per week (4.4, 95%CI [-44.52, 52.71]).” |

*Why E12_1 is the main estimate:* Main incidence rate ratio estimate from the main results table.

### E13 — In clinical note writing, the post-period versus the pre-period on wRVU for APPs across the post-period.

*No estimate mapped.*

### E14 — In clinical note writing, the post-period versus the pre-period on wRVU for physicians at day 150.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | Difference in RVUs over the post-period for physicians by day 150. |  |  |  |  |  |  |  |  | 3.0 | percent_change | percent |  |  |  |  |  |  | p. 7 ✓ “However, there was a marginal increase in RVUs over the post-period for physicians, with a 3% increase by day 150.” |  |
| E14_2 | supporting | text | Predicted increase of RVUs based on the subgroup effect. |  |  |  |  |  |  |  |  | 6.0 | other | RVUs |  |  |  |  |  |  | p. 7 ✓ “This translates to a predicted increase of approximately 6 RVUs per physician... for the week starting day 150” |  |

*Why E14_1 is the main estimate:* Estimates provided directly in the text discussing the physician subgroup.

### E15 — In clinical note writing, the post-period versus the pre-period on note writing time for the full sample overall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note writing time (Mins) | Unadjusted sample means and standard deviations | 138252 | 4.39 | 3.78 | 176593 | 3.83 | 3.45 |  |  |  | mean_difference | Mins |  |  |  |  |  |  | p. 12 ✓ “Note writing time (Mins) \| 4.39 (3.78) \| 3.83 (3.45)” | p. 5 ✓ “Based on unadjusted analysis, in the post AI scribe period (66.7% of total encounters) the average note writing time [4.39 mins (SD=3.78) vs. 3.83 mins (SD=3.45)]... were marginally lower, compared to the pre-period.” |

*Why E15_1 is the main estimate:* Main unadjusted overall estimate provided in the summary statistics.

### E16 — In clinical note writing, the post-period versus the pre-period on pajama time for the full sample overall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Pajama time (Mins) | Unadjusted sample means and standard deviations | 138252 | 1.71 | 6.31 | 176593 | 1.62 | 6.23 |  |  |  | mean_difference | Mins |  |  |  |  |  |  | p. 12 ✓ “Pajama time (Mins) \| 1.71 (6.31) \| 1.62 (6.23)” | p. 5 ✓ “and pajama time [1.71 mins (SD=6.31) vs. 1.62 mins (SD=6.23)] were marginally lower” |

*Why E16_1 is the main estimate:* Main unadjusted overall estimate provided in the summary statistics.

### E17 — In clinical note writing, the post-period versus the pre-period on Time Outside of Scheduled Hours for the full sample overall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Time Outside of Scheduled Hours (Mins) | Unadjusted sample means and standard deviations | 138252 | 1.23 | 5.54 | 176593 | 1.19 | 5.79 |  |  |  | mean_difference | Mins |  |  |  |  |  |  | p. 12 ✓ “Time Outside of Scheduled Hours (Mins) \| 1.23 (5.54) \| 1.19 (5.79)” | p. 5 ✓ “average TOSH [1.23 mins (SD=5.54) vs. 1.19 mins (SD=5.79)]” |

*Why E17_1 is the main estimate:* Main unadjusted overall estimate provided in the summary statistics.

### E18 — In clinical note writing, the post-period versus the pre-period on note length for the full sample overall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note length (Characters) | Unadjusted sample means and standard deviations | 138252 | 8900.0 | 8050.0 | 176593 | 9140.0 | 7480.0 |  |  |  | mean_difference | Characters |  |  |  |  |  |  | p. 12 ✓ “Note length (Characters) \| 8900 (8050) \| 9140 (7480)” | p. 6 ✓ “average note length [8900 characters (SD=8050) vs. 9140 characters (SD=7480)]” |

*Why E18_1 is the main estimate:* Main unadjusted overall estimate provided in the summary statistics.

### E19 — In clinical note writing, the post-period versus the pre-period on note closed <24h for the full sample overall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note closed <24h | Unadjusted sample means and standard deviations | 138252 | 84.2 |  | 176593 | 84.3 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 12 ✓ “Note closed <24h \| 116423 (84.2%) \| 148911 (84.3%)” | p. 6 ✓ “percentage of notes closed within the first 24 hours [84.2% vs. 84.3%]” |

*Why E19_1 is the main estimate:* Main unadjusted overall estimate provided in the summary statistics.

### E20 — In clinical note writing, the post-period versus the pre-period on wRVU for the full sample overall.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Total work Relative Value Units | Unadjusted sample means and standard deviations | 138252 | 2.12 | 0.881 | 176593 | 2.16 | 0.856 |  |  |  | mean_difference | wRVU |  |  |  |  |  |  | p. 12 ✓ “Total work Relative Value Units \| 2.12 (0.881) \| 2.16 (0.856)” | p. 6 ✓ “and wRVU [2.12 (SD=0.88) vs. 2.16 (SD=0.85)] were higher.” |

*Why E20_1 is the main estimate:* Main unadjusted overall estimate provided in the summary statistics.

### Estimands without a number

- E13: The paper mentions 'no gains in wRVUs for APPs across the post-period' but provides no numerical estimates in the exhibits or the main text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "natural_experiment" (p. 4 ✓) |
| identification_strategy | "interrupted_time_series" (p. 4 ✓) |
| experimental_design | "within_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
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
| study_notes | "A longitudinal quasi-experimental study of an ambient AI scribe (Abridge) rollout among primary care clinicians." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Patient encounter documentation" |
| task_label | "writing" (p. 3 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "co_present" (p. 4 ✓) |
| task_notes | "Clinicians perform patient encounters and write notes." |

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
| arm_description | "Standard electronic health record documentation without AI scribe access." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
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
| arm_description | "Provisioned access to an ambient AI scribe (Abridge Inc) integrated within the Epic EHR." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "ambient AI scribe (Abridge Inc)" (p. 4 ✓) |
| ai_role | "human_review" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 51 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 128/128.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Note writing time | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 0 | main | ✓ |  |  |  | 0.93, (0.88, 0.98)* |  | * | Table 2, col IRR at Day 0, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 0 | supporting |  |  |  |  | 34.52, (10.64, 59.28) |  |  | Table 2, col Predicted Change at Day 0, row Note writing time (mins) |
| T1 | C |  | Note writing time | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 150 | main | ✓ |  |  |  | 0.85, (0.82, 0.87)* |  | * | Table 2, col IRR at Day 150, row Note writing time (mins) |
| T1 | T1 | C | Note writing time | full sample | day 150 | supporting |  |  |  |  | 68.08, (50.08, 87.6) |  |  | Table 2, col Predicted Change at Day 150, row Note writing time (mins) |
| T1 | C |  | Pajama time | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 0 | main | ✓ |  |  |  | 0.96, (0.81, 1.14) |  |  | Table 2, col IRR at Day 0, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 0 | supporting |  |  |  |  | 5.04, (-24.71, 40.33) |  |  | Table 2, col Predicted Change at Day 0, row Pajama time (mins) |
| T1 | C |  | Pajama time | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 150 | main | ✓ |  |  |  | 0.82, (0.73, 0.91)* |  | * | Table 2, col IRR at Day 150, row Pajama time (mins) |
| T1 | T1 | C | Pajama time | full sample | day 150 | supporting |  |  |  |  | 34.45, (6.01, 65.21) |  |  | Table 2, col Predicted Change at Day 150, row Pajama time (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 0 | main | ✓ |  |  |  | 0.89, (0.73, 1.05) |  |  | Table 2, col IRR at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 0 | supporting |  |  |  |  | 12.65, (-15.11, 43.47) |  |  | Table 2, col Predicted Change at Day 0, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 150 | main | ✓ |  |  |  | 0.87, (0.77, 0.99)* |  | * | Table 2, col IRR at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | day 150 | supporting |  |  |  |  | 15.62, (-6.49, 39.11) |  |  | Table 2, col Predicted Change at Day 150, row Time Outside of Scheduled Hours (mins) |
| T1 | C |  | Note length | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 0 | main | ✓ |  |  |  | 1.05, (1.0, 1.1)* |  | * | Table 2, col IRR at Day 0, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 0 | supporting |  |  |  |  | 0.08, (-4.16, 4.51) |  |  | Table 2, col Predicted Change at Day 0, row Note length (1000 Characters) |
| T1 | C |  | Note length | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 150 | main | ✓ |  |  |  | 1.02, (0.99, 1.05) |  |  | Table 2, col IRR at Day 150, row Note length (1000 Characters) |
| T1 | T1 | C | Note length | full sample | day 150 | supporting |  |  |  |  | -0.05, (-4.36, 4.19) |  |  | Table 2, col Predicted Change at Day 150, row Note length (1000 Characters) |
| T1 | C |  | Note closed <24h | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 0 | main | ✓ |  |  |  | 1.31, (1.53, 1.13)* |  | * | Table 2, col IRR at Day 0, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 0 | supporting |  |  |  |  | -2.86, (-12.14, 5) |  |  | Table 2, col Predicted Change at Day 0, row Note closed <24h |
| T1 | C |  | Note closed <24h | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 150 | main | ✓ |  |  |  | 0.93, (1.02, 0.84) |  |  | Table 2, col IRR at Day 150, row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | day 150 | supporting |  |  |  |  | 1.43, (-8.57, 10.73) |  |  | Table 2, col Predicted Change at Day 150, row Note closed <24h |
| T1 | C |  | Total work Relative Value Units | full sample | day 0 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 0 | main | ✓ |  |  |  | 1.02, (1.0, 1.04)* |  | * | Table 2, col IRR at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 0 | supporting |  |  |  |  | 3.24, (-46.98, 52.72) |  |  | Table 2, col Predicted Change at Day 0, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | full sample | day 150 | reference | ✓ |  |  |  |  |  |  | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 150 | main | ✓ |  |  |  | 1.02, (1.01, 1.03)* |  | * | Table 2, col IRR at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | T1 | C | Total work Relative Value Units | full sample | day 150 | supporting |  |  |  |  | 4.4, (-44.52, 52.71) |  |  | Table 2, col Predicted Change at Day 150, row Total work Relative Value Units (wRVU) |
| T1 | C |  | Total work Relative Value Units | physicians | day 150 | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physicians | day 150 | main | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Total work Relative Value Units | physicians | day 150 | supporting |  |  |  |  |  |  |  | text |
| T1 | C |  | Note writing time | full sample | overall | reference | ✓ | 138252 | 4.39 | 3.78 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note writing time (Mins) |
| T1 | T1 | C | Note writing time | full sample | overall | main | ✓ | 176593 | 3.83 | 3.45 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note writing time (Mins) |
| T1 | C |  | Pajama time | full sample | overall | reference | ✓ | 138252 | 1.71 | 6.31 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Pajama time (Mins) |
| T1 | T1 | C | Pajama time | full sample | overall | main | ✓ | 176593 | 1.62 | 6.23 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Pajama time (Mins) |
| T1 | C |  | Time Outside of Scheduled Hours | full sample | overall | reference | ✓ | 138252 | 1.23 | 5.54 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Time Outside of Scheduled Hours (Mins) |
| T1 | T1 | C | Time Outside of Scheduled Hours | full sample | overall | main | ✓ | 176593 | 1.19 | 5.79 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Time Outside of Scheduled Hours (Mins) |
| T1 | C |  | Note length | full sample | overall | reference | ✓ | 138252 | 8900.0 | 8050.0 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note length (Characters) |
| T1 | T1 | C | Note length | full sample | overall | main | ✓ | 176593 | 9140.0 | 7480.0 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note length (Characters) |
| T1 | C |  | Note closed <24h | full sample | overall | reference | ✓ | 138252 | 84.2 |  |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note closed <24h |
| T1 | T1 | C | Note closed <24h | full sample | overall | main | ✓ | 176593 | 84.3 |  |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Note closed <24h |
| T1 | C |  | Total work Relative Value Units | full sample | overall | reference | ✓ | 138252 | 2.12 | 0.881 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Total work Relative Value Units |
| T1 | T1 | C | Total work Relative Value Units | full sample | overall | main | ✓ | 176593 | 2.16 | 0.856 |  |  |  | Table 1, panel Outcomes, col Pre (N=138252) / Post (N=176593), row Total work Relative Value Units |

### Checks: 4 failing, 48 warnings

- **fail** `tasks[0].results[25]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[0].results[25]` effect_outside_ci: effect_value lies outside its interval
- **fail** `tasks[0].results[28]` ci_reversed: ci_low is above ci_high
- **fail** `tasks[0].results[28]` effect_outside_ci: effect_value lies outside its interval
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 138252 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 176593 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[5].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[8].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[11].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[14].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[17].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[18].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[18].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[19].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[19].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[20].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[20].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[20].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[21].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[21].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[22].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[22].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[23].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[23].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[23].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[26].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[29].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[32].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[35].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[38].effect_type` other_without_term: effect_type is other without a proposed term
- **warn** `tasks[0].results[45].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[45].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[46].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[46].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “Family Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “Internal Medicine” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “Obstetrics and Gynecology” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[4]` exhibit_row_unreferenced: row “Pediatrics” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “APP” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[7]` exhibit_row_unreferenced: row “MD/DO” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “Post (N=176593)” of Table 1 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 20 in both runs, 0 only here, 24 only in r2
- estimates: 22 stable, 10 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/13, tasks 3/4, arms 14/16

Disagreements:

- `study.unit_of_analysis`: the runs give 'individual' and 'other'
- `tasks[0].task_label`: the runs give 'writing' and 'summarizing_synthesis'
- `tasks[0].arms[1].ai_model`: the runs give 'ambient AI scribe (Abridge Inc)' and 'Abridge'
- `tasks[0].arms[1].ai_measure`: the runs give 'adoption' and 'experimental_access'
- `tasks[0].results[25]`: estimate E9_1: run r2 gives ci_low=1.13, ci_high=1.53
- `tasks[0].results[28]`: estimate E10_1: run r2 gives ci_low=0.84, ci_high=1.02
- `tasks[0].results[37]`: estimate E14_1: run r2 gives effect_value=3
- `tasks[0].results[38]`: estimate E14_2: run r2 gives effect_value=6
- `tasks[0].results[40]`: estimate E15_1: run r2 gives role=supporting
- `tasks[0].results[42]`: estimate E16_1: run r2 gives role=supporting
- `tasks[0].results[44]`: estimate E17_1: run r2 gives role=supporting
- `tasks[0].results[46]`: estimate E18_1: run r2 gives mean_ref=8900, sd_ref=8050, mean_treat=9140, sd_treat=7480, role=supporting
- `tasks[0].results[48]`: estimate E19_1: run r2 gives role=supporting
- `tasks[0].results[50]`: estimate E20_1: run r2 gives role=supporting
