# Split extraction, a trial — Ambient AI Scribes in Clinical Practice: A Randomized Trial (9c6cbe69fcb0)

Four passes run 2026-11-02 07:01 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 94,522 input and 53,217 output tokens, about $0.83. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical documentation | Routine clinical documentation in the electronic health record during patient visits. | physicians | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Routine documentation without the use of an ambient AI scribe | physicians | 80 | p. 2 ✓ “or to a contemporaneous control group (N=80).” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |
| T1 | T1 |  |  | DAX | Microsoft DAX Copilot version 2.0 | physicians | 79 | p. 2 ✓ “one provisioned with Microsoft DAX Copilot (N=79)” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |
| T2 | T1 |  |  | Nabla | Nabla version 1.5 | physicians | 79 | p. 2 ✓ “one provisioned with Nabla (N=79)” | p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Time in notes per note | % | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 3 ✓ “The prespecified primary outcome was documentation time, specifically the amount of time spent writing each note, routinely measured by an Epic Signal EHR utilization metric (time-in-note).” |
| O2 | Time on unscheduled days | % | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 4 ✓ “Two additional Epic Signal metrics — time in the EHR on unscheduled days, which reflects the average number of minutes a physician spends in the EHR on days with no scheduled patients, and time in EHR outside scheduled hours — were collected” |
| O3 | Time outside scheduled hours | % | down | performance | duration | productivity_time | worker | Epic Signal EHR utilization metric | p. 4 ✓ “Two additional Epic Signal metrics — time in the EHR on unscheduled days... and time in EHR outside scheduled hours — were collected” |
| O4 | Mini-Z 2.0: Supportive work environment | points | up | subjective |  | secondary_outcome | worker | Poststudy survey | p. 4 ✓ “Mini-Z 2.0 to assess burnout, work environment, work pace, and EHR stress (10–50 scale, where lower scores=worse burnout, more stressful workplace).” |
| O5 | Mini-Z 2.0: Work pace and EMR stress | points | up | subjective |  | secondary_outcome | worker | Poststudy survey | p. 4 ✓ “Mini-Z 2.0 to assess burnout, work environment, work pace, and EHR stress (10–50 scale, where lower scores=worse burnout, more stressful workplace).” |
| O6 | Mini-Z 2.0: Composite | points | up | subjective |  | secondary_outcome | worker | Poststudy survey | p. 4 ✓ “However, the unidimensional composite score can be used to “portray an overall ‘joy score’,” 44 representative of the single-item burnout question and the two subscales” |
| O7 | PFI-WE | points | down | subjective |  | secondary_outcome | worker | Poststudy survey | p. 4 ✓ “Professional Fulfillment Index — Work Exhaustion (PFI-WE; 0–4 scale, where lower scores=less exhaustion).” |
| O8 | PTL | points | down | subjective |  | secondary_outcome | worker | Poststudy survey | p. 4 ✓ “Four-item PTL to assess cognitive load related to stress from EHR documentation (0–400 scale, where lower scores=less cognitive load).” |
| O9 | Binary Mini-Z 2.0: Single-item burnout | Odds Ratio | down | subjective |  | secondary_outcome | worker | Poststudy survey | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| O10 | Binary Mini-Z 2.0: Supportive work environment | Odds Ratio | up | subjective |  | secondary_outcome | worker | Poststudy survey | p. 6 ✓ “Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome” |
| O11 | Binary Mini-Z 2.0: Work pace and EMR stress | Odds Ratio | up | subjective |  | secondary_outcome | worker | Poststudy survey | p. 6 ✓ “Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome” |
| O12 | Binary Mini-Z 2.0: Composite — joyful Workplace | Odds Ratio | up | subjective |  | secondary_outcome | worker | Poststudy survey | p. 6 ✓ “Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | second intervention month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Time in notes per note, for full sample, at second intervention month | p. 4 ✓ “The primary analyses — comparing DAX versus the control and Nabla versus the control — were conducted according to the intention-to-treat principle.” |
| E2 | T1 | T2 vs C | O1 | full sample | second intervention month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Time in notes per note, for full sample, at second intervention month | p. 4 ✓ “The primary analyses — comparing DAX versus the control and Nabla versus the control — were conducted according to the intention-to-treat principle.” |
| E3 | T1 | T1 vs C | O2 | full sample | second intervention month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Time on unscheduled days, for full sample, at second intervention month | p. 4 ✓ “The primary analyses — comparing DAX versus the control and Nabla versus the control — were conducted according to the intention-to-treat principle.” |
| E4 | T1 | T2 vs C | O2 | full sample | second intervention month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Time on unscheduled days, for full sample, at second intervention month | p. 4 ✓ “The primary analyses — comparing DAX versus the control and Nabla versus the control — were conducted according to the intention-to-treat principle.” |
| E5 | T1 | T1 vs C | O3 | full sample | second intervention month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Time outside scheduled hours, for full sample, at second intervention month | p. 4 ✓ “The primary analyses — comparing DAX versus the control and Nabla versus the control — were conducted according to the intention-to-treat principle.” |
| E6 | T1 | T2 vs C | O3 | full sample | second intervention month | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Time outside scheduled hours, for full sample, at second intervention month | p. 4 ✓ “The primary analyses — comparing DAX versus the control and Nabla versus the control — were conducted according to the intention-to-treat principle.” |
| E7 | T1 | T1 vs C | O4 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E8 | T1 | T2 vs C | O4 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E9 | T1 | T1 vs C | O5 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E10 | T1 | T2 vs C | O5 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E11 | T1 | T1 vs C | O6 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Mini-Z 2.0: Composite, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E12 | T1 | T2 vs C | O6 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Mini-Z 2.0: Composite, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E13 | T1 | T1 vs C | O7 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on PFI-WE, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E14 | T1 | T2 vs C | O7 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on PFI-WE, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E15 | T1 | T1 vs C | O8 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on PTL, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E16 | T1 | T2 vs C | O8 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on PTL, for full sample, at postintervention | p. 4 ✓ “Survey-derived (Mini-Z 2.0, PTL, PFI-WE) quantitative outcomes were analyzed using unadjusted linear regression models of the absolute change from baseline to postintervention.” |
| E17 | T1 | T1 vs C | O9 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E18 | T1 | T2 vs C | O9 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E19 | T1 | T1 vs C | O10 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E20 | T1 | T2 vs C | O10 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E21 | T1 | T1 vs C | O11 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E22 | T1 | T2 vs C | O11 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E23 | T1 | T1 vs C | O12 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |
| E24 | T1 | T2 vs C | O12 | full sample | postintervention | ai_vs_no_ai | itt | Table 2 | In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at postintervention | p. 4 ✓ “Binary outcomes (e.g., dichotomized burnout) were analyzed using logistic regression models of postintervention responses, adjusting for baseline response.” |

