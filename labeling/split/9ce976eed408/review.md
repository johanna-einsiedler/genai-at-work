# Split extraction, a trial — A Pragmatic Randomized Trial of an EHR-Integrated Generative AI Chart Summarization Tool for Ambulatory Clinicians (9ce976eed408)

Four passes run 2026-11-30 20:09 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 92,513 input and 67,570 output tokens, about $1.00. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | EHR-Integrated Generative AI Chart Summarization | Ambulatory clinicians used Epic's outpatient chart summarization tool or usual care over a 90-day period. | Ambulatory physicians and advanced practice providers | p. 3 ✓ “In this pragmatic RCT at a single academic health system, 284 outpatient clinicians across forty-two specialties were assigned 1:1 to Epic's outpatient chart summarization tool or a usual-care control arm” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | usual-care control arm | ambulatory physicians and advanced practice providers | 142 | p. 23 ✓ “Control (N=142)” | p. 6 ✓ “Enrolled participants (N = 284) were randomized 1:1 to either the intervention or control group over a 90-day period from midnight of February 23 to May 23, 2026.” |
| T1 | T1 |  |  | Intervention | Epic's outpatient chart summarization tool | ambulatory physicians and advanced practice providers | 142 | p. 23 ✓ “Intervention (N=142)” | p. 7 ✓ “Intervention arm participants continued usual clinical practice with optional access to the tool, presented in an easily accessible sidebar in the patient’s chart.” |
| C2 | T1 | yes | none | No comparison | No comparison group, descriptive of the intervention arm. | ambulatory physicians and advanced practice providers |  |  | p. 3 ✓ “Descriptive statistics included interaction and usage of the tool. Of 74,474 AI chart summaries generated, 14.2% were interacted with by a clinician” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Physician task load (PTL) | 0-400 scale | down | subjective |  | secondary_outcome | worker | adapted from the validated NASA Task Load Index and administered with items framed to the pre-charting context | p. 8 ✓ “The prespecified primary outcome was physician task load (PTL), adapted from the validated NASA Task Load Index and administered with items framed to the pre-charting context” |
| O2 | Modified total chart time per encounter | seconds | down | performance | duration | productivity_time | worker | derived from the User Action Log (UAL) within Caboodle (Epic's enterprise data warehouse), quantified the time clinicians spent reviewing patient charts prior to the end of an encounter | p. 8 ✓ “Modified total chart time per encounter, derived from the User Action Log (UAL) within Caboodle (Epic's enterprise data warehouse), quantified the time clinicians spent reviewing patient charts” |
| O3 | Time outside scheduled hours | minutes/day | down | performance | duration | productivity_time | worker | Epic Signal metric “time outside scheduled hours” was captured to account for pre-charting that occurs outside of a clinician’s clinical hours | p. 8 ✓ “The Epic Signal metric “time outside scheduled hours” was captured to account for pre-charting that occurs outside of a clinician’s clinical hours.” |
| O4 | PFI: professional fulfillment | 0-4 scale | up | subjective |  | secondary_outcome | worker | The Professional Fulfilment Index (PFI) assesses professional fulfillment and overall burnout | p. 8 ✓ “The Professional Fulfilment Index (PFI) assesses professional fulfillment and overall burnout (0-4 scale, where higher scores for professional fulfillment indicate higher professional fulfilment” |
| O5 | PFI: work exhaustion | 0-4 scale | down | subjective |  | secondary_outcome | worker | work exhaustion subscale of the PFI | p. 12 ✓ “Overall burnout was lower in the intervention arm (-0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -0.02).” |
| O6 | PFI: interpersonal disengagement | 0-4 scale | down | subjective |  | secondary_outcome | worker | interpersonal disengagement subscale of the PFI | p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, but the CI included zero (-0.15; 95% CI, -0.34 to 0.05).” |
| O7 | PFI: overall burnout | 0-4 scale | down | subjective |  | secondary_outcome | worker | overall burnout measured by PFI | p. 12 ✓ “Overall burnout was lower in the intervention arm (-0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -0.02).” |
| O8 | Feel that pre-charting was efficient and effective | 5-point scale | up | subjective |  | secondary_outcome | worker | agreement that pre-charting was efficient and effective | p. 12 ✓ “and +0.20 for agreement that pre-charting was efficient and effective (95% CI, -0.10 to 0.51).” |
| O9 | Feel well-prepared for visits | 5-point scale | up | subjective |  | secondary_outcome | worker | feeling well-prepared for visits | p. 12 ✓ “Between-arm differences on the three pre-charting perception items were small and crossed the null, with adjusted differences of -0.04 for feeling well-prepared for visits” |
| O10 | Pre-charting prevents lookup | 5-point scale | up | subjective |  | secondary_outcome | worker | agreement that pre-charting prevents lookup during visits | p. 12 ✓ “-0.13 for agreement that pre-charting prevents lookup during visits (95% CI, -0.33 to 0.08)” |
| O11 | Summaries interacted with | % | up | behaviour |  | adoption_usage | worker | defined as manual generation or an auto-generated summary with recorded clinician interaction | p. 11 ✓ “A total of 74,474 summaries were generated across the trial, of which 10,591 (14.2%) were interacted with by a clinician” |
| O12 | Clinicians using tool at least once | % | up | behaviour |  | adoption_usage | worker | proportion of intervention-arm clinicians who used the tool at least once during each month | p. 11 ✓ “The proportion of intervention-arm clinicians who used the tool at least once during each month declined from 88.7% (95% CI, 82.5 to 92.9) in month 1” |
| O13 | Copy rate among summaries interacted with | % | up | behaviour |  | adoption_usage | worker | interacted-with summaries that had content copied into the clinical note | p. 11 ✓ “Of the 10,591 interacted-with summaries, 2,376 (22.4%) had content copied into the clinical note.” |
| O14 | Manually generated summaries | % | neutral | behaviour |  | adoption_usage | worker | manually generated summaries | p. 11 ✓ “Interacted-with summaries comprised 7,120 manually generated summaries (9.6% of generated) and 3,471 auto-generated summaries with recorded clinician interaction (4.7% of generated).” |
| O15 | Auto-generated summaries with recorded clinician interaction | % | neutral | behaviour |  | adoption_usage | worker | auto-generated summaries with recorded clinician interaction | p. 11 ✓ “3,471 auto-generated summaries with recorded clinician interaction (4.7% of generated).” |
| O16 | System Usability Scale (SUS) | 0-100 scale | up | subjective |  | secondary_outcome | worker | The SUS’s 10-item questionnaire evaluated how comfortable clinicians were using the tool | p. 9 ✓ “The SUS’s 10-item questionnaire evaluated how comfortable clinicians were using the tool (0-100 scale, score less than 50 suggests poor usability).” |
| O17 | Net Promoter Score (NPS) | -100 to 100 | up | subjective |  | secondary_outcome | worker | percentage of promoters minus percentage of detractors | p. 9 ✓ “The NPS summarizes consumer satisfaction using a single question asking respondents how likely they are to recommend the tool, classifying them as detractors” |
| O18 | Clinician-perceived frequency of bias | 1-5 scale | down | subjective |  | secondary_outcome | worker | five-point Likert items, including clinician-perceived frequency of clinically significant inaccuracies and biases | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 2]; scale, 1=never to 5=always), and clinically significant inaccuracy by 68.6%” |
| O19 | Clinician-perceived frequency of clinically significant inaccuracy | 1-5 scale | down | subjective |  | secondary_outcome | worker | clinician-perceived frequency of clinically significant inaccuracies | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 2]; scale, 1=never to 5=always), and clinically significant inaccuracy by 68.6%” |
| O20 | Frequency of needing to verify summary contents | 1-5 scale | down | subjective |  | secondary_outcome | worker | verification frequency item | p. 13 ✓ “On the corresponding verification frequency item (n=118), 19 clinicians (16.1%) reported needing to verify summary contents never or rarely, 51 (43.2%) reported sometimes” |
| O21 | Contexts in which the tool was most useful | count of selections | neutral | subjective |  | secondary_outcome | worker | ask to identify the contexts in which the summarization tool was most useful (up to two selections permitted) | p. 13 ✓ “clinicians most frequently selected medically complex patients (63 selections) and visits with new patients (61), with fewer selections for visits with established patients (28)” |
| O22 | Qualitative Categories of Concerns | count of clinicians | neutral | subjective |  | secondary_outcome | worker | open-response post-study survey item... categorized into mutually exclusive content categories | p. 13 ✓ “In the post-intervention survey free-text item, 52 of 91 interpretable responses (57.1%) reported at least one concern (Table 3).” |
| O23 | In-tool feedback submissions | count of submissions | neutral | subjective |  | secondary_outcome | worker | unsolicited feedback submitted through the tool's embedded feedback mechanism | p. 13 ✓ “In-tool feedback submissions entered by clinicians at the time of encounter (n=72) most commonly cited inaccurate information (30 of 72 [41.7%])” |
| O24 | Adverse patient safety events or near-misses | count | down | performance | error_count | productivity_quality | output | occurrence of adverse events or near misses | p. 14 ✓ “Flagged omissions included clinically significant recent events such as new high-impact diagnoses (for example, new cancer diagnoses or new hilar masses) and recent hospital admissions. No adverse patient safety events or near-misses were reported.” |
| O25 | System Usability Scale (SUS) item-level distributions | Likert | neutral | subjective |  | secondary_outcome | worker | Diverging stacked bars of intervention-arm clinician responses to tool-specific frequency items | p. 12 ✓ “Item-level distributions for the SUS, tool-specific frequency items, and NPS are shown in Figure 3.” |
| O26 | Proportion of clinicians meeting the criterion for burnout | % | down | subjective |  | secondary_outcome | worker | proportion of clinicians meeting the criterion for burnout (overall burnout ≥ 1.33) | p. 12 ✓ “The proportion of clinicians meeting the criterion for burnout (overall burnout ≥ 1.33) rose from 41.5% to 55.6% in the control arm” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Physician task load (PTL), at Follow-up. | p. 11 ✓ “The adjusted between-arm difference at follow-up was −27.4 points (95% CI, −49.4 to −5.3; P=0.02) (Table 2).” |
| E2 | T1 | T1 vs C | O2 | full sample | Learning curve (month 1) | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Modified total chart time per encounter, at Learning curve (month 1). | p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 seconds during month 1 (95% CI, -24.1 to 11.6) and -1.2 seconds during steady state (95% CI, -19.0 to 16.6).” |
| E3 | T1 | T1 vs C | O2 | full sample | Steady state (months 2 to 3) | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Modified total chart time per encounter, at Steady state (months 2 to 3). | p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 seconds during month 1 (95% CI, -24.1 to 11.6) and -1.2 seconds during steady state (95% CI, -19.0 to 16.6).” |
| E4 | T1 | T1 vs C | O3 | full sample | Learning curve (month 1) | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Time outside scheduled hours, at Learning curve (month 1). | p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 minutes per day during month 1 (95% CI, -5.9 to 9.0) and -0.2 minutes per day during steady state (95% CI, -7.6 to 7.2).” |
| E5 | T1 | T1 vs C | O3 | full sample | Steady state (months 2 to 3) | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Time outside scheduled hours, at Steady state (months 2 to 3). | p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 minutes per day during month 1 (95% CI, -5.9 to 9.0) and -0.2 minutes per day during steady state (95% CI, -7.6 to 7.2).” |
| E6 | T1 | T1 vs C | O4 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: professional fulfillment, at Follow-up. | p. 12 ✓ “Overall professional fulfillment showed little between-arm difference at follow-up (adjusted difference, +0.04; 95% CI, -0.16 to 0.25).” |
| E7 | T1 | T1 vs C | O5 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: work exhaustion, at Follow-up. | p. 12 ✓ “Overall burnout was lower in the intervention arm (-0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -0.02).” |
| E8 | T1 | T1 vs C | O6 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: interpersonal disengagement, at Follow-up. | p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, but the CI included zero (-0.15; 95% CI, -0.34 to 0.05).” |
| E9 | T1 | T1 vs C | O7 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: overall burnout, at Follow-up. | p. 12 ✓ “Overall burnout was lower in the intervention arm (-0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -0.02).” |
| E10 | T1 | T1 vs C | O8 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Feel that pre-charting was efficient and effective, at Follow-up. | p. 12 ✓ “and +0.20 for agreement that pre-charting was efficient and effective (95% CI, -0.10 to 0.51).” |
| E11 | T1 | T1 vs C | O9 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Feel well-prepared for visits, at Follow-up. | p. 12 ✓ “-0.04 for feeling well-prepared for visits (95% CI, -0.33 to 0.25)” |
| E12 | T1 | T1 vs C | O10 | full sample | Follow-up | ai_vs_no_ai |  | Table 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Pre-charting prevents lookup, at Follow-up. | p. 12 ✓ “-0.13 for agreement that pre-charting prevents lookup during visits (95% CI, -0.33 to 0.08)” |
| E13 | T1 | T1 vs C2 | O11 | full sample | month 1 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Summaries interacted with, at month 1. | p. 11 ✓ “The proportion of generated summaries interacted with declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3.” |
| E14 | T1 | T1 vs C2 | O11 | full sample | month 2 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Summaries interacted with, at month 2. | p. 11 ✓ “The proportion of generated summaries interacted with declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3.” |
| E15 | T1 | T1 vs C2 | O11 | full sample | month 3 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Summaries interacted with, at month 3. | p. 11 ✓ “The proportion of generated summaries interacted with declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3.” |
| E16 | T1 | T1 vs C2 | O12 | full sample | month 1 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinicians using tool at least once, at month 1. | p. 11 ✓ “The proportion of intervention-arm clinicians who used the tool at least once during each month declined from 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5%” |
| E17 | T1 | T1 vs C2 | O12 | full sample | month 2 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinicians using tool at least once, at month 2. | p. 11 ✓ “The proportion of intervention-arm clinicians who used the tool at least once during each month declined from 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5%” |
| E18 | T1 | T1 vs C2 | O12 | full sample | month 3 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinicians using tool at least once, at month 3. | p. 11 ✓ “The proportion of intervention-arm clinicians who used the tool at least once during each month declined from 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5%” |
| E19 | T1 | T1 vs C2 | O13 | full sample | month 1 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Copy rate among summaries interacted with, at month 1. | p. 11 ✓ “The copy rate among interacted-with summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 3 (Figure 2C).” |
| E20 | T1 | T1 vs C2 | O13 | full sample | month 2 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Copy rate among summaries interacted with, at month 2. | p. 11 ✓ “The copy rate among interacted-with summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 3 (Figure 2C).” |
| E21 | T1 | T1 vs C2 | O13 | full sample | month 3 | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Copy rate among summaries interacted with, at month 3. | p. 11 ✓ “The copy rate among interacted-with summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 3 (Figure 2C).” |
| E22 | T1 | T1 vs C2 | O14 | full sample |  | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Manually generated summaries. | p. 11 ✓ “Interacted-with summaries comprised 7,120 manually generated summaries (9.6% of generated) and 3,471 auto-generated summaries with recorded clinician interaction (4.7% of generated).” |
| E23 | T1 | T1 vs C2 | O15 | full sample |  | other |  | Figure 2 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Auto-generated summaries with recorded clinician interaction. | p. 11 ✓ “Interacted-with summaries comprised 7,120 manually generated summaries (9.6% of generated) and 3,471 auto-generated summaries with recorded clinician interaction (4.7% of generated).” |
| E24 | T1 | T1 vs C2 | O16 | full sample | Follow-up | other |  |  | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on System Usability Scale (SUS), at Follow-up. | p. 12 ✓ “The SUS produced a mean total score of 74.1 (SD, 16.3; n=116).” |
| E25 | T1 | T1 vs C2 | O17 | full sample | Follow-up | other |  | Figure 3 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Net Promoter Score (NPS), at Follow-up. | p. 13 ✓ “118 clinicians responded: 57 (48.3%) were classified as detractors (score 0 to 6), 30 (25.4%) as passives (7 to 8), and 31 (26.3%) as promoters (9 to 10), yielding an NPS of -22.” |
| E26 | T1 | T1 vs C2 | O18 | full sample | Follow-up | other |  | Figure 3 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinician-perceived frequency of bias, at Follow-up. | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 2]; scale, 1=never to 5=always), and clinically significant inaccuracy by 68.6%” |
| E27 | T1 | T1 vs C2 | O19 | full sample | Follow-up | other |  | Figure 3 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinician-perceived frequency of clinically significant inaccuracy, at Follow-up. | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 2]; scale, 1=never to 5=always), and clinically significant inaccuracy by 68.6%” |
| E28 | T1 | T1 vs C2 | O20 | full sample | Follow-up | other |  | Figure 3 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Frequency of needing to verify summary contents, at Follow-up. | p. 13 ✓ “On the corresponding verification frequency item (n=118), 19 clinicians (16.1%) reported needing to verify summary contents never or rarely, 51 (43.2%) reported sometimes” |
| E29 | T1 | T1 vs C2 | O21 | full sample | Follow-up | other |  | Figure S1 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Contexts in which the tool was most useful, at Follow-up. | p. 13 ✓ “clinicians most frequently selected medically complex patients (63 selections) and visits with new patients (61), with fewer selections for visits with established patients (28)” |
| E30 | T1 | T1 vs C2 | O22 | full sample | Follow-up | other |  | Table 3 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Qualitative Categories of Concerns, at Follow-up. | p. 13 ✓ “The most frequently coded category was tool limitations (18 of 52), most often referring to the inability to summarize discrete data such as laboratory or imaging results” |
| E31 | T1 | T1 vs C2 | O23 | full sample |  | other |  |  | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on In-tool feedback submissions. | p. 13 ✓ “In-tool feedback submissions entered by clinicians at the time of encounter (n=72) most commonly cited inaccurate information (30 of 72 [41.7%]) and tool limitations” |
| E32 | T1 | T1 vs C2 | O24 | full sample |  | other |  |  | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Adverse patient safety events or near-misses. | p. 14 ✓ “Flagged omissions included clinically significant recent events such as new high-impact diagnoses (for example, new cancer diagnoses or new hilar masses) and recent hospital admissions. No adverse patient safety events or near-misses were reported.” |
| E33 | T1 | T1 vs C2 | O25 | full sample | Follow-up | other |  | Figure 3 | In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on System Usability Scale (SUS) item-level distributions, at Follow-up. | p. 12 ✓ “Item-level distributions for the SUS, tool-specific frequency items, and NPS are shown in Figure 3.” |
| E34 | T1 | T1 vs C | O26 | full sample | Follow-up | ai_vs_no_ai |  |  | In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Proportion of clinicians meeting the criterion for burnout, at Follow-up. | p. 12 ✓ “The proportion of clinicians meeting the criterion for burnout (overall burnout ≥ 1.33) rose from 41.5% to 55.6% in the control arm and from 42.3% to 44.9% in the intervention arm.” |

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

