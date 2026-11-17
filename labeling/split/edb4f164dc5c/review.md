# Split extraction, a trial — Supporting Rising-Risk Medicaid Patients Through Early Intervention (edb4f164dc5c)

Four passes run 2026-11-17 23:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 91,567 input and 67,352 output tokens, about $0.99. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Intake Administration | Completing patient intake administrative work, such as identifying social services and automating prior authorization and medical equipment paperwork, using a platform enhanced with generative AI. | Waymark care team members. | p. 9 ✓ “We enhanced the platform using data reconciliation algorithms ... and creating generative AI tools identifying relevant social services and automating prior authorization and medical equipment paperwork completion” |
| T2 | Community-Based Early Intervention | Providing early interventions to rising-risk Medicaid patients to reduce acute care utilization, using a technology platform with machine learning predictive models and generative AI tools. | Rising-risk Medicaid patients. | p. 3 ✓ “The model we deployed includes teams of community health workers, social workers, care coordinators, and pharmacists who engage patients in physical community settings (e.g., homes, public libraries, barbershops) and virtually (e.g., via short message service [SMS]).” |
| T3 | Quality Metric Improvement | Measurement of the effect of deploying the early intervention program on HEDIS quality metrics for the eligible Medicaid population compared to historical trends. | Medicaid patients in targeted geographies. | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population” |
| T4 | Patient Outreach and Engagement | Comparison of patient reach and intervention rates achieved by the early intervention program against typical benchmarks from health plans and primary care embedded efforts. | Patients targeted for early intervention. | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts (64.9% reach, 40.0% intervention).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Baseline Without Generative AI | Standard manual intake administration without generative AI tools. | Waymark care team members. |  |  | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes” |
| T1 | T1 |  |  | Generative AI Tools | Platform enhanced with data reconciliation algorithms and generative AI tools. | Waymark care team members. |  |  | p. 9 ✓ “We enhanced the platform using data reconciliation algorithms ... and creating generative AI tools identifying relevant social services” |
| C2 | T2 | yes | no_ai_concurrent | Matched Comparison Group | Usual care without the early intervention program. | Rising-risk Medicaid patients. | 21631 | p. 15 ✓ “Matched Comparison Group (n=21,631)” | p. 2 ✓ “versus a matched control group of nonintervened patients studied in a difference-in-differences analysis to control for secular trends and unmeasured differences between the groups.” |
| T2 | T2 |  |  | Intervention Group | Early intervention program with multidisciplinary care teams supported by predictive machine learning and generative AI tools. | Rising-risk Medicaid patients. | 1652 | p. 15 ✓ “Intervention (n=1,652)” | p. 2 ✓ “among patients receiving the intervention, versus a matched control group of nonintervened patients studied in a difference-in-differences analysis” |
| C3 | T3 | yes | no_ai_prior | Prior 3 Years Baseline | Care provided in the 3 years before the deployment of the early intervention program. | Medicaid patients in targeted geographies. |  |  | p. 13 ✓ “versus −2.7 points per year over the prior 3 years” |
| T3 | T3 |  |  | Overall Population Year 1 | First year of the early intervention program availability. | Medicaid patients in targeted geographies. | 64278 | p. 13 ✓ “overall population (n=64,278” | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population” |
| C4 | T4 | yes | external_norm | Health Plan-Led Outreach | Typical health plan-led outreach efforts. | Historical benchmarks. |  |  | p. 13 ✓ “those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention)” |
| C5 | T4 | yes | external_norm | Primary Care-Embedded Efforts | Typical primary care-embedded outreach efforts. | Historical benchmarks. |  |  | p. 13 ✓ “some in primary care–embedded efforts (64.9% reach, 40.0% intervention)” |
| T4 | T4 |  |  | Waymark Early Intervention Program | Outreach and intervention using the Waymark early intervention program and predictive models. | Patients outreached by the Waymark program. | 15768 | p. 12 ✓ “Of 15,768 patients outreached” | p. 12 ✓ “Of 15,768 patients outreached (29.3% due to acute care utilization, 20.3% due to gaps in care, and 50.5% due to being identified as rising risk by our machine learning models), 6,494 (41.2%) were reached” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1_time | Intake administrative time per patient | minutes | down | performance | duration | productivity_time | worker | Keystroke analysis. | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes (a 34.2% reduction), according to keystroke analysis.” |
| o2_all_acute | All-cause acute events | events per 1,000 patient-months | down | behaviour |  | other | recipient | Difference-in-differences analysis of health plan utilization data. | p. 14 ✓ “the intervention was associated with a 22.9% reduction (95% CI: 13.4%–31.4%; P<0.0001) in all-cause acute events to 169.9 from 220.4 per 1,000 patient-months” |
| o3_amb_hosp | Ambulatory care–sensitive hospitalizations | events per 1,000 patient-months | down | behaviour |  | other | recipient | Defined by Prevention Quality Indicators by the Agency for Healthcare Research and Quality. | p. 14 ✓ “including a 48.3% reduction in ambulatory care–sensitive hospitalizations (95% CI: 26.5%–63.7%; P<0.0001) to 10.0 from 19.4 per 1,000 patient-months” |
| o4_amb_ed | Ambulatory care–sensitive ED visits | events per 1,000 patient-months | down | behaviour |  | other | recipient | Defined by a patched New York University algorithm. | p. 14 ✓ “and 20.4% in ambulatory care–sensitive ED visits (95% CI: 6.4%–32.4%; P=0.006) to 61.0 from 76.6 per 1,000 patient-months” |
| o5_hosp | Hospitalizations | relative reduction (%) | down | behaviour |  | other | recipient | Difference-in-differences analysis of health plan utilization data. | p. 15 ✓ “Similar results were associated with all acute events (22.9% reduction); hospitalizations (39.4% reduction); and emergency visits (19.1% reduction).” |
| o6_ed | Emergency visits | relative reduction (%) | down | behaviour |  | other | recipient | Difference-in-differences analysis of health plan utilization data. | p. 15 ✓ “Similar results were associated with all acute events (22.9% reduction); hospitalizations (39.4% reduction); and emergency visits (19.1% reduction).” |
| o7_amb_acute | Ambulatory care–sensitive acute events | relative reduction (%) | down | behaviour |  | other | recipient | Difference-in-differences analysis of health plan utilization data. | p. 15 ✓ “This figure compares the control group ... and the intervention group (n=1,652) across six key metrics for the period between January 1, 2023, and December 31, 2023.” |
| o8_quality | Quality metrics (HEDIS) | percentage points | up | performance | pass_rate | productivity_quality | recipient | Tracking of nine preselected HEDIS quality metrics. | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population (n=64,278; an average change of +11.8 percentage points” |
| o9_reach | Reach rate | percentage (%) | up | behaviour |  | other | recipient | Tracking of successful patient contact by outreach teams. | p. 12 ✓ “Of 15,768 patients outreached (29.3% due to acute care utilization, 20.3% due to gaps in care, and 50.5% due to being identified as rising risk by our machine learning models), 6,494 (41.2%) were reached by either in-person and/or telephonic/SMS outreach.” |
| o10_intervention | Intervention rate | percentage (%) | up | behaviour |  | other | recipient | Tracking of patients who successfully received an intervention. | p. 13 ✓ “Of the 6,494 reached, 3,866 (59.5%) agreed to continued interaction with the team, and 1,652 (25.4%) received an intervention from the team” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1_time | full sample |  | pre_vs_post |  |  | In Intake Administration, Generative AI Tools versus Baseline Without Generative AI on Intake administrative time per patient. | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes (a 34.2% reduction), according to keystroke analysis.” |
| e2 | T2 | T2 vs C2 | o2_all_acute | full sample | 6-month follow-up period | ai_vs_no_ai |  | Figure 4 | In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on All-cause acute events, at 6-month follow-up period. | p. 14 ✓ “the intervention was associated with a 22.9% reduction (95% CI: 13.4%–31.4%; P<0.0001) in all-cause acute events to 169.9 from 220.4 per 1,000 patient-months” |
| e3 | T2 | T2 vs C2 | o3_amb_hosp | full sample | 6-month follow-up period | ai_vs_no_ai |  | Figure 4 | In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Ambulatory care–sensitive hospitalizations, at 6-month follow-up period. | p. 14 ✓ “including a 48.3% reduction in ambulatory care–sensitive hospitalizations (95% CI: 26.5%–63.7%; P<0.0001) to 10.0 from 19.4 per 1,000 patient-months” |
| e4 | T2 | T2 vs C2 | o4_amb_ed | full sample | 6-month follow-up period | ai_vs_no_ai |  | Figure 4 | In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Ambulatory care–sensitive ED visits, at 6-month follow-up period. | p. 14 ✓ “and 20.4% in ambulatory care–sensitive ED visits (95% CI: 6.4%–32.4%; P=0.006) to 61.0 from 76.6 per 1,000 patient-months” |
| e5 | T2 | T2 vs C2 | o5_hosp | full sample | 6-month follow-up period | ai_vs_no_ai |  | Figure 4 | In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Hospitalizations, at 6-month follow-up period. | p. 15 ✓ “Similar results were associated with all acute events (22.9% reduction); hospitalizations (39.4% reduction); and emergency visits (19.1% reduction).” |
| e6 | T2 | T2 vs C2 | o6_ed | full sample | 6-month follow-up period | ai_vs_no_ai |  | Figure 4 | In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Emergency visits, at 6-month follow-up period. | p. 15 ✓ “Similar results were associated with all acute events (22.9% reduction); hospitalizations (39.4% reduction); and emergency visits (19.1% reduction).” |
| e7 | T2 | T2 vs C2 | o7_amb_acute | full sample | 6-month follow-up period | ai_vs_no_ai |  | Figure 4 | In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Ambulatory care–sensitive acute events, at 6-month follow-up period. | p. 15 ✓ “This figure compares the control group ... and the intervention group (n=1,652) across six key metrics for the period between January 1, 2023, and December 31, 2023.” |
| e8 | T3 | T3 vs C3 | o8_quality | full sample | first year | pre_vs_post |  |  | In Quality Metric Improvement, Overall Population Year 1 versus Prior 3 Years Baseline on Quality metrics (HEDIS), at first year. | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population (n=64,278; an average change of +11.8 percentage points, versus −2.7 points per year over the prior 3 years).” |
| e9 | T4 | T4 vs C4 | o9_reach | full sample |  | vs_benchmark |  |  | In Patient Outreach and Engagement, Waymark Early Intervention Program versus Health Plan-Led Outreach on Reach rate. | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts” |
| e10 | T4 | T4 vs C5 | o9_reach | full sample |  | vs_benchmark |  |  | In Patient Outreach and Engagement, Waymark Early Intervention Program versus Primary Care-Embedded Efforts on Reach rate. | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts” |
| e11 | T4 | T4 vs C4 | o10_intervention | full sample |  | vs_benchmark |  |  | In Patient Outreach and Engagement, Waymark Early Intervention Program versus Health Plan-Led Outreach on Intervention rate. | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts” |
| e12 | T4 | T4 vs C5 | o10_intervention | full sample |  | vs_benchmark |  |  | In Patient Outreach and Engagement, Waymark Early Intervention Program versus Primary Care-Embedded Efforts on Intervention rate. | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts” |

## b. The exhibits as printed

### Figure 1 (p. 3) — Early Interventions to Improve the Care Trajectory of Rising-Risk Patients

Flow diagram showing a care trajectory with no effect sizes, arms, or sample counts printed.

### Figure 2 (p. 10) — Team-Designed User Interface for Patient Relationship Management

Screenshots of a user interface demonstrating the workflow, with no printed numbers for estimates or arms.

### Figure 3 (p. 11) — Generative AI Tools to Support Referral and Prior Authorization Services

Screenshots of generative AI tool chats, displaying no printed outcome or arm numbers.

### Figure 4 (p. 15) — Relative Reduction (%) in All-Cause and Ambulatory Care–Sensitive ED and Hospital Visit Rates Among Patients who Received the Intervention (n=1,652) Relative to a Matched Comparison Group (n=21,631)

Bar charts mapping the relative reductions and confidence intervals of hospital and ED events between the intervention and matched comparison groups.

| label | value |
|---|---|
| Intervention group (n) | 1,652 |
| Matched comparison group (n) | 21,631 |
| Relative reduction in all-cause acute events | 22.9% |
| 95% CI for all-cause acute events relative reduction | 13.4%–31.4% |
| P-value for all-cause acute events relative reduction | <0.0001 |
| Reduction in ambulatory care–sensitive hospitalizations | 48.3% |
| 95% CI for reduction in ambulatory care–sensitive hospitalizations | 26.5%–63.7% |
| P-value for ambulatory care–sensitive hospitalizations | <0.0001 |
| Reduction in ambulatory care–sensitive ED visits | 20.4% |
| 95% CI for reduction in ambulatory care–sensitive ED visits | 6.4%–32.4% |
| P-value for ambulatory care–sensitive ED visits | 0.006 |
| Reduction in all acute events | 22.9% |
| Reduction in hospitalizations | 39.4% |
| Reduction in emergency visits | 19.1% |

Numbers found on the page: 14/14.

### Numbers stated in the text

- p. 2 ✓ “in ambulatory care–sensitive hospitalizations (95% CI: 26.5%–63.7%; P<0.0001), to 10.0 from 19.4 per 1,000 patient-months, and 20.4% in ambulatory care–sensitive ED visits (95% CI: 6.4%–32.4%; P=0.006), to 61.0 from 76.6 per 1,000 patient-months, among patients receiving the intervention, versus a matched control group of nonintervened patients studied in a difference-in-differences analysis to control for secular trends and unmeasured differences between the groups.” — Reduction in ambulatory care-sensitive events
- p. 2 ✓ “Compared with a matched control group, the intervened population achieved a 22.9% reduction in all-cause ED and hospital events.” — Reduction in all-cause ED and hospital events
- p. 2 ✓ “The group simultaneously improved quality metrics by an average of 11.8 absolute percentage points.” — Improvement in quality metrics
- p. 6 ✓ “Over the course of the first year of implementation (January 1, 2023, through December 31, 2023), n=64,278 unique Medicaid patients appeared at least once on monthly health plan eligibility files in the targeted geographies (Seattle in Washington and, in Virginia, Richmond and Hampton Roads, which are about 95 miles apart).” — Number of unique eligible Medicaid patients
- p. 6 ✓ “The patients were covered by two Medicaid health plans (one in each state), and 29 primary care practice entities (practice-owning organizations) across both states.” — Number of health plans and primary care practice entities
- p. 6 ✓ “Of those 29 entities, 62.1% (18 entities) agreed to providing electronic health record (EHR) access to intervention team coordinators to facilitate communication.” — Practice entities providing EHR access
- p. 6 ✓ “The practice entities included 2,298 primary care providers, spread across a multisite federally qualified health center, three large hospital-owned multispecialty health systems with multiple subentities delivering primary care, a medical school’s primary care clinic, and independent primary care provider groups.” — Number of primary care providers included
- p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes (a 34.2% reduction), according to keystroke analysis.33” — Reduction in intake administrative time
- p. 10 ✓ “These models achieved 90.4% accuracy for predicting near-term ambulatory care–sensitive acute care utilization, and were peer-reviewed and published in open access format. 25” — Accuracy of predictive models for acute care utilization
- p. 12 ✓ “Of 15,768 patients outreached (29.3% due to acute care utilization, 20.3% due to gaps in care, and 50.5% due to being identified as rising risk by our machine learning models), 6,494 (41.2%) were reached by either in-person and/or telephonic/SMS outreach.” — Patient outreach and reach rates
- p. 13 ✓ “IN CARE DELIVERY 13 were deemed appropriate but not reached, most were not reached due to either incorrect phone numbers or addresses, or unanswered voicemails/messages” — Number of appropriate patients not reached
- p. 12 ✓ “Of the 6,494 reached, 3,866 (59.5%) agreed to continued interaction with the team, and 1,652 (25.4%) received an intervention from the team, which spanned services such as a gap closure facilitation, medication assistance, behavioral therapy, and accompaniment to appointments.” — Patient engagement and intervention rates
- p. 13 ✓ “In total, 29 practice entities were included throughout 2023; we started the year with nine.” — Number of practice entities included
- p. 13 ✓ “Then, 20 additional (net new) practice entities were added to the eligible pool across the first three quarters of 2023.” — Number of new practice entities added
- p. 13 ✓ “We found that for the nine practice entities onboarded in Q1 2023, 44.9% of outreach patients were reached, of which 28.9% received an intervention.” — Reach and intervention rates for Q1 practice entities
- p. 13 ✓ “For practices onboarded later in the year, reach and intervention rates were lower (37.4% reach and 24.9% intervention for two practice entities onboarded in Q2, and 41.9% reach and 21.6% intervention for 18 practice entities onboarded in Q3).” — Reach and intervention rates for Q2 and Q3 practices
- p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts (64.9% reach, 40.0% intervention). 5 ,37” — Comparison of reach and intervention rates
- p. 13 ✓ “While the total population eligible for intervention (64,278) was 32.1% Black, 37.3% white, 5.9% Asian, and 2.2% American Indian (22.5% unidentified), the distribution of those actually receiving at least one intervention (1,652) was 36.1% Black, 37.5% white, 2.7% Asian, and 2.3% American Indian (21.4% unidentified).” — Demographics of eligible and intervened populations
- p. 13 ✓ “Of those 1,652 patients receiving intervention, 34.5% of patients’ goals were social (primarily food, housing, and transportation assistance), 9.9% behavioral (mental health and/or substance use therapy), and 55.6% physical (assistance obtaining appointments or medications).” — Distribution of patient goals by category
- p. 13 ✓ “Additionally, among those receiving an intervention, each patient set two to three goals at the time of initial participation with the team, and by the time of each patient’s graduation from the program, 63.3% of those goals were completed.” — Number of goals set and completion rate
- p. 13 ✓ “Patients graduated over a median of 118.0 days from the time of initially setting their goals with the team (interquartile range: 84.0– 163.0 days).” — Median time to patient graduation
- p. 13 ✓ “Of 1,652 patients graduating from the program, 215 completed a standard customer satisfaction survey, which revealed 80.5% satisfaction (reporting that they were satisfied or very satisfied on a 5-point scale.)38” — Patient satisfaction survey results
- p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population (n=64,278; an average change of +11.8 percentage points, versus −2.7 points per year over the prior 3 years).” — Improvement in quality metrics
- p. 14 ✓ “We performed a comprehensive uncertainty analysis to generate 95% confidence intervals (CIs) around each parameter and output metric, capturing right-skewed cost distributions as shown in the Appendix, and resulting in an overall benefit to cost ratio of $3.73 benefit per $1 spent (95% CI: $1.93–$5.53).” — Overall benefit-to-cost ratio
- p. 14 ✓ “The confidence intervals around our estimate included the point estimate of $2.47 benefit per $1 spent estimated from a prior randomized trial (n=302 patients) of community health worker and social worker interventions focused on hospital rather than primary care integration.45” — Comparison of benefit-to-cost ratio with prior trial
- p. 16 ✓ “Over the 6-month follow-up period from the time of intervention for each patient, the intervention was associated with a 22.9% reduction (95% CI: 13.4%–31.4%; P<0.0001) in all-cause acute events to 169.9 from 220.4 per 1,000 patient-months.” — Reduction in all-cause acute events

## c. The estimates mapped to the estimands

### e1 — In Intake Administration, Generative AI Tools versus Baseline Without Generative AI on Intake administrative time per patient.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1 | main | text | keystroke analysis |  | 38 |  |  | 25 |  |  | 34.2% | 34.2 | percent_change | percent |  |  |  |  |  |  | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes (a 34.2% reduction), according to keystroke analysis.33” |  |

*Why est_e1 is the main estimate:* Only estimate of intake administrative time per patient.

### e2 — In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on All-cause acute events, at 6-month follow-up period.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2 | main | Figure 4, row All-cause acute events | difference-in-differences analysis with propensity score matching | 21631 | 220.4 |  | 1652 | 169.9 |  |  | 22.9% | 22.9 | percent_change | percent |  | [13.4, 31.4] | 0.0001 | <0.0001 |  |  | p. 15 ✓ “Relative reduction in all-cause acute events: 22.9%” | p. 16 ✓ “Over the 6-month follow-up period from the time of intervention for each patient, the intervention was associated with a 22.9% reduction (95% CI: 13.4%–31.4%; P<0.0001) in all-cause acute events to 169.9 from 220.4 per 1,000 patient-months.” |

*Why est_e2 is the main estimate:* Only estimate of all-cause acute events for the full sample.

### e3 — In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Ambulatory care–sensitive hospitalizations, at 6-month follow-up period.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3 | main | Figure 4, row Ambulatory care–sensitive hospitalizations | difference-in-differences analysis with propensity score matching | 21631 | 19.4 |  | 1652 | 10.0 |  |  | 48.3% | 48.3 | percent_change | percent |  | [26.5, 63.7] | 0.0001 | <0.0001 |  |  | p. 15 ✓ “reduction in ambulatory care–sensitive hospitalizations” | p. 2 ✓ “in ambulatory care–sensitive hospitalizations (95% CI: 26.5%–63.7%; P<0.0001), to 10.0 from 19.4 per 1,000 patient-months,” |

*Why est_e3 is the main estimate:* Only estimate of ambulatory care–sensitive hospitalizations for the full sample.

### e4 — In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Ambulatory care–sensitive ED visits, at 6-month follow-up period.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4 | main | Figure 4, row Ambulatory care–sensitive ED visits | difference-in-differences analysis with propensity score matching | 21631 | 76.6 |  | 1652 | 61.0 |  |  | 20.4% | 20.4 | percent_change | percent |  | [6.4, 32.4] | 0.006 | 0.006 |  |  | p. 15 ✓ “reduction in ambulatory care–sensitive hospitalizations” | p. 2 ✓ “and 20.4% in ambulatory care–sensitive ED visits (95% CI: 6.4%–32.4%; P=0.006), to 61.0 from 76.6 per 1,000 patient-months,” |

*Why est_e4 is the main estimate:* Only estimate of ambulatory care–sensitive ED visits for the full sample.

### e5 — In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Hospitalizations, at 6-month follow-up period.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5 | main | Figure 4, row Hospitalizations | difference-in-differences analysis with propensity score matching | 21631 |  |  | 1652 |  |  |  | 39.4% | 39.4 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “reduction); hospitalizations (39.4” |  |

*Why est_e5 is the main estimate:* Only estimate of hospitalizations relative reduction.

### e6 — In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Emergency visits, at 6-month follow-up period.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6 | main | Figure 4, row Emergency visits | difference-in-differences analysis with propensity score matching | 21631 |  |  | 1652 |  |  |  | 19.1% | 19.1 | percent_change | percent |  |  |  |  |  |  | p. 15 ✓ “reduction); and emergency visits (19.1” |  |

*Why est_e6 is the main estimate:* Only estimate of emergency visits relative reduction.

### e7 — In Community-Based Early Intervention, Intervention Group versus Matched Comparison Group on Ambulatory care–sensitive acute events, at 6-month follow-up period.

*No estimate mapped.*

### e8 — In Quality Metric Improvement, Overall Population Year 1 versus Prior 3 Years Baseline on Quality metrics (HEDIS), at first year.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8 | main | text | comparison of first year against prior 3 years baseline |  | -2.7 |  |  | 11.8 |  | 64278 |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population (n=64,278; an average change of +11.8 percentage points, versus −2.7 points per year over the prior 3 years).” |  |

*Why est_e8 is the main estimate:* Only estimate of quality metrics.

### e9 — In Patient Outreach and Engagement, Waymark Early Intervention Program versus Health Plan-Led Outreach on Reach rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9 | main | text | comparison to typical health plan-led efforts |  | 15.0 |  | 15768 | 41.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts (64.9% reach, 40.0% intervention). 5 ,37” | p. 12 ✓ “Of 15,768 patients outreached... 6,494 (41.2%) were reached” |

*Why est_e9 is the main estimate:* Only estimate of reach rate compared to health plan benchmark.

### e10 — In Patient Outreach and Engagement, Waymark Early Intervention Program versus Primary Care-Embedded Efforts on Reach rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10 | main | text | comparison to typical primary care-embedded efforts |  | 64.9 |  | 15768 | 41.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts (64.9% reach, 40.0% intervention). 5 ,37” | p. 12 ✓ “Of 15,768 patients outreached... 6,494 (41.2%) were reached” |

*Why est_e10 is the main estimate:* Only estimate of reach rate compared to primary care benchmark.

### e11 — In Patient Outreach and Engagement, Waymark Early Intervention Program versus Health Plan-Led Outreach on Intervention rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11 | main | text | comparison to typical health plan-led efforts |  | 8.0 |  | 6494 | 25.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts (64.9% reach, 40.0% intervention). 5 ,37” | p. 12 ✓ “1,652 (25.4%) received an intervention from the team” |

*Why est_e11 is the main estimate:* Only estimate of intervention rate compared to health plan benchmark.

### e12 — In Patient Outreach and Engagement, Waymark Early Intervention Program versus Primary Care-Embedded Efforts on Intervention rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12 | main | text | comparison to typical primary care-embedded efforts |  | 40.0 |  | 6494 | 25.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “These reach and intervention rates are higher than those typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention), but lower than some in primary care–embedded efforts (64.9% reach, 40.0% intervention). 5 ,37” | p. 12 ✓ “1,652 (25.4%) received an intervention from the team” |

*Why est_e12 is the main estimate:* Only estimate of intervention rate compared to primary care benchmark.

### Estimands without a number

- e7: Figure 4 displays a label for 'Ambulatory care–sensitive acute events' but prints no number for it.

### Effect estimates in the exhibits that belong to no estimand

- text, page 14: Benefit-to-cost ratio of the intervention ($3.73)
- text, page 14: Benefit-to-cost ratio from a prior randomized trial ($2.47)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 15 ✓) |
| research_design | "observational" [proposed: observational comparison] (p. 13 ✓) |
| identification_strategy | "difference_in_differences" (p. 13 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["private_admin_data"] (p. 7 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 1 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 12 |
| sample_size | 23283 (p. 15 ✓) |
| preregistered | "not_stated" (p. 12 ✓) |
| incentivized | "not_stated" (p. 7 ✓) |
| focus_topic | "other" [proposed: healthcare utilization] (p. 2 ✓) |
| focus_topic_secondary | ["productivity"] (p. 9 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study deploys a team of community health workers and other professionals who use predictive machine learning and generative AI tools to assist in care delivery and administrative workflows. The primary empirical evaluation compares patient health care utilization across matched samples (an observational difference-in-differences design). The administrative time measurement relies on keystroke analysis for a single group without a separated formal control arm but provides a baseline comparison." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Intake Administration" |
| task_label | "writing" (p. 9 ✓) |
| soc_major_group | "21" (p. 3 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Measures reduction in care team's administrative time per patient using the tool platform. Evaluated using keystroke analysis." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Baseline Without Generative AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 9 ✓) |
| sample_population | "patient-facing Waymark staff" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Standard manual intake administration without generative AI tools." (p. 9 ✓) |
| arm_notes | "Number of care team members studied via keystroke analysis is not given." |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Generative AI Tools" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "patient-facing Waymark staff" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Platform enhanced with data reconciliation algorithms and generative AI tools." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Community-Based Early Intervention" |
| task_label | "advising_recommending" (p. 4 ✓) |
| soc_major_group | "21" (p. 3 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "co_present" (p. 3 ✓) |
| task_notes | "The AI is used by the care team to predict intervention windows and automate paperwork, which drives the intervention received by the patients. Outcomes are measured on the patients." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Matched Comparison Group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "propensity score–matched patients targeted for outreach who did not receive intervention" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 21631 (p. 15 ✓) |
| arm_description | "Usual care without the early intervention program." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Intervention Group" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "patients who received the intervention" (p. 15 ✓) |
| sample_population_type | "recipients" (p. 15 ✓) |
| sample_expertise | "novice" (p. 15 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 1652 (p. 15 ✓) |
| arm_description | "Early intervention program with multidisciplinary care teams supported by predictive machine learning and generative AI tools." (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 15 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Quality Metric Improvement" |
| task_label | "advising_recommending" (p. 4 ✓) |
| soc_major_group | "21" (p. 3 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "co_present" (p. 3 ✓) |
| task_notes | "Compares performance on HEDIS metrics across the eligible Medicaid population against the prior 3 years baseline." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Prior 3 Years Baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "prior 3 years" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Care provided in the 3 years before the deployment of the early intervention program." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Overall Population Year 1" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "overall population" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 64278 (p. 13 ✓) |
| arm_description | "First year of the early intervention program availability." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 13 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Patient Outreach and Engagement" |
| task_label | "persuasion_negotiation" (p. 13 ✓) |
| soc_major_group | "21" (p. 3 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "co_present" (p. 3 ✓) |
| task_notes | "Compares patient reach and intervention rates achieved by the early intervention program against typical benchmarks from health plans and primary care embedded efforts." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Health Plan-Led Outreach" |
| is_baseline | true |
| control_type | "external_norm" (p. 13 ✓) |
| sample_population | "health plan–led outreach efforts" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 13 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Typical health plan-led outreach efforts." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Primary Care-Embedded Efforts" |
| is_baseline | true |
| control_type | "external_norm" (p. 13 ✓) |
| sample_population | "primary care–embedded efforts" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 13 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Typical primary care-embedded outreach efforts." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null (p. 13 ✓) |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null (p. 13 ✓) |
| ai_measure | null (p. 13 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Waymark Early Intervention Program" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "patients outreached" (p. 12 ✓) |
| sample_population_type | "recipients" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "population_wide" (p. 6 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | 15768 (p. 12 ✓) |
| arm_description | "Outreach and intervention using the Waymark early intervention program and predictive models." (p. 12 ✓) |
| arm_notes | null |
| ai_model | null (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 12 ✓) |

## The assembled record and its checks

4 task(s), 9 arm(s), 22 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 187/187.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Intake administrative time per patient | full sample |  | reference | ✓ |  | 38 |  |  |  |  | text |
| T1 | T1 | C | Intake administrative time per patient | full sample |  | main | ✓ |  | 25 |  | 34.2% |  |  | text |
| T2 | C2 |  | All-cause acute events | full sample | 6-month follow-up period | reference | ✓ | 21631 | 220.4 |  |  |  |  | Figure 4, row All-cause acute events |
| T2 | T2 | C2 | All-cause acute events | full sample | 6-month follow-up period | main | ✓ | 1652 | 169.9 |  | 22.9% |  | <0.0001 | Figure 4, row All-cause acute events |
| T2 | C2 |  | Ambulatory care–sensitive hospitalizations | full sample | 6-month follow-up period | reference | ✓ | 21631 | 19.4 |  |  |  |  | Figure 4, row Ambulatory care–sensitive hospitalizations |
| T2 | T2 | C2 | Ambulatory care–sensitive hospitalizations | full sample | 6-month follow-up period | main | ✓ | 1652 | 10.0 |  | 48.3% |  | <0.0001 | Figure 4, row Ambulatory care–sensitive hospitalizations |
| T2 | C2 |  | Ambulatory care–sensitive ED visits | full sample | 6-month follow-up period | reference | ✓ | 21631 | 76.6 |  |  |  |  | Figure 4, row Ambulatory care–sensitive ED visits |
| T2 | T2 | C2 | Ambulatory care–sensitive ED visits | full sample | 6-month follow-up period | main | ✓ | 1652 | 61.0 |  | 20.4% |  | 0.006 | Figure 4, row Ambulatory care–sensitive ED visits |
| T2 | C2 |  | Hospitalizations | full sample | 6-month follow-up period | reference | ✓ | 21631 |  |  |  |  |  | Figure 4, row Hospitalizations |
| T2 | T2 | C2 | Hospitalizations | full sample | 6-month follow-up period | main | ✓ | 1652 |  |  | 39.4% |  |  | Figure 4, row Hospitalizations |
| T2 | C2 |  | Emergency visits | full sample | 6-month follow-up period | reference | ✓ | 21631 |  |  |  |  |  | Figure 4, row Emergency visits |
| T2 | T2 | C2 | Emergency visits | full sample | 6-month follow-up period | main | ✓ | 1652 |  |  | 19.1% |  |  | Figure 4, row Emergency visits |
| T3 | C3 |  | Quality metrics (HEDIS) | full sample | first year | reference | ✓ |  | -2.7 |  |  |  |  | text |
| T3 | T3 | C3 | Quality metrics (HEDIS) | full sample | first year | main | ✓ |  | 11.8 |  |  |  |  | text |
| T4 | C4 |  | Reach rate | full sample |  | reference | ✓ |  | 15.0 |  |  |  |  | text |
| T4 | T4 | C4 | Reach rate | full sample |  | main | ✓ | 15768 | 41.2 |  |  |  |  | text |
| T4 | C5 |  | Reach rate | full sample |  | reference | ✓ |  | 64.9 |  |  |  |  | text |
| T4 | T4 | C5 | Reach rate | full sample |  | main | ✓ | 15768 | 41.2 |  |  |  |  | text |
| T4 | C4 |  | Intervention rate | full sample |  | reference | ✓ |  | 8.0 |  |  |  |  | text |
| T4 | T4 | C4 | Intervention rate | full sample |  | main | ✓ | 6494 | 25.4 |  |  |  |  | text |
| T4 | C5 |  | Intervention rate | full sample |  | reference | ✓ |  | 40.0 |  |  |  |  | text |
| T4 | T4 | C5 | Intervention rate | full sample |  | main | ✓ | 6494 | 25.4 |  |  |  |  | text |

### Checks: 5 failing, 3 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 23283 does not appear in its quote
- **fail** `tasks[0].results[1].effect_value` sign_disagrees: a percent change of +34.2 but the means go from 38 to 25 (-34.2%): a reduction printed as a positive number
- **fail** `tasks[1].results[1].effect_value` sign_disagrees: a percent change of +22.9 but the means go from 220.4 to 169.9 (-22.9%): a reduction printed as a positive number
- **fail** `tasks[1].results[3].effect_value` sign_disagrees: a percent change of +48.3 but the means go from 19.4 to 10.0 (-48.5%): a reduction printed as a positive number
- **fail** `tasks[1].results[5].effect_value` sign_disagrees: a percent change of +20.4 but the means go from 76.6 to 61.0 (-20.4%): a reduction printed as a positive number
- **warn** `tasks[3].results[5].stats:n` number_on_page_not_in_quote: n = 6494 is on the cited page but not in the quote
- **warn** `tasks[3].results[7].stats:n` number_on_page_not_in_quote: n = 6494 is on the cited page but not in the quote
- **warn** `estimates[est_e2]` sign_vs_text: effect 22.9 but the sentence says it went down: “Over the 6-month follow-up period from the time of intervention for each patient, the intervention w”

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 9 of 9; outcomes 10 of 10
- estimands: 12 in both runs, 0 only here, 0 only in r2
- estimates: 11 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 7/16, arms 55/72
- design cells over 0 runs and the primary: 72 agree, 23 settled by a majority (uncertainty marker), 3 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].task_label`: 'writing' by 2 of 3 readings; also other (1)
- `tasks[0].soc_major_group`: '21' by 2 of 3 readings; also 29 (1)
- `tasks[0].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[0].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also adoption (1)
- `tasks[1].task_label`: 'advising_recommending' by 2 of 3 readings; also other (1)
- `tasks[1].soc_major_group`: 3 readings, no majority: 21 (1), not_applicable (1), 29 (1)
- `tasks[1].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[1].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[1].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
- `tasks[2].task_label`: 'other' by 2 of 3 readings; also advising_recommending (1)
- `tasks[2].soc_major_group`: 3 readings, no majority: 21 (1), not_applicable (1), 29 (1)
- `tasks[2].task_embodiment`: 'co_present' by 2 of 3 readings; also remote (1)
- `tasks[2].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[2].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[2].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
- `tasks[3].task_label`: 3 readings, no majority: persuasion_negotiation (1), other (1), customer_interaction (1)
- `tasks[3].soc_major_group`: '21' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].task_embodiment`: 'remote' by 2 of 3 readings; also co_present (1)
- `tasks[3].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[3].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[3].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[3].arms[2].ai_role`: 'ai_advice' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[3].arms[2].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