## b. The exhibits as printed

### Table 1 (p. 5) — Study Physician Demographics.*

Cells found on the page: 60/60 (table_cells).

| Characteristic, N (%) | DAX (N=79) | Nabla (N=79) | Control (N=80) |
|---|---|---|---|
| Sex |  |  |  |
| Male | 31 (39) | 22 (28) | 34 (43) |
| Female | 45 (57) | 55 (70) | 44 (55) |
| Prefer not to answer | 3 (4) | 2 (3) | 2 (3) |
| Age range (years) |  |  |  |
| 25–34 | 8 (10) | 12 (15) | 17 (21) |
| 35–44 | 37 (47) | 35 (44) | 39 (49) |
| 45–54 | 24 (30) | 21 (27) | 14 (18) |
| 55–64 | 4 (5) | 6 (8) | 7 (9) |
| 65+ | 3 (3.8) | 0 | 1 (1) |
| Prefer not to answer | 3 (3.8) | 5 (6) | 2 (3) |
| Race† |  |  |  |
| Asian | 34 (43) | 33 (42) | 31 (39) |
| Black | 2 (3) | 0 | 3 (4) |
| White | 31 (39) | 25 (32) | 28 (35) |
| Multiple/Other | 6 (8) | 7 (9) | 10 (13) |
| Prefer not to answer | 6 (8) | 14 (18) | 8 (10) |
| Hispanic |  |  |  |
| Yes | 7 (9) | 5 (6) | 6 (8) |
| No | 68 (86) | 66 (84) | 70 (88) |
| Prefer not to answer | 4 (5) | 8 (10) | 4 (5) |
| Specialty |  |  |  |
| Primary care | 34 (43) | 37 (47) | 30 (38) |
| Medical specialty | 28 (35) | 33 (42) | 38 (48) |
| Surgical specialty | 17 (22) | 9 (11) | 12 (15) |
| Randomization metrics‡ |  |  |  |
| Baseline time-in-note (minutes) | 4.38 (3.43, 6.05) | 4.78 (2.80, 6.78) | 5.37 (3.20, 7.52) |
| Baseline single-item burnout | 3.49 (0.77) | 3.49 (0.81) | 3.50 (0.78) |
| Clinic days per week | 3.35 (1.35) | 3.45 (1.36) | 3.36 (1.38) |

*Notes:* * Demographic data compiled via mandatory prestudy surveys. SD denotes standard deviation; Q, quartile. † Race was a multi-select question on the prestudy survey. ‡ Time-in-note reported as median (Q1, Q3); single-item burnout and clinic days per week were reported as mean (SD).

### Table 2 (p. 6) — Documentation Efficiency Metrics and Psychometric Outcomes from Survey Assessments.*

Cells found on the page: 50/50 (table_cells).