- p. 6 ✓ “Enrolled participants (N = 284) were randomized 1:1 to either the intervention or control group over a 90-day period from midnight of February 23 to May 23, 2026.” — Sample size and study duration
- p. 6 ✓ “The intervention window was divided into three monthly periods for utilization analyses: month 1 (February 23 to March 21, 2026), month 2 (March 22 to April 18, 2026), and month 3 (April 19 to May 23, 2026).” — Study period divisions
- p. 7 ✓ “Of 404 clinicians who expressed interest, 120 were excluded because they already had access to the tool (n=8), did not complete the baseline survey (n=105), or were ineligible (n=7) (Figure 1).” — Participant exclusion reasons
- p. 10 ✓ “A total of 284 clinicians were enrolled (Table 1).” — Total enrolled clinicians
- p. 10 ✓ “Approximately half of clinicians in both arms were 35 to 44 years old (46.5% intervention, 50.7% control), and 83.1% of the intervention arm and 83.2% of the control arm held an active ambient AI scribe license.” — Clinician demographics and AI scribe access
- p. 10 ✓ “The post-study survey was completed by 119 of 142 (83.8%) intervention-arm clinicians and 118 of 142 (83.1%) control-arm clinicians.” — Survey completion rates
- p. 11 ✓ “A total of 74,474 summaries were generated across the trial, of which 10,591 (14.2%) were interacted with by a clinician (defined as manual generation or an auto-generated summary with recorded clinician interaction; Figure 2A).” — Total summaries generated and interacted with
- p. 11 ✓ “Interacted-with summaries comprised 7,120 manually generated summaries (9.6% of generated) and 3,471 auto-generated summaries with recorded clinician interaction (4.7% of generated).” — Breakdown of interacted-with summaries
- p. 11 ✓ “The proportion of generated summaries interacted with declined from 21.5% in month 1 to 12.0% in month 2 and 10.5% in month 3.” — Decline in summary interactions over time
- p. 11 ✓ “The proportion of intervention-arm clinicians who used the tool at least once during each month declined from 88.7% (95% CI, 82.5 to 92.9) in month 1 to 77.5% (95% CI, 69.9 to 83.6) in month 2 and 66.2% (95% CI, 58.1 to 73.5) in month 3 (Figure 2B).” — Decline in tool usage among clinicians
- p. 11 ✓ “Of the 10,591 interacted-with summaries, 2,376 (22.4%) had content copied into the clinical note.” — Content copy rate from summaries
- p. 11 ✓ “The copy rate among interacted-with summaries rose across months, from 17.7% in month 1 to 24.9% in month 2 and 27.3% in month 3 (Figure 2C).” — Increase in copy rate over time
- p. 11 ✓ “Mean PTL decreased from 210.1 (SD, 87.5) at baseline to 193.4 (SD, 91.7) at follow-up in the intervention arm and increased from 210.9 (SD, 89.7) to 218.2 (SD, 86.7) in the control arm.” — Physician task load changes
- p. 11 ✓ “The adjusted between-arm difference at follow-up was −27.4 points (95% CI, −49.4 to −5.3; P=0.02) (Table 2).” — Adjusted difference in physician task load
- p. 12 ✓ “Overall professional fulfillment showed little between-arm difference at follow-up (adjusted difference, +0.04; 95% CI, -0.16 to 0.25).” — Professional fulfillment outcome
- p. 12 ✓ “Overall burnout was lower in the intervention arm (-0.20; 95% CI, -0.38 to -0.01), as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -0.02).” — Burnout and work exhaustion outcomes
- p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, but the CI included zero (-0.15; 95% CI, -0.34 to 0.05).” — Interpersonal disengagement outcome
- p. 12 ✓ “The proportion of clinicians meeting the criterion for burnout (overall burnout ≥ 1.33) rose from 41.5% to 55.6% in the control arm and from 42.3% to 44.9% in the intervention arm.” — Proportion of clinicians meeting burnout criterion
- p. 12 ✓ “Between-arm differences on the three pre-charting perception items were small and crossed the null, with adjusted differences of -0.04 for feeling well-prepared for visits (95% CI, -0.33 to 0.25), -0.13 for agreement that pre-charting prevents lookup during visits (95% CI, -0.33 to 0.08), and +0.20 for agreement that pre-charting was efficient and effective (95% CI, -0.10 to 0.51).” — Pre-charting perceptions outcomes
- p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 seconds during month 1 (95% CI, -24.1 to 11.6) and -1.2 seconds during steady state (95% CI, -19.0 to 16.6).” — Modified total chart time outcome
- p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 minutes per day during month 1 (95% CI, -5.9 to 9.0) and -0.2 minutes per day during steady state (95% CI, -7.6 to 7.2).” — Time outside scheduled hours outcome
- p. 12 ✓ “The SUS produced a mean total score of 74.1 (SD, 16.3; n=116).” — System Usability Scale score
- p. 13 ✓ “For NPS, 118 clinicians responded: 57 (48.3%) were classified as detractors (score 0 to 6), 30 (25.4%) as passives (7 to 8), and 31 (26.3%) as promoters (9 to 10), yielding an NPS of -22.” — Net Promoter Score calculation
- p. 13 ✓ “When asked to identify the contexts in which the summarization tool was most useful (up to two selections permitted), clinicians most frequently selected medically complex patients (63 selections) and visits with new patients (61), with fewer selections for visits with established patients (28), less medically complex patients (25), and socially complex patients (11) (Figure S1).” — Contexts of tool usefulness
- p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 2]; scale, 1=never to 5=always), and clinically significant inaccuracy by 68.6% (median, 2 [IQR, 2 to 3]).” — Reports of bias and inaccuracy
- p. 13 ✓ “On the corresponding verification frequency item (n=118), 19 clinicians (16.1%) reported needing to verify summary contents never or rarely, 51 (43.2%) reported sometimes, and 48 (40.7%) reported often or always (median, 3 [IQR, 3 to 4]).” — Frequency of verifying summary contents
- p. 13 ✓ “In the post-intervention survey free-text item, 52 of 91 interpretable responses (57.1%) reported at least one concern (Table 3).” — Concerns reported in survey
- p. 13 ✓ “The most frequently coded category was tool limitations (18 of 52), most often referring to the inability to summarize discrete data such as laboratory or imaging results, followed by inaccurate information (16 of 52).” — Most frequent concern categories
- p. 14 ✓ “Omissions were more prominent in this unsolicited feedback (15 of 72 [20.8%]) than in the post-intervention survey (2 of 52).” — Omissions in unsolicited feedback vs survey

