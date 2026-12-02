# Split extraction, a trial — Supporting Rising-Risk Medicaid Patients Through Early Intervention (edb4f164dc5c)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 80,383 input and 63,233 output tokens, about $0.92. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Patient intake administration | Care team staff performing intake administrative tasks, including finding relevant social services and automating prior authorization. | Care team staff | p. 9 ✓ “The interface also structured data into chat/SMS communications, task lists, and patient goals to reduce time searching in narrative encounter notes.” |
| T2 | Medicaid early intervention program | Rising-risk Medicaid patients receiving community-based early interventions from a multidisciplinary team supported by machine learning and generative AI tools. | Rising-risk Medicaid patients | p. 3 ✓ “The model we deployed includes teams of community health workers, social workers, care coordinators, and pharmacists who engage patients in physical community settings (e.g., homes, public libraries, barbershops) and virtually” |
| T3 | Quality metric monitoring | Monitoring of preselected health care quality metrics in the targeted Medicaid population over time. | Targeted geography Medicaid population | p. 12 ✓ “We prospectively monitored three sets of metrics: (1) patient engagement and goal completion, (2) health care quality as measured by HEDIS metrics, and (3) acute care utilization.” |
| T4 | Patient outreach and engagement | Contacting and engaging eligible Medicaid patients for the early intervention program. | Targeted Medicaid patients | p. 12 ✓ “Of 15,768 patients outreached (29.3% due to acute care utilization, 20.3% due to gaps in care, and 50.5% due to being identified as rising risk by our machine learning models)” |
| T5 | Cost-benefit analysis | Cost-benefit analysis of the early intervention program based on first-year results. | Early intervention program implementation | p. 14 ✓ “We performed a cost–benefit analysis given these first-year results (see supporting information in the Appendix).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_prior | Standard administrative processes | Intake without the new technologies. | Care team staff |  |  | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes” |
| T1 | T1 |  |  | Platform with generative AI | Platform enhanced with data reconciliation algorithms and generative AI tools for identifying social services and automating prior authorizations. | Care team staff |  |  | p. 9 ✓ “We enhanced the platform using data reconciliation algorithms (e.g., identifying the most recent phone number across systems), and creating generative AI tools identifying relevant social services” |
| C2 | T2 | yes | no_ai_concurrent | Matched control group | Patients targeted for outreach who did not receive intervention, propensity score-matched. | Rising-risk Medicaid patients | 21631 | p. 15 ✓ “Relative Reduction (%) in All-Cause and Ambulatory Care–Sensitive ED and Hospital Visit Rates Among Patients who Received the Intervention (n=1,652) Relative to a Matched Comparison Group (n=21,631)” | p. 13 ✓ “the control group was propensity score–matched patients targeted for outreach who did not receive intervention.” |
| T2 | T2 |  |  | Intervention group | Received an intervention from the team, which spanned services such as gap closure facilitation, medication assistance, behavioral therapy, and accompaniment to appointments, supported by AI tools. | Rising-risk Medicaid patients | 1652 | p. 15 ✓ “Relative Reduction (%) in All-Cause and Ambulatory Care–Sensitive ED and Hospital Visit Rates Among Patients who Received the Intervention (n=1,652) Relative to a Matched Comparison Group (n=21,631)” | p. 13 ✓ “received an intervention from the team, which spanned services such as a gap closure facilitation, medication assistance, behavioral therapy, and accompaniment to appointments.” |
| C3 | T3 | yes | no_ai_prior | Prior 3 years | Quality metrics trajectory over the prior 3 years before intervention implementation. | Targeted geography Medicaid population |  |  | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population (n=64,278; an average change of +11.8 percentage points, versus −2.7 points per year over the prior 3 years).” |
| T3 | T3 |  |  | First year of implementation | Implementation of the community-based early intervention program, supported by AI tools, over the first year. | Targeted geography Medicaid population | 64278 | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population (n=64,278” | p. 6 ✓ “Over the course of the first year of implementation (January 1, 2023, through December 31, 2023), n=64,278 unique Medicaid patients appeared at least once on monthly health plan eligibility files” |
| C4 | T4 | yes | external_norm | Health plan-led outreach efforts | Typical health plan-led outreach efforts. | External norm |  |  | p. 13 ✓ “typically found in health plan–led outreach efforts (15.0% reach, 8.0% intervention)” |
| C5 | T4 | yes | external_norm | Primary care-embedded efforts | Typical primary care-embedded outreach efforts. | External norm |  |  | p. 13 ✓ “some in primary care–embedded efforts (64.9% reach, 40.0% intervention)” |
| T4 | T4 |  |  | Waymark early intervention outreach | Patient outreach and engagement by the multidisciplinary intervention team using predictive machine learning models for prioritization. | Targeted Medicaid patients | 15768 | p. 12 ✓ “Of 15,768 patients outreached (29.3% due to acute care utilization...)” | p. 9 ✓ “We utilized ADT feeds to notify team members within 15 minutes of a patient arriving in the ED or hospital, aiding in-person engagement of patients in crisis” |
| C6 | T5 | yes | external_norm | Prior randomized trial | Community health worker and social worker interventions focused on hospital integration in a prior randomized trial. | External norm | 302 | p. 14 ✓ “estimated from a prior randomized trial (n=302 patients)” | p. 14 ✓ “estimated from a prior randomized trial (n=302 patients) of community health worker and social worker interventions focused on hospital rather than primary care integration.” |
| T5 | T5 |  |  | Waymark early intervention program | Early intervention program implementation in the first year. | Early intervention program implementation |  |  | p. 14 ✓ “We accounted for inflation using the consumer price index, and incorporated utilization-based costs from all major categories including medical (emergency, inpatient, and outpatient) and pharmaceutical costs.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_time | Intake administrative time per patient | minutes | down | performance | duration | productivity_time | worker | Keystroke analysis | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes (a 34.2% reduction), according to keystroke analysis.” |
| O_all_cause | All-cause acute events | events per 1,000 patient-months | down | behaviour |  | other | recipient | Health plan claims and utilization data | p. 2 ✓ “Compared with a matched control group, the intervened population achieved a 22.9% reduction in all-cause ED and hospital events.” |
| O_hosp | Ambulatory care–sensitive hospitalizations | events per 1,000 patient-months | down | behaviour |  | other | recipient | Defined by Prevention Quality Indicators by the Agency for Healthcare Research and Quality | p. 14 ✓ “ambulatory care–sensitive hospitalizations were defined by Prevention Quality Indicators by the Agency for Healthcare Research and Quality.” |
| O_ed | Ambulatory care–sensitive ED visits | events per 1,000 patient-months | down | behaviour |  | other | recipient | Defined by a patched New York University algorithm | p. 14 ✓ “and 20.4% in ambulatory care–sensitive ED visits (95% CI: 6.4%–32.4%; P=0.006) to 61.0 from 76.6 per 1,000 patient-months, relative to the control group” |
| O_hosp_all | All-cause hospitalizations | relative reduction (%) | down | behaviour |  | other | recipient | Health plan claims data | p. 15 ✓ “Similar results were associated with all acute events (22.9% reduction); hospitalizations (39.4% reduction); and emergency visits (19.1% reduction).” |
| O_ed_all | All-cause emergency visits | relative reduction (%) | down | behaviour |  | other | recipient | Health plan claims data | p. 15 ✓ “Similar results were associated with all acute events (22.9% reduction); hospitalizations (39.4% reduction); and emergency visits (19.1% reduction).” |
| O_acs_events | Ambulatory care–sensitive acute events | relative reduction (%) | down | behaviour |  | other | recipient | Health plan claims data | p. 15 ✓ “This figure compares the control group, which consisted of propensity score–matched patients targeted for outreach who did not receive intervention (n=21,631) and the intervention group (n=1,652) across six key metrics” |
| O_qual | Change in preselected quality metrics | percentage points | up | performance | pass_rate | productivity_quality | recipient | HEDIS metrics monitoring | p. 2 ✓ “The group simultaneously improved quality metrics by an average of 11.8 absolute percentage points.” |
| O_reach | Reach rate | percentage of outreached patients | up | behaviour |  | other | recipient | Program data | p. 12 ✓ “6,494 (41.2%) were reached by either in-person and/or telephonic/SMS outreach.” |
| O_interv | Intervention rate | percentage of reached patients | up | behaviour |  | other | recipient | Program data | p. 13 ✓ “1,652 (25.4%) received an intervention from the team, which spanned services such as a gap closure facilitation” |
| O_roi | Benefit to cost ratio | dollars benefit per $1 spent | up | performance |  | other | output | Cost-benefit analysis | p. 14 ✓ “capturing right-skewed cost distributions as shown in the Appendix, and resulting in an overall benefit to cost ratio of $3.73 benefit per $1 spent” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_time | full sample |  | pre_vs_post |  |  | In Patient intake administration, Platform with generative AI versus Standard administrative processes on Intake administrative time per patient. | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes (a 34.2% reduction), according to keystroke analysis.” |
| E2 | T2 | T2 vs C2 | O_all_cause | full sample | 6-month follow-up | ai_vs_no_ai |  | Figure 4 | In Medicaid early intervention program, Intervention group versus Matched control group on All-cause acute events, at 6-month follow-up. | p. 14 ✓ “Over the 6-month follow-up period from the time of intervention for each patient, the intervention was associated with a 22.9% reduction” |
| E3 | T2 | T2 vs C2 | O_hosp | full sample | 6-month follow-up | ai_vs_no_ai |  | Figure 4 | In Medicaid early intervention program, Intervention group versus Matched control group on Ambulatory care–sensitive hospitalizations, at 6-month follow-up. | p. 14 ✓ “a 48.3% reduction in ambulatory care–sensitive hospitalizations” |
| E4 | T2 | T2 vs C2 | O_ed | full sample | 6-month follow-up | ai_vs_no_ai |  | Figure 4 | In Medicaid early intervention program, Intervention group versus Matched control group on Ambulatory care–sensitive ED visits, at 6-month follow-up. | p. 14 ✓ “and 20.4% in ambulatory care–sensitive ED visits” |
| E5 | T2 | T2 vs C2 | O_hosp_all | full sample | 6-month follow-up | ai_vs_no_ai |  | Figure 4 | In Medicaid early intervention program, Intervention group versus Matched control group on All-cause hospitalizations, at 6-month follow-up. | p. 15 ✓ “hospitalizations (39.4% reduction); and emergency visits (19.1% reduction).” |
| E6 | T2 | T2 vs C2 | O_ed_all | full sample | 6-month follow-up | ai_vs_no_ai |  | Figure 4 | In Medicaid early intervention program, Intervention group versus Matched control group on All-cause emergency visits, at 6-month follow-up. | p. 15 ✓ “and emergency visits (19.1% reduction).” |
| E7 | T2 | T2 vs C2 | O_acs_events | full sample | 6-month follow-up | ai_vs_no_ai |  | Figure 4 | In Medicaid early intervention program, Intervention group versus Matched control group on Ambulatory care–sensitive acute events, at 6-month follow-up. | p. 15 ✓ “Ambulatory care–sensitive acute events” |
| E8 | T3 | T3 vs C3 | O_qual | full sample |  | pre_vs_post |  |  | In Quality metric monitoring, First year of implementation versus Prior 3 years on Change in preselected quality metrics. | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population” |
| E9 | T4 | T4 vs C4 | O_reach | full sample |  | vs_benchmark |  |  | In Patient outreach and engagement, Waymark early intervention outreach versus Health plan-led outreach efforts on Reach rate. | p. 13 ✓ “typically found in health plan–led outreach efforts (15.0% reach” |
| E10 | T4 | T4 vs C4 | O_interv | full sample |  | vs_benchmark |  |  | In Patient outreach and engagement, Waymark early intervention outreach versus Health plan-led outreach efforts on Intervention rate. | p. 13 ✓ “8.0% intervention)” |
| E11 | T4 | T4 vs C5 | O_reach | full sample |  | vs_benchmark |  |  | In Patient outreach and engagement, Waymark early intervention outreach versus Primary care-embedded efforts on Reach rate. | p. 13 ✓ “some in primary care–embedded efforts (64.9% reach” |
| E12 | T4 | T4 vs C5 | O_interv | full sample |  | vs_benchmark |  |  | In Patient outreach and engagement, Waymark early intervention outreach versus Primary care-embedded efforts on Intervention rate. | p. 13 ✓ “40.0% intervention)” |
| E13 | T5 | T5 vs C6 | O_roi | full sample |  | vs_benchmark |  |  | In Cost-benefit analysis, Waymark early intervention program versus Prior randomized trial on Benefit to cost ratio. | p. 14 ✓ “resulting in an overall benefit to cost ratio of $3.73 benefit per $1 spent” |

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

### E1 — In Patient intake administration, Platform with generative AI versus Standard administrative processes on Intake administrative time per patient.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Keystroke analysis of intake administrative time |  | 38.0 |  |  | 25.0 |  |  | 34.2% | 34.2 | percent_change | percent |  |  |  |  |  |  | p. 9 ✓ “These technologies reduced intake administrative time per patient from 38 to 25 minutes (a 34.2% reduction), according to keystroke analysis.33” |  |

*Why E1_1 is the main estimate:* Only estimate of intake administrative time reduction.

### E2 — In Medicaid early intervention program, Intervention group versus Matched control group on All-cause acute events, at 6-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Figure 4, row Relative reduction in all-cause acute events | Difference-in-differences matching on propensity score | 21631 | 220.4 |  | 1652 | 169.9 |  |  | 22.9% | 22.9 | percent_change | percent |  | [13.4, 31.4] |  | <0.0001 |  | patient level | p. 15 ✓ “Relative reduction in all-cause acute events: 22.9%” | p. 16 ✓ “Over the 6-month follow-up period from the time of intervention for each patient, the intervention was associated with a 22.9% reduction (95% CI: 13.4%–31.4%; P<0.0001) in all-cause acute events to 169.9 from 220.4 per 1,000 patient-months.” |

*Why E2_1 is the main estimate:* Main result for all-cause acute events reported in Figure 4 and text.

### E3 — In Medicaid early intervention program, Intervention group versus Matched control group on Ambulatory care–sensitive hospitalizations, at 6-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Figure 4, row Reduction in ambulatory care–sensitive hospitalizations | Difference-in-differences matching on propensity score | 21631 | 19.4 |  | 1652 | 10.0 |  |  | 48.3% | 48.3 | percent_change | percent |  | [26.5, 63.7] |  | <0.0001 |  | patient level | p. 15 ✓ “Reduction in ambulatory care–sensitive hospitalizations: 48.3%” | p. 2 ✓ “in ambulatory care–sensitive hospitalizations (95% CI: 26.5%–63.7%; P<0.0001), to 10.0 from 19.4 per 1,000 patient-months” |

*Why E3_1 is the main estimate:* Main result for ambulatory care-sensitive hospitalizations in Figure 4 and text.

### E4 — In Medicaid early intervention program, Intervention group versus Matched control group on Ambulatory care–sensitive ED visits, at 6-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Figure 4, row Reduction in ambulatory care–sensitive ED visits | Difference-in-differences matching on propensity score | 21631 | 76.6 |  | 1652 | 61.0 |  |  | 20.4% | 20.4 | percent_change | percent |  | [6.4, 32.4] | 0.006 | 0.006 |  | patient level | p. 15 ✓ “reduction in ambulatory care–sensitive hospitalizations” | p. 2 ✓ “and 20.4% in ambulatory care–sensitive ED visits (95% CI: 6.4%–32.4%; P=0.006), to 61.0 from 76.6 per 1,000 patient-months” |

*Why E4_1 is the main estimate:* Main result for ambulatory care-sensitive ED visits in Figure 4 and text.

### E5 — In Medicaid early intervention program, Intervention group versus Matched control group on All-cause hospitalizations, at 6-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Figure 4, row Reduction in hospitalizations | Difference-in-differences matching on propensity score | 21631 |  |  | 1652 |  |  |  | 39.4% | 39.4 | percent_change | percent |  |  |  |  |  | patient level | p. 15 ✓ “Reduction in hospitalizations: 39.4%” |  |

*Why E5_1 is the main estimate:* Result for all-cause hospitalizations reported in Figure 4.

### E6 — In Medicaid early intervention program, Intervention group versus Matched control group on All-cause emergency visits, at 6-month follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Figure 4, row Reduction in emergency visits | Difference-in-differences matching on propensity score | 21631 |  |  | 1652 |  |  |  | 19.1% | 19.1 | percent_change | percent |  |  |  |  |  | patient level | p. 15 ✓ “Reduction in emergency visits: 19.1%” |  |

*Why E6_1 is the main estimate:* Result for all-cause emergency visits reported in Figure 4.

### E7 — In Medicaid early intervention program, Intervention group versus Matched control group on Ambulatory care–sensitive acute events, at 6-month follow-up.

*No estimate mapped.*

### E8 — In Quality metric monitoring, First year of implementation versus Prior 3 years on Change in preselected quality metrics.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Average change in quality metrics over the first year versus prior 3 years |  | -2.7 |  | 64278 | 11.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Seven of nine preselected quality metrics improved over the first year in the overall population (n=64,278; an average change of +11.8 percentage points, versus −2.7 points per year over the prior 3 years).” |  |

*Why E8_1 is the main estimate:* Only estimate of preselected quality metrics.

### E9 — In Patient outreach and engagement, Waymark early intervention outreach versus Health plan-led outreach efforts on Reach rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | Comparison of reach rate to external benchmark |  | 15.0 |  | 15768 | 41.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Of 15,768 patients outreached (29.3% due to acute care utilization, 20.3% due to gaps in care, and 50.5% due to being identified as rising risk by our machine learning models), 6,494 (41.2%) were reached by either in-person and/or telephonic/SMS outreach.” |  |

*Why E9_1 is the main estimate:* Only comparison of reach rates against health plan benchmark.

### E10 — In Patient outreach and engagement, Waymark early intervention outreach versus Health plan-led outreach efforts on Intervention rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Comparison of intervention rate to external benchmark |  | 8.0 |  | 6494 | 25.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Of the 6,494 reached, 3,866 (59.5%) agreed to continued interaction with the team, and 1,652 (25.4%) received an intervention from the team” |  |

*Why E10_1 is the main estimate:* Only comparison of intervention rates against health plan benchmark.

### E11 — In Patient outreach and engagement, Waymark early intervention outreach versus Primary care-embedded efforts on Reach rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | text | Comparison of reach rate to external benchmark |  | 64.9 |  | 15768 | 41.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Of 15,768 patients outreached (29.3% due to acute care utilization, 20.3% due to gaps in care, and 50.5% due to being identified as rising risk by our machine learning models), 6,494 (41.2%) were reached by either in-person and/or telephonic/SMS outreach.” |  |

*Why E11_1 is the main estimate:* Only comparison of reach rates against primary care benchmark.

### E12 — In Patient outreach and engagement, Waymark early intervention outreach versus Primary care-embedded efforts on Intervention rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Comparison of intervention rate to external benchmark |  | 40.0 |  | 6494 | 25.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “Of the 6,494 reached, 3,866 (59.5%) agreed to continued interaction with the team, and 1,652 (25.4%) received an intervention from the team” |  |

*Why E12_1 is the main estimate:* Only comparison of intervention rates against primary care benchmark.

### E13 — In Cost-benefit analysis, Waymark early intervention program versus Prior randomized trial on Benefit to cost ratio.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Cost-benefit analysis ratio vs prior trial | 302 | 2.47 |  |  | 3.73 |  |  |  |  |  |  |  | [1.93, 5.53] |  |  |  |  | p. 14 ✓ “resulting in an overall benefit to cost ratio of $3.73 benefit per $1 spent (95% CI: $1.93–$5.53).” |  |

*Why E13_1 is the main estimate:* Only comparison of cost-benefit ratio to a prior trial.

### Estimands without a number

- E7: The transcript for Figure 4 provides a list of relative reductions but does not print the number corresponding precisely to the 'Ambulatory care–sensitive acute events' label, likely a transcription typo mapping it to 'all acute events'.

### Effect estimates in the exhibits that belong to no estimand

- Figure 4, Reduction in all acute events: All-cause acute events reduction or ambulatory care-sensitive acute events reduction (ambiguous duplicate or typo in transcript)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 15 ✓) |
| research_design | "quasi_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["private_admin_data"] (p. 7 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 1 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 12 |
| sample_size | 23283 (p. 15 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: health outcomes and utilization] (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Program evaluation using a quasi-experimental matching and difference-in-differences design." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Patient intake administration" |
| task_label | "writing_editing" (p. 9 ✓) |
| soc_major_group | "29" (p. 12 ✓) |
| task_structure | "closed" (p. 9 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Keystroke analysis measured time reduction in intake administration." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Standard administrative processes" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 9 ✓) |
| sample_population | "Care team staff" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Intake without the new technologies." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Platform with generative AI" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "Care team staff" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 9 ✓) |
| arm_description | "Platform enhanced with data reconciliation algorithms and generative AI tools for identifying social services and automating prior authorizations." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "human_review" (p. 11 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Medicaid early intervention program" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Measures acute care utilization and care quality outcomes on the recipient population." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Matched control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "Rising-risk Medicaid patients" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 21631 (p. 15 ✓) |
| arm_description | "Patients targeted for outreach who did not receive intervention, propensity score-matched." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Intervention group" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Rising-risk Medicaid patients" (p. 2 ✓) |
| sample_population_type | "recipients" (p. 2 ✓) |
| sample_expertise | "novice" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 1652 (p. 15 ✓) |
| arm_description | "Received an intervention from the team, which spanned services such as gap closure facilitation, medication assistance, behavioral therapy, and accompaniment to appointments, supported by AI tools." (p. 13 ✓) |
| arm_notes | "Outcomes measured on patients, AI tools utilized by care staff." |
| ai_model | null |
| ai_role | "ai_advice" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Quality metric monitoring" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Program-level metrics comparison over time." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Prior 3 years" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "Targeted geography Medicaid population" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 13 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Quality metrics trajectory over the prior 3 years before intervention implementation." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "First year of implementation" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Targeted geography Medicaid population" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "population_wide" (p. 13 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 64278 (p. 13 ✓) |
| arm_description | "Implementation of the community-based early intervention program, supported by AI tools, over the first year." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "adoption" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Patient outreach and engagement" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Comparison of program outreach rates against literature norms." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Health plan-led outreach efforts" |
| is_baseline | true |
| control_type | "external_norm" (p. 13 ✓) |
| sample_population | "External norm" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Typical health plan-led outreach efforts." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Primary care-embedded efforts" |
| is_baseline | true |
| control_type | "external_norm" (p. 13 ✓) |
| sample_population | "External norm" (p. 13 ✓) |
| sample_population_type | "recipients" (p. 13 ✓) |
| sample_expertise | "novice" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Typical primary care-embedded outreach efforts." (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Waymark early intervention outreach" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "Targeted Medicaid patients" (p. 12 ✓) |
| sample_population_type | "recipients" (p. 12 ✓) |
| sample_expertise | "novice" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 15768 (p. 12 ✓) |
| arm_description | "Patient outreach and engagement by the multidisciplinary intervention team using predictive machine learning models for prioritization." (p. 9 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "adoption" (p. 12 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Cost-benefit analysis" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Program-level ROI analysis." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Prior randomized trial" |
| is_baseline | true |
| control_type | "external_norm" (p. 14 ✓) |
| sample_population | "External norm" (p. 14 ✓) |
| sample_population_type | "recipients" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | 302 (p. 14 ✓) |
| arm_description | "Community health worker and social worker interventions focused on hospital integration in a prior randomized trial." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Waymark early intervention program" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "Early intervention program implementation" (p. 14 ✓) |
| sample_population_type | "recipients" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["USA"] (p. 4 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Early intervention program implementation in the first year." (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_advice" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "adoption" (p. 10 ✓) |

## The assembled record and its checks

5 task(s), 11 arm(s), 24 result row(s) (12 reference-arm rows, 24 marked main). Quotes found: 164/164.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Intake administrative time per patient | full sample |  | reference | ✓ |  | 38.0 |  |  |  |  | text |
| T1 | T1 | C | Intake administrative time per patient | full sample |  | main | ✓ |  | 25.0 |  | 34.2% |  |  | text |
| T2 | C2 |  | All-cause acute events | full sample | 6-month follow-up | reference | ✓ | 21631 | 220.4 |  |  |  |  | Figure 4, row Relative reduction in all-cause acute events |
| T2 | T2 | C2 | All-cause acute events | full sample | 6-month follow-up | main | ✓ | 1652 | 169.9 |  | 22.9% |  | <0.0001 | Figure 4, row Relative reduction in all-cause acute events |
| T2 | C2 |  | Ambulatory care–sensitive hospitalizations | full sample | 6-month follow-up | reference | ✓ | 21631 | 19.4 |  |  |  |  | Figure 4, row Reduction in ambulatory care–sensitive hospitalizations |
| T2 | T2 | C2 | Ambulatory care–sensitive hospitalizations | full sample | 6-month follow-up | main | ✓ | 1652 | 10.0 |  | 48.3% |  | <0.0001 | Figure 4, row Reduction in ambulatory care–sensitive hospitalizations |
| T2 | C2 |  | Ambulatory care–sensitive ED visits | full sample | 6-month follow-up | reference | ✓ | 21631 | 76.6 |  |  |  |  | Figure 4, row Reduction in ambulatory care–sensitive ED visits |
| T2 | T2 | C2 | Ambulatory care–sensitive ED visits | full sample | 6-month follow-up | main | ✓ | 1652 | 61.0 |  | 20.4% |  | 0.006 | Figure 4, row Reduction in ambulatory care–sensitive ED visits |
| T2 | C2 |  | All-cause hospitalizations | full sample | 6-month follow-up | reference | ✓ | 21631 |  |  |  |  |  | Figure 4, row Reduction in hospitalizations |
| T2 | T2 | C2 | All-cause hospitalizations | full sample | 6-month follow-up | main | ✓ | 1652 |  |  | 39.4% |  |  | Figure 4, row Reduction in hospitalizations |
| T2 | C2 |  | All-cause emergency visits | full sample | 6-month follow-up | reference | ✓ | 21631 |  |  |  |  |  | Figure 4, row Reduction in emergency visits |
| T2 | T2 | C2 | All-cause emergency visits | full sample | 6-month follow-up | main | ✓ | 1652 |  |  | 19.1% |  |  | Figure 4, row Reduction in emergency visits |
| T3 | C3 |  | Change in preselected quality metrics | full sample |  | reference | ✓ |  | -2.7 |  |  |  |  | text |
| T3 | T3 | C3 | Change in preselected quality metrics | full sample |  | main | ✓ | 64278 | 11.8 |  |  |  |  | text |
| T4 | C4 |  | Reach rate | full sample |  | reference | ✓ |  | 15.0 |  |  |  |  | text |
| T4 | T4 | C4 | Reach rate | full sample |  | main | ✓ | 15768 | 41.2 |  |  |  |  | text |
| T4 | C4 |  | Intervention rate | full sample |  | reference | ✓ |  | 8.0 |  |  |  |  | text |
| T4 | T4 | C4 | Intervention rate | full sample |  | main | ✓ | 6494 | 25.4 |  |  |  |  | text |
| T4 | C5 |  | Reach rate | full sample |  | reference | ✓ |  | 64.9 |  |  |  |  | text |
| T4 | T4 | C5 | Reach rate | full sample |  | main | ✓ | 15768 | 41.2 |  |  |  |  | text |
| T4 | C5 |  | Intervention rate | full sample |  | reference | ✓ |  | 40.0 |  |  |  |  | text |
| T4 | T4 | C5 | Intervention rate | full sample |  | main | ✓ | 6494 | 25.4 |  |  |  |  | text |
| T5 | C6 |  | Benefit to cost ratio | full sample |  | reference | ✓ | 302 | 2.47 |  |  |  |  | text |
| T5 | T5 | C6 | Benefit to cost ratio | full sample |  | main | ✓ |  | 3.73 |  |  |  |  | text |

### Checks: 2 failing, 8 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = 23283 does not appear in its quote
- **fail** `tasks[4].results[0].stats:mean` number_not_in_quote: mean = 2.47 does not appear in its quote
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 21631 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].stats:n` n_not_in_quote: n = 21631 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[4].stats:n` n_not_in_quote: n = 21631 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[0].stats:n` number_on_page_not_in_quote: n = 302 is on the cited page but not in the quote
- **info** `tasks[0].results[1].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[1].results[1].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[1].results[3].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[1].results[5].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)

## Stability across runs (primary vs r2)

- tasks: 5 of 5 aligned (5 in r2); arms 11 of 11; outcomes 11 of 11
- estimands: 13 in both runs, 0 only here, 0 only in r2
- estimates: 12 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 14/20, arms 68/88
- design cells over 0 runs and the primary: 82 agree, 29 settled by a majority (uncertainty marker), 6 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality',) (1), ('productivity',) (1), () (1)
- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also other (1)
- `tasks[0].soc_major_group`: 3 readings, no majority: 29 (1), 31 (1), 21 (1)
- `tasks[0].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
- `tasks[1].task_label`: None by 2 of 3 readings; also customer_interaction (1)
- `tasks[1].soc_major_group`: 3 readings, no majority: None (1), not_applicable (1), 21 (1)
- `tasks[1].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[1].task_embodiment`: None by 2 of 3 readings; also co_present (1)
- `tasks[1].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
- `tasks[1].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
- `tasks[2].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[2].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
- `tasks[2].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
- `tasks[3].task_label`: None by 2 of 3 readings; also customer_interaction (1)
- `tasks[3].soc_major_group`: 3 readings, no majority: None (1), not_applicable (1), 21 (1)
- `tasks[3].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[3].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[3].arms[0].sample_population_type`: 3 readings, no majority: recipients (1), general_population (1), other (1)
- `tasks[3].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[3].arms[1].sample_population_type`: 3 readings, no majority: recipients (1), general_population (1), other (1)
- `tasks[3].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[3].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[3].arms[2].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
- `tasks[3].arms[2].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[4].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also other (1)
- `tasks[4].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[4].arms[1].ai_role`: 'ai_advice' by 2 of 3 readings; also other (1)
- `tasks[4].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also experimental_access (1)