| Measure | DAX vs. Control Difference | DAX vs. Control 95% CI | Nabla vs. Control Difference | Nabla vs. Control 95% CI |
|---|---|---|---|---|
| Efficiency Metrics (%) |  |  |  |  |
| Time in notes per note† | −0.02 | −0.09 to 0.06 | −0.10 | −0.17 to −0.02 |
| Time on unscheduled days | 0.14 | −0.05 to 0.33 | 0.06 | −0.13 to 0.26 |
| Time outside scheduled hours | 0.09 | −0.14 to 0.32 | 0.08 | −0.15 to 0.31 |
| Mini-Z 2.0 |  |  |  |  |
| Supportive work environment | 1.51 | 0.55 to 2.47 | 1.55 | 0.59 to 2.51 |
| Work pace and EMR stress | 1.41 | 0.38 to 2.43 | 1.20 | 0.18 to 2.23 |
| Composite | 2.83 | 1.28 to 4.37 | 2.69 | 1.14 to 4.23 |
| PFI-WE | −0.32 | −0.55 to −0.08 | −0.23 | −0.46 to 0.01 |
| PTL | −39.89 | −71.88 to −7.90 | −31.69 | −63.79 to 0.42 |
| Binary Mini-Z 2.0 | Odds Ratio |  | Odds Ratio |  |
| Single-item burnout | 0.78 | 0.40 to 1.54 | 0.67 | 0.34 to 1.34 |
| Supportive work environment | 1.87 | 0.83 to 4.23 | 1.84 | 0.82 to 4.14 |
| Work pace and EMR stress | 1.90 | 0.17 to 21.54 | 1.87 | 0.17 to 21.19 |
| Composite — joyful Workplace | 1.64 | 0.38 to 7.14 | 1.50 | 0.35 to 6.45 |

*Notes:* * Values for efficiency metric differences represent relative proportional changes, e.g., −0.10 indicates a 10% decrease. Mini-Z 2.0, PFI-WE, and PTL differences represent the incremental change in prestudy (baseline) and poststudy survey response scores. Binary outcomes are reported as odds ratios, which represent subanalyses of the Mini-Z 2.0. Each of the listed elements of the Mini-Z 2.0 includes a threshold value that defines a dichotomous outcome, for example, responses above 3 to the single-item burnout question are interpreted as “not burnt out,” whereas responses 1, 2, and 3 are interpreted as “burnt out.” Full descriptions of each validated survey element can be found in Table S1. CI denotes confidence interval; EMR, electronic medical record; OR, odds ratio; PFI-WE, Professional Fulfillment Index — Work Exhaustion; and PTL, physician task load. † Primary outcome P values: DAX vs. Control=0.66; and Nabla vs. Control=0.02.

### Table 3 (p. 7) — Accuracy, Bias, and Usability.*

Cells found on the page: 30/30 (table_cells).

| Question | DAX (N=65) Mean (SD) | Nabla (N=65) Mean (SD) |
|---|---|---|
| Inaccuracies and bias† |  |  |
| In the last 2 months, how often did an ambient scribe-generated note contain at least one clinically significant inaccuracy (e.g., hallucination, omission, or addition)? | 2.7 (1.1) | 2.8 (1.0) |
| In the last 2 months, how often did an ambient scribe-generated note contain bias (e.g., unfair or skewed perspectives)? | 1.6 (0.9) | 1.7 (0.9) |
| Usability‡ |  |  |
| I used the tool as often as I could. | 3.8 (1.4) | 3.6 (1.4) |
| The tool was easy to learn. | 4.2 (1.1) | 4.1 (0.9) |
| The tool was easy to use. | 4.2 (1.1) | 3.9 (1.0) |
| The tool decreased the time I typically spend working on notes in the clinic. | 3.7 (1.3) | 3.5 (1.2) |
| The tool decreased the time I typically spend in the EHR outside of work hours. | 3.6 (1.4) | 3.4 (1.2) |
| The tool decreased the time it typically takes me to close patient encounters. | 3.8 (1.3) | 3.4 (1.3) |
| The tool is suited for the documentation needs of my specialty. | 3.6 (1.3) | 3.2 (1.3) |
| I could see myself using the tool in the future. | 4.1 (1.1) | 3.8 (1.3) |
| The tool generated notes at least as good as my own. | 3.4 (1.4) | 2.9 (1.3) |
| The tool allowed me to engage more with my patients. | 4.2 (1.0) | 3.8 (1.1) |
| Patients were generally okay with the use of the tool. | 4.4 (0.9) | 4.4 (0.9) |
| Estimate the percentage of patients who declined use of this tool.§ | 6.4% (12.1%) | 7.2% (15.1%) |

*Notes:* * SD denotes standard deviation. † Response options: never (1); rarely (2); occasionally (3); frequently (4); and almost always (5). ‡ Response options: strongly disagree (1); somewhat disagree (2); neutral (3); somewhat agree (4); and strongly agree (5). § Response option: slider scale 0 to 100, in increments of 1.

### Table 4 (p. 7) — Reports and Categorization of Inaccuracy and Bias.*

Cells found on the page: 18/18 (table_cells).