## c. The estimates mapped to the estimands

### E1 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Physician task load (PTL), at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | Table 2, panel Primary outcome, col Effect estimate, row Physician task load/i1 | Linear mixed model adjusting for baseline covariates |  | 218.2 | 86.7 |  | 193.4 | 91.7 |  | −27.4 | -27.4 | regression_coefficient | points |  | [-49.4, -5.3] | 0.02 | P=0.02 |  |  | p. 25 ✓ “Physician task load/i1 \| Follow-up \| −27.4 \| −49.4 to −5.3” | p. 11 ✓ “The adjusted between-arm difference at follow-up was −27.4 points (95% CI, −49.4 to −5.3; P=0.02) (Table 2).” |

*Why E1_main is the main estimate:* Primary outcome evaluated in the main text and Table 2.

### E2 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Modified total chart time per encounter, at Learning curve (month 1).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter | Linear mixed model adjusting for baseline covariates |  | 178.9 |  |  |  |  |  | -6.2 | -6.2 | regression_coefficient | seconds |  | [-24.1, 11.6] |  |  |  |  | p. 25 ✓ “Modified total chart time, sec/encounter \| Learning curve (month 1) \| -6.2 \| -24.1 to 11.6” | p. 12 ✓ “Modified total chart time per encounter showed an adjusted between-arm difference of -6.2 seconds during month 1 (95% CI, -24.1 to 11.6)” |

