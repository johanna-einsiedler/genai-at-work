# Split extraction, a trial — Use of an AI Scribe and Electronic Health Record Efficiency (4b2d880d5b57)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 78,211 input and 90,997 output tokens, about $1.25. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Ambulatory Clinic Encounters | Ambulatory clinicians documenting outpatient encounters using an AI scribe or standard practices. | Ambulatory attending physicians and advanced practice professionals | p. 2 ✓ “clinicians used their personal devices to audio record appointments with an Abridge AI–developed mobile application. After the visit, clinicians could review the AI-generated note for editing and transfer into the EHR.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Standard EHR use without AI scribe (covariate-balanced nonusers). | Control clinicians | 478 | p. 4 ✓ “478 control clinicians (267 women [55.9%] and 211 men [44.1%]; 248 [51.9%] with >10 years in practice” | p. 3 ✓ “First, a pre-post study compared the outcomes for clinicians who did use the AI scribe with the outcomes for clinicians who did not use the AI scribe.” |
| C2 | T1 | yes | no_ai_prior | Baseline | Standard EHR use during the 3-month pre-pilot baseline period. | Pilot clinicians | 125 | p. 4 ✓ “125 AI scribe pilot participants (83 women [66.4%] and 42 men [33.6%]” | p. 3 ✓ “Electronic health record use data were extracted from Epic’s Signal database for the 3-month pre-pilot baseline period (April 1 to June 30, 2024)” |
| T1 | T1 |  |  | AI Scribe | An AI scribe developed by Abridge AI Inc. accessed via a mobile app to generate SOAP notes. | Pilot clinicians | 125 | p. 4 ✓ “comprising 125 AI scribe pilot participants (83 women [66.4%] and 42 men [33.6%]” | p. 2 ✓ “In July 2024, the University of Chicago deployed an AI scribe developed by Abridge AI Inc. The tool was offered to clinicians as a 3-month pilot.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Time in EHR per appointment | minutes | down | performance | duration | productivity_time | worker | extracted from Epic’s Signal database | p. 3 ✓ “The main outcomes were mean time in the EHR per appointment, mean time in notes per appointment, and mean after-hours time spent documenting per appointment” |
| O2 | Time in notes per appointment | minutes | down | performance | duration | productivity_time | worker | extracted from Epic’s Signal database | p. 5 ✓ “Compared with the 3-month preperiod, both control and pilot clinicians had a lower median time in notes per appointment” |
| O3 | After-hours time spent documenting per appointment | minutes | down | performance | duration | productivity_time | worker | extracted from Epic’s Signal database | p. 3 ✓ “after-hours time spent documenting per appointment (ie, time in EHR from 5:30 PM to 7 AM on weekdays, weekends, and holidays).” |
| O4 | Mean time to close encounter | hours | down | performance | duration | productivity_time | worker | provided by our institution’s Center for Research Informatics | p. 3 ✓ “Other outcomes included mean time to close encounter, mean appointment length, and mean monthly appointment volume.” |
| O5 | Mean appointment length | hours | neutral | performance | duration | productivity_time | worker | provided by our institution’s Center for Research Informatics | p. 3 ✓ “Data regarding appointment length, time to close encounter, and appointment volume were provided by our institution’s Center for Research Informatics.” |
| O6 | Monthly number of completed appointments | count | up | performance | output_count | productivity_time | worker | provided by our institution’s Center for Research Informatics | p. 5 ✓ “No differences were observed in after-hours time spent documenting per appointment, appointment length, or monthly appointment volume.” |
| O7 | AI scribe use | percentage of encounters | up | behaviour |  | adoption_usage | worker | recorded usage of the Abridge application during the pilot period | p. 5 ✓ “During the pilot period, the AI scribe was used in 48.3% of total encounters (19 486 of 40 350) by the 125 participating clinicians.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C2 | O1 | full sample |  | pre_vs_post |  | Table 2 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment. | p. 5 ✓ “Compared with the 3-month preperiod, both control and pilot clinicians had a lower median time in EHR per appointment” |
| E2 | T1 | T1 vs C2 | O1 | Q1 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q1. | p. 5 ✓ “Quartile 1 (<18% of appointments using the AI scribe) did not have changes in these outcomes.” |
| E3 | T1 | T1 vs C2 | O1 | Q2 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q2. | p. 5 ✓ “Quartile 2 (18%-42% of appointments using the AI scribe) demonstrated a small reduction in time in notes per appointment only” |
| E4 | T1 | T1 vs C2 | O1 | Q3 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q3. | p. 5 ✓ “The next highest quartile (Q3: 42%-80% of appointments using the AI scribe) demonstrated statistically significant reductions of lower magnitude for time in EHR per appointment” |
| E5 | T1 | T1 vs C2 | O1 | Q4 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q4. | p. 5 ✓ “Among clinicians in the top quartile of AI scribe use (Q4: >80% appointments using the AI scribe), there were significant within-group reductions in both time in EHR per appointment” |
| E6 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment. | p. 5 ✓ “In the weighted generalized linear regression model, AI scribe use was associated with an 8.5% ... reduction in time in EHR” |
| E7 | T1 | T1 vs C | O1 | Female |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Female. | p. 7 ✓ “Female clinicians experienced a 9.8% reduction in in EHR time per appointment” |
| E8 | T1 | T1 vs C | O1 | Male |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Male. | p. 7 ✓ “whereas male clinicians did not (Table 3).” |
| E9 | T1 | T1 vs C | O1 | ≤10 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for ≤10. | p. 7 ✓ “Clinicians with 10 or fewer years in practice demonstrated no changes.” |
| E10 | T1 | T1 vs C | O1 | 11 to 20 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for 11 to 20. | p. 7 ✓ “Clinicians with 11 to 20 years in practice had reductions in both EHR time” |
| E11 | T1 | T1 vs C | O1 | >20 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for >20. | p. 7 ✓ “while clinicians in practice for greater than 20 years experienced an improvement only in EHR time” |
| E12 | T1 | T1 vs C | O1 | No |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for No. | p. 7 ✓ “while offsite clinicians did not demonstrate any changes.” |
| E13 | T1 | T1 vs C | O1 | Yes |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Yes. | p. 7 ✓ “Hospital-based clinicians had significant reductions in EHR time (–11.7%; 95% CI, –16.9% to –6.1%; P < .001)” |
| E14 | T1 | T1 vs C | O1 | Advanced practice professional |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Advanced practice professional. | p. 7 ✓ “Electronic health record time improvements were present for both APPs (–14.1%; 95% CI, –21.6% to –5.9%; P = .002)” |
| E15 | T1 | T1 vs C | O1 | Physician |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Physician. | p. 7 ✓ “and physicians (–7 .2%; 95% CI, –11.9% to Figure 1. Pre” |
| E16 | T1 | T1 vs C | O1 | Primary care |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Primary care. | p. 7 ✓ “Primary care clinicians had a 9.7% reduction in EHR time (95% CI, −16.2% to −2.6%; P = .009)” |
| E17 | T1 | T1 vs C | O1 | Medical subspecialty |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Medical subspecialty. | p. 7 ✓ “Medical subspecialists showed similar reductions: a 12.5% reduction in EHR time” |
| E18 | T1 | T1 vs C | O1 | Surgical or procedural |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Surgical or procedural. | p. 7 ✓ “Surgical or procedural clinicians had no significant changes.” |
| E19 | T1 | T1 vs C2 | O2 | full sample |  | pre_vs_post |  | Table 2 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment. | p. 5 ✓ “pilot baseline: median, 7 .5 minutes [IQR, 4.3-13.4 minutes]; intervention period: median, 7 .0 minutes” |
| E20 | T1 | T1 vs C2 | O2 | Q1 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q1. | p. 7 ✓ “Figure 1. Pre–Artificial Intelligence (AI) vs Post-AI Scribe Primary Outcomes for Pilot Clinicians Stratified by Use Quartile (Q) vs Control Group” |
| E21 | T1 | T1 vs C2 | O2 | Q2 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q2. | p. 7 ✓ “Change in median time in notesB” |
| E22 | T1 | T1 vs C2 | O2 | Q3 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q3. | p. 7 ✓ “Each bar represents the difference between preimplementation and postimplementation median values.” |
| E23 | T1 | T1 vs C2 | O2 | Q4 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q4. | p. 5 ✓ “and time in notes per appointment (baseline: median, 10.5 minutes [IQR, 5.8-14.8 minutes]; intervention period: median, 6.8 minutes” |
| E24 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment. | p. 5 ✓ “and a 15.9% (95% CI, –21.2% to –10.4%; P < .001) reduction in time in notes per appointment” |
| E25 | T1 | T1 vs C | O2 | Female |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Female. | p. 7 ✓ “and an 18.4% reduction in time in notes per appointment (95% CI, –24.6% to –11.6%; P < .001)” |
| E26 | T1 | T1 vs C | O2 | Male |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Male. | p. 8 ✓ “Table 3. Stratified Associations of Artificial Intelligence Scribe Use With EHR Time Outcomesa” |
| E27 | T1 | T1 vs C | O2 | ≤10 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for ≤10. | p. 8 ✓ “Subgroup \| Time per appointment In EHR Change in mean % (95% CI)” |
| E28 | T1 | T1 vs C | O2 | 11 to 20 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for 11 to 20. | p. 7 ✓ “and note time (−23.4%; 95% CI, –33.2% to –12.2%; P < .001)” |
| E29 | T1 | T1 vs C | O2 | >20 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for >20. | p. 8 ✓ “Years since completing training ≤10 −3.1 (−8.9 to 3.1) .31 −11” |
| E30 | T1 | T1 vs C | O2 | No |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for No. | p. 8 ✓ “Hospital-based clinic; No; Yes;” |
| E31 | T1 | T1 vs C | O2 | Yes |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Yes. | p. 7 ✓ “and time in notes (–21.7%; 95% CI, –27 .8% to –15.1%; P < .001)” |
| E32 | T1 | T1 vs C | O2 | Advanced practice professional |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Advanced practice professional. | p. 8 ✓ “Clinician type; Advanced practice professional; Physician;” |
| E33 | T1 | T1 vs C | O2 | Physician |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Physician. | p. 8 ✓ “Specialty category; Primary care; Medical subspecialty; Surgical or procedural” |
| E34 | T1 | T1 vs C | O2 | Primary care |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Primary care. | p. 7 ✓ “and a 15.8% reduction in note time (95% CI, −22.9% to −8.0%; P < .001).” |
| E35 | T1 | T1 vs C | O2 | Medical subspecialty |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Medical subspecialty. | p. 7 ✓ “and 18.4% less note time (95% CI, −25.2% to −11.0%; P < .001).” |
| E36 | T1 | T1 vs C | O2 | Surgical or procedural |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Surgical or procedural. | p. 8 ✓ “Time per appointment In notes Change in mean % (95% CI)” |
| E37 | T1 | T1 vs C2 | O3 | full sample |  | pre_vs_post |  | Table 2 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment. | p. 5 ✓ “No differences were observed in after-hours time spent documenting per appointment, appointment length, or monthly appointment volume.” |
| E38 | T1 | T1 vs C2 | O3 | Q1 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q1. | p. 7 ✓ “Change in median after-hours time spent documenting C” |
| E39 | T1 | T1 vs C2 | O3 | Q2 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q2. | p. 7 ✓ “Quartiles reflect increasing scribe use (Q1 = lowest, Q4 = highest).” |
| E40 | T1 | T1 vs C2 | O3 | Q3 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q3. | p. 7 ✓ “The control group is included for reference.” |
| E41 | T1 | T1 vs C2 | O3 | Q4 |  | pre_vs_post |  | Figure 1 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q4. | p. 7 ✓ “Comparisons were performed using the Wilcoxon signed rank test.” |
| E42 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment. | p. 5 ✓ “After-hours time spent documenting per appointment, mean time to close encounter, mean appointment length, and monthly appointment volume did not differ” |
| E43 | T1 | T1 vs C | O3 | Female |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Female. | p. 8 ✓ “After-hours time spent documenting Change in mean % (95% CI)” |
| E44 | T1 | T1 vs C | O3 | Male |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Male. | p. 8 ✓ “after-hours time spent documenting, only APPs” |
| E45 | T1 | T1 vs C | O3 | ≤10 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for ≤10. | p. 8 ✓ “a Each subgroup analysis compares pilot clinicians with control clinicians with the same characteristic (eg, male pilot clinicians vs male controls)” |
| E46 | T1 | T1 vs C | O3 | 11 to 20 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for 11 to 20. | p. 8 ✓ “Percentage change in mean values and 95% CIs were derived from generalized linear models with a log link and gamma distribution.” |
| E47 | T1 | T1 vs C | O3 | >20 |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for >20. | p. 8 ✓ “A separate model was fit for each subgroup.” |
| E48 | T1 | T1 vs C | O3 | No |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for No. | p. 8 ✓ “All models were adjusted for baseline (preperiod) values of the outcome and the other covariates used in the weighting model.” |
| E49 | T1 | T1 vs C | O3 | Yes |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Yes. | p. 8 ✓ “and clinicians practicing at a hospital-based clinic (–15.9%; 95% CI, –28.4% to –1.1%; P = .04) had significant reductions.” |
| E50 | T1 | T1 vs C | O3 | Advanced practice professional |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Advanced practice professional. | p. 8 ✓ “For after-hours time spent documenting, only APPs (–24.7%; 95% CI, –42.9% to –0.7%; P = .047)” |
| E51 | T1 | T1 vs C | O3 | Physician |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Physician. | p. 4 ✓ “Given known disparities in EHR burden by sex and specialty, we also performed exploratory subgroup analyses stratified by sex” |
| E52 | T1 | T1 vs C | O3 | Primary care |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Primary care. | p. 4 ✓ “years in practice, specialty, clinician type (physician vs APP), and practice location (hospital based vs offsite).” |
| E53 | T1 | T1 vs C | O3 | Medical subspecialty |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Medical subspecialty. | p. 7 ✓ “Subgroup analyses revealed differential outcomes for AI scribe use across certain clinician characteristics.” |
| E54 | T1 | T1 vs C | O3 | Surgical or procedural |  | ai_vs_no_ai |  | Table 3 | In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Surgical or procedural. | p. 9 ✓ “The greatest efficiency gains were observed among female clinicians, primary care clinicians, and medical subspecialists.” |
| E55 | T1 | T1 vs C2 | O4 | full sample |  | pre_vs_post |  | Table 2 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Mean time to close encounter. | p. 5 ✓ “and pilot clinicians had a large decrease in time to close encounter” |
| E56 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Mean time to close encounter. | p. 7 ✓ “Figure 2. Artificial Intelligence (AI) Scribe Users vs Control Group by Outcome, July-September 2024” |
| E57 | T1 | T1 vs C2 | O5 | full sample |  | pre_vs_post |  | Table 2 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Mean appointment length. | p. 6 ✓ “Table 2. EHR Outcomes Before and After Artificial Intelligence Scribe Usea” |
| E58 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Mean appointment length. | p. 7 ✓ “Mean appointment length” |
| E59 | T1 | T1 vs C2 | O6 | full sample |  | pre_vs_post |  | Table 2 | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Monthly number of completed appointments. | p. 6 ✓ “Monthly no. of completed appointments” |
| E60 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 2 | In Ambulatory Clinic Encounters, AI Scribe versus Control on Monthly number of completed appointments. | p. 7 ✓ “Monthly No. of completed appointments Mean time to” |
| E61 | T1 | T1 vs C2 | O7 | full sample |  | ai_vs_no_ai |  |  | In Ambulatory Clinic Encounters, AI Scribe versus Baseline on AI scribe use. | p. 5 ✓ “During the pilot period, the AI scribe was used in 48.3% of total encounters” |

## b. The exhibits as printed

### Table 1 (p. 4) — Baseline Characteristics of Pilot and Control Groups (April-June 2024)a

Cells found on the page: 60/60 (table_cells).

| Characteristic | Unweighted Pilot group (n = 125) | Unweighted Control group (n = 478) | Unweighted Difference | Weighted Pilot group (n = 125) | Weighted Control group (n = 478) | Weighted Difference |
|---|---|---|---|---|---|---|
| Sex, No. (%) |  |  |  |  |  |  |
| Female | 83 (66.4) | 267 (55.9) | 0.11 | 75.2 (62.8) | 210.1 (62.8) | 0.0 |
| Male | 42 (33.6) | 211 (44.1) | −0.11 | 44.6 (37.2) | 124.5 (37.2) | 0.0 |
| Years since completing training, No. (%) |  |  |  |  |  |  |
| ≤10 | 56 (44.8) | 230 (48.1) | −0.03 | 55.4 (46.2) | 154.7 (46.2) | 0.0 |
| 11-20 | 40 (32.0) | 115 (24.1) | 0.08 | 34.6 (28.9) | 96.7 (28.9) | 0.0 |
| >20 | 29 (23.2) | 133 (27.8) | −0.05 | 29.8 (24.9) | 83.1 (24.9) | 0.0 |
| Hospital-based clinic, No. (%) |  |  |  |  |  |  |
| No | 44 (35.2) | 162 (33.9) | 0.01 | 42.4 (35.4) | 118.3 (35.4) | 0.0 |
| Yes | 81 (64.8) | 316 (66.1) | −0.01 | 77.4 (64.6) | 216.3 (64.6) | 0.0 |
| Clinician type, No. (%) |  |  |  |  |  |  |
| Advanced practice professional | 8 (6.4) | 108 (22.6) | −0.16 | 9.9 (8.3) | 27.7 (8.3) | 0.0 |
| Physician | 117 (93.6) | 37 (77.4) | 0.16 | 109.8 (91.7) | 306.9 (91.7) | 0.0 |
| Specialty category, No. (%) |  |  |  |  |  |  |
| Primary care | 34 (27.2) | 90 (18.8) | 0.08 | 30.1 (25.1) | 84.1 (25.1) | 0.0 |
| Medical subspecialty | 46 (36.8) | 233 (48.7) | −0.12 | 48.1 (40.2) | 134.5 (40.2) | 0.0 |
| Surgical or procedural | 45 (36.0) | 155 (32.4) | 0.04 | 41.6 (34.7) | 116.1 (34.7) | 0.0 |
| EPIC Proficiency score, mean (SD) | 4.8 (2.2) | 3.7 (2.1) | 0.50 | 4.5 (2.1) | 4.5 (2.2) | 0.0 |
| Time in notes per appointment, mean (SD), min | 11.2 (12.9) | 12.2 (11.7) | −0.09 | 11.0 (10.5) | 11.0 (11.7) | 0.0 |
| After-hours time spent documenting per appointment, mean (SD), min | 5.3 (9.7) | 4.7 (6.0) | 0.07 | 4.9 (5.9) | 4.9 (8.4) | 0.0 |
| Time to close encounter, mean (SD), h | 85.9 (191.2) | 61.6 (147.8) | 0.13 | 77.4 (193.9) | 77.4 (168.0) | 0.0 |
| Appointment length, mean (SD), h | 1.5 (0.7) | 1.5 (0.9) | 0.03 | 1.5 (0.8) | 1.5 (0.7) | 0.0 |
| No. of monthly completed appointments, mean (SD) | 105.3 (86.3) | 96.4 (78.5) | 0.11 | 105.1 (83.2) | 105.1 (84.9) | 0.0 |

*Notes:* a Unweighted and weighted comparisons are shown for sex, training, specialty category, user type, and key outcome variables. Differences represent standardized mean differences for categorical and continuous variables. After weighting, all standardized mean differences were less than 0.01.

### Table 2 (p. 6) — Table 2. EHR Outcomes Before and After Artificial Intelligence Scribe Usea

Cells found on the page: 60/60 (table_cells).

| Outcome | Pilot group (n = 125) Clinicians with data, No. (%) | Pilot group (n = 125) Baseline Median (IQR) | Pilot group (n = 125) Intervention period Median (IQR) | Pilot group (n = 125) Change in median | Pilot group (n = 125) P value | Control group (n = 478) Clinicians with data, No. (%) | Control group (n = 478) Baseline Median (IQR) | Control group (n = 478) Intervention period Median (IQR) | Control group (n = 478) Change in median | Control group (n = 478) P value |
|---|---|---|---|---|---|---|---|---|---|---|
| Time in EHR per appointment, min | 122 (97.6) | 22.2 (12.1 to 37.0) | 20.2 (11.5 to 31.4) | −2.0 | <.001 | 459 (96.0) | 24.2 (14.6 to 37.4) | 23.8 (13.7 to 36.0) | −0.4 | .001 |
| Time in notes per appointment, min | 122 (97.6) | 7.5 (4.3 to 13.4) | 7.0 (3.6 to 10.8) | −0.5 | <.001 | 459 (96.0) | 9.2 (4.8 to 16.3) | 9.0 (4.5 to 14.7) | −0.2 | <.001 |
| After-hours time spent documenting per appointment, min | 113 (90.4) | 3.2 (1.0 to 5.8) | 2.7 (1.0 to 5.8) | −0.5 | .95 | 431 (90.1) | 2.6 (0.8 to 6.2) | 2.5 (0.8 to 6.2) | −0.1 | .47 |
| Mean time to close encounter, h | 123 (98.4) | 24.4 (7.7 to 94.0) | 17.3 (5.4 to 57.0) | −7.1 | <.001 | 463 (96.9) | 16.9 (4.9 to 58.3) | 17.7 (4.7 to 51.0) | 0.8 | <.001 |
| Mean appointment length, h | 123 (98.4) | 1.3 (1.1 to 1.6) | 1.3 (1.0 to 1.5) | 0 | .64 | 457 (95.6) | 1.2 (1.0 to 1.5) | 1.2 (1.0 to 1.5) | 0.0 | .14 |
| Monthly no. of completed appointments | 123 (98.4) | 73.3 (43.3 to 137.0) | 76.7 (43.3 to 148.0) | 3.3 | .19 | 459 (96.0) | 68.0 (43.4 to 126.0) | 68.7 (42.3 to 123.0) | 0.7 | .08 |

*Notes:* Abbreviation: EHR, electronic health record. a P values were calculated using the Wilcoxon signed rank test for paired data. Outcome data were incomplete for some clinicians, primarily due to missing data on after-hours time spent documenting. This missingness largely reflected clinicians with low clinical volume during 1 or more pilot months (eg,/H113495 appointments per week), for whom our institution’s EHR vendor does not report after-hours time spent documenting.

### Table 3 (p. 8) — Table 3. Stratified Associations of Artificial Intelligence Scribe Use With EHR Time Outcomesa

Cells found on the page: 60/60 (table_cells).

| Subgroup | Time per appointment In EHR Change in mean % (95% CI) | Time per appointment In EHR P value | Time per appointment In notes Change in mean % (95% CI) | Time per appointment In notes P value | After-hours time spent documenting Change in mean % (95% CI) | After-hours time spent documenting P value |
|---|---|---|---|---|---|---|
| Sex |  |  |  |  |  |  |
| Female | −9.8 (−15.3 to −3.9) | .002 | −18.4 (−24.6 to −11.6) | <.001 | −10.3 (−25.4 to 7.9) | .25 |
| Male | −5.1 (−11.2 to 1.4) | .12 | −8.2 (−16.3 to 0.8) | .07 | 5.7 (−11.7 to 26.6) | .54 |
| Years since completing training |  |  |  |  |  |  |
| ≤10 | −3.1 (−8.9 to 3.1) | .31 | −11.1 (−17.9 to −3.8) | <.001 | −5.2 (−19.9 to 12.2) | .54 |
| 11 to 20 | −15.0 (−23.4 to −5.7) | .003 | −23.4 (−33.2 to −12.2) | <.001 | −4.1 (−22.5 to 18.7) | .70 |
| >20 | −7.3 (−13.4 to −0.7) | .03 | −9.1 (−18.2 to 1.1) | .08 | 8.4 (−13.6 to 36.0) | .47 |
| Hospital-based clinic |  |  |  |  |  |  |
| No | −2.4 (−9.5 to 5.4) | .54 | −5.8 (−14.8 to 4.1) | .24 | 17.5 (−1.7 to 40.5) | .08 |
| Yes | −11.7 (−16.9 to −6.1) | <.001 | −21.7 (−27.8 to −15.1) | <.001 | −15.9 (−28.4 to −1.1) | .04 |
| Clinician type |  |  |  |  |  |  |
| Advanced practice professional | −14.1 (−21.6 to −5.9) | .002 | −16.9 (−25.0 to −7.8) | <.001 | −24.7 (−42.9 to −0.7) | .05 |
| Physician | −7.2 (−11.9 to −2.3) | .004 | −15.5 (−21.1 to −9.5) | <.001 | −4.7 (−17.7 to 10.5) | .53 |
| Specialty category |  |  |  |  |  |  |
| Primary care | −9.7 (−16.2 to −2.6) | .009 | −15.8 (−22.9 to −8.0) | <.001 | −12.4 (−29.4 to 8.6) | .23 |
| Medical subspecialty | −12.5 (−18.5 to −6.0) | <.001 | −18.4 (−25.2 to −11.0) | <.001 | −4.9 (−21.1 to 14.6) | .60 |
| Surgical or procedural | −2.5 (−10.5 to 6.3) | .57 | −10.0 (−20.1 to 1.4) | .08 | 16.2 (−3.3 to 39.7) | .11 |

*Notes:* Abbreviation: EHR, electronic health record. a Each subgroup analysis compares pilot clinicians with control clinicians with the same characteristic (eg, male pilot clinicians vs male controls)using overlap weighting. Percentage change in mean values and 95% CIs were derived from generalized linear models with a log link and gamma distribution. A separate model was fit for each subgroup. All models were adjusted for baseline (preperiod) values of the outcome and the other covariates used in the weighting model.

### Figure 1 (p. 7) — Pre–Artificial Intelligence (AI) vs Post-AI Scribe Primary Outcomes for Pilot Clinicians Stratified by Use Quartile (Q) vs Control Group

Bar charts depicting median change in total EHR time, time in notes, and after-hours documenting for pilot clinicians stratified by scribe use quartile versus a control group.

| label | value |
|---|---|
| Control (n = 459) Change in median time in EHR per appointment | P <.001 |
| Q1 (n = 31) Change in median time in EHR per appointment | P = .56 |
| Q2 (n = 29) Change in median time in EHR per appointment | P = .16 |
| Q3 (n = 31) Change in median time in EHR per appointment | P = .007 |
| Q4 (n = 31) Change in median time in EHR per appointment | P = .001 |
| Control (n = 459) Change in median time in notes | P <.001 |
| Q1 (n = 31) Change in median time in notes | P = .16 |
| Q2 (n = 29) Change in median time in notes | P = .005 |
| Q3 (n = 31) Change in median time in notes | P <.001 |
| Q4 (n = 31) Change in median time in notes | P <.001 |
| Control (n = 431) Change in median after-hours time spent documenting | P = .47 |
| Q1 (n = 28) Change in median after-hours time spent documenting | P = .28 |
| Q2 (n = 29) Change in median after-hours time spent documenting | P = .73 |
| Q3 (n = 28) Change in median after-hours time spent documenting | P = .93 |
| Q4 (n = 28) Change in median after-hours time spent documenting | P = .65 |

Numbers found on the page: 15/15.

### Figure 2 (p. 7) — Artificial Intelligence (AI) Scribe Users vs Control Group by Outcome, July-September 2024

A forest plot table describing percentage change in mean outcomes for AI scribe users compared with controls from generalized linear models.

| label | value |
|---|---|
| Mean change (95% CI), % (Row 1) | 1.3 (–2.3 to 5.0) |
| Mean change (95% CI), % (Row 2) | –14.2 (–31.5 to 7.6) |
| Mean change (95% CI), % (Row 3) | 0.0 (–16.2 to 19.6) |
| Mean change (95% CI), % (Row 4) | –15.9 (–21.2 to –10.4) |
| Mean change (95% CI), % (Row 5) | –8.5 (–12.8 to –3.9) |
| Mean change (95% CI), % (Row 6) | 3.4 (–3.3 to 10.6) |

Numbers found on the page: 6/6.

### Numbers stated in the text

- p. 2 ✓ “This study was conducted in the ambulatory setting at the University of Chicago Medical Center from July 1 to September 30, 2024. The University of Chicago Medical Center is an academic health system with roughly 1.3 million outpatient encounters annually.” — Contextual volume of encounters
- p. 2 ✓ “In July 2024, the University of Chicago deployed an AI scribe developed by Abridge AI Inc. The tool was offered to clinicians as a 3-month pilot.” — Intervention duration
- p. 4 ✓ “A total of 603 clinicians were included in the final study cohort, comprising 125 AI scribe pilot participants (83 women [66.4%] and 42 men [33.6%]; 69 [55.2%] with >10 years in practice; 46 [36.8%] in a medical subspecialty, 45 [36.0%] in surgery, and 34 [27 .2%] in primary care)...” — Sample sizes and pilot demographics
- p. 4 ✓ “...and 478 control clinicians (267 women [55.9%] and 211 men [44.1%]; 248 [51.9%] with >10 years in practice; 233 [48.7%] in a medical subspecialty, 155 [32.4%] in surgery, and 90 [18.8%] in primary care) (Table 1).” — Control sample demographics
- p. 4 ✓ “Pilot clinicians were predominantly physicians (117 of 125 [93.6%]) and worked largely in hospital-based clinics (81 of 125 [64.8%]).” — Pilot clinicians characteristics
- p. 5 ✓ “During the pilot period, the AI scribe was used in 48.3% of total encounters (19 486 of 40 350) by the 125 participating clinicians.” — AI scribe utilization rate
- p. 5 ✓ “Use of the AI scribe varied substantially across individuals, with clinicians using the scribe in a median of 41.6% (IQR, 18.2%-80.3%) of their encounters.” — Median AI scribe utilization
- p. 5 ✓ “Compared with the 3-month preperiod, both control and pilot clinicians had a lower median time in EHR per appointment (control baseline: median, 24.2 minutes [IQR, 14.6-37 .4 minutes]; intervention period: median, 23.8 minutes [IQR, 13.7-36.0 minutes]; difference, –0.4 minutes;P = .001...)” — Control EHR time reduction
- p. 5 ✓ “...pilot baseline: median, 22.2 minutes [IQR, 12.1-37 .0 minutes]; intervention period: median, 20.2 minutes [IQR, 11.5-31.4 minutes]; difference, −2.0 minutes;P < .001).” — Pilot EHR time reduction
- p. 5 ✓ “Compared with the 3-month preperiod, both control and pilot clinicians had a lower median time in notes per appointment (control baseline: median, 9.2 minutes [IQR, 4.8-16.3 minutes]; intervention period: median, 9.0 minutes [IQR, 4.5-14.7 minutes]; difference, –0.2 minutes;P < .001...)” — Control time in notes reduction
- p. 5 ✓ “...pilot baseline: median, 7 .5 minutes [IQR, 4.3-13.4 minutes]; intervention period: median, 7 .0 minutes [IQR, 3.6-10.8 minutes]; difference, −0.5 minutes; P < .001) (Table 2).” — Pilot time in notes reduction
- p. 5 ✓ “Control clinicians had a small increase in time to close encounters (baseline: median, 16.9 hours [IQR, 4.9-58.3 hours]; intervention period: median, 17 .7 hours [IQR, 4.7-51.0hours]; difference, 0.8 hours; P < .001)...” — Control time to close encounter
- p. 5 ✓ “...and pilot clinicians had a large decrease in time to close encounter (baseline: median, 24.4 hours [IQR, 7 .7-94.0 hours]; intervention period: median, 17 .3 hours [IQR, 5.4-57 .0 hours]; difference, −7 .1 hours;P < .001).” — Pilot time to close encounter
- p. 5 ✓ “Among clinicians in the top quartile of AI scribe use (Q4: >80% appointments using the AI scribe), there were significant within-group reductions in both time in EHR per appointment (baseline: median, 29.0 minutes [IQR, 15.0-38.8 minutes]; intervention period: median, 23.1 minutes [IQR, 16.8-40.8 minutes]; difference, −5.9 minutes; P < .001)...” — Q4 time in EHR reduction
- p. 5 ✓ “...and time in notes per appointment (baseline: median, 10.5 minutes [IQR, 5.8-14.8 minutes]; intervention period: median, 6.8 minutes [IQR, 4.5-10.9 minutes]; difference, −3.7 minutes; P < .001).” — Q4 time in notes reduction
- p. 5 ✓ “The next highest quartile (Q3: 42%-80% of appointments using the AI scribe) demonstrated statistically significant reductions of lower magnitude for time in EHR per appointment (baseline: median, 24.7 minutes [IQR, 17 .3-29.9 minutes]; intervention period: median, 20.8 minutes [IQR, 14.2-31.4 minutes]; difference, −3.9 minutes; P = .007)...” — Q3 time in EHR reduction
- p. 5 ✓ “...and time in notes per appointment (baseline: median, 7 .8 minutes [IQR, 6.2-15.3 minutes]; intervention period: median, 7 .4 minutes [IQR, 5.3-10.3 minutes]; difference, −0.5 minutes; P < .001, respectively).” — Q3 time in notes reduction
- p. 5 ✓ “Quartile 2 (18%-42% of appointments using the AI scribe) demonstrated a small reduction in time in notes per appointment only (baseline: median, 7 .8 minutes [IQR, 3.7-14.4 minutes]; intervention period: median, 7 .7 minutes [IQR, 2.9-10.9 minutes]; difference, −0.1 minutes; P = .005).” — Q2 time in notes reduction
- p. 5 ✓ “In the weighted generalized linear regression model, AI scribe use was associated with an 8.5% (95% CI, –12.8% to –3.9%;P < .001) reduction in time in EHR (ie, 2.4 minutes) and a 15.9% (95% CI, –21.2% to –10.4%;P < .001) reduction in time in notes per appointment (ie, 1.8 minutes) for pilot clinicians compared with controls (Figure 2).” — Main adjusted outcome effects
- p. 7 ✓ “Female clinicians experienced a 9.8% reduction in in EHR time per appointment (95% CI, –15.3% to –3.9%;P = .002) and an 18.4% reduction in time in notes per appointment (95% CI, –24.6% to –11.6%;P < .001), whereas male clinicians did not (Table 3).” — Subgroup outcomes for female clinicians
- p. 7 ✓ “Clinicians with 11 to 20 years in practice had reductions in both EHR time (−15.0%; 95% CI, –23.4% to –5.7%;P = .003) and note time (−23.4%; 95% CI, –33.2% to –12.2%;P < .001), while clinicians in practice for greater than 20 years experienced an improvement only in EHR time (−7 .3%; 95% CI, −13.4% to −0.7%;P = .03).” — Subgroup by years in practice
- p. 7 ✓ “Hospital-based clinicians had significant reductions in EHR time (–11.7%; 95% CI, –16.9% to –6.1%;P < .001) and time in notes (–21.7%; 95% CI, –27 .8% to –15.1%;P < .001), while offsite clinicians did not demonstrate any changes.” — Subgroup by practice location
- p. 7 ✓ “Primary care clinicians had a 9.7% reduction in EHR time (95% CI, −16.2% to −2.6%; P = .009) and a 15.8% reduction in note time (95% CI, −22.9% to −8.0%;P < .001).” — Subgroup by primary care specialty
- p. 7 ✓ “Medical subspecialists showed similar reductions: a 12.5% reduction in EHR time (95% CI, −18.5% to −6.0%; P < .001) and 18.4% less note time (95% CI, −25.2% to −11.0%;P < .001).” — Subgroup by medical subspecialty
- p. 8 ✓ “For after-hours time spent documenting, only APPs (–24.7%; 95% CI, –42.9% to –0.7%;P = .047) and clinicians practicing at a hospital-based clinic (–15.9%; 95% CI, –28.4% to –1.1%; P = .04) had significant reductions.” — Subgroup on after-hours documenting
- p. 8 ✓ “If a clinician sees 20 patients over the course of the day, the potential time savings amounts to 48 minutes—close to an hour that could be redirected toward direct patient care, engagement with clinical decision support tools, trainee education, or administrative tasks.” — Extrapolated time savings
- p. 9 ✓ “Although encounter closure time decreased significantly in the pre-post analysis among AI scribe users (median reduction of 7 .1 hours), this outcome was not statistically significant in the propensity score analysis.” — Closure time reduction summary

## c. The estimates mapped to the estimands

### E1 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 2, col Pilot group (n = 125) Change in median, row Time in EHR per appointment, min | Wilcoxon signed rank test for paired data | 122 | 22.2 |  | 122 | 20.2 |  |  | −2.0 | -2.0 | mean_difference | minutes |  |  |  | <.001 |  |  | p. 6 ✓ “−2.0” | p. 5 ✓ “...pilot baseline: median, 22.2 minutes [IQR, 12.1-37 .0 minutes]; intervention period: median, 20.2 minutes [IQR, 11.5-31.4 minutes]; difference, −2.0 minutes;P < .001).” |

*Why est_1 is the main estimate:* This is one of the two complementary main analyses (pre-post median difference).

### E2 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Figure 1, col Change in median time in EHR per appointment, row Q1 (n = 31) | Wilcoxon signed rank test for paired data on Q1 subgroup |  |  |  | 31 |  |  |  |  |  | mean_difference | minutes |  |  |  | .56 |  |  | p. 7 ✓ “Q3 (n = 31) Q4 (n = 31) Change in median time in EHR per appointmentA P <.001 P = .56” |  |

*Why est_2 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E3 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Figure 1, col Change in median time in EHR per appointment, row Q2 (n = 29) | Wilcoxon signed rank test for paired data on Q2 subgroup |  |  |  | 29 |  |  |  |  |  | mean_difference | minutes |  |  |  | .16 |  |  | p. 7 ✓ “Q3 (n = 31) Q4 (n = 31) Change in median time in EHR per appointmentA P <.001 P = .56” |  |

*Why est_3 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E4 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | text | Wilcoxon signed rank test for paired data on Q3 subgroup | 31 | 24.7 |  | 31 | 20.8 |  |  | −3.9 | -3.9 | mean_difference | minutes |  |  |  | .007 |  |  | p. 5 ✓ “The next highest quartile (Q3: 42%-80% of appointments using the AI scribe) demonstrated statistically significant reductions of lower magnitude for time in EHR per appointment (baseline: median, 24.7 minutes [IQR, 17 .3-29.9 minutes]; intervention period: median, 20.8 minutes [IQR, 14.2-31.4 minutes]; difference, −3.9 minutes; P = .007)...” |  |

*Why est_4 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E5 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in EHR per appointment, for Q4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | text | Wilcoxon signed rank test for paired data on Q4 subgroup | 31 | 29.0 |  | 31 | 23.1 |  |  | −5.9 | -5.9 | mean_difference | minutes |  |  |  | <.001 |  |  | p. 5 ✓ “Among clinicians in the top quartile of AI scribe use (Q4: >80% appointments using the AI scribe), there were significant within-group reductions in both time in EHR per appointment (baseline: median, 29.0 minutes [IQR, 15.0-38.8 minutes]; intervention period: median, 23.1 minutes [IQR, 16.8-40.8 minutes]; difference, −5.9 minutes; P < .001)...” |  |

*Why est_5 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E6 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Figure 2, col Mean change (95% CI), %, row Row 5 | Weighted generalized linear model with log link and gamma distribution |  | 23.8 |  |  |  |  |  | –8.5 | -8.5 | percent_change | percent |  | [-12.8, -3.9] |  | <.001 |  |  | p. 7 ✓ “Mean change (95% CI), % (Row 5): –8.5 (–12.8 to –3.9)” | p. 5 ✓ “In the weighted generalized linear regression model, AI scribe use was associated with an 8.5% (95% CI, –12.8% to –3.9%;P < .001) reduction in time in EHR (ie, 2.4 minutes)” |

*Why est_6 is the main estimate:* This is one of the two complementary main analyses (propensity score weighted comparison to controls).

### E7 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 3, panel Sex, col Time per appointment In EHR Change in mean % (95% CI), row Female | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −9.8 | -9.8 | percent_change | percent |  | [-15.3, -3.9] |  | .002 |  |  | p. 8 ✓ “−9.8 (−15.3 to −3.9)” | p. 7 ✓ “Female clinicians experienced a 9.8% reduction in in EHR time per appointment (95% CI, –15.3% to –3.9%;P = .002)” |

*Why est_7 is the main estimate:* Subgroup analysis reported in a secondary table.

### E8 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 3, panel Sex, col Time per appointment In EHR Change in mean % (95% CI), row Male | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −5.1 | -5.1 | percent_change | percent |  | [-11.2, 1.4] |  | .12 |  |  | p. 8 ✓ “−5.1 (−11.2 to 1.4)” |  |

*Why est_8 is the main estimate:* Subgroup analysis reported in a secondary table.

### E9 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for ≤10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row ≤10 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −3.1 | -3.1 | percent_change | percent |  | [-8.9, 3.1] |  | .31 |  |  | p. 8 ✓ “−3.1 (−8.9 to 3.1)” |  |

*Why est_9 is the main estimate:* Subgroup analysis reported in a secondary table.

### E10 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for 11 to 20.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row 11 to 20 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −15.0 | -15.0 | percent_change | percent |  | [-23.4, -5.7] |  | .003 |  |  | p. 8 ✓ “−15.0 (−23.4 to −5.7)” |  |

*Why est_10 is the main estimate:* Subgroup analysis reported in a secondary table.

### E11 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for >20.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row >20 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −7.3 | -7.3 | percent_change | percent |  | [-13.4, -0.7] |  | .03 |  |  | p. 8 ✓ “−7.3 (−13.4 to −0.7)” |  |

*Why est_11 is the main estimate:* Subgroup analysis reported in a secondary table.

### E12 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for No.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 3, panel Hospital-based clinic, col Time per appointment In EHR Change in mean % (95% CI), row No | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −2.4 | -2.4 | percent_change | percent |  | [-9.5, 5.4] |  | .54 |  |  | p. 8 ✓ “−2.4 (−9.5 to 5.4)” |  |

*Why est_12 is the main estimate:* Subgroup analysis reported in a secondary table.

### E13 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Yes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 3, panel Hospital-based clinic, col Time per appointment In EHR Change in mean % (95% CI), row Yes | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −11.7 | -11.7 | percent_change | percent |  | [-16.9, -6.1] |  | <.001 |  |  | p. 8 ✓ “−11.7 (−16.9 to −6.1)” |  |

*Why est_13 is the main estimate:* Subgroup analysis reported in a secondary table.

### E14 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Advanced practice professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 3, panel Clinician type, col Time per appointment In EHR Change in mean % (95% CI), row Advanced practice professional | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −14.1 | -14.1 | percent_change | percent |  | [-21.6, -5.9] |  | .002 |  |  | p. 8 ✓ “−14.1 (−21.6 to −5.9)” |  |

*Why est_14 is the main estimate:* Subgroup analysis reported in a secondary table.

### E15 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Physician.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 3, panel Clinician type, col Time per appointment In EHR Change in mean % (95% CI), row Physician | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −7.2 | -7.2 | percent_change | percent |  | [-11.9, -2.3] |  | .004 |  |  | p. 8 ✓ “−7.2 (−11.9 to −2.3)” |  |

*Why est_15 is the main estimate:* Subgroup analysis reported in a secondary table.

### E16 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Primary care.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Primary care | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −9.7 | -9.7 | percent_change | percent |  | [-16.2, -2.6] |  | .009 |  |  | p. 8 ✓ “−9.7 (−16.2 to −2.6)” |  |

*Why est_16 is the main estimate:* Subgroup analysis reported in a secondary table.

### E17 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Medical subspecialty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Medical subspecialty | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −12.5 | -12.5 | percent_change | percent |  | [-18.5, -6.0] |  | <.001 |  |  | p. 8 ✓ “−12.5 (−18.5 to −6.0)” |  |

*Why est_17 is the main estimate:* Subgroup analysis reported in a secondary table.

### E18 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in EHR per appointment, for Surgical or procedural.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Surgical or procedural | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −2.5 | -2.5 | percent_change | percent |  | [-10.5, 6.3] |  | .57 |  |  | p. 8 ✓ “−2.5 (−10.5 to 6.3)” |  |

*Why est_18 is the main estimate:* Subgroup analysis reported in a secondary table.

### E19 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 2, col Pilot group (n = 125) Change in median, row Time in notes per appointment, min | Wilcoxon signed rank test for paired data | 122 | 7.5 |  | 122 | 7.0 |  |  | −0.5 | -0.5 | mean_difference | minutes |  |  |  | <.001 |  |  | p. 6 ✓ “−0.5” | p. 5 ✓ “...pilot baseline: median, 7 .5 minutes [IQR, 4.3-13.4 minutes]; intervention period: median, 7 .0 minutes [IQR, 3.6-10.8 minutes]; difference, −0.5 minutes; P < .001)” |

*Why est_19 is the main estimate:* This is one of the two complementary main analyses (pre-post median difference).

### E20 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Figure 1, col Change in median time in notes, row Q1 (n = 31) | Wilcoxon signed rank test for paired data on Q1 subgroup |  |  |  | 31 |  |  |  |  |  | mean_difference | minutes |  |  |  | .16 |  |  | p. 7 ✓ “Q3 (n = 31) Q4 (n = 31) Change in median time in notesB P <.001 P = .16” |  |

*Why est_20 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E21 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | text | Wilcoxon signed rank test for paired data on Q2 subgroup | 29 | 7.8 |  | 29 | 7.7 |  |  | −0.1 | -0.1 | mean_difference | minutes |  |  |  | .005 |  |  | p. 5 ✓ “Quartile 2 (18%-42% of appointments using the AI scribe) demonstrated a small reduction in time in notes per appointment only (baseline: median, 7 .8 minutes [IQR, 3.7-14.4 minutes]; intervention period: median, 7 .7 minutes [IQR, 2.9-10.9 minutes]; difference, −0.1 minutes; P = .005).” |  |

*Why est_21 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E22 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Wilcoxon signed rank test for paired data on Q3 subgroup | 31 | 7.8 |  | 31 | 7.4 |  |  | −0.5 | -0.5 | mean_difference | minutes |  |  |  | <.001 |  |  | p. 5 ✓ “...and time in notes per appointment (baseline: median, 7 .8 minutes [IQR, 6.2-15.3 minutes]; intervention period: median, 7 .4 minutes [IQR, 5.3-10.3 minutes]; difference, −0.5 minutes; P < .001, respectively).” |  |

*Why est_22 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E23 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Time in notes per appointment, for Q4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | text | Wilcoxon signed rank test for paired data on Q4 subgroup | 31 | 10.5 |  | 31 | 6.8 |  |  | −3.7 | -3.7 | mean_difference | minutes |  |  |  | <.001 |  |  | p. 5 ✓ “...and time in notes per appointment (baseline: median, 10.5 minutes [IQR, 5.8-14.8 minutes]; intervention period: median, 6.8 minutes [IQR, 4.5-10.9 minutes]; difference, −3.7 minutes; P < .001).” |  |

*Why est_23 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E24 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Figure 2, col Mean change (95% CI), %, row Row 4 | Weighted generalized linear model with log link and gamma distribution |  | 11.0 |  |  |  |  |  | –15.9 | -15.9 | percent_change | percent |  | [-21.2, -10.4] |  | <.001 |  |  | p. 7 ✓ “Mean change (95% CI), % (Row 4): –15.9 (–21.2 to –10.4)” | p. 5 ✓ “a 15.9% (95% CI, –21.2% to –10.4%;P < .001) reduction in time in notes per appointment (ie, 1.8 minutes) for pilot clinicians compared with controls” |

*Why est_24 is the main estimate:* This is one of the two complementary main analyses (propensity score weighted comparison to controls).

### E25 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 3, panel Sex, col Time per appointment In notes Change in mean % (95% CI), row Female | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −18.4 | -18.4 | percent_change | percent |  | [-24.6, -11.6] |  | <.001 |  |  | p. 8 ✓ “−18.4 (−24.6 to −11.6)” |  |

*Why est_25 is the main estimate:* Subgroup analysis reported in a secondary table.

### E26 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 3, panel Sex, col Time per appointment In notes Change in mean % (95% CI), row Male | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −8.2 | -8.2 | percent_change | percent |  | [-16.3, 0.8] |  | .07 |  |  | p. 8 ✓ “−8.2 (−16.3 to 0.8)” |  |

*Why est_26 is the main estimate:* Subgroup analysis reported in a secondary table.

### E27 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for ≤10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row ≤10 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −11.1 | -11.1 | percent_change | percent |  | [-17.9, -3.8] |  | <.001 |  |  | p. 8 ✓ “−11.1 (−17.9 to −3.8)” |  |

*Why est_27 is the main estimate:* Subgroup analysis reported in a secondary table.

### E28 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for 11 to 20.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row 11 to 20 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −23.4 | -23.4 | percent_change | percent |  | [-33.2, -12.2] |  | <.001 |  |  | p. 8 ✓ “−23.4 (−33.2 to −12.2)” |  |

*Why est_28 is the main estimate:* Subgroup analysis reported in a secondary table.

### E29 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for >20.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row >20 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −9.1 | -9.1 | percent_change | percent |  | [-18.2, 1.1] |  | .08 |  |  | p. 8 ✓ “−9.1 (−18.2 to 1.1)” |  |

*Why est_29 is the main estimate:* Subgroup analysis reported in a secondary table.

### E30 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for No.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 3, panel Hospital-based clinic, col Time per appointment In notes Change in mean % (95% CI), row No | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −5.8 | -5.8 | percent_change | percent |  | [-14.8, 4.1] |  | .24 |  |  | p. 8 ✓ “−5.8 (−14.8 to 4.1)” |  |

*Why est_30 is the main estimate:* Subgroup analysis reported in a secondary table.

### E31 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Yes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 3, panel Hospital-based clinic, col Time per appointment In notes Change in mean % (95% CI), row Yes | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −21.7 | -21.7 | percent_change | percent |  | [-27.8, -15.1] |  | <.001 |  |  | p. 8 ✓ “−21.7 (−27.8 to −15.1)” |  |

*Why est_31 is the main estimate:* Subgroup analysis reported in a secondary table.

### E32 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Advanced practice professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 3, panel Clinician type, col Time per appointment In notes Change in mean % (95% CI), row Advanced practice professional | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −16.9 | -16.9 | percent_change | percent |  | [-25.0, -7.8] |  | <.001 |  |  | p. 8 ✓ “−16.9 (−25.0 to −7.8)” |  |

*Why est_32 is the main estimate:* Subgroup analysis reported in a secondary table.

### E33 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Physician.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 3, panel Clinician type, col Time per appointment In notes Change in mean % (95% CI), row Physician | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −15.5 | -15.5 | percent_change | percent |  | [-21.1, -9.5] |  | <.001 |  |  | p. 8 ✓ “−15.5 (−21.1 to −9.5)” |  |

*Why est_33 is the main estimate:* Subgroup analysis reported in a secondary table.

### E34 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Primary care.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Primary care | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −15.8 | -15.8 | percent_change | percent |  | [-22.9, -8.0] |  | <.001 |  |  | p. 8 ✓ “−15.8 (−22.9 to −8.0)” |  |

*Why est_34 is the main estimate:* Subgroup analysis reported in a secondary table.

### E35 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Medical subspecialty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Medical subspecialty | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −18.4 | -18.4 | percent_change | percent |  | [-25.2, -11.0] |  | <.001 |  |  | p. 8 ✓ “−18.4 (−25.2 to −11.0)” |  |

*Why est_35 is the main estimate:* Subgroup analysis reported in a secondary table.

### E36 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Time in notes per appointment, for Surgical or procedural.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Surgical or procedural | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −10.0 | -10.0 | percent_change | percent |  | [-20.1, 1.4] |  | .08 |  |  | p. 8 ✓ “−10.0 (−20.1 to 1.4)” |  |

*Why est_36 is the main estimate:* Subgroup analysis reported in a secondary table.

### E37 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 2, col Pilot group (n = 125) Change in median, row After-hours time spent documenting per appointment, min | Wilcoxon signed rank test for paired data | 113 | 3.2 |  | 113 | 2.7 |  |  | −0.5 | -0.5 | mean_difference | minutes |  |  |  | .95 |  |  | p. 6 ✓ “−0.5” |  |

*Why est_37 is the main estimate:* This is one of the two complementary main analyses (pre-post median difference).

### E38 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q1.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Figure 1, col Change in median after-hours time spent documenting, row Q1 (n = 28) | Wilcoxon signed rank test for paired data on Q1 subgroup |  |  |  | 28 |  |  |  |  |  | mean_difference | minutes |  |  |  | .28 |  |  | p. 7 ✓ “Q3 (n = 28) Q4 (n = 28) Change in median after-hours time spent documenting C P = .47 P = .28” |  |

*Why est_38 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E39 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q2.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Figure 1, col Change in median after-hours time spent documenting, row Q2 (n = 29) | Wilcoxon signed rank test for paired data on Q2 subgroup |  |  |  | 29 |  |  |  |  |  | mean_difference | minutes |  |  |  | .73 |  |  | p. 7 ✓ “Q3 (n = 28) Q4 (n = 28) Change in median after-hours time spent documenting C P = .47” |  |

*Why est_39 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E40 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q3.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Figure 1, col Change in median after-hours time spent documenting, row Q3 (n = 28) | Wilcoxon signed rank test for paired data on Q3 subgroup |  |  |  | 28 |  |  |  |  |  | mean_difference | minutes |  |  |  | .93 |  |  | p. 7 ✓ “Q3 (n = 28) Q4 (n = 28) Change in median after-hours time spent documenting C P” |  |

*Why est_40 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E41 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on After-hours time spent documenting per appointment, for Q4.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Figure 1, col Change in median after-hours time spent documenting, row Q4 (n = 28) | Wilcoxon signed rank test for paired data on Q4 subgroup |  |  |  | 28 |  |  |  |  |  | mean_difference | minutes |  |  |  | .65 |  |  | p. 7 ✓ “Q4 (n = 28) Change in median after-hours time spent documenting C P” |  |

*Why est_41 is the main estimate:* This is a subgroup analysis by AI scribe use quartile.

### E42 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Figure 2, col Mean change (95% CI), %, row Row 3 | Weighted generalized linear model with log link and gamma distribution |  | 4.9 |  |  |  |  |  | 0.0 | 0.0 | percent_change | percent |  | [-16.2, 19.6] |  |  |  |  | p. 7 ✓ “Mean change (95% CI), % (Row 3): 0.0 (–16.2 to 19.6)” |  |

*Why est_42 is the main estimate:* This is one of the two complementary main analyses (propensity score weighted comparison to controls).

### E43 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Female.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 3, panel Sex, col After-hours time spent documenting Change in mean % (95% CI), row Female | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −10.3 | -10.3 | percent_change | percent |  | [-25.4, 7.9] |  | .25 |  |  | p. 8 ✓ “−10.3 (−25.4 to 7.9)” |  |

*Why est_43 is the main estimate:* Subgroup analysis reported in a secondary table.

### E44 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Male.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 3, panel Sex, col After-hours time spent documenting Change in mean % (95% CI), row Male | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | 5.7 | 5.7 | percent_change | percent |  | [-11.7, 26.6] |  | .54 |  |  | p. 8 ✓ “5.7 (−11.7 to 26.6)” |  |

*Why est_44 is the main estimate:* Subgroup analysis reported in a secondary table.

### E45 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for ≤10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row ≤10 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −5.2 | -5.2 | percent_change | percent |  | [-19.9, 12.2] |  | .54 |  |  | p. 8 ✓ “−5.2 (−19.9 to 12.2)” |  |

*Why est_45 is the main estimate:* Subgroup analysis reported in a secondary table.

### E46 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for 11 to 20.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row 11 to 20 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −4.1 | -4.1 | percent_change | percent |  | [-22.5, 18.7] |  | .70 |  |  | p. 8 ✓ “−4.1 (−22.5 to 18.7)” |  |

*Why est_46 is the main estimate:* Subgroup analysis reported in a secondary table.

### E47 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for >20.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row >20 | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | 8.4 | 8.4 | percent_change | percent |  | [-13.6, 36.0] |  | .47 |  |  | p. 8 ✓ “8.4 (−13.6 to 36.0)” |  |

*Why est_47 is the main estimate:* Subgroup analysis reported in a secondary table.

### E48 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for No.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 3, panel Hospital-based clinic, col After-hours time spent documenting Change in mean % (95% CI), row No | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | 17.5 | 17.5 | percent_change | percent |  | [-1.7, 40.5] |  | .08 |  |  | p. 8 ✓ “17.5 (−1.7 to 40.5)” |  |

*Why est_48 is the main estimate:* Subgroup analysis reported in a secondary table.

### E49 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Yes.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 3, panel Hospital-based clinic, col After-hours time spent documenting Change in mean % (95% CI), row Yes | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −15.9 | -15.9 | percent_change | percent |  | [-28.4, -1.1] |  | .04 |  |  | p. 8 ✓ “−15.9 (−28.4 to −1.1)” |  |

*Why est_49 is the main estimate:* Subgroup analysis reported in a secondary table.

### E50 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Advanced practice professional.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 3, panel Clinician type, col After-hours time spent documenting Change in mean % (95% CI), row Advanced practice professional | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −24.7 | -24.7 | percent_change | percent |  | [-42.9, -0.7] |  | .05 |  |  | p. 8 ✓ “−24.7 (−42.9 to −0.7)” |  |

*Why est_50 is the main estimate:* Subgroup analysis reported in a secondary table.

### E51 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Physician.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 3, panel Clinician type, col After-hours time spent documenting Change in mean % (95% CI), row Physician | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −4.7 | -4.7 | percent_change | percent |  | [-17.7, 10.5] |  | .53 |  |  | p. 8 ✓ “−4.7 (−17.7 to 10.5)” |  |

*Why est_51 is the main estimate:* Subgroup analysis reported in a secondary table.

### E52 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Primary care.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Primary care | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −12.4 | -12.4 | percent_change | percent |  | [-29.4, 8.6] |  | .23 |  |  | p. 8 ✓ “−12.4 (−29.4 to 8.6)” |  |

*Why est_52 is the main estimate:* Subgroup analysis reported in a secondary table.

### E53 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Medical subspecialty.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Medical subspecialty | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | −4.9 | -4.9 | percent_change | percent |  | [-21.1, 14.6] |  | .60 |  |  | p. 8 ✓ “−4.9 (−21.1 to 14.6)” |  |

*Why est_53 is the main estimate:* Subgroup analysis reported in a secondary table.

### E54 — In Ambulatory Clinic Encounters, AI Scribe versus Control on After-hours time spent documenting per appointment, for Surgical or procedural.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Surgical or procedural | Subgroup generalized linear model with overlap weighting |  |  |  |  |  |  |  | 16.2 | 16.2 | percent_change | percent |  | [-3.3, 39.7] |  | .11 |  |  | p. 8 ✓ “16.2 (−3.3 to 39.7)” |  |

*Why est_54 is the main estimate:* Subgroup analysis reported in a secondary table.

### E55 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Mean time to close encounter.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 2, col Pilot group (n = 125) Change in median, row Mean time to close encounter, h | Wilcoxon signed rank test for paired data | 123 | 24.4 |  | 123 | 17.3 |  |  | −7.1 | -7.1 | mean_difference | hours |  |  |  | <.001 |  |  | p. 6 ✓ “−7.1” |  |

*Why est_55 is the main estimate:* This is one of the two complementary main analyses (pre-post median difference).

### E56 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Mean time to close encounter.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Figure 2, col Mean change (95% CI), %, row Row 2 | Weighted generalized linear model with log link and gamma distribution |  | 77.4 |  |  |  |  |  | –14.2 | -14.2 | percent_change | percent |  | [-31.5, 7.6] |  |  |  |  | p. 7 ✓ “Mean change (95% CI), % (Row 2): –14.2 (–31.5 to 7.6)” |  |

*Why est_56 is the main estimate:* This is one of the two complementary main analyses (propensity score weighted comparison to controls).

### E57 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Mean appointment length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table 2, col Pilot group (n = 125) Change in median, row Mean appointment length, h | Wilcoxon signed rank test for paired data | 123 | 1.3 |  | 123 | 1.3 |  |  | 0 | 0 | mean_difference | hours |  |  |  | .64 |  |  | p. 6 ✓ “0” |  |

*Why est_57 is the main estimate:* This is one of the two complementary main analyses (pre-post median difference).

### E58 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Mean appointment length.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Figure 2, col Mean change (95% CI), %, row Row 6 | Weighted generalized linear model with log link and gamma distribution |  | 1.5 |  |  |  |  |  | 3.4 | 3.4 | percent_change | percent |  | [-3.3, 10.6] |  |  |  |  | p. 7 ✓ “Mean change (95% CI), % (Row 6): 3.4 (–3.3 to 10.6)” |  |

*Why est_58 is the main estimate:* This is one of the two complementary main analyses (propensity score weighted comparison to controls).

### E59 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on Monthly number of completed appointments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table 2, col Pilot group (n = 125) Change in median, row Monthly no. of completed appointments | Wilcoxon signed rank test for paired data | 123 | 73.3 |  | 123 | 76.7 |  |  | 3.3 | 3.3 | mean_difference | count |  |  |  | .19 |  |  | p. 6 ✓ “3.3” |  |

*Why est_59 is the main estimate:* This is one of the two complementary main analyses (pre-post median difference).

### E60 — In Ambulatory Clinic Encounters, AI Scribe versus Control on Monthly number of completed appointments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Figure 2, col Mean change (95% CI), %, row Row 1 | Weighted generalized linear model with log link and gamma distribution |  | 105.1 |  |  |  |  |  | 1.3 | 1.3 | percent_change | percent |  | [-2.3, 5.0] |  |  |  |  | p. 7 ✓ “Mean change (95% CI), % (Row 1): 1.3 (–2.3 to 5.0)” |  |

*Why est_60 is the main estimate:* This is one of the two complementary main analyses (propensity score weighted comparison to controls).

### E61 — In Ambulatory Clinic Encounters, AI Scribe versus Baseline on AI scribe use.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | text | Level of use during pilot period |  |  |  | 125 | 48.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “During the pilot period, the AI scribe was used in 48.3% of total encounters (19 486 of 40 350) by the 125 participating clinicians.” |  |

*Why est_61 is the main estimate:* Descriptive statistic of AI scribe usage reported in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Control group Change in median, row: Time in EHR per appointment: Pre-post change in EHR time for control group (-0.4 minutes)
- Table 2, Control group Change in median, row: Time in notes per appointment: Pre-post change in notes time for control group (-0.2 minutes)
- Table 2, Control group Change in median, row: After-hours time spent documenting: Pre-post change in after-hours time for control group (-0.1 minutes)
- Table 2, Control group Change in median, row: Mean time to close encounter: Pre-post change in time to close encounter for control group (0.8 hours)
- Table 2, Control group Change in median, row: Mean appointment length: Pre-post change in mean appointment length for control group (0.0 hours)
- Table 2, Control group Change in median, row: Monthly no. of completed appointments: Pre-post change in monthly volume for control group (0.7 appointments)
- Figure 1, Control (n = 459) Change in median time in EHR per appointment: P-value for pre-post change in EHR time for control group (<.001)
- Figure 1, Control (n = 459) Change in median time in notes: P-value for pre-post change in notes time for control group (<.001)
- Figure 1, Control (n = 431) Change in median after-hours time spent documenting: P-value for pre-post change in after-hours time for control group (.47)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "observational" (p. 2 ✓) |
| identification_strategy | "matching" (p. 3 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 1 ✓) |
| data_source | ["private_admin_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 3 ✓) |
| period_start_month | 4 |
| period_end_year | 2024 (p. 3 ✓) |
| period_end_month | 9 |
| sample_size | 603 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The study evaluates a voluntary pilot of an AI scribe (Abridge) at University of Chicago Medicine, analyzing outcomes via pre-post and propensity score weighted methods." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Ambulatory Clinic Encounters" |
| task_label | "writing_editing" (p. 2 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 2 ✓) |
| task_embodiment | "co_present" (p. 9 ✓) |
| task_notes | "The AI scribe specifically assists with the documentation portion of the ambulatory clinic encounters." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "control clinicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✗) |
| n_arm | 478 (p. 4 ✓) |
| arm_description | "Standard EHR use without AI scribe (covariate-balanced nonusers)." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "pilot clinicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✗) |
| n_arm | 125 (p. 4 ✓) |
| arm_description | "Standard EHR use during the 3-month pre-pilot baseline period." (p. 3 ✓) |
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
| arm_label | "AI Scribe" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "pilot clinicians" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 2 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["United States"] (p. 2 ✗) |
| n_arm | 125 (p. 4 ✓) |
| arm_description | "An AI scribe developed by Abridge AI Inc. accessed via a mobile app to generate SOAP notes." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Abridge AI scribe" (p. 2 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| ai_use_required | "optional" (p. 2 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 122 result row(s) (61 reference-arm rows, 122 marked main). Quotes found: 228/231.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Time in EHR per appointment | full sample |  | reference | ✓ | 122 | 22.2 |  |  |  |  | Table 2, col Pilot group (n = 125) Change in median, row Time in EHR per appointment, min |
| T1 | T1 | C2 | Time in EHR per appointment | full sample |  | main | ✓ | 122 | 20.2 |  | −2.0 |  | <.001 | Table 2, col Pilot group (n = 125) Change in median, row Time in EHR per appointment, min |
| T1 | C2 |  | Time in EHR per appointment | Q1 |  | reference | ✓ |  |  |  |  |  |  | Figure 1, col Change in median time in EHR per appointment, row Q1 (n = 31) |
| T1 | T1 | C2 | Time in EHR per appointment | Q1 |  | main | ✓ | 31 |  |  |  |  | .56 | Figure 1, col Change in median time in EHR per appointment, row Q1 (n = 31) |
| T1 | C2 |  | Time in EHR per appointment | Q2 |  | reference | ✓ |  |  |  |  |  |  | Figure 1, col Change in median time in EHR per appointment, row Q2 (n = 29) |
| T1 | T1 | C2 | Time in EHR per appointment | Q2 |  | main | ✓ | 29 |  |  |  |  | .16 | Figure 1, col Change in median time in EHR per appointment, row Q2 (n = 29) |
| T1 | C2 |  | Time in EHR per appointment | Q3 |  | reference | ✓ | 31 | 24.7 |  |  |  |  | text |
| T1 | T1 | C2 | Time in EHR per appointment | Q3 |  | main | ✓ | 31 | 20.8 |  | −3.9 |  | .007 | text |
| T1 | C2 |  | Time in EHR per appointment | Q4 |  | reference | ✓ | 31 | 29.0 |  |  |  |  | text |
| T1 | T1 | C2 | Time in EHR per appointment | Q4 |  | main | ✓ | 31 | 23.1 |  | −5.9 |  | <.001 | text |
| T1 | C |  | Time in EHR per appointment | full sample |  | reference | ✓ |  | 23.8 |  |  |  |  | Figure 2, col Mean change (95% CI), %, row Row 5 |
| T1 | T1 | C | Time in EHR per appointment | full sample |  | main | ✓ |  |  |  | –8.5 |  | <.001 | Figure 2, col Mean change (95% CI), %, row Row 5 |
| T1 | C |  | Time in EHR per appointment | Female |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Sex, col Time per appointment In EHR Change in mean % (95% CI), row Female |
| T1 | T1 | C | Time in EHR per appointment | Female |  | main | ✓ |  |  |  | −9.8 |  | .002 | Table 3, panel Sex, col Time per appointment In EHR Change in mean % (95% CI), row Female |
| T1 | C |  | Time in EHR per appointment | Male |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Sex, col Time per appointment In EHR Change in mean % (95% CI), row Male |
| T1 | T1 | C | Time in EHR per appointment | Male |  | main | ✓ |  |  |  | −5.1 |  | .12 | Table 3, panel Sex, col Time per appointment In EHR Change in mean % (95% CI), row Male |
| T1 | C |  | Time in EHR per appointment | ≤10 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row ≤10 |
| T1 | T1 | C | Time in EHR per appointment | ≤10 |  | main | ✓ |  |  |  | −3.1 |  | .31 | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row ≤10 |
| T1 | C |  | Time in EHR per appointment | 11 to 20 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row 11 to 20 |
| T1 | T1 | C | Time in EHR per appointment | 11 to 20 |  | main | ✓ |  |  |  | −15.0 |  | .003 | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row 11 to 20 |
| T1 | C |  | Time in EHR per appointment | >20 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row >20 |
| T1 | T1 | C | Time in EHR per appointment | >20 |  | main | ✓ |  |  |  | −7.3 |  | .03 | Table 3, panel Years since completing training, col Time per appointment In EHR Change in mean % (95% CI), row >20 |
| T1 | C |  | Time in EHR per appointment | No |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Hospital-based clinic, col Time per appointment In EHR Change in mean % (95% CI), row No |
| T1 | T1 | C | Time in EHR per appointment | No |  | main | ✓ |  |  |  | −2.4 |  | .54 | Table 3, panel Hospital-based clinic, col Time per appointment In EHR Change in mean % (95% CI), row No |
| T1 | C |  | Time in EHR per appointment | Yes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Hospital-based clinic, col Time per appointment In EHR Change in mean % (95% CI), row Yes |
| T1 | T1 | C | Time in EHR per appointment | Yes |  | main | ✓ |  |  |  | −11.7 |  | <.001 | Table 3, panel Hospital-based clinic, col Time per appointment In EHR Change in mean % (95% CI), row Yes |
| T1 | C |  | Time in EHR per appointment | Advanced practice professional |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Clinician type, col Time per appointment In EHR Change in mean % (95% CI), row Advanced practice professional |
| T1 | T1 | C | Time in EHR per appointment | Advanced practice professional |  | main | ✓ |  |  |  | −14.1 |  | .002 | Table 3, panel Clinician type, col Time per appointment In EHR Change in mean % (95% CI), row Advanced practice professional |
| T1 | C |  | Time in EHR per appointment | Physician |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Clinician type, col Time per appointment In EHR Change in mean % (95% CI), row Physician |
| T1 | T1 | C | Time in EHR per appointment | Physician |  | main | ✓ |  |  |  | −7.2 |  | .004 | Table 3, panel Clinician type, col Time per appointment In EHR Change in mean % (95% CI), row Physician |
| T1 | C |  | Time in EHR per appointment | Primary care |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Primary care |
| T1 | T1 | C | Time in EHR per appointment | Primary care |  | main | ✓ |  |  |  | −9.7 |  | .009 | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Primary care |
| T1 | C |  | Time in EHR per appointment | Medical subspecialty |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Medical subspecialty |
| T1 | T1 | C | Time in EHR per appointment | Medical subspecialty |  | main | ✓ |  |  |  | −12.5 |  | <.001 | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Medical subspecialty |
| T1 | C |  | Time in EHR per appointment | Surgical or procedural |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Surgical or procedural |
| T1 | T1 | C | Time in EHR per appointment | Surgical or procedural |  | main | ✓ |  |  |  | −2.5 |  | .57 | Table 3, panel Specialty category, col Time per appointment In EHR Change in mean % (95% CI), row Surgical or procedural |
| T1 | C2 |  | Time in notes per appointment | full sample |  | reference | ✓ | 122 | 7.5 |  |  |  |  | Table 2, col Pilot group (n = 125) Change in median, row Time in notes per appointment, min |
| T1 | T1 | C2 | Time in notes per appointment | full sample |  | main | ✓ | 122 | 7.0 |  | −0.5 |  | <.001 | Table 2, col Pilot group (n = 125) Change in median, row Time in notes per appointment, min |
| T1 | C2 |  | Time in notes per appointment | Q1 |  | reference | ✓ |  |  |  |  |  |  | Figure 1, col Change in median time in notes, row Q1 (n = 31) |
| T1 | T1 | C2 | Time in notes per appointment | Q1 |  | main | ✓ | 31 |  |  |  |  | .16 | Figure 1, col Change in median time in notes, row Q1 (n = 31) |
| T1 | C2 |  | Time in notes per appointment | Q2 |  | reference | ✓ | 29 | 7.8 |  |  |  |  | text |
| T1 | T1 | C2 | Time in notes per appointment | Q2 |  | main | ✓ | 29 | 7.7 |  | −0.1 |  | .005 | text |
| T1 | C2 |  | Time in notes per appointment | Q3 |  | reference | ✓ | 31 | 7.8 |  |  |  |  | text |
| T1 | T1 | C2 | Time in notes per appointment | Q3 |  | main | ✓ | 31 | 7.4 |  | −0.5 |  | <.001 | text |
| T1 | C2 |  | Time in notes per appointment | Q4 |  | reference | ✓ | 31 | 10.5 |  |  |  |  | text |
| T1 | T1 | C2 | Time in notes per appointment | Q4 |  | main | ✓ | 31 | 6.8 |  | −3.7 |  | <.001 | text |
| T1 | C |  | Time in notes per appointment | full sample |  | reference | ✓ |  | 11.0 |  |  |  |  | Figure 2, col Mean change (95% CI), %, row Row 4 |
| T1 | T1 | C | Time in notes per appointment | full sample |  | main | ✓ |  |  |  | –15.9 |  | <.001 | Figure 2, col Mean change (95% CI), %, row Row 4 |
| T1 | C |  | Time in notes per appointment | Female |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Sex, col Time per appointment In notes Change in mean % (95% CI), row Female |
| T1 | T1 | C | Time in notes per appointment | Female |  | main | ✓ |  |  |  | −18.4 |  | <.001 | Table 3, panel Sex, col Time per appointment In notes Change in mean % (95% CI), row Female |
| T1 | C |  | Time in notes per appointment | Male |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Sex, col Time per appointment In notes Change in mean % (95% CI), row Male |
| T1 | T1 | C | Time in notes per appointment | Male |  | main | ✓ |  |  |  | −8.2 |  | .07 | Table 3, panel Sex, col Time per appointment In notes Change in mean % (95% CI), row Male |
| T1 | C |  | Time in notes per appointment | ≤10 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row ≤10 |
| T1 | T1 | C | Time in notes per appointment | ≤10 |  | main | ✓ |  |  |  | −11.1 |  | <.001 | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row ≤10 |
| T1 | C |  | Time in notes per appointment | 11 to 20 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row 11 to 20 |
| T1 | T1 | C | Time in notes per appointment | 11 to 20 |  | main | ✓ |  |  |  | −23.4 |  | <.001 | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row 11 to 20 |
| T1 | C |  | Time in notes per appointment | >20 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row >20 |
| T1 | T1 | C | Time in notes per appointment | >20 |  | main | ✓ |  |  |  | −9.1 |  | .08 | Table 3, panel Years since completing training, col Time per appointment In notes Change in mean % (95% CI), row >20 |
| T1 | C |  | Time in notes per appointment | No |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Hospital-based clinic, col Time per appointment In notes Change in mean % (95% CI), row No |
| T1 | T1 | C | Time in notes per appointment | No |  | main | ✓ |  |  |  | −5.8 |  | .24 | Table 3, panel Hospital-based clinic, col Time per appointment In notes Change in mean % (95% CI), row No |
| T1 | C |  | Time in notes per appointment | Yes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Hospital-based clinic, col Time per appointment In notes Change in mean % (95% CI), row Yes |
| T1 | T1 | C | Time in notes per appointment | Yes |  | main | ✓ |  |  |  | −21.7 |  | <.001 | Table 3, panel Hospital-based clinic, col Time per appointment In notes Change in mean % (95% CI), row Yes |
| T1 | C |  | Time in notes per appointment | Advanced practice professional |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Clinician type, col Time per appointment In notes Change in mean % (95% CI), row Advanced practice professional |
| T1 | T1 | C | Time in notes per appointment | Advanced practice professional |  | main | ✓ |  |  |  | −16.9 |  | <.001 | Table 3, panel Clinician type, col Time per appointment In notes Change in mean % (95% CI), row Advanced practice professional |
| T1 | C |  | Time in notes per appointment | Physician |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Clinician type, col Time per appointment In notes Change in mean % (95% CI), row Physician |
| T1 | T1 | C | Time in notes per appointment | Physician |  | main | ✓ |  |  |  | −15.5 |  | <.001 | Table 3, panel Clinician type, col Time per appointment In notes Change in mean % (95% CI), row Physician |
| T1 | C |  | Time in notes per appointment | Primary care |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Primary care |
| T1 | T1 | C | Time in notes per appointment | Primary care |  | main | ✓ |  |  |  | −15.8 |  | <.001 | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Primary care |
| T1 | C |  | Time in notes per appointment | Medical subspecialty |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Medical subspecialty |
| T1 | T1 | C | Time in notes per appointment | Medical subspecialty |  | main | ✓ |  |  |  | −18.4 |  | <.001 | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Medical subspecialty |
| T1 | C |  | Time in notes per appointment | Surgical or procedural |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Surgical or procedural |
| T1 | T1 | C | Time in notes per appointment | Surgical or procedural |  | main | ✓ |  |  |  | −10.0 |  | .08 | Table 3, panel Specialty category, col Time per appointment In notes Change in mean % (95% CI), row Surgical or procedural |
| T1 | C2 |  | After-hours time spent documenting per appointment | full sample |  | reference | ✓ | 113 | 3.2 |  |  |  |  | Table 2, col Pilot group (n = 125) Change in median, row After-hours time spent documenting per appointment, min |
| T1 | T1 | C2 | After-hours time spent documenting per appointment | full sample |  | main | ✓ | 113 | 2.7 |  | −0.5 |  | .95 | Table 2, col Pilot group (n = 125) Change in median, row After-hours time spent documenting per appointment, min |
| T1 | C2 |  | After-hours time spent documenting per appointment | Q1 |  | reference | ✓ |  |  |  |  |  |  | Figure 1, col Change in median after-hours time spent documenting, row Q1 (n = 28) |
| T1 | T1 | C2 | After-hours time spent documenting per appointment | Q1 |  | main | ✓ | 28 |  |  |  |  | .28 | Figure 1, col Change in median after-hours time spent documenting, row Q1 (n = 28) |
| T1 | C2 |  | After-hours time spent documenting per appointment | Q2 |  | reference | ✓ |  |  |  |  |  |  | Figure 1, col Change in median after-hours time spent documenting, row Q2 (n = 29) |
| T1 | T1 | C2 | After-hours time spent documenting per appointment | Q2 |  | main | ✓ | 29 |  |  |  |  | .73 | Figure 1, col Change in median after-hours time spent documenting, row Q2 (n = 29) |
| T1 | C2 |  | After-hours time spent documenting per appointment | Q3 |  | reference | ✓ |  |  |  |  |  |  | Figure 1, col Change in median after-hours time spent documenting, row Q3 (n = 28) |
| T1 | T1 | C2 | After-hours time spent documenting per appointment | Q3 |  | main | ✓ | 28 |  |  |  |  | .93 | Figure 1, col Change in median after-hours time spent documenting, row Q3 (n = 28) |
| T1 | C2 |  | After-hours time spent documenting per appointment | Q4 |  | reference | ✓ |  |  |  |  |  |  | Figure 1, col Change in median after-hours time spent documenting, row Q4 (n = 28) |
| T1 | T1 | C2 | After-hours time spent documenting per appointment | Q4 |  | main | ✓ | 28 |  |  |  |  | .65 | Figure 1, col Change in median after-hours time spent documenting, row Q4 (n = 28) |
| T1 | C |  | After-hours time spent documenting per appointment | full sample |  | reference | ✓ |  | 4.9 |  |  |  |  | Figure 2, col Mean change (95% CI), %, row Row 3 |
| T1 | T1 | C | After-hours time spent documenting per appointment | full sample |  | main | ✓ |  |  |  | 0.0 |  |  | Figure 2, col Mean change (95% CI), %, row Row 3 |
| T1 | C |  | After-hours time spent documenting per appointment | Female |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Sex, col After-hours time spent documenting Change in mean % (95% CI), row Female |
| T1 | T1 | C | After-hours time spent documenting per appointment | Female |  | main | ✓ |  |  |  | −10.3 |  | .25 | Table 3, panel Sex, col After-hours time spent documenting Change in mean % (95% CI), row Female |
| T1 | C |  | After-hours time spent documenting per appointment | Male |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Sex, col After-hours time spent documenting Change in mean % (95% CI), row Male |
| T1 | T1 | C | After-hours time spent documenting per appointment | Male |  | main | ✓ |  |  |  | 5.7 |  | .54 | Table 3, panel Sex, col After-hours time spent documenting Change in mean % (95% CI), row Male |
| T1 | C |  | After-hours time spent documenting per appointment | ≤10 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row ≤10 |
| T1 | T1 | C | After-hours time spent documenting per appointment | ≤10 |  | main | ✓ |  |  |  | −5.2 |  | .54 | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row ≤10 |
| T1 | C |  | After-hours time spent documenting per appointment | 11 to 20 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row 11 to 20 |
| T1 | T1 | C | After-hours time spent documenting per appointment | 11 to 20 |  | main | ✓ |  |  |  | −4.1 |  | .70 | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row 11 to 20 |
| T1 | C |  | After-hours time spent documenting per appointment | >20 |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row >20 |
| T1 | T1 | C | After-hours time spent documenting per appointment | >20 |  | main | ✓ |  |  |  | 8.4 |  | .47 | Table 3, panel Years since completing training, col After-hours time spent documenting Change in mean % (95% CI), row >20 |
| T1 | C |  | After-hours time spent documenting per appointment | No |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Hospital-based clinic, col After-hours time spent documenting Change in mean % (95% CI), row No |
| T1 | T1 | C | After-hours time spent documenting per appointment | No |  | main | ✓ |  |  |  | 17.5 |  | .08 | Table 3, panel Hospital-based clinic, col After-hours time spent documenting Change in mean % (95% CI), row No |
| T1 | C |  | After-hours time spent documenting per appointment | Yes |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Hospital-based clinic, col After-hours time spent documenting Change in mean % (95% CI), row Yes |
| T1 | T1 | C | After-hours time spent documenting per appointment | Yes |  | main | ✓ |  |  |  | −15.9 |  | .04 | Table 3, panel Hospital-based clinic, col After-hours time spent documenting Change in mean % (95% CI), row Yes |
| T1 | C |  | After-hours time spent documenting per appointment | Advanced practice professional |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Clinician type, col After-hours time spent documenting Change in mean % (95% CI), row Advanced practice professional |
| T1 | T1 | C | After-hours time spent documenting per appointment | Advanced practice professional |  | main | ✓ |  |  |  | −24.7 |  | .05 | Table 3, panel Clinician type, col After-hours time spent documenting Change in mean % (95% CI), row Advanced practice professional |
| T1 | C |  | After-hours time spent documenting per appointment | Physician |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Clinician type, col After-hours time spent documenting Change in mean % (95% CI), row Physician |
| T1 | T1 | C | After-hours time spent documenting per appointment | Physician |  | main | ✓ |  |  |  | −4.7 |  | .53 | Table 3, panel Clinician type, col After-hours time spent documenting Change in mean % (95% CI), row Physician |
| T1 | C |  | After-hours time spent documenting per appointment | Primary care |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Primary care |
| T1 | T1 | C | After-hours time spent documenting per appointment | Primary care |  | main | ✓ |  |  |  | −12.4 |  | .23 | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Primary care |
| T1 | C |  | After-hours time spent documenting per appointment | Medical subspecialty |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Medical subspecialty |
| T1 | T1 | C | After-hours time spent documenting per appointment | Medical subspecialty |  | main | ✓ |  |  |  | −4.9 |  | .60 | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Medical subspecialty |
| T1 | C |  | After-hours time spent documenting per appointment | Surgical or procedural |  | reference | ✓ |  |  |  |  |  |  | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Surgical or procedural |
| T1 | T1 | C | After-hours time spent documenting per appointment | Surgical or procedural |  | main | ✓ |  |  |  | 16.2 |  | .11 | Table 3, panel Specialty category, col After-hours time spent documenting Change in mean % (95% CI), row Surgical or procedural |
| T1 | C2 |  | Mean time to close encounter | full sample |  | reference | ✓ | 123 | 24.4 |  |  |  |  | Table 2, col Pilot group (n = 125) Change in median, row Mean time to close encounter, h |
| T1 | T1 | C2 | Mean time to close encounter | full sample |  | main | ✓ | 123 | 17.3 |  | −7.1 |  | <.001 | Table 2, col Pilot group (n = 125) Change in median, row Mean time to close encounter, h |
| T1 | C |  | Mean time to close encounter | full sample |  | reference | ✓ |  | 77.4 |  |  |  |  | Figure 2, col Mean change (95% CI), %, row Row 2 |
| T1 | T1 | C | Mean time to close encounter | full sample |  | main | ✓ |  |  |  | –14.2 |  |  | Figure 2, col Mean change (95% CI), %, row Row 2 |
| T1 | C2 |  | Mean appointment length | full sample |  | reference | ✓ | 123 | 1.3 |  |  |  |  | Table 2, col Pilot group (n = 125) Change in median, row Mean appointment length, h |
| T1 | T1 | C2 | Mean appointment length | full sample |  | main | ✓ | 123 | 1.3 |  | 0 |  | .64 | Table 2, col Pilot group (n = 125) Change in median, row Mean appointment length, h |
| T1 | C |  | Mean appointment length | full sample |  | reference | ✓ |  | 1.5 |  |  |  |  | Figure 2, col Mean change (95% CI), %, row Row 6 |
| T1 | T1 | C | Mean appointment length | full sample |  | main | ✓ |  |  |  | 3.4 |  |  | Figure 2, col Mean change (95% CI), %, row Row 6 |
| T1 | C2 |  | Monthly number of completed appointments | full sample |  | reference | ✓ | 123 | 73.3 |  |  |  |  | Table 2, col Pilot group (n = 125) Change in median, row Monthly no. of completed appointments |
| T1 | T1 | C2 | Monthly number of completed appointments | full sample |  | main | ✓ | 123 | 76.7 |  | 3.3 |  | .19 | Table 2, col Pilot group (n = 125) Change in median, row Monthly no. of completed appointments |
| T1 | C |  | Monthly number of completed appointments | full sample |  | reference | ✓ |  | 105.1 |  |  |  |  | Figure 2, col Mean change (95% CI), %, row Row 1 |
| T1 | T1 | C | Monthly number of completed appointments | full sample |  | main | ✓ |  |  |  | 1.3 |  |  | Figure 2, col Mean change (95% CI), %, row Row 1 |
| T1 | C2 |  | AI scribe use | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | AI scribe use | full sample |  | main | ✓ | 125 | 48.3 |  |  |  |  | text |

### Checks: 17 failing, 94 warnings

- **fail** `tasks[0].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 2): "US"
- **fail** `tasks[0].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 2): "US"
- **fail** `tasks[0].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 2): "US"
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 7.5 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 7.8 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = 7.7 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 7.8 does not appear in its quote
- **fail** `tasks[0].results[43].stats:mean` number_not_in_quote: mean = 7.4 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 3.2 does not appear in its quote
- **fail** `tasks[0].results[73].stats:mean` number_not_in_quote: mean = 2.7 does not appear in its quote
- **fail** `tasks[0].results[108].stats:mean` number_not_in_quote: mean = 24.4 does not appear in its quote
- **fail** `tasks[0].results[109].stats:mean` number_not_in_quote: mean = 17.3 does not appear in its quote
- **fail** `tasks[0].results[112].stats:mean` number_not_in_quote: mean = 1.3 does not appear in its quote
- **fail** `tasks[0].results[113].stats:mean` number_not_in_quote: mean = 1.3 does not appear in its quote
- **fail** `tasks[0].results[116].stats:mean` number_not_in_quote: mean = 73.3 does not appear in its quote
- **fail** `tasks[0].results[117].stats:mean` number_not_in_quote: mean = 76.7 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 728 exceeds sample_size 603
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 122 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 122 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[8].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 122 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 122 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 29 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[43].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[44].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[45].stats:n` n_not_in_quote: n = 31 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[72].stats:n` number_on_page_not_in_quote: n = 113 is on the cited page but not in the quote
- **warn** `tasks[0].results[73].stats:n` number_on_page_not_in_quote: n = 113 is on the cited page but not in the quote
- **warn** `tasks[0].results[108].stats:n` number_on_page_not_in_quote: n = 123 is on the cited page but not in the quote
- **warn** `tasks[0].results[109].stats:n` number_on_page_not_in_quote: n = 123 is on the cited page but not in the quote
- **warn** `tasks[0].results[112].stats:n` number_on_page_not_in_quote: n = 123 is on the cited page but not in the quote
- **warn** `tasks[0].results[113].stats:n` number_on_page_not_in_quote: n = 123 is on the cited page but not in the quote
- **warn** `tasks[0].results[116].stats:n` number_on_page_not_in_quote: n = 123 is on the cited page but not in the quote
- **warn** `tasks[0].results[117].stats:n` number_on_page_not_in_quote: n = 123 is on the cited page but not in the quote
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Pilot group (n = 125) Clinicians with data, No. (%)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “Pilot group (n = 125) Baseline Median (IQR)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[3]` exhibit_column_unreferenced: column “Pilot group (n = 125) Intervention period Median (IQR)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[5]` exhibit_column_unreferenced: column “Pilot group (n = 125) P value” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[6]` exhibit_column_unreferenced: column “Control group (n = 478) Clinicians with data, No. (%)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[7]` exhibit_column_unreferenced: column “Control group (n = 478) Baseline Median (IQR)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[8]` exhibit_column_unreferenced: column “Control group (n = 478) Intervention period Median (IQR)” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[9]` exhibit_column_unreferenced: column “Control group (n = 478) Change in median” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[10]` exhibit_column_unreferenced: column “Control group (n = 478) P value” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[2]` exhibit_column_unreferenced: column “Time per appointment In EHR P value” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[4]` exhibit_column_unreferenced: column “Time per appointment In notes P value” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3].panels[0].header[6]` exhibit_column_unreferenced: column “After-hours time spent documenting P value” of Table 3 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimates[est_1]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_3]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_4]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_4]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_5]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_5]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_7]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_8]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_9]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_10]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_11]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_12]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_13]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_14]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_15]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_16]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_17]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_18]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_19]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_20]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_21]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_21]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_22]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_22]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 7 of 7
- estimands: 61 in both runs, 0 only here, 0 only in r2
- estimates: 61 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 23/24
- design cells over 0 runs and the primary: 41 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