| Category | Example | DAX (N=26) | Nabla (N=25) |
|---|---|---|---|
| Omission | “Omitted some pertinent information, or at least information I would have liked to have for ‘smaller’ problems. Had to either type myself or ask it to add in information and regenerate the note.” | 4 | 8 |
| Structure/content | “As a specialist, there were frequently health care maintenance problems listed in the assessment and plan that were not relevant. Often too much detail as well. But overall, it was helpful!” | 7 | 4 |
| Pronoun resolution | “Gender was inaccurately identified.” | 8 | 0 |
| Affirmation/negation detection | “Sometimes mishearing which symptoms are pertinent positives vs. person negatives.” | 0 | 4 |
| Speech recognition | “Misunderstood ‘not drinking alcohol’ as ‘now drinking alcohol’. Patient caught the error but was not angry, just wanted it corrected.” | 1 | 2 |
| Salience | “The AI often prioritized secondary issues and concerns over the primary concern or diagnosis. As such, it would elevate and elaborate more on the secondary concern, which was often unrelated, than the primary diagnosis/concern, especially if the primary issue was stable.” | 2 | 1 |
| Clinical attribution | “AI included information about the parents’ medical history as the patient’s, did not distinguish.” | 0 | 2 |
| Hallucination | “I should’ve been keeping track better, but at least a couple of times it mentioned something that wasn’t discussed.” | 1 | 1 |
| Speaker attribution | “Specific issues often arose from the system not recognizing when I was speaking and when the patient or family was. Question or statements I may have made were attributed to the patient as facts for them.” | 0 | 2 |

*Notes:* *Four comments not presented in the table are categorized as “Other.”

### Figure 1 (p. 3) — CONSORT-AI Flow Diagram

Flow diagram illustrating the recruitment, randomization, and allocation of study participants. CONSORT-AI denotes Consolidated Standards of Reporting Trials–Artificial Intelligence.

| label | value |
|---|---|
| Providers expressing interest | N=313 |
| Enrollment | 1 Month |
| Study Period | 2 Months |
| Random assignment | N=238 |
| Decision-makers | N=20 |
| Group A: DAX | N=79 |
| Group B: Nabla | N=79 |
| Group C: Control | N=80 |
| Did not complete survey | N=33 |
| Declined | N=17 |
| Ineligible | N=5 |
| Providers excluded from the study | N=75 |

Numbers found on the page: 12/12.

### Numbers stated in the text

- p. 2 ✓ “Enrolled physicians (N=238) were randomly assigned 1:1:1 to either of two intervention groups, one provisioned with Microsoft DAX Copilot (N=79) and one provisioned with Nabla (N=79), or to a contemporaneous control group (N=80).” — Sample size and study arms
- p. 4 ✓ “A sample size of at least 79 physicians per condition (the size of our smallest condition) provides 80% power to detect effect sizes as small as 0.50 standard deviations, assuming a two-sample t-test and a two-sided 0.025 significance level (twofold Bonferroni correction for the comparison of each tool with the control condition) for the primary outcome.” — Sample size and power calculation
- p. 4 ✓ “Using prestudy data from a comparable time frame, the estimated log-scale standard deviation of change for the time-in-note metric was approximately 0.31.” — Baseline standard deviation
- p. 4 ✓ “This design provided sufficient power to detect a 15.5% relative improvement in the primary outcome.” — Detectable effect size
- p. 4 ✓ “Given a baseline-year geometric mean time-in-note of approximately 4 minutes 43 seconds (s), this corresponds to an absolute difference of roughly 44 seconds.” — Baseline geometric mean and absolute effect difference
- p. 5 ✓ “In total, 238 physicians representing 14 specialties were enrolled ( Table 1 ).” — Total sample size and specialties
- p. 5 ✓ “Females were overrepresented (60.5%), and nearly half of the providers (46.6%) reported being 35–44 years old.” — Sample demographics
- p. 5 ✓ “At baseline, median time-in-note was 4 minutes 23 seconds for the DAX group, 4 minutes 47 seconds for the Nabla group, and 5 minutes 22 seconds for the control group.” — Baseline outcomes by arm
- p. 6 ✓ “DAX was used at 8271 of 24,696 (33.5%) of patient visits, whereas Nabla was used at 6981 of 23,653 (29.5%) visits.” — Intervention adherence and usage rates
- p. 6 ✓ “Control group encounters totaled 24,020.” — Control group sample size of encounters
- p. 6 ✓ “Approximately 15% of treatment-group physicians never used their assigned scribe.” — Intervention non-usage rate
- p. 6 ✓ “In our mixed model analysis comparing baseline log time with December data, time-in-note declined by an estimated 18 seconds (from 4 minutes 22 seconds to 4 minutes 4 seconds) in the control group, 23 seconds (from 4 minutes 29 seconds to 4 minutes 6 seconds) in the DAX group, and 41 seconds (from 4 minutes 30 seconds to 3 minutes 49 seconds) in the Nabla group.” — Primary outcome changes by group
- p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02), while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) ( Table 2 ).” — Statistical test results for primary outcome
- p. 6 ✓ “Although not statistically significant in a month-to-month comparison, reductions in November (Nabla=−5.0% [95% CI, −12.7% to +2.7%]; DAX=−0.0% [95% CI, −7.6% to +7.7%]) were smaller than in December.” — Intermediate month primary outcome changes
- p. 6 ✓ “The poststudy survey was completed by 61 of 80 (76%) control-group physicians and 65 of 79 (82%) physicians in each intervention group.” — Survey response rates
- p. 6 ✓ “Inaccuracies were noted “occasionally” (DAX=2.7 [95% CI, 2.4 to 3.0]; Nabla=2.8 [95% CI, 2.6 to 3.0]) and bias “rarely” (DAX=1.6 [95% CI, 1.4 to 1.8]; Nabla=1.7 [95% CI, 1.5 to 1.9]) ( Table 3 ).” — Survey results on inaccuracies and bias
- p. 6 ✓ “Respondents who noted “inaccuracies” and “bias” most frequently described omissions (N=12); structural concerns (e.g., undesired formatting, oversimplified language, or too much detail) (N=11); and pronoun resolution errors (N=8) ( Table 4 ).” — Frequencies of specific types of inaccuracy
- p. 6 ✓ “One adverse patient safety event was reported.” — Adverse events
- p. 8 ✓ “Of all usability questions, physicians rated both scribes least favorably in response to, “The tool generated notes at least as good as my own,” where the average rating was “neutral” (DAX=3.4 [95% CI, 3.1 to 3.7]; Nabla=2.9 [95% CI, 2.6 to 3.2]).” — Survey usability ratings
- p. 8 ✓ “Users rated both scribes highly on improving physicians’ ability to engage with patients (DAX=4.2 [95% CI, 4.0 to 4.4]; Nabla=3.8 [95% CI, 3.5 to 4.1]) and patients’ receptiveness to their use (each scribe=4.4 [95% CI, 4.2–4.6]) ( Table 3 ).” — Survey results on engagement and receptiveness
- p. 9 ✓ “First, it was conducted among 238 physicians at a single academic institution on English-only encounters from November 4, 2024 to January 3, 2025, and thus, our findings may not be broadly applicable to different practice settings or other times of the year.” — Sample size in limitations section