*Why E2_main is the main estimate:* Main table result for month 1.

### E3 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Modified total chart time per encounter, at Steady state (months 2 to 3).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter | Linear mixed model adjusting for baseline covariates |  | 178.9 |  |  |  |  |  | -1.2 | -1.2 | regression_coefficient | seconds |  | [-19.0, 16.6] |  |  |  |  | p. 25 ✓ “Modified total chart time, sec/encounter \| Steady state (months 2 to 3) \| -1.2 \| -19.0 to 16.6” | p. 12 ✓ “and -1.2 seconds during steady state (95% CI, -19.0 to 16.6).” |

*Why E3_main is the main estimate:* Main table result for steady state.

### E4 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Time outside scheduled hours, at Learning curve (month 1).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | +1.5 | 1.5 | regression_coefficient | min/day |  | [-5.9, 9.0] |  |  |  |  | p. 25 ✓ “Time outside scheduled hours, min/day \| Learning curve (month 1) \| +1.5 \| -5.9 to 9.0” | p. 12 ✓ “Time outside scheduled hours showed adjusted between-arm differences of +1.5 minutes per day during month 1 (95% CI, -5.9 to 9.0)” |

*Why E4_main is the main estimate:* Main table result for month 1.

### E5 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Time outside scheduled hours, at Steady state (months 2 to 3).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Time outside scheduled hours, min/day | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.2 | -0.2 | regression_coefficient | min/day |  | [-7.6, 7.2] |  |  |  |  | p. 25 ✓ “Time outside scheduled hours, min/day \| Steady state (months 2 to 3) \| -0.2 \| -7.6 to 7.2” | p. 12 ✓ “and -0.2 minutes per day during steady state (95% CI, -7.6 to 7.2).” |

