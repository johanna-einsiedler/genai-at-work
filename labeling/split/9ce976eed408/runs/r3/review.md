# Split extraction, a trial — A Pragmatic Randomized Trial of an EHR-Integrated Generative AI Chart Summarization Tool for Ambulatory Clinicians (9ce976eed408)

Four passes run 2026-11-17 11:40 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 34,071 input and 10,633 output tokens, about $0.20. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Ambulatory clinical practice and pre-charting | Outpatient clinicians conducted their usual ambulatory clinical practice and pre-charting over a 90-day period, with the intervention group receiving access to an AI chart summarization tool. | 284 outpatient clinicians across forty-two specialties | p. 3 ✓ “284 outpatient clinicians across forty-8 two specialties were assigned 1:1 to Epic's outpatient chart summarization tool or a usual-care 9 control arm over 90 days” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Usual care control | Usual clinical practice without the chart summarization tool | Outpatient clinicians | 142 | p. 23 ✓ “Intervention (N=142) \| Control (N=142)” | p. 3 ✓ “were assigned 1:1 to Epic's outpatient chart summarization tool or a usual-care 9 control arm over 90 days” |
| C2 | T1 | yes | none | Descriptive reference | No comparison (single arm descriptive statistic) | Intervention arm clinicians |  |  | p. 3 ✓ “Descriptive statistics included interaction and usage of the tool.” |
| T1 | T1 |  |  | Generative AI chart summarization tool | Optional access to an EHR-integrated AI chart summarization tool (Outpatient Insights) that automatically generates summaries of recent clinical notes. | Outpatient clinicians | 142 | p. 23 ✓ “Intervention (N=142) \| Control (N=142)” | p. 7 ✓ “Intervention arm participants continued usual clinical practice with optional access to the tool, 9 presented in an easily accessible sidebar in the patient’s chart” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Physician task load (PTL) | 0-400 scale | down | subjective |  | other | worker | survey | p. 8 ✓ “The prespecified primary outcome was physician task load (PTL), adapted from the validated 4 NASA Task Load Index and administered with items framed to the pre-charting context” |
| O2 | Modified total chart time per encounter | seconds/encounter | down | performance | duration | productivity_time | worker | EHR data | p. 8 ✓ “Modified total chart time per encounter, 18 derived from the User Action Log (UAL) within Caboodle (Epic's enterprise data warehouse), 19 quantified the time clinicians spent reviewing patient charts” |
| O3 | Time outside scheduled hours | minutes/day | down | performance | duration | productivity_time | worker | EHR data | p. 9 ✓ “Signal metric “time outside scheduled hours” was captured to account for pre-charting that 1 occurs outside of a clinician’s clinical hours” |
| O4 | PFI: professional fulfillment | 0-4 scale | up | subjective |  | secondary_outcome | worker | survey | p. 8 ✓ “The Professional Fulfilment Index (PFI) assesses professional fulfillment and overall burnout (0-13 4 scale” |
| O5 | PFI: work exhaustion | 0-4 scale | down | subjective |  | secondary_outcome | worker | survey | p. 12 ✓ “Overall burnout was lower in the intervention arm (-2 0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -3 0.02” |
| O6 | PFI: interpersonal disengagement | 0-4 scale | down | subjective |  | secondary_outcome | worker | survey | p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, 4 but the CI included zero” |
| O7 | PFI: overall burnout | 0-4 scale | down | subjective |  | secondary_outcome | worker | survey | p. 12 ✓ “Overall burnout was lower in the intervention arm (-2 0.20; 95% CI, -0.38 to -0.01” |
| O8 | Feel that pre-charting was efficient and effective | 5-point scale | up | subjective |  | secondary_outcome | worker | survey | p. 8 ✓ “Three additional post-study novel survey 15 items, each rated on a five-point Likert scale, assessed clinicians' perceptions of their pre-16 charting effectiveness” |
| O9 | Feel well-prepared for visits | 5-point scale | up | subjective |  | secondary_outcome | worker | survey | p. 8 ✓ “Three additional post-study novel survey 15 items, each rated on a five-point Likert scale, assessed clinicians' perceptions of their pre-16 charting effectiveness” |
| O10 | Pre-charting prevents lookup | 5-point scale | up | subjective |  | secondary_outcome | worker | survey | p. 8 ✓ “Three additional post-study novel survey 15 items, each rated on a five-point Likert scale, assessed clinicians' perceptions of their pre-16 charting effectiveness” |
| O11 | Proportion of generated summaries interacted with | percentage | up | behaviour |  | adoption_usage | worker | EHR logs | p. 11 ✓ “The proportion of generated summaries interacted with 8 declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3” |
| O12 | Proportion of clinicians using the tool at least once per month | percentage | up | behaviour |  | adoption_usage | worker | EHR logs | p. 11 ✓ “The proportion of 9 intervention-arm clinicians who used the tool at least once during each month declined” |
| O13 | Copy rate among interacted-with summaries | percentage | up | behaviour |  | adoption_usage | worker | EHR logs | p. 11 ✓ “The copy rate among interacted-with 13 summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 14 3” |
| O14 | System usability scale (SUS) | 0-100 score | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “The SUS’s 10-item questionnaire evaluated how comfortable clinicians 5 were using the tool” |
| O15 | Net promoter score (NPS) | score (-100 to 100) | up | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “The NPS 6 summarizes consumer satisfaction using a single question asking respondents how likely they are 7 to recommend the tool” |
| O16 | Perceived frequency of bias | 5-point scale | down | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “The post-study survey also assessed prespecified safety-related topics using five-point Likert 11 items, including clinician-perceived frequency of clinically significant inaccuracies and biases” |
| O17 | Perceived frequency of clinically significant inaccuracy | 5-point scale | down | subjective |  | secondary_outcome | worker | survey | p. 9 ✓ “The post-study survey also assessed prespecified safety-related topics using five-point Likert 11 items, including clinician-perceived frequency of clinically significant inaccuracies and biases” |
| O18 | Frequency of needing to verify summary contents | percentage / 5-point scale | down | subjective |  | secondary_outcome | worker | survey | p. 13 ✓ “On the corresponding verification frequency item (n=118), 19 clinicians (16.1%) 11 reported needing to verify summary contents never or rarely” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Physician task load (PTL), for full sample, at Follow-up | p. 11 ✓ “The 18 adjusted between-arm difference at follow-up was −27.4 points (95% CI, −49.4 to −5.3; P=0.02) 19 (Table 2” |
| E2 | T1 | T1 vs C | O2 | full sample | Learning curve (month 1) | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Modified total chart time per encounter, for full sample, at Learning curve (month 1) | p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 15 seconds during month 1 (95% CI, -24.1 to 11.6) and -1.2 seconds during steady state (95% CI, -16 19.0 to 16.6” |
| E3 | T1 | T1 vs C | O2 | full sample | Steady state (months 2 to 3) | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Modified total chart time per encounter, for full sample, at Steady state (months 2 to 3) | p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 15 seconds during month 1 (95% CI, -24.1 to 11.6) and -1.2 seconds during steady state (95% CI, -16 19.0 to 16.6” |
| E4 | T1 | T1 vs C | O3 | full sample | Learning curve (month 1) | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Time outside scheduled hours, for full sample, at Learning curve (month 1) | p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 17 minutes per day during month 1 (95% CI, -5.9 to 9.0) and -0.2 minutes per day during steady 18 state (95% CI, -7.6 to 7.2” |
| E5 | T1 | T1 vs C | O3 | full sample | Steady state (months 2 to 3) | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Time outside scheduled hours, for full sample, at Steady state (months 2 to 3) | p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 17 minutes per day during month 1 (95% CI, -5.9 to 9.0) and -0.2 minutes per day during steady 18 state (95% CI, -7.6 to 7.2” |
| E6 | T1 | T1 vs C | O4 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on PFI: professional fulfillment, for full sample, at Follow-up | p. 12 ✓ “Overall professional fulfillment showed little between-arm difference at follow-up (adjusted 1 difference, +0.04; 95% CI, -0.16 to 0.25” |
| E7 | T1 | T1 vs C | O5 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on PFI: work exhaustion, for full sample, at Follow-up | p. 12 ✓ “Overall burnout was lower in the intervention arm (-2 0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -3 0.02” |
| E8 | T1 | T1 vs C | O6 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on PFI: interpersonal disengagement, for full sample, at Follow-up | p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, 4 but the CI included zero (-0.15; 95% CI, -0.34 to 0.05” |
| E9 | T1 | T1 vs C | O7 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on PFI: overall burnout, for full sample, at Follow-up | p. 12 ✓ “Overall burnout was lower in the intervention arm (-2 0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -3 0.02” |
| E10 | T1 | T1 vs C | O8 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Feel that pre-charting was efficient and effective, for full sample, at Follow-up | p. 12 ✓ “Between-arm differences on the three pre-charting perception items were small and crossed the null, with adjusted differences of ... +0.20 for agreement that pre-charting was efficient and effective” |
| E11 | T1 | T1 vs C | O9 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Feel well-prepared for visits, for full sample, at Follow-up | p. 12 ✓ “Between-arm differences on the three pre-charting perception items were small and crossed the 9 null, with adjusted differences of -0.04 for feeling well-prepared for visits” |
| E12 | T1 | T1 vs C | O10 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In T1, T1 versus C on Pre-charting prevents lookup, for full sample, at Follow-up | p. 12 ✓ “Between-arm differences on the three pre-charting perception items were small and crossed the null, with adjusted differences of ... -0.13 for agreement that pre-charting prevents lookup during visits” |
| E13 | T1 | T1 vs C2 | O11 | full sample | Month 1 | other |  | Figure 2 | In T1, T1 versus C2 on Proportion of generated summaries interacted with, for full sample, at Month 1 | p. 11 ✓ “The proportion of generated summaries interacted with 8 declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3” |
| E14 | T1 | T1 vs C2 | O11 | full sample | Month 2 | other |  | Figure 2 | In T1, T1 versus C2 on Proportion of generated summaries interacted with, for full sample, at Month 2 | p. 11 ✓ “The proportion of generated summaries interacted with 8 declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3” |
| E15 | T1 | T1 vs C2 | O11 | full sample | Month 3 | other |  | Figure 2 | In T1, T1 versus C2 on Proportion of generated summaries interacted with, for full sample, at Month 3 | p. 11 ✓ “The proportion of generated summaries interacted with 8 declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3” |
| E16 | T1 | T1 vs C2 | O12 | full sample | Month 1 | other |  | Figure 2 | In T1, T1 versus C2 on Proportion of clinicians using the tool at least once per month, for full sample, at Month 1 | p. 11 ✓ “The proportion of 9 intervention-arm clinicians who used the tool at least once during each month declined from 10 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5% (95% CI, 69.9 to 83.6) in month 2 and 66.2% 11 (95% CI, 58.1 to 73.5) in month 3” |
| E17 | T1 | T1 vs C2 | O12 | full sample | Month 2 | other |  | Figure 2 | In T1, T1 versus C2 on Proportion of clinicians using the tool at least once per month, for full sample, at Month 2 | p. 11 ✓ “The proportion of 9 intervention-arm clinicians who used the tool at least once during each month declined from 10 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5% (95% CI, 69.9 to 83.6) in month 2 and 66.2% 11 (95% CI, 58.1 to 73.5) in month 3” |
| E18 | T1 | T1 vs C2 | O12 | full sample | Month 3 | other |  | Figure 2 | In T1, T1 versus C2 on Proportion of clinicians using the tool at least once per month, for full sample, at Month 3 | p. 11 ✓ “The proportion of 9 intervention-arm clinicians who used the tool at least once during each month declined from 10 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5% (95% CI, 69.9 to 83.6) in month 2 and 66.2% 11 (95% CI, 58.1 to 73.5) in month 3” |
| E19 | T1 | T1 vs C2 | O13 | full sample | Month 1 | other |  | Figure 2 | In T1, T1 versus C2 on Copy rate among interacted-with summaries, for full sample, at Month 1 | p. 11 ✓ “The copy rate among interacted-with 13 summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 14 3” |
| E20 | T1 | T1 vs C2 | O13 | full sample | Month 2 | other |  | Figure 2 | In T1, T1 versus C2 on Copy rate among interacted-with summaries, for full sample, at Month 2 | p. 11 ✓ “The copy rate among interacted-with 13 summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 14 3” |
| E21 | T1 | T1 vs C2 | O13 | full sample | Month 3 | other |  | Figure 2 | In T1, T1 versus C2 on Copy rate among interacted-with summaries, for full sample, at Month 3 | p. 11 ✓ “The copy rate among interacted-with 13 summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 14 3” |
| E22 | T1 | T1 vs C2 | O14 | full sample |  | other |  | Figure 3 | In T1, T1 versus C2 on System usability scale (SUS), for full sample | p. 12 ✓ “The SUS produced a mean total score of 74.1 (SD, 16.3; n=116).” |
| E23 | T1 | T1 vs C2 | O15 | full sample |  | other |  | Figure 3 | In T1, T1 versus C2 on Net promoter score (NPS), for full sample | p. 13 ✓ “For NPS, 118 clinicians responded ... yielding an NPS of -22.” |
| E24 | T1 | T1 vs C2 | O16 | full sample |  | other |  | Figure 3 | In T1, T1 versus C2 on Perceived frequency of bias, for full sample | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 9 2]; scale, 1=never to 5=always” |
| E25 | T1 | T1 vs C2 | O17 | full sample |  | other |  | Figure 3 | In T1, T1 versus C2 on Perceived frequency of clinically significant inaccuracy, for full sample | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians... and clinically significant inaccuracy by 68.6% (median, 2 [IQR, 2 to 3]).” |
| E26 | T1 | T1 vs C2 | O18 | full sample |  | other |  | Figure 3 | In T1, T1 versus C2 on Frequency of needing to verify summary contents, for full sample | p. 13 ✓ “On the corresponding verification frequency item (n=118), 19 clinicians (16.1%) 11 reported needing to verify summary contents never or rarely” |

## b. The exhibits as printed

### Table 1 (p. 23) — Baseline characteristics of participants by study group

Cells found on the page: 59/59 (table_cells).

| Characteristic | Intervention (N=142) | Control (N=142) |
|---|---|---|
| Sex, No. (%) |  |  |
| Female | 71 (50.0) | 70 (49.3) |
| Male | 67 (47.2) | 68 (47.9) |
| Other | 1 (0.7) | 0 (0.0) |
| Prefer not to answer | 3 (2.1) | 4 (2.8) |
| Age range, years, No. (%) |  |  |
| 25 to 34 | 23 (16.2) | 20 (14.1) |
| 35 to 44 | 66 (46.5) | 72 (50.7) |
| 45 to 54 | 28 (19.7) | 26 (18.3) |
| 55 to 64 | 17 (12.0) | 13 (9.2) |
| 65 or older | 6 (4.2) | 3 (2.1) |
| Prefer not to answer | 2 (1.4) | 8 (5.6) |
| Race, No. (%) |  |  |
| Asian | 53 (37.3) | 49 (34.5) |
| Black or African American | 2 (1.4) | 3 (2.1) |
| White | 65 (45.8) | 61 (43.0) |
| Multiple | 6 (4.2) | 5 (3.5) |
| Other | 7 (4.9) | 7 (4.9) |
| Prefer not to answer | 9 (6.3) | 17 (12.0) |
| Hispanic, Latino, or Spanish origin, No. (%) |  |  |
| Yes | 8 (5.6) | 2 (1.4) |
| No | 126 (88.7) | 131 (92.3) |
| Prefer not to answer | 8 (5.6) | 9 (6.3) |
| Specialty, No. (%) |  |  |
| Primary care | 78 (54.9) | 61 (43.0) |
| Medical specialties | 59 (41.5) | 66 (46.5) |
| Surgical specialties | 5 (3.5) | 15 (10.6) |
| Clinic days per week, median (IQR) | 4.0 (2.5 to 4.5) | 3.5 (2.5 to 4.5) |
| Randomization metrics, median (IQR) |  |  |
| Baseline modified total chart time per encounter, sec | 176.7 (121.9 to 232.1) | 178.9 (122.0 to 236.4) |
| Baseline physician task load | 217.5 (157.0 to 270.0) | 218.0 (160.0 to 270.0) |
| Active ambient scribe license, No. (%) |  |  |
| Yes | 118 (83.1) | 118 (83.1) |
| No | 24 (16.9) | 24 (16.8) |

*Notes:* Data are presented as No. (%) or median (interquartile range [IQR]), as appropriate. Physician task load was measured on a 0 to 400 scale adapted from the NASA Task Load Index, with higher scores indicating greater task load.

### Table 2 (p. 25) — Adjusted effects of the chart summarization tool on physician task load, pre-charting time, and professional fulfillment

Cells found on the page: 36/36 (table_cells).

| Outcome | Time Point | Effect estimate | 95% CI |
|---|---|---|---|
| Primary outcome |  |  |  |
| Physician task load/i1 | Follow-up | −27.4 | −49.4 to −5.3 |
| Exploratory outcomes: EHR-derived |  |  |  |
| Modified total chart time, sec/encounter | Learning curve (month 1) | -6.2 | -24.1 to 11.6 |
| Modified total chart time, sec/encounter | Steady state (months 2 to 3) | -1.2 | -19.0 to 16.6 |
| Time outside scheduled hours, min/day | Learning curve (month 1) | +1.5 | -5.9 to 9.0 |
| Time outside scheduled hours, min/day | Steady state (months 2 to 3) | -0.2 | -7.6 to 7.2 |
| Exploratory outcomes: Self-reported |  |  |  |
| PFI: professional fulfillment/i1 | Follow-up | +0.04 | -0.16 to 0.25 |
| PFI: work exhaustion/i1 | Follow-up | -0.24 | -0.47 to -0.02 |
| PFI: interpersonal disengagement/i1 | Follow-up | -0.15 | -0.34 to 0.05 |
| PFI: overall burnout/i1 | Follow-up | -0.20 | -0.38 to -0.01 |
| Feel that pre-charting was efficient and effective/i1 | Follow-up | +0.20 | -0.10 to 0.51 |
| Feel well-prepared for visits/i1 | Follow-up | -0.04 | -0.33 to 0.25 |
| Pre-charting prevents lookup/i1 | Follow-up | -0.13 | -0.33 to 0.08 |

*Notes:* Values represent adjusted between-arm differences at the indicated period, estimated from a linear mixed model with random clinician effects, adjusting for age, sex, specialty, number of clinic half-days per week, baseline PTL, baseline modified total chart time per encounter, and ambient scribe access (Supplement). PFI denotes Professional Fulfillment Index; CI, confidence interval. /i1 Physician task load, adapted from the NASA Task Load Index, ranges from 0 to 400, with higher scores indicating greater task load. A minimally important difference has not been established for this adapted scale. /i1 Professional Fulfillment Index domains are scored on a 0 to 4 scale. Higher scores indicate greater professional fulfillment for the fulfillment domain and greater burnout for the work exhaustion, interpersonal disengagement, and overall burnout domains. A minimally important difference has not been established. /i1 Measured on a 5-point agree-disagree scale, with higher scores indicating greater agreement. A minimally important difference has not been established.

### Table 3 (p. 26) — Qualitative Categories of Concerns Reported in the Post-Intervention Survey

Cells found on the page: 6/6 (table_cells).

| Category | No. of clinicians (N=52) | Representative comment |
|---|---|---|
| Tool limitations | 18 | "The lack of inclusion of media and imaging for my line of work in obstetrics and maternal–fetal medicine leads to inaccuracies related to pregnancy encounters." |
| Inaccurate information | 16 | "The HCC billing code is being misinterpreted as hepatocellular carcinoma. At times, patients were also mislabeled as having cholangiocarcinoma." |
| Generality and relevance | 12 | "It was not necessarily inaccuracies; rather, the summary emphasized elements of the history or status that were not relevant." |
| Trust barriers | 3 | "I am concerned that if I do not double-check the information, I may accidentally incorporate inaccurate information." |
| Omissions | 2 | "Missed a surgery." |
| Workflow and speed | 1 | "I kind of gave up on it after I realized it was not saving me that much time." |

*Notes:* Free-text responses were collected from intervention-arm clinicians using the survey item, "Please share any examples of tool-generated inaccuracies or biases you observed, including whether specific issues occurred consistently." Of 95 clinicians who responded, 4 responses were uninterpretable and were excluded. Among the 91 responses, 35 (38.5%) reported no observed inaccuracies or biases, 4 (4.4%) comment not addressing accuracy or bias, and 52 (57.1%) reported at least one concern. Each response was assigned to a single, mutually exclusive category. Quotations were lightly edited for spelling, punctuation, and clarity without changing meaning.

### Figure 1 (p. 31) — CONSORT-AI flow diagram.

Displays the flow of participants through the trial, including eligibility assessment, exclusion reasons, randomization, and follow-up survey completion.

| label | value |
|---|---|
| Assessed for eligibility | N = 404 |
| Excluded | N = 120 |
| Already had access | N = 8 |
| Did not complete survey | N = 105 |
| Ineligible | N = 7 |
| Randomized | N = 284 |
| Intervention Arm | N = 142 |
| Control Arm | N = 142 |
| Intervention Arm Post-study survey completed | 119 |
| Intervention Arm Lost to follow-up | 23 |
| Control Arm Post-study survey completed | 118 |
| Control Arm Lost to follow-up | 24 |
| Analyzed | N = 284 |

Numbers found on the page: 13/13.

### Figure 2 (p. 32) — Tool utilization across the three study months.

Displays tool utilization metrics across three study periods, showing the proportion of summaries interacted with, the proportion of clinicians using the tool, and the copy rate.

| label | value |
|---|---|
| Summaries interacted with (total) Period 1 | 21.5% |
| Summaries interacted with (total) Period 2 | 12.0% |
| Summaries interacted with (total) Period 3 | 10.5% |
| Manually generated summaries Period 1 | 16.3% |
| Manually generated summaries Period 2 | 7.5% |
| Manually generated summaries Period 3 | 6.2% |
| Auto-generated summaries interacted with Period 1 | 5.2% |
| Auto-generated summaries interacted with Period 2 | 4.5% |
| Auto-generated summaries interacted with Period 3 | 4.4% |
| Generated Period 1 | 21,847 |
| Generated Period 2 | 22,706 |
| Generated Period 3 | 29,921 |
| Clinicians using tool at least once Period 1 | 88.7% |
| Clinicians using tool at least once Period 2 | 77.5% |
| Clinicians using tool at least once Period 3 | 66.2% |
| Copied summaries as % of summaries interacted with Period 1 | 17.7% |
| Copied summaries as % of summaries interacted with Period 2 | 24.9% |
| Copied summaries as % of summaries interacted with Period 3 | 27.3% |

Numbers found on the page: 18/18.

### Figure 3 (p. 33) — Post-intervention survey responses.

Displays the distribution of responses to the tool-specific questions, SUS, and likelihood to recommend item.

| label | value |
|---|---|
| Likelihood to recommend 0 | 3% |
| Likelihood to recommend 2 | 8% |
| Likelihood to recommend 3 | 4% |
| Likelihood to recommend 4 | 8% |
| Likelihood to recommend 5 | 12% |
| Likelihood to recommend 6 | 11% |
| Likelihood to recommend 7 | 15% |
| Likelihood to recommend 8 | 10% |
| Likelihood to recommend 9 | 11% |
| Likelihood to recommend 10 | 15% |
| NPS | -22 |

Numbers found on the page: 11/11.

### Figure S1 (p. 34) — Number of selections by patient complexity and visit type

Bar chart displaying the number of selections for contexts in which the tool was considered most useful.

| label | value |
|---|---|
| Socially Complex Patients | 11 |
| Less Medically Complex Patients | 25 |
| Visits with established patients | 28 |
| Visits with new patients | 61 |
| Medically Complex Patients | 63 |

Numbers found on the page: 5/5.

### Numbers stated in the text

- p. 6 ✓ “Enrolled participants (N = 284) were randomized 1:1 to either the intervention or control group 7 over a 90-day period from midnight of February 23 to May 23, 2026” — Sample size and study duration
- p. 6 ✓ “The intervention window was 15 divided into three monthly periods for utilization analyses: month 1 (February 23 to March 21, 16 2026), month 2 (March 22 to April 18, 2026), and month 3 (April 19 to May 23, 2026” — Study period divisions
- p. 7 ✓ “Of 404 clinicians who expressed interest, 120 were excluded because they already had access to 6 the tool (n=8), did not complete the baseline survey (n=105), or were ineligible (n=7) (Figure 1” — Participant exclusion reasons
- p. 10 ✓ “A total of 284 clinicians were enrolled (Table 1).” — Total enrolled clinicians
- p. 10 ✓ “Approximately half of clinicians in both arms 18 were 35 to 44 years old (46.5% intervention, 50.7% control), and 83.1% of the intervention arm 19 and 83.2% of the control arm held an active ambient AI scribe license” — Clinician demographics and AI scribe access
- p. 10 ✓ “The post-study survey 20 was completed by 119 of 142 (83.8%) intervention-arm clinicians and 118 of 142 (83.1%) 21 control-arm clinicians” — Survey completion rates
- p. 11 ✓ “A total of 74,474 summaries were generated across the trial, of which 10,591 (14.2%) were 4 interacted with by a clinician (defined as manual generation or an auto-generated summary with 5 recorded clinician interaction; Figure 2A” — Total summaries generated and interacted with
- p. 11 ✓ “Interacted-with summaries comprised 7,120 manually 6 generated summaries (9.6% of generated) and 3,471 auto-generated summaries with recorded 7 clinician interaction (4.7% of generated” — Breakdown of interacted-with summaries
- p. 11 ✓ “The proportion of generated summaries interacted with 8 declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3” — Decline in summary interactions over time
- p. 11 ✓ “The proportion of 9 intervention-arm clinicians who used the tool at least once during each month declined from 10 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5% (95% CI, 69.9 to 83.6) in month 2 and 66.2% 11 (95% CI, 58.1 to 73.5) in month 3 (Figure 2B” — Decline in tool usage among clinicians
- p. 11 ✓ “Of the 10,591 interacted-with summaries, 2,376 12 (22.4%) had content copied into the clinical note” — Content copy rate from summaries
- p. 11 ✓ “The copy rate among interacted-with 13 summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 14 3 (Figure 2C” — Increase in copy rate over time
- p. 11 ✓ “Mean PTL decreased from 210.1 (SD, 87.5) at baseline to 193.4 (SD, 91.7) at follow-up in the 17 intervention arm and increased from 210.9 (SD, 89.7) to 218.2 (SD, 86.7) in the control arm” — Physician task load changes
- p. 11 ✓ “The 18 adjusted between-arm difference at follow-up was −27.4 points (95% CI, −49.4 to −5.3; P=0.02) 19 (Table 2” — Adjusted difference in physician task load
- p. 12 ✓ “Overall professional fulfillment showed little between-arm difference at follow-up (adjusted 1 difference, +0.04; 95% CI, -0.16 to 0.25” — Professional fulfillment outcome
- p. 12 ✓ “Overall burnout was lower in the intervention arm (-2 0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -3 0.02” — Burnout and work exhaustion outcomes
- p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, 4 but the CI included zero (-0.15; 95% CI, -0.34 to 0.05” — Interpersonal disengagement outcome
- p. 12 ✓ “The proportion of clinicians meeting the 5 criterion for burnout (overall burnout ≥ 1.33) rose from 41.5% to 55.6% in the control arm and 6 from 42.3% to 44.9% in the intervention arm” — Proportion of clinicians meeting burnout criterion
- p. 12 ✓ “Between-arm differences on the three pre-charting perception items were small and crossed the 9 null, with adjusted differences of -0.04 for feeling well-prepared for visits (95% CI, -0.33 to 10 0.25), -0.13 for agreement that pre-charting prevents lookup during visits (95% CI, -0.33 to 11 0.08), and +0.20 for agreement that pre-charting was efficient and effective (95% CI, -0.10 to 12 0” — Pre-charting perceptions outcomes
- p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 15 seconds during month 1 (95% CI, -24.1 to 11.6) and -1.2 seconds during steady state (95% CI, -16 19.0 to 16.6” — Modified total chart time outcome
- p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 17 minutes per day during month 1 (95% CI, -5.9 to 9.0) and -0.2 minutes per day during steady 18 state (95% CI, -7.6 to 7.2” — Time outside scheduled hours outcome
- p. 12 ✓ “The SUS produced a mean total score of 74.1 (SD, 16.3; n=116).” — System Usability Scale score
- p. 13 ✓ “13 responded: 57 (48.3%) were classified as detractors (score 0 to 6), 30 (25.4%) as passives (7 to 1 8), and 31 (26.3%) as promoters (9 to 10), yielding an NPS of -22” — Net Promoter Score calculation
- p. 13 ✓ “When asked to identify the contexts in which the summarization tool was most useful (up to two 3 selections permitted), clinicians most frequently selected medically complex patients (63 4 selections) and visits with new patients (61), with fewer selections for visits with established 5 patients (28), less medically complex patients (25), and socially complex patients (11) (Figure 6 S1” — Contexts of tool usefulness
- p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 9 2]; scale, 1=never to 5=always), and clinically significant inaccuracy by 68.6% (median, 2 [IQR, 10 2 to 3” — Reports of bias and inaccuracy
- p. 13 ✓ “On the corresponding verification frequency item (n=118), 19 clinicians (16.1%) 11 reported needing to verify summary contents never or rarely, 51 (43.2%) reported sometimes, 12 and 48 (40.7%) reported often or always (median, 3 [IQR, 3 to 4” — Frequency of verifying summary contents
- p. 13 ✓ “In the post-intervention survey free-text item, 52 of 91 interpretable responses (57.1%) reported 14 at least one concern (Table 3” — Concerns reported in survey
- p. 13 ✓ “The most frequently coded category was tool limitations (18 of 15 52), most often referring to the inability to summarize discrete data such as laboratory or imaging 16 results, followed by inaccurate information (16 of 52” — Most frequent concern categories
- p. 14 ✓ “Omissions were more prominent in this unsolicited feedback (15 of 72 1 [20.8%]) than in the post-intervention survey (2 of 52” — Omissions in unsolicited feedback vs survey

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Physician task load (PTL), for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, panel Primary outcome, col Effect estimate, row Physician task load/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | −27.4 | -27.4 | mean_difference | points |  | [-49.4, -5.3] | 0.02 | P=0.02 |  |  | p. 25 ✓ “Physician task load/i1 \| Follow-up \| −27.4 \| −49.4 to −5.3” | p. 11 ✓ “The 18 adjusted between-arm difference at follow-up was −27.4 points (95% CI, −49.4 to −5.3; P=0.02) 19 (Table 2” |
| est_2 | supporting | text | Unadjusted means at follow-up |  | 218.2 | 86.7 |  | 193.4 | 91.7 |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “Mean PTL decreased from 210.1 (SD, 87.5) at baseline to 193.4 (SD, 91.7) at follow-up in the 17 intervention arm and increased from 210.9 (SD, 89.7) to 218.2 (SD, 86.7) in the control arm” |  |

*Why est_1 is the main estimate:* Primary outcome presented in the main table.

### E2 — In T1, T1 versus C on Modified total chart time per encounter, for full sample, at Learning curve (month 1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -6.2 | -6.2 | mean_difference | seconds |  | [-24.1, 11.6] |  |  |  |  | p. 25 ✓ “Modified total chart time, sec/encounter \| Learning curve (month 1) \| -6.2 \| -24.1 to 11.6” | p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 15 seconds during month 1 (95% CI, -24.1 to 11.6)” |

*Why est_3 is the main estimate:* Main table result for learning curve horizon.

### E3 — In T1, T1 versus C on Modified total chart time per encounter, for full sample, at Steady state (months 2 to 3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -1.2 | -1.2 | mean_difference | seconds |  | [-19.0, 16.6] |  |  |  |  | p. 25 ✓ “Modified total chart time, sec/encounter \| Steady state (months 2 to 3) \| -1.2 \| -19.0 to 16.6” | p. 12 ✓ “and -1.2 seconds during steady state (95% CI, -16 19.0 to 16.6” |

*Why est_4 is the main estimate:* Main table result for steady state horizon.

### E4 — In T1, T1 versus C on Time outside scheduled hours, for full sample, at Learning curve (month 1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | +1.5 | 1.5 | mean_difference | minutes |  | [-5.9, 9.0] |  |  |  |  | p. 25 ✓ “Time outside scheduled hours, min/day \| Learning curve (month 1) \| +1.5 \| -5.9 to 9.0” | p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 17 minutes per day during month 1 (95% CI, -5.9 to 9.0)” |

*Why est_5 is the main estimate:* Main table result for learning curve horizon.

### E5 — In T1, T1 versus C on Time outside scheduled hours, for full sample, at Steady state (months 2 to 3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.2 | -0.2 | mean_difference | minutes |  | [-7.6, 7.2] |  |  |  |  | p. 25 ✓ “Time outside scheduled hours, min/day \| Steady state (months 2 to 3) \| -0.2 \| -7.6 to 7.2” | p. 12 ✓ “and -0.2 minutes per day during steady 18 state (95% CI, -7.6 to 7.2” |

*Why est_6 is the main estimate:* Main table result for steady state horizon.

### E6 — In T1, T1 versus C on PFI: professional fulfillment, for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: professional fulfillment/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | +0.04 | 0.04 | mean_difference | points |  | [-0.16, 0.25] |  |  |  |  | p. 25 ✓ “PFI: professional fulfillment/i1 \| Follow-up \| +0.04 \| -0.16 to 0.25” | p. 12 ✓ “Overall professional fulfillment showed little between-arm difference at follow-up (adjusted 1 difference, +0.04; 95% CI, -0.16 to 0.25” |

*Why est_7 is the main estimate:* Main table result for professional fulfillment.

### E7 — In T1, T1 versus C on PFI: work exhaustion, for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: work exhaustion/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.24 | -0.24 | mean_difference | points |  | [-0.47, -0.02] |  |  |  |  | p. 25 ✓ “PFI: work exhaustion/i1 \| Follow-up \| -0.24 \| -0.47 to -0.02” | p. 12 ✓ “as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -3 0.02” |

*Why est_8 is the main estimate:* Main table result for work exhaustion.

### E8 — In T1, T1 versus C on PFI: interpersonal disengagement, for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: interpersonal disengagement/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.15 | -0.15 | mean_difference | points |  | [-0.34, 0.05] |  |  |  |  | p. 25 ✓ “PFI: interpersonal disengagement/i1 \| Follow-up \| -0.15 \| -0.34 to 0.05” | p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, 4 but the CI included zero (-0.15; 95% CI, -0.34 to 0.05” |

*Why est_9 is the main estimate:* Main table result for interpersonal disengagement.

### E9 — In T1, T1 versus C on PFI: overall burnout, for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: overall burnout/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.20 | -0.2 | mean_difference | points |  | [-0.38, -0.01] |  |  |  |  | p. 25 ✓ “PFI: overall burnout/i1 \| Follow-up \| -0.20 \| -0.38 to -0.01” | p. 12 ✓ “Overall burnout was lower in the intervention arm (-2 0.20; 95% CI, -0.38 to -0.01)” |

*Why est_10 is the main estimate:* Main table result for overall burnout.

### E10 — In T1, T1 versus C on Feel that pre-charting was efficient and effective, for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel that pre-charting was efficient and effective/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | +0.20 | 0.2 | mean_difference | points |  | [-0.1, 0.51] |  |  |  |  | p. 25 ✓ “Feel that pre-charting was efficient and effective/i1 \| Follow-up \| +0.20 \| -0.10 to 0.51” | p. 12 ✓ “and +0.20 for agreement that pre-charting was efficient and effective (95% CI, -0.10 to 12 0” |

*Why est_11 is the main estimate:* Main table result for efficiency perception.

### E11 — In T1, T1 versus C on Feel well-prepared for visits, for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel well-prepared for visits/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.04 | -0.04 | mean_difference | points |  | [-0.33, 0.25] |  |  |  |  | p. 25 ✓ “Feel well-prepared for visits/i1 \| Follow-up \| -0.04 \| -0.33 to 0.25” | p. 12 ✓ “-0.04 for feeling well-prepared for visits (95% CI, -0.33 to 10 0.25)” |

*Why est_12 is the main estimate:* Main table result for preparedness perception.

### E12 — In T1, T1 versus C on Pre-charting prevents lookup, for full sample, at Follow-up

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Pre-charting prevents lookup/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.13 | -0.13 | mean_difference | points |  | [-0.33, 0.08] |  |  |  |  | p. 25 ✓ “Pre-charting prevents lookup/i1 \| Follow-up \| -0.13 \| -0.33 to 0.08” | p. 12 ✓ “-0.13 for agreement that pre-charting prevents lookup during visits (95% CI, -0.33 to 11 0.08)” |

*Why est_13 is the main estimate:* Main table result for lookup prevention perception.

### E13 — In T1, T1 versus C2 on Proportion of generated summaries interacted with, for full sample, at Month 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 1 | Proportion of generated summaries interacted with |  |  |  |  |  |  |  | 21.5% | 21.5 | other | percent |  |  |  |  |  |  | p. 32 ✓ “Summaries interacted with (total) Period 1: 21.5%” | p. 11 ✓ “The proportion of generated summaries interacted with 8 declined from 21.5% in month 1” |

*Why est_14 is the main estimate:* Primary summary descriptive statistic for month 1.

### E14 — In T1, T1 versus C2 on Proportion of generated summaries interacted with, for full sample, at Month 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 2 | Proportion of generated summaries interacted with |  |  |  |  |  |  |  | 12.0% | 12.0 | other | percent |  |  |  |  |  |  | p. 32 ✓ “Summaries interacted with (total) Period 2: 12.0%” | p. 11 ✓ “to 12.0% in month 2” |

*Why est_15 is the main estimate:* Primary summary descriptive statistic for month 2.

### E15 — In T1, T1 versus C2 on Proportion of generated summaries interacted with, for full sample, at Month 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 3 | Proportion of generated summaries interacted with |  |  |  |  |  |  |  | 10.5% | 10.5 | other | percent |  |  |  |  |  |  | p. 32 ✓ “Summaries interacted with (total) Period 3: 10.5%” | p. 11 ✓ “and 10.5% in month 3” |

*Why est_16 is the main estimate:* Primary summary descriptive statistic for month 3.

### E16 — In T1, T1 versus C2 on Proportion of clinicians using the tool at least once per month, for full sample, at Month 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 1 | Proportion of clinicians using tool |  |  |  |  |  |  |  | 88.7% | 88.7 | other | percent |  | [82.5, 92.9] |  |  |  |  | p. 32 ✓ “Clinicians using tool at least once Period 1: 88.7%” | p. 11 ✓ “88.7% (95% CI, 82.5 to 92.9) in month 1” |

*Why est_17 is the main estimate:* Primary clinician usage descriptive statistic for month 1.

### E17 — In T1, T1 versus C2 on Proportion of clinicians using the tool at least once per month, for full sample, at Month 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 2 | Proportion of clinicians using tool |  |  |  |  |  |  |  | 77.5% | 77.5 | other | percent |  | [69.9, 83.6] |  |  |  |  | p. 32 ✓ “Clinicians using tool at least once Period 2: 77.5%” | p. 11 ✓ “to 77.5% (95% CI, 69.9 to 83.6) in month 2” |

*Why est_18 is the main estimate:* Primary clinician usage descriptive statistic for month 2.

### E18 — In T1, T1 versus C2 on Proportion of clinicians using the tool at least once per month, for full sample, at Month 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 3 | Proportion of clinicians using tool |  |  |  |  |  |  |  | 66.2% | 66.2 | other | percent |  | [58.1, 73.5] |  |  |  |  | p. 32 ✓ “Clinicians using tool at least once Period 3: 66.2%” | p. 11 ✓ “and 66.2% 11 (95% CI, 58.1 to 73.5) in month 3” |

*Why est_19 is the main estimate:* Primary clinician usage descriptive statistic for month 3.

### E19 — In T1, T1 versus C2 on Copy rate among interacted-with summaries, for full sample, at Month 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 1 | Copy rate among interacted summaries |  |  |  |  |  |  |  | 17.7% | 17.7 | other | percent |  |  |  |  |  |  | p. 32 ✓ “Copied summaries as % of summaries interacted with 17.7” | p. 11 ✓ “from 17.7% in month 1” |

*Why est_20 is the main estimate:* Primary copy rate descriptive statistic for month 1.

### E20 — In T1, T1 versus C2 on Copy rate among interacted-with summaries, for full sample, at Month 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 2 | Copy rate among interacted summaries |  |  |  |  |  |  |  | 24.9% | 24.9 | other | percent |  |  |  |  |  |  | p. 32 ✓ “Copied summaries as % of summaries interacted with 17.7% 24.9” | p. 11 ✓ “to 24.9% in month 2” |

*Why est_21 is the main estimate:* Primary copy rate descriptive statistic for month 2.

### E21 — In T1, T1 versus C2 on Copy rate among interacted-with summaries, for full sample, at Month 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 3 | Copy rate among interacted summaries |  |  |  |  |  |  |  | 27.3% | 27.3 | other | percent |  |  |  |  |  |  | p. 32 ✓ “Copied summaries as % of summaries interacted with 17.7% 24.9% 27.3” | p. 11 ✓ “and 27.3% in month 14 3 (Figure 2C” |

*Why est_22 is the main estimate:* Primary copy rate descriptive statistic for month 3.

### E22 — In T1, T1 versus C2 on System usability scale (SUS), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Mean system usability scale score |  |  |  | 116 | 74.1 | 16.3 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “The SUS produced a mean total score of 74.1 (SD, 16.3; n=116).” |  |

*Why est_23 is the main estimate:* Mean SUS score reported in the text.

### E23 — In T1, T1 versus C2 on Net promoter score (NPS), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Figure 3, panel Net Promoter Score (NPS) (n = 118) | Net promoter score derived from likelihood to recommend |  |  |  |  |  |  |  | -22 | -22 | other | points |  |  |  |  |  |  | p. 33 ✗ “NPS: -22” | p. 13 ✓ “yielding an NPS of -22” |

*Why est_24 is the main estimate:* NPS value from the survey results.

### E24 — In T1, T1 versus C2 on Perceived frequency of bias, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | text | Percentage of respondents reporting bias never or rarely |  |  |  | 118 |  |  |  | 79.7% | 79.7 | other | percent |  |  |  |  |  |  | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 9 2]; scale, 1=never to 5=always)” |  |

*Why est_25 is the main estimate:* Percentage reporting bias never or rarely, presented in text.

### E25 — In T1, T1 versus C2 on Perceived frequency of clinically significant inaccuracy, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | text | Percentage of respondents reporting clinically significant inaccuracy never or rarely |  |  |  |  |  |  |  | 68.6% | 68.6 | other | percent |  |  |  |  |  |  | p. 13 ✓ “and clinically significant inaccuracy by 68.6% (median, 2 [IQR, 10 2 to 3” |  |

*Why est_26 is the main estimate:* Percentage reporting inaccuracy never or rarely, presented in text.

### E26 — In T1, T1 versus C2 on Frequency of needing to verify summary contents, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | text | Percentage of respondents needing to verify often or always |  |  |  | 118 |  |  |  | 3 | 3 | other | points |  |  |  |  |  |  | p. 13 ✓ “and 48 (40.7%) reported often or always (median, 3 [IQR, 3 to 4” |  |

*Why est_27 is the main estimate:* Percentage reporting often or always verifying summary contents, presented in text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 6 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data", "private_admin_data", "worker_household_survey"] (p. 7 ✗) |
| period_start_year | 2026 (p. 6 ✓) |
| period_start_month | 2 |
| period_end_year | 2026 (p. 6 ✓) |
| period_end_month | 5 |
| sample_size | 284 (p. 6 ✓) |
| preregistered | "yes" (p. 6 ✓) |
| incentivized | "not_stated" (p. 21 ✓) |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | ["other"] [proposed: burnout and well-being] (p. 15 ✓) |
| focus_dimension | ["supply"] (p. 15 ✓) |
| study_notes | "Pragmatic RCT at UCLA Health evaluating Epic's Outpatient Insights chart summarization tool on clinician task load and burnout." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Ambulatory clinical practice and pre-charting" |
| task_label | "other" [proposed: clinical practice and chart review] (p. 1 ✗) |
| soc_major_group | "29" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "co_present" (p. 7 ✓) |
| task_notes | "The task being evaluated is the pre-charting and visit preparation component of ambulatory clinical practice." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Usual care control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "ambulatory physicians and advanced practice providers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 142 (p. 23 ✓) |
| arm_description | "Usual clinical practice without the chart summarization tool" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✗) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Descriptive reference" |
| is_baseline | true |
| control_type | "none" (p. 3 ✓) |
| sample_population | "intervention arm clinicians" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "No comparison (single arm descriptive statistic)" (p. 3 ✓) |
| arm_notes | "A reference arm to capture descriptive statistics of usage among the intervention group." |
| ai_model | "Epic's outpatient chart summarization tool (Outpatient Insights)" (p. 3 ✓) |
| ai_role | "other" [proposed: AI chart summarization] (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "observed_usage" (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Generative AI chart summarization tool" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "ambulatory physicians and advanced practice providers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 142 (p. 23 ✓) |
| arm_description | "Optional access to an EHR-integrated AI chart summarization tool (Outpatient Insights) that automatically generates summaries of recent clinical notes." (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Epic's outpatient chart summarization tool (Outpatient Insights)" (p. 6 ✓) |
| ai_role | "other" [proposed: AI chart summarization] (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 53 result row(s) (26 reference-arm rows, 52 marked main). Quotes found: 114/135.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Physician task load (PTL) | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Primary outcome, col Effect estimate, row Physician task load/i1 |
| T1 | T1 | C | Physician task load (PTL) | full sample | Follow-up | main | ✓ |  |  |  | −27.4 |  | 0.02 | Table 2, panel Primary outcome, col Effect estimate, row Physician task load/i1 |
| T1 | T1 | C | Physician task load (PTL) | full sample | Follow-up | supporting |  |  | 193.4 | 91.7 |  |  |  | text |
| T1 | C |  | Modified total chart time per encounter | full sample | Learning curve (month 1) | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter |
| T1 | T1 | C | Modified total chart time per encounter | full sample | Learning curve (month 1) | main | ✓ |  |  |  | -6.2 |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter |
| T1 | C |  | Modified total chart time per encounter | full sample | Steady state (months 2 to 3) | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter |
| T1 | T1 | C | Modified total chart time per encounter | full sample | Steady state (months 2 to 3) | main | ✓ |  |  |  | -1.2 |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter |
| T1 | C |  | Time outside scheduled hours | full sample | Learning curve (month 1) | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day |
| T1 | T1 | C | Time outside scheduled hours | full sample | Learning curve (month 1) | main | ✓ |  |  |  | +1.5 |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day |
| T1 | C |  | Time outside scheduled hours | full sample | Steady state (months 2 to 3) | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day |
| T1 | T1 | C | Time outside scheduled hours | full sample | Steady state (months 2 to 3) | main | ✓ |  |  |  | -0.2 |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day |
| T1 | C |  | PFI: professional fulfillment | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: professional fulfillment/i1 |
| T1 | T1 | C | PFI: professional fulfillment | full sample | Follow-up | main | ✓ |  |  |  | +0.04 |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: professional fulfillment/i1 |
| T1 | C |  | PFI: work exhaustion | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: work exhaustion/i1 |
| T1 | T1 | C | PFI: work exhaustion | full sample | Follow-up | main | ✓ |  |  |  | -0.24 |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: work exhaustion/i1 |
| T1 | C |  | PFI: interpersonal disengagement | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: interpersonal disengagement/i1 |
| T1 | T1 | C | PFI: interpersonal disengagement | full sample | Follow-up | main | ✓ |  |  |  | -0.15 |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: interpersonal disengagement/i1 |
| T1 | C |  | PFI: overall burnout | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: overall burnout/i1 |
| T1 | T1 | C | PFI: overall burnout | full sample | Follow-up | main | ✓ |  |  |  | -0.20 |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: overall burnout/i1 |
| T1 | C |  | Feel that pre-charting was efficient and effective | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel that pre-charting was efficient and effective/i1 |
| T1 | T1 | C | Feel that pre-charting was efficient and effective | full sample | Follow-up | main | ✓ |  |  |  | +0.20 |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel that pre-charting was efficient and effective/i1 |
| T1 | C |  | Feel well-prepared for visits | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel well-prepared for visits/i1 |
| T1 | T1 | C | Feel well-prepared for visits | full sample | Follow-up | main | ✓ |  |  |  | -0.04 |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel well-prepared for visits/i1 |
| T1 | C |  | Pre-charting prevents lookup | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Pre-charting prevents lookup/i1 |
| T1 | T1 | C | Pre-charting prevents lookup | full sample | Follow-up | main | ✓ |  |  |  | -0.13 |  |  | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Pre-charting prevents lookup/i1 |
| T1 | C2 |  | Proportion of generated summaries interacted with | full sample | Month 1 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 1 |
| T1 | T1 | C2 | Proportion of generated summaries interacted with | full sample | Month 1 | main | ✓ |  |  |  | 21.5% |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 1 |
| T1 | C2 |  | Proportion of generated summaries interacted with | full sample | Month 2 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 2 |
| T1 | T1 | C2 | Proportion of generated summaries interacted with | full sample | Month 2 | main | ✓ |  |  |  | 12.0% |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 2 |
| T1 | C2 |  | Proportion of generated summaries interacted with | full sample | Month 3 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 3 |
| T1 | T1 | C2 | Proportion of generated summaries interacted with | full sample | Month 3 | main | ✓ |  |  |  | 10.5% |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, col Summaries interacted with (total), row Period 3 |
| T1 | C2 |  | Proportion of clinicians using the tool at least once per month | full sample | Month 1 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 1 |
| T1 | T1 | C2 | Proportion of clinicians using the tool at least once per month | full sample | Month 1 | main | ✓ |  |  |  | 88.7% |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 1 |
| T1 | C2 |  | Proportion of clinicians using the tool at least once per month | full sample | Month 2 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 2 |
| T1 | T1 | C2 | Proportion of clinicians using the tool at least once per month | full sample | Month 2 | main | ✓ |  |  |  | 77.5% |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 2 |
| T1 | C2 |  | Proportion of clinicians using the tool at least once per month | full sample | Month 3 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 3 |
| T1 | T1 | C2 | Proportion of clinicians using the tool at least once per month | full sample | Month 3 | main | ✓ |  |  |  | 66.2% |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, col Clinicians using tool at least once, row Period 3 |
| T1 | C2 |  | Copy rate among interacted-with summaries | full sample | Month 1 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 1 |
| T1 | T1 | C2 | Copy rate among interacted-with summaries | full sample | Month 1 | main | ✓ |  |  |  | 17.7% |  |  | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 1 |
| T1 | C2 |  | Copy rate among interacted-with summaries | full sample | Month 2 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 2 |
| T1 | T1 | C2 | Copy rate among interacted-with summaries | full sample | Month 2 | main | ✓ |  |  |  | 24.9% |  |  | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 2 |
| T1 | C2 |  | Copy rate among interacted-with summaries | full sample | Month 3 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 3 |
| T1 | T1 | C2 | Copy rate among interacted-with summaries | full sample | Month 3 | main | ✓ |  |  |  | 27.3% |  |  | Figure 2, panel C. Copy rate among summaries interacted with, col Copied summaries as % of summaries interacted with, row Period 3 |
| T1 | C2 |  | System usability scale (SUS) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | System usability scale (SUS) | full sample |  | main | ✓ | 116 | 74.1 | 16.3 |  |  |  | text |
| T1 | C2 |  | Net promoter score (NPS) | full sample |  | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Net Promoter Score (NPS) (n = 118) |
| T1 | T1 | C2 | Net promoter score (NPS) | full sample |  | main | ✓ |  |  |  | -22 |  |  | Figure 3, panel Net Promoter Score (NPS) (n = 118) |
| T1 | C2 |  | Perceived frequency of bias | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Perceived frequency of bias | full sample |  | main | ✓ | 118 |  |  | 79.7% |  |  | text |
| T1 | C2 |  | Perceived frequency of clinically significant inaccuracy | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Perceived frequency of clinically significant inaccuracy | full sample |  | main | ✓ |  |  |  | 68.6% |  |  | text |
| T1 | C2 |  | Frequency of needing to verify summary contents | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Frequency of needing to verify summary contents | full sample |  | main | ✓ | 118 |  |  | 3 |  |  | text |

### Checks: 25 failing, 29 warnings

- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 7): "Outcomes were drawn from survey instruments and EHR-derived metrics. Survey-based measures were collected at baseline (p"
- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "Outpatient clinicians conducted their usual ambulatory clinical practice and pre-charting"
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 3): "usual-care control arm"
- **fail** `tasks[0].results[26].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 1: 21.5%; Manually generated summaries Period 1: 16.3%; Auto-generate"
- **fail** `tasks[0].results[26].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 1: 21.5%; Manually generated summaries Period 1: 16.3%; Auto-generate"
- **fail** `tasks[0].results[28].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 2: 12.0%; Manually generated summaries Period 2: 7.5%; Auto-generated"
- **fail** `tasks[0].results[28].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 2: 12.0%; Manually generated summaries Period 2: 7.5%; Auto-generated"
- **fail** `tasks[0].results[30].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 3: 10.5%; Manually generated summaries Period 3: 6.2%; Auto-generated"
- **fail** `tasks[0].results[30].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 3: 10.5%; Manually generated summaries Period 3: 6.2%; Auto-generated"
- **fail** `tasks[0].results[32].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 1: 21.5%; Manually generated summaries Period 1: 16.3%; Auto-generate"
- **fail** `tasks[0].results[32].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 1: 21.5%; Manually generated summaries Period 1: 16.3%; Auto-generate"
- **fail** `tasks[0].results[34].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 2: 12.0%; Manually generated summaries Period 2: 7.5%; Auto-generated"
- **fail** `tasks[0].results[34].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 2: 12.0%; Manually generated summaries Period 2: 7.5%; Auto-generated"
- **fail** `tasks[0].results[36].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 3: 10.5%; Manually generated summaries Period 3: 6.2%; Auto-generated"
- **fail** `tasks[0].results[36].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 3: 10.5%; Manually generated summaries Period 3: 6.2%; Auto-generated"
- **fail** `tasks[0].results[38].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 1: 21.5%; Manually generated summaries Period 1: 16.3%; Auto-generate"
- **fail** `tasks[0].results[38].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 1: 21.5%; Manually generated summaries Period 1: 16.3%; Auto-generate"
- **fail** `tasks[0].results[40].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 2: 12.0%; Manually generated summaries Period 2: 7.5%; Auto-generated"
- **fail** `tasks[0].results[40].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 2: 12.0%; Manually generated summaries Period 2: 7.5%; Auto-generated"
- **fail** `tasks[0].results[42].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 3: 10.5%; Manually generated summaries Period 3: 6.2%; Auto-generated"
- **fail** `tasks[0].results[42].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Summaries interacted with (total) Period 3: 10.5%; Manually generated summaries Period 3: 6.2%; Auto-generated"
- **fail** `estimates[est_4]` source_cell_mismatch: effect -1.2 is not printed in the cited cell “-6.2” (Table 2, row “Modified total chart time, sec/encounter”, column “Effect estimate”)
- **fail** `estimates[est_6]` source_cell_mismatch: effect -0.2 is not printed in the cited cell “+1.5” (Table 2, row “Time outside scheduled hours, min/day”, column “Effect estimate”)
- **fail** `estimates[est_3]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 3, column 2): est_3, est_4
- **fail** `estimates[est_5]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 5, column 2): est_5, est_6
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `estimates[est_1]` number_not_in_source_row: p_value = 0.02 is not in the cited row “Physician task load/i1” nor its SE row
- **warn** `estimates[est_4]` number_not_in_source_row: ci_low = -19.0 is not in the cited row “Modified total chart time, sec/encounter” nor its SE row
- **warn** `estimates[est_4]` number_not_in_source_row: ci_high = 16.6 is not in the cited row “Modified total chart time, sec/encounter” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: ci_low = -7.6 is not in the cited row “Time outside scheduled hours, min/day” nor its SE row
- **warn** `estimates[est_6]` number_not_in_source_row: ci_high = 7.2 is not in the cited row “Time outside scheduled hours, min/day” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[6]` exhibit_row_unreferenced: row “Time outside scheduled hours, min/day” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Time Point” of Table 2 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **warn** `estimates[3]` cell_text_mismatch: cell_as_printed '-1.2' differs from the transcribed cell '-6.2'
- **warn** `estimates[5]` cell_text_mismatch: cell_as_printed '-0.2' differs from the transcribed cell '+1.5'