## c. The estimates mapped to the estimands

### E1 — In Clinical documentation, DAX versus Control on Time in notes per note, for full sample, at second intervention month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† | Linear mixed-effects model of change from baseline |  |  |  |  |  |  |  | −0.02 | -0.02 | percent_change | proportion |  | [-0.09, 0.06] | 0.66 |  |  |  | p. 6 ✓ “\| Time in notes per note† \| −0.02 \| −0.09 to 0.06 \|” | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02), while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) ( Table 2 ).” |

*Why est_E1 is the main estimate:* This is the primary outcome estimate reported in the main table and highlighted in the text.

### E2 — In Clinical documentation, Nabla versus Control on Time in notes per note, for full sample, at second intervention month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† | Linear mixed-effects model of change from baseline |  |  |  |  |  |  |  | −0.10 | -0.1 | percent_change | proportion |  | [-0.17, -0.02] | 0.02 |  |  |  | p. 6 ✓ “\| Time in notes per note† \| −0.02 \| −0.09 to 0.06 \| −0.10 \| −0.17 to −0.02 \|” | p. 6 ✓ “The reduction in the Nabla group was significantly larger than in the control group (−9.5% [95% confidence interval (CI), −17.2% to −1.8%; P=0.02), while the reduction in the DAX group did not significantly differ from the control group (−1.7%; 95% CI, −9.4% to +5.9%; P=0.66) ( Table 2 ).” |

*Why est_E2 is the main estimate:* This is the primary outcome estimate reported in the main table and highlighted in the text.

### E3 — In Clinical documentation, DAX versus Control on Time on unscheduled days, for full sample, at second intervention month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model of change from baseline |  |  |  |  |  |  |  | 0.14 | 0.14 | percent_change | proportion |  | [-0.05, 0.33] |  |  |  |  | p. 6 ✓ “\| Time on unscheduled days \| 0.14 \| −0.05 to 0.33 \|” | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |

*Why est_E3 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E4 — In Clinical documentation, Nabla versus Control on Time on unscheduled days, for full sample, at second intervention month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days | Linear mixed-effects model of change from baseline |  |  |  |  |  |  |  | 0.06 | 0.06 | percent_change | proportion |  | [-0.13, 0.26] |  |  |  |  | p. 6 ✓ “\| Time on unscheduled days \| 0.14 \| −0.05 to 0.33 \| 0.06 \| −0.13 to 0.26 \|” | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |

*Why est_E4 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E5 — In Clinical documentation, DAX versus Control on Time outside scheduled hours, for full sample, at second intervention month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model of change from baseline |  |  |  |  |  |  |  | 0.09 | 0.09 | percent_change | proportion |  | [-0.14, 0.32] |  |  |  |  | p. 6 ✓ “\| Time outside scheduled hours \| 0.09 \| −0.14 to 0.32 \|” | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |

*Why est_E5 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E6 — In Clinical documentation, Nabla versus Control on Time outside scheduled hours, for full sample, at second intervention month

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours | Linear mixed-effects model of change from baseline |  |  |  |  |  |  |  | 0.08 | 0.08 | percent_change | proportion |  | [-0.15, 0.31] |  |  |  |  | p. 6 ✓ “\| Time outside scheduled hours \| 0.09 \| −0.14 to 0.32 \| 0.08 \| −0.15 to 0.31 \|” | p. 8 ✓ “There were no differences in time spent in the EHR during unscheduled days or time spent in the EHR outside scheduled work hours ( Table 2 ).” |

*Why est_E6 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E7 — In Clinical documentation, DAX versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | 1.51 | 1.51 | mean_difference | points |  | [0.55, 2.47] |  |  |  |  | p. 6 ✓ “\| Supportive work environment \| 1.51 \| 0.55 to 2.47 \|” |  |