*Why E5_main is the main estimate:* Main table result for steady state.

### E6 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: professional fulfillment, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: professional fulfillment/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | +0.04 | 0.04 | regression_coefficient | points |  | [-0.16, 0.25] |  |  |  |  | p. 25 ✓ “PFI: professional fulfillment/i1 \| Follow-up \| +0.04 \| -0.16 to 0.25” | p. 12 ✓ “Overall professional fulfillment showed little between-arm difference at follow-up (adjusted difference, +0.04; 95% CI, -0.16 to 0.25).” |

*Why E6_main is the main estimate:* Main table result.

### E7 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: work exhaustion, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: work exhaustion/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.24 | -0.24 | regression_coefficient | points |  | [-0.47, -0.02] |  |  |  |  | p. 25 ✓ “PFI: work exhaustion/i1 \| Follow-up \| -0.24 \| -0.47 to -0.02” | p. 12 ✓ “as was the work exhaustion subscale (-0.24; 95% CI, -0.47 to -0.02).” |

*Why E7_main is the main estimate:* Main table result.

### E8 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: interpersonal disengagement, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: interpersonal disengagement/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.15 | -0.15 | regression_coefficient | points |  | [-0.34, 0.05] |  |  |  |  | p. 25 ✓ “PFI: interpersonal disengagement/i1 \| Follow-up \| -0.15 \| -0.34 to 0.05” | p. 12 ✓ “The between-arm difference for interpersonal disengagement was the same directionally, but the CI included zero (-0.15; 95% CI, -0.34 to 0.05).” |

*Why E8_main is the main estimate:* Main table result.

### E9 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on PFI: overall burnout, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row PFI: overall burnout/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.20 | -0.2 | regression_coefficient | points |  | [-0.38, -0.01] |  |  |  |  | p. 25 ✓ “PFI: overall burnout/i1 \| Follow-up \| -0.20 \| -0.38 to -0.01” | p. 12 ✓ “Overall burnout was lower in the intervention arm (-0.20; 95% CI, -0.38 to -0.01)” |

*Why E9_main is the main estimate:* Main table result.

### E10 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Feel that pre-charting was efficient and effective, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel that pre-charting was efficient and effective/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | +0.20 | 0.2 | regression_coefficient | points |  | [-0.1, 0.51] |  |  |  |  | p. 25 ✓ “Feel that pre-charting was efficient and effective/i1 \| Follow-up \| +0.20 \| -0.10 to 0.51” | p. 12 ✓ “and +0.20 for agreement that pre-charting was efficient and effective (95% CI, -0.10 to 0.51).” |

*Why E10_main is the main estimate:* Main table result.

### E11 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Feel well-prepared for visits, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Feel well-prepared for visits/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.04 | -0.04 | regression_coefficient | points |  | [-0.33, 0.25] |  |  |  |  | p. 25 ✓ “Feel well-prepared for visits/i1 \| Follow-up \| -0.04 \| -0.33 to 0.25” | p. 12 ✓ “with adjusted differences of -0.04 for feeling well-prepared for visits (95% CI, -0.33 to 0.25)” |

*Why E11_main is the main estimate:* Main table result.

### E12 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Pre-charting prevents lookup, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 2, panel Exploratory outcomes: Self-reported, col Effect estimate, row Pre-charting prevents lookup/i1 | Linear mixed model adjusting for baseline covariates |  |  |  |  |  |  |  | -0.13 | -0.13 | regression_coefficient | points |  | [-0.33, 0.08] |  |  |  |  | p. 25 ✓ “Pre-charting prevents lookup/i1 \| Follow-up \| -0.13 \| -0.33 to 0.08” | p. 12 ✓ “-0.13 for agreement that pre-charting prevents lookup during visits (95% CI, -0.33 to 0.08)” |

*Why E12_main is the main estimate:* Main table result.

### E13 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Summaries interacted with, at month 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) | Descriptive proportion |  |  |  |  | 21.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Summaries interacted with (total) Period 1: 21.5%” | p. 11 ✓ “The proportion of generated summaries interacted with declined from 21.5% in month 1...” |

*Why E13_main is the main estimate:* Main utilization result for month 1.

### E14 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Summaries interacted with, at month 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) | Descriptive proportion |  |  |  |  | 12.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Summaries interacted with (total) Period 2: 12.0%” | p. 11 ✓ “to 12.0% in month 2” |

*Why E14_main is the main estimate:* Main utilization result for month 2.

### E15 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Summaries interacted with, at month 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) | Descriptive proportion |  |  |  |  | 10.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Summaries interacted with (total) Period 3: 10.5%” | p. 11 ✓ “and 10.5% in month 3.” |

*Why E15_main is the main estimate:* Main utilization result for month 3.

### E16 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinicians using tool at least once, at month 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once | Descriptive proportion |  |  |  |  | 88.7 |  |  |  |  |  |  |  | [82.5, 92.9] |  |  |  |  | p. 32 ✓ “Clinicians using tool at least once Period 1: 88.7%” | p. 11 ✓ “from 88.7% (95% CI, 82.5 to 92.9) in month 1” |

*Why E16_main is the main estimate:* Main usage result for month 1.

### E17 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinicians using tool at least once, at month 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once | Descriptive proportion |  |  |  |  | 77.5 |  |  |  |  |  |  |  | [69.9, 83.6] |  |  |  |  | p. 32 ✓ “Clinicians using tool at least once Period 2: 77.5%” | p. 11 ✓ “to 77.5% (95% CI, 69.9 to 83.6) in month 2” |

*Why E17_main is the main estimate:* Main usage result for month 2.

### E18 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinicians using tool at least once, at month 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once | Descriptive proportion |  |  |  |  | 66.2 |  |  |  |  |  |  |  | [58.1, 73.5] |  |  |  |  | p. 32 ✓ “Clinicians using tool at least once Period 3: 66.2%” | p. 11 ✓ “and 66.2% (95% CI, 58.1 to 73.5) in month 3” |

*Why E18_main is the main estimate:* Main usage result for month 3.

### E19 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Copy rate among summaries interacted with, at month 1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with | Descriptive proportion |  |  |  |  | 17.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Copied summaries as % of summaries interacted with Period 1: 17.7%” | p. 11 ✓ “from 17.7% in month 1” |

*Why E19_main is the main estimate:* Main behavior outcome for month 1.

### E20 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Copy rate among summaries interacted with, at month 2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with | Descriptive proportion |  |  |  |  | 24.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Copied summaries as % of summaries interacted with Period 2: 24.9%” | p. 11 ✓ “to 24.9% in month 2” |

*Why E20_main is the main estimate:* Main behavior outcome for month 2.

### E21 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Copy rate among summaries interacted with, at month 3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with | Descriptive proportion |  |  |  |  | 27.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 32 ✓ “Copied summaries as % of summaries interacted with 17.7% 24.9% 27.3” | p. 11 ✓ “and 27.3% in month 3” |

*Why E21_main is the main estimate:* Main behavior outcome for month 3.

### E22 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Manually generated summaries.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | text | Descriptive proportion |  |  |  |  | 9.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “Interacted-with summaries comprised 7,120 manually generated summaries (9.6% of generated)” |  |

*Why E22_main is the main estimate:* Text provides the overall pooled proportion matching the 'None' horizon.

### E23 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Auto-generated summaries with recorded clinician interaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | text | Descriptive proportion |  |  |  |  | 4.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✓ “and 3,471 auto-generated summaries with recorded clinician interaction (4.7% of generated).” |  |

*Why E23_main is the main estimate:* Text provides the overall pooled proportion.

### E24 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on System Usability Scale (SUS), at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | text | Descriptive score |  |  |  | 116 | 74.1 | 16.3 |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “The SUS produced a mean total score of 74.1 (SD, 16.3; n=116).” |  |

*Why E24_main is the main estimate:* Text alone reports the aggregate SUS score.

### E25 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Net Promoter Score (NPS), at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_main | main | Figure 3, panel Net Promoter Score (NPS) (n = 118), row NPS | Descriptive score |  |  |  |  | -22 |  |  |  |  |  |  |  |  |  |  |  |  | p. 33 ✓ “NPS: -22” | p. 13 ✓ “For NPS, 118 clinicians responded: ... yielding an NPS of -22.” |

*Why E25_main is the main estimate:* The only printed NPS score.

### E26 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinician-perceived frequency of bias, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_main | main | text | Descriptive median level |  |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Bias was reported as never or rarely occurring by 79.7% of 118 clinicians (median, 2 [IQR, 1 to 2]; scale, 1=never to 5=always)” |  |

*Why E26_main is the main estimate:* Text states the exact median for the subjective item.

### E27 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Clinician-perceived frequency of clinically significant inaccuracy, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | text | Descriptive median level |  |  |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “and clinically significant inaccuracy by 68.6% (median, 2 [IQR, 2 to 3]).” |  |

*Why E27_main is the main estimate:* Text states the exact median for the subjective item.

### E28 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Frequency of needing to verify summary contents, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | text | Descriptive median level |  |  |  |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “48 (40.7%) reported often or always (median, 3 [IQR, 3 to 4]).” |  |

*Why E28_main is the main estimate:* Text states the exact median for the subjective item.

### E29 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Contexts in which the tool was most useful, at Follow-up.

*No estimate mapped.*

### E30 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Qualitative Categories of Concerns, at Follow-up.

*No estimate mapped.*

### E31 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on In-tool feedback submissions.

*No estimate mapped.*