*Why est_E7 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E8 — In Clinical documentation, Nabla versus Control on Mini-Z 2.0: Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | 1.55 | 1.55 | mean_difference | points |  | [0.59, 2.51] |  |  |  |  | p. 6 ✓ “\| Supportive work environment \| 1.51 \| 0.55 to 2.47 \| 1.55 \| 0.59 to 2.51 \|” |  |

*Why est_E8 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E9 — In Clinical documentation, DAX versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | 1.41 | 1.41 | mean_difference | points |  | [0.38, 2.43] |  |  |  |  | p. 6 ✓ “\| Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \|” |  |

*Why est_E9 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E10 — In Clinical documentation, Nabla versus Control on Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | 1.20 | 1.2 | mean_difference | points |  | [0.18, 2.23] |  |  |  |  | p. 6 ✓ “\| Work pace and EMR stress \| 1.41 \| 0.38 to 2.43 \| 1.20 \| 0.18 to 2.23 \|” |  |

*Why est_E10 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E11 — In Clinical documentation, DAX versus Control on Mini-Z 2.0: Composite, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | 2.83 | 2.83 | mean_difference | points |  | [1.28, 4.37] |  |  |  |  | p. 6 ✓ “\| Composite \| 2.83 \| 1.28 to 4.37 \|” | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |

*Why est_E11 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E12 — In Clinical documentation, Nabla versus Control on Mini-Z 2.0: Composite, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | 2.69 | 2.69 | mean_difference | points |  | [1.14, 4.23] |  |  |  |  | p. 6 ✓ “\| Composite \| 2.83 \| 1.28 to 4.37 \| 2.69 \| 1.14 to 4.23 \|” | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |

*Why est_E12 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E13 — In Clinical documentation, DAX versus Control on PFI-WE, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 2, col DAX vs. Control Difference, row PFI-WE | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | −0.32 | -0.32 | mean_difference | points |  | [-0.55, -0.08] |  |  |  |  | p. 6 ✓ “\| PFI-WE \| −0.32 \| −0.55 to −0.08 \|” | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |

*Why est_E13 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E14 — In Clinical documentation, Nabla versus Control on PFI-WE, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 2, col Nabla vs. Control Difference, row PFI-WE | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | −0.23 | -0.23 | mean_difference | points |  | [-0.46, 0.01] |  |  |  |  | p. 6 ✓ “\| PFI-WE \| −0.32 \| −0.55 to −0.08 \| −0.23 \| −0.46 to 0.01 \|” | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |

*Why est_E14 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E15 — In Clinical documentation, DAX versus Control on PTL, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 2, col DAX vs. Control Difference, row PTL | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | −39.89 | -39.89 | mean_difference | points |  | [-71.88, -7.9] |  |  |  |  | p. 6 ✓ “\| PTL \| −39.89 \| −71.88 to −7.90 \|” | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |

*Why est_E15 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E16 — In Clinical documentation, Nabla versus Control on PTL, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 2, col Nabla vs. Control Difference, row PTL | Unadjusted linear regression of absolute change from baseline |  |  |  |  |  |  |  | −31.69 | -31.69 | mean_difference | points |  | [-63.79, 0.42] |  |  |  |  | p. 6 ✓ “\| PTL \| −39.89 \| −71.88 to −7.90 \| −31.69 \| −63.79 to 0.42 \|” | p. 6 ✓ “Composite Mini-Z scores increased, whereas PTL and PFI-WE scores decreased for users of either scribe versus the control ( Table 2 ).” |

*Why est_E16 is the main estimate:* Secondary outcome estimate prominently reported in the main table.

### E17 — In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Single-item burnout | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 0.78 | 0.78 | ratio |  |  | [0.4, 1.54] |  |  |  |  | p. 6 ✓ “\| Single-item burnout \| 0.78 \| 0.40 to 1.54 \|” |  |

*Why est_E17 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

### E18 — In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Single-item burnout, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Single-item burnout | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 0.67 | 0.67 | ratio |  |  | [0.34, 1.34] |  |  |  |  | p. 6 ✓ “\| Single-item burnout \| 0.78 \| 0.40 to 1.54 \| 0.67 \| 0.34 to 1.34 \|” |  |

*Why est_E18 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

### E19 — In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio |  |  | [0.83, 4.23] |  |  |  |  | p. 6 ✓ “\| Supportive work environment \| 1.87 \| 0.83 to 4.23 \|” |  |

*Why est_E19 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

### E20 — In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Supportive work environment, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 1.84 | 1.84 | ratio |  |  | [0.82, 4.14] |  |  |  |  | p. 6 ✓ “\| Supportive work environment \| 1.87 \| 0.83 to 4.23 \| 1.84 \| 0.82 to 4.14 \|” |  |

*Why est_E20 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

### E21 — In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 1.90 | 1.9 | ratio |  |  | [0.17, 21.54] |  |  |  |  | p. 6 ✓ “\| Work pace and EMR stress \| 1.90 \| 0.17 to 21.54 \|” |  |

*Why est_E21 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