### E32 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on Adverse patient safety events or near-misses.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | text | Count outcome |  |  |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “No adverse patient safety events or near-misses were reported.” |  |

*Why E32_main is the main estimate:* Text states the count of events.

### E33 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus No comparison on System Usability Scale (SUS) item-level distributions, at Follow-up.

*No estimate mapped.*

### E34 — In EHR-Integrated Generative AI Chart Summarization, Intervention versus Control on Proportion of clinicians meeting the criterion for burnout, at Follow-up.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | text | Descriptive per-arm proportions |  | 55.6 |  |  | 44.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “The proportion of clinicians meeting the criterion for burnout (overall burnout ≥ 1.33) rose from 41.5% to 55.6% in the control arm and from 42.3% to 44.9% in the intervention arm.” |  |

*Why E34_main is the main estimate:* Descriptive per-arm levels printed in text without a formal test.

### Estimands without a number

- E29: Outcome is reported as a distribution of counts across multiple categories, not a single summary number.
- E30: Outcome is reported as counts across multiple qualitative categories.
- E31: Outcome is reported as frequencies across multiple thematic categories.
- E33: The figure presents diverging stacked bars for multiple items without printing numerical summary values.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 6 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data", "private_admin_data", "worker_household_survey"] (p. 7 ✗) |
| period_start_year | 2026 (p. 3 ✓) |
| period_start_month | 2 |
| period_end_year | 2026 (p. 3 ✓) |
| period_end_month | 5 |
| sample_size | 284 (p. 3 ✓) |
| preregistered | "yes" (p. 6 ✓) |
| preregistration_id | "NCT07438743" (p. 6 ✓) |
| also_reported_in | "medRxiv 2026:2026.02.20.26346503" (p. 21 ✓) |
| incentivized | "not_stated" (p. 21 ✓) |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | [] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "EHR-Integrated Generative AI Chart Summarization" |
| task_label | "finding_information" (p. 7 ✓) |
| soc_major_group | "29" (p. 7 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Clinicians performed standard chart review (pre-charting) with or without the AI summarization tool to prepare for outpatient visits." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "ambulatory physicians and advanced practice providers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 142 (p. 23 ✓) |
| arm_description | "usual-care control arm" (p. 6 ✓) |
| arm_notes | null |
| ai_model | null (p. 3 ✓) |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null (p. 3 ✓) |
| is_agentic | null (p. 3 ✓) |
| ai_measure | null (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Intervention" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "ambulatory physicians and advanced practice providers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | 142 (p. 23 ✓) |
| arm_description | "Epic's outpatient chart summarization tool" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "Epic's ambulatory chart summarization tool (Outpatient Insights)" (p. 6 ✓) |
| ai_role | "ai_prepares_inputs" (p. 7 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No comparison" |
| is_baseline | true |
| control_type | "none" (p. 3 ✓) |
| sample_population | "ambulatory physicians and advanced practice providers" (p. 7 ✓) |
| sample_population_type | "professionals_in_domain" (p. 7 ✓) |
| sample_expertise | "expert" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["United States"] (p. 1 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "No comparison group, descriptive of the intervention arm." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Epic's ambulatory chart summarization tool (Outpatient Insights)" (p. 6 ✓) |
| ai_role | "ai_prepares_inputs" (p. 7 ✓) |
| ai_use_required | "optional" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "observed_usage" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 60 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 146/153.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Physician task load (PTL) | full sample | Follow-up | reference | ✓ |  | 218.2 | 86.7 |  |  |  | Table 2, panel Primary outcome, col Effect estimate, row Physician task load/i1 |
| T1 | T1 | C | Physician task load (PTL) | full sample | Follow-up | main | ✓ |  | 193.4 | 91.7 | −27.4 |  | 0.02 | Table 2, panel Primary outcome, col Effect estimate, row Physician task load/i1 |
| T1 | C |  | Modified total chart time per encounter | full sample | Learning curve (month 1) | reference | ✓ |  | 178.9 |  |  |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter |
| T1 | T1 | C | Modified total chart time per encounter | full sample | Learning curve (month 1) | main | ✓ |  |  |  | -6.2 |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter |
| T1 | C |  | Modified total chart time per encounter | full sample | Steady state (months 2 to 3) | reference | ✓ |  | 178.9 |  |  |  |  | Table 2, panel Exploratory outcomes: EHR-derived, col Effect estimate, row Modified total chart time, sec/encounter |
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
| T1 | C2 |  | Summaries interacted with | full sample | month 1 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) |
| T1 | T1 | C2 | Summaries interacted with | full sample | month 1 | main | ✓ |  | 21.5 |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) |
| T1 | C2 |  | Summaries interacted with | full sample | month 2 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) |
| T1 | T1 | C2 | Summaries interacted with | full sample | month 2 | main | ✓ |  | 12.0 |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) |
| T1 | C2 |  | Summaries interacted with | full sample | month 3 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) |
| T1 | T1 | C2 | Summaries interacted with | full sample | month 3 | main | ✓ |  | 10.5 |  |  |  |  | Figure 2, panel A. Summary interaction, as % of summaries generated, row Summaries interacted with (total) |
| T1 | C2 |  | Clinicians using tool at least once | full sample | month 1 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once |
| T1 | T1 | C2 | Clinicians using tool at least once | full sample | month 1 | main | ✓ |  | 88.7 |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once |
| T1 | C2 |  | Clinicians using tool at least once | full sample | month 2 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once |
| T1 | T1 | C2 | Clinicians using tool at least once | full sample | month 2 | main | ✓ |  | 77.5 |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once |
| T1 | C2 |  | Clinicians using tool at least once | full sample | month 3 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once |
| T1 | T1 | C2 | Clinicians using tool at least once | full sample | month 3 | main | ✓ |  | 66.2 |  |  |  |  | Figure 2, panel B. Percentage of clinicians using the tool at least once, row Clinicians using tool at least once |
| T1 | C2 |  | Copy rate among summaries interacted with | full sample | month 1 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with |
| T1 | T1 | C2 | Copy rate among summaries interacted with | full sample | month 1 | main | ✓ |  | 17.7 |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with |
| T1 | C2 |  | Copy rate among summaries interacted with | full sample | month 2 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with |
| T1 | T1 | C2 | Copy rate among summaries interacted with | full sample | month 2 | main | ✓ |  | 24.9 |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with |
| T1 | C2 |  | Copy rate among summaries interacted with | full sample | month 3 | reference | ✓ |  |  |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with |
| T1 | T1 | C2 | Copy rate among summaries interacted with | full sample | month 3 | main | ✓ |  | 27.3 |  |  |  |  | Figure 2, panel C. Copy rate among summaries interacted with, row Copied summaries as % of summaries interacted with |
| T1 | C2 |  | Manually generated summaries | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Manually generated summaries | full sample |  | main | ✓ |  | 9.6 |  |  |  |  | text |
| T1 | C2 |  | Auto-generated summaries with recorded clinician interaction | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Auto-generated summaries with recorded clinician interaction | full sample |  | main | ✓ |  | 4.7 |  |  |  |  | text |
| T1 | C2 |  | System Usability Scale (SUS) | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | System Usability Scale (SUS) | full sample | Follow-up | main | ✓ | 116 | 74.1 | 16.3 |  |  |  | text |
| T1 | C2 |  | Net Promoter Score (NPS) | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | Figure 3, panel Net Promoter Score (NPS) (n = 118), row NPS |
| T1 | T1 | C2 | Net Promoter Score (NPS) | full sample | Follow-up | main | ✓ |  | -22 |  |  |  |  | Figure 3, panel Net Promoter Score (NPS) (n = 118), row NPS |
| T1 | C2 |  | Clinician-perceived frequency of bias | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Clinician-perceived frequency of bias | full sample | Follow-up | main | ✓ |  | 2 |  |  |  |  | text |
| T1 | C2 |  | Clinician-perceived frequency of clinically significant inaccuracy | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Clinician-perceived frequency of clinically significant inaccuracy | full sample | Follow-up | main | ✓ |  | 2 |  |  |  |  | text |
| T1 | C2 |  | Frequency of needing to verify summary contents | full sample | Follow-up | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Frequency of needing to verify summary contents | full sample | Follow-up | main | ✓ |  | 3 |  |  |  |  | text |
| T1 | C2 |  | Adverse patient safety events or near-misses | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Adverse patient safety events or near-misses | full sample |  | main | ✓ |  | 0 |  |  |  |  | text |
| T1 | C |  | Proportion of clinicians meeting the criterion for burnout | full sample | Follow-up | reference | ✓ |  | 55.6 |  |  |  |  | text |
| T1 | T1 | C | Proportion of clinicians meeting the criterion for burnout | full sample | Follow-up | main | ✓ |  | 44.9 |  |  |  |  | text |