### E22 — In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Work pace and EMR stress, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 1.87 | 1.87 | ratio |  |  | [0.17, 21.19] |  |  |  |  | p. 6 ✓ “\| Work pace and EMR stress \| 1.90 \| 0.17 to 21.54 \| 1.87 \| 0.17 to 21.19 \|” |  |

*Why est_E22 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

### E23 — In Clinical documentation, DAX versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Composite — joyful Workplace | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 1.64 | 1.64 | ratio |  |  | [0.38, 7.14] |  |  |  |  | p. 6 ✓ “\| Composite — joyful Workplace \| 1.64 \| 0.38 to 7.14 \|” |  |

*Why est_E23 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

### E24 — In Clinical documentation, Nabla versus Control on Binary Mini-Z 2.0: Composite — joyful Workplace, for full sample, at postintervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Composite — joyful Workplace | Logistic regression of postintervention responses adjusted for baseline |  |  |  |  |  |  |  | 1.50 | 1.5 | ratio |  |  | [0.35, 6.45] |  |  |  |  | p. 6 ✓ “\| Composite — joyful Workplace \| 1.64 \| 0.38 to 7.14 \| 1.50 \| 0.35 to 6.45 \|” |  |

*Why est_E24 is the main estimate:* Secondary outcome subanalysis estimate prominently reported in the main table.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "field_rct" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 2 ✓) |
| period_start_month | 11 |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | 1 |
| sample_size | 238 (p. 5 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | ["productivity", "other"] [proposed: burnout and well-being] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The primary outcome time-in-note did not include time spent editing drafts within the vendor platform itself." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Routine clinical documentation in the electronic health record during patient visits." |
| task_label | "writing" (p. 3 ✓) |
| soc_major_group | "29" (p. 2 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "co_present" (p. 1 ✗) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 10 ✓) |
| n_arm | 80 (p. 2 ✓) |
| arm_description | "Routine documentation without the use of an ambient AI scribe" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null (p. 2 ✓) |
| ai_role | "none" (p. 2 ✓) |
| is_agentic | null (p. 2 ✓) |
| ai_measure | null (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "DAX" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 10 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Microsoft DAX Copilot version 2.0" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Microsoft DAX Copilot version 2.0" (p. 3 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Nabla" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "physicians" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "expert" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["United States"] (p. 10 ✓) |
| n_arm | 79 (p. 2 ✓) |
| arm_description | "Nabla version 1.5" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Nabla version 1.5" (p. 3 ✓) |
| ai_role | "human_review" (p. 2 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 36 result row(s) (12 reference-arm rows, 36 marked main). Quotes found: 112/116.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Time in notes per note | full sample | second intervention month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T1 | C | Time in notes per note | full sample | second intervention month | main | ✓ |  |  |  | −0.02 |  | 0.66 | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time in notes per note† |
| T1 | T2 | C | Time in notes per note | full sample | second intervention month | main | ✓ |  |  |  | −0.10 |  | 0.02 | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time in notes per note† |
| T1 | C |  | Time on unscheduled days | full sample | second intervention month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T1 | C | Time on unscheduled days | full sample | second intervention month | main | ✓ |  |  |  | 0.14 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time on unscheduled days |
| T1 | T2 | C | Time on unscheduled days | full sample | second intervention month | main | ✓ |  |  |  | 0.06 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time on unscheduled days |
| T1 | C |  | Time outside scheduled hours | full sample | second intervention month | reference | ✓ |  |  |  |  |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T1 | C | Time outside scheduled hours | full sample | second intervention month | main | ✓ |  |  |  | 0.09 |  |  | Table 2, panel Efficiency Metrics (%), col DAX vs. Control Difference, row Time outside scheduled hours |
| T1 | T2 | C | Time outside scheduled hours | full sample | second intervention month | main | ✓ |  |  |  | 0.08 |  |  | Table 2, panel Efficiency Metrics (%), col Nabla vs. Control Difference, row Time outside scheduled hours |
| T1 | C |  | Mini-Z 2.0: Supportive work environment | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T1 | C | Mini-Z 2.0: Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.51 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T2 | C | Mini-Z 2.0: Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.55 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment |
| T1 | C |  | Mini-Z 2.0: Work pace and EMR stress | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T1 | C | Mini-Z 2.0: Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.41 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T2 | C | Mini-Z 2.0: Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.20 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress |
| T1 | C |  | Mini-Z 2.0: Composite | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T1 | C | Mini-Z 2.0: Composite | full sample | postintervention | main | ✓ |  |  |  | 2.83 |  |  | Table 2, panel Mini-Z 2.0, col DAX vs. Control Difference, row Composite |
| T1 | T2 | C | Mini-Z 2.0: Composite | full sample | postintervention | main | ✓ |  |  |  | 2.69 |  |  | Table 2, panel Mini-Z 2.0, col Nabla vs. Control Difference, row Composite |
| T1 | C |  | PFI-WE | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T1 | C | PFI-WE | full sample | postintervention | main | ✓ |  |  |  | −0.32 |  |  | Table 2, col DAX vs. Control Difference, row PFI-WE |
| T1 | T2 | C | PFI-WE | full sample | postintervention | main | ✓ |  |  |  | −0.23 |  |  | Table 2, col Nabla vs. Control Difference, row PFI-WE |
| T1 | C |  | PTL | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T1 | C | PTL | full sample | postintervention | main | ✓ |  |  |  | −39.89 |  |  | Table 2, col DAX vs. Control Difference, row PTL |
| T1 | T2 | C | PTL | full sample | postintervention | main | ✓ |  |  |  | −31.69 |  |  | Table 2, col Nabla vs. Control Difference, row PTL |
| T1 | C |  | Binary Mini-Z 2.0: Single-item burnout | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Single-item burnout |
| T1 | T1 | C | Binary Mini-Z 2.0: Single-item burnout | full sample | postintervention | main | ✓ |  |  |  | 0.78 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Single-item burnout |
| T1 | T2 | C | Binary Mini-Z 2.0: Single-item burnout | full sample | postintervention | main | ✓ |  |  |  | 0.67 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Single-item burnout |
| T1 | C |  | Binary Mini-Z 2.0: Supportive work environment | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T1 | C | Binary Mini-Z 2.0: Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Supportive work environment |
| T1 | T2 | C | Binary Mini-Z 2.0: Supportive work environment | full sample | postintervention | main | ✓ |  |  |  | 1.84 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Supportive work environment |
| T1 | C |  | Binary Mini-Z 2.0: Work pace and EMR stress | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T1 | C | Binary Mini-Z 2.0: Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.90 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Work pace and EMR stress |
| T1 | T2 | C | Binary Mini-Z 2.0: Work pace and EMR stress | full sample | postintervention | main | ✓ |  |  |  | 1.87 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Work pace and EMR stress |
| T1 | C |  | Binary Mini-Z 2.0: Composite — joyful Workplace | full sample | postintervention | reference | ✓ |  |  |  |  |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Composite — joyful Workplace |
| T1 | T1 | C | Binary Mini-Z 2.0: Composite — joyful Workplace | full sample | postintervention | main | ✓ |  |  |  | 1.64 |  |  | Table 2, panel Binary Mini-Z 2.0, col DAX vs. Control Difference, row Composite — joyful Workplace |
| T1 | T2 | C | Binary Mini-Z 2.0: Composite — joyful Workplace | full sample | postintervention | main | ✓ |  |  |  | 1.50 |  |  | Table 2, panel Binary Mini-Z 2.0, col Nabla vs. Control Difference, row Composite — joyful Workplace |

### Checks: 12 failing, 11 warnings

- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 1): "Routine clinical documentation in the electronic health record during patient visits."
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "Routine clinical documentation in the electronic health record during patient visits."
- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 1): "Routine clinical documentation in the electronic health record during patient visits."
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 1): "Routine clinical documentation in the electronic health record during patient visits."
- **fail** `estimates[est_E19]` source_cell_mismatch: effect 1.87 is not printed in the cited cell “1.51” (Table 2, row “Supportive work environment”, column “DAX vs. Control Difference”)
- **fail** `estimates[est_E20]` source_cell_mismatch: effect 1.84 is not printed in the cited cell “1.55” (Table 2, row “Supportive work environment”, column “Nabla vs. Control Difference”)
- **fail** `estimates[est_E21]` source_cell_mismatch: effect 1.9 is not printed in the cited cell “1.41” (Table 2, row “Work pace and EMR stress”, column “DAX vs. Control Difference”)
- **fail** `estimates[est_E22]` source_cell_mismatch: effect 1.87 is not printed in the cited cell “1.20” (Table 2, row “Work pace and EMR stress”, column “Nabla vs. Control Difference”)
- **fail** `estimates[est_E7]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 5, column 1): est_E7, est_E19
- **fail** `estimates[est_E8]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 5, column 3): est_E8, est_E20
- **fail** `estimates[est_E9]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 6, column 1): est_E9, est_E21
- **fail** `estimates[est_E10]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 6, column 3): est_E10, est_E22
- **warn** `estimates[est_E1]` number_not_in_source_row: p_value = 0.66 is not in the cited row “Time in notes per note†” nor its SE row
- **warn** `estimates[est_E19]` number_not_in_source_row: ci_low = 0.83 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_E19]` number_not_in_source_row: ci_high = 4.23 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_E20]` number_not_in_source_row: ci_low = 0.82 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_E20]` number_not_in_source_row: ci_high = 4.14 is not in the cited row “Supportive work environment” nor its SE row
- **warn** `estimates[est_E21]` number_not_in_source_row: ci_low = 0.17 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_E21]` number_not_in_source_row: ci_high = 21.54 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_E22]` number_not_in_source_row: ci_low = 0.17 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `estimates[est_E22]` number_not_in_source_row: ci_high = 21.19 is not in the cited row “Work pace and EMR stress” nor its SE row
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “DAX vs. Control 95% CI” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[4]` exhibit_column_unreferenced: column “Nabla vs. Control 95% CI” of Table 2 is never cited although the panel is in use

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 3 of 3; outcomes 12 of 12
- estimands: 24 in both runs, 0 only here, 2 only in r2
- estimates: 24 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/12, tasks 3/4, arms 24/24

Disagreements:

- `tasks[0].task_label`: the runs give 'writing' and 'summarizing_synthesis'