### Checks: 14 failing, 67 warnings

- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 7): "Outcomes were drawn from survey instruments and EHR-derived metrics. Survey-based measures were collected at baseline (p"
- **fail** `tasks[0].results[31].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Clinicians using tool at least once Period 1: 88.7%; Clinicians using tool at least once Period 2: 77.5%; Clin"
- **fail** `tasks[0].results[31].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Clinicians using tool at least once Period 1: 88.7%; Clinicians using tool at least once Period 2: 77.5%; Clin"
- **fail** `tasks[0].results[33].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Clinicians using tool at least once Period 1: 88.7%; Clinicians using tool at least once Period 2: 77.5%; Clin"
- **fail** `tasks[0].results[33].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Clinicians using tool at least once Period 1: 88.7%; Clinicians using tool at least once Period 2: 77.5%; Clin"
- **fail** `tasks[0].results[35].stats` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Clinicians using tool at least once Period 1: 88.7%; Clinicians using tool at least once Period 2: 77.5%; Clin"
- **fail** `tasks[0].results[35].effect` quote_not_found: quote not found in the PDF text (p. 32): "Figure 2: Clinicians using tool at least once Period 1: 88.7%; Clinicians using tool at least once Period 2: 77.5%; Clin"
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 193.4 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 91.7 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 0 does not appear in its quote
- **fail** `estimates[E3_main]` source_cell_mismatch: effect -1.2 is not printed in the cited cell “-6.2” (Table 2, row “Modified total chart time, sec/encounter”, column “Effect estimate”)
- **fail** `estimates[E5_main]` source_cell_mismatch: effect -0.2 is not printed in the cited cell “+1.5” (Table 2, row “Time outside scheduled hours, min/day”, column “Effect estimate”)
- **fail** `estimates[E2_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 3, column 2): E2_main, E3_main
- **fail** `estimates[E4_main]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 5, column 2): E4_main, E5_main
- **warn** `tasks[0].arms` baseline_ai_role: a no-AI reference arm has an AI role
- **warn** `estimates[E1_main]` number_not_in_source_row: p_value = 0.02 is not in the cited row “Physician task load/i1” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: mean_ref = 218.2 is not in the cited row “Physician task load/i1” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: mean_treat = 193.4 is not in the cited row “Physician task load/i1” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: sd_ref = 86.7 is not in the cited row “Physician task load/i1” nor its SE row
- **warn** `estimates[E1_main]` number_not_in_source_row: sd_treat = 91.7 is not in the cited row “Physician task load/i1” nor its SE row
- **warn** `estimates[E2_main]` number_not_in_source_row: mean_ref = 178.9 is not in the cited row “Modified total chart time, sec/encounter” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: ci_low = -19.0 is not in the cited row “Modified total chart time, sec/encounter” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: ci_high = 16.6 is not in the cited row “Modified total chart time, sec/encounter” nor its SE row
- **warn** `estimates[E3_main]` number_not_in_source_row: mean_ref = 178.9 is not in the cited row “Modified total chart time, sec/encounter” nor its SE row
- **warn** `estimates[E5_main]` number_not_in_source_row: ci_low = -7.6 is not in the cited row “Time outside scheduled hours, min/day” nor its SE row
- **warn** `estimates[E5_main]` number_not_in_source_row: ci_high = 7.2 is not in the cited row “Time outside scheduled hours, min/day” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[6]` exhibit_row_unreferenced: row “Time outside scheduled hours, min/day” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Time Point” of Table 2 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O24
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O22
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O21
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O11
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O23
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O18
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O25
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O17
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O20
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O15
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O12
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O16
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O14
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O19
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O26
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimates[E1_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E2_main]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[E3_main]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[E4_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E5_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E6_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E6_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E7_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E7_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E8_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E8_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E9_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E10_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E10_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E11_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E11_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E12_main]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E12_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E24_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 26 of 26
- estimands: 34 in both runs, 0 only here, 0 only in r2
- estimates: 30 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 37 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'private_admin_data', 'worker_household_survey') by 2 of 3 readings; also ('experimental_data', 'private_admin_data') (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
